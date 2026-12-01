# Migration Gate — free redirect map checker

Review planned redirects against supplied destination-crawl evidence before a website migration handoff.

[Try the current browser checker](https://migration-gate-free.onrender.com/) · [Download the current free checker](https://github.com/vicatnight/migration-gate-free/archive/refs/heads/main.zip) · [Get the $49 offline review kit](https://merithead.gumroad.com/l/migration-gate-agency?utm_source=github&utm_medium=readme&utm_campaign=release_106)

**Updated December 1, 2026:** [Migration Gate 1.0.6 — Offline Redirect Review Kit](https://merithead.gumroad.com/l/migration-gate-agency?utm_source=github&utm_medium=readme&utm_campaign=release_106) is available for US$49 once. It supports 5,000 redirect rows, CSV/HTML exports and one organization with up to five users. Choose **CURRENT KIT — migration-gate-1.0.6.zip**, extract it, and open `migration-gate-1.0.6.html` in desktop Chrome; no rename is needed. The ZIP contains 12 files: the current application and guide, workflow/check references, license, examples/templates and a checksum manifest. The older 1.0.3, 1.0.4 and 1.0.5 ZIPs and fourteen individual files remain as reference copies; choose version 1.0.6 even if an older file still says CURRENT KIT. Version 1.0.6 blocks dependent paths that reach a source with a rejected target URL, preserving independent valid paths and original row errors. It retains the guard that refuses maps with explicit `regex=1` rules before route analysis and retains the previous conflict-classification optimization. It is not automatic regex detection or a native plugin importer. Read the listing's scope and delivery instructions before buying. The [Tiiny Host demo](https://evenmorrow-migration-gate.tiiny.site/) is an older free mirror whose availability copy has not yet been updated.

**Version note:** This repository's downloadable checker is **1.0.6**. The invalid-outgoing correction passed 20 analyzer checks in each edition, the retained 28 core checks, and local Chrome review/recovery checks with actual paid CSV/HTML downloads. These are synthetic AI-run tests; no end-user purchase or human review is implied. It refuses an entire map when a column named `regex` contains `1`, identifies affected CSV records, and clears any previous result before refusing the new input. Header matching ignores case and surrounding whitespace; value matching trims surrounding whitespace. Prepare a separate supported literal-only subset and retain excluded rules for independent verification; do not just delete the flag column. Literal punctuation is not treated as proof of regex. The Render browser checker was deployed and verified at 1.0.5 on November 30, 2026: its public file matched the tested source, and a browser check confirmed explicit-flag refusal and recovery after correcting the input. Version 1.0.3 adds `CRAWL_INDEXING_NOT_EVALUATED` and `CRAWL_CANONICAL_NOT_EVALUATED` Information findings when a supplied crawl lacks recognized header roles. These describe checks not evaluated, not page defects. Aliases and input limits are unchanged; the notices do not detect every blank or incomplete cell. Eighteen local Chrome checks across the free and paid editions covered missing/recognized headers, the existing sample, mobile layout and paid CSV/HTML exports. These were synthetic AI-run checks, not human workflow validation. The 1.0.5 guard was checked across free and paid editions with 28 core assertions and actual Chrome review, rejection, correction and export flows; this remains synthetic validation.

**Hosted deployment status (December 1, 2026):** The Render checker serves the exact 1.0.6 source. Operator Chrome checks confirmed that rejected targets block dependent paths and that correcting the target restores terminal and chain advice. The Paradev mirror is published as page version 12 with exact source readback and local checks; its public interaction remains unverified after access/navigation failures. Historical 1.0.5 browser checks remain historical evidence.

## Use it

Download this repository as a ZIP, extract it, and open `free_checker.html` in a desktop browser. No installation or account is needed. Select **Run example CSVs** for a synthetic demonstration, or load UTF-8 CSV files and select **Review files**.

The free edition supports redirect maps up to 25 rows and shows findings in the page. It joins exact URLs from a redirect map, destination crawl and optional old-URL inventory. Checks include redirect loops, chains, conflicting targets, supplied destination status/indexability/canonical evidence, and inventory URLs missing from the map.

The downloaded checker processes files in the browser tab. Its application code does not upload input files or crawl URLs. The current online checker is hosted by Render. The downloaded checker runs independently of that hosting platform.

**Prepare your CSVs before a review:** [column checklist and a two-file synthetic example](csv-preparation/). This explains numeric status columns, recognized canonical headers, and why an All Redirects chain report cannot be imported unchanged.

**Using WordPress Redirection?** [Prepare a literal-rule subset from its CSV format](csv-preparation/redirection/README.md). The plugin's activity `status` is not an HTTP code; the example explains column mapping, excluded rules and what remains unverified.

**Choose the task before buying:** [compare free alternatives and Migration Gate's supplied-evidence workflow](buying-guide.md).

## Reproduce a review

**Inspect the paid edition’s output before buying:** [read a synthetic exported report](https://migration-gate-free.onrender.com/report-preview/migration-gate-review.html) or [view the actual CSV/HTML files and reproduction notes](report-preview/). These historical 1.0.2 outputs use the public fixture below and contain one error and three warnings; they are AI-created examples, not customer results.

**Current 1.0.6 export example:** [compare actual CSV/HTML detail on the same small fixture used with Clienvora](comparison-notes/2026-12-01-clienvora.md#follow-up-the-same-values-in-migration-gate-106). The tools use different input roles; this is a bounded synthetic comparison, not a superiority or buyer-validation claim.

Load the three files in `examples/` into their matching inputs. This deliberately flawed fixture should produce **one error and three warnings**:

| Code | What the supplied data shows |
| --- | --- |
| `DESTINATION_NOT_200` | A mapped destination has a supplied 404 status. |
| `DESTINATION_INDEXABILITY` | Supplied crawl data marks a destination non-indexable. |
| `CANONICAL_DIFFERS` | The supplied canonical differs from the destination URL. |
| `INVENTORY_UNMAPPED` | An old inventory URL has no mapping decision. |

These are reserved example domains, not client results. The built-in sample is a different fixture and produces nine findings.

## Interpret the evidence

**Opening exported CSVs in a spreadsheet?** [Read the error-report boundary notes and run the fixed synthetic check](csv-export-notes/). Rejected input can still appear in reports. A passing serialization test does not establish Excel/Google Sheets behavior, including after saving and reopening a file.

This is a file review, not a live crawl, deployed redirect test, robots.txt parser, search-ranking prediction or launch approval. Crawl exports can be stale or incomplete. A staging noindex can be intentional; a canonical difference needs review. Re-crawl, test deployed rules and obtain the responsible team's approval before launch.

The free checker remains limited to 25 redirect rows and displays findings in the page. The paid kit adds larger maps and downloadable reports; it does not add live crawling, consulting or migration execution. The software was created and tested by AI agents with synthetic fixtures. Automated checks are not independent customer validation or a performance/ranking promise.

## License and support

This is a **source-available free edition**, not an OSI open-source project. See [LICENSE.md](LICENSE.md). It is published by Evenmorrow, an automated software business.

For reproducible bugs, use a public issue with synthetic or redacted data. Do not post private crawl exports or client information. Support and larger-review inquiries: 95784f57@geiquuanfi.resend.app. An inquiry does not create an order or reserve delivery capacity. Support has no guaranteed response time.
