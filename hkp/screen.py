"""python -m hkp.screen: tests all 18 assets against the pass rules in prereg.yaml.

Uses only prices and accounts available by 31 December 2025. Prices from 2026 are cut off before anything is calculated."""
import numpy as np
import pandas as pd

from hkp import backtest as bt
from hkp import charts
from hkp.data import ROOT, WEEKS, drop_bad_ticks, load_config, splice, to_weekly
from hkp.optimise import blend, market_returns
from hkp.views import growth

END = "2026-01-01"
SLUMP = ("2021-02-19", "2022-10-28")
NAMES = {"TENCENT": ("0700.HK", "Tencent"), "CLP": ("0002.HK", "CLP"), "LENOVO": ("0992.HK", "Lenovo"),
         "XIAOMI": ("1810.HK", "Xiaomi"), "BYD": ("1211.HK", "BYD"), "ALIBABA": ("9988.HK", "Alibaba"),
         "SMIC": ("0981.HK", "SMIC"), "GALAXY": ("0027.HK", "Galaxy Entertainment")}
MONEY = {"HSBC": ("USD", "USD"), "AIA": ("USD", "HKD"), "LENOVO": ("USD", "HKD"), "SMIC": ("USD", "HKD"),
         "TENCENT": ("CNY", "HKD"), "XIAOMI": ("CNY", "HKD"), "BYD": ("CNY", "CNY"), "ALIBABA": ("CNY", "USD")}   # accounts, dividend
BUYBACK_HKD = {"TENCENT", "XIAOMI"}
NO_EVIDENCE = {"TECH": "no official figure for its growth", "BITCOIN": "no earnings to value, and no own prices before 2024"}


def load_inputs():
    d = pd.read_csv(ROOT / "research" / "inputs_2025.csv")
    return {(r.asset, r.item): float(r.value) for r in d.itertuples()}


def company_view(a, d):
    """Income and growth in percent a year, plus the pieces behind them."""
    fx = {"HKD": 1.0, "USD": d["MACRO", "usd_hkd"], "CNY": d["MACRO", "cny_hkd"]}
    own, div = MONEY.get(a, ("HKD", "HKD"))
    dps = d[a, "dps"] * fx[div]
    income = 100 * dps / d[a, "price"]
    if a == "LINK":                                        # pays out everything it earns
        return {"Income": income, "Return on equity": np.nan, "Profit kept": 0.0, "Growth": 0.0}
    profit, shares = d[a, "profit"] * fx[own], d[a, "shares"]
    buy = d[a, "buyback"] * (1 if a in BUYBACK_HKD else fx[own])
    roe = d.get((a, "roe")) or 100 * d[a, "profit"] / ((d[a, "equity"] + d[a, "equity_prior"]) / 2)
    kept, g = growth(roe, dps * shares, buy, profit, d[a, "price"] * shares)
    return {"Income": income, "Return on equity": roe, "Profit kept": 100 * kept, "Growth": g}


def load_prices(cfg):
    """Weekly returns to the end of 2025. New companies are saved to data/screen.csv, which never holds 2026 prices."""
    path = ROOT / "data" / "screen.csv"
    if not path.exists():
        import yfinance as yf
        px = yf.download([t for t, _ in NAMES.values()], start=cfg["start"], end=END, auto_adjust=True, progress=False)["Close"]
        px.to_csv(path)
    read = lambda p: pd.read_csv(p, index_col=0, parse_dates=True)
    px = pd.concat([read(ROOT / "data" / "prices.csv"), read(path)], axis=1).sort_index()
    w = to_weekly(drop_bad_ticks(px[px.index < END]), END)
    own, out = {}, {}
    for k, a in cfg["assets"].items():
        if a["ticker"] is None:
            out[k] = own[k] = pd.Series(cfg["backtest"]["cash_rate"] / WEEKS, index=w.index)
            continue
        own[k] = out[k] = w[a["ticker"]]
        if a.get("proxy"):
            p = w[a["proxy"]]
            out[k] = splice(own[k], (1 + p) * (1 + w["HKD=X"].fillna(0)) - 1 if a.get("proxy_usd") else p)
    for k, (t, _) in NAMES.items():
        own[k] = out[k] = w[t]
    return pd.DataFrame(out), pd.DataFrame(own), w[cfg["benchmark"]]


