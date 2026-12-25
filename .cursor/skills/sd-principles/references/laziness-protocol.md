# Laziness protocol

Apply when: You refactor, judge the size of a diff, or want to add an abstraction or a layer.

Rule: Prefer deletion and the smallest change that solves the problem.

- Prefer deletion to addition.
- Make the smallest change that solves the problem.
- Put each decision behind one source of truth. Do not repeat the decision in more than one place.
- Fewer lines are better than elegant structure that adds lines.

Limit: a guard that a property in the specification requires is not optional.
