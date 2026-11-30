# From a supplied 404 to a review decision

This AI-created illustration follows one finding in the [public synthetic report](README.md). It is a manual follow-up example, separate from the unchanged export. No real customer, assigned person, repair or approval is represented.

## What the finding establishes

The exported `DESTINATION_NOT_200` row names `https://new.example.com/missing` and says:

> Supplied crawl reports HTTP 404; this is not a live request.

The supplied file reports a 404. It does not establish what that URL returns now, whether the export describes staging or production, or whether the planned destination is correct. The source and map-record cells are blank in this finding; do not invent a source URL from those blanks.

## An illustrative follow-up record

A reviewer could keep the following alongside the export in their existing issue tracker or spreadsheet. These entries are suggestions written for this example; Migration Gate does not assign them automatically.

| Field | Example entry |
| --- | --- |
| Finding | `DESTINATION_NOT_200` |
| Target | `https://new.example.com/missing` |
| Status | Open — evidence and decision still needed |
| First action | Confirm the export date, environment and intended destination with the person responsible for the migration. |
| Suggested responsible role | Website developer; the team must assign an actual owner. |
| Decision to record | Is the supplied evidence outdated, is the proposed target wrong, or does an intended page need repair? The current finding does not answer this. |
| Evidence needed | A dated replacement export for the intended environment, the reviewed mapping decision, and a reference to any actual change. |
| Due date and reviewer | Unassigned; the team sets these before approval. |

If the destination is correct but the page needs repair, the owner fixes it outside this tool and obtains fresh evidence. If the map points to the wrong destination, the owner reviews and corrects the mapping. If the export is stale, obtain a new export. Do not change a status cell to 200 merely to remove the finding.

Keep the original evidence, record the actual decision and supporting reference, then rerun the corrected input files. A finding that disappears from a later CSV review is not proof that the deployed redirect works. Check the real redirect path and relevant indexing/canonical behavior separately, using an authorized environment and the team's normal validation process. Leave unresolved items open.

## What the paid kit contributes

The paid kit exports the finding as CSV and HTML and includes a separate manual exception register and launch-review template. Reviewers supply decisions, owners, evidence, dates and approvals. This example introduces no new application feature and demonstrates no measured time saving or customer outcome.

Use the [free checker and public inputs](README.md#reproduce-the-findings) to assess the checks. The useful purchase question is whether the exported report and manual follow-up fit a concrete step in your team's existing workflow.
