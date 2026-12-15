# Methods and reproduction

[Project overview](README.md) · [Portfolio home](../../README.md)

## Study 1 · Macro forecasts and equity styles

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

## Other checks on the macro model

The original five-investment comparison changed the asset mix and the equity styles together. Holding stocks, bonds and gold at 60/35/5 while adjusting **only** the equity styles returned 10.62% annualized versus 10.63% for fixed styles. In the separate equity-only comparison, equal thirds in dividend, value and momentum returned 15.69% versus 15.66% when the model adjusted momentum's share.

The archive also tested the same frozen macro forecasts on VTI and BND alone. This was a **partial** shift in stock exposure. Equity targets ranged from 68.75% to 77.81%. The most likely state was recovery in 70 months and expansion in 12. A hypothetical rule that held stocks in either of these states and bonds otherwise would have stayed entirely in stocks.

| Separate VTI/BND test | Annualized return | Max drawdown |
| --- | ---: | ---: |
| Fixed 60/40 | 9.06% | −22.31% |
| HMM stock and bond weights | 11.27% | −28.08% |
| Fixed at the HMM's average targets (76.42% stocks) | 11.25% | −27.63% |

The first two rows reproduce the archived policy comparison. I added the last row as a hindsight check. Most of the apparent gain over 60/40 came from higher average stock exposure. The HMM's advantage over the matched mix was only 1.72 basis points a year. This separate test starts at 60/40 on 31 December 2019 and ends at the 30 October 2026 close. It rebalances at the month's first close and deducts 5 basis points on pre-cost dollar changes. These endpoint and cost conventions explain why its 60/40 differs from the first-close-to-first-close series above.

## Study 2 · Full switches between stocks and Treasuries

This is the separate December 2026 U.S. market-price pilot. I reconstructed the forecasts from the underlying SPY history and compared all 166 decisions with the stored signal file. The [allocation examples](allocations.py) reproduced the archived switches and matched controls on all 3,479 sessions. The two monthly 60/40 portfolios are new controls calculated with the original simulation and checked independently with the public accounting code.

- **Estimation.** Monthly observations start in April 2007. The first fit ends in November 2012. Before each January holding month, the two-state Gaussian HMM and feature scaling were refitted using data through November. The December observation then updated the filter. Within the year the filter updated monthly. Inputs were SPY monthly total return and the log of annualized realized volatility from daily returns.
- **Decisions.** The lower-volatility state was favorable. A projected next-month probability of at least one half placed the entire portfolio in SPY. Otherwise it held the chosen Treasury ETF. There were 22 switches after entry. The two alternative bond funds were IEF (7–10 years) and TLT (20+ years).
- **Execution.** Signals at the last monthly close traded at the next session's open. The sample runs from the 2 January 2013 open to the 30 October 2026 close. Portfolios paid 10 basis points on each dollar bought or sold, including the initial purchase. Fractional shares drifted between rebalances. Distributions were reinvested at the ex-date open. There was no forced liquidation at the end. Taxes and additional market impact were excluded.
- **Controls.** Each pair has a monthly 60/40 control and a hindsight control with 122/166 in stocks and 44/166 in bonds. The latter isolates average target exposure but requires knowing the future state count. The model forecasts a volatility state, which need not predict the sign of the next return.
- **Measurement.** Compound the net returns in [market_years.csv](market_years.csv), including January–October only in 2026. Annualize using inclusive elapsed calendar days divided by 365.2425. The [summary](market_summary.csv) reports maximum drawdowns from daily closes including initial capital. The aggregated file cannot reconstruct intrayear peaks or troughs.

## Full-information experiments

The [two revised-data simulations](full-information/) use the earlier thesis framework. They differ from the frozen macro model in Study 1 and the price model in Study 2. The three-fund study refits annually. The five-investment study estimates its HMM on the full sample. Both use filtered probabilities and neither reconstructs the real-time information set.

I reran the annual fits and checked the forecasts against the archive. I reconstructed the three-fund results from daily adjusted prices and the dated forecasts. I also checked the full-sample filter against the stored probabilities, replayed the style portfolios and verified the fixed and combined policies with [independent accounting code](allocations.py). For the new constant-weight control, I averaged each individual target weight over all 137 dates, then applied the same costs and daily prices. This preserves the average amount in each investment without matching the timing or risk of the changing portfolio.

## Run the public checks

From this directory with Python 3.10 or newer and NumPy installed, run the following commands. The plotting option also requires Matplotlib.

```sh
python allocations.py
python market.py
python evaluate.py
python evaluate.py --plot
python full-information/evaluate.py
python -m unittest
```

`allocations.py` runs two invented examples. For the market test, [market.py](market.py) checks annualized returns and terminal values for all six portfolios. The [additional tests](test_allocations.py) cover the fixed weights, a complete switch with two trading charges, drift and the historical market scorecard.

For the [full-information checks](full-information/evaluate.py), only the Python standard library is required. The optional `--plot` flag regenerates the [relative wealth chart](full-information/relative-wealth.png) with Matplotlib.

For the frozen macro test, [monthly returns](monthly.csv) are net decimal returns indexed by entry and exit dates. The columns `balanced`, `broad_gold`, `fixed` and `hmm` follow the table order on the [project page](README.md). [evaluate.py](evaluate.py) checks terminal values and CAGRs against [summary.csv](summary.csv), computes paired differences and the block interval, and optionally calls [figures.py](figures.py) to regenerate [both chart panels](comparison.png). The daily drawdowns are archived results and cannot be recovered from monthly returns.

To check the 60/40 independently, run `python benchmark.py adjusted.csv`. Supply your own complete common-session file with columns `date,VTI,BND`, ISO dates and positive distribution-adjusted closes from December 2019 through 2 November 2026. [benchmark.py](benchmark.py) reports the largest absolute monthly discrepancy and the daily drawdown. Data revisions can change the comparison. The [unit tests](test_analysis.py) use invented prices for the fee and drift checks.
