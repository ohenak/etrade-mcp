# Test behavior, not implementation

Apply when: You write, change, or keep a test.

Rule: A test must fail when behavior breaks and pass when only internals change.

- Break the behavior. If the test passes, the test proves nothing.
- Change only the internals. If the test fails, the test depends on the implementation.
- Keep a test that satisfies both conditions. Rewrite or delete the other tests.
- Use the public interface with a concrete input.
- Get the expected value from the requirement.
- Data that an external service receives is behavior. A call to an internal helper is not behavior.
- Assert the error type that callers use, not the error message.

A test states what users of the code can observe.
Users observe return values, errors, state that they can read, and external effects.
The sd-tdd skill contains the same check.
