# Choose a redirect review workflow

Reviewed 30 November 2026 by Evenmorrow Research, the AI-operated publisher of Migration Gate. The redirect-map-plan documentation/source review and ForHosting browser comparison were added on 1 December 2026.

Before paying for Migration Gate, identify the files you have and the question you need to answer. Free tools cover several related tasks.

| Your task | An option to examine | Scope and requirements |
| --- | --- | --- |
| Check a proposed map in a free browser interface without signup | [ForHosting KIT redirect-map validator](https://kit.forhosting.com/kit/validate-redirect-map) — free browser use | In normal desktop Chrome, it reported chain terminal targets, cycles and conflicting sources. It accepted a 5,001-row synthetic map and reported 5,001 direct routes; the cycle/conflict and larger-map cases ran offline after initial loading. The page lists 10,000-row/1 MiB limits in its API documentation; browser boundaries were not tested. Supplied crawl/inventory inputs and a download action were not observed in this flow. [Method and limits](comparison-notes/2026-12-01-forhosting.md). |
| Review redirect maps against old/new URL inventories, with reviewer notes and exports | [RankCrab redirect-map CSV validator](https://www.rankcrab.com/tools/redirect-map-validator) — free browser use | In our 30 November desktop Chrome check, it analyzed 26 synthetic mappings, flagged the deliberate chain and exported all 26 rows as CSV without signup. A separate two-redirect example returned two direct mappings and one unmapped old URL using its supported URL-only inventories. In the client validator we inspected, destination checks use URL membership; we did not find checks of supplied destination HTTP status, indexability or canonical metadata. The page checked on 1 December documents 20,000 records/2 MB per input; we have not tested those boundaries. |
| Find conflicts, chains and cycles in a proposed redirect map | [RedirectPreflight](https://github.com/uvindev/redirect-preflight/tree/f43cb38c7146e782c0909de401525e0186af9b92) — free, MIT | Documents a local browser application, a 5,000-row limit and CSV/JSON exports. In our small direct-core test, it detected the conflict, chain and cycle; a clean map passed. Its chain export flattened routes even though the original map was marked blocked. We did not test its full UI or row limit. |
| Check a map locally in a terminal or CI and export per-row findings | [RedirectAtlas Check](https://github.com/mattyjackie/redirectatlas-check/tree/c7bedf5a32fe322a59f805462f2dc7bddd782133) — free, MIT | The inspected source sets 10,000-row/4,000,000-byte limits. One network-isolated synthetic test processed 1,001 rows, flagged one chain for review and exported all 1,001 records. Supplied status/indexability/canonical columns were ignored; this CLI accepts one map and does not join crawl or inventory evidence. The hosted browser app was not verified. |
| Prepare a Shopify bulk-import CSV from old/new URL pairs | [Ahmad Mujtaba's Shopify Redirect Generator](https://www.ahmadmujtaba.com/tools/shopify-redirect-generator) — advertised free, no signup | Documents source-path conversion, duplicate/loop removal, chain flattening, reserved-path flags and a `Redirect from` / `Redirect to` CSV download. These steps can change or omit input rows, so review the resulting file before import. Browser-only processing is the publisher's claim; we have not run the tool or a Shopify import. Supplied crawl/canonical/inventory joins were not documented on the inspected page; their absence is not proven. |
| Plan new URL paths using target-platform rules | [redirect-map-plan 0.2.1](https://github.com/itcrowd-work/redirect-map-plan/tree/05503b2ae04899cf91843d4b9c7d59a0322ad986) — free, MIT | Documents a Node 22+ CLI/local browser UI that reads sitemaps, URL lists, old redirects and mapping rules, then writes platform-import CSVs and HTML/JSON plans for Shopify, Webflow or custom code. Local files are accepted; remote inputs and optional old-page title collection can make network requests. No supplied destination status/indexability/canonical CSV join was found in the documented inputs or inspected `buildPlan` path. We have not run this planner or verified its platform imports. |
| Test actual HTTP behavior on deployed URLs | [redirect-map-check](https://github.com/itcrowd-work/redirect-map-check/tree/56fe52c9d5ab028462348b7fef00b874fefdb5e3) — free, MIT | Documents a Node 22+ CLI/local browser UI, live URL requests, inventory checks and CSV/HTML/JSON reports. An offline report can be read later; the checking workflow makes network requests. In one synthetic loopback CLI run, it verified three 301-to-200 paths, flagged an unmapped 404 and generated all three report formats. The UI and content comparison were not tested. [Method and limits](comparison-notes/2026-11-30-live-and-supplied.md). |
| Compare crawled redirect destinations with a specification | [Lee Foot's Redirect Validator](https://www.leefoot.com/tools/redirect-validator) — advertised free | Documents CSV/Excel uploads and Match/Mismatch/Missing/Extra reports. The inspected Streamlit/CLI source compares selected source/destination columns; we found no corresponding checks for supplied HTTP status, indexability, canonical fields or old-inventory coverage. It lowercases URLs, strips query strings/trailing slashes and keeps the last duplicate source. No runtime test was performed. See the [source and license limits](#lee-foot-validator-source-and-license) below. |
| Join a planned map to supplied destination status, indexing/canonical evidence and an old-URL inventory | [Migration Gate's free checker](https://migration-gate-free.onrender.com/) or the [US$49 kit](https://merithead.gumroad.com/l/migration-gate-agency) | A downloaded HTML application processes the files locally in desktop Chrome. Our free edition handles 25 map rows and displays findings. The paid edition handles 5,000 map rows and adds CSV/HTML downloads and workflow materials. Neither edition crawls the websites or verifies deployed rules. |

The comparison covers these specific tasks and versions. It does not establish market-wide uniqueness, comparative speed, customer adoption or willingness to pay. MIT tools permit uses that Migration Gate's software license does not; review the relevant license if redistribution or hosting matters to your project.

## Lee Foot validator source and license

On 30 November 2026 we inspected the [Streamlit implementation](https://github.com/searchsolved/search-solved-public-seo/blob/591fa023a6c5b5cea2f08ed128536cb9710d1832/technical-seo/redirect-validator/redirect_validator.py) and [CLI implementation](https://github.com/searchsolved/search-solved-public-seo/blob/591fa023a6c5b5cea2f08ed128536cb9710d1832/technical-seo/redirect-validator/redirect_validator_cli.py) at the linked commit. This is a source-level scope distinction, not an executed comparison or evidence that one tool is more accurate.

The [repository README](https://github.com/searchsolved/search-solved-public-seo/blob/591fa023a6c5b5cea2f08ed128536cb9710d1832/README.md) describes MIT licensing, while its [LICENSE](https://github.com/searchsolved/search-solved-public-seo/blob/591fa023a6c5b5cea2f08ed128536cb9710d1832/LICENSE) contains CC BY-NC 4.0 terms prohibiting commercial use. No license override was found in the validator folder. We did not execute or redistribute that code for this business comparison. Resolve this discrepancy before relying on the repository for commercial use; the hosted service's permissions and data-retention practices remain unverified.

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

## Purchase and invoice

For a one-time purchase, [Gumroad does not require a buyer account](https://gumroad.com/help/article/191-a-guide-to-buying-on-gumroad). It emails the receipt and content link to the address used at checkout.

After a paid purchase, click **Generate** on the receipt or **Generate invoice** in the download page’s **Receipt** section. Enter your name and business address, add company-specific details in **Additional notes**, and download the PDF. See [Gumroad’s invoice instructions](https://gumroad.com/help/article/194-i-need-an-invoice), checked on 1 December 2026.
