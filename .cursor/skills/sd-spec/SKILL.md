---
name: sd-spec
description: Define traceable requirements, specifications, implementation plans, testable properties, and completion criteria before software feature work.
---

# Feature specification

You own the trace from each requirement to its completion evidence.

Apply [sd-ste](../sd-ste/SKILL.md) to all artifacts.
Read repository conventions and accepted specifications first. Reuse their terms and identifiers.
Every feature needs the following artifacts. A small feature can use one concise file with stable IDs and trace links.
Do not require separate documents when one file gives sufficient evidence.
For a change of one or two files with an obvious method, omit the plan. Record that decision in the requirements file.

## Artifact format

Write requirements, specification, plan, properties, and the definition of done as YAML files.
Do not write these artifacts as Markdown files.
Store them in `docs/<feature>/` unless the repository defines a different location.
Use these file names: `requirements.yaml`, `specification.yaml`, `plan.yaml`, and `properties.yaml`.
A small feature can keep properties in `specification.yaml` and the definition of done in `requirements.yaml`.
Write each requirement and each specification rule as one YAML list item.
Give each item an `id`, a `title`, and a `statement`. The `statement` is one sentence that obeys sd-ste.
Put formulas, formats, commands, and patterns in separate fields. Do not put them in the `statement`.
Record trace links as YAML lists of IDs, for example `implements`, `verifies`, and `trace`.
Parse each YAML file after each change. Check that each trace link points to an existing ID.
Do not convert accepted Markdown artifacts to YAML unless the user requests the conversion.
Proposals, reports, and procedures for human readers are not rule artifacts. They can use Markdown or HTML.

## Artifact content

- Requirements: define the user outcome, scope, exclusions, constraints, and acceptance conditions.
- Specification: define behavior, interfaces, data rules, errors, and relevant operating modes.
- Plan: define implementation steps, dependencies, ownership, checks, and rollback needs.
- Properties: define testable invariants, failure boundaries, and expected behavior at those boundaries.
- Definition of done: define the evidence required to accept the feature.

Use stable IDs for each requirement, specification rule, property, and completion condition.
Trace each requirement through specification rules, properties, planned tests, and completion evidence.
Retain existing IDs when revising artifacts. Record changed scope explicitly.

For each property, state its inputs, preconditions, observable result, and failure boundary.
Include invalid inputs, unavailable dependencies, time boundaries, and partial failure when relevant.
Describe rejection and recovery behavior. Do not invent unrelated failure cases.
The check for each property must fail on a broken variant of the code.
A check that did not fail on a broken variant is not completion evidence.
Acceptance conditions must distinguish success from failure through observable evidence.

Resolve critical ambiguities before dependent implementation. Record assumptions that can safely remain open.
Use [sd-usable-phases](../sd-usable-phases/SKILL.md) for large or uncertain work.
Each usable phase needs its own acceptance conditions and completion evidence.
Use [sd-tdd](../sd-tdd/SKILL.md) to turn requirements and properties into executable checks.

At the specification gate, check coverage, consistency, feasible integrations, and unresolved decisions.
Do not approve implementation when missing decisions could invalidate its design or acceptance tests.
For delegated delivery, use [sd-delivery](../sd-delivery/SKILL.md) and its work-order format.

**Reply:** Give the artifact paths, the number of IDs of each type, and the result of the trace check.
Give the open assumptions and the unresolved decisions.
