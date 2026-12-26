# Higher-risk Hong Kong portfolio (EFI CA4)

We tested 18 assets before choosing a portfolio. **Nine passed and nine failed.** The group now picks from the nine.
Educational only, not investment advice.

## Results

All figures use prices and accounts available by 31 December 2025. Returns are a year.

| Asset | Result | Our view | Growth halved | Market's return | 50:50 blend | Why |
|---|---|---|---|---|---|---|
| Lenovo (0992.HK) | **Pass** (reward) | 17.3% | 10.8% | 6.3% | 11.8% | Growth covers its risk, even halved |
| BYD (1211.HK) | **Pass** (reward) | 19.1% | 10.3% | 8.2% | 13.6% | Growth covers its risk, even halved |
| CLP (0002.HK) | **Pass** (reward) | 8.1% | 6.3% | 3.2% | 5.6% | Steady income, very low market risk |
| Link REIT (0823.HK) | **Pass** (reward) | 7.8% | 7.8% | 5.2% | 6.5% | High payout. Assumes payouts stop falling (see below) |
| HSBC (0005.HK) | **Pass** (reward) | 6.9% | 6.2% | 4.9% | 5.9% | Income and buy-backs cover its low market risk |
| Sun Hung Kai Properties (0016.HK) | **Pass** (diversifier) | 5.8% | 4.9% | 5.2% | 5.5% | Misses when growth is halved, but steadies the mix |
| SPDR Gold Shares (2840.HK) | **Pass** (diversifier) | 2.9% | 1.2% | 3.0% | 2.9% | Low return, but steadies the mix |
| HKD cash | **Pass** (diversifier) | 3.1% | 3.1% | 3.1% | 3.1% | Low return, but steadies the mix |
| ABF HK Bond Index Fund (2819.HK) | **Pass** (diversifier) | 2.2% | 2.2% | 2.2% | 2.2% | Low return, but steadies the mix |
| AIA (1299.HK) | Fail | 9.2% | 5.7% | 7.8% | 8.5% | Beats the market return, but not when growth is halved |
| Tencent (0700.HK) | Fail | 9.1% | 4.9% | 9.3% | 9.2% | Just below the market return, and well below when growth is halved |
| Xiaomi (1810.HK) | Fail | 11.9% | 6.0% | 8.1% | 10.0% | Beats the market return, but not when growth is halved |
| Galaxy Entertainment (0027.HK) | Fail | 8.6% | 5.6% | 7.3% | 7.9% | Beats the market return, but not when growth is halved |
| HKEX (0388.HK) | Fail | 4.8% | 3.5% | 9.4% | 7.1% | Pays out 90% of profit, so little growth for a high-risk share |
| Alibaba (9988.HK) | Fail | 6.1% | 3.7% | 10.8% | 8.4% | Too little growth for its risk |
| SMIC (0981.HK) | Fail | 2.4% | 1.2% | 7.8% | 5.1% | Earns only 2.4% on its equity |
| CSOP Hang Seng TECH ETF (3033.HK) | Fail | n/a | n/a | 9.9% | 9.9% | No official figure for its growth |
| ChinaAMC Bitcoin ETF (3042.HK) | Fail | n/a | n/a | 3.8% | 3.8% | No earnings to value, and no own prices before 2024 |

The blend is the return we would use in the portfolio: half our view, half the market's. TECH and bitcoin have no view of ours,
so they show the market's return only.

## What the group needs to decide

1. **Which of the nine to hold, and how much of each.** The limit is 25% in any one asset.
2. **Whether to keep Link REIT.** It passes because we assume its payouts stop falling. They fell 3.8% a year over the three
   years to March 2025. If that continued, our view would be about 4.1%, below the market's 5.2%, and it would miss the
   reward rule.
3. **How much to rely on Lenovo and BYD.** Most of the return above the Hang Seng comes from these two.

### Three example mixes

These only show the trade-off. They are not recommendations and were not optimised.

- **A. Equal weights:** 20% each: HSBC, Link, CLP, Lenovo, BYD
- **B. Steadier:** HSBC 20; Link, CLP, Lenovo, BYD 15 each; gold 10; SHKP, bonds 5 each
- **C. Higher growth:** Lenovo, BYD 25 each; HSBC 20; Link, CLP, gold 10 each

