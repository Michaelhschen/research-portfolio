# Portfolio and strategy extensions

The [completed U.S. allocation experiment](../projects/hmm-portfolio-allocation/) used a single macroeconomic HMM. The strategy finished slightly behind a fixed allocation to the same investments after modeled costs. The next question is whether explicitly modeling regime duration and adding daily market signals improves decisions under comparable risk limits.

A **proposed** extension combines a slower macroeconomic hidden semi-Markov model (HSMM), which represents regime duration and risk limits, with a market hidden Markov model (HMM) for tactical state probabilities. Component pilots do not establish the performance of the combined architecture. Walk-forward validation, realistic execution assumptions, and ablation tests remain part of the research agenda.

The proposal moved here from the homepage on 14 December 2026. The completed single-model study was linked on 15 December 2026.

[Return to the portfolio](../README.md)
