# Type system discipline

Apply when: You design types or a function signature in a statically typed language.

Rule: Make the compiler reject impossible states.

- Make the compiler reject impossible states, mixed primitives, and variants without a handler.
- If two arguments have the same primitive type but different meanings, give each its own type.
- Validate a value one time, when you create it.
- External data has no type until you parse it at the boundary.
- If a schema owns a shape, derive the type from the schema.
