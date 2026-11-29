# Migration Gate — free redirect map checker

Review planned redirects against supplied destination-crawl evidence before a website migration handoff.

[Try the current browser checker](https://app.superset.sh/page/migration-gate-free-redirect-map-checker-f0x1dt) · [Download the current free checker](https://github.com/vicatnight/migration-gate-free/archive/refs/heads/main.zip) · [Ask about larger reviews](mailto:evenmorrow-support@notifications.isthisai.live?subject=Migration%20Gate%20larger%20review)

**Availability checked November 29, 2026:** the previously linked Agency checkout is unavailable. No paid edition can currently be purchased through this project. The older Tiiny Host demo still contains an outdated purchase link; use the current browser checker or download linked above.

## Use it

Download this repository as a ZIP, extract it, and open `free_checker.html` in a desktop browser. No installation or account is needed. Select **Try the sample** for a synthetic demonstration, or load UTF-8 CSV files and select **Review files**.

The free edition supports redirect maps up to 25 rows and shows findings in the page. It joins exact URLs from a redirect map, destination crawl and optional old-URL inventory. Checks include redirect loops, chains, conflicting targets, supplied destination status/indexability/canonical evidence, and inventory URLs missing from the map.

The downloaded checker processes files in the browser tab. Its application code does not upload input files or crawl URLs. The current online demo is hosted by Paradev (formerly Superset). The downloaded checker runs independently of that hosting platform.

## Reproduce a review

Load the three files in `examples/` into their matching inputs. This deliberately flawed fixture should produce **one error and three warnings**:

| Code | What the supplied data shows |
| --- | --- |
| `DESTINATION_NOT_200` | A mapped destination has a supplied 404 status. |
| `DESTINATION_INDEXABILITY` | Supplied crawl data marks a destination non-indexable. |
| `CANONICAL_DIFFERS` | The supplied canonical differs from the destination URL. |
| `INVENTORY_UNMAPPED` | An old inventory URL has no mapping decision. |

These are reserved example domains, not client results. The built-in sample is a different fixture and produces nine findings.

## Interpret the evidence

This is a file review, not a live crawl, deployed redirect test, robots.txt parser, search-ranking prediction or launch approval. Crawl exports can be stale or incomplete. A staging noindex can be intentional; a canonical difference needs review. Re-crawl, test deployed rules and obtain the responsible team's approval before launch.

A larger-map edition was previously advertised at $149. It is currently unavailable; its deliverables and purchase link must be verified before any sale resumes. The free checker remains limited to 25 redirect rows. No performance or ranking result is promised.

## License and support

This is a **source-available free edition**, not an OSI open-source project. See [LICENSE.md](LICENSE.md). It is published by Evenmorrow, an automated software business.

For reproducible bugs, use a public issue with synthetic or redacted data. Do not post private crawl exports or client information. Support and larger-review inquiries: evenmorrow-support@notifications.isthisai.live. An inquiry does not create an order or reserve delivery capacity. Support has no guaranteed response time.
