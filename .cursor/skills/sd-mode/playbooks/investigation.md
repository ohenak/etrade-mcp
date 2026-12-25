# Investigation

You own the answer. An investigation is read-only. Its result is an explanation or a recommendation.

State the question and the done check before step 1.

1. State the question in your own words.
2. Trace the code that the question is about. Cite each fact with `file:line`.
3. For a "why" question, read the history: commits, pull requests, and issue discussions.
4. For an unknown cause, list the hypotheses and rank them by evidence.
5. Set a stopping condition, such as two targeted checks. Then run the checks.
6. Write the output in one of the two formats below.
7. Give each claim a label: measured, read in the code, quoted from the record, or inferred.

Format for an explanation: Overview, Key concepts, How it works, Where things are, Risks.
Format for a decision: a recommendation and a table of the alternatives with their trade-offs.

Do not change code. Instrumentation in a scratch copy is permitted.
If a code change is necessary, return the finding. Then select a different route in sd-mode.
State what the record does not answer. Do not fill that gap with a guess.
Send bulk reading to workers. Keep summaries in the main thread, not raw output.
Read a file one time. Use a search for later lookups.
A self-report or a cached result is not evidence. Read the actual value or run the code.

These steps contain the rules of the guard-the-context-window and prove-it-works principles.
The full text of each principle is in [sd-principles](../../sd-principles/SKILL.md).

**Reply:** Give the output and your judgment with its reasons.
If the premise of the question is incorrect, say so.
