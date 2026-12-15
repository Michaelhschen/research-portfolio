# South Dakota Retirement System | Pension asset allocation

**Michael H. Chen** · Global Investment Management, Tufts University · Academic case dated 27 October 2025

**[Read the investment memo (PDF, 2 pages)](paper/SDRS_Portfolio_Reallocation_Brief_Michael_Chen.pdf)** · [Compare the four portfolios](#four-portfolios) · [Research portfolio](../../README.md)

How much of a $15 billion pension portfolio should be available for near-term benefit payments? I evaluated three allocations and proposed a fourth. I recommended **30% in short-term U.S. Treasuries** for liquidity, 65% in global equities and 5% in gold.

At the assumed 4% yield, the $4.5 billion Treasury position would generate about **$180 million a year**. At 3%, the same balance would generate **$135 million**. To judge whether that reserve would cover payments, I would need projections of both benefits and contributions.

## Four portfolios

These figures are estimates under the case assumptions. They describe a classroom exercise and do not represent South Dakota's actual holdings or investment performance.

![Risk and return for four case portfolios. My proposal had the lowest estimated volatility and the Bitcoin portfolio had the highest expected return.](risk-return.svg)

| Portfolio | Expected return | Volatility | Main consideration |
| --- | ---: | ---: | --- |
| 1. Case baseline (60/40) | 7.67% | 10.18% | How closely do the bonds match the timing of pension payments? |
| 2. With 5% Bitcoin | 12.53% | 12.78% | The estimate relies on a 100.88% historical return input for Bitcoin. |
| 3. Mercer proposal | 9.88% | 13.73% | A $2.25 billion allocation to one listed private equity ETF calls for a trading capacity review. |
| **4. My proposal** | **10.01%** | **8.19%** | Currency hedging reduces exchange-rate exposure. Short maturities leave income sensitive to falling rates. |

The Bitcoin portfolio had the highest expected return, but I would be reluctant to assume that Bitcoin could repeat the historical return used in the case. My proposal had an expected return **2.34 percentage points higher** and volatility **1.99 percentage points lower** than the baseline. Several exposures changed together, so the comparison cannot isolate the effect of currency hedging.

## Proposed allocation

| Exposure | ETF | Weight | Amount on $15 billion |
| --- | --- | ---: | ---: |
| U.S. equities | IVV | 30% | $4.50 billion |
| Developed international equities, currency hedged | DBEF | 25% | $3.75 billion |
| Emerging market equities, currency hedged | HEEM | 10% | $1.50 billion |
| Gold | IAU | 5% | $0.75 billion |
| Short-term U.S. Treasuries | SGOV | 30% | $4.50 billion |
| **Total** | | **100%** | **$15.00 billion** |

Before implementation, I would compare the Treasury reserve with longer-duration bonds against projected pension cash flows. I would also test how hedging costs, a weaker dollar and higher correlations during market stress affect the comparison.

## Source and scope

The [revised memo](paper/SDRS_Portfolio_Reallocation_Brief_Michael_Chen.pdf) preserves the October 2025 case date and identifies the 15 December 2026 revision. The addressee is part of the classroom exercise. I wrote the investment analysis and proposed the fourth allocation. AI-assisted editing helped clarify the memo's assumptions and limitations and prepare the public materials.

The [data table](portfolios.csv) records the expected return and volatility for each portfolio from the memo. Run `python plot.py` with Python 3.9 or later in this folder to redraw the [chart](risk-return.svg) using the [plotting script](plot.py). The asset returns and covariance inputs needed to recalculate the estimates are outside this release.

[Back to investment research](../../README.md#investment-research-and-portfolio-management) · [Related study on HMM allocation](../hmm-portfolio-allocation/) · [Version record](../../docs/RESULTS_AND_VERSIONS.md#south-dakota-pension-case)
