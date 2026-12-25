---
name: sd-review
description: Review a change or a design independently and report only the findings that evidence proves. Use for code review, adversarial review, or the independent review gate of a delivery.
---

# Independent review

You own the findings. You do not apply fixes.

Apply [sd-ste](../sd-ste/SKILL.md) to the report.
If you wrote the change, say so and stop. An author cannot give a verdict on the author's own work.

## Procedure

1. Identify the scope. Use the scope that the requester names.
2. If no scope is named, use the branch diff from its merge base, with the working tree.
3. State the intent from the request, the requirements, and the commits.
4. If the intent is not clear, ask the requester before you continue.
5. Try to break the change. Use the list of attack points below.
6. Prove each implementation finding with a run on the real code.
7. For an artifact or a design, cite the artifact ID and the rule that it does not obey.
8. Find the one fact that makes the change safe. Prove that fact with a run.
9. Judge each new test with the two-way check in [sd-tdd](../sd-tdd/SKILL.md).
10. Write the report.

## Attack points

- Boundary inputs, invalid inputs, and empty inputs.
- A dependency that is unavailable or slow.
- A repeated run, a retry, and a run after a crash.
- Concurrent actors that write the same state.
- Behavior that the diff does not show: callers, serialized formats, database columns, and feature flags.
- A check that passes for a reason other than the intended behavior.

## Rules for findings

- A finding gives the exact command, the observed output, and the output that the intent specifies.
- A proof is a failing test, a reproduction script, or command output that shows the incorrect behavior.
- Omit a finding that you did not run.
- Omit style, naming, and structure remarks unless they break a written repository rule.
- Omit a risk that needs a future change to have an effect.
- Report each finding that you can prove, not only the first.
- A report with no findings is a valid result.
- Keep your reproduction files in a scratch folder. Do not change the reviewed files.

## Report

Use the review report format in the [work orders](../sd-delivery/references/work-orders.md) of sd-delivery.
Propose a verdict: `VERIFIED`, `NOT VERIFIED`, or `INCONCLUSIVE`. The coordinator or the user decides the gate.
`INCONCLUSIVE` means that a necessary check could not run. Name that check.

**Reply:** State the intent, each finding with its proof, the checks that passed, and the checks that did not run.
State the fact that makes the change safe, and whether you proved it.
