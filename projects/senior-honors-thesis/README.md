# Real-Time Macroeconomic Regime Detection

**Michael H. Chen · Senior Honours Thesis · Department of Economics, Tufts University**

[**Read the revised presentation (PDF, 14 slides)**](presentation/Michael_Chen_Thesis_Presentation.pdf) · [April and December compared](../../docs/RESULTS_AND_VERSIONS.md#presentation-revisions) · [Code and results](Code%20Revisions/V2.1/README.md)

I started with a portfolio question. Could an investor recognize a slowdown in time to act? Before testing an allocation rule, I needed to know how much a delay in GDP and inflation releases changes the way a model classifies the current month.

## What the evidence shows

I compared 137 months of U.S. data, from May 2014 through September 2025. I shifted revised observations to approximate publication delays, then replaced eligible GDP and inflation values with Atlanta Fed GDPNow and Cleveland Fed inflation nowcasts. I compared both sets of regime probabilities with the probabilities from a model using revised data.

![Reduction in filtered disagreement under three four-state comparisons](../../assets/thesis-comparison.png)

In the four-state model, nowcasts reduced average disagreement by **80.66%** under the original state labels. Matching states by their economic profiles gave **58.79%**. Keeping one fitted model fixed across all inputs gave **13.89%**. Each percentage uses its own starting gap. With two or three states, the [economic-profile comparison reversed](Code%20Revisions/V2.1/results/v21/state_count_comparison.csv).

**The recession test gave a different answer.** The lagged model identified March and April 2020, the only two recession months in the sample. The model with nowcasts missed both and signaled contraction in May and June. Across the full sample, the model with nowcasts produced [2 false alarms versus 11](Code%20Revisions/V2.1/results/archived/external_metrics.csv) under the filtered baseline rule.

## What changed after the April presentation

The [December 2026 slides](presentation/Michael_Chen_Thesis_Presentation.pdf) revise my 29 April presentation. I originally interpreted the **82.9%** drop in disagreement as evidence of better current-state recognition. That figure used smoothed probabilities, which incorporate later observations. The revised slides lead with filtered probabilities, show how the result changes with the model, and show when the model signaled contraction in 2020.

The narrower conclusion is that nowcasts improved agreement with a **retrospective benchmark** in the four-state comparisons. The models still use full-sample estimates, and shifting revised observations cannot recreate what an analyst knew at the time. Real-time forecasting and portfolio performance remain open questions.

[See the original and revised figures side by side](../../docs/RESULTS_AND_VERSIONS.md#presentation-revisions), including why the holdout comparison changed from 10 to 11 months out of 12.

## Paper, code and data

The slides retain the deposited thesis title, *Real-Time Macroeconomic Regime Detection: The Role of GDP and Inflation Nowcasting in Closing the Information Gap*. They report results from the 19 November 2026 working paper, *Real-Time Macroeconomic Regime Detection: Assessing the Role of GDP and Inflation Nowcasting* (V2.3).

- [Code release V2.1](Code%20Revisions/V2.1/README.md) contains the source, configuration, tests and diagnostic tables. Its original release manifest and working title remain intact.
- [Aggregate results](Code%20Revisions/V2.1/results/archived/summary.csv) and [definitions](../../docs/RESULTS_AND_VERSIONS.md#thesis-result-definitions) document how each comparison was calculated.
- [Data access](DATA_ACCESS.md) describes the inputs. The public release omits provider caches, workbooks and observation-level panels. Reproducing the historical estimates requires those inputs. Supply FRED credentials only through `FRED_API_KEY`.

The December update adds the presentation and documentation. It leaves the fitted results and code unchanged. OpenAI Codex assisted with code review, reproducibility checks, manuscript editing and presentation preparation.

[Return to the research portfolio](../../README.md)
