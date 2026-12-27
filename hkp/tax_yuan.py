"""python -m hkp.tax_yuan: what dividend tax and moves in the yuan would do to the portfolio.

Worked out after the 2026 test, using data to the end of 2025 only. It changes no weights."""
import pandas as pd

from hkp import screen
from hkp.data import ROOT, WEEKS, load_config


def tax_cost(w, t, d):
    """Return lost a year: weight x dividend yield x tax rate."""
    return sum(x * t.Income[k] * d.get((k, "dividend_tax"), 0) / 100 for k, x in w.items())


def yuan_share(w, d):
    """Share of the portfolio earned in yuan: weight x share of sales made in China."""
    return pd.Series({k: x * d.get((k, "china_sales"), 0) / 100 for k, x in w.items()})


def load_yuan():
    """HK dollars per yuan at the end of each week, up to the end of 2025."""
    path = ROOT / "data" / "yuan.csv"
    if not path.exists():
        import yfinance as yf
        path.parent.mkdir(exist_ok=True)
        yf.download(["CNY=X", "HKD=X"], start="2017-12-01", end=screen.END, auto_adjust=True, progress=False)["Close"].to_csv(path)
    x = pd.read_csv(path, index_col=0, parse_dates=True).ffill()
    x = (x["HKD=X"] / x["CNY=X"]).dropna().resample("W-FRI").last()
    return x[(x.index >= screen.START) & (x.index < screen.END)]


def moves(y):
    """How far the yuan has really moved against the HK dollar."""
    year = y.pct_change(WEEKS)
    return {"Average a year": (y.iloc[-1] / y.iloc[0]) ** (WEEKS / (len(y) - 1)) - 1, "Worst 52 weeks": year.min(), "Best 52 weeks": year.max(),
            "Largest fall from a peak": (y / y.cummax() - 1).min()}


def main():
    cfg, _ = load_config()
    d, t = screen.load_inputs(), pd.read_csv(ROOT / "research" / "asset_tests.csv", index_col=0)
    w = cfg["portfolios"]["High risk"]
    base, tax, share = sum(x * t.Blend[k] for k, x in w.items()), tax_cost(w, t, d), yuan_share(w, d)
    rows = {"Expected return before tax": base, "Dividend tax": -tax, "Expected return after tax": base - tax, "Earned in yuan": share.sum()}
    rows["If every mainland-linked holding were taxed 10%"] = -sum(w[k] * t.Income[k] * 0.10 for k in share.index[share > 0])
    m = moves(load_yuan())
    for k, v in m.items():
        rows[f"Yuan: {k}"], rows[f"Effect: {k}"] = v, v * share.sum()
    rows["After tax, yuan keeps falling as in 2018-2025"] = base - tax + rows["Effect: Average a year"]
    out = pd.Series(rows, name="value").rename_axis("measure")
    out.to_csv(ROOT / "research" / "tax_yuan.csv", float_format="%.5f")
    print((100 * out).round(2).to_string(), "\n\nShare of the portfolio earned in yuan\n", (100 * share).round(1).to_string())


if __name__ == "__main__":
    main()
