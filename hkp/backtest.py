"""Walk-forward test: weights chosen from the past only, then held through weeks the optimiser has not seen."""
import numpy as np
import pandas as pd
from scipy import stats

from hkp.data import WEEKS
from hkp.optimise import covariance, history_returns, max_return


def walk_forward(r, lim, cfg, lookback, shrink, warmup, delay=0):
    """{week number: weights}. Weights for week t use weeks before t (before t - delay with a delay)."""
    x, bt, out = r[lim.names].values, cfg["backtest"], {}
    for t in range(warmup, len(x), bt["rebalance_weeks"]):
        past = x[t - delay - lookback:t - delay]
        cov = covariance(past)
        mu = history_returns(past, cov, bt["cash_rate"], cfg["prior_sharpe"], shrink)
        out[t] = max_return(mu, cov, lim, cfg["vol_cap"])[0]
    return out


def hold(x, targets, cost, lev=1.0, borrow=0.0, margin_call=0.35):
    """Weekly net returns. Holdings drift between rebalances; the loan is reset at each rebalance and accrues
    interest. Costs are charged on the value traded. If net worth falls below `margin_call` of the assets held,
    everything is sold and the account stays in cash. Returns (returns, week of margin call or None)."""
    start = min(targets)
    out, equity, pos, loan = np.zeros(len(x) - start), 1.0, np.zeros(x.shape[1]), 0.0
    for t in range(start, len(x)):
        before = equity
        if t in targets:
            # costs come out of net worth, so solve for the size that is affordable after paying them
            after = equity
            for _ in range(20):
                after = equity - cost * np.abs(targets[t] * lev * after - pos).sum()
            pos, equity = targets[t] * lev * after, after
            loan = pos.sum() - equity
        pos = pos * (1 + x[t])
        loan *= 1 + borrow / WEEKS
        equity = pos.sum() - loan
        out[t - start] = equity / before - 1
        if loan > 1e-12 and equity / pos.sum() < margin_call:
            return out, t
    return out, None


def drawdown(r):
    eq = np.concatenate([[1.0], np.cumprod(1 + np.asarray(r))])
    return (eq / np.maximum.accumulate(eq) - 1)[1:]


def sharpe(r, cash_rate):
    e = np.asarray(r) - cash_rate / WEEKS
    return e.mean() / e.std(ddof=1) * np.sqrt(WEEKS)


def metrics(r, cash_rate):
    r = np.asarray(r)
    tail = np.sort(r)[:max(1, int(np.ceil(0.05 * len(r))))]
    return {"Return a year": np.prod(1 + r) ** (WEEKS / len(r)) - 1, "Volatility": r.std(ddof=1) * np.sqrt(WEEKS),
            "Sharpe": sharpe(r, cash_rate), "Worst fall": drawdown(r).min(), "Average of worst 5% of weeks": tail.mean()}


def beta(r, market):
    """Average move for each 1% move in the market. 1 = moves with it, 0 = unrelated."""
    c = np.cov(np.asarray(r), np.asarray(market))
    return c[0, 1] / c[1, 1]


def asset_metrics(r, market, cash_rate):
    """Each asset held on its own, before costs. Sharpe is undefined for an asset with no risk (cash)."""
    rows = {}
    for k in r:
        with np.errstate(divide="ignore", invalid="ignore"):
            m = {**metrics(r[k], cash_rate), "Beta": beta(r[k], market)}
        if m["Volatility"] < 1e-9:
            m["Sharpe"] = "n/a"
        rows[k] = m
    return pd.DataFrame(rows).T


def deflated_sharpe(r, trial_sharpes, cash_rate):
    """Chance the Sharpe is genuinely above what the luckiest of N settings would show (Bailey & Lopez de Prado
    2014; adapted from qr/optimize.py). V[SR] uses the larger of the spread across trials and the sampling error,
    because these trials are near copies of each other and their spread alone would set the bar too low."""
    e = np.asarray(r) - cash_rate / WEEKS
    sr, n, t = e.mean() / e.std(ddof=1), len(trial_sharpes), len(e)
    den2 = max(1 - stats.skew(e) * sr + (stats.kurtosis(e, fisher=False) - 1) / 4 * sr**2, 1e-12)
    v = max(np.var(np.asarray(trial_sharpes) / np.sqrt(WEEKS)), den2 / (t - 1))
    g, q = 0.5772156649, stats.norm.ppf
    sr0 = np.sqrt(v) * ((1 - g) * q(1 - 1 / n) + g * q(1 - 1 / (n * np.e))) if n > 1 else 0.0
    return float(stats.norm.cdf((sr - sr0) * np.sqrt(t - 1) / np.sqrt(den2)))


