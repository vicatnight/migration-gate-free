# Synthetic report preview

[Open the rendered report](https://app.superset.sh/page/migration-gate-report-preview-synthetic-example-afdvj1) · [Inspect the CSV output](migration-gate-findings.csv) · [Download the HTML report](https://raw.githubusercontent.com/vicatnight/migration-gate-free/main/report-preview/migration-gate-review.html)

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

Load the three public example files into the [free 25-row checker](https://app.superset.sh/page/migration-gate-free-redirect-map-checker-f0x1dt), then choose **Review files**. The same four findings appear on screen. The free checker does not export reports.

In the [US$49 paid kit](https://merithead.gumroad.com/l/migration-gate-agency?utm_source=github&utm_medium=report_preview), use **Export findings CSV** and **Save review report**. The paid kit supports 5,000 redirect rows and one organization with up to five users. Read its input, license and delivery limits before buying. Generated report timestamps vary between runs.

## File integrity

- `migration-gate-findings.csv` — 677 bytes; SHA-256 `9b9e2c152212df48004b35f32dccdcf75705aaf91b3a021ae0aa5c7cbcf08637`.
- `migration-gate-review.html` — 2,595 bytes; SHA-256 `ed724f0a60f94ee2de8c4c577a1b996be3fc6629aac528214e91299301a31934`.

The exported files have not been edited. The rendered preview is hosted by Paradev, which adds its own viewer and page styles. The original report can be downloaded above. No paid application code is included here.
