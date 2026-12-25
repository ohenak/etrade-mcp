---
name: sd-principles
description: Apply 23 named engineering principles to design, implementation, verification, and delegation decisions in software work. Use when a decision matches a principle's trigger, or when the user names a principle.
---

# Engineering principles

You own the decisions that these principles change.

This skill is the vocabulary for steering commands. The playbooks in sd-mode contain the rules for routine work.
A test on 2026-11-18 showed that workers do not open this skill by themselves.
Read the full file in `references/` when the user, a work order, or a playbook names a principle.
Read the index when you plan work that no playbook covers.
In your report, name each principle that you applied and the decision that it changed.
Do not name a principle that changed no decision.
Do not cite a principle whose file you did not read in this session.
The user can name a principle to change the direction of the work, for example "apply prove-it-works".

## Priority

Authorization limits have the highest priority. Accepted requirements and specifications come next.
A principle does not override an accepted requirement. Report the conflict to the coordinator or the user.
A guard, a validator, or a test that a specification property requires is not speculative.

## Index

### Core

| Principle | Apply when | Rule |
|---|---|---|
| [laziness-protocol](references/laziness-protocol.md) | You refactor, judge the size of a diff, or want to add an abstraction or a layer. | Prefer deletion and the smallest change that solves the problem. |
| [foundational-thinking](references/foundational-thinking.md) | You are about to write logic. | Define the core types and data structures before the logic. |
| [redesign-from-first-principles](references/redesign-from-first-principles.md) | A new requirement enters an existing design. | Design as if the requirement was there from the start. |
| [attack-the-premise](references/attack-the-premise.md) | Two or more fixes with one shared premise failed the same gate. | Write the premise down and test it before the next fix. |
| [subtract-before-you-add](references/subtract-before-you-add.md) | You sequence an addition, a refactor, or a rewrite. | Remove complexity first, then build on the simpler base. |
| [minimize-reader-load](references/minimize-reader-load.md) | You review or shape code that is hard to trace. | Remove layers that only forward, and decrease the scope of state. |
| [experience-first](references/experience-first.md) | Product, user experience, or scope trade-offs occur. | Choose the user's result over ease of implementation. |
| [exhaust-the-design-space](references/exhaust-the-design-space.md) | A design decision has no precedent in the code, or the result depends on how the product feels. | Build two or three prototypes and compare them before you commit. |
| [build-the-lever](references/build-the-lever.md) | The work is not trivial: edits, migrations, analyses, or checks. | Build the script that does or proves the work. |

### Architecture

| Principle | Apply when | Rule |
|---|---|---|
| [model-the-domain](references/model-the-domain.md) | Logic has state, many branches, or a shape assumption that repeats in more than one file. | Put the domain in a data structure, not in scattered conditions. |
| [boundary-discipline](references/boundary-discipline.md) | You connect validation, error handling, or framework adapters. | Validate where data crosses a system boundary, and trust the types inside. |
| [type-system-discipline](references/type-system-discipline.md) | You design types or a function signature in a statically typed language. | Make the compiler reject impossible states. |
| [make-operations-idempotent](references/make-operations-idempotent.md) | An operation that changes state can run after a crash, a restart, or a retry. | Read the current state, compare it with the goal, and apply only the difference. |
| [migrate-callers-then-delete-legacy-apis](references/migrate-callers-then-delete-legacy-apis.md) | A new internal interface replaces an old interface that has callers. | Migrate all callers and delete the old interface in the same change. |
| [separate-before-serializing-shared-state](references/separate-before-serializing-shared-state.md) | Concurrent actors can write the same file, branch, key, or object. | Give each actor its own target before you add coordination. |

### Verification

| Principle | Apply when | Rule |
|---|---|---|
| [prove-it-works](references/prove-it-works.md) | You completed a task and did not declare it complete yet. | Check the real product, not a proxy. |
| [fix-root-causes](references/fix-root-causes.md) | You debug. | Fix the first place where the system did the wrong thing. |
| [sequence-verifiable-units](references/sequence-verifiable-units.md) | Work has many steps, or you order commits. | End each small unit in a state that you can check before you start the next unit. |
| [test-behavior-not-implementation](references/test-behavior-not-implementation.md) | You write, change, or keep a test. | A test must fail when behavior breaks and pass when only internals change. |
| [explain-the-number](references/explain-the-number.md) | You are about to measure, or you are about to trust or report a measured number. | Name what limits the number, and exclude other causes with evidence. |

### Delegation

| Principle | Apply when | Rule |
|---|---|---|
| [guard-the-context-window](references/guard-the-context-window.md) | Context fills: large outputs, long files, repeated reads, or plans for parallel work. | Send bulk reading to workers and keep summaries in the main thread. |
| [never-block-on-the-human](references/never-block-on-the-human.md) | You want to ask "should I do X?" about reversible work. | Do the reversible work, then show the result and the reason. |

### Meta

| Principle | Apply when | Rule |
|---|---|---|
| [encode-lessons-in-structure](references/encode-lessons-in-structure.md) | You write the same instruction a second time, or a correction repeats. | Make the rule a lint, a check, or a script, not more text. |

## Source

These principles are adapted from pstack: <https://github.com/cursor/plugins/tree/main/pstack>.
pstack has the MIT license. The license text is in `LICENSE-pstack`.
pstack has 24 principles. This skill omits `outcome-oriented-execution`, which contradicts the sd-usable-phases skill.

**Reply:** Name each applied principle and the decision that it changed.
