# AI exposure and sectoral Beveridge curves

**Michael H. Chen** · Exploratory labor economics

Did industries with greater occupational exposure to language models experience higher vacancies at a given unemployment rate after the public release of ChatGPT? This pilot uses a current-vintage panel of U.S. industries and December 2022 as the first full post-release month.

## Result

The baseline coefficient on exposure × post was **−0.0180 log points** per standard deviation of exposure. Its descriptive industry-clustered 95% interval was **[−0.0721, +0.0361]**. Moving the sample start to January 2019 changed the estimate to +0.0235. Adding industry-specific linear trends changed it to +0.0671. In the event study the exposure gradient also varied before the release. These results leave the direction and causal interpretation unresolved.

The baseline includes **nine private-industry groups and 1,251 complete industry-month observations** from January 2015 through August 2026. The input panel includes a tenth group, leisure and hospitality, whose employment weights cover some local-government jobs. A separate sensitivity check includes it. October 2025 is missing from the matched baseline. The fixed effects capture common date shocks and industry-specific monthly seasonality. Standard errors are clustered by industry. With nine clusters, the interval is descriptive. The exhaustive wild-cluster check gives p = 0.418 across 512 sign patterns.

![Exposure gradient over time relative to January through November 2022](figures/labor-event-study.png)

## Run the analysis

Run from this project directory (`projects/ai-labor-frictions/` within the portfolio).

```sh
python -m pip install -r requirements.txt
python src/analyze.py
python verify.py
```

The script joins two prepared files, fits 27 specifications, calculates the event study and wild-cluster check, and writes new outputs into a local `results/` folder. [Reference estimates](reference/specification_results.csv) and [event-study values](reference/event_study.csv) preserve the original pilot's results. The reference category in the figure is January–November 2022. Its zero is imposed by the model.

## Data and identification

- [Current Population Survey](https://www.bls.gov/cps/), [Job Openings and Labor Turnover Survey](https://www.bls.gov/jlt/), and [Current Employment Statistics](https://www.bls.gov/ces/) provide the data underlying the monthly labor extract. CPS industry refers to a worker's last job. Nine vacancy rates use published JOLTS rates and the wholesale/retail group uses aggregate openings and payroll employment.
- [Felten, Raj, and Seamans exposure data](https://github.com/AIOE-Data/AIOE) and [BLS occupational employment data](https://www.bls.gov/oes/tables.htm) underlie the prepared industry exposure measures. The baseline applies language-model exposure scores to fixed 2019 occupational employment shares and standardizes across the nine baseline industries. The exposure scores were published later. They measure task exposure, whereas actual adoption can vary within each industry.
- [Labor inputs](data/labor.csv) contain the monthly logged outcomes and industry identifiers. [Exposure inputs](data/exposure.csv) contain industry-level aggregates, employment weights, and alternate exposure definitions. The source snapshot for the pilot was October 27, 2026. Reproduction here starts from the prepared aggregate inputs.
- A national release date does not assign AI use across firms. Cohort composition, sector demand, and changing employment classifications can also shift the measured relationship. Neither the baseline estimate nor a nonsignificant p-value establishes zero effect.

AI-assisted tools helped develop and check parts of the analysis code, reproduce the estimates, and prepare the technical documentation.
