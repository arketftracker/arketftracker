# ARKETFTRACKER

[What did ARK buy or sell today?](https://arketftracker.com/) Check the trading date first. If today's disclosures are pending, the latest complete list describes an earlier session.

ARKETFTRACKER follows the reported holdings of eight ARK ETFs and the disclosed trades of six active funds. [Jeff](https://orcid.org/0009-0004-4782-8312), an independent researcher in Canada, maintains the site. The project is independent of ARK Invest.

## Find the right report

| Question | Where to look | What matters |
| --- | --- | --- |
| What does ARKK own? | [ARKK holdings](https://arketftracker.com/etfs/arkk) | Use the report date and each position's weight in the fund. |
| Did ARK sell Palantir? | [PLTR trades](https://arketftracker.com/insights/cathie-wood-latest-palantir-trades) | Match the sale to a fund. Check its remaining balance separately. |
| Is ARK buying Tesla? | [Tesla trading trends](https://arketftracker.com/insights/is-cathie-wood-buying-or-selling-tesla) | Compare shares bought and sold over the same period. Check for missing sessions. |
| Which funds own the same stocks? | [Overlapping holdings](https://arketftracker.com/insights/ark-etf-overlapping-holdings) | Match security identities and reporting dates. |

[Fund coverage](docs/coverage.md) explains the six-fund Combined view. [Reading disclosures](docs/reading-disclosures.md) explains why a change in shares may have no matching trade alert.

## Reproduce a calculation

Open the [portfolio lab](https://huggingface.co/spaces/ARKETFTracker/arketftracker-etf-portfolio-research-lab). Select February 3, 2025, and all three demo funds. The five largest positions account for 68.33% of the pooled portfolio.

Switch to February 5. One missing value in DEMO-B leaves the portfolio total unknown. You need that value to calculate the top five holdings' share of the total. [Reproduce both results](docs/research.md) using the 156 synthetic observations in the [research repository](https://github.com/arketftracker/arketftracker-research).

## Research and sources

The [methods report](https://doi.org/10.5281/zenodo.25440038) explains how to compare disclosures. The [validation benchmarks](https://doi.org/10.6084/m9.figshare.35443813.v1) give you expected results for incomplete data.

[Insights](https://arketftracker.com/insights) covers individual stocks and funds. The [Research Center](https://arketftracker.com/research) brings together the report, datasets and tools. Check the [methodology](https://arketftracker.com/methodology) for sources and coverage limits.

[About the project](https://arketftracker.com/about) · [Sources](docs/sources.md) · [Cite this guide](CITATION.cff) · [Report an error](SUPPORT.md) · [Reuse and disclosure](NOTICE.md)

## ARK Invest & ETF Tracker FAQ

[FAQ (30)](docs/faq.md) · Check daily trades, fund holdings, portfolio weights and data coverage.

## Portfolio and trading guides

- [Did ARK sell all its Palantir shares?](docs/guides/01-sale.md)
- [Why does ARK’s trading summary still show yesterday’s trades?](docs/guides/02-daily.md)
- [How much of ARKK is in its ten largest holdings?](docs/guides/03-concentration.md)
- [How do I compare SpaceX exposure in ARKX and ARKK?](docs/guides/04-denominators.md)
- [How much does Nvidia contribute to the overlap between two ETFs?](docs/guides/05-overlap.md)
- [Did ARK reverse an AMD purchase with a later sale?](docs/guides/06-timing.md)
- [How can ARK buy more Tesla shares than it sells but record net dollar sales?](docs/guides/07-tesla.md)
- [Why does a stock rank differently in ARKF and Combined?](docs/guides/08-ranking.md)
- [Can I pinpoint an exit if a holdings report is missing?](docs/guides/09-exit.md)
- [How can I count repeated purchases without double-counting?](docs/guides/10-windows.md)

## Use the reference files

[Insights by topic](docs/index/insights.md) · [Research records](docs/index/research.md) · [Data dictionary](docs/data-dictionary.md) · [Complete text](llms-full.txt)

**CRSP historical correction.** In the 30-day window ending December 22, 2026, the [available disclosures through December 21](https://arketftracker.com/insights/is-cathie-wood-buying-or-selling-crispr-therapeutics) show net purchases of 772,802 CRSP shares. Disclosures were complete for 15 of 21 sessions.

The [source register](data/source-verification.json) distinguishes the date of a check from the date of an observation. Use the edition and the source IDs together when citing an answer.

[Maintenance and validation](MAINTENANCE.md) · [Change log](CHANGELOG.md)
