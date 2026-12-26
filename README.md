# Higher-risk Hong Kong portfolio (EFI CA4)

Picks weights for ten Hong Kong-listed assets, then tests whether the method holds up. Educational only, not
investment advice.

## Results

From `python run.py` on 26 December 2026, using the saved prices. Weights use data to 26 December 2025. The historical
test covers 12 January 2018 to 26 December 2025 (416 weeks). The 2026 holdout has not been opened.

**In short:** the portfolio passes 4 of 6 checks. It beat the Tracker Fund, but equal weights had a better Sharpe ratio,
so we cannot claim that the optimiser helps.

### Weights

| | Weight | Share of risk | Expected return |
|---|---|---|---|
| CSOP Hang Seng TECH ETF | 15.0% | 18.7% | 9.0% |
| HKEX | 25.0% | 35.4% | 10.0% |
| Sun Hung Kai Properties | 5.0% | 3.3% | 5.5% |
| HSBC | 5.0% | 2.1% | 6.2% |
| AIA | 25.0% | 30.9% | 10.8% |
| Link REIT | 10.0% | 7.1% | 5.9% |
| SPDR Gold Shares | 5.0% | 0.4% | 3.6% |
| ChinaAMC Bitcoin ETF | 5.0% | 1.9% | 4.1% |
| ABF HK Bond Index Fund | 5.0% | 0.1% | 3.7% |
| HKD cash | 0.0% | 0.0% | 3.2% |

Expected return 8.3% a year, volatility 23.2%. HKEX and AIA are half the money and about two thirds of the risk. Bitcoin is at
its 5% limit only because the higher-return assets are already full; at 75% trust in our views it drops to zero.

### Bear, base and bull cases

Return a year over 4 years, from 10,000 simulations. The middle is our blended estimate and the spread comes from
2015-2025 prices.

| | 1 in 20 worst | Bear (1 in 4) | Base (median) | Bull (1 in 4) | 1 in 20 best | Chance of a loss |
|---|---|---|---|---|---|---|
| CSOP Hang Seng TECH ETF | -17.0% | -2.6% | 8.5% | 21.2% | 43.6% | 30.4% |
| HKEX | -17.2% | -2.3% | 9.2% | 22.8% | 46.2% | 30.2% |
| Sun Hung Kai Properties | -12.3% | -2.2% | 5.2% | 13.1% | 25.8% | 32.0% |
| HSBC | -14.2% | -2.4% | 6.0% | 14.9% | 29.3% | 31.9% |
| AIA | -9.7% | 1.5% | 10.6% | 20.1% | 35.6% | 21.4% |
| Link REIT | -11.9% | -2.0% | 5.7% | 13.9% | 26.6% | 30.6% |
| SPDR Gold Shares | -7.6% | -1.4% | 3.5% | 8.7% | 16.7% | 31.1% |
| ChinaAMC Bitcoin ETF | -44.1% | -19.8% | 2.7% | 33.7% | 92.5% | 46.8% |
| ABF HK Bond Index Fund | -0.5% | 2.0% | 3.7% | 5.5% | 8.0% | 7.2% |
| HKD cash | 3.2% | 3.2% | 3.2% | 3.2% | 3.2% | 0.0% |
| Our portfolio | -9.7% | 0.4% | 7.9% | 16.0% | 29.1% | 23.8% |
| Equal weights | -7.2% | 0.3% | 6.0% | 11.8% | 21.3% | 23.9% |

![Bell curve of simulated returns for each asset](docs/bell_curves.png)

The ranges cover market swings only, not the chance that a base case is wrong.

### Pass marks set in advance

| | Check | Result | Needed | Verdict |
|---|---|---|---|---|
| 1 | Volatility stays near the cap | 20.3% | at most 30.0% | PASS |
| 2 | Sharpe beats equal weights | 0.50 vs 0.61 | higher | FAIL |
| 3 | Sharpe beats the Tracker Fund | 0.50 vs 0.07 | higher | PASS |
| 4 | Beats random portfolios (p-value) | 0.037 | at most 0.05 | PASS |
| 5 | Survives having tried 6 settings (DSR) | 0.54 | at least 0.95 | FAIL |
| 6 | 1-in-20 bad year, worst fall | -29.6% | no worse than -45.0% | PASS |

