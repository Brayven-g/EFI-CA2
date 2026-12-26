# Higher-risk Hong Kong portfolio (EFI CA4)

Picks weights for ten Hong Kong-listed assets, then tests whether the method holds up. Educational only, not
investment advice.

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
