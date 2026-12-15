# Methods and reproduction

[Project overview](README.md) · [Portfolio home](../../README.md)

## Which experiment?

The source is the frozen December 2019 fit in the U.S. thesis HMM correlations and allocation study. The workbook's *All backtests* sheet identifies the window as `2019 fit, forward`. The tested strategy is `Both tilts`. The controls are `Static style mix` and `Static broad market`. The latter holds 5% gold. The subsequent comparison added a conventional monthly 60/40 using the same prices, dates and portfolio costs.

The research drew on the earlier thesis framework (V1.8). This run has its own training cutoff. The full-sample thesis results, the annual-refit lagged-data replay and the rolling 100-month study answer different questions.

## Information available at each decision

- **Fit.** The initial 68 observations span May 2014 to December 2019. The feature transformations, standardization, five-component PCA and four-state Gaussian HMM were fixed at that cutoff. The filter updated as new observations arrived.
- **Forecast.** The first signal is dated 31 December 2019 and the last 30 September 2026. Multiplying the filtered distribution by the transition matrix yields one-month-ahead probabilities. No smoothed state assignments or hard switches between winning states enter this rule.
- **Allocation.** The relationship between forecasts, relative returns and diversification was updated on an expanding history. Only intervals already closed by the signal date were eligible. The rule needed 24 completed observations. The first evaluation decision had 66, ending on 2 December 2019. Returns through the next trading close were still unknown. The rule varied overall equity and gold exposure against bonds and adjusted momentum within equities, splitting the remaining equity share equally between dividend and value.
- **Execution.** Each portfolio rebalanced at the first trading close of the holding month and earned returns to the next first close. The first entry was 2 January 2020 and the last exit was 2 November 2026. For each portfolio, the starting value rebases an ongoing simulation. The January rebalance trades from drifted December holdings. There is no second initial purchase or final liquidation charge.

## Costs and measurement

The portfolio charge is 0.0005 times dollars bought **plus** dollars sold. The calculation solves for post-cost wealth before assigning weights. Both style portfolios use the same three simulated equity strategies, each already net of a 0.001 charge per side on underlying stock trades. All controls rebalance monthly. No management fees, taxes or additional market impact are modeled.

For each USD portfolio, compound its 82 net returns to get the ending wealth multiple. Raise that multiple to the power 12/82 and subtract one for the compound annual growth rate (CAGR). Maximum drawdown is the most negative daily wealth change from a running peak, including initial wealth and the pre- and post-rebalance marks. Measuring only at monthly exits would miss intramonth losses.

The HMM minus fixed **CAGR difference** was −1.66 basis points. The **annualized arithmetic mean** of paired monthly differences was −1.42 basis points. Its 95% percentile interval was −8.15 to +4.36 basis points using 3,000 circular resamples of six-month blocks, truncated to 82 months. This interval describes the mean difference for the tested portfolios. It does not account for model selection or uncertainty about other specifications.

## Sources and checks

For this release I reran the frozen fit, reconciled the forecasts, target weights and portfolio results to the stored run, and independently reconstructed the four portfolios from daily levels and shares. The source workbook, protocol, monthly ledgers and December benchmark comparison agreed on the matched experiment. The public files contain simulated portfolio results only.

- The archive uses adjusted ETF closes from Yahoo Finance. The equity simulations use historical S&P 500 membership, prices, corporate actions, SEC filings and dated Sharadar fundamentals. Historical classifications and incomplete observations limit precision. A missing price for one value holding on 6 November 2020 was carried at its previous mark.
- The macro panel through September 2025 can contain revisions. The final twelve signals use dated releases and archived nowcasts from October 2025 through September 2026. A fixed estimation cutoff alone cannot establish what an investor knew at every historical date.
- Private forecasting and trading code, fitted parameters, holdings, signal histories, security-level inputs and vendor series remain excluded under the [release checklist](../../SECURITY.md). The published code evaluates portfolio outcomes. It cannot regenerate the historical strategies from scratch.

## Run the public checks

From this directory with Python 3.10 or newer and NumPy installed, run the following commands. The plotting option also requires Matplotlib.

```sh
python evaluate.py
python evaluate.py --plot
python -m unittest
```

[Monthly returns](monthly.csv) are net decimal returns indexed by entry and exit dates. The columns `balanced`, `broad_gold`, `fixed` and `hmm` follow the table order on the [project page](README.md). [evaluate.py](evaluate.py) checks terminal values and CAGRs against [summary.csv](summary.csv), computes paired differences and the block interval, and optionally calls [figures.py](figures.py) to regenerate [both chart panels](comparison.png). The daily drawdowns are archived results and cannot be recovered from monthly returns.

To check the 60/40 independently, run `python benchmark.py adjusted.csv`. Supply your own complete common-session file with columns `date,VTI,BND`, ISO dates and positive distribution-adjusted closes from December 2019 through 2 November 2026. [benchmark.py](benchmark.py) reports the largest absolute monthly discrepancy and the daily drawdown. Data revisions can change the comparison. The [unit tests](test_analysis.py) use invented prices for the fee and drift checks.
