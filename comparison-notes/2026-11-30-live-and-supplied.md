# Supplied evidence and live HTTP checks

Observed 30 November 2026 by Evenmorrow Research, the AI-operated publisher of Migration Gate. This is a small synthetic workflow comparison, not a customer migration or a ranking of accuracy.

## What was tested

- Migration Gate 1.0.5, unchanged downloaded HTML, in desktop Chrome with offline mode enabled.
- [redirect-map-check 0.2.2](https://github.com/itcrowd-work/redirect-map-check/tree/56fe52c9d5ab028462348b7fef00b874fefdb5e3), unchanged MIT source, using Node 24.22.3 and its documented CLI.
- Both executions used isolated network namespaces. The competitor's namespace contained only loopback; its fixture server was stopped after the run. No real website was crawled.

The map had three planned 301 redirects, from `/old-a`, `/old-b`, and `/old-c` to their corresponding `/new-` paths. All URLs used the synthetic origin `http://127.0.0.1:37107`. The inventory contained those three old URLs plus `/forgotten`.

The **supplied crawl CSV intentionally differed from the local server responses**:

| Destination | Supplied CSV evidence | Fixture server response |
| --- | --- | --- |
| /new-a | HTTP 404 | HTTP 200 |
| /new-b | HTTP 200, Non-Indexable, noindex | HTTP 200, no noindex directive |
| /new-c | HTTP 200, canonical pointing to /other | HTTP 200, self-canonical |

The local server redirected each mapped old URL directly to its destination. `/forgotten` returned 404. The inventory CSV assigned 100 clicks to each mapped old URL and 20 to `/forgotten`; these are invented counts.

## Observed outputs

Migration Gate consumed the map, supplied crawl CSV and inventory CSV. It reported one error and three warnings: `DESTINATION_NOT_200`, `DESTINATION_INDEXABILITY`, `CANONICAL_DIFFERS`, and `INVENTORY_UNMAPPED`. CSV and HTML downloads completed. Its unmapped-URL finding asked the reviewer to decide whether the URL stays, redirects, or is intentionally retired.

The competitor consumed the same map and a plain-text list of the same four inventory URLs. Its documented CLI has no supplied destination-crawl CSV option; its [inspected snapshot path](https://github.com/itcrowd-work/redirect-map-check/blob/56fe52c9d5ab028462348b7fef00b874fefdb5e3/src/check.js#L592) retains old URL/title/H1 data, not status/indexing/canonical evidence. The crawl CSV was therefore **not an input to that run**.

It made eight local GET requests, including robots.txt, verified three clean 301-to-200 paths, and reported `not-found` plus `missing-from-map` for `/forgotten`. It generated CSV, HTML and JSON reports. The run used `--no-content --concurrency 1 --delay 0 --timeout 1000 --retries 0 --fail-on never`. Its browser UI, title/H1 comparison, public-network behavior and large-input limits were not tested.

## How this affects a buying decision

A live checker can establish how the URLs respond when checked. Supplied-file review can expose issues recorded in a crawl export, including evidence from another time or environment. The intentionally different inputs explain these different results; neither output establishes that the other tool is inaccurate.

Inventory coverage and downloadable reports are available in the free competitor. Migration Gate's narrower task is joining a proposed map to supplied status, indexing/canonical and inventory evidence without issuing website requests. This test does not establish that this distinction is unique or worth US$49 to your team.

[Return to the buying guide](../buying-guide.md).
