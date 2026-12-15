# Michael H. Chen — Research Portfolio

My research asks how information changes economic inference and when better inference improves decisions. These selected projects cover macroeconomic regime detection, GDP forecast evaluation, portfolio allocation for investors and pension funds, comparative aviation innovation, exploratory labor economics, and economic policy.

## Selected research and policy work

| Project | Research question or objective | Materials |
| --- | --- | --- |
| **Macroeconomic regime detection** | Can GDP and inflation nowcasts help identify the current state of the U.S. economy? | [Revised thesis presentation (PDF, 14 slides)](projects/senior-honors-thesis/presentation/Michael_Chen_Thesis_Presentation.pdf) · [Thesis and code](projects/senior-honors-thesis/) · [What changed since April](docs/RESULTS_AND_VERSIONS.md#presentation-revisions) |
| **U.S. GDP nowcast evaluation** | How does a research nowcast compare with GDPNow at matched historical forecast dates? | [Evaluation, results, and scoring example](projects/gdp-nowcast-evaluation/). Historical comparison; the public scoring example uses synthetic data. |
| **HMM portfolio allocation** | When did changing weights improve on a fixed portfolio? | [Equity styles and stock/bond switching](projects/hmm-portfolio-allocation/) · [Two full-information HMM experiments](projects/hmm-portfolio-allocation/full-information/) · [Proposed HSMM/HMM study](docs/RESEARCH_AGENDA.md) |
| **South Dakota pension allocation** | How should a public pension balance long-term growth and near-term benefit payments? | [Academic case study](projects/south-dakota-pension/) · [Investment memo (PDF, 2 pages)](projects/south-dakota-pension/paper/SDRS_Portfolio_Reallocation_Brief_Michael_Chen.pdf) |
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

### GDP forecast evaluation

The evaluation compares forecasts on matched issue dates and reports the target vintage, horizon, and uncertainty.

![Mean absolute GDP forecast error at three matched historical forecast horizons](assets/gdp-forecast-errors.png)

The historical sample covers 29 quarters and 87 checkpoints. Both forecasts are scored against the BEA's third estimate; GDPNow targets the advance estimate. The apparent historical advantage varies across periods and is not established as a general forecasting advantage. The public scoring example demonstrates evaluation arithmetic with invented data and does not reproduce or release the underlying forecasting engine. [Historical table and qualifications](projects/gdp-nowcast-evaluation/).

## Investment research and portfolio management

### From regime forecasts to portfolio allocation

I [tested two allocation decisions](projects/hmm-portfolio-allocation/). In 2020–2026, a fixed mix of dividend, value, momentum, bonds and gold returned **10.63%** annualized, slightly ahead of the macro HMM's **10.62%**. In a separate 2013–2026 market study, switching entirely between stocks and intermediate Treasuries earned **7.89%** versus **9.32%** for a fixed 60/40 in the same ETFs. Both comparisons include modeled trading costs.

Would earlier access to revised economic data have changed the answer? In [two full-information HMM experiments](projects/hmm-portfolio-allocation/full-information/), I compared each strategy with a fixed portfolio holding its average weights. The three-fund HMM trailed by **7.72 basis points a year**. The five-investment HMM gained **11.71 basis points a year**, with little benefit from rotating equity styles. Both tests rely on hindsight.

These mixed results motivate a [proposed HSMM/HMM study](docs/RESEARCH_AGENDA.md). I would test whether the duration of a macroeconomic regime helps set risk limits and whether daily market signals improve timing within those limits.

<details>
<summary>Python examples for fixed allocations and a full switch</summary>

```python
from allocations import style_weights, stock_bond, switch

# Dividend, value, momentum, bonds and gold
styles = style_weights(equity=0.60, gold=0.05, momentum_share=1/3)

# Choose a target at each monthly rebalance
balanced = stock_bond(0.60)   # 60% stocks and 40% bonds
favorable = switch(True)      # all stocks
stressed = switch(False)      # all bonds
```

Run these examples from the [allocation project](projects/hmm-portfolio-allocation/). The [accounting code](projects/hmm-portfolio-allocation/allocations.py) accepts supplied signals and includes trading costs. The [study notes](projects/hmm-portfolio-allocation/METHODS.md) explain how the historical controls were constructed.

</details>

### South Dakota Retirement System

In a Tufts case study, I compared four ways to invest a **$15 billion public pension portfolio**. I proposed holding 30% in short-term Treasuries to help fund benefit payments. That liquidity comes with reinvestment risk. If yields fell from 4% to 3%, annual income on the same balance would fall by **$45 million**.

**[Read the two-page investment memo](projects/south-dakota-pension/paper/SDRS_Portfolio_Reallocation_Brief_Michael_Chen.pdf)** · [Compare the four portfolios](projects/south-dakota-pension/README.md#four-portfolios) · [See the proposed weights](projects/south-dakota-pension/README.md#proposed-allocation)

## Institutions and innovation

The [cargo-drone paper](projects/low-altitude-economy/) examines middle-mile aviation through technology and operations management. It develops a qualitative comparative argument about institutional conditions and firm strategy. The project page distinguishes the recovered course manuscript from its separately dated factual correction and identifies unresolved source questions.

## Policy and communication

- **[Bridging the Fiscal Gap](projects/fiscal-challenge/):** selected slides from the Tufts team's 2026 Fiscal Challenge presentation. This is team-authored work; Michael's documented role is founder and team lead.
- **[Canada's China Trade Reset, Explained](https://live.natoassociation.ca/canadas-china-trade-reset-explained/):** economic-policy article by Michael Chen, published by the NATO Association of Canada in 2026.

## Reading and reproduction

Each project README states its evidence status, the materials available, and the boundaries of reproduction. Use the linked paper or summary for an overview, then its project folder for methods and supporting material. Each project keeps its own input, dependency, and reproduction requirements. Run its commands from that project folder, not from the portfolio root. AI-assisted contributions to code, analysis, or documentation are described in the individual projects where applicable.

The [version and results record](docs/RESULTS_AND_VERSIONS.md) distinguishes completed academic work, retrospective diagnostics, exploratory pilots, and synthetic examples. A reported backtest is not a live investment record.

The public collection excludes the private nowcasting engine and private strategy implementation. [Figure sources and regeneration](scripts/README.md) · [Release checks](SECURITY.md) · [Consolidation record](MIGRATION.md).

**Index updated 15 December 2026.**