def change_in_risk(mix, asset, share=0.10, runs=1000, block=8, seed=0):
    """Volatility after moving `share` of the mix into the asset, minus before; and how often it is lower when
    8-week blocks of history are re-dealt."""
    x = np.column_stack([mix, (1 - share) * np.asarray(mix) + share * np.asarray(asset)])
    diff = lambda z: np.subtract(*z.std(0, ddof=1)[::-1]) * np.sqrt(WEEKS)
    rng = np.random.default_rng(seed)
    starts = rng.integers(0, len(x), (runs, int(np.ceil(len(x) / block))))
    weeks = (starts[:, :, None] + np.arange(block)).reshape(runs, -1)[:, :len(x)] % len(x)
    return diff(x), float(np.mean([diff(x[i]) < 0 for i in weeks]))


def total(r, a, b):
    part = r[(r.index > a) & (r.index <= b)]
    return (1 + part).prod() - 1


EXAMPLES = {
    "A. Equal weights": {"HSBC": .20, "LINK": .20, "CLP": .20, "LENOVO": .20, "BYD": .20},
    "B. Steadier": {"HSBC": .20, "LINK": .15, "CLP": .15, "LENOVO": .15, "BYD": .15, "SHKP": .05, "GOLD": .10, "BONDS": .05},
    "C. Higher growth": {"HSBC": .20, "LINK": .10, "CLP": .10, "LENOVO": .25, "BYD": .25, "GOLD": .10}}


def mixes(t, r, bench, cfg, rf, premium):
    """Return and risk of example portfolios next to the Hang Seng, all worked out the same way."""
    s, rows = cfg["simulation"], {}
    test = r.index >= "2018-01-12"
    for name, w in {**EXAMPLES, "Hang Seng (Tracker Fund)": None}.items():
        if w is None:
            z, mid, beta = bench, rf + premium, 1.0
        else:
            assert abs(sum(w.values()) - 1) < 1e-9 and max(w.values()) <= 0.25
            z = (r[list(w)].dropna() * pd.Series(w)).sum(axis=1)
            mid, beta = sum(x * t.Blend[k] for k, x in w.items()), sum(x * t.Beta[k] for k, x in w.items())
        sim = bt.long_run(bt.recentre(z.values[:, None], [mid]), s["years"], s["runs"], s["block"])[:, 0]
        rows[name] = {"Expected return": mid, "Volatility": z[test[-len(z):]].std() * WEEKS**0.5, "Beta": beta,
                      "Bear": np.quantile(sim, .25), "Bull": np.quantile(sim, .75), "Chance of a loss": (sim < 0).mean(),
                      **{n: total(z, a, b) for n, (a, b) in cfg["episodes"].items()}}
    return pd.DataFrame(rows).T


def range_check(r, bench, rf, premium, years=range(2018, 2026)):
    """Did real one-year results land inside the 90% range simulated from earlier prices only?"""
    rows = []
    for y in years:
        cut = pd.Timestamp(f"{y}-01-01")
        for k in r.columns.drop("CASH"):
            past = r[k][r.index < cut].dropna()
            real = r[k][(r.index >= cut) & (r.index < f"{y + 1}-01-01")]
            if len(past) < 104 or real.isna().any():
                continue
            mid = rf + bt.beta(past, bench[past.index].fillna(0)) * premium
            sim = bt.long_run(bt.recentre(past.values[:, None], [mid]), 1, 2000, 8)[:, 0]
            lo, q1, q3, hi = np.quantile(sim, [0.05, 0.25, 0.75, 0.95])
            real = (1 + real).prod() ** (WEEKS / len(real)) - 1
            rows.append({"asset": k, "year": y, "in90": lo <= real <= hi, "in50": q1 <= real <= q3, "below": real < lo})
    return pd.DataFrame(rows)


