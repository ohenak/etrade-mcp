# Foundational thinking

Apply when: You are about to write logic.

Rule: Define the core types and data structures before the logic.

- Define the core types and data structures first.
- Find each access pattern. Select structures that agree with the most frequent paths.
- Remove duplication of structure. Do not remove each repeated line.
- Before actors share state, ask what occurs if a second actor changes that state.
- If the answer is not "nothing", isolate the state.
- Do first the work that helps all later phases: tests, shared types, and automatic checks.
- Remove dead code before that work.
- Keep each commit small and with one purpose.
