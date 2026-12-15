# Research versions and result definitions

The 14 December 2026 record compares the working paper with the released tables. The [15 December update](#presentation-revisions) explains what changed between the April talk and the revised presentation.

## Manuscript and code versions

| Item | Version and identity |
| --- | --- |
| Current working paper | Michael H. Chen, *Real-Time Macroeconomic Regime Detection: Assessing the Role of GDP and Inflation Nowcasting*, V2.3, 19 November 2026. |
| Original honors-thesis citation | *Real-Time Macroeconomic Regime Detection: The Role of GDP and Inflation Nowcasting in Closing the Information Gap*. The deposited-thesis title and the revised working-paper title identify different stages of the same research. |
| Senior thesis presentation | [December 2026 revision](../projects/senior-honors-thesis/presentation/Michael_Chen_Thesis_Presentation.pdf) of the 29 April 2026 talk. The slides keep the original thesis title and use working paper V2.3. |
| Current public code release | [V2.1](../projects/senior-honors-thesis/Code%20Revisions/V2.1/). The existing release records an earlier working title, *Public Nowcasts and Macroeconomic Regime Classification: A Retrospective Assessment*. Its files and release manifest retain their historical contents. |
| Current manuscript excerpt | Ten content pages drawn from V2.3, with a separate two-page bibliography option. The excerpt is supplied separately from this code collection. |

## Presentation revisions

[**Senior Honours Thesis presentation, revised 15 December 2026 (PDF)**](../projects/senior-honors-thesis/presentation/Michael_Chen_Thesis_Presentation.pdf)

The title slide keeps the original presentation date of **29 April 2026** and marks the December update. I condensed the presentation from 29 to 14 slides and revised the interpretation using working paper V2.3. The table records what the April slides reported, including results that no longer lead the presentation. Page numbers count the cover as page 1.

| Question | April presentation | December revision |
| --- | --- | --- |
| How much did the information gap narrow? | Page 15 reported **82.9%** (82.93% before rounding to one decimal). This used smoothed probabilities, which can draw on later months. | Page 7 leads with **80.66%** using filtered probabilities. Filtering updates the estimate with observations through the month in question. The model parameters still use the full sample. |
| How much depends on the model? | The headline compared separately fitted four-state models under the original state labels. | Pages 5–9 show **58.79%** when matching states by economic profiles and **13.89%** with one fixed classifier. With two or three states, nowcasts increase disagreement under profile matching. |
| Did the result hold over the final year? | Page 17 reported **71.7%** (71.71%) and a closer match in **10 of 12 months**, against a smoothed reference. | Page 10 reports both benchmarks. The same candidate probabilities give **76.27%** and a closer match in **11 of 12 months** against a filtered reference. Only the reference changed. Neither comparison includes a recession month. |
| Did the model detect the downturn? | Page 19 emphasized an **80%** decline in false alarms, from 10 to 2 using smoothed probabilities. It did not explicitly state that the model missed both recession months. | Pages 11–12 show **11 versus 2** false alarms using filtered probabilities. The lagged model detected March and April 2020. The model with nowcasts missed both and signaled contraction in May and June. It missed both months under smoothing as well. |

**Why I narrowed the conclusion.** In April I took closer agreement with the revised-data model as evidence of better real-time classification. Even the revised-data benchmark missed one of the two recession months. Also, shifting revised data to approximate publication delays does not recover the releases available at each historical date. The results support closer agreement in the four-state comparisons. They leave real-time accuracy, turning-point forecasts and portfolio returns unresolved.

The [baseline comparisons](../projects/senior-honors-thesis/Code%20Revisions/V2.1/results/archived/summary.csv), [state-count tests](../projects/senior-honors-thesis/Code%20Revisions/V2.1/results/v21/state_count_comparison.csv) and [recession scores](../projects/senior-honors-thesis/Code%20Revisions/V2.1/results/archived/external_metrics.csv) come from the existing release. The [holdout comparison](#twelve-month-holdout-diagnostic) follows V2.3, Section 5.5 and Appendix C.5. This update did not refit the models.

[Return to the senior thesis](../projects/senior-honors-thesis/)

## Thesis result definitions

L1 is disagreement between estimated regime-probability vectors and a revised-data model reference. A percentage reduction is `(lagged L1 - nowcast-augmented L1) / lagged L1 × 100`. It is not a percentage increase in forecast accuracy.

The [released aggregate source table](../projects/senior-honors-thesis/Code%20Revisions/V2.1/results/archived/summary.csv) contains the following four-state, five-component results. The baseline sample is 137 months, May 2014–September 2025.

| Inference and comparison | Lagged L1 | Nowcast-augmented L1 | Reduction | V2.3 location |
| --- | ---: | ---: | ---: | --- |
| Filtered probabilities; separately fitted models; baseline state labels (`legacy_heuristic`) | 1.427502 | 0.276122 | 80.66% | Table 2 |
| Filtered probabilities; separately fitted models; retrospective economic-profile matching | 0.670002 | 0.276122 | 58.79% | Table 2 |
| Filtered probabilities; one common revised-data classifier | 0.317055 | 0.273023 | 13.89% | Table 2 |
| Smoothed probabilities; separately fitted models; baseline state labels | 1.395371 | 0.238166 | 82.93% | Appendix Tables C2–C3 |

The change from 82.93% to 80.66% comes from filtering instead of smoothing. The change from 80.66% to 13.89% comes from applying the same fitted model across datasets. In the latter comparison, the lagged model starts much closer to the reference, so the percentage reductions have different denominators.

All four entries above use full-sample estimation. Forward filtering conditions on fitted quantities; it does not eliminate revised-data inputs, full-sample estimation, or retrospective matching. Simpler state specifications can reverse the economic-profile comparison. The study does not establish historical real-time classification accuracy, future regime-transition forecasting, or investment performance.

### Twelve-month holdout diagnostic

The current paper's holdout is October 2024–September 2025. Section 5.5 and Appendix C.5 distinguish two evaluations of the candidate probability paths:

| Reference path | Reported reduction in L1 disagreement | Interpretation |
| --- | ---: | --- |
| Full-sample **filtered** revised-data reference | 76.27% | Current main-text diagnostic; the nowcast candidate is closer in 11 of 12 months. |
| Full-sample **smoothed** revised-data reference | 71.71% | The nowcast candidate is closer in 10 of 12 months, as reported in April. |

These diagnostics retain a retrospective full-sample reference and other information-set limitations. They are not a fully vintage-correct real-time forecasting test. The public release does not include the private inputs needed to recreate the historical probability paths from a clean clone.

## Separate GDP nowcast evaluation

The thesis uses public GDP and inflation nowcasts as inputs to a regime classifier. The [GDP evaluation project](../projects/gdp-nowcast-evaluation/) is a separate historical evaluation of a research GDP forecast. Its forecast errors must not be attributed to the thesis's regime-classification experiment.

| Definition | GDP evaluation |
| --- | --- |
| Sample | 2014Q3–2021Q3; 29 quarters; 87 checkpoints at 20, 10, and 1 business days before advance GDP. |
| Error units | Annualized quarter-on-quarter GDP growth, percentage points. |
| Scoring target | BEA third estimate for both forecasts. GDPNow's own target is the advance estimate. |
| All-checkpoint MAE | Research nowcast 1.177; GDPNow 1.243. |
| Public reproduction | The example reproduces scoring arithmetic on synthetic observations. It does not reproduce the historical forecasting engine. |
| Evidence boundary | Model development overlapped the sample; relative performance varies by horizon and period; the reported block-bootstrap interval includes no difference. |

## U.S. HMM portfolio allocation

The [completed allocation experiment](../projects/hmm-portfolio-allocation/) was checked on **15 December 2026** against the archived run and a refit using the same May 2014–December 2019 training window. It measures investment outcomes under a frozen macro model, separately from the thesis's probability comparisons and the [proposed two-model architecture](RESEARCH_AGENDA.md).

The [results table](../projects/hmm-portfolio-allocation/summary.csv) covers 82 first-close-to-first-close intervals from 2 January 2020 to 2 November 2026. Net annualized returns were 8.94% for monthly 60/40, 9.69% for the original broad 60/35/5 control, 10.63% for fixed styles and 10.62% for both HMM tilts. The HMM minus fixed difference was −1.66 basis points using unrounded CAGRs. [Methods](../projects/hmm-portfolio-allocation/METHODS.md) describe the signal dates, cost model, historical data limitations and public reproduction boundary.

## Market-price HMM and stock/bond switching

The [second study](../projects/hmm-portfolio-allocation/) used a two-state market-price model from January 2013 through October 2026. The archived full switches earned 7.89% with SPY/IEF and 6.56% with SPY/TLT. On 15 December 2026, the matched monthly 60/40 controls were added and checked against the same trade calendar and costs. They earned 9.32% and 9.03%, respectively. [Six-policy results](../projects/hmm-portfolio-allocation/market_summary.csv) include the original hindsight exposure controls. The separate [macro stock and bond check](../projects/hmm-portfolio-allocation/METHODS.md#other-checks-on-the-macro-model) uses a different model and calendar.

## Full-information HMM experiments

The [two revised-data studies](../projects/hmm-portfolio-allocation/full-information/) were checked on **15 December 2026** using the V1.8 thesis research archive. Full information assigns revised observations to their economic reference periods. The studies measure portfolio outcomes. The thesis information-gap percentages measure agreement between models.

| Experiment | Model estimation | Holding months | HMM CAGR | Original fixed CAGR | Fixed at average weights |
| --- | --- | --- | ---: | ---: | ---: |
| Three funds | Expanding annually from a May 2014–December 2019 fit | Jan 2020–Sep 2025 (69) | 10.32% | 10.10% | 10.39% |
| Equity styles, bonds and gold | Full sample, May 2014–Sep 2025 | Jun 2014–Oct 2025 (137) | 8.35% | 8.18% | 8.23% |

The three-fund study included the average-weight control. The five-investment control was added for this release. Both require future knowledge of average targets. The [summary](../projects/hmm-portfolio-allocation/full-information/summary.csv) uses decimal returns and daily drawdowns. Its final column measures basis points per year above the **original** fixed mix. Subtracting the average-weight control instead gives −7.72 and +11.71 basis points per year. The [evaluation script](../projects/hmm-portfolio-allocation/full-information/evaluate.py) checks both comparisons from monthly net returns.

Neither result measures the performance of the [proposed combined model](RESEARCH_AGENDA.md). The 137-month style comparison includes the training sample and warm-up. The separate 82-month experiment above freezes the HMM at December 2019.

## South Dakota pension case

The [South Dakota Retirement System project](../projects/south-dakota-pension/) is a Tufts investment management case dated **27 October 2025**. The [two-page memo](../projects/south-dakota-pension/paper/SDRS_Portfolio_Reallocation_Brief_Michael_Chen.pdf) carries the **15 December 2026** revision date. It clarifies the limits of the currency comparison, the difference between listed and direct private equity, and the liquidity and reinvestment risks of short-term Treasuries.

The [case table](../projects/south-dakota-pension/portfolios.csv) reports four sets of expected returns and volatilities. The proposed allocation's 10.01% expected return and 8.19% volatility compare with 7.67% and 10.18% for the case baseline. These estimates use the assignment's assumptions. They are separate from the historical HMM simulations and the retirement system's actual performance. The [project page](../projects/south-dakota-pension/README.md) adds a chart and a yield sensitivity calculation. At a constant $4.5 billion balance, a decline from 4% to 3% reduces annual income by $45 million.

## Other projects

- [Cargo-drone study](../projects/low-altitude-economy/): recovered course manuscript and a separately dated factual correction. Qualitative comparative interpretation; technical approval, planned specifications, company statements, and realized commercial outcomes are distinguished.
- [Fiscal Challenge](../projects/fiscal-challenge/): selected slides from a team-authored 2026 presentation. Proposed policy effects remain historical scenario assumptions; selection and export do not independently validate them.
- [AI–labor pilot](../projects/ai-labor-frictions/): exploratory analysis from prepared aggregate inputs. Sign changes across reasonable specifications and pre-release exposure gradients leave causal interpretation unresolved.

[Return to the portfolio](../README.md)
