# Fix root causes

Apply when: You debug.

Rule: Fix the first place where the system did the wrong thing.

- Reproduce the defect first.
- Ask "why" until the answer is a wrong decision in the code.
- If you cannot continue, add instrumentation and read the actual state.
- Ask if the state that caused the symptom is valid.
- If the state is valid, handle it where the code failed.
- If the state must not exist, find what made it. A guard at the symptom hides the defect.
- Guards, retries, ignored errors, and limited values frequently hide a defect.
- Find each place that has the same fault.
- If the cause was hard to find, propose a signal that shows it immediately.

The root cause is the first place where the system did a wrong thing.
A state that is valid but has no handler is also a root cause.
