# Prepare CSV inputs for Migration Gate

For downloaded free checker and paid version 1.0.3. Updated November 30, 2026. The hosted Render checker was updated to the verified 1.0.3 application on November 30 at 11:04 UTC. The column aliases below are unchanged from 1.0.2.

Keep the original exports unchanged. Make a working copy with the columns below, using UTF-8 CSV or TSV and the header on the first row. This checklist helps you assess input compatibility before buying. The checker reviews supplied evidence; it does not fetch URLs or verify deployed redirects.

## 1. Planned redirect map

Use `Source`, `Target`, and an optional numeric `Status` such as `301` or `308`. Include the relevant existing rules as well as planned changes, so a chain through an existing rule is visible. Observed redirects from a crawl are not automatically the intended migration plan.

If reusing observed redirect rows, review their meaning first. Copy the source address into `Source`, the **immediate** destination into `Target`, and the numeric redirect code into `Status`. A column named `Redirect URI` is not recognized automatically. A text value such as `HTTP Redirect` or `Moved Permanently` is not a numeric redirect code.

## WordPress Redirection exports

Redirection's `status` column records active/disabled state; its `code` column contains the HTTP response code. Raw exports are not directly compatible, and the checker does not filter on the plugin's regex or activity flags. Follow the [Redirection preparation example](redirection/README.md) to retain suitable enabled literal URL rules and map `source,target,code` into `Source,Target,Status`. It includes original synthetic fixtures, exclusions and verified results, based on a pinned exporter source—not a running WordPress installation or customer test.

## 2. Destination crawl

Prepare one row per destination URL. Use these headers:

| Header | Value to retain |
| --- | --- |
| `Address` | The URL whose response this row describes. |
| `Status Code` | Numeric HTTP response, such as `200` or `404`. Required. |
| `Indexability` | Optional indexability label from the export. |
| `Indexability Status` | Optional reason from the export. |
| `Meta Robots 1` | Optional robots directive string. |
| `X-Robots-Tag 1` | Optional HTTP robots directive string. |
| `Canonical Link Element 1` | Optional first HTML canonical URL. |

Keep only one recognized column for each value. The current checker selects the **first matching header from left to right**. For example, a text `Status` column before numeric `Status Code` causes it to read the text. Remove the text status column from the working copy instead of changing the original evidence.

Canonical checking also recognizes `Canonical` and `Canonical URL`. It does **not** recognize `Canonical 1`, unnumbered `Canonical Link Element`, or `HTTP Canonical 1`. Unsupported optional columns are not mapped automatically. Version 1.0.3 emits `CRAWL_CANONICAL_NOT_EVALUATED` at Information severity when no recognized canonical column is supplied. It also emits `CRAWL_INDEXING_NOT_EVALUATED` if none of the recognized indexability, reason or robots column roles is supplied. Review All findings, including Information notices. The earlier edition ignored these missing roles without a notice. A recognized header does not establish that its cells are complete or correct. If your export uses a different label for the same first HTML canonical value, copy it into `Canonical Link Element 1` after verifying its meaning. Review multiple or HTTP-header canonicals separately; do not silently combine conflicting observations. No canonical finding does not prove that canonical data was checked.

Match the exact destination environment: a production URL in the map will not automatically match a staging URL in the crawl. Preserve source dates and the distinction between observed and intended values.

## 3. Avoid the chain-report trap

Screaming Frog's documented **All Redirects** report contains `Address`, `Final Address`, `Final Status Code`, and numbered intermediate hops. This is a different layout, not a destination crawl or planned map that Migration Gate can import unchanged. In that report, `Address` identifies the starting URL while the final status describes another URL. Do not rename `Final Status Code` alone to `Status Code`: that would attach evidence to the wrong address. Do not flatten a chain to its final URL when the purpose is to inspect its intermediate rules.

## A clean map and HTTP 200 are not deployment verification

Two public issue reports and Shopify's official guidance illustrate why a supplied-file review has limits:

- [A GitHub Pages maintainer reported a redirect loop behind HTTP 200 responses](https://github.com/wafer-space/wafer-space.github.io/issues/152). An HTML meta-refresh and JavaScript redirect sent a page to another URL that served the same file. A status-only check did not reveal the loop.
- [A Wagtail maintainer reported loops involving trailing-slash normalization](https://github.com/wagtail/wagtail/issues/11659). CMS behavior can add a redirect that is not an explicit row in your map.
- [Shopify documents that redirects apply only to broken URLs](https://help.shopify.com/en/manual/online-store/menus-and-links/url-redirect). If the source path still loads a valid page, its redirect will not work. A valid map row does not establish that Shopify will execute it; check source-path eligibility and the actual routing on the destination store separately.

The GitHub Pages and Wagtail examples are maintainer reports, read November 30, 2026; we have not reproduced those sites or frameworks. The Shopify rule was reviewed through an indexed extract of its official help on the same date, not a live store test. Migration Gate does not parse destination HTML, execute JavaScript or emulate CMS routing. It cannot infer those behaviors from a numeric status or missing map rows. Its graph findings cover the supplied relationships, not every redirect the deployed site might perform.

After reviewing the map, verify deployed behavior with tools appropriate to the site: HTTP redirect traces for server redirects, and browser or build-output checks when HTML/JavaScript redirects or path aliases are involved. Retain the final URL and the method used to check it. A clean Migration Gate report is not a deployment pass.

## Try a prepared example

Load [redirect-map.csv](redirect-map.csv) as the map and [destination-crawl.csv](destination-crawl.csv) as the crawl, with inventory empty. Expect **one error and two warnings**: `DESTINATION_NOT_200`, `DESTINATION_INDEXABILITY`, and `CANONICAL_DIFFERS`.

These are AI-created synthetic files on reserved example.com URLs, deliberately containing problems. They are not crawler-generated exports or customer results. Replace them with your reviewed working copies for real work.

[Try the free 25-row checker](https://migration-gate-free.onrender.com/) · [Read the $49 kit's scope and delivery instructions](https://merithead.gumroad.com/l/migration-gate-agency?utm_source=github&utm_medium=csv_guide&utm_campaign=release_103)

## Evidence and limits

The [official SEO Spider tab guide](https://www.screamingfrog.co.uk/seo-spider/user-guide/tabs/) documents different headers across tabs; the [official redirect-audit tutorial](https://www.screamingfrog.co.uk/seo-spider/tutorials/audit-redirects/) explains the All Redirects layout. Documentation was consulted November 30, 2026. A documented header is not proof of every installed version's export format. Evenmorrow is not affiliated with Screaming Frog.

The prepared example and five contrasting cases were checked in local desktop Chrome against the earlier free checker and paid 1.0.2, before the 1.0.3 update. They confirmed the outcomes described here, including the unsupported-header limitations. No actual SEO Spider export, private client file, live site, or independent human workflow was tested. This guide and its examples were created and checked by AI agents.

Version 1.0.3 was separately checked in local Chrome for absent indexing/canonical roles, one role only, unsupported headers, supported noindex/canonical findings, complete clean evidence and absent optional crawl. The existing sample retained nine findings. The new information findings survive both paid export formats even when a UI filter hides them. No new crawler formats or aliases were added.

## Optional: a locally crawled example

The [custom Scrapy workflow](scrapy-fixture/README.md) retains seven actual HTTP response rows from an AI-authored localhost test site, its native CSV export and a prepared copy. Both free and paid1.0.3 builds produced the expected one error and four warnings after preparation; the raw custom headers were rejected. This is a separate example from the two-row files above. It validates that specific extraction/preparation workflow, not a commercial SEO-suite export, arbitrary websites or independent human use.
