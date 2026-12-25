# Guard the context window

Apply when: Context fills: large outputs, long files, repeated reads, or plans for parallel work.

Rule: Send bulk reading to workers and keep summaries in the main thread.

- Send bulk reading to workers.
- Keep summaries in the main thread, not raw output.
- Limit the files in each phase.
- Read a file one time. Use a search for later lookups.

Context overflow decreases the quality of reasoning.
