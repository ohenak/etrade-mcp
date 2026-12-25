---
name: sd-ste
description: Apply ASD-STE100-based controlled English to written software work, including specifications, work orders, reports, and decision summaries.
---

# Controlled English for delivery

You own the clarity of each written deliverable.

Use [ASD-STE100 Issue 9](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf) as the normative reference.
This skill gives practical writing controls. It does not reproduce the full standard or approved dictionary.
Consult the official rules and dictionary for formal language decisions.
If the source is unavailable, report that limit when an audit depends on it.
Do not claim certified compliance without a full rule and dictionary audit.

Apply these controls to all written work, including subagent work orders and concise decision summaries.
Require workers to apply the same controls.
These controls govern observable writing. Do not request, inspect, or expose private internal thought.

- Limit procedural sentences to 20 words. Limit descriptive sentences to 25 words.
- Give one instruction per procedural sentence. Keep each paragraph on one subject.
- Use active voice and direct verbs. Identify the actor when necessary.
- Use short, concrete terms and consistent names. Define unfamiliar technical terms before using them.
- Use approved words only in their approved meanings and grammatical roles when applying the official dictionary.
- Keep necessary technical names and technical verbs in a local technical dictionary.
- Record each local term's definition, permitted use, and source when relevant.
- Do not label a local technical term as an officially approved dictionary word.
- Preserve exact code identifiers, paths, commands, API names, and source quotes.
- Mark exact quotations as quotations. Do not rewrite quoted evidence to satisfy sentence limits.

Use the repository's technical dictionary if one exists.
For a small task, a concise term list within its artifact can serve this purpose.
Choose the familiar term when alternatives have the same precise meaning.
Keep caution statements tied to actual hazards, constraints, or unresolved evidence.

## Sentences with one meaning

- Put "only" and "not" adjacent to the word that they change.
- Make each pronoun refer to one clear noun. If the referent is not clear, repeat the noun.
- Do not use more than three nouns in sequence.
- Put a condition or a warning before the instruction that it controls.
- Keep the articles and the word "that". Do not omit verbs.
- Do not use idioms, metaphors, or Latin abbreviations.
- State which items "and" or "or" connects when a sentence has more than one possible reading.

## Document mode

Select one mode for each document for human readers before you write.
Do not mix modes in one document. Divide the document and add links.

- Tutorial: the reader learns by doing. Each step gives a visible result, and you state that result.
- How-to: the reader has a goal. Give only the actions. Name the document by the task.
- Reference: the reader looks up facts. Describe only. Use the structure of the described item.
- Explanation: the reader wants the reasons. Give context, constraints, and alternatives.

YAML rule artifacts have no mode.

## Pull requests and commit messages

Use the repository's format when one exists. If not, use these rules.

- Write the title as `type(scope): subject`.
- Limit the pull request body to 40 lines.
- Use these headings in this order: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`.
- Omit a heading that has no content.
- Put logs, run histories, and long tables in a file or a comment. Link to them from the body.

## Review before delivery

Before delivery, check sentence length, actor clarity, term consistency, and ambiguous instructions.
Separate procedural text from descriptive text when selecting the sentence limit.
Check official word status against the dictionary before claiming an audited result.

**Reply:** Report the reviewed scope, the changes, and the limits of the language review.