|  | A. Equal weights | B. Steadier | C. Higher growth | Hang Seng (Tracker Fund) |
|---|---|---|---|---|
| Expected return | 8.7% | 7.5% | 9.0% | 7.5% |
| Volatility | 19.9% | 16.7% | 21.6% | 21.5% |
| Beta | 0.62 | 0.53 | 0.65 | 1.00 |
| Bear | 1.6% | 1.7% | 1.2% | 0.3% |
| Bull | 15.8% | 13.4% | 16.9% | 14.5% |
| Chance of a loss | 20.2% | 19.4% | 21.3% | 24.2% |
| China crash 2015-16 | -25.2% | -22.3% | -28.8% | -31.6% |
| Trade war 2018 | -6.1% | -8.1% | -9.5% | -22.7% |
| Covid 2020 | -23.3% | -20.3% | -22.9% | -20.9% |
| HK slump 2021-22 | -21.2% | -18.1% | -20.5% | -48.2% |

Bear, bull and chance of a loss come from 10,000 simulations over four years. The four episodes replay real returns. Past
figures flatter the mixes, because we picked the companies knowing how they did.

## Pass rules

Set and committed in `prereg.yaml` before these results were worked out.

| Rule | Test |
|---|---|
| Evidence (everyone) | The figures behind the return are in official documents, and its own price history covers the 2021-22 slump |
| Reward | Our view is above the market's return for its risk |
| Robustness | Still above after halving our growth estimate |
| Diversification | For assets that miss reward or robustness: moving 10% of the mix into it lowers volatility in at least 95% of 1,000 resamples, and makes the 2021-22 loss smaller |

An asset passes with evidence plus either reward and robustness, or diversification.

**Do the results depend on our settings?** We changed the risk-free rate (3.1%), the market premium (1 point up or down), the
start of the beta period (2018 or 2023) and the slice size (5% or 20%), one at a time. No asset moved between pass and fail.

## How each return is worked out

**Our view = income + growth**

- **Income:** dividends / share price on 31 December 2025.
- **Growth:** return on equity x share of profit kept + buy-backs / market value.

| Company | Income | Return on equity | Share of profit kept | Growth | Our view |
|---|---|---|---|---|---|
| Lenovo | 4.2% | 23.8% | 55% | 13.1% | 17.3% |
| BYD | 1.5% | 24.8% | 70% | 17.5% | 19.1% |
| CLP | 4.5% | 11.3% | 32% | 3.6% | 8.1% |
| Link REIT | 7.8% | n/a | 0% | 0.0% | 7.8% |
| HSBC | 5.5% | 13.6% | -19% | 1.4% | 6.9% |
| Sun Hung Kai Properties | 4.0% | 3.6% | 50% | 1.8% | 5.8% |
| AIA | 2.2% | 14.8% | 38% | 7.0% | 9.2% |
| Tencent | 0.8% | 21.8% | 29% | 8.3% | 9.1% |
| Xiaomi | 0.0% | 13.4% | 86% | 11.9% | 11.9% |
| Galaxy Entertainment | 2.6% | 11.9% | 50% | 6.0% | 8.6% |
| HKEX | 2.3% | 24.8% | 10% | 2.5% | 4.8% |
| Alibaba | 1.4% | 13.0% | 8% | 4.7% | 6.1% |
| SMIC | 0.0% | 2.4% | 100% | 2.4% | 2.4% |

A negative share kept means the company paid out more than it earned. HSBC's dividend includes a one-off $0.21, and
Alibaba's a one-off $0.12. Link pays out all its income, so we assume no growth. Gold is 2.0% inflation + 1.3% long-run real
return - 0.4% fee. Bonds use the 5-year government yield less the fund's fee. Cash is one-month HIBOR.

**Market's return = 2.5% risk-free + beta x 5.0%** (capital asset pricing model). Beta uses weekly returns from 2021 to 2025.
Bonds and cash use their yield instead.

**The 50:50 blend** follows the idea of Black-Litterman: start from the market's return and move towards our view.

## Risk of each asset

Past figures cover January 2018 to December 2025 (Xiaomi from July 2018, Alibaba from December 2019). Bear, base and bull are
the 25th, 50th and 75th percentile of 10,000 simulated four-year outcomes, centred on the blend.

