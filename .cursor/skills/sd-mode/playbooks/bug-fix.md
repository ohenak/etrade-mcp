# Bug fix

You own the root cause and its proof.

State the goal and the done check before step 1. A done check can pass or fail.
Each changed line must follow from runtime evidence.
A change that only has a possible benefit is a hypothesis. Do not deliver it.

1. Reproduce the defect on the real product. Record the command and the observed output.
2. If the defect does not occur, make the conditions more specific or add instrumentation.
3. List the possible causes. Trace the affected code and read its recent history.
4. Eliminate causes with evidence from runs until one cause stays. Do not guess.
5. Confirm the mechanism of that cause with a run before you plan the fix.
6. Decide if the state that caused the symptom is valid.
7. Write the failing test, or the closest executable check, through [sd-tdd](../../sd-tdd/SKILL.md).
8. Make the smallest change that the evidence supports.
9. Revert each change that came from a hypothesis that the evidence disproved.
10. Run the original reproduction again. It must pass.
11. Search all the code for copies of the same faulty logic. Correct them in scope, or report them.
12. Order the commits. The failing test comes before the fix.

## Rules for the steps

- Step 5: the root cause is the first place where the code made a wrong decision. Fix that place.
- Step 6: if the state is valid, handle it where the code failed.
- Step 6: if the state must not exist, find the code that made it.
- Step 8: a guard, a retry, or an ignored error at the symptom hides the defect. It is not a fix.
- Step 10: a result of `INCONCLUSIVE`, or a check on a different interface, is not a pass. Report it.
- Step 10: unit tests show the behavior of a branch. They do not show that the defect is gone.
- Step 11: a copy of the logic does not always call the changed function. A search for callers is not sufficient.
- If two fixes with one shared premise failed, write the premise down and test it before the next fix.
- If the cause was hard to find, propose a signal that shows it immediately.

These steps contain the rules of the fix-root-causes, attack-the-premise, and prove-it-works principles.
The full text of each principle is in [sd-principles](../../sd-principles/SKILL.md).

**Reply:** State the defect, the root cause, the fix, and the verification.
Give the failing output and the passing output of the reproduction, without changes.
State the result of the search in step 11.
