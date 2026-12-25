# Boundary discipline

Apply when: You connect validation, error handling, or framework adapters.

Rule: Validate where data crosses a system boundary, and trust the types inside.

- Validate and handle errors where data crosses a system boundary.
- Boundaries are command arguments, configuration files, the network, and external interfaces.
- Parse raw data into domain types at the boundary.
- Inside the boundary, trust the types. Do not validate again.
- Keep transport types and framework types out of the public interface.
- Put business logic in pure functions. Keep the code that calls them thin.

Test 1: does this data cross a boundary now? If not, the validation is redundant.
Test 2: can this be a pure function? If yes, extract it.
