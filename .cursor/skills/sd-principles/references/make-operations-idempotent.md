# Make operations idempotent

Apply when: An operation that changes state can run after a crash, a restart, or a retry.

Rule: Read the current state, compare it with the goal, and apply only the difference.

- The operation must reach the correct state for any number of runs.
- Read the current state, compare it with the goal, and apply only the difference.
- Do not rely on what the previous run intended.
- The next run must identify each stale item: a lock, a temporary file, or a partial record.
- Write to a temporary path. Then rename the file into its position.

Test: what occurs if this operation runs two times?
Test: what occurs if the previous run stopped at each possible point?
