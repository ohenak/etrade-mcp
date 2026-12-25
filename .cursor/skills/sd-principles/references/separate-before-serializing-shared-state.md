# Separate before serializing shared state

Apply when: Concurrent actors can write the same file, branch, key, or object.

Rule: Give each actor its own target before you add coordination.

- Ask if the actors need one shared object, or if they publish independent facts.
- By default, give each actor its own file, key, branch, or folder.
- Merge only where the state is read.
- Two workers that each write a field in one file still share state.
- Serialize only when one shared target is a real invariant.
- Serialize with a mechanism: a lock file, one writer, phases in sequence, or compare-and-swap.
- An instruction is not concurrency control.
