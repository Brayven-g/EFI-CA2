"""Weekly total returns in HKD. Real prices from Yahoo, or simulated ones for the demo and tests."""
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parent.parent
WEEKS = 52


def load_config():
    cfg = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8"))
    gates = yaml.safe_load((ROOT / "prereg.yaml").read_text(encoding="utf-8"))["gates"]
    return cfg, gates


def to_weekly(prices: pd.DataFrame, today=None) -> pd.DataFrame:
    """Friday-to-Friday returns. Weekly, not daily, because bitcoin and US proxies close at different hours.
    The current unfinished week is dropped."""
    last = prices.ffill(limit=7).resample("W-FRI").last()
    today = pd.Timestamp.today().normalize() if today is None else pd.Timestamp(today)
    return last[last.index < today].pct_change(fill_method=None)


def drop_bad_ticks(px: pd.DataFrame) -> pd.DataFrame:
    """Blank a single price that more than halves or doubles and is undone at the next quote: a data error."""
    px = px.copy()
    for t in px:
        s = px[t].dropna()
        a, b = s / s.shift(), s / s.shift(-1)
        bad = s.index[((a > 2) & (b > 2)) | ((a < 0.5) & (b < 0.5))]
        for d in bad:
            print(f"Warning: ignored bad price {t} {d.date()}: {s[d]:g}")
        px.loc[bad, t] = np.nan
    return px


def splice(main: pd.Series, proxy: pd.Series) -> pd.Series:
    """Main ticker's returns where they exist, the proxy's before the main ticker listed. Never the proxy after."""
    first = main.first_valid_index()
    return main if first is None else pd.concat([proxy[proxy.index < first], main[main.index >= first]])


def load_real(cfg, refresh=False):
    cache = ROOT / "data" / "prices.csv"
    tickers = {cfg["benchmark"], "HKD=X"}
    for a in cfg["assets"].values():
        tickers |= {t for t in (a["ticker"], a.get("proxy")) if t}
    if cache.exists() and not refresh:
        px = pd.read_csv(cache, index_col=0, parse_dates=True, float_precision="round_trip")
    else:
        import yfinance as yf
        px = yf.download(sorted(tickers), start=cfg["start"], auto_adjust=True, progress=False)["Close"]
        px = px.dropna(how="all")
        if getattr(px.index, "tz", None) is not None:
            px.index = px.index.tz_localize(None)
        missing = [t for t in tickers if t not in px or px[t].notna().sum() < 50]
        if missing:
            raise SystemExit(f"No usable prices for {missing}. Check the internet connection or the ticker, then rerun.")
        cache.parent.mkdir(exist_ok=True)
        px.to_csv(cache)
    lost = [t for t in tickers if t not in px]
    if lost:
        raise SystemExit(f"{lost} not in data/prices.csv. Rerun with --refresh.")
    r = to_weekly(drop_bad_ticks(px))
    out = {}
    for k, a in cfg["assets"].items():
        if a["ticker"] is None:
            out[k] = pd.Series(cfg["backtest"]["cash_rate"] / WEEKS, index=r.index)
            continue
        s = r[a["ticker"]]
        if a.get("proxy"):
            p = r[a["proxy"]]
            if a.get("proxy_usd"):
                p = (1 + p) * (1 + r["HKD=X"].fillna(0)) - 1
            s = splice(s, p)
        out[k] = s
    out = pd.DataFrame(out)
    out["_BENCH"] = r[cfg["benchmark"]]
    first = out.apply(pd.Series.first_valid_index).max()
    out = out.loc[first:]
    gaps = out.isna().sum()
    if gaps.any():
        print("Warning: missing weeks treated as 0% return:", gaps[gaps > 0].to_dict())
    big = out.drop(columns="BITCOIN", errors="ignore").abs().stack()
    big = big[big > 0.35]
    if len(big):
        print("Warning: weekly moves above 35%, check them against another source:\n", big.to_string())
    return out.fillna(0.0)


def simulate(cfg, seed=7, end="2026-12-18"):
    """Fake returns with a market factor, a tech/crypto factor and fat tails. NOT real performance."""
    rng = np.random.default_rng(seed)
    idx = pd.date_range(cfg["start"], end, freq="W-FRI")
    n = len(idx)
    chi = np.sqrt(5 / rng.chisquare(5, (n, 1)))
    mkt, tech = (rng.standard_normal((n, 2)) * chi * np.sqrt(3 / 5)).T
    #          vol   market tech  mean
    spec = {"TECH": (.34, .70, .45, .06), "HKEX": (.31, .78, .15, .08), "SHKP": (.26, .72, 0, .04),
            "HSBC": (.25, .68, 0, .07), "AIA": (.28, .78, 0, .07), "LINK": (.22, .55, 0, .04),
            "GOLD": (.15, .05, 0, .06), "BITCOIN": (.65, .20, .35, .25), "BONDS": (.05, -.05, 0, .02)}
    out = {}
    for k in cfg["assets"]:
        if k == "CASH":
            out[k] = np.full(n, cfg["backtest"]["cash_rate"] / WEEKS)
            continue
        vol, bm, bt, mean = spec[k]
        z = bm * mkt + bt * tech + np.sqrt(1 - bm**2 - bt**2) * rng.standard_normal(n)
        out[k] = np.maximum(mean / WEEKS + vol / np.sqrt(WEEKS) * z, -0.6)
    out["_BENCH"] = 0.04 / WEEKS + 0.21 / np.sqrt(WEEKS) * (0.97 * mkt + 0.1 * tech + 0.2 * rng.standard_normal(n))
    return pd.DataFrame(out, index=idx)
