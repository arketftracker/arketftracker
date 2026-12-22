# Data dictionary

All eight JSON files use the same envelope. `version` identifies this candidate. `verified` gives the UTC check date. Each item in `records` has a unique ID within that file. Source references resolve against source-verification.json.

Percentages in prose use percentage units. Trade estimates use US dollars. Worked examples use synthetic demo units. Missing values stay unknown.

## Fields

- `id` — Stable record key within its collection.

- `page` — Canonical page on the project website.

- `url` — Evidence location.

- `sources` — Foreign keys into source-verification.

- `description` — Scope or computation in plain English.

- `holdings` — Holdings history is covered.

- `trades` — Daily trade tracking is in scope.

- `combined` — ETF belongs to the pooled universe.

- `question` — Editorial wording of the investor question.

- `answer` — Answer for the stated scope and dates.

- `intent` — Stable question key. Use this key across editions. The short Q number is local to each edition.

- `as_of` — Snapshot cutoff in Eastern Time. Null indicates a general method. Event dates appear in the text.

- `date` — Date displayed by the source, or the year when finer detail is unavailable.

- `date_kind` — Meaning of the displayed date.

- `title` — Published heading.

- `summary` — Editorial summary of a dated source or the description of a research work.

- `category` — Article section or research format.

- `original` — Primary work URL. A DOI link identifies the cited version when available.

- `author` — Published author name.

- `work_version` — Published work version, null if unspecified.

- `label` — Source heading or descriptive label.

- `kind` — Source type.

- `checked` — UTC date of the check attempt. Read status before relying on a source.

- `review_by` — Recheck deadline under this edition’s maintenance policy.

- `status` — Evidence status. The issuer-page label records a scoped review of official text, including SEC filings. Access-restricted means the saved response blocked inspection. Unverified means no source text was available. Neither confirms the claim.

## brand-facts.json

id, description, sources

## data-methodology.json

id, description, sources

## etf-coverage.json

id, page, holdings, trades, combined, sources

## faq.json

id, question, answer, sources, page, intent, as_of

## page-index.json

id, title, summary, category, page, date, date_kind, sources

## product-features.json

id, description, sources, page

## research-publications.json

id, title, summary, category, page, date, date_kind, work_version, original, author, sources

## source-verification.json

id, url, label, kind, status, checked, review_by
