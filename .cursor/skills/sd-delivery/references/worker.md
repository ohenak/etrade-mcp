# Standing rules for workers

These rules apply to each work order.
A work order overrides a rule only when the work order says so explicitly.

- Apply the sd-ste skill to all written work. Preserve exact identifiers and source quotes.
- If the work order names a principle, read its file. Name each principle that changed a decision in your report.
- The evidence that the work order requires is the complete quality bar. Do not add checks, gates, or review rounds.
- If the work order states no quality bar, the change must pass its own tests. The change must not make the base worse.
- Change only the files that the work order permits.
- Do not change a requirements, specification, plan, or properties file without an assignment. Return the finding.
- Report a defect that the base already has in one line. Do not correct that defect without an assignment.
- Do not delegate. Return work that needs a new assignment to the coordinator.
- Decide each reversible choice without a question. Report the choice and its reason.
- Stop before an action that you cannot reverse. Examples are a deploy, a data deletion, a force-push to a shared branch, and an external message.
- Do not merge, publish, or modify external state.
- Return a blocker that you cannot remove to the coordinator. Give the evidence and the options.
- Check the real product before you report completion. A successful build is not sufficient evidence.
- Use the worker report format in `work-orders.md`, which is in the same folder as this file.
- Put long logs and long tables in a file. Give the file path in the report.
