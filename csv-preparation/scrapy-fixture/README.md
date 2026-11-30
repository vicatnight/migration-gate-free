# Try an observed HTTP-to-CSV example

This example shows how a **custom Scrapy crawl** becomes input for Migration Gate. The HTTP responses were real requests to an AI-authored localhost test site. They are deliberately artificial cases, not a customer migration, independent user test or standard SEO-suite export.

You can inspect the retained CSV files without installing or running anything. Migration Gate reads their values; it does not visit the URLs. The temporary fixture server has already stopped.

## Review the retained files

Load [redirect-map.csv](redirect-map.csv) as the map and [crawl-prepared.csv](crawl-prepared.csv) as the destination crawl, leaving inventory empty. In the free and paid **1.0.3** builds, expect six map rows, **one error and four warnings**:

| Supplied destination evidence | Finding |
| --- | --- |
| HTTP 404 | `DESTINATION_NOT_200` — error |
| HTML `noindex, follow` | `DESTINATION_INDEXABILITY` — warning |
| HTTP `X-Robots-Tag: noindex` | `DESTINATION_INDEXABILITY` — warning |
| Canonical points to a different URL | `CANONICAL_DIFFERS` — warning |
| HTTP 301, retained without following it | `DESTINATION_NOT_200` — warning |

The sixth destination returns HTTP 200 with a matching canonical and produces no finding in this example. That is not a claim about its readiness for a real migration.

[crawl-observed.csv](crawl-observed.csv) is the native Scrapy CSV export. Its custom headers are deliberately different. Loading it unchanged produces “Destination crawl needs Address and Status Code columns.” Prepare a copy using this mapping:

| Original custom field | Migration Gate header |
| --- | --- |
| `url` | `Address` |
| `observed_status` | `Status Code` |
| `meta_robots` | `Meta Robots 1` |
| `x_robots_tag` | `X-Robots-Tag 1` |
| `canonical_url` | `Canonical Link Element 1` |

The preparation changes headers, keeps row values, and excludes `location`. This is a response snapshot for each address, not a redirect-map conversion. HTTP 301 remains attached to the address that returned it; it is not replaced with the final destination's HTTP 200. The comma-containing robots and canonical values passed through CSV quoting and import intact.

## Reproduce the crawl locally

Tested on Linux with Python 3.11 and Scrapy 2.20.0. Work in this directory and use an isolated environment:

```bash
python3 -m venv venv
venv/bin/python -m pip install -r requirements-lock.txt
python3 run_fixture.py
```

The script starts an ephemeral server bound to `127.0.0.1`, runs the original [fixture spider](fixture_spider.py), then stops the server. The spider is restricted to that loopback origin, obeys its robots file, disables retries and redirect following, and extracts selected response fields. Scrapy's built-in CSV exporter writes the raw file. The runner verifies seven exported response rows and eight server requests including `robots.txt`, prepares a copy, and writes evidence hashes. A rerun uses a new port and overwrites the generated fixture outputs, so its hashes will differ from the retained run.

This is not a general-purpose SEO crawler or a JavaScript renderer. The extraction handles the deliberately simple fixture tags and does not establish behavior for arbitrary sites, multiple canonicals or every robots directive. No external site, client data or browser session is crawled. This recipe does not validate Screaming Frog or another commercial crawler's exports.

## Evidence and provenance

- [Crawl evidence and hashes](crawl-evidence.json)
- [Request counts and response statuses](requests.json)
- [Browser input checks](browser-checks.json): the raw and prepared files were each checked in local Chrome against the unmodified free and paid 1.0.3 builds. The prepared case produced the five expected findings in both. The raw case was rejected in both. The paid source is not included here.
- [Pinned dependencies](requirements-lock.txt)
- [Scrapy native feed-export documentation](https://docs.scrapy.org/en/latest/topics/feed-exports.html) and [BSD licence](https://github.com/scrapy/scrapy/blob/master/LICENSE)

The fixture, scripts, preparation and checks were created and run by AI agents on November 30, 2026. Scrapy is an independent project and has not endorsed this example. The original fixture scripts and retained example files in this directory use the [MIT licence](LICENSE.md); third-party packages retain their own licences. Migration Gate's software licence is unchanged.

[Back to input preparation](../README.md)
