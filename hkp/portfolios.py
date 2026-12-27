"""python -m hkp.portfolios             tests the portfolio in config.yaml on data to the end of 2025
python -m hkp.portfolios --holdout   opens 2026: do this once, after the group has fixed the weights"""
import argparse
import hashlib

import numpy as np
import pandas as pd

from hkp import backtest as bt
from hkp import charts, screen
from hkp.data import ROOT, WEEKS, drop_bad_ticks, load_config, to_weekly
from hkp.optimise import Limits, covariance, max_return

START = screen.START
HSI = "Hang Seng (Tracker Fund)"
DROPPED = {"LINK"}                         # passed the asset rules, but the group decided not to hold it
STAPLES = {"WH_GROUP", "TINGYI", "HENGAN"}     # second round: only used where portfolio_add in config.yaml says so


def choices(t, cfg, portfolio=None):
    """The assets that passed, were kept and have prices from 2018, with the limits on one portfolio. Added staples are fixed."""
    add = cfg["portfolio_add"].get(portfolio, {})
    names = [k for k in t.index if t.Verdict[k].startswith("PASS") and k not in DROPPED | (STAPLES - set(add)) and screen.full_history(t, k)]
    low, tech = {**cfg["portfolio_min"].get(portfolio, {}), **add}, cfg["tech_limit"]
    return names, Limits({"assets": {n: {"min": low.get(n, 0), "max": add.get(n, cfg["portfolio_cap"]), "group": "tech" if n in tech["assets"] else "other"} for n in names},
                          "groups": {"tech": [0, tech["max"]]}})


def best_weights(t, r, bench, cfg):
    """Highest expected return with volatility at or below a share of the Hang Seng's. Any staples are then added by
    trimming every asset without a minimum in proportion."""
    first = {**cfg, "portfolio_add": {}}
    names, _ = choices(t, first)
    h = r[r.index >= START]
    cov, market = covariance(h[names].values), covariance(bench[h.index].values[:, None])[0, 0] ** 0.5
    mu = t.Blend[names].values.astype(float)
    out = {}
    for n, k in cfg["portfolio_risk"].items():
        w = pd.Series(max_return(mu, cov, choices(t, first, n)[1], k * market)[0], names)
        add = pd.Series({a: x for a, x in cfg["portfolio_add"].get(n, {}).items() if a in t.index}, dtype=float)
        free = ~w.index.isin(list(cfg["portfolio_min"].get(n, {})))
        w[free] *= 1 - add.sum() / w[free].sum()
        out[n] = pd.concat([w, add])
    return pd.DataFrame(out).reindex([a for a in t.index if any(a in w for w in out.values())]).fillna(0)


def check_weights(cfg):
    for name, w in cfg["portfolios"].items():
        if abs(sum(w.values()) - 1) > 1e-9 or max(w.values()) > cfg["portfolio_cap"] + 1e-9 or min(w.values()) < 0:
            raise SystemExit(f"{name}: weights must add to 100% with none above {cfg['portfolio_cap']:.0%}.")
        if any(w.get(k, 0) < v - 1e-9 for k, v in cfg["portfolio_min"].get(name, {}).items()):
            raise SystemExit(f"{name}: below a minimum in portfolio_min.")
        if any(abs(w.get(k, 0) - v) > 1e-9 for k, v in cfg["portfolio_add"].get(name, {}).items()):
            raise SystemExit(f"{name}: does not match portfolio_add.")
        if sum(w.get(k, 0) for k in cfg["tech_limit"]["assets"]) > cfg["tech_limit"]["max"] + 1e-9:
            raise SystemExit(f"{name}: more than {cfg['tech_limit']['max']:.0%} in technology.")


def held(r, w, cfg):
    """Weekly returns after costs, rebalanced every 13 weeks."""
    x, step = r[list(w)].values, cfg["backtest"]["rebalance_weeks"]
    return bt.hold(x, {t: np.array(list(w.values())) for t in range(0, len(x), step)}, cfg["backtest"]["cost"])[0]


def forecast(r, bench, t, w, cfg, mid=None):
    """Return a year over four years, simulated around the average of the holdings' blended returns."""
    s = cfg["simulation"]
    z = bench.values if w is None else (r[list(w)].dropna() * pd.Series(w)).sum(axis=1).values
    mid = sum(x * t.Blend[k] for k, x in w.items()) if mid is None else mid
    return bt.long_run(bt.recentre(z[:, None], [mid]), s["years"], s["runs"], s["block"])[:, 0]