| Asset | Return a year | Volatility | Sharpe | Worst fall | Beta | Bear | Base | Bull |
|---|---|---|---|---|---|---|---|---|
| Lenovo | 14.7% | 39.6% | 0.49 | -46.9% | 0.77 | -2.1% | 11.3% | 26.8% |
| BYD | 19.6% | 47.0% | 0.57 | -50.2% | 1.15 | -3.9% | 13.2% | 33.3% |
| CLP | 2.6% | 15.5% | 0.12 | -38.0% | 0.14 | 1.1% | 5.9% | 10.5% |
| Link REIT | -3.8% | 23.7% | -0.13 | -60.5% | 0.54 | -1.4% | 6.3% | 14.6% |
| HSBC | 11.2% | 24.2% | 0.48 | -63.0% | 0.48 | -2.7% | 5.7% | 14.6% |
| Sun Hung Kai Properties | 0.6% | 23.1% | 0.05 | -39.7% | 0.55 | -2.2% | 5.2% | 13.1% |
| SPDR Gold Shares | 16.0% | 14.4% | 0.96 | -21.0% | 0.11 | -2.1% | 2.8% | 8.0% |
| HKD cash | 2.0% | 0.0% | n/a | 0.0% | 0.00 | 3.1% | 3.1% | 3.1% |
| ABF HK Bond Index Fund | 2.4% | 5.7% | 0.09 | -15.9% | 0.03 | 0.5% | 2.2% | 3.9% |
| AIA | 4.7% | 30.4% | 0.24 | -52.3% | 1.07 | -0.6% | 8.2% | 17.6% |
| Tencent | 5.8% | 34.3% | 0.28 | -72.5% | 1.37 | -2.1% | 9.0% | 20.8% |
| Xiaomi | 8.4% | 42.2% | 0.35 | -73.9% | 1.13 | -6.1% | 9.8% | 28.7% |
| Galaxy Entertainment | -3.8% | 37.8% | 0.03 | -61.5% | 0.97 | -3.4% | 7.9% | 19.9% |
| HKEX | 9.0% | 33.3% | 0.36 | -60.5% | 1.38 | -4.9% | 6.3% | 19.5% |
| Alibaba | -4.8% | 45.6% | 0.07 | -79.3% | 1.67 | -6.5% | 7.9% | 25.2% |
| SMIC | 24.3% | 55.0% | 0.62 | -65.9% | 1.06 | -11.4% | 4.0% | 23.2% |
| CSOP Hang Seng TECH ETF | -2.4% | 34.4% | 0.04 | -73.6% | 1.49 | -1.8% | 9.4% | 22.3% |
| ChinaAMC Bitcoin ETF | 22.8% | 64.5% | 0.61 | -81.4% | 0.26 | -20.0% | 2.4% | 33.3% |

![Bell curve of simulated returns for each asset](docs/bell_curves.png)

**Are the ranges realistic?** For each year from 2018 to 2025 we simulated a range from earlier prices only, then compared it
with what happened. The real result fell inside the 90% range 93% of the time (129 cases), and inside the 50% range 40% of
the time. The wide range held up. The bear-to-bull range is somewhat too narrow.

### Stress tests: real episodes

| Asset | China crash 2015-16 | Trade war 2018 | Covid 2020 | HK slump 2021-22 |
|---|---|---|---|---|
| Lenovo | -46.3% | 11.1% | -35.9% | -38.7% |
| BYD | -40.6% | -31.3% | -23.1% | -33.4% |
| CLP | 0.2% | 11.2% | -15.2% | -20.4% |
| Link REIT | -0.7% | 5.3% | -22.6% | -26.4% |
| HSBC | -33.4% | -25.6% | -21.9% | -4.7% |
| Sun Hung Kai Properties | -37.0% | -25.1% | -21.2% | -20.4% |
| SPDR Gold Shares | 4.7% | -8.7% | -3.0% | -6.4% |
| HKD cash | 1.4% | 1.5% | 0.3% | 3.4% |
| ABF HK Bond Index Fund | 1.3% | -2.5% | -5.5% | -14.6% |
| AIA | -26.8% | -9.5% | -25.0% | -41.0% |
| Tencent | -14.4% | -44.7% | -9.9% | -71.9% |
| Xiaomi | n/a | n/a | -23.3% | -71.5% |
| Galaxy Entertainment | -36.9% | -35.2% | -30.5% | -47.0% |
| HKEX | -44.4% | -27.8% | -21.2% | -60.5% |
| Alibaba | n/a | n/a | -17.0% | -76.0% |
| SMIC | -27.0% | -47.9% | -21.2% | -41.5% |
| CSOP Hang Seng TECH ETF | -25.7% | -40.0% | -23.4% | -73.6% |
| ChinaAMC Bitcoin ETF | 62.9% | -41.9% | -30.7% | -62.7% |
| Tracker Fund (Hang Seng) | -31.6% | -22.7% | -20.9% | -48.2% |

