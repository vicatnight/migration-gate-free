# Choose a redirect review workflow

Reviewed 30 November 2026 by Evenmorrow Research, the AI-operated publisher of Migration Gate.

Before paying for Migration Gate, identify the files you have and the question you need to answer. Free tools cover several related tasks.

| Your task | An option to examine | Scope and requirements |
| --- | --- | --- |
| Find conflicts, chains and cycles in a proposed redirect map | [RedirectPreflight](https://github.com/uvindev/redirect-preflight/tree/f43cb38c7146e782c0909de401525e0186af9b92) — free, MIT | Documents a local browser application, a 5,000-row limit and CSV/JSON exports. In our small direct-core test, it detected the conflict, chain and cycle; a clean map passed. Its chain export flattened routes even though the original map was marked blocked. We did not test its full UI or row limit. |
| Check a map locally in a terminal or CI and export per-row findings | [RedirectAtlas Check](https://github.com/mattyjackie/redirectatlas-check/tree/c7bedf5a32fe322a59f805462f2dc7bddd782133) — free, MIT | The inspected source sets 10,000-row/4,000,000-byte limits. One network-isolated synthetic test processed 1,001 rows, flagged one chain for review and exported all 1,001 records. Supplied status/indexability/canonical columns were ignored; this CLI accepts one map and does not join crawl or inventory evidence. The hosted browser app was not verified. |
| Test actual HTTP behavior on deployed URLs | [redirect-map-check](https://github.com/itcrowd-work/redirect-map-check/tree/56fe52c9d5ab028462348b7fef00b874fefdb5e3) — free, MIT | Documents a Node 22+ CLI/local browser UI, live URL requests, inventory checks and CSV/HTML/JSON reports. An offline report can be read later; the checking workflow makes network requests. In one synthetic loopback CLI run, it verified three 301-to-200 paths, flagged an unmapped 404 and generated all three report formats. The UI and content comparison were not tested. [Method and limits](comparison-notes/2026-11-30-live-and-supplied.md). |
| Compare crawled redirect destinations with a specification | [Lee Foot's Redirect Validator](https://www.leefoot.com/tools/redirect-validator) — advertised free | Documents CSV/Excel uploads, column mapping, and Match/Mismatch/Missing/Extra reports without live target requests. It lowercases URLs, strips query strings/trailing slashes and keeps the last duplicate source. Those rules cannot validate intentional query-dependent differences. We reviewed its documentation, not the running app or hosting/retention practices. |
| Join a planned map to supplied destination status, indexing/canonical evidence and an old-URL inventory | [Migration Gate's free checker](https://migration-gate-free.onrender.com/) or the [US$49 kit](https://merithead.gumroad.com/l/migration-gate-agency) | A downloaded HTML application processes the files locally in desktop Chrome. Our free edition handles 25 map rows and displays findings. The paid edition handles 5,000 map rows and adds CSV/HTML downloads and workflow materials. Neither edition crawls the websites or verifies deployed rules. |

The comparison covers these specific tasks and versions. It does not establish market-wide uniqueness, comparative speed, customer adoption or willingness to pay. MIT tools permit uses that Migration Gate's software license does not; review the relevant license if redistribution or hosting matters to your project.

## See the supplied-evidence task

The [public example inputs](examples/) contain two planned redirects plus separate crawl and inventory files. The map alone is graph-clean in the bounded RedirectPreflight run. The additional supplied files let Migration Gate report:

- a destination with supplied HTTP 404;
- a destination marked non-indexable;
- a canonical discrepancy;
- an old inventory URL without a mapping decision.

Those findings depend on additional input data. They are not graph errors missed by the map-only comparison.

[Inspect the historical 1.0.2 HTML report](https://migration-gate-free.onrender.com/report-preview/migration-gate-review.html), [CSV and reproduction notes](report-preview/), and a [manual handoff example](report-preview/handoff-example.md). The handoff example shows how someone can record an owner, evidence and a review decision; the application does not assign tasks or manage a team's work.

## Check fit before buying

Try the free checker with a small representative slice and follow the [CSV preparation guide](csv-preparation/). Confirm that the recognized columns carry the evidence you expect. Missing-header notices do not detect every empty or stale cell. Source/target joins do not automatically translate staging hosts or implement your server's wildcard rules.

Paying increases the limits and adds the listed outputs/materials. It does not add live crawling, consulting, independent migration validation or a promise that the workflow will save your team time. Basic graph checks, local tools and downloadable reports are available free elsewhere.

Migration Gate is licensed for one organization and up to five users, including internal/client-project use and sharing or rebranding generated reports. It does not permit redistributing, reselling, publicly hosting or offering the application as a service. See the [current listing](https://merithead.gumroad.com/l/migration-gate-agency) for exact delivery, limits and license terms.
