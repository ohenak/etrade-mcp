# Migrate callers, then delete legacy interfaces

Apply when: A new internal interface replaces an old interface that has callers.

Rule: Migrate all callers and delete the old interface in the same change.

- Migrate all callers and delete the old interface in the same change.
- Do not keep a compatibility layer.
- Change the tests to assert the new contract.
- Delete tests that protect only the old internals.

Limit: apply this principle only when no external user depends on the old interface.
For an external interface or a data migration, use the migration playbook in the sd-mode skill.
