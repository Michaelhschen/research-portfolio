# Senior Honours Thesis Code

This repository contains the code for Michael H. Chen’s *Real-Time Macroeconomic
Regime Detection: Assessing the Role of GDP and Inflation Nowcasting* (working
paper V2.3, November 19, 2026). The accompanying code release is V2.1.

The original deposited-thesis title and the current working-paper title are
recorded separately in the [version and result definitions](../../docs/RESULTS_AND_VERSIONS.md).
The V2.1 code-release record retains its earlier working title and historical
manifest. Updating this page does not represent a new model fit.

![Retrospective disagreement reductions by comparison design](../../assets/thesis-comparison.png)

Across 137 months of U.S. data, adding public GDP and inflation nowcasts reduced
average disagreement with the revised-data model’s regime probabilities by
**80.7%** for filtered probabilities when each dataset was allowed to learn its
own four regimes under the baseline state labels. Using
one fixed model across all datasets, the reduction was **13.9%**. Both comparisons
used the full historical sample. Under the study’s baseline rule, the nowcast
model missed both months of the 2020 recession (March and April).

The revised source, configuration, tests, and aggregate diagnostic results are in
[`Code Revisions/V2.1/`](Code%20Revisions/V2.1/README.md).
Earlier pipeline files remain available in their existing locations and history.

V2.1 adds controlled initialization and state-count comparisons on the same
five-component observation space. It also repairs validation in the optional
holdout and generic-state output paths. The four-state baseline is numerically
recovered, but simpler models reverse the profile-matched comparison. The paper's
claim concerns retrospective model agreement and specification sensitivity;
historical real-time accuracy and portfolio performance remain unestablished.

The V2.1 release excludes manuscripts, PDFs, raw provider caches, input workbooks,
observation panels, credentials, and local environments. It includes selected
aggregate result tables. Its README explains executed checks, historical versus
new results, environment records, and exact-input requirements. Downloading the
code alone does not reproduce the historical estimates without those inputs.

Provide FRED credentials only through `FRED_API_KEY`. Never commit API keys.
