# Portfolio checkpoint

The portfolio checkpoint is the record that you make before you launch a feature.
It is the throughput checkpoint of sd-delivery at the level of features.
Keep it at `docs/portfolio/checkpoint.yaml` unless the repository defines a different location.
Record it again after each merge, when a feature starts or stops, and when a sync finds a new external branch.

## Fields

| Field | Content |
|---|---|
| `base` | The base branch and its revision. |
| `mode` | `nested` or `flat`, and the reason. |
| `features` | One item for each feature: `name`, `route`, `branch`, `worktree`, `done_check`, and `machine`. |
| `machine` | The port, the data file, and the temporary folder of the feature. |
| `shared_items` | One item for each shared item: `item`, `files`, `owner`, `others`, and `rule`. |
| `external` | Each active branch that you do not control, with its changed files. |
| `merge_order` | The feature names in the sequence of their merges, and the reason. |
| `blocking_first` | The work that must be in the base before parallel work starts. |

## Rules

- Keep each field. If a field does not apply, write `n/a` and the reason.
- A shared item has one owner. The field `others` names the features that read or need the item.
- The field `rule` says how a different feature gets a change: it waits, or it sends a request.
- Put a shared interface in `blocking_first`. Deliver it to the base before the dependent features start.
- Put the feature that owns the most shared items first in `merge_order`.
- The field `files` names each file and each folder that holds the shared item.
- Copy each shared item to the claim file of its owner with the kind `shared`.
- Copy each entry of `files` to the same claim file with the kind `path`.

## How to find shared items

1. List the files that each feature will change. Use the plan of the feature or a search of the code.
2. Find each file that is in two lists.
3. Find each number or name that has a sequence. Examples are a schema version and a migration number.
4. Find each record that has one writer at a time. Examples are a lock file and a generated file.
5. Find each resource of the machine or of an external service that the features share.