def run(changes=None, beta_start=None, share=0.10):
    """The arguments are only for checking that the verdicts do not hang on one setting."""
    cfg, _ = load_config()
    d = {**load_inputs(), **(changes or {})}
    r, own, bench = load_prices(cfg)
    bench = bench.fillna(0)
    rf, premium = d["MACRO", "risk_free"] / 100, d["MACRO", "premium"] / 100
    recent = r.index >= (beta_start or cfg["market"]["beta_start"])
    test = r.index >= "2018-01-12"
    rows = {}
    for k in r:
        z = r[k][recent].dropna()
        beta = bt.beta(z, bench[z.index])
        market = float(market_returns(beta, rf, premium))
        if k in NO_EVIDENCE:
            v = {"Income": np.nan, "Return on equity": np.nan, "Profit kept": np.nan, "Growth": np.nan}
        elif k == "GOLD":
            v = {"Income": -d[k, "fee"], "Return on equity": np.nan, "Profit kept": np.nan, "Growth": d[k, "inflation"] + d[k, "real_return"]}
        elif k in ("BONDS", "CASH"):
            v = {"Income": d[k, "yield"] - d.get((k, "fee"), 0), "Return on equity": np.nan, "Profit kept": np.nan, "Growth": 0.0}
            market = v["Income"] / 100                     # a known yield replaces a return based on beta
        else:
            v = company_view(k, d)
        view, low = (v["Income"] + v["Growth"]) / 100, (v["Income"] + v["Growth"] / 2) / 100
        h = r[k][test].dropna()
        with np.errstate(divide="ignore", invalid="ignore"):   # cash has no risk, so no Sharpe
            m = bt.metrics(h, cfg["backtest"]["cash_rate"])
        rows[k] = {"Name": cfg["assets"][k]["name"] if k in cfg["assets"] else NAMES[k][1],
                   "Ticker": (cfg["assets"][k]["ticker"] or "") if k in cfg["assets"] else NAMES[k][0],
                   **{a: b / 100 for a, b in v.items()}, "Our view": view, "Growth halved": low, "Beta": beta, "Market": market,
                   "Blend": market if np.isnan(view) else float(blend(view, market, cfg["view_weight"])),
                   "Tested from": h.index[0].date(), "Past return": m["Return a year"], "Volatility": m["Volatility"],
                   "Sharpe": m["Sharpe"] if m["Volatility"] > 1e-9 else np.nan, "Worst fall": m["Worst fall"],
                   **{n: total(r[k], a, b) if r[k].first_valid_index() <= pd.Timestamp(a) else np.nan for n, (a, b) in cfg["episodes"].items()},
                   "Evidence": k not in NO_EVIDENCE, "Reward": k not in ("BONDS", "CASH") and view > market,
                   "Robust": k not in ("BONDS", "CASH", "GOLD") and low > market}
    t = pd.DataFrame(rows).T
    core = [k for k in t.index if t.Evidence[k] and t.Reward[k] and t.Robust[k]]
    mix = r[core][test].dropna().mean(axis=1)
    for k in t.index.difference(core, sort=False):
        z = r[k].reindex(mix.index).dropna()
        base = mix[z.index]
        change, sure = change_in_risk(base, z, share)
        slump = total((1 - share) * base + share * z, *SLUMP) - total(base, *SLUMP)
        t.loc[k, ["Risk change", "Confidence", "Slump change"]] = [change, sure, slump]
    helps = (t["Confidence"].astype(float) >= 0.95) & (t["Slump change"].astype(float) > 0)
    t["Verdict"] = ["FAIL" if not t.Evidence[k] else "PASS: reward" if k in core else
                    "PASS: diversifier" if helps[k] else "FAIL" for k in t.index]
    # Bear, base and bull over four years, as in run.py
    s, sims = cfg["simulation"], {}
    for k in t.index:
        z = r[k].dropna().values[:, None]
        sims[k] = bt.long_run(bt.recentre(z, [t.Blend[k]]), s["years"], s["runs"], s["block"])[:, 0]
        t.loc[k, ["Bear", "Base", "Bull"]] = np.quantile(sims[k], [0.25, 0.5, 0.75])
    return {"table": t, "core": core, "mix": mix, "returns": r, "bench": bench, "sims": sims,
            "examples": mixes(t, r, bench, cfg, rf, premium)}


def main():
    x = run()
    t, d = x["table"], load_inputs()
    t.rename_axis("asset").to_csv(ROOT / "research" / "asset_tests.csv", float_format="%.4f")
    x["examples"].rename_axis("mix").to_csv(ROOT / "research" / "example_mixes.csv", float_format="%.4f")
    shown = [k for k in t.index if k != "CASH"]
    charts.bell_curves(np.column_stack([x["sims"][k] for k in shown]), list(t.Name[shown]), ROOT / "docs" / "bell_curves.png", False)
    cover = range_check(x["returns"], x["bench"], d["MACRO", "risk_free"] / 100, d["MACRO", "premium"] / 100)
    print(t[["Name", "Our view", "Growth halved", "Market", "Verdict"]].to_string())
    print(x["examples"].astype(float).round(3).T.to_string())
    print(f"Range check: {len(cover)} asset-years, {cover.in90.mean():.0%} inside the 90% range, {cover.in50.mean():.0%} inside the 50% range")


if __name__ == "__main__":
    main()
