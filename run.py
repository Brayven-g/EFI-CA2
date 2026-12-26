"""python run.py --demo      simulated data, no internet
python run.py             real prices, tests stop before 2026
python run.py --holdout   opens 2026: do this once, after freezing config.yaml and prereg.yaml"""
import argparse
import hashlib
import itertools
import json
from datetime import datetime

import numpy as np
import pandas as pd

from hkp import backtest as bt
from hkp import charts
from hkp.data import ROOT, load_config, load_real, simulate
from hkp.optimise import Limits, blend, covariance, frontier, market_returns, max_return

pct = "{:.1%}".format


def md(df, fmt):
    head = "| | " + " | ".join(map(str, df.columns)) + " |\n|" + "---|" * (len(df.columns) + 1) + "\n"
    return head + "\n".join(f"| {i} | " + " | ".join(fmt(c, v) for c, v in row.items()) + " |"
                            for i, row in df.iterrows()) + "\n"


def cell(c, v):
    return v if isinstance(v, str) else f"{v:.2f}" if c in ("Sharpe", "Sharpe difference", "Beta") else pct(v)


def open_holdout(key):
    """Log each opening. A second look with different settings is no longer an unseen test."""
    path = ROOT / "holdout_log.json"
    log = json.loads(path.read_text()) if path.exists() else []
    clean = all(e["settings"] == key for e in log)
    log.append({"when": datetime.now().isoformat(timespec="seconds"), "settings": key})
    path.write_text(json.dumps(log, indent=1))
    return clean


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--demo", action="store_true", help="simulated data")
    ap.add_argument("--holdout", action="store_true", help="open the 2026 holdout")
    ap.add_argument("--refresh", action="store_true", help="download prices again")
    args = ap.parse_args(argv)

    cfg, gates = load_config()
    lim, b = Limits(cfg), cfg["backtest"]
    names, cost, rf = lim.names, b["cost"], b["cash_rate"]
    full = simulate(cfg) if args.demo else load_real(cfg, args.refresh)
    dev = full[full.index < cfg["holdout_start"]]
    use = full if args.holdout else dev
    split = len(dev)
    out = ROOT / ("outputs_demo" if args.demo else "outputs")
    out.mkdir(exist_ok=True)

    # 1. Try each setting on the development years; the winner is fixed before 2026 is touched.
    combos = list(itertools.product(cfg["grid"]["lookback_weeks"], cfg["grid"]["shrink"]))
    warm = max(cfg["grid"]["lookback_weeks"]) + 1          # +1 leaves room for the one-week delay test
    if split < warm + 104:
        raise SystemExit("Not enough history before the holdout for a fair test (needs about 5 years).")
    xd = dev[names].values
    trials = {c: bt.sharpe(bt.hold(xd, bt.walk_forward(dev, lim, cfg, *c, warm), cost)[0], rf) for c in combos}
    pick = max(trials, key=trials.get)

    # 2. The chosen setting against simple alternatives.
    x = use[names].values
    targets = bt.walk_forward(use, lim, cfg, *pick, warm)
    ours, _ = bt.hold(x, targets, cost)
    even = {t: np.full(len(names), 1 / len(names)) for t in targets}
    streams = {"Optimised": ours, "Equal weights": bt.hold(x, even, cost)[0], "Tracker Fund": use["_BENCH"].values[warm:]}
    n_dev = split - warm
    d = {k: v[:n_dev] for k, v in streams.items()}
    perf = pd.DataFrame({k: {**bt.metrics(v, rf), "Beta": bt.beta(v, d["Tracker Fund"])} for k, v in d.items()}).T
    solo = bt.asset_metrics(dev[names].iloc[warm:], dev["_BENCH"].iloc[warm:], rf)
    solo.index = [a["name"] for a in cfg["assets"].values()]

    # 3. Is it skill, luck or fragile?
    reb = [t for t in targets if t < split]
    rand = bt.random_portfolios(xd, lim, reb, cost, rf)
    p_rand = (1 + (rand >= perf.loc["Optimised", "Sharpe"]).sum()) / (len(rand) + 1)
    dsr = bt.deflated_sharpe(d["Optimised"], list(trials.values()), rf)
    mc = bt.monte_carlo(d["Optimised"])
    dev_t = {t: targets[t] for t in reb}
    late = bt.walk_forward(dev, lim, cfg, *pick, warm, delay=1)
    checks = pd.DataFrame({
        "As tested": bt.metrics(d["Optimised"], rf),
        "Trading costs doubled": bt.metrics(bt.hold(xd, dev_t, 2 * cost)[0], rf),
        "Weights one week late": bt.metrics(bt.hold(xd, late, cost)[0], rf)}).T
    lv = cfg["leverage"]
    levered = {}
    for L in lv["levels"]:
        r, call = bt.hold(xd, dev_t, cost, L, b["borrow_rate"], lv["margin_call"])
        levered[f"{L:g}x"] = {**bt.metrics(r, rf), "Margin call": "no" if call is None else str(dev.index[call].date())}
    levered = pd.DataFrame(levered).T

    # 4. Today's weights: recent risk, and the market's return blended with the group's views.
    recent = use[names].values[-pick[0]:]
    cov = covariance(recent)
    view = np.array([a["view"] for a in cfg["assets"].values()])
    mk = cfg["market"]
    since = use[use.index >= mk["beta_start"]]
    betas = np.array([bt.beta(since[n], since["_BENCH"]) for n in names])
    # Bonds and cash have a known yield, so they keep it instead of a return based on beta.
    fixed = np.array([a["group"] in ("bond", "cash") for a in cfg["assets"].values()])
    market = np.where(fixed, view, market_returns(betas, mk["risk_free"], mk["premium"]))
    mu = blend(view, market, cfg["view_weight"])
    w, reachable = max_return(mu, cov, lim, cfg["vol_cap"])
    vol, ret = float(np.sqrt(w @ cov @ w)), float(mu @ w)
    risk = w * (cov @ w) / vol**2
    labels = [a["name"] for a in cfg["assets"].values()]
    table = pd.DataFrame({"Weight": w, "Share of risk": risk, "Expected return": mu}, index=labels)
    st = bt.stress(w, use, cfg, names)
    returns = pd.DataFrame({"Beta": betas, "Market's return": market, "Our view": view, "Blend used": mu}, index=labels)
    trust = {}
    for t in cfg["trust_levels"]:
        m = blend(view, market, t)
        wt = max_return(m, cov, lim, cfg["vol_cap"])[0]
        trust[f"{t:.0%}"] = {**dict(zip(labels, wt)), "Expected return": float(m @ wt), "Volatility": float(np.sqrt(wt @ cov @ wt))}
    trust = pd.DataFrame(trust)

    # Spread of outcomes: swings come from past prices, the middle from the blend (or from history, to compare).
    s, equal = cfg["simulation"], np.full(len(names), 1 / len(names))
    past = use[names].values
    past = np.column_stack([past, past @ w, past @ equal])
    sim_labels = labels + ["Our portfolio", "Equal weights"]
    # Each portfolio is centred on the average of its holdings' base cases. Otherwise weekly rebalancing of volatile
    # assets such as bitcoin would add a bonus that we do not want to promise.
    middle = np.concatenate([mu, [mu @ w, mu @ equal]])
    sims = bt.long_run(bt.recentre(past, middle), s["years"], s["runs"], s["block"])
    spread = bt.ranges(sims, sim_labels)
    spread_hist = bt.ranges(bt.long_run(past, s["years"], s["runs"], s["block"]), sim_labels)

    # 5. Pass marks from prereg.yaml.
    sh = perf["Sharpe"]
    verdict = [
        ("Volatility stays near the cap", pct(perf.loc["Optimised", "Volatility"]), f"at most {pct(gates['vol_max'])}",
         perf.loc["Optimised", "Volatility"] <= gates["vol_max"]),
        ("Sharpe beats equal weights", f"{sh['Optimised']:.2f} vs {sh['Equal weights']:.2f}", "higher", sh["Optimised"] > sh["Equal weights"]),
        ("Sharpe beats the Tracker Fund", f"{sh['Optimised']:.2f} vs {sh['Tracker Fund']:.2f}", "higher", sh["Optimised"] > sh["Tracker Fund"]),
        ("Beats random portfolios (p-value)", f"{p_rand:.3f}", f"at most {gates['random_p_max']}", p_rand <= gates["random_p_max"]),
        (f"Survives having tried {len(combos)} settings (DSR)", f"{dsr:.2f}", f"at least {gates['dsr_min']}", dsr >= gates["dsr_min"]),
        ("1-in-20 bad year, worst fall", pct(mc["1-in-20 bad year, worst fall"]), f"no worse than {pct(gates['mc_drawdown_min'])}",
         mc["1-in-20 bad year, worst fall"] >= gates["mc_drawdown_min"])]
    hold_md = "Not opened yet. Freeze the settings, then run `python run.py --holdout` once.\n"
    if args.holdout:
        key = hashlib.sha256(((ROOT / "config.yaml").read_bytes() + (ROOT / "prereg.yaml").read_bytes()).replace(b"\r\n", b"\n")).hexdigest()[:12]
        clean = True if args.demo else open_holdout(key)
        h = pd.DataFrame({k: bt.metrics(v[n_dev:], rf) for k, v in streams.items()}).T
        dd = h.loc["Optimised", "Worst fall"]
        verdict.append(("2026 holdout, worst fall", pct(dd), f"no worse than {pct(gates['holdout_drawdown_min'])}", dd >= gates["holdout_drawdown_min"]))
        hold_md = md(h, cell) + "\nOne year is a sanity check, not proof.\n"
        if not clean:
            hold_md += "\n**The settings changed after 2026 was first opened, so this is no longer an unseen test. Say so if asked.**\n"

    charts.weights(w, labels, out / "1_weights.png", args.demo)
    charts.frontier(frontier(mu, cov, lim), [(n, np.sqrt(cov[i, i]), mu[i]) for i, n in enumerate(names)],
                    (vol, ret), cfg["vol_cap"], out / "2_frontier.png", args.demo)
    charts.growth(use.index[warm:], streams, {k: bt.drawdown(v) for k, v in streams.items()}, out / "3_growth.png",
                  args.demo, dev.index[-1] if args.holdout else None)
    charts.stress(st, out / "4_stress.png", args.demo)
    shown = [i for i, n in enumerate(sim_labels) if n != cfg["assets"]["CASH"]["name"]]
    charts.bell_curves(sims[:, shown], [sim_labels[i] for i in shown], out / "5_bell_curves.png", args.demo)
    table.to_csv(out / "weights.csv")

    trial_md = pd.DataFrame([{"Weeks of history": str(k[0]), "Pull towards neutral": f"{k[1]:.0%}", "Sharpe": v,
                              "Chosen": "yes" if k == pick else ""} for k, v in trials.items()], index=range(1, len(trials) + 1))
    cap_note = "" if reachable else "\n**The volatility cap cannot be met inside these limits, so this is the lowest-risk allowed portfolio.**\n"
    report = f"""# Higher-risk Hong Kong portfolio
{"**SIMULATED DATA. Every number below is made up to test the code. Do not present it.**" if args.demo else ""}

Weights use data to {use.index[-1].date()}. Test period {dev.index[warm].date()} to {dev.index[-1].date()} ({n_dev} weeks).

## Pass marks set in advance

{md(pd.DataFrame([{"Check": a, "Result": r, "Needed": n, "Verdict": "PASS" if ok else "FAIL"} for a, r, n, ok in verdict], index=range(1, len(verdict) + 1)), cell)}
## Weights

{md(table, cell)}{cap_note}
Expected return {pct(ret)} a year and volatility {pct(vol)}. These depend on the views in `config.yaml`.

## Where the expected returns come from

{md(returns, cell)}
Market's return = {pct(mk["risk_free"])} risk-free + beta x {pct(mk["premium"])}. The blend puts {cfg["view_weight"]:.0%} trust in our view. Bonds and
cash keep their yield. Beta uses weekly returns since {mk["beta_start"][:4]}.

## What if we trust our views more or less?

{md(trust, cell)}
## Bear, base and bull cases

Return a year over {s["years"]} years, from {s["runs"]:,} simulations. The middle is the blend above and the spread comes from past prices.

{md(spread, cell)}
Each portfolio's middle is the weighted average of its holdings, before trading costs. The ranges cover market swings only, not the chance that
the base case itself is wrong.

## The same simulation with the middle taken from history

{md(spread_hist, cell)}
For comparison only: past averages are a poor forecast. Portfolios here also gain from weekly rebalancing.

## Walk-forward test, before 2026

{md(perf, cell)}
The test uses price history only, never today's views, so it checks the method and not the exact weights above.

Beta is the average move for each 1% move in the Tracker Fund.

## Each asset on its own

{md(solo, cell)}
Same weeks as the test above, before trading costs. Weeks before an ETF listed use its stand-in (see the limits
below). A low Sharpe alone is no reason to drop an asset: one that moves differently can still steady the portfolio.

## Does it break easily?

{md(checks, cell)}
## Settings tried

{md(trial_md, cell)}
## Possible one-year outcomes

{md(pd.DataFrame({"Value": mc}), cell)}
## Stress tests

{md(st, cell)}
## Borrowing

{md(levered, cell)}
## 2026 holdout

{hold_md}
## Limits of this test

- The assets were chosen today, knowing which survived. That flatters the backtest.
- Before the ETFs listed, tech uses KWEB (US-listed China internet shares) and bitcoin uses BTC-USD.
- Before April 2024 the bond fund uses 3141.HK (Asia USD investment-grade bonds), a weak match.
- Cash and borrowing rates are fixed averages, not the actual rates of each year.
- Shock sizes and expected-return views are assumptions.
"""
    (out / "report.md").write_text(report, encoding="utf-8")
    print(table.map(pct).to_string(), f"\n\nExpected {pct(ret)}, volatility {pct(vol)}\n")
    for a, r, n, ok in verdict:
        print(f"{'PASS' if ok else 'FAIL'}  {a}: {r} (needed {n})")
    print(f"\nReport and charts: {out}")
    return {"w": w, "vol": vol, "perf": perf, "verdict": verdict, "out": out}


if __name__ == "__main__":
    main()
