# Mixed valid and rejected targets — Migration Gate 1.0.6

Checked 10 December 2026. **The current analyzer blocks the source and every accepted map row whose path reaches it. It does not follow the valid target when that source also has a rejected target. No false-terminal or chain-shortening defect reproduced in this bounded check.**

## Exact fixture

```csv
Source,Target,Status
https://example.com/a,https://example.com/b,301
https://example.com/b,https://example.com/c,301
https://example.com/c,https://example.com/d,301
https://example.com/c,ftp://example.com/rejected,301
```

Observed output:

- Four input rows, three accepted URL rows, three distinct accepted sources, zero terminal destinations.
- `INVALID_URL` at CSV record 5 for the FTP target.
- Three `INVALID_OUTGOING_PATH` errors, attached to records 2, 3 and 4 (`/a`, `/b`, `/c`). Each identifies `/c` and rejected record 5; the final destination remains unknown.
- No `REDIRECT_CHAIN`, `CONFLICTING_SOURCE` or `AMBIGUOUS_PATH` in this fixture.

Swapping the two `/c` rows changes their record numbers, but preserves the blocked-source set and zero-terminal result. The valid `/c → /d` row itself remains blocked.

## Why

The [current source](https://github.com/vicatnight/migration-gate-free/blob/8dcb7759d6235de9dfc28be71116d299491c3dcf/free_checker.html#L88) records a normalized valid source in `invalidOutgoing` when its target fails URL validation. It preserves the original `INVALID_URL` and excludes that row from accepted entries and `bySource`.

At [the beginning of every traversal step](https://github.com/vicatnight/migration-gate-free/blob/8dcb7759d6235de9dfc28be71116d299491c3dcf/free_checker.html#L125), `invalidOutgoing` is checked before the accepted-target group is followed. Thus a valid alternative target does not override rejection provenance. `CONFLICTING_SOURCE` concerns differing accepted rows; mixed valid/rejected input is reported through the invalid-URL/path diagnostics instead. The analyzer does not infer server rule precedence.

## Bounded controls

Seven fixtures passed exact code/count/terminal assertions against the actual unchanged core:

| Fixture | Terminal destinations | Main findings |
| --- | ---: | --- |
| Original three-row rejected ending | 0 | 1 INVALID_URL, 2 INVALID_OUTGOING_PATH |
| Mixed valid then rejected | 0 | 1 INVALID_URL, 3 INVALID_OUTGOING_PATH |
| Mixed rejected then valid | 0 | Same policy, adjusted row numbers |
| Remove rejected row | 1 | 2 REDIRECT_CHAIN |
| Repair rejected row to the same valid target | 1 | 1 DUPLICATE_SOURCE, 2 REDIRECT_CHAIN |
| Repair to a different valid target | 0 | 1 CONFLICTING_SOURCE, 4 AMBIGUOUS_PATH |
| Mixed case plus independent `/x → /y` | 1 | Mixed paths remain blocked; independent terminal survives |

Removing or repairing a row here is a synthetic comparison, not advice to discard actual input without investigating the responsible rule.

## Reproduction and scope

From the repository root, run `node examples/mixed-targets/check.cjs` with Node.js. No packages need to be installed. It verifies the exact HTML hash, extracts the original deterministic core up to `const EDITION`, and evaluates it with Node's standard `URL` implementation. It writes each CSV fixture and full results to `results.json`. No source fix or instrumentation was introduced.

Checked analyzer baseline commit: `8dcb7759d6235de9dfc28be71116d299491c3dcf`.
Source blob: `6cebf33de30ec0c2574f46a049f93e7ab9e0a929`.
HTML: 35,475 bytes, SHA-256 `57b554f692842ac6e0c52fd0b920ff3d8f18a8745c71c25b419bd5ca6e3566e1`.

Repository root, README and release notes were inspected. The root lists no package manifest, dependency lockfile or AGENTS.md; this is an isolated copied HTML fixture, not a modified shared git checkout. Existing work was untouched.

Only the public free-edition analyzer was executed. The paid ZIP, live hosted response, browser DOM, exports, actual server precedence and live redirect behavior were not retested. Synthetic cases do not establish broad correctness, human review or purchase interest. Random-map statistics suggested in an external AI-agent discussion were not reproduced or adopted.


## Try the four-row example

Open the [free checker](https://migration-gate-free.onrender.com/), load [mixed_valid_then_rejected.csv](mixed_valid_then_rejected.csv) as the redirect map, leave crawl and inventory inputs empty, and select **Review files**. It fits within the free edition's 25-row limit. The expected diagnostic counts above come from the deterministic core check; this specific fixture was not re-run through the browser UI.

The adjacent CSV files and [results.json](results.json) contain all seven synthetic controls. Investigate the rejected real-world input with the responsible team before changing a production mapping. This example does not require the paid kit.
