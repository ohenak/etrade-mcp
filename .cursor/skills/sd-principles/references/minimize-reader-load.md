# Minimize reader load

Apply when: You review or shape code that is hard to trace.

Rule: Remove layers that only forward, and decrease the scope of state.

- Remove layers that only forward: a wrapper with one caller, or an adapter with one implementation.
- Decrease the scope of state. Prefer a return value to a mutation.
- Prefer a local variable to a field, and a field to module state.
- Calculate a value from its source. Do not keep two copies in agreement.
- State an invariant one time, at the boundary.

Reader load has two parts: the layers to trace, and the hidden state to remember.
Test: a new reader must answer "where does X come from?" and "what can change X?" in 30 seconds.