def analyse(name, w, t, r, bench, cfg, rf, even, rand):
    """Every number for one portfolio. t is the table of asset results."""
    names, v = list(w), np.array(list(w.values()))
    h = r[r.index >= START]
    x, cash = h[names], cfg["backtest"]["cash_rate"]
    cov = covariance(x.values)
    vol = float(np.sqrt(v @ cov @ v))
    avg = lambda col: float(sum(k * t[col][n] for n, k in w.items()))
    view, market = avg("Our view"), avg("Market")
    holdings = pd.DataFrame({"Weight": v, "Expected return": [t.Blend[n] for n in names], "Adds to return": v * t.Blend[names].astype(float).values,
                             "Share of risk": v * (cov @ v) / vol**2}, index=names)
    sim = forecast(r, bench, t, w, cfg)
    ours = held(h, w, cfg)
    past = pd.DataFrame({name: bt.metrics(ours, cash), "Equal weights": bt.metrics(even, cash), HSI: bt.metrics(bench[h.index], cash)}).T
    past["Beta"] = [bt.beta(z, bench[h.index]) for z in (ours, even, bench[h.index])]
    full = r[names].dropna()
    stress = {k: float(((1 + full[(full.index > a) & (full.index <= b)]).prod() - 1) @ v) for k, (a, b) in cfg["episodes"].items()}
    lean = {n: t.Market[n] if n in ("LENOVO", "BYD") else t.Blend[n] for n in names}
    what_if = {"Base case": avg("Blend"), "25% trust in our view": .25 * view + .75 * market, "75% trust in our view": .75 * view + .25 * market,
               "Growth halved": .5 * avg("Growth halved") + .5 * market, "Lenovo and BYD only earn the market's return": sum(w[n] * lean[n] for n in names),
               "Our view adds nothing": market}
    q = np.quantile(sim, [.05, .25, .5, .75, .95])
    summary = {"Expected return": avg("Blend"), "Volatility": vol, "Beta": avg("Beta"), "Return above cash per unit of risk": (avg("Blend") - rf) / vol,
               "1 in 20 worst": q[0], "Bear": q[1], "Base": q[2], "Bull": q[3], "1 in 20 best": q[4], "Chance of a loss": float((sim < 0).mean())}
    return {"summary": summary, "holdings": holdings, "past": past, "stress": stress, "what_if": what_if, "sim": sim, "stream": ours,
            "year": bt.monte_carlo(ours), "random": float((rand >= past.loc[name, "Sharpe"]).mean())}


def run():
    cfg, gates = load_config()
    check_weights(cfg)
    x = screen.run()
    t, r, bench, d = x["table"], x["returns"], x["bench"], screen.load_inputs()
    cash = t.Blend["CASH"]
    # Benchmarks for the weights: equal weights and 1,000 random mixes of the assets each portfolio can hold, under its own limits
    pool = {n: choices(t, cfg, n) for n in cfg["portfolios"]}
    h, b = r[r.index >= START], cfg["backtest"]
    even = {n: held(h, dict.fromkeys(names, 1 / len(names)), cfg) for n, (names, _) in pool.items()}
    rand = {n: bt.random_portfolios(h[names].values, lim, range(0, len(h), b["rebalance_weeks"]), b["cost"], b["cash_rate"])
            for n, (names, lim) in pool.items()}
    res = {n: analyse(n, w, t, r, bench, cfg, cash, even[n], rand[n]) for n, w in cfg["portfolios"].items()}
    # The Hang Seng, worked out the same way
    mid = (d["MACRO", "risk_free"] + d["MACRO", "premium"]) / 100
    h = bench[bench.index >= START]
    sim, vol = forecast(r, bench, t, None, cfg, mid), float(np.sqrt(covariance(h.values[:, None])[0, 0]))
    q = np.quantile(sim, [.05, .25, .5, .75, .95])
    hsi = {"Expected return": mid, "Volatility": vol, "Beta": 1.0, "Return above cash per unit of risk": (mid - cash) / vol, "1 in 20 worst": q[0],
           "Bear": q[1], "Base": q[2], "Bull": q[3], "1 in 20 best": q[4], "Chance of a loss": float((sim < 0).mean())}
    hsi_stress = {k: float(screen.total(bench, a, b)) for k, (a, b) in cfg["episodes"].items()}
    checks = {n: [("Volatility", p["past"].loc[n, "Volatility"], f"at most {gates['vol_max']:.0%}", p["past"].loc[n, "Volatility"] <= gates["vol_max"]),
                  ("Sharpe against equal weights", p["past"].Sharpe.iloc[0] - p["past"].Sharpe.iloc[1], "above 0", p["past"].Sharpe.iloc[0] > p["past"].Sharpe.iloc[1]),
                  ("Sharpe against the Hang Seng", p["past"].Sharpe.iloc[0] - p["past"].Sharpe.iloc[2], "above 0", p["past"].Sharpe.iloc[0] > p["past"].Sharpe.iloc[2]),
                  ("Share of random weights that did as well", p["random"], f"at most {gates['random_p_max']:.0%}", p["random"] <= gates["random_p_max"]),
                  ("1-in-20 bad year, worst fall", p["year"]["1-in-20 bad year, worst fall"], f"no worse than {gates['mc_drawdown_min']:.0%}",
                   p["year"]["1-in-20 bad year, worst fall"] >= gates["mc_drawdown_min"])] for n, p in res.items()}
    return {"cfg": cfg, "gates": gates, "res": res, "hsi": hsi, "hsi_stress": hsi_stress, "hsi_sim": sim, "checks": checks, "index": h.index, "bench": h, "table": t,
            "best": best_weights(t, r, bench, cfg)}


