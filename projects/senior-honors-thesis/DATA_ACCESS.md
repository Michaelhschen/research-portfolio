# Access to source data

The public portfolio preserves the thesis code and selected aggregate results. It omits these three legacy workbooks because their redistribution permissions were not established during consolidation:

| Original filename | Source |
| --- | --- |
| `ISM Manufacturing New Orders.xlsx` | [Institute for Supply Management manufacturing report](https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/) |
| `ISM Manufacturing PMI.xlsx` | [Institute for Supply Management manufacturing report](https://www.ismworld.org/supply-management-news-and-reports/reports/ism-pmi-reports/) |
| `Philly Fed BOS.xlsx` | [Federal Reserve Bank of Philadelphia Manufacturing Business Outlook Survey](https://www.philadelphiafed.org/surveys-and-data/regional-economic-analysis/manufacturing-business-outlook-survey) |

Obtain data directly from the relevant provider and comply with its terms. A fresh download may differ from the archived snapshot because of revisions or changes in format. The omission does not change the reported historical estimates and no estimates were rerun as part of this reorganization.

Original source paths and Git blob identifiers are recorded in the portfolio [migration manifest](../../docs/migration-manifest.json). They identify omitted files; they do not provide the file contents or a redistribution license.

The revised V2.1 workflow also requires additional historical inputs that were already excluded from the public release. Consult [DATA_REQUIREMENTS.md](Code%20Revisions/V2.1/DATA_REQUIREMENTS.md) before attempting historical reproduction. Aggregate output tables cannot replace observation-level inputs.
