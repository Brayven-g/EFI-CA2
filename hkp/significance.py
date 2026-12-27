"""python -m hkp.significance: which claims about the portfolios are statistically significant?

8-week blocks of past weeks are re-dealt 10,000 times. Added after the other checks. It changes no weights."""
import numpy as np
import pandas as pd

from hkp import portfolios, screen
from hkp.data import ROOT, WEEKS, load_config

PERIODS = {"2018-2025": (screen.START, screen.END), "2015-2017": ("2015-01-01", screen.START)}


def resample(x, runs=10000, block=8, seed=0):
    """Re-dealt histories. Columns stay together, so portfolios are always compared over the same weeks."""
    n = len(x)
    starts = np.random.default_rng(seed).integers(0, n, (runs, -(-n // block)))
    return x[((starts[:, :, None] + np.arange(block)) % n).reshape(runs, -1)[:, :n]]


def compare(ours, other, cash):
    """Volatility ratio and Sharpe gap, each with a 95% range; and how often the claimed advantage disappears."""
    def stats(z):
        sd = z.std(-2, ddof=1)
        s = (z.mean(-2) - cash / WEEKS) / sd * WEEKS**.5
        return sd[..., 0] / sd[..., 1], s[..., 0] - s[..., 1]
    x = np.column_stack([ours, other])
    (ratio, gap), (ratios, gaps) = stats(x), stats(resample(x))
    lo, hi = np.quantile(ratios, [.025, .975])
    a, b = np.quantile(gaps, [.025, .975])
    return {"Volatility ratio": ratio, "Ratio low": lo, "Ratio high": hi, "Not calmer": (ratios >= 1).mean(),
            "Sharpe gap": gap, "Gap low": a, "Gap high": b, "Not better": (gaps <= 0).mean()}


def main():
    cfg, _ = load_config()
    r, _, bench = screen.load_prices(cfg)
    t = pd.read_csv(ROOT / "research" / "asset_tests.csv", index_col=0)
    pool = {n: portfolios.choices(t, cfg, n)[0] for n in cfg["portfolios"]}
    first, _ = portfolios.choices(t, cfg)
    r, rows = r[sorted(set().union(*pool.values()))].dropna(), {}
    equal = lambda h, names: portfolios.held(h, dict.fromkeys(names, 1 / len(names)), cfg)
    for period, (a, b) in PERIODS.items():
        h = r[(r.index >= a) & (r.index < b)]
        for n, w in cfg["portfolios"].items():
            others = {"Hang Seng": bench[h.index].values, "Equal weights": equal(h, pool[n])}
            if n in cfg["before_staples"]:
                others |= {"Equal weights, first eight": equal(h, first), "Before staples": portfolios.held(h, cfg["before_staples"][n], cfg)}
            for o, z in others.items():
                rows[period, n, o] = compare(portfolios.held(h, w, cfg), z, cfg["backtest"]["cash_rate"])
    out = pd.DataFrame(rows).T.rename_axis(["period", "portfolio", "against"])
    out.to_csv(ROOT / "research" / "significance.csv", float_format="%.4f")
    print(out.round(3).to_string())


if __name__ == "__main__":
    main()
