# Higher-risk Hong Kong portfolio (EFI CA4)

Picks weights for ten Hong Kong-listed assets, then tests whether the method holds up. Educational only, not
investment advice.

## Results

From `python run.py` on 26 December 2026, using the saved prices. Weights use data to 26 December 2025. The test covers
12 January 2018 to 26 December 2025 (416 weeks). The 2026 holdout has not been opened.

**In short:** the portfolio passes 4 of 6 checks. It beat the Tracker Fund, but equal weights had a better Sharpe ratio,
so we cannot claim that the optimiser helps.

> **The weights are provisional.** They use the placeholder views in `config.yaml`, not the researched base cases from
> notebook 1. The historical test does not use the views.

### Pass marks set in advance

| | Check | Result | Needed | Verdict |
|---|---|---|---|---|
| 1 | Volatility stays near the cap | 20.3% | at most 30.0% | PASS |
| 2 | Sharpe beats equal weights | 0.50 vs 0.61 | higher | FAIL |
| 3 | Sharpe beats the Tracker Fund | 0.50 vs 0.07 | higher | PASS |
| 4 | Beats random portfolios (p-value) | 0.037 | at most 0.05 | PASS |
| 5 | Survives having tried 6 settings (DSR) | 0.54 | at least 0.95 | FAIL |
| 6 | 1-in-20 bad year, worst fall | -29.6% | no worse than -45.0% | PASS |

### Weights

| | Weight | Share of risk | Expected return |
|---|---|---|---|
| CSOP Hang Seng TECH ETF | 15.0% | 22.8% | 12.4% |
| HKEX | 25.0% | 42.1% | 12.7% |
| Sun Hung Kai Properties | 5.0% | 3.7% | 8.5% |
| HSBC | 25.0% | 16.4% | 13.0% |
| AIA | 5.0% | 6.4% | 10.5% |
| Link REIT | 5.0% | 4.0% | 7.5% |
| SPDR Gold Shares | 10.0% | 1.6% | 9.3% |
| ChinaAMC Bitcoin ETF | 5.0% | 2.9% | 22.9% |
| ABF HK Bond Index Fund | 5.0% | 0.1% | 4.2% |
| HKD cash | 0.0% | 0.0% | 2.9% |

Portfolio: expected return 11.9% a year, volatility 19.4%.

### Expected return a year

| Asset | Ticker | Placeholder view | Used by the optimiser | Researched low | Researched base | Researched high |
|---|---|---|---|---|---|---|
| CSOP Hang Seng TECH ETF | 3033.HK | 11.0% | 12.4% | -0.3% | 6.7% | 11.7% |
| HKEX | 0388.HK | 11.0% | 12.7% | 0.4% | 8.4% | 12.4% |
| Sun Hung Kai Properties | 0016.HK | 8.5% | 8.5% | 1.7% | 5.6% | 10.2% |
| HSBC | 0005.HK | 9.0% | 13.0% | 4.3% | 7.3% | 10.8% |
| AIA | 1299.HK | 9.5% | 10.5% | 4.2% | 11.2% | 13.2% |
| Link REIT | 0823.HK | 8.0% | 7.5% | 1.5% | 5.2% | 9.0% |
| SPDR Gold Shares | 2840.HK | 5.0% | 9.3% | -0.4% | 2.9% | 5.6% |
| ChinaAMC Bitcoin ETF | 3042.HK | 15.0% | 22.9% | -21.6% | 3.0% | 17.2% |
| ABF HK Bond Index Fund | 2819.HK | 3.5% | 4.2% | 2.7% | 3.7% | 4.6% |
| HKD cash | - | 3.0% | 2.9% | 2.2% | 3.2% | 3.8% |

"Used by the optimiser" is half the placeholder view and half market history. The researched columns come from
`research/expected_returns.csv`.

### Portfolio against simple alternatives

| | Return a year | Volatility | Sharpe | Worst fall | Average of worst 5% of weeks | Beta |
|---|---|---|---|---|---|---|
| Optimised | 10.6% | 20.3% | 0.50 | -46.5% | -6.0% | 0.87 |
| Equal weights | 10.9% | 15.9% | 0.61 | -31.3% | -4.5% | 0.61 |
| Tracker Fund | 1.2% | 21.5% | 0.07 | -48.2% | -6.3% | 1.00 |

Sharpe is return above cash (2% a year) per unit of volatility. Beta is the average move for each 1% move in the
Tracker Fund.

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

### Does it break easily?

| | Return a year | Volatility | Sharpe | Worst fall | Average of worst 5% of weeks |
|---|---|---|---|---|---|
| As tested | 10.6% | 20.3% | 0.50 | -46.5% | -6.0% |
| Trading costs doubled | 10.4% | 20.3% | 0.49 | -46.6% | -6.0% |
| Weights one week late | 10.2% | 20.3% | 0.48 | -46.6% | -6.0% |

### Settings tried

| | Weeks of history | Pull towards neutral | Sharpe | Chosen |
|---|---|---|---|---|
| 1 | 104 | 50% | 0.45 |  |
| 2 | 104 | 75% | 0.45 |  |
| 3 | 104 | 100% | 0.38 |  |
| 4 | 156 | 50% | 0.44 |  |
| 5 | 156 | 75% | 0.50 | yes |
| 6 | 156 | 100% | 0.40 |  |

### Possible one-year outcomes

| | Value |
|---|---|
| Chance of losing money in a year | 32.7% |
| Middle outcome | 9.7% |
| 1-in-20 bad year, return | -20.2% |
| 1-in-20 bad year, worst fall | -29.6% |

### Stress tests

| | Type | 1x | 1.3x | 1.5x |
|---|---|---|---|---|
| AI crash | assumed | -21.8% | -28.3% | -32.7% |
| US-China shock | assumed | -22.6% | -29.3% | -33.8% |
| Rates up 1% | assumed | -8.3% | -10.8% | -12.4% |
| China crash 2015-16 | real episode | -22.9% | -30.9% | -36.2% |
| Trade war 2018 | real episode | -23.9% | -32.3% | -37.9% |
| Covid 2020 | real episode | -19.8% | -26.0% | -30.2% |
| HK slump 2021-22 | real episode | -36.2% | -49.9% | -59.0% |

### Borrowing

| | Return a year | Volatility | Sharpe | Worst fall | Average of worst 5% of weeks | Margin call |
|---|---|---|---|---|---|---|
| 1x | 10.6% | 20.3% | 0.50 | -46.5% | -6.0% | no |
| 1.3x | 11.5% | 26.5% | 0.47 | -57.3% | -7.8% | no |
| 1.5x | 11.8% | 30.6% | 0.45 | -63.4% | -9.1% | no |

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
python -m pytest -q               # 38 tests, about a minute
```

Then, in this order:

1. In `config.yaml`, replace every `view` with a number your group can defend. **They are placeholders.** Check the
   `shocks` too.
2. Read the pass marks in `prereg.yaml`, then commit both files. The commit time shows you set them first.
3. `python run.py` downloads real prices and writes `outputs/report.md` plus four charts.
4. When nothing else will change, run `python run.py --holdout` once to test 2026.

Prices are saved in `data/`, so everyone gets the same numbers. `--refresh` downloads them again.

`1_expected_returns.ipynb` explains each asset and its expected return. Its inputs and sources are in `research/inputs.csv`. To rerun
it, also `pip install jupyter`.

## What it does

1. **Estimates** each asset's risk from weekly prices, and its expected return from your views plus market history.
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
