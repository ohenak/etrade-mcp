---
name: sd-tdd
description: Implement software behavior through requirement-derived failing tests, minimum implementation, passing checks, and behavior-preserving refactoring.
---

# Test-driven implementation

You own the evidence that each change satisfies its requirement.

Read accepted requirements and [sd-spec](../sd-spec/SKILL.md) artifacts first.
The artifacts are YAML files. Read IDs, statements, formulas, and properties directly from the YAML fields.
If a test shows that a rule is incorrect, return the finding. Do not change a YAML artifact without an assignment.
Apply [sd-ste](../sd-ste/SKILL.md) to test descriptions, reports, and written artifacts.
Respect repository test tools and conventions.

1. Select one requirement or property. Identify its stable ID and observable result.
2. Add a focused test for that result before changing implementation.
3. Run the test. Record the command and observed failure.
4. Confirm that missing intended behavior caused the failure.
5. Add the minimum implementation that satisfies the test.
6. Run the focused test and relevant regression checks. Record observed results.
7. Refactor only after green. Run affected checks again after refactoring.

A syntax error, broken fixture, missing dependency, or forced assertion is not a valid red result.
Repair the test setup, then observe failure for the intended requirement.
Do not weaken an assertion merely to obtain green.
Previously passing tests do not prove new behavior. Link new evidence to the changed requirement.
A tests-only change is not implementation completion. Report the actual remaining work.
If behavior already exists, report that finding and its evidence. Do not claim a new red-to-green implementation cycle.

## Test quality

A test states what a user of the code can observe through its interface.
Judge each test against two changes.

- Break the behavior. The test must fail.
- Change only the internals and keep each observable result. The test must pass.

Rewrite or delete a test that does not satisfy both conditions.
Use the public interface with a concrete input.
Get the expected value from the requirement. Do not calculate it with the code under test.
Assert the error type that callers use. Do not assert the error message.

If a focused test needs brittle mocks or broad setup, use the closest executable check.
Examples are a targeted script, a reproduction command, and a snapshot comparison.
Show that this check fails before the implementation and passes after it.
State the reason for this selection in the report.

## Integrations

Use mocks only where the declared acceptance conditions permit them.
Use genuine integrations when they form part of the usable phase's acceptance conditions.
Record blocked or skipped integration checks. Do not count them as passing evidence.

**Reply:** Report requirement IDs, changed files, red command and result, implementation changes, green commands and results, and remaining gaps.

The independent reviewer must assess test intent, failure cause, regression coverage, and completion evidence.
Use [sd-delivery](../sd-delivery/SKILL.md) for delegated assignments and review gates.
