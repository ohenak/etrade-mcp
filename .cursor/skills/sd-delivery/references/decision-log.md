# Decision log

The decision log lets a person audit the delivery without the conversation.
It is one tab-separated values (TSV) file with one row for each decision.

## Location

Keep the log at `docs/<feature>/decisions.tsv` unless the repository defines a different location.
Commit the log when a reviewer needs it to accept the result.

## Columns

| Column | Content |
|---|---|
| `ts` | The ISO 8601 time of the decision. |
| `phase` | The gate or phase ID. |
| `decision` | The selected option or completed action, in one line. |
| `why` | The reason, in plain words. |
| `evidence` | A pointer: a commit, a `file:line`, an artifact ID, or an artifact path. |
| `result` | The observed result or verdict, for example `VERIFIED`, `reverted`, or `open`. |

The first row is the header: `ts`, `phase`, `decision`, `why`, `evidence`, `result`, with a tab between the names.

## Rules

- Add a row for each gate decision, each selected alternative, each revert, and each blocker.
- Do not add a row for a trivial action.
- Keep each cell on one line. Do not put a tab in a cell.
- Write a pointer in `evidence`. Do not write a paragraph there.
- Only add rows. Do not change or delete a row.
- If a row is incorrect, add a new row that replaces it. Refer to the time of the incorrect row.

## Check before delivery

1. Make sure that each row refers to a real decision or action.
2. Open each evidence pointer. Make sure that it shows what the row states.
3. Add a row for each change of direction that the log does not contain.