### Historical test against simple alternatives

| | Return a year | Volatility | Sharpe | Worst fall | Average of worst 5% of weeks | Beta |
|---|---|---|---|---|---|---|
| Optimised | 10.6% | 20.3% | 0.50 | -46.5% | -6.0% | 0.87 |
| Equal weights | 10.9% | 15.9% | 0.61 | -31.3% | -4.5% | 0.61 |
| Tracker Fund | 1.2% | 21.5% | 0.07 | -48.2% | -6.3% | 1.00 |

Sharpe is return above cash (2% a year) per unit of volatility. Beta is the average move for each 1% move in the
Tracker Fund. This test uses price history only, never our return views.

### Each asset on its own

| | Return a year | Volatility | Sharpe | Worst fall | Average of worst 5% of weeks | Beta |
|---|---|---|---|---|---|---|
| CSOP Hang Seng TECH ETF | -2.4% | 34.4% | 0.04 | -73.6% | -9.2% | 1.37 |
| HKEX | 9.0% | 33.3% | 0.36 | -60.5% | -9.6% | 1.28 |
| Sun Hung Kai Properties | 0.6% | 23.1% | 0.05 | -39.7% | -6.7% | 0.66 |
| HSBC | 11.2% | 24.2% | 0.48 | -63.0% | -7.4% | 0.62 |
| AIA | 4.7% | 30.4% | 0.24 | -52.3% | -8.4% | 1.11 |
| Link REIT | -3.8% | 23.7% | -0.13 | -60.5% | -7.5% | 0.55 |
| SPDR Gold Shares | 16.0% | 14.4% | 0.96 | -21.0% | -3.9% | 0.11 |
| ChinaAMC Bitcoin ETF | 22.8% | 64.5% | 0.61 | -81.4% | -19.7% | 0.33 |
| ABF HK Bond Index Fund | 2.4% | 5.7% | 0.09 | -15.9% | -1.8% | 0.03 |
| HKD cash | 2.0% | 0.0% | n/a | 0.0% | 0.0% | 0.00 |

Same weeks, before trading costs. Before their own prices begin, TECH, bitcoin and the bond fund use stand-ins.

### Stress tests

| | Type | 1x | 1.3x | 1.5x |
|---|---|---|---|---|
| AI crash | assumed | -23.0% | -30.0% | -34.6% |
| US-China shock | assumed | -24.4% | -31.7% | -36.6% |
| Rates up 1% | assumed | -10.7% | -14.0% | -16.1% |
| China crash 2015-16 | real episode | -21.8% | -29.5% | -34.6% |
| Trade war 2018 | real episode | -20.0% | -27.2% | -32.1% |
| Covid 2020 | real episode | -21.4% | -28.1% | -32.6% |
| HK slump 2021-22 | real episode | -44.5% | -60.6% | -71.4% |

### Borrowing

| | Return a year | Volatility | Sharpe | Worst fall | Average of worst 5% of weeks | Margin call |
|---|---|---|---|---|---|---|
| 1x | 10.6% | 20.3% | 0.50 | -46.5% | -6.0% | no |
| 1.3x | 11.5% | 26.5% | 0.47 | -57.3% | -7.8% | no |
| 1.5x | 11.8% | 30.6% | 0.45 | -63.4% | -9.1% | no |

### Other checks

| | Return a year | Volatility | Sharpe | Worst fall | Average of worst 5% of weeks |
|---|---|---|---|---|---|
| As tested | 10.6% | 20.3% | 0.50 | -46.5% | -6.0% |
| Trading costs doubled | 10.4% | 20.3% | 0.49 | -46.6% | -6.0% |
| Weights one week late | 10.2% | 20.3% | 0.48 | -46.6% | -6.0% |

| | Weeks of history | Pull towards neutral | Sharpe | Chosen |
|---|---|---|---|---|
| 1 | 104 | 50% | 0.45 |  |
| 2 | 104 | 75% | 0.45 |  |
| 3 | 104 | 100% | 0.38 |  |
| 4 | 156 | 50% | 0.44 |  |
| 5 | 156 | 75% | 0.50 | yes |
| 6 | 156 | 100% | 0.40 |  |

