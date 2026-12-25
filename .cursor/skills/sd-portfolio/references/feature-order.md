# Feature order

A feature order starts one feature coordinator in nested mode.
In flat mode, put the fields `Work tree`, `Claims`, and `Machine` in each work order of sd-delivery.

## Feature order

The first line is: `You are the coordinator of the feature <name>. Read <path> and select the route.`
`<path>` is the absolute path of the `SKILL.md` file of sd-mode.
Then give these fields.

- Goal: state the user-visible result and the done check of the feature.
- Route: name the sd-mode route. The feature coordinator can return a different route with its reason.
- Work tree: give the absolute path and the branch. All changes and all commands stay in this folder.
- Base: give the base branch and its revision.
- Claims: give the path of the claim file on the branch. Give the absolute path of `claims.md`.
- Shared items: name each item that this feature owns, and each item that a different feature owns.
- Machine: give the port, the data file, and the folder for temporary files.
- Delegation: state that this order permits delegation where the route uses workers. Those workers must not delegate.
- Model: record the role, the selected runtime model, and the reason for the role.
- Limits: state the authorization limits and the stopping condition.
- Return: state the times when the feature coordinator stops, and the fields of the gate report.

## Standing rules for a feature coordinator

Put these rules in each feature order. A skill rule does not reach an agent unless the order gives it.

- If your route uses workers, first make sure that you can start one. If you cannot, return `CANNOT DELEGATE`.
- The claim file is on the branch at the start. Change only the paths that the claim file contains.
- If you need a path or a shared item that you did not claim, stop and return a claim request.
- Add a line to the claim file only after the portfolio coordinator accepts the request.
- Do not write a shared item that a different feature owns. Return a request to the portfolio coordinator.
- Give each worker the work tree path and the claims in its work order.
- Commit before you return. Stop and return a gate report at each phase boundary.
- Do not rebase, merge, push, publish, or deploy. Do not change a branch or a work tree of a different feature.
- Stop a process only by its process ID. Use only the port and the data file of this order.
- Keep the decision log of the feature at `docs/<feature>/decisions.tsv` on the feature branch.
- Return a blocker that you cannot remove, with the evidence and the options.

## Gate report

- Feature and revision: give the branch and the commit of the report.
- Gate: name the gate or the phase, and the proposed verdict.
- Checks: give the commands and the observed results. Separate passed, failed, skipped, and not-run checks.
- Claims: list each claim request and each change of the claim file.
- Shared items: state each change to an item that this feature owns.
- Blockers: state the open blockers and the decisions that you need.

## After a gate report

1. Read the commit. Do not accept the report as evidence.
2. List the branches and the work trees again. Add each new branch as an external branch.
3. Run the claim check for each feature branch that has work and for each external branch.
4. Decide each claim request. Record the decision in the portfolio log.
5. Send the decisions to the same feature coordinator, and tell it to continue.
6. If that agent is not available, start a new agent with the order, the reports, and the decisions.
