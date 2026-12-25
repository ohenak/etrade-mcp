# Refactoring

You own the behavior contract. The structure changes. The behavior does not change.

State the goal and the done check before step 1. A done check can pass or fail.
If you find a defect or an absent feature, record it. Do not mix it into this change.
Deliver the structure change first, against the pinned contract.

1. Pin the behavior before you move structure. Use a characterization test, a snapshot, or an equivalence script.
2. Run the pin on the current code. It must pass.
3. Break the behavior temporarily. The pin must fail. Then restore the code.
4. State the target structure: the modules, the types, and the call paths.
5. Delete first: dead code, wrappers with one caller, and redundant validators.
6. Move in small steps. Run the pin after each step.
7. For an internal interface, migrate all callers and delete the old interface in the same change.
8. Examine each rename in strings, documents, and configuration. A symbol search does not find these.
9. Prove equal behavior on the real product. Compare the old outputs with the new outputs.
10. Make sure that the reader load decreased. If it did not, revert the change.
11. Order the commits: the removal, then the reshape, then the cleanup.

## Rules for the steps

- Step 1: a type check and a lint are not a pin.
- Step 1: commit the pin in the repository before the structure change. A later reader must be able to run it.
- Step 1: put error paths, empty inputs, and unusual input types in the pin.
- Step 4: put repeated rules in one data structure, such as a table, and not in scattered conditions.
- Step 4: the reshape must delete branches or invalid states. It must not only add a layer.
- Step 4: keep simple code when its shape is clear, local, and stable.
- Step 5: add no validator, parser, or guard that the old code did not have.
- Step 6: keep the sequence of evaluation. Errors must occur at the same point as before.
- Step 7 applies only when no external user depends on the old interface.
- Step 7: if an external user depends on it, use the [migration](migration.md) playbook.
- Step 9: use many generated inputs for the comparison. Compare the exceptions also.
- Step 10: a reader must find where a value comes from, and what can change it, in 30 seconds.
- Step 10: do not add a wrapper that has one caller, or a layer that only forwards.

These steps contain the rules of the model-the-domain, subtract-before-you-add, and minimize-reader-load principles.
The full text of each principle is in [sd-principles](../../sd-principles/SKILL.md).

**Reply:** State the changed structure, the pin, the equivalence proof, and the reverted changes.
State that the change adds no new behavior.
