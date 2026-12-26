"""Our expected returns, worked out from the sourced figures in research/inputs.csv.

View = income + growth + valuation - fee, in percent a year.
Growth = return on equity x share of profit kept + share buy-backs as a percentage of market value."""
import numpy as np
import pandas as pd

from hkp.data import ROOT

PEG = 7.8                                  # Hong Kong dollars per US dollar, for past US dollar figures
YEARS, CLOSED, CAP = 4, 0.5, 2.0           # valuation closes half the gap to its 5-year median in 4 years, at most 2 points a year
MEASURE = {"HSBC": ("Price / book", "bvps_now", "bvps"), "AIA": ("Price / embedded value", "ev_ps_now", "ev_ps"),
           "HKEX": ("Price / earnings", None, "eps"), "SHKP": ("Price / book", None, "bvps"),
           "LINK": ("Price / net assets", "navps_now", "navps")}
USD = {"HSBC", "AIA"}                      # these two report in US dollars


def rerate(now, history):
    """Points a year from closing part of the gap between today's multiple and its median."""
    return float(np.clip(((np.median(history) / now) ** (CLOSED / YEARS) - 1) * 100, -CAP, CAP))


def growth(roe, dividends, buybacks, profit, market_value):
    """Growth in profit per share (%). Money spent on buy-backs is not reinvested, but it leaves fewer shares."""
    kept = 1 - (dividends + buybacks) / profit
    return kept, roe * kept + 100 * buybacks / market_value


def load_inputs():
    d = pd.read_csv(ROOT / "research" / "inputs.csv", dtype=str)

    def series(asset, item):
        rows = d[(d.asset == asset) & (d.item == item)].sort_values("as_of")
        if rows.empty:
            raise KeyError(f"{asset} {item} is missing from research/inputs.csv")
        return rows.value.astype(float).values
    return series


def company_views(series=None):
    s = series or load_inputs()
    last = lambda a, i: s(a, i)[-1]
    fx = last("MACRO", "usd_hkd")
    rows = {}
    for a, (label, now_item, past_item) in MEASURE.items():
        unit, peg, price = (fx, PEG, last(a, "price")) if a in USD else (1, 1, last(a, "price"))
        if a == "HKEX":                    # latest twelve months of profit
            now = last(a, "eps") - last(a, "eps_1h_prior") + last(a, "eps_1h")
        else:
            now = last(a, now_item or past_item)
        multiple, past = price / (now * unit), s(a, "yearend_price") / (s(a, past_item) * peg)

        if a == "HSBC":
            income = 100 * last(a, "dps") * fx / price
            roe, dps, eps = last(a, "roe"), last(a, "dps"), last(a, "eps")
        elif a in ("AIA", "HKEX"):         # latest twelve months of dividends
            income = 100 * (last(a, "dps") - last(a, "dps_interim_prior") + last(a, "dps_interim")) / price
            roe = last(a, "roe")
            dps, eps = (last(a, "dps") / PEG, last(a, "opat_ps")) if a == "AIA" else (last(a, "dps"), last(a, "eps"))
        elif a == "SHKP":
            income, dps, eps = 100 * last(a, "dps") / price, last(a, "dps"), last(a, "eps_underlying")
            roe = 100 * eps / last(a, "bvps")
        else:                              # Link REIT pays out all its distributable income
            income, roe, dps, eps = 100 * (last(a, "dpu_final") + last(a, "dpu_interim")) / price, np.nan, 1, 1
        if a in USD:
            shares = last(a, "shares_m")
            kept, g = growth(roe, dps * shares, last(a, "buyback_usd_m"), eps * shares, price / fx * shares)
        else:
            kept, g = (0.0, 0.0) if a == "LINK" else growth(roe, dps, 0, eps, 1)
        v = rerate(multiple, past)
        rows[a] = {"Income": income, "Return on equity": roe, "Profit kept": 100 * kept, "Growth": g, "Measure": label,
                   "Now": multiple, "5-year median": np.median(past), "Valuation": v, "View": income + g + v}
    return pd.DataFrame(rows).T


def implied_growth(market_return, income):
    """Reverse discounted cash flow: the growth today's price needs for the market's return, if it lasted forever."""
    return market_return - income


if __name__ == "__main__":                 # python -m hkp.views: write the working behind each company's view
    out = ROOT / "research" / "company_views.csv"
    company_views().rename_axis("asset").to_csv(out, float_format="%.2f")
    print(f"Written: {out}")
