# Portfolio figures

The two homepage figures are renderings of existing public aggregate results. The renderer does not fit a model, call a provider, access credentials, or use private forecasting inputs.

- **Thesis comparison:** selected filtered-probability rows in code release V2.1's archived `summary.csv`. The script checks the percentage-reduction arithmetic against the source column.
- **GDP forecast errors:** the three horizon rows in the GDP evaluation README's historical table. The separate synthetic scoring example is not used as historical evidence.

## Regenerate

From any directory, run `python /path/to/research-portfolio/scripts/build_portfolio_figures.py` with Matplotlib and NumPy installed.

Outputs are in [assets](../assets/): PNGs for GitHub display, SVGs for scalable inspection, and [figure-sources.json](../assets/figure-sources.json) recording source-file hashes and the exact plotted rows.

The documentation and figures were maintained with AI-assisted tools on 14 December 2026. These presentation changes do not establish a new empirical result.

[Return to the portfolio](../README.md)