def holdout(cfg, gates):
    """2026 only, with the weights in config.yaml. Every opening is logged."""
    import yfinance as yf

    from run import open_holdout
    key = hashlib.sha256((ROOT / "config.yaml").read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:12]
    used = sorted({n for w in cfg["portfolios"].values() for n in w} - {"CASH"})
    ticker = {n: cfg["assets"][n]["ticker"] if n in cfg["assets"] else screen.NAMES[n][0] for n in used}
    px = yf.download([*ticker.values(), cfg["benchmark"]], start="2025-12-01", auto_adjust=True, progress=False)["Close"]
    w = to_weekly(drop_bad_ticks(px))
    w = w[w.index >= cfg["holdout_start"]]
    if len(w) == 0 or w.isna().any().any():                 # stop before the opening is logged, not after
        raise SystemExit(f"Prices are missing, so 2026 was not opened: {w.isna().sum()[lambda x: x > 0].to_dict()}")
    clean = open_holdout(key)
    r = pd.DataFrame({**{n: w[t] for n, t in ticker.items()}, "CASH": cfg["backtest"]["cash_rate"] / WEEKS}, index=w.index)
    out = {n: held(r, p, cfg) for n, p in cfg["portfolios"].items()}
    out |= {"Equal weights, same assets": held(r, dict.fromkeys(used, 1 / len(used)), cfg), HSI: w[cfg["benchmark"]].values}
    t = pd.DataFrame({n: {"Return so far": np.prod(1 + v) - 1, "Volatility": v.std(ddof=1) * WEEKS**.5, "Worst fall": bt.drawdown(v).min()} for n, v in out.items()}).T
    t["Within the limit"] = ["" if n not in cfg["portfolios"] else "PASS" if t.loc[n, "Worst fall"] >= gates["holdout_drawdown_min"] else "FAIL" for n in t.index]
    print(t.to_string(), "" if clean else "\nThe settings changed after 2026 was first opened, so this is no longer an unseen test.")
    t.to_csv(ROOT / "research" / "holdout_2026.csv", float_format="%.4f")
    each = pd.DataFrame({"Return so far": (1 + r).prod() - 1, "Worst fall": {n: bt.drawdown(r[n].values).min() for n in r}})
    each.to_csv(ROOT / "research" / "holdout_2026_assets.csv", float_format="%.4f")
    print(f"\n{len(r)} weeks to {r.index[-1].date()}\n{each.round(4).to_string()}")
    return t


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--holdout", action="store_true", help="open 2026")
    if ap.parse_args(argv).holdout:
        cfg, gates = load_config()
        check_weights(cfg)
        return holdout(cfg, gates)
    x = run()
    rows = [(n, part, k, v) for n, p in x["res"].items() for part in ("summary", "stress", "what_if", "year") for k, v in p[part].items()]
    rows += [(HSI, part, k, v) for part, z in (("summary", x["hsi"]), ("stress", x["hsi_stress"])) for k, v in z.items()]
    pd.DataFrame(rows, columns=["portfolio", "section", "measure", "value"]).to_csv(ROOT / "research" / "portfolio_results.csv", index=False, float_format="%.4f")
    names = list(x["res"])
    charts.bell_curves(np.column_stack([*[p["sim"] for p in x["res"].values()], x["hsi_sim"]]), [*names, HSI], ROOT / "docs" / "portfolio_bell_curves.png", False)
    streams = {**{n: p["stream"] for n, p in x["res"].items()}, "Hang Seng": x["bench"].values}
    charts.growth(x["index"], streams, {k: bt.drawdown(v) for k, v in streams.items()}, ROOT / "docs" / "portfolio_growth.png", False)
    for n, p in x["res"].items():
        print(f"\n== {n}\n{p['holdings'].round(3).to_string()}\n{p['past'].round(3).to_string()}")
        for part in ("summary", "stress", "what_if", "year"):
            print(part, {k: round(float(v), 3) for k, v in p[part].items()})
        for c, v, need, ok in x["checks"][n]:
            print("PASS" if ok else "FAIL", c, round(float(v), 3), need)
    print("\nWeights the assumptions choose, before rounding\n", (100 * x["best"]).round(1).T.to_string())
    print("\nHang Seng", {k: round(v, 3) for k, v in {**x["hsi"], **x["hsi_stress"]}.items()})
    return x


if __name__ == "__main__":
    main()