n/a means it was not yet listed.

### Diversification test

Effect of moving 10% of an equal mix of the five reward passers into each asset. In the third column, plus means a smaller loss.

| Asset | Change in volatility | Lower volatility in | Effect on 2021-22 result | Result |
|---|---|---|---|---|
| Sun Hung Kai Properties | -0.5 pts | 100% of resamples | +0.3 pts | Diversifies |
| SPDR Gold Shares | -1.7 pts | 100% of resamples | +1.6 pts | Diversifies |
| HKD cash | -2.0 pts | 100% of resamples | +2.3 pts | Diversifies |
| ABF HK Bond Index Fund | -1.9 pts | 100% of resamples | +0.8 pts | Diversifies |
| AIA | -0.0 pts | 49% of resamples | -1.9 pts | Does not |
| Tencent | +0.1 pts | 34% of resamples | -7.0 pts | Does not |
| Xiaomi | +0.4 pts | 1% of resamples | -6.9 pts | Does not |
| Galaxy Entertainment | -0.1 pts | 60% of resamples | -2.2 pts | Does not |
| HKEX | +0.2 pts | 24% of resamples | -4.8 pts | Does not |
| Alibaba | +0.6 pts | 2% of resamples | -7.6 pts | Does not |
| SMIC | +0.9 pts | 0% of resamples | -1.5 pts | Does not |
| CSOP Hang Seng TECH ETF | +0.3 pts | 3% of resamples | -7.6 pts | Does not |
| ChinaAMC Bitcoin ETF | +0.4 pts | 16% of resamples | -3.2 pts | Does not |

## The 2026 test

Assets were chosen with fixed rules using only prices and accounts available by 31 December 2025. Some 2026 price moves had
been seen before the rules were written, but they were not used. No portfolio has been tested on 2026 yet.

Next steps, in order:

1. The group chooses the assets and weights.
2. We put them in `config.yaml`, set the assumed shocks for the new companies and rerun the stress tests.
3. We commit the final settings, then run `python run.py --holdout` once and report the result, good or bad.

## Limits

- **Risk is measured, returns are reasoned.** With 40% volatility and eight years of data, an average return is uncertain by
  about 14 points either way. No test can prove that Lenovo will earn 11.8%.
- **One year of accounts.** Growth uses the latest full-year results at the time. A very good or bad year changes the view.
- **Hindsight.** We tested companies that are well known today, which flatters their past.
- **Stand-ins.** TECH, gold, bitcoin and bonds use a similar asset for weeks before their own prices are available. The bond
  fund's stand-in is a weak match and is riskier than the fund.
- **Weights.** An earlier test of our optimiser had a worse Sharpe ratio than equal weights (0.50 against 0.61), so we will
  show equal weights beside the final portfolio.
- **Costs and currency.** Asset results are before trading costs. Tencent, Xiaomi, BYD and Alibaba report in yuan.

## Sources

- `research/inputs_2025.csv`: every figure used here, with its date and source. Claude, an AI, collected them from
  company results. HKEX, AIA and HSBC's total buy-backs were read from search extracts of the official releases, not the
  full documents. Share prices, exchange rates and SMIC's share count are from Yahoo. The market premium and gold's long-run
  return use data to the end of 2025 but were published in early 2026. **A person should check a figure before quoting it.**
- `research/asset_tests.csv`: the full results.
- `docs/economy.md`: the Hong Kong economy figures.

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate            # Mac: source .venv/bin/activate
pip install -r requirements.txt
python run.py --demo              # simulated prices, checks that it works
python run.py                     # downloads prices the first time (still the old draft portfolio)
python -m hkp.screen              # the 18 asset tests above
python -m pytest -q               # 47 tests
```

`config.yaml` still holds the old draft portfolio, so ignore the weights from `run.py` until the group has chosen.
