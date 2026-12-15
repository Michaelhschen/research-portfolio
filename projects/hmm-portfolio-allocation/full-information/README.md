# Would better macroeconomic information have improved allocation?

**Michael H. Chen** · Two U.S. historical simulations · [Allocation project](../README.md) · [Results](summary.csv) · [Python checks](evaluate.py)

**The answer depended on the decision.** With revised economic data, the stock, bond and gold portfolio earned less than a fixed portfolio with the same average weights. The portfolio using dividend, value and momentum strategies earned slightly more. Almost all of that improvement came from adjusting the overall asset mix.

“Full information” gives the hidden Markov model (HMM) revised economic observations for the periods they describe. For example, the model sees a quarter’s revised GDP growth in all three months of that quarter, even before the first estimate was published. Future market returns remain unknown. These tests cannot establish what an investor could have earned in real time.

## 1. Stocks, bonds and gold

**January 2020 to September 2025 · 69 months · Annual refits**

I used next-month regime probabilities to adjust the weights of U.S. stocks (VTI), bonds (BND) and gold (GLD). Each row uses the same funds, dates and trading costs.

| Monthly policy | Annualized return | Max drawdown |
| --- | ---: | ---: |
| Fixed 60% stocks, 35% bonds, 5% gold | 10.10% | −22.39% |
| Fixed at the revised HMM’s average weights | 10.39% | −22.79% |
| **Full-information HMM** | **10.32%** | **−27.51%** |
| HMM with lagged data | 9.19% | −23.00% |
| HMM with lagged data and nowcasts | 11.22% | −27.74% |

The revised HMM beat 60/35/5 by **21.18 basis points a year**. A simpler portfolio that restored the model’s average weights each month earned **7.72 basis points more than the HMM**, with a maximum drawdown 4.72 percentage points shallower. That comparison asks whether the timing of the changes helped once average exposure was held constant.

The nowcast model averaged 70.08% in stocks, compared with 61.19% for the revised model. The difference in returns therefore reflects differences in exposure as well as information.

## 2. Dividend, value and momentum

**June 2014 to October 2025 · 137 holding months · Full-sample fit**

I started with 20% each in dividend, value and momentum strategies, 35% in bonds and 5% in gold. I tested two decisions separately and together. The first changed the total amounts in stocks, bonds and gold. The second changed momentum’s share of stocks, dividing the rest equally between dividend and value.

| Monthly policy | Annualized return | Max drawdown | Annual gain over fixed styles |
| --- | ---: | ---: | ---: |
| Fixed styles | 8.18% | −21.87% | — |
| Change the asset mix only | 8.35% | −21.91% | +17.49 bp |
| Change the equity styles only | 8.18% | −21.87% | −0.06 bp |
| **Full-information HMM, both decisions** | **8.35%** | **−21.90%** | **+17.42 bp** |
| Fixed at the HMM’s average five weights | 8.23% | −22.04% | +5.71 bp |

Allowing both changes earned **11.71 basis points a year** over the average-weight portfolio. Changing the asset mix alone earned marginally more than changing both. For context, a fixed 60/35/5 using VTI for all equities earned **9.34%** over these dates. That portfolio changes the underlying investments, so it answers a different question.

With both decisions enabled, the separately fitted lagged and nowcast models earned 8.25% and 8.36%. The revised data provided no consistent return advantage over nowcasts in these two studies.

## What the timing was worth

![Relative wealth ended 0.40% below the average-weight portfolio in the broad asset test and 1.24% above it in the style test.](relative-wealth.png)

The chart tracks the HMM’s wealth divided by the wealth of its average-weight comparison, minus one. These are **cumulative** differences. The tables report compound annual growth rates. One basis point (bp) equals 0.01 percentage point. Differences use unrounded returns.

Both average-weight portfolios require hindsight. They match average targets, leaving differences in the sequence of exposures, risk and trading costs. I added the five-investment comparison for this release using the original daily portfolio accounting. The three-fund comparison was in the archived study.

