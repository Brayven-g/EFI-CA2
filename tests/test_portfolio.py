"""No internet needed. Simulated data or numbers small enough to check by hand."""
import copy
import sys
import types

import numpy as np
import pandas as pd
import pytest
import yaml

import run
from hkp import backtest as bt
from hkp import data, optimise, portfolios, screen, significance, tax_yuan, views
from hkp.optimise import Limits, covariance, history_returns, max_return, min_variance

CFG, GATES = data.load_config()
LIM = Limits(CFG)
SIM = data.simulate(CFG)


def test_config_is_consistent():
    assert LIM.ok(LIM.vertex(np.ones(len(LIM.lo))))


def test_impossible_limits_give_a_clear_error():
    cfg = copy.deepcopy(CFG)
    cfg["groups"]["equity"] = [0.95, 1.0]
    with pytest.raises(ValueError, match="contradict"):
        Limits(cfg).vertex(np.ones(len(LIM.lo)))


# ---- optimiser
@pytest.mark.parametrize("cap", [0.16, 0.18, 0.20, 0.25])
@pytest.mark.parametrize("seed", [0, 1, 2])
def test_optimiser_obeys_limits_and_beats_random_search(cap, seed):
    r = data.simulate(CFG, seed=seed)[LIM.names].values[:156]
    cov = covariance(r)
    mu = history_returns(r, cov, 0.02, 0.3, 0.75)
    w, ok = max_return(mu, cov, LIM, cap)
    assert LIM.ok(w, 1e-5)
    if not ok:
        return
    assert np.sqrt(w @ cov @ w) <= cap + 1e-4
    rng = np.random.default_rng(seed)
    others = np.array([LIM.random(rng) for _ in range(500)])
    allowed = others[np.sqrt(np.einsum("ij,jk,ik->i", others, cov, others)) <= cap]
    assert not len(allowed) or mu @ w >= (allowed @ mu).max() - 1e-5


def test_two_asset_minimum_variance_matches_the_formula():
    cfg = {"assets": {k: {"min": 0, "max": 1, "group": "g"} for k in "ab"}, "groups": {}}
    w = min_variance(np.diag([0.04, 0.09]), Limits(cfg))
    assert w == pytest.approx([9 / 13, 4 / 13], abs=1e-4)


def test_unreachable_cap_is_reported():
    cov = covariance(SIM[LIM.names].values[:156])
    assert max_return(np.ones(len(cov)), cov, LIM, 0.01)[1] is False


def test_covariance_matches_scikit_learn():
    LedoitWolf = pytest.importorskip("sklearn.covariance").LedoitWolf
    r = SIM[LIM.names].values[:156][:, :9]
    z = (r - r.mean(0)) / r.std(0)
    ours = covariance(r) / np.outer(r.std(0), r.std(0)) / 52
    assert ours == pytest.approx(LedoitWolf(assume_centered=True).fit(z).covariance_, abs=1e-8)


def test_optimiser_retries_when_the_solver_stalls(monkeypatch):
    """Regression: SLSQP could stop with 'Positive directional derivative for linesearch' and end the run."""
    real, calls = optimise.minimize, []
    def stalls_once(*a, **k):
        calls.append(1)
        s = real(*a, **k)
        if len(calls) == 1:
            s.success, s.message = False, "Positive directional derivative for linesearch"
        return s
    cov = covariance(SIM[LIM.names].values[:156])
    expected = min_variance(cov, LIM)
    monkeypatch.setattr(optimise, "minimize", stalls_once)
    w = min_variance(cov, LIM)
    assert len(calls) == 2 and LIM.ok(w, 1e-5)
    assert w @ cov @ w == pytest.approx(expected @ cov @ expected, rel=1e-4)


# ---- backtest
def test_weights_never_use_the_future():
    warm = 160
    a = bt.walk_forward(SIM, LIM, CFG, 156, 0.5, warm)
    t = sorted(a)[4]
    changed = SIM.copy()
    changed.iloc[t:] = 0.5 * changed.iloc[t:].values[::-1]
    b = bt.walk_forward(changed, LIM, CFG, 156, 0.5, warm)
    for k in a:
        if k <= t:
            assert np.array_equal(a[k], b[k])
    assert any(not np.allclose(a[k], b[k]) for k in a if k > t)


