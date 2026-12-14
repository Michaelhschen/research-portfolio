# Research versions and result definitions

Record checked against the released result tables and the current working paper on **14 December 2026**. This documentation update does not represent a new model fit or a new validation exercise.

## Manuscript and code versions

| Item | Version and identity |
| --- | --- |
| Current working paper | Michael H. Chen, *Real-Time Macroeconomic Regime Detection: Assessing the Role of GDP and Inflation Nowcasting*, V2.3, 19 November 2026. |
| Original honors-thesis citation | *Real-Time Macroeconomic Regime Detection: The Role of GDP and Inflation Nowcasting in Closing the Information Gap*. The deposited-thesis title and the revised working-paper title identify different stages of the same research. |
| Current public code release | [V2.1](../projects/senior-honors-thesis/Code%20Revisions/V2.1/). The existing release records an earlier working title, *Public Nowcasts and Macroeconomic Regime Classification: A Retrospective Assessment*. Its files and release manifest retain their historical contents. |
| Current manuscript excerpt | Ten content pages drawn from V2.3, with a separate two-page bibliography option. The excerpt is supplied separately from this code collection. |

## Thesis result definitions

L1 is disagreement between estimated regime-probability vectors and a revised-data model reference. A percentage reduction is `(lagged L1 - nowcast-augmented L1) / lagged L1 × 100`. It is not a percentage increase in forecast accuracy.

The [released aggregate source table](../projects/senior-honors-thesis/Code%20Revisions/V2.1/results/archived/summary.csv) contains the following four-state, five-component results. The baseline sample is 137 months, May 2014–September 2025.

| Inference and comparison | Lagged L1 | Nowcast-augmented L1 | Reduction | V2.3 location |
| --- | ---: | ---: | ---: | --- |
| Filtered probabilities; separately fitted models; baseline state labels (`legacy_heuristic`) | 1.427502 | 0.276122 | 80.66% | Table 2 |
| Filtered probabilities; separately fitted models; retrospective economic-profile matching | 0.670002 | 0.276122 | 58.79% | Table 2 |
| Filtered probabilities; one common revised-data classifier | 0.317055 | 0.273023 | 13.89% | Table 2 |
| Smoothed probabilities; separately fitted models; baseline state labels | 1.395371 | 0.238166 | 82.93% | Appendix Tables C2–C3 |

The 82.93% and 80.66% figures use different probability definitions. The 80.66% and 13.89% figures use different model-comparison designs. They must not be described as interchangeable estimates.

All four entries above use full-sample estimation. Forward filtering conditions on fitted quantities; it does not eliminate revised-data inputs, full-sample estimation, or retrospective matching. Simpler state specifications can reverse the economic-profile comparison. The study does not establish historical real-time classification accuracy, future regime-transition forecasting, or investment performance.

### Twelve-month holdout diagnostic

The current paper's holdout is October 2024–September 2025. Section 5.5 and Appendix C.5 distinguish two evaluations of the candidate probability paths:

| Reference path | Reported reduction in L1 disagreement | Interpretation |
| --- | ---: | --- |
| Full-sample **filtered** revised-data reference | 76.27% | Current main-text diagnostic; the nowcast candidate is closer in 11 of 12 months. |
| Full-sample **smoothed** revised-data reference | 71.71% | Alternative reference in Appendix C.5. |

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

## Other projects

- [Cargo-drone study](../projects/low-altitude-economy/): recovered course manuscript and a separately dated factual correction. Qualitative comparative interpretation; technical approval, planned specifications, company statements, and realized commercial outcomes are distinguished.
- [Fiscal Challenge](../projects/fiscal-challenge/): selected slides from a team-authored 2026 presentation. Proposed policy effects remain historical scenario assumptions; selection and export do not independently validate them.
- [AI–labor pilot](../projects/ai-labor-frictions/): exploratory analysis from prepared aggregate inputs. Sign changes across reasonable specifications and pre-release exposure gradients leave causal interpretation unresolved.

[Return to the portfolio](../README.md)
