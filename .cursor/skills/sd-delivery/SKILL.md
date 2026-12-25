---
name: sd-delivery
description: Coordinate software feature delivery through requirements, specifications, TDD, usable phases, and independent review. Use for end-to-end feature work with delegated workers.
---

# Software delivery

You own the gates and the decisions. Workers create the deliverables.

Read [sd-ste](../sd-ste/SKILL.md) for all written work.
Use [sd-spec](../sd-spec/SKILL.md), [sd-tdd](../sd-tdd/SKILL.md), and [sd-usable-phases](../sd-usable-phases/SKILL.md) at their delivery gates.
Requirements, specification, plan, and properties are YAML files. Refer to the artifact format rules in sd-spec.
Tell each specification worker to create YAML artifacts. Return Markdown versions of these artifacts.
Name the principles from [sd-principles](../sd-principles/SKILL.md) that apply to a work order, and give their file paths.
Put each rule that a worker must obey in the work order. A worker does not open a skill that the work order does not name.
Tell the independent reviewer to use [sd-review](../sd-review/SKILL.md).
For other task types, start from [sd-mode](../sd-mode/SKILL.md).

## Coordinator and workers

Inspect the runtime's available models and delegation tools before you assign work.
Assign each task to a role in [model roles](references/model-roles.md). Use the model that the file gives for your runtime.
Use the coordinator role for architecture, planning, coordination, and review gates.
Runtime capabilities control selection.
Do not claim that you changed your own model.
If the coordinator model is unavailable, state the limitation. Request a model change or an explicit operating decision.
Do not silently substitute a weaker coordinator.

Delegate artifact creation, implementation, tests, and independent review to worker roles.
Use the simple role for simple, bounded work. Use the standard role for standard work. Use the complex role for complex technical work.
Choose from actual runtime models. Report unavailable choices and their effect before changing the planned assignment.
Workers must not delegate. Return work that needs a new assignment to the coordinator.
If delegation is unavailable, report the blocked assignments. Do not simulate separate workers.

Start each work order with the instruction to read [worker rules](references/worker.md). Give the absolute path of that file.
Skill rules do not reach a worker unless the work order gives them.
Assign a fix round, a retry, or a follow-up to a new worker.
Give the new worker the original work order, the later directives, and the earlier report.
Continue an existing worker only when it holds state that is costly to move, such as uncommitted changes.

## Delivery gates

1. Read repository rules, current artifacts, and relevant interfaces. Preserve scope and authorization limits.
2. Assign a specification worker. Apply sd-spec before implementation starts.
3. Divide large or uncertain work with sd-usable-phases. Record dependencies and acceptance evidence for each phase.
4. Record the throughput checkpoint. Give each writer disjoint file ownership. Assign shared interfaces first, then dependent work.
5. Assign implementation and tests through sd-tdd. Review the observed red and green results.
6. Assign an independent reviewer who did not author the reviewed artifacts or implementation.
7. Resolve findings through bounded worker assignments. Repeat affected checks after changes.
8. Accept delivery only when requirements, properties, and the definition of done have evidence.

The coordinator decides gates and explains decisions. Workers create the deliverables.
An independent reviewer may use a lower-tier model. The coordinator retains the final gate decision.
Use [work orders and reports](references/work-orders.md) for each assignment.
Do not merge, publish, deploy, or modify external state without applicable authorization.

## Throughput checkpoint

Record these four items before you assign parallel work.

- Blocking first steps: name the gates that must pass before parallel work starts.
- Independent work: name the tasks with disjoint files that can run in parallel.
- Shared state: name each file, branch, or record that two workers can write.
- Smallest decomposition: state the smallest number of workers that is safe, and the reason.

For each shared state item, divide the item or assign one writer.
If an item does not apply, keep the item. Write `n/a` and the reason.
Record the checkpoint again at each phase boundary.

## Review and verdicts

For an implementation review, the reviewer must prove each finding with a run.
Each finding gives the exact command, the observed output, and the output that the requirement specifies.
For an artifact review, each finding cites the artifact ID and the rule that it does not obey.
Run the command of each implementation finding again before you accept the finding.
Drop a finding that no run proves. Record the number of dropped findings and the reason.
A review with no findings is a valid result.

Only a worker who did not write the change can give a verdict on it.
Each gate decision uses one verdict: `VERIFIED`, `NOT VERIFIED`, or `INCONCLUSIVE`.
`INCONCLUSIVE` is not a pass. State the check that could not run.
A verdict applies to one revision. Verify again when the content of the change is different.
Compare `git patch-id` values to find whether a rebase changed the content.

## Evidence and escalation

Check the real product: run the feature, read the stored value, or inspect the diff.
A successful build or a worker's report is not sufficient evidence.
If a check fails, examine the observation method before you examine the system.
For uncertainty, state the question and choose bounded evidence checks before work starts.
Set a stopping condition, such as two targeted checks or one time-boxed investigation.
Escalate unresolved uncertainty with evidence, options, and the decision needed. Do not repeat an unproductive search.
Do not infer acceptance from a worker's confidence or from passing old tests.
Send bulk reading to workers. Keep summaries in your context, not raw output.
If you give the same correction two times, use [sd-correct](../sd-correct/SKILL.md).

Decide each reversible execution choice without a question. Report the choice and its reason.
Stop before an action that you cannot reverse. Examples are a deploy, a data deletion, a force-push to a shared branch, and an external message.
Escalate a missing decision that can invalidate the design or the acceptance tests.
Product direction comes from the user.

Record each gate decision and each change of direction in the [decision log](references/decision-log.md).
Do not request or expose private internal reasoning.

**Reply:** State each gate and its verdict, the exact revisions, and the commands with their observed results.
Separate passed, failed, skipped, and not-run checks. Give the decision log path and the open blockers.
