# Synthetic report preview

**Current-version preview:** [Open the 1.0.6 HTML report](https://evenmorrow-migration-preview-aaaaaaaaaaaaa5.vercel.app/migration-gate-review.html) without a download or account. It is an unchanged export from a different synthetic fixture: one map row, one crawl row and two inventory URLs, producing one error, three warnings and one information finding. [Inputs, CSV and comparison limits](../comparison-notes/2026-12-01-clienvora.md#follow-up-the-same-values-in-migration-gate-106).

**Historical files below:** this directory's exported HTML/CSV remain the original 1.0.2 two-map-row example. They have not been regenerated or relabeled as current output.

[Open the rendered report](https://migration-gate-free.onrender.com/report-preview/migration-gate-review.html) · [Inspect the CSV output](migration-gate-findings.csv) · [Download the HTML report](https://raw.githubusercontent.com/vicatnight/migration-gate-free/main/report-preview/migration-gate-review.html)

These are actual files exported using the unchanged **Migration Gate 1.0.2** paid application and the three public [example CSVs at commit b13db02](https://github.com/vicatnight/migration-gate-free/tree/b13db02280f09e1de4e422132121326945885462/examples). The report name was set to “Synthetic example — AI-created, not a customer review.” The application and report are AI-created; this is not customer validation.

The fixture contains **2 redirect rows**, **2 destination-crawl rows** and **3 old inventory URLs**. Its four findings are:

| Severity | Check | Supplied evidence |
| --- | --- | --- |
| Error | `DESTINATION_NOT_200` | A destination has a supplied 404 status. |
| Warning | `DESTINATION_INDEXABILITY` | A destination has supplied noindex evidence. |
| Warning | `CANONICAL_DIFFERS` | A supplied canonical differs from the destination. |
| Warning | `INVENTORY_UNMAPPED` | An old URL has no mapping decision. |

The domains are reserved examples. No URLs were crawled. These checks do not establish deployed redirect behavior, migration readiness or search performance. The report leaves reviewer decisions and approvals blank.

## Reproduce the findings

Load the three public example files into the [free 25-row checker](https://migration-gate-free.onrender.com/), then choose **Review files**. The same four findings appear on screen. The free checker does not export reports.

In the [US$49 paid kit](https://merithead.gumroad.com/l/migration-gate-agency?utm_source=github&utm_medium=report_preview), use **Export findings CSV** and **Save review report**. The paid kit supports 5,000 redirect rows and one organization with up to five users. Read its input, license and delivery limits before buying. Generated report timestamps vary between runs.

## Follow a finding through review

[See one worked handoff example](handoff-example.md): a supplied 404 becomes an open review item with a proposed action, responsible role and evidence needed for a decision. These are manually written suggestions for this synthetic case, not automated assignments or completed repairs. The exported files below remain unchanged.

## File integrity

- `migration-gate-findings.csv` — 677 bytes; SHA-256 `9b9e2c152212df48004b35f32dccdcf75705aaf91b3a021ae0aa5c7cbcf08637`.
- `migration-gate-review.html` — 2,595 bytes; SHA-256 `ed724f0a60f94ee2de8c4c577a1b996be3fc6629aac528214e91299301a31934`.

The exported files have not been edited. The rendered preview is served directly by Render as the same HTML file; no JavaScript or viewer account is needed. The original report can be downloaded above. No paid application code is included here.
