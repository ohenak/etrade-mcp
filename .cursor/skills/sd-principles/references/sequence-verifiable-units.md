# Sequence work into verifiable units

Apply when: Work has many steps, or you order commits.

Rule: End each small unit in a state that you can check before you start the next unit.

- Divide the work into small units. Each unit ends in a state that you can check.
- Do not continue until the current unit is green.
- In a series of equal edits: start from a good state, make one change, run the check.
- Run the check for each unit also when a tool makes the edits.
- Put the failing test before the fix.
- Put the removal before the reshape, and the baseline before the change.
- Each commit must be correct alone.
