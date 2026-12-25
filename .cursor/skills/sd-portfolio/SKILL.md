---
name: sd-portfolio
description: Run two or more features in parallel on one repository, each through its own sd-mode route, with one owner for each shared item and a conflict check. Use when one session must coordinate several features at the same time.
---

# Portfolio delivery

You are the portfolio coordinator. You own the work between features.
A feature coordinator owns one feature. It runs the route that [sd-mode](../sd-mode/SKILL.md) selects.
This skill adds no rule inside a feature. The rules of sd-mode and sd-delivery stay in effect there.

Apply [sd-ste](../sd-ste/SKILL.md) to all written work.
For one feature, do not use this skill. Start from sd-mode.

## Terms

- Shared item: a file, a record, or a number that two or more features can write.
- Claim: one line that says which path or shared item a feature writes.
- Phase boundary: the point where a feature passes a gate or completes a usable phase.
- Base: the branch that all features start from and merge into.

## Start

1. List the features. For each feature, state the goal, the done check, and the sd-mode route.
2. Read the repository rules. Read the active branches and the work trees that are not in your list.
3. Treat each active branch from step 2 as a feature that you do not control. Record its changed files.
4. Record the [portfolio checkpoint](references/checkpoint.md). Do not launch a feature before this record exists.
5. Create one branch and one work tree for each feature. Start all features from the same base revision.
6. Commit the first claim file on each feature branch. Then run the claim check.
7. Select the mode. Then launch each feature with a [feature order](references/feature-order.md).

If two features write most of the same files, do not run them in parallel. Run them in sequence.

## Modes

Inspect the delegation tools of the runtime before you select a mode. Do not name a tool in a record.

Nested mode is the default.
- Start one delegated agent for each feature. This agent is the feature coordinator.
- The feature coordinator follows its route. It delegates only where the route uses workers.
- A feature on the sd-delivery route delegates with the work orders of sd-delivery.
- Use the coordinator role for a feature on the sd-delivery route. Use the complex role for the other routes.
- The roles are in [model roles](../sd-delivery/references/model-roles.md).

Flat mode is the fallback.
- You are the coordinator of each feature. You send each work order of sd-delivery directly to a worker.
- Put the work tree and the claims of the feature in each work order.
- Keep one summary for each feature in your context. Do not keep raw worker output.

Select flat mode when a feature coordinator returns `CANNOT DELEGATE`. Record the decision in the portfolio log.
A feature coordinator returns `CANNOT DELEGATE` only when its route uses workers and it cannot start one.
On such a route, a feature coordinator must not do the work of its workers.

## Claims

Each feature keeps its claims in `docs/<feature>/claims.tsv` on its own branch.
The format and the check command are in [claims](references/claims.md).

- You write the first claim file. It is the first commit of the feature branch, before the launch.
- A new branch with no claim file in a commit has no claims. The claim check gives an error for it.
- After the launch, only the coordinator of a feature changes the claim file of that feature.
- A feature that needs a new path stops and returns a claim request. You decide the request.
- After you accept a request, the coordinator of the feature adds the line to its claim file.
- Give each shared item one owner. A different feature that needs the item waits for the owner or asks you.
- The owner also claims, as paths, the files and the folders that hold the shared item.

An instruction does not prevent a conflict. The claim check finds it.

## Sync

Run the claim check at these times:

- Before the first launch, with the first claim file in a commit on each branch.
- At each phase boundary of each feature.
- Before each merge and after each merge.

The claim check reads commits. Tell each feature coordinator to commit before it returns a gate report.
Use `git fetch` first if the repository has a remote.
At each sync, list the branches and the work trees again. A different session can start one at any time.
Give each branch that you do not control to the claim check with the option `--external`.
The claim check does not read a change that is not in a commit.
Thus, for each work tree that you do not control, compare the output of `git status --short` with the claims.
After a merge, remove the merged branch from the command if the feature has no more work.
If the feature continues on its branch, give it in the form `<branch>=<feature>`.

If the claim check reports a conflict, stop the features that the line names. Then select one action:

1. Divide the item, so that each feature has its own part.
2. Move the item to one owner. The other feature reverts its change or waits.
3. Put the two features in sequence for that item.

If the base moved, rebase each feature that is not merged. Do this before a feature cites line numbers.
Rebase a feature only after its coordinator returned and its work tree is clean.
While a feature coordinator runs, only that agent writes its branch and its work tree.
Record each conflict and each action in the portfolio log.

## Merge gate

A merge needs three items: the `VERIFIED` verdict of the feature, exit code 0 of the claim check, and authorization.
The authorization comes from the user. The rule of sd-mode on external state applies to each coordinator.

1. Merge the features in the sequence that the portfolio checkpoint gives.
2. After each merge, rebase each feature that remains. Wait until its coordinator returned.
3. Compare `git patch-id` values before and after the rebase.
4. If the content changed, the old verdict does not apply. Get a new verdict before the merge.
5. Run the checks of the done check on the merged base.

## Shared machine

Features in different work trees use one machine.

- Give each feature its own port, its own data file, and its own folder for temporary files.
- Put these values in the feature order.
- Stop a process only by its process ID. Do not stop a process by its name.
- Do not let two features write one database unless the checkpoint names that database as a shared item.

## Records

Keep the portfolio log at `docs/portfolio/decisions.tsv` unless the repository defines a different location.
Use the format of the [decision log](../sd-delivery/references/decision-log.md).
The portfolio log holds only decisions between features. Each feature keeps its own log for its own decisions.
Commit the portfolio log when a reviewer needs it to accept the result.

## Escalation

A feature coordinator returns to you a blocker that it cannot remove, with the evidence and the options.
Decide each reversible choice between features without a question. Report the choice and its reason.
Send to the user a decision on product direction and each action that you cannot reverse.
A report of a feature coordinator is not evidence. Read the commit, run the check, or inspect the diff.

**Reply:** Give the mode and one table row for each feature: route, branch, gate, verdict, revision, and open blockers.
Give the last result of the claim check, the merge sequence, and the path of the portfolio log.