def test_delay_uses_older_data():
    warm = 160
    changed = SIM.copy()
    changed.iloc[warm - 1] = 0.2
    a, b = (bt.walk_forward(d, LIM, CFG, 104, 0.5, warm, delay=1)[warm] for d in (SIM, changed))
    assert np.array_equal(a, b)


def test_buy_and_hold_drifts():
    r, _ = bt.hold(np.array([[1.0, 0.0], [1.0, 0.0]]), {0: np.array([0.5, 0.5])}, 0)
    assert np.prod(1 + r) == pytest.approx(2.5)               # 0.5 -> 2.0, plus 0.5


def test_costs_by_hand():
    r, _ = bt.hold(np.zeros((1, 1)), {0: np.array([1.0])}, 0.01)
    assert r[0] == pytest.approx(1 / 1.01 - 1)                 # buy P and pay 1% of P out of 1
    w = {t: LIM.vertex(np.arange(10) * (-1) ** (t // 13)) for t in range(0, 200, 13)}
    ends = [np.prod(1 + bt.hold(SIM[LIM.names].values[:200], w, c)[0]) for c in (0, 0.002, 0.004)]
    assert ends[0] > ends[1] > ends[2]


def test_leverage_by_hand():
    r, call = bt.hold(np.array([[0.10]]), {0: np.array([1.0])}, 0, lev=1.5, borrow=0.052)
    assert r[0] == pytest.approx(1.5 * 0.10 - 0.5 * 0.001) and call is None


def test_margin_call_sells_everything():
    r, call = bt.hold(np.array([[-0.5], [1.0]]), {0: np.array([1.0])}, 0, lev=1.5)
    assert call == 0 and r[0] == pytest.approx(-0.75) and r[1] == 0


def test_metrics_by_hand():
    m = bt.metrics(np.array([0.10, -0.50, 0.20]), 0.0)
    assert m["Worst fall"] == pytest.approx(-0.5)
    assert bt.drawdown([-0.2])[0] == pytest.approx(-0.2)      # a loss in week one still counts


def test_sharpe_by_hand():
    # mean 2%, sample deviation 1% a week; cash pays 1% a week, so (2% - 1%) / 1% * sqrt(52)
    assert bt.sharpe([0.01, 0.02, 0.03], 0.52) == pytest.approx(np.sqrt(52))


def test_beta_by_hand():
    m = np.array([0.01, -0.02, 0.03])
    assert bt.beta(m, m) == pytest.approx(1)
    assert bt.beta(0.001 - 0.5 * m, m) == pytest.approx(-0.5)
    assert bt.beta(np.full(3, 0.001), m) == pytest.approx(0)


def test_asset_table():
    t = bt.asset_metrics(SIM[LIM.names], SIM["_BENCH"], CFG["backtest"]["cash_rate"])
    assert list(t.index) == LIM.names
    assert t.loc["CASH", "Sharpe"] == "n/a"                   # no risk, so return per unit of risk is undefined
    assert t.loc["HSBC", "Sharpe"] == pytest.approx(bt.sharpe(SIM["HSBC"], CFG["backtest"]["cash_rate"]))
    assert t.loc["HKEX", "Beta"] > t.loc["BONDS", "Beta"]


# ---- expected returns
def test_company_views_match_the_config():
    v = views.company_views()["View"].astype(float)
    for k in v.index:
        assert CFG["assets"][k]["view"] * 100 == pytest.approx(v[k], abs=0.051), k


def test_growth_by_hand():
    # earns 10, pays 4 and buys back 2, so keeps 40%; 15% x 40% = 6%, plus 2 / 100 fewer shares = 2%
    kept, g = views.growth(15, 4, 2, 10, 100)
    assert kept == pytest.approx(0.4) and g == pytest.approx(8)


def test_market_return_and_blend_by_hand():
    m = optimise.market_returns([0, 1, 2], 0.04, 0.05)
    assert m == pytest.approx([0.04, 0.09, 0.14])
    assert optimise.blend([0.10], [0.06], 0.25) == pytest.approx([0.07])


def test_recentre_sets_the_middle_and_keeps_the_swings():
    r = SIM[["HSBC", "TECH"]].values
    c = bt.recentre(r, np.array([0.05, 0.10]))
    assert np.prod(1 + c, axis=0) ** (52 / len(c)) - 1 == pytest.approx([0.05, 0.10])
    assert np.log1p(c).std(0) == pytest.approx(np.log1p(r).std(0))


def test_long_run_keeps_assets_together_and_is_repeatable():
    r = np.column_stack([SIM["HSBC"], SIM["HSBC"], np.full(len(SIM), 1.05 ** (1 / 52) - 1)])
    s = bt.long_run(r, 4, 300, 8)
    assert np.array_equal(s[:, 0], s[:, 1]) and s[:, 2] == pytest.approx(0.05)
    assert np.array_equal(s, bt.long_run(r, 4, 300, 8))
    mid = np.median(bt.long_run(bt.recentre(SIM[["HSBC"]].values, [0.06]), 4, 4000, 8))
    assert mid == pytest.approx(0.06, abs=0.012)               # the simulated middle lands on the base case
    q = bt.ranges(s, list("abc"))
    assert q.loc["a", "Bear (1 in 4)"] < q.loc["a", "Base (median)"] < q.loc["a", "Bull (1 in 4)"]


# ---- asset tests
def test_company_view_by_hand():
    d = {("MACRO", "usd_hkd"): 8.0, ("MACRO", "cny_hkd"): 1.0, ("LENOVO", "price"): 10, ("LENOVO", "profit"): 100, ("LENOVO", "equity"): 550,
         ("LENOVO", "equity_prior"): 450, ("LENOVO", "dps"): 0.4, ("LENOVO", "buyback"): 20, ("LENOVO", "shares"): 1000}
    v = screen.company_view("LENOVO", d)                     # profit 800, dividends 400, buy-backs 160, value 10,000 (HKD m)
    assert v["Income"] == pytest.approx(4) and v["Return on equity"] == pytest.approx(20)
    assert v["Profit kept"] == pytest.approx(30) and v["Growth"] == pytest.approx(20 * 0.3 + 1.6)


def test_change_in_risk_direction():
    mix = SIM["HKEX"].values
    assert screen.change_in_risk(mix, np.zeros(len(mix)), runs=50) == (pytest.approx(-0.1 * mix.std(ddof=1) * np.sqrt(52)), 1.0)
    assert screen.change_in_risk(mix, 3 * mix, runs=50)[1] == 0


def test_published_asset_table_follows_the_rules():
    t = pd.read_csv(data.ROOT / "research" / "asset_tests.csv", index_col=0)
    rules = yaml.safe_load((data.ROOT / "prereg.yaml").read_text(encoding="utf-8"))
    assert sorted(t.index) == sorted(rules["asset_rules"]["assets_tested"] + rules["staples_round"]["assets_tested"])
    for k, r in t.iterrows():
        reward = r["Our view"] > r["Market"] and r["Growth halved"] > r["Market"]
        spreads = r["Confidence"] >= 0.95 and r["Slump change"] > 0
        want = "FAIL" if not r["Evidence"] else "PASS: reward" if reward else "PASS: diversifier" if spreads else "FAIL"
        assert r["Verdict"] == want, k


def test_asset_tests_never_see_2026(tmp_path, monkeypatch):
    days = pd.bdate_range("2017-01-02", "2026-06-30")
    rng = np.random.default_rng(0)
    tick = {CFG["benchmark"], "HKD=X"} | {x for a in CFG["assets"].values() for x in (a["ticker"], a.get("proxy")) if x}
    make = lambda cols: pd.DataFrame(np.exp(np.cumsum(rng.normal(0, 0.01, (len(days), len(cols))), 0)), days, cols)
    (tmp_path / "data").mkdir()
    a, b = make(sorted(tick)), make([x for x, _ in screen.NAMES.values()])
    monkeypatch.setattr(screen, "ROOT", tmp_path)
    got = []
    for bump in (1, 5):
        for px, f in ((a, "prices"), (b, "screen")):
            z = px.copy()
            z.loc["2026-01-01":] *= bump
            z.to_csv(tmp_path / "data" / f"{f}.csv")
        got.append(screen.load_prices(CFG))
    assert got[0][0].index[-1] < pd.Timestamp("2026-01-01")
    assert all(x.equals(y) for x, y in zip(*got))


# ---- final portfolios
def test_portfolio_holds_only_assets_that_passed():
    portfolios.check_weights(CFG)
    passed = pd.read_csv(data.ROOT / "research" / "asset_tests.csv", index_col=0).Verdict.str.startswith("PASS")
    for w in CFG["portfolios"].values():
        assert all(passed[k] for k in w) and "LINK" not in w


@pytest.mark.parametrize("w", [{"HSBC": 0.5, "CLP": 0.5}, {"HSBC": 0.25, "CLP": 0.25}])
def test_bad_portfolio_weights_are_refused(w):
    with pytest.raises(SystemExit):
        portfolios.check_weights({**CFG, "portfolios": {"x": w}})


def test_only_assets_with_the_same_years_can_join():
    t = pd.DataFrame({"Verdict": "PASS: reward", "Tested from": ["2018-01-12", "2020-09-18"]}, index=["HSBC", "NONGFU"])
    assert portfolios.choices(t, CFG)[0] == ["HSBC"]


def test_significance_by_hand():
    rng = np.random.default_rng(1)
    z = rng.normal(0.001, 0.03, 300)
    same, half = significance.compare(z, z, 0.02), significance.compare(z / 2, z, 0.02)
    assert same["Volatility ratio"] == pytest.approx(1) and same["Sharpe gap"] == pytest.approx(0)
    assert half["Volatility ratio"] == pytest.approx(0.5) and half["Not calmer"] == 0


def test_tax_and_yuan_by_hand():
    w, t = {"BYD": 0.5, "CLP": 0.5}, pd.DataFrame({"Income": [0.04, 0.05]}, index=["BYD", "CLP"])
    d = {("BYD", "dividend_tax"): 10, ("BYD", "china_sales"): 60}
    assert tax_yuan.tax_cost(w, t, d) == pytest.approx(0.002)
    assert tax_yuan.yuan_share(w, d).to_dict() == pytest.approx({"BYD": 0.3, "CLP": 0})
    m = tax_yuan.moves(pd.Series(np.linspace(1, 0.9, 53)))
    assert m["Average a year"] == m["Worst 52 weeks"] == pytest.approx(-0.1) and m["Largest fall from a peak"] == pytest.approx(-0.1)


def test_minimums_and_technology_limit():
    stocks = dict.fromkeys(["LENOVO", "BYD", "HSBC", "CLP"], 0.25)
    with pytest.raises(SystemExit, match="minimum"):
        portfolios.check_weights({**CFG, "portfolios": {"High risk": stocks}})
    with pytest.raises(SystemExit, match="technology"):
        portfolios.check_weights({**CFG, "tech_limit": {**CFG["tech_limit"], "max": 0.4}, "portfolios": {"x": stocks}})
    names = [*stocks, "GOLD", "BONDS"]
    t = pd.DataFrame({"Verdict": "PASS", "Tested from": "2018-01-12"}, index=names)
    _, lim = portfolios.choices(t, {**CFG, "tech_limit": {**CFG["tech_limit"], "max": 0.4}}, "High risk")
    w = dict(zip(names, lim.vertex(np.array([9, 8, 3, 2, 1, 0]))))
    assert w["LENOVO"] + w["BYD"] == pytest.approx(0.4) and w["GOLD"] >= 0.05 - 1e-9 and w["BONDS"] >= 0.05 - 1e-9


def test_staples_are_added_by_trimming_the_other_shares():
    names = ["LENOVO", "BYD", "HSBC", "CLP", "GOLD", "BONDS"]
    staples = list(CFG["portfolio_add"]["High risk"])
    t = pd.DataFrame({"Blend": [.12, .13, .06, .05, .03, .02, .09, .05, .07], "Verdict": "PASS", "Tested from": "2018-01-12"}, index=names + staples)
    assert portfolios.choices(t, CFG)[0] == portfolios.choices(t, CFG, "x")[0] == names
    pool, lim = portfolios.choices(t, CFG, "High risk")
    w = pd.Series(lim.random(np.random.default_rng(0)), pool)
    assert np.allclose(w[staples], 0.05)
    x = pd.DataFrame(np.random.default_rng(1).normal(0, 0.02, (len(SIM), len(names))), SIM.index, names)
    before = portfolios.best_weights(t, x, SIM["_BENCH"], {**CFG, "portfolio_add": {}})["High risk"]
    after = portfolios.best_weights(t, x, SIM["_BENCH"], CFG)["High risk"]
    assert after.sum() == pytest.approx(1) and np.allclose(after[staples], 0.05)
    assert np.allclose(after[["GOLD", "BONDS"]], before[["GOLD", "BONDS"]])
    shares = names[:4]
    assert np.allclose(after[shares], before[shares] * (1 - 0.15 / before[shares].sum()))
    with pytest.raises(SystemExit, match="portfolio_add"):
        portfolios.check_weights({**CFG, "portfolios": CFG["before_staples"]})


def test_portfolio_numbers_by_hand(monkeypatch):
    names = ["HSBC", "GOLD", "BONDS", "SHKP"]
    t = pd.DataFrame({"Blend": [.08, .04, .02, .06], "Our view": [.10, .04, .02, .08], "Market": [.06, .04, .02, .04],
                      "Growth halved": [.08, .04, .02, .06], "Beta": [1, 0, 0, 1]}, index=names)
    p = portfolios.analyse("x", dict.fromkeys(names, 0.25), t, SIM[names], SIM["_BENCH"], CFG, 0.02,
                           portfolios.held(SIM[SIM.index >= portfolios.START], dict.fromkeys(names, 0.25), CFG), np.zeros(10))
    assert p["summary"]["Expected return"] == pytest.approx(0.05) and p["summary"]["Beta"] == pytest.approx(0.5)
    assert p["holdings"]["Share of risk"].sum() == pytest.approx(1) and p["holdings"]["Adds to return"].sum() == pytest.approx(0.05)
    assert p["what_if"]["Our view adds nothing"] == pytest.approx(0.04)
    a, b = CFG["episodes"]["Covid 2020"]
    covid = SIM.loc[(SIM.index > a) & (SIM.index <= b), names]
    assert p["stress"]["Covid 2020"] == pytest.approx(0.25 * ((1 + covid).prod() - 1).sum())
    assert p["past"].loc["x"].equals(p["past"].loc["Equal weights"])


def test_portfolio_weights_come_from_the_assumptions():
    names = ["HSBC", "GOLD", "BONDS", "SHKP", "LINK", "HKEX"]
    t = pd.DataFrame({"Blend": [.08, .03, .02, .07, .30, .30], "Verdict": ["PASS: reward"] * 5 + ["FAIL"], "Tested from": "2018-01-12"}, index=names)
    cfg = {**CFG, "portfolio_cap": 0.4, "portfolio_risk": {"High risk": 1.0, "Half": 0.5}}
    w = portfolios.best_weights(t, SIM, SIM["_BENCH"], cfg)
    h = SIM[SIM.index >= portfolios.START]
    market = covariance(h[["_BENCH"]].values)[0, 0] ** 0.5
    assert "LINK" not in w.index and "HKEX" not in w.index       # dropped, and failed
    for n, k in cfg["portfolio_risk"].items():
        v = w[n].values
        assert v.sum() == pytest.approx(1) and v.max() <= 0.4 + 1e-6
        assert all(w.loc[a, n] >= low - 1e-6 for a, low in CFG["portfolio_min"].get(n, {}).items())
        assert (v @ covariance(h[w.index].values) @ v) ** 0.5 <= k * market + 1e-4
    assert w["High risk"] @ t.Blend[w.index] >= w["Half"] @ t.Blend[w.index]


def test_missing_prices_stop_the_2026_test_before_it_is_opened(tmp_path, monkeypatch):
    (tmp_path / "config.yaml").write_bytes((data.ROOT / "config.yaml").read_bytes())
    monkeypatch.setattr(portfolios, "ROOT", tmp_path)
    monkeypatch.setattr(run, "ROOT", tmp_path)
    def download(tickers, start, auto_adjust, progress):
        px = pd.DataFrame(1.0, pd.bdate_range(start, "2026-06-30"), tickers)
        px.iloc[:, 0] = np.nan
        px.columns = pd.MultiIndex.from_product([["Close"], tickers])
        return px
    monkeypatch.setitem(sys.modules, "yfinance", types.SimpleNamespace(download=download))
    with pytest.raises(SystemExit, match="not opened"):
        portfolios.holdout(CFG, GATES)
    assert not (tmp_path / "holdout_log.json").exists()


def test_portfolio_holdout_uses_2026_only_and_flags_new_weights(tmp_path, monkeypatch, capsys):
    (tmp_path / "research").mkdir()
    (tmp_path / "config.yaml").write_bytes((data.ROOT / "config.yaml").read_bytes())
    monkeypatch.setattr(portfolios, "ROOT", tmp_path)
    monkeypatch.setattr(run, "ROOT", tmp_path)
    def download(tickers, start, auto_adjust, progress):
        days = pd.bdate_range(start, "2026-06-30")
        px = pd.DataFrame(np.where(days < "2026-01-01", 1.0, 2.0)[:, None].repeat(len(tickers), 1), days, tickers)
        px.loc[days < "2025-12-20"] = 50.0                     # a fall in 2025 that must be ignored
        px.columns = pd.MultiIndex.from_product([["Close"], tickers])
        return px
    monkeypatch.setitem(sys.modules, "yfinance", types.SimpleNamespace(download=download))
    t = portfolios.holdout(CFG, GATES)
    assert t["Return so far"].iloc[-1] == pytest.approx(1.0) and "no longer" not in capsys.readouterr().out
    (tmp_path / "config.yaml").write_text("changed")
    portfolios.holdout(CFG, GATES)
    assert "no longer an unseen test" in capsys.readouterr().out


# ---- luck checks
def test_random_portfolios_obey_the_limits():
    rng = np.random.default_rng(0)
    assert all(LIM.ok(LIM.random(rng)) for _ in range(200))


def test_deflated_sharpe_falls_as_more_settings_are_tried():
    r = np.random.default_rng(1).normal(0.004, 0.02, 300)
    one, six, many = (bt.deflated_sharpe(r, np.linspace(0.9, 1.1, n), 0) for n in (1, 6, 100))
    assert one > six > many


def test_monte_carlo_of_constant_gains_never_loses():
    m = bt.monte_carlo(np.full(100, 0.001), n=50)
    assert m["Chance of losing money in a year"] == 0 and m["1-in-20 bad year, worst fall"] == 0


def test_stress_by_hand():
    w = np.zeros(len(LIM.names))
    w[LIM.names.index("TECH")] = 1
    t = bt.stress(w, SIM, CFG, LIM.names)
    a, b = CFG["episodes"]["Covid 2020"]
    part = SIM["TECH"][(SIM.index > a) & (SIM.index <= b)]
    loss = (1 + part).prod() - 1
    assert t.loc["Covid 2020", "1x"] == pytest.approx(loss)
    assert t.loc["Covid 2020", "1.5x"] == pytest.approx(1.5 * loss - 0.5 * CFG["leverage"]["borrow_rate"] * len(part) / 52)


# ---- data
def test_splice_switches_once():
    i = range(4)
    s = data.splice(pd.Series([np.nan, np.nan, 3, 4], i), pd.Series([1, 2, 9, 9.0], i))
    assert list(s) == [1, 2, 3, 4]


def test_bad_tick_is_ignored_but_a_real_crash_is_kept():
    px = pd.DataFrame({"glitch": [5.4, 5.5, 0.7, 5.4, 5.7], "crash": [5.4, 5.5, 2.0, 2.1, 2.0]},
                      index=pd.bdate_range("2026-01-05", periods=5))
    out = data.drop_bad_ticks(px)
    assert np.isnan(out["glitch"].iloc[2]) and out["glitch"].notna().sum() == 4
    assert out["crash"].equals(px["crash"])


def test_unfinished_week_is_dropped():
    px = pd.DataFrame({"a": range(1, 12)}, index=pd.bdate_range("2026-01-05", periods=11))
    assert data.to_weekly(px, "2026-01-20").index[-1] == pd.Timestamp("2026-01-16")
    assert data.to_weekly(px, "2026-01-16").index[-1] == pd.Timestamp("2026-01-09")


def fake_yahoo(seen):
    """Stands in for yfinance: same table layout, with late listings and Hong Kong holidays."""
    def download(tickers, start, auto_adjust, progress):
        assert auto_adjust                                     # dividends must be included
        seen.append(tickers)
        rng = np.random.default_rng(3)
        days = pd.date_range(start, "2026-12-18")
        px = pd.DataFrame(100 * np.exp(np.cumsum(rng.normal(0.0002, 0.011, (len(days), len(tickers))), 0)), days, tickers)
        px["HKD=X"] = 7.8
        px.loc[days.dayofweek >= 5, [t for t in tickers if t != "BTC-USD"]] = np.nan
        px.loc[: "2020-08-27", "3033.HK"] = np.nan
        px.loc[: "2024-04-29", "3042.HK"] = np.nan
        px.loc["2023-01-23":"2023-01-25", [t for t in tickers if t.endswith(".HK")]] = np.nan
        px.columns = pd.MultiIndex.from_product([["Close"], tickers])
        return px
    return types.SimpleNamespace(download=download)


@pytest.fixture
def sandbox(tmp_path, monkeypatch):
    for f in ("config.yaml", "prereg.yaml"):
        (tmp_path / f).write_bytes((data.ROOT / f).read_bytes())
    monkeypatch.setattr(data, "ROOT", tmp_path)
    monkeypatch.setattr(run, "ROOT", tmp_path)
    monkeypatch.setattr(run.bt, "random_portfolios", lambda *a, **k: np.zeros(10))
    seen = []
    monkeypatch.setitem(sys.modules, "yfinance", fake_yahoo(seen))
    return tmp_path, seen


def test_real_path_end_to_end(sandbox):
    root, seen = sandbox
    a = run.main([])
    assert LIM.ok(a["w"], 1e-5) and a["vol"] <= CFG["vol_cap"] + 1e-4
    text = (a["out"] / "report.md").read_text(encoding="utf-8")
    assert "SIMULATED" not in text and "nan" not in text and "Not opened yet" in text
    assert "## Each asset on its own" in text and "Beta" in a["perf"]
    assert not (root / "holdout_log.json").exists()
    for f in ("1_weights", "2_frontier", "3_growth", "4_stress", "5_bell_curves"):
        assert (a["out"] / f"{f}.png").stat().st_size > 10_000

    # Scrambling 2026 must change nothing while the holdout is closed.
    cache = root / "data" / "prices.csv"
    px = pd.read_csv(cache, index_col=0, parse_dates=True, float_precision="round_trip")
    px.loc["2026-01-05":] *= np.linspace(1, 3, len(px.loc["2026-01-05":]))[:, None]
    px.to_csv(cache)
    b = run.main([])
    assert len(seen) == 1                                      # second run used the saved prices
    assert np.array_equal(a["w"], b["w"]) and a["perf"].equals(b["perf"])


def test_reopening_the_holdout_with_new_settings_is_flagged(sandbox):
    root, _ = sandbox
    read = lambda: (root / "outputs" / "report.md").read_text(encoding="utf-8")
    run.main(["--holdout"])
    assert "no longer an unseen test" not in read()
    (root / "config.yaml").write_text((root / "config.yaml").read_text(encoding="utf-8").replace("vol_cap: 0.25", "vol_cap: 0.24"), encoding="utf-8")
    run.main(["--holdout"])
    assert "no longer an unseen test" in read()


def test_missing_ticker_stops_with_a_message(sandbox, monkeypatch):
    fake = fake_yahoo([])
    def broken(**k):
        px = fake.download(k.pop("tickers"), **k)
        px[("Close", "0388.HK")] = np.nan
        return px
    monkeypatch.setitem(sys.modules, "yfinance", types.SimpleNamespace(download=lambda t, **k: broken(tickers=t, **k)))
    with pytest.raises(SystemExit, match="0388.HK"):
        run.main([])
