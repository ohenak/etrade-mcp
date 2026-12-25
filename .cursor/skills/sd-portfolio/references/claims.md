# Claims

A claim file says what one feature writes. The claim check compares the claim files with the commits.

## Claim file

The path is `docs/<feature>/claims.tsv` on the branch of the feature.
The file is tab-separated values with one header row: `kind`, `item`, `note`.

| `kind` | `item` | Meaning |
|---|---|---|
| `path` | `web/backend/billing/` | A folder and all files in it. The item ends with `/`. |
| `path` | `web/backend/accounts/levels.ts` | One file. |
| `path` | `web/tests/billing*.test.ts` | A pattern with `*`, `?`, or `[`. The `*` also matches `/`. |
| `shared` | `schema-version` | A shared item from the portfolio checkpoint. The name must be the same in all files. |

The folder `docs/<feature>/` is always a claim of its feature. Do not add a line for it.
A `shared` line compares only the name of the item. It does not know the files that hold the item.
Thus the owner of a shared item also adds a `path` line for each file or folder that holds it.
An example is the folder of the migrations for the shared item `schema-version`.
Write the claim file in UTF-8.
A line that starts with `#` is a comment.
A file name that is equal to the item always matches, also when the name contains `[`, `*`, or `?`.
In a pattern, write `[[]` for the character `[` of a file name.
Make each claim as narrow as the work permits. A claim of a full source folder blocks the other features.

## Claim check

Run the command from the folder of this skill, or give the full path of the script.

```
python3 scripts/check_claims.py --repo <repository> --base <base> [--external <branch>] <branch>[=<feature>] ...
```

Each `<branch>` is a feature branch with a claim file in its changes from the base.
The form `<branch>=<feature>` reads `docs/<feature>/claims.tsv` on the branch, also when that file is in the base.
Use that form for a feature that continues on its branch after a merge of one phase.
Do not give a branch that is merged and has no more work.
The option `--external` names a branch that has no claim file. You can use the option more than one time.
The claim check compares only the changed files of an external branch with the claims of the features.

The claim check reads only commits. A change that is not in a commit is not visible to it.
The changed files of a branch are the files of `git diff --name-only --no-renames <base>...<branch>`.
A rename is a change of the old path and of the new path.
A feature branch with no claim file in its changes causes an `ERROR` line. The claim check cannot know its claims.
The claim check does not guess the state of a branch from the history. You give the state with the form of the name.
Two names of one commit with the same claim file are one feature.
Two features at one commit with different claim files are two features. Each feature keeps its claims.
A name that is a branch is always read as a branch, also when it contains `=`.
The feature name in the form `<branch>=<feature>` is one folder name. It cannot contain `/`.

| Output line | Meaning | Action |
|---|---|---|
| `CLAIM` | Two branches claim paths that overlap. | Divide the path or give it one owner. |
| `SHARED` | Two branches claim the same shared item. | Give the item one owner. |
| `WRITE` | A branch changed a file that a different branch claims. | Stop the two features. Revert or move the change. |
| `UNCLAIMED` | A branch changed a file that it did not claim. | Add the claim or revert the change. |
| `ERROR` | The input is incorrect: no claim file, an unknown kind, or an unknown branch. | Correct the input. |

The exit code is 0 for no conflict, 1 for one or more conflicts, and 2 for incorrect input.
The comparison of a pattern with a folder is cautious. It can report a conflict that is not real.

## Limits

The claim check finds two writers of one file. It does not find two changes that disagree in meaning.
It does not read a change that is not in a commit. It does not find a branch that you did not name.
An example is a function in one feature and its caller in a different feature.
The tests on the merged base find that type of conflict. Run them at the merge gate.

The tests of the script are in `scripts/test_check_claims.py`.
