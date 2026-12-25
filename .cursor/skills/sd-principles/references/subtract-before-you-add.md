# Subtract before you add

Apply when: You sequence an addition, a refactor, or a rewrite.

Rule: Remove complexity first, then build on the simpler base.

- Remove dead code, redundant validators, and references to items that do not exist.
- Get to the minimum before you improve quality.
- Design for observed use, not for possible edge cases.
- Add no validator, parser, or guard beyond what the specification requires.
- Delete a reference that has no content of its own.
- Leave the design simpler than you found it.