def random_portfolios(x, lim, rebalances, cost, cash_rate, n=1000, seed=0):
    """Sharpe of random portfolios with the same limits, dates and costs."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        w = lim.random(rng)
        out.append(sharpe(hold(x, {t: w for t in rebalances}, cost)[0], cash_rate))
    return np.array(out)


def monte_carlo(r, n=5000, horizon=WEEKS, block=8, seed=0):
    """One-year futures made by re-dealing 8-week blocks of past returns, so bad weeks stay clustered."""
    r = np.asarray(r)
    rng = np.random.default_rng(seed)
    starts = rng.integers(0, len(r) - block + 1, (n, int(np.ceil(horizon / block))))
    sims = r[(starts[:, :, None] + np.arange(block)).reshape(n, -1)[:, :horizon]]
    eq = np.concatenate([np.ones((n, 1)), np.cumprod(1 + sims, axis=1)], axis=1)
    dd = (eq / np.maximum.accumulate(eq, axis=1) - 1).min(axis=1)
    end = eq[:, -1] - 1
    return {"Chance of losing money in a year": (end < 0).mean(), "Middle outcome": np.median(end),
            "1-in-20 bad year, return": np.quantile(end, 0.05), "1-in-20 bad year, worst fall": np.quantile(dd, 0.05)}


def recentre(r, centre):
    """Shift past weekly returns so their compound return a year equals `centre`. The size of the swings is kept."""
    lr = np.log1p(np.asarray(r))
    return np.expm1(lr - lr.mean(0) + np.log1p(centre) / WEEKS)


def long_run(r, years, runs, block, seed=0):
    """Return a year over many simulated futures: one row per run, one column per asset. All assets share the same
    re-dealt blocks of weeks, so they still move together. Blocks wrap round, so every week is equally likely."""
    lr = np.log1p(np.asarray(r))
    n = years * WEEKS
    rng = np.random.default_rng(seed)
    starts = rng.integers(0, len(lr), (runs, int(np.ceil(n / block))))
    weeks = (starts[:, :, None] + np.arange(block)).reshape(runs, -1)[:, :n] % len(lr)
    return np.column_stack([np.expm1(c[weeks].mean(1) * WEEKS) for c in lr.T])


def ranges(sims, labels):
    q = np.quantile(sims, [0.05, 0.25, 0.5, 0.75, 0.95], axis=0)
    return pd.DataFrame({"1 in 20 worst": q[0], "Bear (1 in 4)": q[1], "Base (median)": q[2], "Bull (1 in 4)": q[3],
                         "1 in 20 best": q[4], "Chance of a loss": (sims < 0).mean(0)}, index=labels)


def stress(w, r, cfg, names):
    """Loss in each assumed shock and real episode, with and without borrowing."""
    lev = cfg["leverage"]
    rows = {}

    def add(label, kind, asset_ret, weeks):
        base = float(w @ asset_ret)
        rows[label] = {"Type": kind, **{f"{L:g}x": L * base - (L - 1) * lev["borrow_rate"] * weeks / WEEKS
                                        for L in lev["levels"]}}
    for k, s in cfg["shocks"].items():
        add(k, "assumed", np.array([s[a] for a in names]), 0)
    for k, (a, b) in cfg["episodes"].items():
        part = r.loc[(r.index > a) & (r.index <= b), names]
        if r.index[0] <= pd.Timestamp(a) and len(part):
            add(k, "real episode", ((1 + part).prod() - 1).values, len(part))
        else:
            print(f"Skipped '{k}': the data starts {r.index[0].date()}.")
    return pd.DataFrame(rows).T
