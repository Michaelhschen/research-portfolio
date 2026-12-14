# Michael H. Chen — Research Portfolio

My research asks how information changes economic inference and when better inference improves decisions. These selected projects cover macroeconomic regime detection, GDP forecast evaluation, comparative aviation innovation, exploratory labor economics, and economic policy.

## Selected research and policy work

| Project | Research question or objective | Materials |
| --- | --- | --- |
| **Macroeconomic regime detection** | How does adding timely GDP and inflation information change inferred economic regimes? | [Research and code](projects/senior-honors-thesis/) · [Result definitions and versions](docs/RESULTS_AND_VERSIONS.md). Working paper V2.3; code release V2.1. |
| **U.S. GDP nowcast evaluation** | How does a research nowcast compare with GDPNow at matched historical forecast dates? | [Evaluation, results, and scoring example](projects/gdp-nowcast-evaluation/). Historical comparison; the public scoring example uses synthetic data. |
| **Cargo-drone innovation in China and the U.S./Europe** | How do certification, financing, and technological choices shape commercialization? | [Course dissertation, dated corrections, and sources](projects/low-altitude-economy/). Qualitative comparative study. |
| **Fiscal Challenge** | How can a policy package balance fiscal prudence, GDP growth, and voter support? | [Selected team presentation](projects/fiscal-challenge/). Historical 2026 policy proposals and assumptions. |
| **AI exposure and sectoral Beveridge curves** | Did industries with greater language-model exposure experience a different vacancy–unemployment relationship after ChatGPT's release? | [Exploratory analysis and replication materials](projects/ai-labor-frictions/). Completed pilot; estimates are sensitive to specification and causal interpretation remains unresolved. |

## Macroeconomic information

### Regime detection

The thesis combines dimension reduction with latent-state models to compare lagged, nowcast-augmented, and revised-data information. The public research repository distinguishes comparisons in which each information set learns its own regimes from comparisons using one fixed classifier. It documents specification sensitivity and the limits of the retrospective design.

![Retrospective reductions in filtered regime-probability disagreement under three comparison designs](assets/thesis-comparison.png)

The figure uses the released aggregate results, with the design and reference kept explicit. All three comparisons use full-sample fitting. Forward filtering alone does not establish a historical real-time, out-of-sample evaluation. [Source table](projects/senior-honors-thesis/Code%20Revisions/V2.1/results/archived/summary.csv) · [Definitions](docs/RESULTS_AND_VERSIONS.md#thesis-result-definitions).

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

The [version and results record](docs/RESULTS_AND_VERSIONS.md) distinguishes completed academic work, retrospective diagnostics, exploratory pilots, and synthetic examples. [Portfolio and strategy extensions](docs/RESEARCH_AGENDA.md) are a separate proposed research agenda. A reported backtest is not a live investment record.

The public collection excludes the private nowcasting engine and private strategy implementation. [Figure sources and regeneration](scripts/README.md) · [Release checks](SECURITY.md) · [Consolidation record](MIGRATION.md).

**Index updated: 14 December 2026.**
