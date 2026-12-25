# Explain the number

Apply when: You are about to measure, or you are about to trust or report a measured number.

Rule: Name what limits the number, and exclude other causes with evidence.

- Write the decision before the run. Name the result that changes the decision.
- Name the noise level. Stop when the variation between runs is larger than the effect.
- Name the resource or code path that limits the number.
- Use a profile or counters from a run. A guess from the code is not a limit.
- List what else the number can measure: errors, cached work, code that did not run, or noise.
- Exclude each of these with evidence.
- Keep the run count, the variation, and the limit with the number.
