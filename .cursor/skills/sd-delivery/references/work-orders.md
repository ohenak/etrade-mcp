# Work orders and reports

Use repository formats when available. Keep these fields identifiable.
Requirements, specification, plan, and properties are YAML files. Cite their IDs and file paths in each work order.
A work order that assigns one of these artifacts must name the YAML file path as the deliverable.

## Work order

The first line of each work order is: `Read <path> before anything else.`
`<path>` is the absolute path of `worker.md`, which is in the same folder as this file.
Put the assigned action and its target on the next line. Then give the fields.

- Outcome: state the user-visible result and declared operating mode.
- Basis: link requirement, specification, property, and completion IDs.
- Scope: list allowed files, prohibited changes, and authorization limits.
- Ownership: name the writer and reviewer. Give writers disjoint files.
- Dependencies: name required artifacts and the gate that releases this work.
- Model: record the role from `model-roles.md`, the selected runtime model, and the reason for the role.
- Principles: name each principle that applies and give the path of its file in sd-principles.
- Evidence: state required failing tests, passing tests, integration checks, and expected results.
- Limits: state the uncertainty budget and stopping condition.
- Handoff: state required report fields. Workers must not delegate.
- Writing: apply sd-ste to artifacts and reports. Preserve exact identifiers and source quotes.

The Evidence field is the complete quality bar for the worker.

## Worker report

- Outcome and revision: identify completed work and exact revision or uncommitted state.
- Files: list changed paths and ownership exceptions.
- Trace: link requirements, specifications, properties, tests, and completion evidence.
- Checks: give commands and observed results. Separate passed, failed, skipped, and not-run checks.
- TDD: show the intended failing result, minimum implementation, and passing result.
- Choices: state each reversible choice that you made and its reason.
- Findings: state unresolved risks, blockers, and decisions needed.

## Review report

- Scope: identify the reviewed revision and files.
- Findings: for each implementation finding, give the exact command, the observed output, and the specified output.
- Artifact findings: for each artifact finding, cite the artifact ID and the rule that it does not obey.
- Not checked: list each check that could not run, and the reason.

Do not report a finding that you did not prove. A report with no findings is valid.

## Gate decision

Record the gate, evidence links, findings, and the verdict: `VERIFIED`, `NOT VERIFIED`, or `INCONCLUSIVE`.
Record the number of dropped findings and the reason.
State the reason in a concise decision summary. Do not include private internal reasoning.
Add the decision as a row in the decision log. Refer to `decision-log.md` in the same folder.
