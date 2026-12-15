# Can regime duration and daily market signals improve allocation?

**Proposed research · The combined HSMM/HMM model has yet to be tested.**

## What the completed studies suggest

My [thesis](../projects/senior-honors-thesis/) asks how closely an investor can track a model fitted to revised economic data. The [allocation experiments](../projects/hmm-portfolio-allocation/) ask a further question. Even if I could identify the economic state more accurately, would that information improve the next investment decision?

- **Risk exposure mattered.** In the [three-fund full-information test](../projects/hmm-portfolio-allocation/full-information/), the HMM earned 10.32% annualized against 10.10% for 60/35/5. Holding its average weights earned 10.39% with a smaller peak-to-trough loss. The apparent gain over the original benchmark disappeared once average exposures were matched.
- **The decision mattered.** In the full-sample style test, adjusting the asset mix added 17.49 basis points a year over fixed styles. Adjusting momentum’s share alone cost 0.06 basis point. The separate December 2019 frozen model trailed fixed styles by 1.66 basis points a year.
- **Full switches reduced returns.** In a separate monthly price study, moving entirely between stocks and Treasuries trailed both same-fund 60/40 controls. With long Treasuries, the switching portfolio also lost more from peak to trough.

These results leave several explanations open. Prices may already reflect changes in the economy. The investment rule may respond too late, or the regime may have little predictive value for relative returns. The revised-data studies use hindsight and cannot tell us which explanation dominates.

## Two hypotheses to test

**1. Does time in a regime help set risk limits?** In the standard HMM used here, the probability of leaving a state is constant conditional on that state and the fitted transition matrix. A hidden semi-Markov model (HSMM) can let that probability vary with elapsed time. I would test whether a monthly macro HSMM improves transition forecasts enough to guide limits on portfolio risk. A long expansion alone need not imply an imminent downturn.

**2. Can daily prices improve decisions within those limits?** A separate market HMM would update daily using market returns and volatility. I would test whether adjusting exposure within the macro limits improves returns or reduces drawdowns after the additional trades. The completed monthly stock/bond experiment did not test this daily rule.

## How I would judge the proposal

1. Reconstruct what was available on each date using release timestamps, historical vintages and archived nowcasts. Fit only on past data, set the trading rules in advance and reserve a final period for evaluation.
2. Compare the monthly HMM with the HSMM under the same allocation rule. Score next-month regime probabilities and portfolio outcomes separately. This isolates the contribution of duration.
3. Test the daily HMM alone, then combine it with each monthly model. Compare each combination with its monthly model alone to measure the incremental effect of daily decisions.
4. Keep assets, execution dates where comparable, and cost assumptions consistent. Include fixed portfolios and controls with comparable risk. Report net compound returns, drawdowns, turnover and uncertainty in paired differences. Use realized average weights only as a retrospective check.

If any improvement disappears after matching risk or allowing for trading costs, the evidence would favor the simpler allocation.

The proposal moved here from the homepage on 14 December 2026. I added the links to the completed allocation studies and the comparison plan on 15 December 2026.

[Full-information results](../projects/hmm-portfolio-allocation/full-information/) · [Results and versions](RESULTS_AND_VERSIONS.md) · [Portfolio home](../README.md)
