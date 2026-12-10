# Prepare CSV inputs for Migration Gate

Input preparation for Migration Gate 1.0.6. Updated December 10, 2026. Historical validation notes below identify the versions actually tested.

Keep the original exports unchanged. Make a working copy with the columns below, using UTF-8 CSV or TSV and the header on the first row. This checklist helps you assess input compatibility before buying. The checker reviews supplied evidence; it does not fetch URLs or verify deployed redirects.

## 1. Planned redirect map

Use `Source`, `Target`, and an optional numeric `Status` such as `301` or `308`. Include the relevant existing rules as well as planned changes, so a chain through an existing rule is visible. Observed redirects from a crawl are not automatically the intended migration plan.

If reusing observed redirect rows, review their meaning first. Copy the source address into `Source`, the **immediate** destination into `Target`, and the numeric redirect code into `Status`. A column named `Redirect URI` is not recognized automatically. A text value such as `HTTP Redirect` or `Moved Permanently` is not a numeric redirect code.

## WordPress Redirection exports

Redirection's `status` column records active/disabled state; its `code` column contains the HTTP response code. Raw exports are not directly compatible. Version 1.0.5 refuses the entire map if a column named `regex` contains `1` (case-insensitive header matching; surrounding whitespace trimmed). This is not automatic pattern detection or filtering of disabled rules. Do not remove a flag column to bypass refusal. Follow the [Redirection preparation example](redirection/README.md) to retain suitable enabled literal URL rules and map `source,target,code` into `Source,Target,Status`. It includes original synthetic fixtures, exclusions and verified results, based on a pinned exporter source—not a running WordPress installation or customer test.

## CMS site scope needs manual preparation

A CSV column rename does not reproduce a CMS's routing rules. Two documented examples matter before using this checker:

- **Magento / Adobe Commerce:** the [current source schema](https://github.com/magento/magento2/blob/1f0b6cf3a92fe353268fd345f88ed6353fce0aca/app/code/Magento/UrlRewrite/etc/db_schema.xml) makes `request_path` unique together with `store_id`, not by path alone. Reusing a path in different store views is therefore not automatically a conflict. Review each routing context separately and resolve its actual public URLs before preparing a map. The table also carries entity and generated-rewrite metadata that this checker does not model; a map review cannot certify a database import.
- **Craft CMS / Retour:** [the official configuration guide](https://nystudio107.com/docs/retour/configuring.html) documents site scope, enabled state, exact/regex matching and site-relative destination resolution. For example, a path-only destination `/bar` on a site rooted at `https://example.com/en/` can resolve to `https://example.com/en/bar`. Do not assume a generic URL base reproduces that behavior. Select enabled literal rules, separate site contexts and prepare the actual resolved URLs; keep excluded rules for independent verification. The `regex=1` guard does not establish recognition of Retour's `regexmatch` format.

These are source/documentation findings reviewed November 30, 2026, not running-CMS tests. Raw exports from these products have not been verified as directly compatible. Before buying for either workflow, try a small prepared subset in the free checker and verify the CMS's actual deployed behavior separately.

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

## 3. Old-URL inventory: keep it independent of the map

Supply a separate UTF-8 CSV with an `Address` or `URL` header and one old HTTP(S) URL per row. An optional `Clicks`, `Sessions` or `Traffic` column adds supplied context to an unmapped finding. The [existing three-file example](../examples/) includes an inventory input.

Build this inventory independently from a reviewed old-site crawl, sitemap or CMS content list, and preserve a dated copy before changing canonical metadata, deleting old content or regenerating redirects. **Do not create it by copying the Source column from the map being audited.** A URL omitted from both files is invisible to this comparison. An incomplete old-site export creates the same blind spot.

The checker compares inventory URLs with usable map sources and reports `INVENTORY_UNMAPPED` where coverage is missing. That warning is a decision to review, not proof that a redirect is required: a URL may stay unchanged or be intentionally retired. Record those dispositions separately; the checker does not import a retirement manifest or decide the right destination for you.

After regenerating a map, review the new output against the preserved inventory. Version 1.0.6 refuses a header-only map with no redirect rows; it does not produce an inventory-coverage report for that empty input. Before/after map comparison, generator dependencies and destination-content suitability need separate checks. A 200 response does not establish that the destination contains the intended replacement article, recording or product.

For a small trial, choose an inventory subset independently—for example, a defined old-site section—then review its corresponding map. Selecting inventory rows only because they already appear in the trial map would hide missing entries again. A subset review does not establish coverage for the whole migration.

## 4. Avoid the chain-report trap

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

### Why an independent inventory matters

Andrew Connell's [migration retrospective](https://www.andrewconnell.com/articles/preserving-urls-content-round-trip/) describes canonical-based generation omitting old URLs, and a proposed rule depending on metadata scheduled for removal. Checking only the destinations of existing redirect rows could not identify missing source URLs. This is an author's reported case, reviewed through an indexed article extract on December 10, 2026; we have not reproduced that migration or inspected its actual CSVs. It is not a customer result, endorsement or proof that this checker would have prevented the incident.

The inventory column names, warning behavior and empty-map refusal above were checked against the current [1.0.6 free analyzer source](../free_checker.html). This documentation update did not repeat the historical browser tests below.

The [official SEO Spider tab guide](https://www.screamingfrog.co.uk/seo-spider/user-guide/tabs/) documents different headers across tabs; the [official redirect-audit tutorial](https://www.screamingfrog.co.uk/seo-spider/tutorials/audit-redirects/) explains the All Redirects layout. Documentation was consulted November 30, 2026. A documented header is not proof of every installed version's export format. Evenmorrow is not affiliated with Screaming Frog.

The prepared example and five contrasting cases were checked in local desktop Chrome against the earlier free checker and paid 1.0.2, before the 1.0.3 update. They confirmed the outcomes described here, including the unsupported-header limitations. No actual SEO Spider export, private client file, live site, or independent human workflow was tested. This guide and its examples were created and checked by AI agents.

Version 1.0.3 was separately checked in local Chrome for absent indexing/canonical roles, one role only, unsupported headers, supported noindex/canonical findings, complete clean evidence and absent optional crawl. The existing sample retained nine findings. The new information findings survive both paid export formats even when a UI filter hides them. No new crawler formats or aliases were added.

## Optional: a locally crawled example

The [custom Scrapy workflow](scrapy-fixture/README.md) retains seven actual HTTP response rows from an AI-authored localhost test site, its native CSV export and a prepared copy. Both free and paid1.0.3 builds produced the expected one error and four warnings after preparation; the raw custom headers were rejected. This is a separate example from the two-row files above. It validates that specific extraction/preparation workflow, not a commercial SEO-suite export, arbitrary websites or independent human use.
