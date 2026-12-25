---
name: sd-usable-phases
description: Split large or uncertain software features into usable end-to-end phases with explicit operating modes and acceptance evidence.
---

# Usable delivery phases

You own the phase boundaries and the acceptance evidence for each phase.

Apply [sd-ste](../sd-ste/SKILL.md) to phase plans and reports.
Write the phase plan as YAML in `plan.yaml`. Do not write the phase plan as Markdown.
Give each phase a stable `id`. Use the artifact format rules in [sd-spec](../sd-spec/SKILL.md).
Divide work by usable outcomes, dependencies, and uncertainty. Do not use arbitrary file, line, or duration thresholds.

For each phase, define:

- User and outcome: who can use the result and what they can accomplish.
- Operating mode: state the supported environment and restrictions.
- Complete path: identify the interface, logic, data, and integrations needed for that outcome.
- Acceptance: define observable success and failure evidence.
- Dependencies: name prior phases and unresolved decisions.
- Completion: link requirements, properties, tests, and the definition of done through [sd-spec](../sd-spec/SKILL.md).

Deliver a usable path through the system in each phase.
A declared restricted mode can be valid when it serves a real user outcome.
Do not relabel scaffolding, disconnected layers, or mocked demonstrations as usable delivery.
Use genuine integrations whenever acceptance depends on them.
If access prevents integration checks, record the blocker. Keep that completion condition open.

Use a time-boxed spike to answer a specific uncertain question.
State its question, evidence method, time limit, and exit decision before starting.
A spike produces evidence. It does not count as a usable delivery phase.
Use its findings to revise phase boundaries or escalate the decision.

If a run can answer the question, build a prototype for the spike. Do not ask the user that question.
Ask the user only for a product decision or a preference that no run can answer.
Build the prototype in a scratch folder outside the production source. Code quality is not important there.
To compare alternatives, build two or three variants. Give each variant a label and put the variants behind one switch.
Record the observation for each variant: its output, its timing, or a screenshot.
Recommend one variant with its evidence. State that the prototype code is temporary.
Do not move prototype code into a delivery phase. Implement the selected variant through sd-tdd.

Order phases to expose important integration risks early while preserving a useful outcome.
Do not promise later acceptance from earlier scaffolding alone.
Implement phase behavior through [sd-tdd](../sd-tdd/SKILL.md).
Use [sd-delivery](../sd-delivery/SKILL.md) for dependency sequencing and independent review.

**Reply:** Give the `plan.yaml` path and each phase with its operating mode and acceptance evidence.
Give the dependencies, the spike results, and the open decisions.