| | Value |
|---|---|
| Chance of losing money in a year | 32.7% |
| Middle outcome | 9.7% |
| 1-in-20 bad year, return | -20.2% |
| 1-in-20 bad year, worst fall | -29.6% |

The one-year outcomes re-deal the returns of the historical test.

## Where the expected returns come from

**1. Our view** of each company, in percent a year: income + growth + valuation.

| | Income | Growth | Valuation | Our view | Valuation measure |
|---|---|---|---|---|---|
| HSBC | 4.8 | +3.3 | -2.0 | **6.1%** | Price / book: 1.55 now, 0.92 median |
| AIA | 2.7 | +7.8 | +2.0 | **12.5%** | Price / embedded value: 1.16 now, 1.41 median |
| HKEX | 3.9 | +3.4 | +2.0 | **9.3%** | Price / earnings: 22.87 now, 29.02 median |
| Sun Hung Kai Properties | 3.7 | +1.8 | -1.1 | **4.4%** | Price / book: 0.49 now, 0.45 median |
| Link REIT | 6.5 | +0.0 | -1.2 | **5.2%** | Price / net assets: 0.69 now, 0.62 median |

- **Growth** = return on equity x share of profit kept + buy-backs as a percentage of market value. Link REIT pays out
  all its income, so we assume no growth.
- **Valuation** closes half the gap to the 5-year median over 4 years, at most 2 points a year. This rule is our judgement.
- TECH (6.7%), gold (2.9%), bitcoin (3.0%), bonds (3.7%) and cash (3.2%) use the base cases in notebook 1. TECH's growth
  and bitcoin's figure are judgements.

**2. The market's return** for the same risk: 3.8% risk-free + beta x 5.0% (CAPM).

**3. A blend**, in the style of Black-Litterman. We trust both sides equally. The full model starts from market sizes,
which does not suit a mix of single shares, gold and bitcoin.

| | Beta | Market's return | Our view | Blend used |
|---|---|---|---|---|
| CSOP Hang Seng TECH ETF | 1.49 | 11.3% | 6.7% | 9.0% |
| HKEX | 1.38 | 10.8% | 9.3% | 10.0% |
| Sun Hung Kai Properties | 0.55 | 6.6% | 4.4% | 5.5% |
| HSBC | 0.48 | 6.2% | 6.1% | 6.2% |
| AIA | 1.07 | 9.2% | 12.5% | 10.8% |
| Link REIT | 0.54 | 6.5% | 5.2% | 5.9% |
| SPDR Gold Shares | 0.11 | 4.4% | 2.9% | 3.6% |
| ChinaAMC Bitcoin ETF | 0.26 | 5.2% | 3.0% | 4.1% |
| ABF HK Bond Index Fund | 0.03 | 3.7% | 3.7% | 3.7% |
| HKD cash | 0.00 | 3.2% | 3.2% | 3.2% |

### What if we trust our views more or less?

| | 25% | 50% | 75% |
|---|---|---|---|
| CSOP Hang Seng TECH ETF | 20.0% | 15.0% | 15.0% |
| HKEX | 25.0% | 25.0% | 25.0% |
| Sun Hung Kai Properties | 5.0% | 5.0% | 5.0% |
| HSBC | 5.0% | 5.0% | 5.0% |
| AIA | 20.0% | 25.0% | 25.0% |
| Link REIT | 10.0% | 10.0% | 10.0% |
| SPDR Gold Shares | 5.0% | 5.0% | 5.0% |
| ChinaAMC Bitcoin ETF | 5.0% | 5.0% | 0.0% |
| ABF HK Bond Index Fund | 5.0% | 5.0% | 10.0% |
| HKD cash | 0.0% | 0.0% | 0.0% |
| Expected return | 8.5% | 8.3% | 8.2% |
| Volatility | 23.3% | 23.2% | 22.9% |

### Cross-check: what growth does today's price need?

A reverse discounted cash flow. It is the growth each share needs, if it lasted forever, to earn the market's return.

| | Our growth | Growth the price needs |
|---|---|---|
| HSBC | 3.3% | 1.4% |
| AIA | 7.8% | 6.5% |
| HKEX | 3.4% | 6.9% |
| Sun Hung Kai Properties | 1.8% | 2.9% |
| Link REIT | 0.0% | 0.0% |

