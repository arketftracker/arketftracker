# How much of the portfolio sits in its five largest positions?

Use the [synthetic holdings](https://huggingface.co/datasets/ARKETFTracker/arketftracker-etf-research-methods) to check how a shared security affects the ranking. These 156 rows describe fictional funds and securities. All values are in demo units.

## Reproduce the pooled result

Open the [lab](https://huggingface.co/spaces/ARKETFTracker/arketftracker-etf-portfolio-research-lab) or download the [research repository](https://github.com/arketftracker/arketftracker-research) and open `index.html`. To check the arithmetic yourself, use `synthetic_holdings.csv`.

1. Select February 3, 2025, and all three funds. Keep rows marked `included`. Check that every expected position has a known value.
2. Group by security before ranking. SYN-ORBIT contributes 360,000 + 80,000 + 150,000 = 590,000 units. Ranking the rows first would treat one security as three separate positions.
3. Sort the pooled values from largest to smallest. The top five total 2,050,000 of 3,000,000 units, or 68.33%. The top ten total 2,780,000 units, or 92.67%.

For the Herfindahl–Hirschman Index (HHI), divide each pooled value by 3,000,000. Square each fraction and add the squares before rounding. Rounded to four decimal places, the HHI is 0.1223 on a scale from 0 to 1.

## What changes when a value is missing?

| Scenario in 2025 | Selection | Top five | Explanation |
| --- | --- | --- | --- |
| February 5 | All funds | Unavailable | DEMO-B lacks a value for SYN-QUARTZ. The pooled denominator is unknown. |
| February 5 | DEMO-A only | 81% | All of DEMO-A's values are known. The result covers that fund alone. |
| February 6 | DEMO-B only | 66% | SYN-QUARTZ has a known value of zero. The total is 1,000,000 units. |

## Find the original work

| Research Center record | Original work |
| --- | --- |
| [Methods report](https://arketftracker.com/research/methods-report) | [Reading ARK Invest ETF Disclosures: A Guide to Data Quality and Portfolio Concentration](https://doi.org/10.5281/zenodo.25440038) |
| [Validation benchmarks](https://arketftracker.com/research/validation-benchmarks) | [ETF Concentration Under Incomplete Observations: Synthetic Test Cases and Validation Benchmarks](https://doi.org/10.6084/m9.figshare.35443813.v1) |
| [Data dictionary and sample](https://arketftracker.com/research/synthetic-holdings) | [Synthetic holdings dataset](https://huggingface.co/datasets/ARKETFTracker/arketftracker-etf-research-methods) |
| [Interactive example](https://arketftracker.com/research/portfolio-lab) | [ETF Portfolio Research Lab](https://huggingface.co/spaces/ARKETFTracker/arketftracker-etf-portfolio-research-lab) |
| [Notebook](https://arketftracker.com/research/portfolio-notebook) | [ETF Portfolio Analysis and Cross-Fund Holdings](https://www.kaggle.com/code/arketftracker/etf-portfolio-analysis-and-cross-fund-holdings) |
| [Reproduction instructions](https://arketftracker.com/research/methods-repository) | [Source code and CSV](https://github.com/arketftracker/arketftracker-research) |

Cite the work you used. The two DOIs identify the report and its separate validation benchmarks.
