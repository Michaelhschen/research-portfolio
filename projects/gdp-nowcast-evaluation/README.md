# Evaluating real-time U.S. GDP nowcasts

**Michael H. Chen** · Empirical macroeconomics

How much error remained in a U.S. GDP forecast one business day before the advance release? This study compared a research nowcast with the Atlanta Fed's GDPNow on matched historical issue dates. This repository documents the evaluation and includes a small Python scoring example.

## Historical results

![Mean absolute GDP forecast error at matched historical horizons](../../assets/gdp-forecast-errors.png)

The sample spans 2014Q3 through 2021Q3. There are 29 quarters and three forecast checkpoints per quarter. Growth is measured at an annualized quarter-over-quarter rate. Mean absolute error (MAE) is the average absolute difference between a forecast and the eventual outcome, in percentage points.

| Business days before advance GDP | Matched issues | Research nowcast MAE | GDPNow MAE |
| --- | ---: | ---: | ---: |
| 20 | 29 | 1.276 | 1.396 |
| 10 | 29 | 1.262 | 1.168 |
| 1 | 29 | 0.993 | 1.165 |
| All checkpoints | 87 | 1.177 | 1.243 |

The research nowcast's largest advantage in this sample came one business day before release. GDPNow had the lower error at ten business days. Both forecasts were scored against the BEA's **third estimate**. GDPNow targets the **advance estimate**, so this table answers a different question from how accurately GDPNow predicts its own release target.

The 87 forecasts share 29 realized outcomes. Model development overlapped this period. Across all checkpoints, root mean squared error (RMSE) was 1.798 percentage points for the research nowcast and 1.989 for GDPNow. Before 2020, those figures were 1.040 and 0.868. A paired four-quarter block bootstrap put the full-period RMSE difference (research minus GDPNow) between −0.525 and +0.227 points at 95% confidence. The historical advantage therefore remains uncertain.

## Run the scoring example

```sh
python score.py
```

Python 3.10 or newer is sufficient. The six observations in [synthetic_example.csv](synthetic_example.csv) are invented. The script computes MAE and RMSE on the same rows for both forecasters. For the sample file, the model and benchmark have MAEs of 0.50 and 0.75 percentage points. The historical table above reports study-level summaries. The example illustrates the arithmetic using its own data.

To score your own paired forecasts, run `python score.py path/to/paired.csv` with the same columns. Use one row per quarter and checkpoint, the same realized growth rate for both forecasts, and consistent units throughout.

## Data sources

- [BEA GDP releases](https://www.bea.gov/data/gdp/gross-domestic-product)
- [Federal Reserve Bank of Atlanta GDPNow](https://www.atlantafed.org/research-and-data/data/gdpnow)
- [ALFRED historical economic data vintages](https://alfred.stlouisfed.org/)

AI-assisted tools helped prepare and check the evaluation example and documentation.
