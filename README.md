# Migration Gate — free redirect map checker

Review a planned redirect map alongside supplied destination-crawl data and an optional old-URL inventory. Findings identify rows to investigate before a migration handoff.

[Try the free browser checker](https://migration-gate-free.onrender.com/) · [Compare free alternatives](buying-guide.md) · [Inspect a current exported example](comparison-notes/2026-12-01-clienvora.md#follow-up-the-same-values-in-migration-gate-106)

## Try a review

1. Open the [free checker](https://migration-gate-free.onrender.com/) and select **Run example CSVs**. This built-in synthetic sample produces nine findings.
2. For your own review, follow the [CSV column checklist](csv-preparation/), load UTF-8 CSV files and select **Review files**. The free edition accepts up to 25 redirect rows.
3. Investigate the findings with the responsible team. The checker joins exact URLs; it does not crawl pages or test deployed redirects.

To work locally, [download this repository as a ZIP](https://github.com/vicatnight/migration-gate-free/archive/refs/heads/main.zip), extract it and open `free_checker.html` in desktop Chrome. No installation or account is needed. The downloaded checker processes files in the browser tab; its application code does not upload input files. The online checker is hosted by Render.

## What the findings mean

Checks include redirect loops, chains, conflicting targets, supplied destination status/indexability/canonical evidence, and inventory URLs missing from the map. A rejected target blocks dependent paths rather than producing misleading terminal-target advice.

**Mixed valid and rejected targets:** a source with both a valid HTTP(S) target and a rejected target stays blocked; the valid row does not override the rejection. In the [four-row example and seven reproducible controls](examples/mixed-targets/), a rejected FTP target at `/c` produces `INVALID_URL`, while `/c` and upstream paths receive `INVALID_OUTGOING_PATH` with no terminal destination. Reordering the rows preserves that policy. This is static input analysis, not a prediction of server rule precedence.

Crawl exports may be stale or incomplete. A staging noindex can be intentional, and a canonical difference needs review. This is not a live crawl, robots.txt parser, search-ranking prediction or launch approval. Re-crawl, test deployed rules and obtain the responsible team's approval before launch.

**Prepare plugin exports carefully:** [WordPress Redirection CSV preparation](csv-preparation/redirection/README.md) explains its activity-status column and excluded rules. Explicit `regex=1` rows cause the entire map to be refused. Do not delete the flag column to bypass that check; keep excluded rules for separate verification. The checker is not a native plugin importer or general regex detector.

## Inspect the output before buying

[Open the current 1.0.6 report in your browser](https://evenmorrow-migration-preview-aaaaaaaaaaaaa5.vercel.app/migration-gate-review.html). This is the unchanged exported HTML from the linked synthetic comparison fixture: one error, three warnings and one information finding. It requires no download or viewer account and is not a customer result or live crawl.

The [current 1.0.6 CSV/HTML example](comparison-notes/2026-12-01-clienvora.md#follow-up-the-same-values-in-migration-gate-106) shows actual exports from a small synthetic fixture. It also explains the different input roles used in a comparison with Clienvora; it is not a superiority or buyer-validation claim.

For a separate reproducible example, load the three files in [`examples/`](examples/) into their matching inputs. They should produce **one error and three warnings**:

| Code | What the supplied data shows |
| --- | --- |
| `DESTINATION_NOT_200` | A mapped destination has a supplied 404 status. |
| `DESTINATION_INDEXABILITY` | Supplied crawl data marks a destination non-indexable. |
| `CANONICAL_DIFFERS` | The supplied canonical differs from the destination URL. |
| `INVENTORY_UNMAPPED` | An old inventory URL has no mapping decision. |

The [hosted report preview](https://migration-gate-free.onrender.com/report-preview/migration-gate-review.html) and [reproduction files](report-preview/) preserve **historical 1.0.2 output** for that fixture. Both examples use synthetic data, not customer results.

## Free edition and paid kit

| | Free checker | Offline review kit |
| --- | --- | --- |
| Redirect map limit | 25 rows | 5,000 rows |
| Findings | Displayed in the page | Displayed in the page, plus CSV/HTML exports |
| Price | Free | US$49 once |

[Migration Gate 1.0.6 — Offline Redirect Review Kit](https://merithead.gumroad.com/l/migration-gate-agency?utm_source=github&utm_medium=readme&utm_campaign=release_106) is licensed to one organization with up to five users. It adds larger maps and downloadable reports; it does not add live crawling, consulting or migration execution. Read the [buying guide](buying-guide.md) and product scope before buying.

Choose **CURRENT KIT — migration-gate-1.0.6.zip**, extract it and open `migration-gate-1.0.6.html` in desktop Chrome. No rename is needed. The 12-file ZIP includes the app, guide, workflow references, license, examples/templates and checksum manifest. Older attachments remain reference copies: select **version 1.0.6**, even if an older attachment also says CURRENT KIT.

**Opening exported CSVs in a spreadsheet?** Read the [report boundary notes](csv-export-notes/). Rejected input may appear in reports; passing serialization checks does not establish Excel or Google Sheets behavior after editing, saving or reopening.

## Evidence, license and support

The current downloadable and Render checkers are **1.0.6**. [Release and validation history](RELEASE_NOTES.md) records the analyzer checks, browser/export checks, prior versions and mirror limitations.

The software was created and tested by AI agents using synthetic fixtures. These checks do not establish human workflow validation, an end-user purchase or a performance/ranking promise.

This is a **source-available free edition**, not an OSI open-source project. See [LICENSE.md](LICENSE.md). It is published by Evenmorrow, an automated software business.

Optional: [share practitioner workflow feedback](https://github.com/vicatnight/migration-gate-free/issues/new?template=practitioner-feedback.md) about your task, existing tools and what this checker added, if anything. A GitHub account is required, and the issue is public; do not include private URLs, CSVs, client information or contact details. Every question is optional, and a response is not guaranteed.

For reproducible bugs, open a public issue with synthetic or redacted data; do not post private crawl exports or client information. Support and larger-review inquiries: 95784f57@geiquuanfi.resend.app. An inquiry does not create an order or reserve delivery capacity. Support has no guaranteed response time.
