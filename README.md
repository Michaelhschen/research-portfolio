# Michael H. Chen — Research Portfolio

My research asks how information changes economic inference and when better inference improves decisions. These selected projects cover macroeconomic regime detection, GDP forecast evaluation, exploratory labor economics, and comparative aviation innovation.

## Selected research

| Project | Research question | Materials and status |
| --- | --- | --- |
| **Macroeconomic regime detection** | How does adding timely GDP and inflation information change inferred economic regimes? | [Thesis research and code](projects/senior-honors-thesis/). Completed academic project with continuing methodological revisions; headline comparisons are retrospective. |
| **Real-time U.S. GDP nowcast evaluation** | How does a research nowcast compare with GDPNow at matched historical forecast dates? | [Evaluation, results, and scoring example](projects/gdp-nowcast-evaluation/). Historical comparison with documented uncertainty; the public example uses synthetic data. |
| **Cargo-drone innovation in China and the U.S./Europe** | How do certification, financing, and technological choices shape commercialization? | [Course paper PDF](projects/low-altitude-economy/paper/Chen_Divergent_Innovation_in_Aviation_2025.pdf) · [Project and review notes](projects/low-altitude-economy/). Recovered V1.3 course dissertation, dated June 2025; specific technical and source checks remain open. |
| **AI exposure and sectoral Beveridge curves** | Did industries with greater language-model exposure experience a different vacancy–unemployment relationship after ChatGPT's release? | [Exploratory analysis and replication materials](projects/ai-labor-frictions/). Completed pilot; estimates are sensitive to specification and causal interpretation remains unresolved. |

## Macroeconomic research

### Regime detection

The thesis combines dimension reduction with latent-state models to compare lagged, nowcast-augmented, and revised-data information. The public research repository distinguishes comparisons in which each information set learns its own regimes from comparisons using one fixed classifier. It documents specification sensitivity and the limits of the retrospective design. Forward filtering alone does not establish a historical real-time, out-of-sample evaluation.

### GDP forecast evaluation

The evaluation compares forecasts on matched issue dates and reports the target vintage, horizon, and uncertainty. Its public materials separate the historical study summaries from an invented-data scoring example. The example demonstrates evaluation arithmetic; it does not reproduce or release the underlying forecasting engine. The apparent historical advantage varies across periods and is not established as a general forecasting advantage.

### Portfolio and strategy extensions

The next question is whether changes in estimated macroeconomic conditions improve investment decisions after accounting for risk, exposure, timing, and costs. Research on allocation and strategy selection motivates comparison with simple controls and separate evaluation of information quality and investment utility.

A **proposed** extension combines a slower macroeconomic hidden semi-Markov model (HSMM), which represents regime duration and risk limits, with a market hidden Markov model (HMM) for tactical state probabilities. Component pilots do not establish the performance of the combined architecture. Walk-forward validation, realistic execution assumptions, and ablation tests remain part of the research agenda.

## Comparative aviation innovation

The [cargo-drone paper](projects/low-altitude-economy/) examines middle-mile aviation through technology and operations management. It develops a qualitative comparative argument about institutional conditions and firm strategy. The archived manuscript retains its original text and is accompanied by explicit review notes; it is not represented as a peer-reviewed article or a fully revised submission version.

## Reading and reproduction

Each project README states its evidence status, the materials available, and the boundaries of reproduction. Use the linked paper or summary for an overview, then its project folder for methods and supporting material. Each project keeps its own input, dependency, and reproduction requirements. Run its commands from that project folder, not from the portfolio root. AI-assisted contributions to code, analysis, or documentation are described in the individual projects where applicable.

## Evidence and documentation standards

Completed academic work, retrospective diagnostics, exploratory pilots, synthetic examples, and proposed experiments are labelled separately. A reported backtest is not a live investment record. Full-sample fitting and forward filtering do not by themselves establish out-of-sample performance. The proposed HSMM/HMM hierarchy has not been validated as a combined system.

Each project should document its research question, author contribution, data source and availability date, sample, target and units, method, benchmark, validation design, results, uncertainty, limitations, and reproduction boundary. Changes to specifications and results should remain traceable to a dated version. Negative and inconclusive results remain part of the record.

The public collection excludes the private nowcasting engine and private strategy implementation. Before adding material, review credentials, data redistribution rights, notebook outputs, document comments and metadata, and any proprietary parameters. See [release checks](SECURITY.md) and the [consolidation record](MIGRATION.md).

**Index updated: 7 December 2026.**