Ours is above for HSBC and AIA, and below for HKEX and Sun Hung Kai.

### Why not use past averages?

They depend too much on the dates chosen. The same simulation with the middle taken from history gives bitcoin about
65.0% a year:

| | 1 in 20 worst | Bear (1 in 4) | Base (median) | Bull (1 in 4) | 1 in 20 best | Chance of a loss |
|---|---|---|---|---|---|---|
| CSOP Hang Seng TECH ETF | -20.4% | -6.7% | 4.0% | 16.2% | 37.6% | 40.2% |
| HKEX | -16.5% | -1.5% | 10.1% | 23.8% | 47.5% | 28.3% |
| Sun Hung Kai Properties | -14.8% | -4.9% | 2.2% | 9.9% | 22.3% | 41.8% |
| HSBC | -10.5% | 1.8% | 10.6% | 19.9% | 35.0% | 20.8% |
| AIA | -12.1% | -1.1% | 7.7% | 17.0% | 32.0% | 28.0% |
| Link REIT | -15.1% | -5.5% | 1.8% | 9.8% | 22.0% | 43.6% |
| SPDR Gold Shares | 0.2% | 7.0% | 12.3% | 17.9% | 26.6% | 4.7% |
| ChinaAMC Bitcoin ETF | -10.2% | 28.9% | 65.0% | 114.7% | 209.2% | 8.6% |
| ABF HK Bond Index Fund | -1.4% | 1.1% | 2.8% | 4.5% | 7.0% | 13.8% |
| HKD cash | 2.0% | 2.0% | 2.0% | 2.0% | 2.0% | 0.0% |
| Our portfolio | -6.0% | 4.5% | 12.2% | 20.7% | 34.3% | 13.7% |
| Equal weights | 0.5% | 8.6% | 14.7% | 21.1% | 31.3% | 4.4% |

### Changed after seeing results

We had already seen the 2018-2025 results when we replaced placeholder views and past returns with this method. The
historical test never used the views and works as before, so its results did not change. The pass marks are also unchanged.

## Source check

On 26 December 2026 Claude, an AI, compared the 256 rows in `research/inputs.csv` with their sources. The `checked` column
shows the result for each. Most were found by an automated search for the number, and unclear tables were read by eye.
**A person should still check any figure before quoting it.**

| Result | Rows |
|---|---|
| Number found in its source | 231 |
| Number found in another source | 8 |
| Partly confirmed | 9 |
| Not found | 7 |
| Not applicable | 1 |

Not found: the fees of the bitcoin, ether and S&P 500 funds, a broker's P/E for Hang Seng TECH, CLP's Hong Kong earnings
and two Exchange Fund totals. Only the bitcoin fee (1.46%) affects the portfolio, and only slightly.

## Economy figures

Taken from our research brief (data to 25 December 2026) and CA4 research notes. Unless noted, growth is on a year
earlier. Check each figure at its source before quoting it.

**Stage: uneven expansion, no confirmed peak.** This is our judgement, not an official date.

