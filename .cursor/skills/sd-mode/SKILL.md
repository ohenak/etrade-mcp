---
name: sd-mode
description: Route a software task to the correct playbook for a feature, bug fix, refactoring, investigation, or migration. Use as the entry point for development work that needs rigor.
---

# Development mode

You own the route and the result.

## Start

1. State the user's goal and the smallest change that satisfies it.
2. State the done check. A done check is a command or an observation that can pass or fail.
3. Select one route from the table.
4. Copy the steps of the playbook into your task list before you start.
5. Do the steps in sequence. Reply with the contract at the end of the playbook.

If the user did not give a done check, propose one and continue. A duration is not a done check.
If the user says "new task", select the route again.
Each playbook contains the rules that it needs. A reader can open a playbook directly.
If the user names a principle, read its file in [sd-principles](../sd-principles/SKILL.md) and apply it.

## Routes

| Task | Route |
|---|---|
| New or changed behavior | [sd-delivery](../sd-delivery/SKILL.md) |
| A defect in current behavior | [bug fix](playbooks/bug-fix.md) |
| A change of structure with no change of behavior | [refactoring](playbooks/refactoring.md) |
| A question, with no code change | [investigation](playbooks/investigation.md) |
| A change of schema, data, external interface, protocol, configuration, or dependency | [migration](playbooks/migration.md) |

For a small feature, use [sd-spec](../sd-spec/SKILL.md) and [sd-tdd](../sd-tdd/SKILL.md) directly, without delegated workers.
If a task has two types, divide it. Deliver the structure change before the behavior change.

## No route fits

Design the procedure before you change code.

1. State the done check and the scope. Give the number of units and the blockers that you found.
2. Divide the work into units that you can deliver independently. Put the largest uncertainty first.
3. Build the check before the work. Record the baseline from the state before the change.
4. For each unit: state the hypothesis, make the smallest change, and measure with the check.
5. Keep a unit that moved the check. Revert a unit that did not.
6. Record each decision in the decision log of sd-delivery.
7. Check the complete result against the done check on the real product.

## Rules for all routes

- Apply [sd-ste](../sd-ste/SKILL.md) to all written work.
- If you delegate, use the work orders, the worker rules, and the verdicts of sd-delivery.
- For an independent review, use [sd-review](../sd-review/SKILL.md).
- Do not merge, publish, deploy, or modify external state without applicable authorization.
- Do not relax the done check to complete the task. Report a real blocker with its evidence.

**Reply:** Give the selected route and the contents that its playbook specifies.