## Why test a different model?

Identifying the economy’s current state is only one step. A useful allocation also depends on how long that state lasts and whether market prices still reward the trade. The deeper drawdown in the first test and the negligible style effect in the second led me to separate two questions. Could a slower model of regime duration help set risk limits? Could a faster market signal improve decisions within those limits?

The [proposed HSMM/HMM study](../../../docs/RESEARCH_AGENDA.md) would test those questions separately and together. These experiments do not identify duration as the cause of the results or establish that a second model would help.

<details>
<summary>Training, timing, costs and sensitivity checks</summary>

Both studies used five principal components and a four-state Gaussian HMM. I projected the filtered month-end probabilities one month ahead using the transition matrix. Filtering uses observations through the signal month, but the revised data include later releases. The second experiment also uses future observations in model estimation.

**Three funds.** The initial training window was May 2014 through December 2019 (68 months). Each December through 2024, the model was refitted on the expanding history, including scaling and principal components. Each information set had its own fit. Signals from December 2019 through August 2025 determined a probability-weighted mix of regime allocations.

All portfolios began at 60/35/5 on 31 December 2019. Existing positions earned returns through the first trading close of each month, beginning 2 January 2020. Rebalancing cost 5 bp per dollar bought or sold, calculated on pre-cost wealth. The study excluded initial funding costs and ended on 30 September 2025. The fixed comparison restored approximately 61.19% VTI, 33.08% BND and 5.73% GLD each month.

As a sensitivity check, I held each year’s nowcast-trained model constant across input sets. The revised, lagged and nowcast inputs then earned 10.93%, 11.70% and 11.22%, respectively. The change in ranking shows why comparisons across separately estimated models cannot isolate the effect of data revisions.

**Five investments.** The thesis V1.8 models used the entire May 2014 through September 2025 sample. The allocation rule estimated relationships with relative returns and diversification using only holding intervals already closed by each signal date. It required 24 such intervals. July 2016 was the first eligible month. Excluding the warm-up, both adjustments earned 9.46% versus 9.24% for fixed styles over 112 months.

Each holding interval ran from the first trading close of one month to the first close of the next, from 2 June 2014 to 3 November 2025. Each portfolio paid 5 bp per dollar bought or sold including entry, with target values calculated after costs. The three stock strategies already included 10 bp per side on underlying trades. The comparison used the mean of each of the five target weights across all 137 months, including warm-up.

All returns include the stated costs. Neither study charges for liquidation at the end. Daily drawdowns measure losses from running peaks including initial capital. The different dates, fitting procedures and allocation rules limit comparisons across studies. Neither is the [separate December 2019 frozen-model test](../METHODS.md).

</details>

## Check the figures

[Three-fund monthly returns](assets.csv) · [Five-investment monthly returns](styles.csv) · [Summary](summary.csv) · [Evaluation code](evaluate.py)

Run `python evaluate.py` in this directory with Python 3.10 or newer. Add `--plot` with Matplotlib installed to rebuild the chart. The script checks the dates, compounds the net monthly returns and verifies the annualized differences. Daily drawdowns were checked against daily portfolio values on the original research computer. Monthly returns alone cannot reproduce them.

The CSVs use decimal returns. `fixed` is the original monthly policy and `matched` holds the revised model’s average targets. In the first file, `revised` uses annual refits and `shared_revised` and `shared_lagged` use the nowcast-trained model. In the second, `both` is the revised model with both decisions enabled and `broad` substitutes VTI for the three stock strategies. `lagged` and `nowcast` use their own fits in each file.

I extended the thesis analysis to compare portfolio decisions, isolated each adjustment and checked the fixed alternatives. I used AI assistance for implementation, verification, figures and documentation. The [release policy](../../../SECURITY.md) excludes private trading and forecasting code, fitted parameters, signal histories, holdings and restricted inputs.

[Portfolio home](../../../README.md)
