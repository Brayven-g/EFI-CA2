# Higher-risk Hong Kong portfolio (EFI CA4)

We tested 25 assets. **Thirteen passed and twelve failed.** The last seven, all staples, were tested in a second round.
The portfolio holds three of them.
Educational only, not investment advice.

**Jump to:** [Weights](#the-portfolio) | [How the weights were chosen](#how-the-weights-were-chosen) | [Portfolio stress tests](#stress-tests) | [Tax and the yuan](#tax-and-the-yuan) |
[Stress tests for each asset](#stress-tests-real-episodes) | [Correlations](#how-the-assets-move-together) | [Checks](#checks) | [2026 test](#the-2026-test) | [Assumptions](#assumptions)

## Results

All figures use prices and accounts available by 31 December 2025. Returns are a year.

| Asset | Result | Our view | Growth halved | Market's return | 50:50 blend | Why |
|---|---|---|---|---|---|---|
| Lenovo (0992.HK) | **Pass** (reward) | 17.3% | 10.8% | 6.3% | 11.8% | Growth covers its risk, even halved |
| BYD (1211.HK) | **Pass** (reward) | 19.1% | 10.3% | 8.2% | 13.6% | Growth covers its risk, even halved |
| CLP (0002.HK) | **Pass** (reward) | 8.1% | 6.3% | 3.2% | 5.6% | Steady income, very low market risk |
| Link REIT (0823.HK) | **Pass** (reward) | 7.8% | 7.8% | 5.2% | 6.5% | High payout, if payouts stop falling. Dropped by the group |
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

### Second round: staples

Added after the first results, to see whether food and household goods companies would steady the portfolio. To avoid picking
winners, we tested every staples company in the Hang Seng Index at 31 December 2025, and committed the list before collecting any
figures. The pass rules did not change, and no result for the first 18 assets moved between pass and fail.

| Asset | Result | Our view | Growth halved | Market's return | 50:50 blend | Why |
|---|---|---|---|---|---|---|
| WH Group (0288.HK) | **Pass** (reward) | 13.5% | 9.6% | 5.0% | 9.2% | Growth covers its risk, but 2024 was a rebound year |
| Nongfu Spring (9633.HK) | **Pass** (reward) | 13.6% | 7.7% | 6.2% | 9.9% | Growth covers its risk. Listed in 2020, so it cannot join a portfolio |
| Hengan (1044.HK) | **Pass** (reward) | 8.8% | 7.2% | 5.2% | 7.0% | Income and growth cover its low market risk |
| Tingyi (0322.HK) | **Pass** (reward) | 6.3% | 6.3% | 4.4% | 5.3% | High payout covers its low market risk |
| China Resources Beer (0291.HK) | Fail | 10.6% | 6.9% | 8.3% | 9.4% | Beats the market return, but not when growth is halved |
| Budweiser APAC (1876.HK) | Fail | 5.6% | 5.7% | 6.8% | 6.2% | Pays out all its profit, so no growth to cover its risk |
| Mengniu Dairy (2319.HK) | Fail | -0.7% | 1.6% | 7.6% | 3.5% | Write-downs cut its 2024 profit to almost nothing |

Budweiser APAC (listed 2019) and Nongfu Spring (listed 2020) are tested on their own shorter history. Only assets with prices from
January 2018 can join a portfolio, so that everything is compared over the same years.

**Treat WH Group with care.** Its profit rose from US$629 million in 2023 to US$1,612 million in 2024. Using the average of the two
years, its blend falls from 9.2% to 6.8%, though it still passes.

### Reading the results

The blend is the return we would use in the portfolio: half our view, half the market's. TECH and bitcoin have no view of ours,
so they show the market's return only.

## The portfolio

The group dropped Link REIT, which passed only because we assumed its payouts would stop falling.

| Asset | Weight | Expected return | Share of risk |
|---|---|---|---|
| Lenovo (0992.HK) | 21% | 11.8% | 32.2% |
| BYD (1211.HK) | 21% | 13.6% | 40.8% |
| HSBC (0005.HK) | 21% | 5.9% | 14.3% |
| CLP (0002.HK) | 12% | 5.6% | 3.1% |
| WH Group (0288.HK) | 5% | 9.2% | 3.7% |
| Tingyi (0322.HK) | 5% | 5.3% | 2.3% |
| Hengan (1044.HK) | 5% | 7.0% | 2.7% |
| Sun Hung Kai Properties (0016.HK) | 0% | 5.5% | 0.0% |
| SPDR Gold Shares (2840.HK) | 5% | 2.9% | 0.7% |
| ABF HK Bond Index Fund (2819.HK) | 5% | 2.2% | 0.2% |
| HKD cash | 0% | 3.1% | 0.0% |

### How the weights were chosen

A program (`hkp/portfolios.py`) follows this rule:

> **Pick the weights with the highest expected return that stay inside every limit.**

- **Expected return** is each weight times that asset's 50:50 blend, added up.
- **Volatility** comes from the assets' weekly returns from January 2018 to December 2025, including how they move together. It is
  a limit only. Past returns are not used to choose the weights.

| Limit | Size | Basis |
|---|---|---|
| Total | 100%, no borrowing | Standard |
| Most in one asset | 25% | Group decision |
| Most volatility | 21.5% (same as the Hang Seng) | Judgement |
| Least in gold and in bonds | 5% each | Group decision |
| Most in Lenovo and BYD together | 50% | Group decision |
| Staples | 5% each in WH Group, Tingyi and Hengan | Group decision |

**Step by step.** You can check this by hand:

1. Gold and bonds get their 5% minimums. That leaves 90%.
2. The rest goes to the highest expected returns first: BYD (13.6%), Lenovo (11.8%) and HSBC (5.9%) each reach the 25% limit. CLP
   (5.6%) is next and gets the last 15%. Volatility is 20.4%, so the volatility limit is not reached.
3. The staples take 15% from those four shares in proportion: 25% becomes 20.8% and 15% becomes 12.5%.
4. Rounded to whole percents: 21%, 21%, 21% and 12%.

**The random-weights check did not choose the weights.** It only tests them afterwards, under [Checks](#checks).

The gold and bond minimums, the 50% limit and the staples were **group decisions made after seeing the 2018-2025 results** and before
testing 2026. The 50% limit changes no weights today.

**Why it does not hold SHKP:** it passed the asset rules, but CLP offers a similar expected return (5.6% against 5.5%) with
smaller swings (16% volatility against 23%).

### What the staples change

| Measure | Before staples | With 15% staples |
|---|---|---|
| Expected return | 8.9% | 8.6% |
| Volatility | 20.4% | 18.9% |
| Chance of a loss over four years | 21.3% | 19.8% |
| Share of risk from Lenovo and BYD | 81% | 73% |
| China crash 2015-16 | -29.7% | -30.3% |
| Trade war 2018 | -10.3% | -12.7% |
| Covid 2020 | -22.9% | -21.4% |
| HK slump 2021-22 | -23.3% | -23.1% |
| US rate rises 2022 | -18.6% | -17.8% |
| US tariffs 2025 | -12.7% | -10.9% |
| Sharpe, 2018-2025 | 0.72 | 0.69 |

**Staples lower the overall swings, but they do not protect us in every crisis.** The portfolio was calmer than before in all 10,000
resamples of 2018-2025, and also in 2015-2017. Yet it would have lost more in 2015-16 and 2018, and its past return for its risk was
slightly lower.

**Why 5% each?** Left to itself, the weight rule puts the whole 15% in WH Group and raises volatility to 21.2%. An equal split does
not lean on one company's rebound year. With WH Group's two-year average profit, the portfolio's expected return is 8.5%.

### Expected results

| A year | High risk | Hang Seng |
|---|---|---|
| Expected return | 8.6% | 7.5% |
| Volatility | 18.9% | 21.5% |
| Beta | 0.60 | 1.00 |
| Return above cash per unit of risk | 0.29 | 0.20 |
| 1 in 20 worst | -8.2% | -9.0% |
| Bear | 1.6% | 0.3% |
| Base | 8.4% | 7.2% |
| Bull | 15.8% | 14.5% |
| 1 in 20 best | 27.2% | 26.5% |
| Chance of a loss | 19.8% | 24.2% |

Bear and bull are the 25th and 75th percentile of 10,000 four-year simulations.

![Bell curves of the portfolio and the Hang Seng](docs/portfolio_bell_curves.png)

### What if we are wrong?

| Expected return if... | High risk |
|---|---|
| Base case | 8.6% |
| 25% trust in our view | 7.0% |
| 75% trust in our view | 10.2% |
| Growth halved | 6.6% |
| Lenovo and BYD only earn the market's return | 6.3% |
| Our view adds nothing | 5.4% |

**The portfolio beats the Hang Seng's 7.5% only if our views are at least partly right.** If they add nothing, it earns
5.4%. Lenovo and BYD supply about 62% of its expected return and 73% of its risk.

### Stress tests

These are real events, replayed with each asset's actual price moves. No shock sizes are assumed.

| Event | Dates | High risk | Hang Seng |
|---|---|---|---|
| China crash 2015-16 | 29 May 2015 to 12 Feb 2016 | -30.3% | -31.6% |
| Trade war 2018 | 26 Jan to 26 Oct 2018 | -12.7% | -22.7% |
| Covid 2020 | 17 Jan to 20 Mar 2020 | -21.4% | -20.9% |
| HK slump 2021-22 | 19 Feb 2021 to 28 Oct 2022 | -23.1% | -48.2% |
| US rate rises 2022 | 11 Mar to 28 Oct 2022 | -17.8% | -25.3% |
| US tariffs 2025 | 28 Mar to 11 Apr 2025 | -10.9% | -10.5% |

The result for each asset is under [Stress tests: real episodes](#stress-tests-real-episodes).

**What about an AI crash?** Our data has no clear example, so we do not guess a size. Lenovo and BYD are 42% of the portfolio, so each
10% that both fall costs it 4.2%.

**Limits of these tests.** The 2022 dates overlap the 2021-22 slump and end at the market's low, so they show a bad stretch, not the
effect of rates alone. Past events cannot cover a crisis that has not happened yet.

### Tax and the yuan

Worked out after the 2026 test, using data to the end of 2025 only. It changes no weights. The other tables are before tax and assume
the yuan does not move.

| Expected return a year | High risk |
|---|---|
| Before tax | 8.59% |
| Dividend tax | -0.03% |
| **After tax** | **8.56%** |
| After tax, if the yuan keeps falling as it did in 2018-2025 | 8.23% |

**Tax is very small.** This is for an individual investor in Hong Kong, which does not tax dividends or long-term share gains. The only
holding with tax taken off is BYD: 10% of its dividend if the shares are held through a broker, as most are. It is 0% for shares
registered in a person's own name. Lenovo, WH Group, Tingyi and Hengan state that no withholding tax applies, and HSBC withholds none. If
all five mainland-linked holdings were taxed 10%, the cost would still be only 0.21% a year. Stamp duty is part of the trading cost.

**About 31% of the portfolio is earned in yuan.** This is each weight times the company's share of sales made in China.

| Holding | Weight | Sales in China | Earned in yuan |
|---|---|---|---|
| BYD | 21% | 71% | 15.0% |
| Tingyi | 5% | over 99% | 5.0% |
| Lenovo | 21% | 23% | 4.8% |
| Hengan | 5% | 93% | 4.6% |
| WH Group | 5% | 32% | 1.6% |
| **Total** | | | **31.0%** |

So a 10% fall in the yuan would cost the portfolio about 3.1%. These are real moves against the Hong Kong dollar, not assumed ones:

| Yuan, January 2018 to December 2025 | Move | Effect on the portfolio |
|---|---|---|
| Average a year | -1.1% | -0.3% |
| Worst 52 weeks | -11.6% | -3.6% |
| Best 52 weeks | +12.1% | +3.7% |
| Largest fall from a peak | -15.2% | -4.7% |

**Do not add these to the stress tests.** Past share prices already include what the yuan did at the time.

**This is an estimate.** It assumes a share's value moves one for one with its yuan sales. A weaker yuan can also help exporters such as
BYD and Lenovo. BYD's figure includes Hong Kong, Macau and Taiwan. HSBC and CLP also earn some money in mainland China, which is not
counted.

### How it would have done

| 2018-2025, after costs | Return a year | Volatility | Sharpe | Worst fall | Beta |
|---|---|---|---|---|---|
| High risk | 14.5% | 19.6% | 0.69 | -27.0% | 0.68 |
| Equal weights, first eight assets | 11.2% | 13.2% | 0.72 | -18.0% | 0.46 |
| Equal weights, those eight and the three staples | 8.9% | 13.4% | 0.56 | -19.3% | 0.49 |
| Hang Seng | 1.2% | 21.5% | 0.07 | -48.2% | 1.00 |

| One year ahead, from past returns | High risk |
|---|---|
| Chance of losing money in a year | 24.5% |
| Middle outcome | 14.2% |
| 1-in-20 bad year, return | -16.6% |
| 1-in-20 bad year, worst fall | -27.5% |

**These past returns are flattered.** We chose companies that are well known today, and BYD and Lenovo did very well. Do not present
them as a forecast.

![Growth of HK$100](docs/portfolio_growth.png)

### Checks

| Check | High risk | Needed |
|---|---|---|
| Volatility | 19.6% **PASS** | at most 30% |
| Sharpe against equal weights | +0.13 **PASS** | above 0 |
| Sharpe against the Hang Seng | +0.62 **PASS** | above 0 |
| Share of random weights that did as well | 23.4% **FAIL** | at most 5% |
| 1-in-20 bad year, worst fall | -27.5% **PASS** | no worse than -45% |

The portfolio is compared with equal weights and 1,000 random mixes of the eleven assets it can hold. The random mixes obey the same
limits, with staples fixed at 5% each.

**Do not read the equal-weights pass as proof of good weights.** It passes because the comparison now includes three staples
with weak past returns. Against the first eight assets only, which was the comparison before the staples, it would **fail** by 0.03, and
52% of random mixes would do as well or better.

**The portfolio fails the random-weights check.** So we cannot claim that our exact weights are the best. Our case rests on clear rules,
spreading the money and controlling risk. We did not adjust the weights to pass, because that would only fit them to the past.

### Which claims are statistically significant?

We added this after the checks above. Ranges are 95%, from 10,000 resamples. 2015-2017 is a separate
check, because those years were not used to set the weights.

| Claim | 2018-2025 | 2015-2017 |
|---|---|---|
| Gold, bonds, cash and SHKP each lower volatility | **Yes**, in at least 99% of resamples | Not tested |
| Staples make high risk calmer than before | **Yes**, by 9% (7% to 10%) | **Yes**, by 7% (5% to 10%) |
| High risk swings less than the Hang Seng | **No**, 91% of its volatility (80% to 103%) | **No**, 107% |
| High risk has a better Sharpe than the Hang Seng | **Yes**, by 0.62 (0.17 to 1.10) | **No**, 0.22 worse |
| Our weights have a better Sharpe than equal weights | **No** | **No** |

**The strongest claims are about risk:** the diversifiers and the staples make the mix calmer. The Sharpe result is weaker: it is
flattered by choosing well-known companies, and it does not hold in 2015-2017. In those years high risk was also more volatile than the
Hang Seng (17.4% against 16.3%), so its volatility limit is a target, not a guarantee.

**Eight years cannot prove the exact weights.** Showing a Sharpe gain of 0.10 over equal weights would take about 35 to 45 years.
Monthly or daily returns would not help, because an average return depends on how many years we have, not how often we measure it. We
use the same years for every asset, so this limit stays. Our growth assumptions explain why we chose the weights. They do not prove them.

## Assumptions

| Assumption | What we use | Basis |
|---|---|---|
| Company growth | Return on equity x profit kept + buy-backs, lasting four years | Official accounts; halved as a test |
| Trust in our view | 50% | Judgement; 25% and 75% shown above |
| Risk-free rate and market premium | 2.5% and 5.0% | Government bond tender; Damodaran |
| Volatility and correlations | Stay like 2018-2025 | History; they often rise together in a crisis |
| Most in one asset | 25% | Group decision |
| Least in gold and in bonds | 5% each | Group decision |
| Most in Lenovo and BYD together | 50% | Group decision; BYD is counted as technology |
| Staples | 5% each in WH Group, Tingyi and Hengan | Group decision |
| Volatility limit | No higher than the Hang Seng's | Judgement |
| Holding period | Four years | Judgement |
| Rebalancing and trading cost | Every 13 weeks, 0.2% of each trade | Judgement |
| Stress tests | Actual price moves | History; no assumed sizes |
| Cash return in the historical test | 2.0% a year | Assumed average |
| Tax | Individual investor in Hong Kong, shares held through a broker | Company filings |
| Yuan | No change in the main tables; real past moves shown separately | Yahoo exchange rates; company sales by region |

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
start of the beta period (2018 or 2023) and the slice size (5% or 20%), one at a time. SHKP was the
only asset that moved: it fails if the slice is 20%, and passes on reward if the market premium is 1 point lower.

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
| WH Group | 5.8% | 15.7% | 49% | 7.7% | 13.5% |
| Nongfu Spring | 1.8% | 39.8% | 30% | 11.8% | 13.6% |
| Hengan | 5.6% | 11.1% | 29% | 3.3% | 8.8% |
| Tingyi | 6.3% | 26.6% | 0% | 0.0% | 6.3% |
| China Resources Beer | 3.2% | 15.3% | 48% | 7.3% | 10.6% |
| Budweiser APAC | 5.8% | 6.9% | -3% | -0.2% | 5.6% |
| Mengniu Dairy | 3.8% | 0.2% | paid out 21 times its profit | -4.5% | -0.7% |

A negative share kept means the company paid out more than it earned. HSBC's dividend includes a one-off $0.21, and
Alibaba's a one-off $0.12. Half of Tingyi's is a special dividend. WH Group's leaves out a HK$0.18 special announced in 2025.
Link pays out all its income, so we assume no growth. Gold is 2.0% inflation + 1.3% long-run real
return - 0.4% fee. Bonds use the 5-year government yield less the fund's fee. Cash is one-month HIBOR.

**Market's return = 2.5% risk-free + beta x 5.0%** (capital asset pricing model). Beta uses weekly returns from 2021 to 2025.
Bonds and cash use their yield instead.

**The 50:50 blend** follows the idea of Black-Litterman: start from the market's return and move towards our view.

## Risk of each asset

Past figures cover January 2018 to December 2025 (Xiaomi from July 2018, Budweiser APAC from October 2019,
Alibaba from December 2019, Nongfu Spring from September 2020). Bear, base and bull are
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
| WH Group | 5.7% | 30.3% | 0.27 | -50.5% | 0.51 | -0.7% | 9.0% | 19.8% |
| Nongfu Spring | 7.8% | 36.1% | 0.33 | -60.4% | 0.75 | -2.5% | 10.2% | 24.0% |
| Hengan | -8.1% | 24.3% | -0.31 | -65.9% | 0.56 | -1.6% | 6.7% | 15.5% |
| Tingyi | 3.8% | 32.2% | 0.21 | -53.7% | 0.38 | -5.7% | 5.3% | 17.1% |
| China Resources Beer | -0.1% | 38.4% | 0.13 | -68.8% | 1.16 | -3.6% | 8.7% | 23.1% |
| Budweiser APAC | -17.8% | 37.9% | -0.38 | -75.9% | 0.86 | -4.1% | 6.0% | 17.6% |
| Mengniu Dairy | -3.2% | 36.0% | 0.03 | -74.4% | 1.03 | -7.1% | 3.1% | 14.4% |

![Bell curve of simulated returns for each asset](docs/bell_curves.png)

**Are the ranges realistic?** For each year from 2018 to 2025 we simulated a range from earlier prices only, then compared it
with what happened. The real result fell inside the 90% range 92% of the time (176 cases), and inside the 50% range 41% of
the time. The wide range held up. The bear-to-bull range is somewhat too narrow.

### Stress tests: real episodes

| Asset | China crash 2015-16 | Trade war 2018 | Covid 2020 | HK slump 2021-22 | US rate rises 2022 | US tariffs 2025 |
|---|---|---|---|---|---|---|
| Lenovo | -46.3% | 11.1% | -35.9% | -38.7% | -19.4% | -26.1% |
| BYD | -40.6% | -31.3% | -23.1% | -33.4% | -15.0% | -9.3% |
| CLP | 0.2% | 11.2% | -15.2% | -20.4% | -29.7% | -1.5% |
| Link REIT | -0.7% | 5.3% | -22.6% | -26.4% | -23.1% | -8.9% |
| HSBC | -33.4% | -25.6% | -21.9% | -4.7% | -16.9% | -15.6% |
| Sun Hung Kai Properties | -37.0% | -25.1% | -21.2% | -20.4% | -6.7% | -9.1% |
| SPDR Gold Shares | 4.7% | -8.7% | -3.0% | -6.4% | -17.0% | 4.0% |
| HKD cash | 1.4% | 1.5% | 0.3% | 3.4% | 1.3% | 0.1% |
| ABF HK Bond Index Fund | 1.3% | -2.5% | -5.5% | -14.6% | -10.2% | 2.3% |
| AIA | -26.8% | -9.5% | -25.0% | -41.0% | -23.5% | -15.9% |
| Tencent | -14.4% | -44.7% | -9.9% | -71.9% | -45.1% | -13.0% |
| Xiaomi | n/a | n/a | -23.3% | -71.5% | -36.2% | -13.3% |
| Galaxy Entertainment | -36.9% | -35.2% | -30.5% | -47.0% | -13.7% | -12.2% |
| HKEX | -44.4% | -27.8% | -21.2% | -60.5% | -37.4% | -11.7% |
| Alibaba | n/a | n/a | -17.0% | -76.0% | -32.0% | -21.4% |
| SMIC | -27.0% | -47.9% | -21.2% | -41.5% | -11.0% | -2.7% |
| CSOP Hang Seng TECH ETF | -25.7% | -40.0% | -23.4% | -73.6% | -33.9% | -11.1% |
| ChinaAMC Bitcoin ETF | 62.9% | -41.9% | -30.7% | -62.7% | -46.7% | -4.9% |
| WH Group | -28.6% | -35.8% | -27.9% | -34.5% | -18.8% | -4.0% |
| Nongfu Spring | n/a | n/a | n/a | -36.4% | 7.9% | 1.3% |
| Hengan | -29.1% | -13.1% | -5.5% | -37.8% | -17.0% | -5.0% |
| Tingyi | -49.3% | -28.8% | -10.0% | 3.2% | -6.2% | 2.6% |
| China Resources Beer | 3.7% | -7.6% | -17.9% | -44.1% | -25.4% | 0.5% |
| Budweiser APAC | n/a | n/a | -18.1% | -37.1% | -22.6% | -10.5% |
| Mengniu Dairy | -49.0% | -10.9% | -18.8% | -47.5% | -42.4% | 1.3% |
| Tracker Fund (Hang Seng) | -31.6% | -22.7% | -20.9% | -48.2% | -25.3% | -10.5% |

n/a means it was not yet listed.

### How the assets move together

Correlation of weekly returns, January 2018 to December 2025, for the assets that passed and can join a portfolio. 1 means two assets
always move together, and 0 means they move independently. Cash is left out because it does not swing.

| | Lenovo | BYD | HSBC | CLP | SHKP | WH Group | Tingyi | Hengan | Gold | Bonds |
|---|---|---|---|---|---|---|---|---|---|---|
| Lenovo | 1.00 | 0.37 | 0.22 | 0.18 | 0.31 | 0.26 | 0.15 | 0.30 | 0.10 | 0.15 |
| BYD | 0.37 | 1.00 | 0.25 | 0.07 | 0.32 | 0.28 | 0.09 | 0.28 | 0.14 | 0.06 |
| HSBC | 0.22 | 0.25 | 1.00 | 0.22 | 0.41 | 0.33 | 0.12 | 0.19 | 0.01 | -0.09 |
| CLP | 0.18 | 0.07 | 0.22 | 1.00 | 0.39 | 0.30 | 0.19 | 0.18 | 0.21 | 0.32 |
| SHKP | 0.31 | 0.32 | 0.41 | 0.39 | 1.00 | 0.40 | 0.23 | 0.35 | 0.10 | 0.14 |
| WH Group | 0.26 | 0.28 | 0.33 | 0.30 | 0.40 | 1.00 | 0.28 | 0.36 | 0.17 | 0.08 |
| Tingyi | 0.15 | 0.09 | 0.12 | 0.19 | 0.23 | 0.28 | 1.00 | 0.28 | 0.08 | 0.11 |
| Hengan | 0.30 | 0.28 | 0.19 | 0.18 | 0.35 | 0.36 | 0.28 | 1.00 | 0.10 | 0.06 |
| Gold | 0.10 | 0.14 | 0.01 | 0.21 | 0.10 | 0.17 | 0.08 | 0.10 | 1.00 | 0.30 |
| Bonds | 0.15 | 0.06 | -0.09 | 0.32 | 0.14 | 0.08 | 0.11 | 0.06 | 0.30 | 1.00 |

Gold and bonds have low correlations with the shares, which is why they steady the mix.

### Diversification test

Effect of moving 10% of an equal mix of the reward passers into each asset. The mix now holds eight: Lenovo, BYD, CLP, Link REIT,
HSBC, WH Group, Tingyi and Hengan. In the third column, plus means a smaller loss.

| Asset | Change in volatility | Lower volatility in | Effect on 2021-22 result | Result |
|---|---|---|---|---|
| Sun Hung Kai Properties | -0.2 pts | 99% of resamples | +0.3 pts | Diversifies |
| SPDR Gold Shares | -1.4 pts | 100% of resamples | +1.6 pts | Diversifies |
| ABF HK Bond Index Fund | -1.6 pts | 100% of resamples | +0.7 pts | Diversifies |
| HKD cash | -1.8 pts | 100% of resamples | +2.3 pts | Diversifies |
| CSOP Hang Seng TECH ETF | +0.7 pts | 0% of resamples | -7.6 pts | Does not |
| HKEX | +0.6 pts | 0% of resamples | -4.8 pts | Does not |
| AIA | +0.3 pts | 5% of resamples | -2.0 pts | Does not |
| ChinaAMC Bitcoin ETF | +0.6 pts | 6% of resamples | -3.1 pts | Does not |
| Tencent | +0.4 pts | 1% of resamples | -7.1 pts | Does not |
| Xiaomi | +0.7 pts | 0% of resamples | -6.9 pts | Does not |
| Alibaba | +0.9 pts | 0% of resamples | -7.6 pts | Does not |
| SMIC | +1.3 pts | 0% of resamples | -1.5 pts | Does not |
| Galaxy Entertainment | +0.4 pts | 1% of resamples | -2.3 pts | Does not |
| China Resources Beer | +0.4 pts | 8% of resamples | -1.7 pts | Does not |
| Budweiser APAC | +0.2 pts | 18% of resamples | -1.1 pts | Does not |
| Mengniu Dairy | +0.4 pts | 8% of resamples | -2.7 pts | Does not |

## The 2026 test

Assets were chosen with fixed rules using only prices and accounts available by 31 December 2025. Some 2026 price moves had
been seen before the rules were written, but they were not used.

The rules for this test were committed in `prereg.yaml` before it was opened: one opening, the weights above, a worst fall no worse than
-35%, and the result reported either way.

**It was opened once, on 27 December 2026.** The result is on its own page: [2026 test result](docs/test_2026.md). Anyone still choosing
weights for another portfolio should fix them before reading it. No figure in this README uses 2026 prices.

## Limits

- **Risk is measured, returns are reasoned.** With 40% volatility and eight years of data, an average return is uncertain by
  about 14 points either way. No test can prove that Lenovo will earn 11.8%.
- **One year of accounts.** Growth uses the latest full-year results at the time. A very good or bad year changes the view.
- **Hindsight.** We tested companies that are well known today, which flatters their past.
- **Stand-ins.** TECH, gold, bitcoin and bonds use a similar asset for weeks before their own prices are available. The bond
  fund's stand-in is a weak match and is riskier than the fund.
- **Costs and currency.** Asset results are before trading costs. Tencent, Xiaomi, BYD and Alibaba report in yuan.

## Sources

- `research/inputs_2025.csv`: every figure used here, with its date and source. Claude, an AI, collected them from
  company results. HKEX, AIA and HSBC's total buy-backs were read from search extracts of the official releases, not the
  full documents. Share prices, exchange rates and SMIC's share count are from Yahoo. The market premium and gold's long-run
  return use data to the end of 2025 but were published in early 2026. **A person should check a figure before quoting it.**
- `research/asset_tests.csv`: the full results.
- `research/portfolio_results.csv`: the portfolio results.
- `research/significance.csv`: the significance results.
- `docs/test_2026.md`: the 2026 test result.
- `research/tax_yuan.csv`: the tax and yuan results.
- `docs/economy.md`: the Hong Kong economy figures.

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate            # Mac: source .venv/bin/activate
pip install -r requirements.txt
python run.py --demo              # simulated prices, checks that it works
python run.py                     # downloads prices the first time
python -m hkp.screen              # the 25 asset tests
python -m hkp.portfolios          # the portfolio, about a minute
python -m hkp.significance        # which claims are significant
python -m hkp.tax_yuan            # dividend tax and the yuan
python -m pytest -q               # 59 tests
```

Run `run.py` first, because it downloads the prices the others need. Its own report covers an old draft portfolio, so ignore
its weights.
