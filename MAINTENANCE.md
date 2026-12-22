# Maintaining the knowledge base

Use Python 3.9 or newer, Node.js with Ajv 8 and ajv-formats 2, and curl. Run commands from the repository root. A fresh GitHub checkout omits the dataset export. Run `python3 scripts/export.py` before verification to produce the local Hugging Face files. Keep them out of the GitHub commit.

1. Reopen each source before changing a claim. Check the reporting period and universe. Keep historical examples dated. Compare the public title and canonical URL with the index. Record exceptions separately.
2. Edit the eight collections in data/ and the original Markdown guides. Keep the research subset of page-index consistent with research-publications. For FAQs, edit the approved intent record first and regenerate the public FAQ collection from it. Keep the permanent intent key when the display order changes. Update the edition, check dates and change log after review. Never advance a verification date just because the page responds.
3. Run `python3 scripts/export.py` to rebuild both indexes, the FAQ, full text and dataset files. Run `python3 scripts/verify.py` to test local consistency. Run `python3 scripts/check_links.py` for a separate public URL audit. Review redirects and access restrictions individually.
4. For a weekly review, check overdue sources first. The candidate allows 30 days for product and article checks and 90 days for research records. Revisit any changed disclosure sooner. Review the actual content after a redirect.
5. Compare the generated files with the proposed release. Keep publication separate from validation. Obtain approval before pushing either repository or dataset. After release, compare the public files and card against the approved revision.

A passing check confirms internal agreement. It cannot establish that every issuer disclosure is complete.

Use `python3 scripts/compare.py research.html profile.md` with fresh, public snapshots to check identity and research links. Supply a third argument pointing to a downloaded dataset revision to check the card and all four files byte for byte. Record both revision IDs. A local export check alone cannot confirm publication.
