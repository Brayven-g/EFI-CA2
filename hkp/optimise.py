"""Estimate returns and risk, then choose weights inside the limits in config.yaml."""
import numpy as np
from scipy.optimize import linprog, minimize

from hkp.data import WEEKS


def covariance(r: np.ndarray) -> np.ndarray:
    """Annual covariance. Correlations are pulled towards zero by the Ledoit-Wolf amount to calm noisy estimates."""
    x = r - r.mean(0)
    sd = x.std(0)
    z = np.divide(x, sd, out=np.zeros_like(x), where=sd > 1e-12)
    n = len(z)
    c = z.T @ z / n
    eye = np.diag(np.diag(c))
    gap = ((c - eye) ** 2).sum()
    noise = sum(((np.outer(row, row) - c) ** 2).sum() for row in z) / n**2
    k = min(1.0, noise / gap) if gap > 0 else 1.0
    return (k * eye + (1 - k) * c) * np.outer(sd, sd) * WEEKS


def neutral_returns(cov, cash_rate, prior_sharpe):
    return cash_rate + prior_sharpe * np.sqrt(np.diag(cov))


def history_returns(r, cov, cash_rate, prior_sharpe, shrink):
    """Past average return, pulled towards the neutral guess. Past averages alone are mostly noise."""
    return shrink * neutral_returns(cov, cash_rate, prior_sharpe) + (1 - shrink) * r.mean(0) * WEEKS


def market_returns(betas, risk_free, premium):
    """What the market should pay for each asset's risk (capital asset pricing model)."""
    return risk_free + np.asarray(betas) * premium


def blend(view, market, trust):
    """Black-Litterman style: start at the market's return and move towards our view by how much we trust it."""
    return trust * np.asarray(view) + (1 - trust) * np.asarray(market)


class Limits:
    def __init__(self, cfg):
        a = cfg["assets"]
        self.names = list(a)
        self.lo = np.array([v["min"] for v in a.values()])
        self.hi = np.array([v["max"] for v in a.values()])
        rows, rhs = [], []
        for g, (lo, hi) in cfg.get("groups", {}).items():
            m = np.array([float(v["group"] == g) for v in a.values()])
            rows += [m, -m]
            rhs += [hi, -lo]
        self.A = np.array(rows).reshape(-1, len(a))
        self.b = np.array(rhs)

    def ok(self, w, tol=1e-6):
        return (abs(w.sum() - 1) < tol and (w >= self.lo - tol).all() and (w <= self.hi + tol).all()
                and (self.A @ w <= self.b + tol).all())

    def vertex(self, direction):
        """Allowed portfolio that scores highest on `direction`."""
        s = linprog(-np.asarray(direction, float), A_ub=self.A, b_ub=self.b, A_eq=np.ones((1, len(self.lo))),
                    b_eq=[1], bounds=list(zip(self.lo, self.hi)), method="highs")
        if not s.success:
            raise ValueError("The limits in config.yaml contradict each other: no portfolio satisfies them all.")
        return s.x

    def random(self, rng, k=4):
        """Random allowed portfolio: a random blend of random corners."""
        corners = np.array([self.vertex(rng.standard_normal(len(self.lo))) for _ in range(k)])
        return rng.dirichlet(np.ones(k)) @ corners


def _solve(fun, jac, lim, start, extra=()):
    cons = [{"type": "eq", "fun": lambda w: w.sum() - 1, "jac": lambda w: np.ones_like(w)}]
    if len(lim.b):
        cons.append({"type": "ineq", "fun": lambda w: lim.b - lim.A @ w, "jac": lambda w: -lim.A})
    # SLSQP sometimes stalls on a harmless rounding issue, so retry from other starts and with a looser tolerance.
    rng = np.random.default_rng(0)
    for ftol in (1e-10, 1e-8, 1e-7):
        for x0 in [start] + [0.5 * start + 0.5 * lim.random(rng) for _ in range(4)]:
            s = minimize(fun, x0, jac=jac, bounds=list(zip(lim.lo, lim.hi)), constraints=cons + list(extra),
                         method="SLSQP", options={"ftol": ftol, "maxiter": 500})
            if s.success and lim.ok(s.x, 1e-5):
                w = np.clip(s.x, lim.lo, lim.hi)
                return w / w.sum()
    raise RuntimeError(f"Optimiser failed: {s.message}")


def min_variance(cov, lim):
    return _solve(lambda w: 100 * w @ cov @ w, lambda w: 200 * cov @ w, lim, lim.vertex(-np.diag(cov)))


def max_return(mu, cov, lim, vol_cap):
    """Highest expected return with volatility at or below the cap. Returns (weights, was the cap reachable)."""
    best = lim.vertex(mu)
    if best @ cov @ best <= vol_cap**2:
        return best, True
    low = min_variance(cov, lim)
    if low @ cov @ low >= vol_cap**2:
        return low, bool(np.sqrt(low @ cov @ low) <= vol_cap + 1e-6)
    cap = {"type": "ineq", "fun": lambda w: 100 * (vol_cap**2 - w @ cov @ w), "jac": lambda w: -200 * cov @ w}
    return _solve(lambda w: -10 * mu @ w, lambda w: -10 * mu, lim, low, [cap]), True


def frontier(mu, cov, lim, n=25):
    lo, hi = min_variance(cov, lim), lim.vertex(mu)
    vols = np.linspace(np.sqrt(lo @ cov @ lo) + 1e-4, np.sqrt(hi @ cov @ hi), n)
    ws = [max_return(mu, cov, lim, v)[0] for v in vols]
    return np.array([[np.sqrt(w @ cov @ w), mu @ w] for w in ws])