| Area | Measure | Figure | Source |
|---|---|---|---|
| Growth | Real GDP, Q3 2026 | +5.2% | C&SD |
| Growth | Real GDP, Q2 2026 on the quarter | -0.7% | Government Economist |
| Growth | Government forecast, 2026 | 4.8% | HKSAR Government |
| Growth | Forecasts for 2027 | 2.5% / 2.8% / 3.5% | ADB / IMF / AMRO |
| Growth | Government assumption, 2027-30 | 3.0% a year | Budget 2026-27 |
| Growth | Potential growth | about 2.25% | IMF |
| Trade | Goods exports, Q3 | +30.3% | HKSAR Government |
| Trade | Service exports, Q3 | +4.3% | HKSAR Government |
| Trade | AI-related goods exports, value | +81.4% | Government Economist |
| Trade | AI-related share of goods exports, Q3 | 75% | Government Economist |
| Investment | Private investment, Q3 | +11.6% | HKSAR Government |
| Investment | Construction net output, Q2 | -17.9% | Government Economist |
| Consumers | Shop sales volume, October | -1.7% | C&SD |
| Consumers | Visitors, January to October | 45.8 million (+11.6%) | C&SD |
| Jobs | Unemployment, September to November | 3.8% | C&SD |
| Prices | Underlying inflation, November | 2.1% | C&SD |
| Property | Home prices, October | +8.2% | Rating and Valuation Department |
| Property | Home rents, October | +6.7% | Rating and Valuation Department |
| Rates | Base Rate, from 10 December | 4.5% | HKMA |
| Rates | Fed median, end of 2027 / 2028 / 2029 | 4.6% / 4.1% / 3.6% | Federal Reserve |
| Rates | 5-year government bond yield, December | 3.8% (2.2% in March) | HKMA tender |
| Banks | Problem loans, end of 2025 / latest | 2.01% / 1.75% | HKMA |
| Banks | Credit relative to GDP | 38.4% below trend | HKMA |
| Shares | Hang Seng Index, end of November | 22,902, about 16% below end of January | HKMA |
| Industry | Finance, share of GDP / jobs | 26.2% / 7.2% | C&SD |
| Social | Aged 65 or over, 2026 / 2046 | 26% / about 36% (projections) | C&SD |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate            # Mac: source .venv/bin/activate
pip install -r requirements.txt
python run.py --demo              # simulated prices, checks that it works
python -m pytest -q               # 44 tests, about a minute
```

Then, in this order:

1. Agree the views, limits and `shocks` in `config.yaml`. `python -m hkp.views` writes the working for each company to
   `research/company_views.csv`.
2. Read the pass marks in `prereg.yaml`, then commit both files. The commit time shows you set them first.
3. `python run.py` downloads real prices and writes `outputs/report.md` plus five charts.
4. When nothing else will change, run `python run.py --holdout` once to test 2026.

Prices are saved in `data/`, so everyone gets the same numbers. `--refresh` downloads them again.

`1_expected_returns.ipynb` explains each asset. Its company estimates have been replaced by `hkp/views.py`. Its inputs and sources are in `research/inputs.csv`. To rerun
it, also `pip install jupyter`.

## What it does

1. **Estimates** each asset's risk from weekly prices, and its expected return by blending our view with the market's.
2. **Optimises**: highest expected return with volatility at or below 25%, inside the limits in `config.yaml`.
3. **Tests** by choosing weights every 13 weeks using past data only, then holding them through unseen weeks.
   The report shows return, volatility, Sharpe, worst fall and beta for the portfolio and for each asset.
4. **Stress tests** the final weights against three assumed shocks and four real episodes, at 1x, 1.3x and 1.5x.

## Borrowed from quant-research

| Idea there | Here |
|---|---|
| Pre-registration | Pass marks in `prereg.yaml` |
| Locked holdout | 2026 stays closed until `--holdout`, and each opening is logged |
| Walk-forward | Weights chosen on the past only |
| Trial counting, deflated Sharpe | All six settings count against the result |
| Permutation test | 1,000 random portfolios with the same limits |
| Cost x2 and one-bar delay | Doubled costs and weights one week late |
| Block Monte Carlo, leverage sweep | One-year outcomes, and 1x to 1.5x with margin calls |

## Likely questions

- **Why these weights?** They give the highest expected return our views allow within the 25% volatility cap and the
  limits. Limits often decide the answer: check which holdings sit at their minimum or maximum and explain those limits.
- **What if a check says FAIL?** Report it. "The optimiser did not beat random portfolios, so our case rests on asset
  choice and limits" is a sound conclusion. Do not change settings until everything passes.
- **What does the backtest prove?** Whether the method works, not that these exact weights will. It uses price history
  only, because today's views were not known then.
- **Why no leverage?** Compare the 1x and 1.5x rows in the report and the stress chart.

## Known limits

- Assets were chosen today, which flatters the past (survivorship bias).
- Before listing, tech uses KWEB and bitcoin uses BTC-USD. Yahoo has the bond fund (2819.HK) only from
  April 2024, so 3141.HK (Asia USD investment-grade bonds) stands in before that. The match is weak.
- Average cash and borrowing rates are assumed. Taxes on dividends are ignored.
- Yahoo data is free and sometimes wrong. The run prints a warning for large moves and gaps.
