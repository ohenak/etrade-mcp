# Migration

You own the rollback and the proof that nothing was lost.

Use this playbook for schema, data, external interface, protocol, configuration, and dependency changes.
For an internal interface with no external user, use the [refactoring](refactoring.md) playbook.
State the goal and the done check before step 1. A done check can pass or fail.

1. Record the baseline before the change: counts, checksums, or outputs.
2. State the done check, for example zero old callers and equal record counts.
3. Divide the work into phases through [sd-usable-phases](../../sd-usable-phases/SKILL.md).
4. Keep the system usable and compatible in each phase: add the new form, move the users, remove the old form.
5. Write the rollback procedure for each phase.
6. Make each step idempotent. A step that runs two times must give the same end state.
7. Build one script for the migration and one script for the verification. Give the migration script a dry-run mode.
8. Run the scripts on a copy or in a test environment first. Compare the result with the baseline.
9. Test the rollback procedure on that copy.
10. Stop before each step that you cannot reverse. Get authorization for it.
11. After the real run, compare the result with the baseline again.
12. Remove the old form only after that comparison passes.

Examine what a dry-run mode does not do. Do not rely on its name.
A phase that has no tested rollback is an irreversible step.
Record skipped or blocked checks. Do not count them as passing evidence.
## Rules for the steps

- Step 6: each step reads the current state, compares it with the goal, and applies only the difference.
- Step 6: ask what occurs if the previous run stopped at each possible point.
- Step 6: write to a temporary path. Then rename the file into its position.
- Step 7: do the first unit manually. Then build the script and run it on that unit as proof.
- Step 7: make each script safe to run again. Build the smallest script, not a framework.
- Step 8: do not continue to the next phase until the comparison of the current phase passes.

These steps contain the rules of the make-operations-idempotent, build-the-lever, and sequence-verifiable-units principles.
The full text of each principle is in [sd-principles](../../sd-principles/SKILL.md).

**Reply:** State the phases, the comparison with the baseline, and the rollback proof.
State each step that stays irreversible and each open decision.
