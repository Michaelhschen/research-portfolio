# Michael H. Chen — Research Portfolio

My research asks how information changes economic inference and when better inference improves decisions. These selected projects cover macroeconomic regime detection, portfolio allocation, GDP forecast evaluation, comparative aviation innovation, exploratory labor economics, and economic policy.

## Selected research and policy work

| Project | Research question or objective | Materials |
| --- | --- | --- |
| **Macroeconomic regime detection** | Can GDP and inflation nowcasts help identify the current state of the U.S. economy? | [Revised thesis presentation (PDF, 14 slides)](projects/senior-honors-thesis/presentation/Michael_Chen_Thesis_Presentation.pdf) · [Thesis and code](projects/senior-honors-thesis/) · [What changed since April](docs/RESULTS_AND_VERSIONS.md#presentation-revisions) |
| **HMM portfolio allocation** | Did monthly regime forecasts improve returns over a fixed mix of the same investments? | [Backtest, figures and evaluation code](projects/hmm-portfolio-allocation/). The fixed mix finished slightly ahead over 82 months. |
| **U.S. GDP nowcast evaluation** | How does a research nowcast compare with GDPNow at matched historical forecast dates? | [Evaluation, results, and scoring example](projects/gdp-nowcast-evaluation/). Historical comparison; the public scoring example uses synthetic data. |
| **Cargo-drone innovation in China and the U.S./Europe** | How do certification, financing, and technological choices shape commercialization? | [Course dissertation, dated corrections, and sources](projects/low-altitude-economy/). Qualitative comparative study. |
| **Fiscal Challenge** | How can a policy package balance fiscal prudence, GDP growth, and voter support? | [Selected team presentation](projects/fiscal-challenge/). Historical 2026 policy proposals and assumptions. |
| **AI exposure and sectoral Beveridge curves** | Did industries with greater language-model exposure experience a different vacancy–unemployment relationship after ChatGPT's release? | [Exploratory analysis and replication materials](projects/ai-labor-frictions/). Completed pilot; estimates are sensitive to specification and causal interpretation remains unresolved. |

## Macroeconomic information

### Regime detection

In my senior thesis at Tufts, I asked whether public nowcasts could help identify a slowdown before official data arrived. Over 137 months, the four-state model with nowcasts came closer on average to a model using revised data. Yet it missed both months of the 2020 recession and first signaled contraction in May.

**[Read the December 2026 presentation](projects/senior-honors-thesis/presentation/Michael_Chen_Thesis_Presentation.pdf)** · [Compare the April and December results](docs/RESULTS_AND_VERSIONS.md#presentation-revisions)

The April talk highlighted an 82.9% reduction in disagreement using probabilities that incorporate later observations. The revised slides lead with **80.66%** using probabilities that update through each month. The reduction falls to **13.89%** when all datasets use one fixed model. These figures measure agreement with a model fitted to revised data. All three comparisons below use full-sample estimates.

![Reduction in disagreement with the revised-data model by comparison design](assets/thesis-comparison.png)

[Thesis methods and limitations](projects/senior-honors-thesis/) · [Source table](projects/senior-honors-thesis/Code%20Revisions/V2.1/results/archived/summary.csv) · [Result definitions](docs/RESULTS_AND_VERSIONS.md#thesis-result-definitions)

### From regime forecasts to portfolio allocation

In a [U.S. portfolio experiment](projects/hmm-portfolio-allocation/), the HMM strategy earned 10.62% annualized after modeled trading costs, compared with 8.94% for a monthly 60/40. A fixed allocation to the same dividend, value, momentum, bond and gold investments earned **10.63%**. The choice of investments accounted for the advantage over 60/40. Over the 82 holding months from January 2020 through October 2026, the HMM trailed the fixed mix by 1.66 basis points a year using unrounded returns.

### GDP forecast evaluation

The evaluation compares forecasts on matched issue dates and reports the target vintage, horizon, and uncertainty.

![Mean absolute GDP forecast error at three matched historical forecast horizons](assets/gdp-forecast-errors.png)

The historical sample covers 29 quarters and 87 checkpoints. Both forecasts are scored against the BEA's third estimate; GDPNow targets the advance estimate. The apparent historical advantage varies across periods and is not established as a general forecasting advantage. The public scoring example demonstrates evaluation arithmetic with invented data and does not reproduce or release the underlying forecasting engine. [Historical table and qualifications](projects/gdp-nowcast-evaluation/).

## Institutions and innovation

The [cargo-drone paper](projects/low-altitude-economy/) examines middle-mile aviation through technology and operations management. It develops a qualitative comparative argument about institutional conditions and firm strategy. The project page distinguishes the recovered course manuscript from its separately dated factual correction and identifies unresolved source questions.

## Policy and communication

- **[Bridging the Fiscal Gap](projects/fiscal-challenge/):** selected slides from the Tufts team's 2026 Fiscal Challenge presentation. This is team-authored work; Michael's documented role is founder and team lead.
- **[Canada's China Trade Reset, Explained](https://live.natoassociation.ca/canadas-china-trade-reset-explained/):** economic-policy article by Michael Chen, published by the NATO Association of Canada in 2026.

## Reading and reproduction

Each project README states its evidence status, the materials available, and the boundaries of reproduction. Use the linked paper or summary for an overview, then its project folder for methods and supporting material. Each project keeps its own input, dependency, and reproduction requirements. Run its commands from that project folder, not from the portfolio root. AI-assisted contributions to code, analysis, or documentation are described in the individual projects where applicable.

The [version and results record](docs/RESULTS_AND_VERSIONS.md) distinguishes completed academic work, retrospective diagnostics, exploratory pilots, and synthetic examples. The [combined HSMM/HMM architecture](docs/RESEARCH_AGENDA.md) remains a proposal separate from the completed allocation experiment. A reported backtest is not a live investment record.

The public collection excludes the private nowcasting engine and private strategy implementation. [Figure sources and regeneration](scripts/README.md) · [Release checks](SECURITY.md) · [Consolidation record](MIGRATION.md).

**Index updated 15 December 2026.**
