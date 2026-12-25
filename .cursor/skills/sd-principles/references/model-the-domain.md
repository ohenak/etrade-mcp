# Model the domain

Apply when: Logic has state, many branches, or a shape assumption that repeats in more than one file.

Rule: Put the domain in a data structure, not in scattered conditions.

- Use a state machine, not flags that must agree.
- Use a typed model, not loose parameters.
- Use a table, a registry, or a tagged union, not branches in many files.
- Keep simple code when the shape is clear, local, and stable.
- Reject an abstraction that adds a layer but removes no branch and no invalid state.

Sign that you did not apply it: a condition chain gets one more branch.
A second sign: a second flag must agree with the first flag.
