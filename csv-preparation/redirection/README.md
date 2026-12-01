# Prepare a Redirection CSV for literal redirect-map review

Redirection's CSV export cannot be reviewed unchanged in Migration Gate. Its `status` column means **active or disabled**, while its `code` column contains the **HTTP response code**. Migration Gate interprets a column named `Status` as the HTTP code. Version 1.0.5 refuses the whole map if a retained `regex` column contains `1`; it does not automatically filter rules or interpret activity state, action type or matching conditions. The repository now contains version 1.0.6, which retains this guard and also blocks paths reaching a source with an invalid target URL. The hosted checker now serves 1.0.6 with exact source verification and targeted rejected-target/recovery checks. The following original regex-guard checks describe 1.0.5. The hosted version was verified on November 30, 2026: it refused an explicitly flagged regex map, then processed this prepared two-row example with zero errors and one expected warning.

This example shows how to prepare a small, literal URL-to-URL subset for the [free 25-row checker](https://migration-gate-free.onrender.com/). It is an AI-created, source-derived synthetic fixture, not a file exported from a running WordPress installation, a customer result, or proof of deployed redirect behavior. No plugin installation was tested.

## Files and expected result

- [export-shaped.csv](export-shaped.csv): five illustrative rows using the upstream export header.
- [prepared-map.csv](prepared-map.csv): the two active, non-regex URL redirect rows mapped to `Source,Target,Status`.
- [excluded-rules.csv](excluded-rules.csv): the other three rows and reasons for separate review.
- [evidence.json](evidence.json): local execution method, input hashes and observed result.

In the checker, paste the contents of `prepared-map.csv` into the redirect-map input. Open **Relative URLs and report name** and enter **https://site.example/** in **both** Old site base URL and New site base URL. Leave the destination crawl and old inventory inputs empty, then select **Review files**.

Expected result: **2 valid rows, 0 errors and 1 warning**, `TEMPORARY_REDIRECT`, for `/temporary → /soon` with HTTP code 302. There should be no other findings. No supplied crawl means destination status and indexability remain unchecked; no inventory means URL coverage remains unchecked. The reserved `.example` hostname is illustrative and is not requested by the checker.

## Prepare your own copy

1. Preserve the original export. Confirm its actual header and plugin version: the source below is a pinned development snapshot, not a promise about every installed release.
2. Inspect the original rules and their matching options. Select only enabled, literal URL-to-URL redirects appropriate for exact-URL review. A `regex=0` value alone does not prove that every matching condition is represented in the CSV.
3. From the illustrated format, retain `status=active`, `regex=0`, `type=url` rows. Record excluded rules separately. The example excludes one regex rule, one disabled rule and one error action.
4. Create a new CSV with **only** `Source,Target,Status`, copied from original **source,target,code**. Do not copy the original activity `status` into the HTTP `Status` column or leave competing status columns.
5. Set bases to the actual origins being modeled. Both bases are the same in this example: a relative target does not automatically move to a new host. Use a different target base only when that is the intended redirect behavior.
6. Review the prepared subset. The free checker accepts up to 25 redirect rows. Check excluded rules and deployed behavior separately.

Renaming columns alone is insufficient. In the historical 1.0.3 check, an explicit `regex=1` pattern such as `^/old/(.+)$` could be parsed as URL text and produce no regex finding. Version 1.0.5 now refuses an entire map carrying that explicit flag, before route analysis. Do not merely delete the `regex` column: inspect and separate unsupported rules first. Unflagged patterns can still look like literal URLs, and rejection of paths containing `*` is not complete regex detection. Do not interpret a clean subset report as validation of excluded rules.

CSV review does not reproduce plugin rule ordering or matching behavior. Inspect query-string handling, case sensitivity, other conditions, active state and any replacement expressions in the original configuration. Verify the deployed responses separately. Error actions such as 410 are not URL redirects and need their own review.

## Source and scope

The [Redirection exporter at commit 690fe1d54961688a3ac28c417edb51f046bb875e](https://github.com/johngodley/redirection/blob/690fe1d54961688a3ac28c417edb51f046bb875e/includes/import-export/format/class-csv.php#L68) emits:

`source,target,regex,code,type,hits,title,status`

Lines 98–106 map the regex boolean to 0/1, HTTP action code to `code`, and enabled state to `active` or `disabled`. Lines 94–95 blank the target for action codes greater than 400 and less than 500. The [official import/export guide](https://redirection.me/support/import-export/) also describes an import format; its prose labels should not be mistaken for the exporter header.

The saved fixture evidence records the historical free-checker 1.0.3 run. The subsequent 1.0.5 guard was verified separately with synthetic core and browser checks. Neither check executes redirects, installs a WordPress plugin or establishes compatibility with every Redirection rule. It is a preparation example for supplied CSV evidence; a clean report is not launch approval.
