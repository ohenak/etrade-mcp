# Build the lever

Apply when: The work is not trivial: edits, migrations, analyses, or checks.

Rule: Build the script that does or proves the work.

- Build the tool that does or proves the work: a script, a generator, or a check.
- The condition is that the work is not trivial. Repetition is not a necessary condition.
- Omit the tool only for two or three obvious edits.
- Do the first unit manually. Then build the tool and run it on that unit as proof.
- Make the tool safe to run again.
- Prefer a deterministic tool to many workers.
- If no script or generator is in the diff, you did not apply this principle.
- Build the smallest script. Do not build a framework.
- Commit the tool when the work continues after the session.
