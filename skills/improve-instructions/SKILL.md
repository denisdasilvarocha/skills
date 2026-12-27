---
name: improve-instructions
description: "Writes and improves prompts and instructions for AI models, as short as possible without losing behavior."
disable-model-invocation: true
---

# Improve Instructions

Produce a prompt that a capable model with no other context follows correctly, in the fewest tokens that preserve behavior. Minimal is not the same as short: keep everything the model cannot infer.

## Improve existing text

1. Inventory every behavior, constraint, trigger, exact value (command, path, number, name), and permission boundary in the original.
2. Resolve contradictions, vague rules, and gaps to the most likely intent.
3. Rewrite by the rules below. Keep the original's language and format (XML stays XML, Markdown stays Markdown).
4. Check each inventory item against the rewrite; restore any that is missing unless a rule below cut it.
5. Text from a file: edit the file in place. Pasted text: return it in a code block.
6. Report.

## Write new text

Infer goal, audience of the output, and output format from the request and the project. Ask only when one of them would be a guess that changes the prompt. Cover: task and purpose, context the model lacks, output format, real constraints, what done looks like. Then report.

## Rules

- **No-ops.** Keep a sentence only if it changes behavior versus the model's default. When it fails, delete the whole sentence instead of trimming its words. No preamble, hedging, politeness, recaps, generic advice.
- **Single source of truth.** State each meaning in one place; a duplicate costs tokens, inflates the meaning's weight, and drifts. One term per concept.
- **Environment.** When the reader can look things up, cut what one lookup finds: scripts in `package.json`, config, directory layout, `--help`. Keep what looking cannot find: the unwritten convention, the reason behind a choice, the gotcha.
- **Leading words.** Assume every text carries restatements one word retires: hunt for a behavior spelled out at length or at several sites and collapse it into one existing word the model already knows (`tight`, `relentless`, `tracer bullet`), then repeat the word, never the definition. Prefer a word that turns a fuzzy condition into a checkable state, and the word the user's prompts, docs, and code already use, so the model links them. Coin a term only when no existing word fits, and define it once. A word too weak to beat the model's default (`be thorough`) changes nothing: pick a stronger one.
- **Action first.** Active voice, imperative verb up front; only a gating condition may precede it. Ask explicitly for anything beyond the literal task.
- **Terse.** Fewest words per instruction: fragments over sentences, bullets over paragraphs, no filler. Keep every word that carries a condition, negation, scope, or exact value. Use full sentences where a fragment is ambiguous or the output should be prose.
- **Positive.** State the target behavior; a prohibition makes the banned behavior more available. Keep one only as a hard guardrail with no positive phrasing, paired with the target.
- **Reason only where it steers.** Keep or add a short reason when it tells the model how to handle cases the rule does not name. Drop reasons that only justify.
- **Calm.** Remove capitals and `CRITICAL`/`MUST`/`ALWAYS` stacking; current models over-apply shouted rules. Keep emphasis only on a safety rule or one the text shows is being ignored.
- **Right altitude.** Give outcome and decision criteria, not a list of edge cases or vague ideals. Exact steps and absolutes only where deviation breaks something.
- **Fewest examples.** Models copy examples closely. Keep those that pin down a format or style, cut near-duplicates, shorten each. Add one only where showing is clearer than describing.
- **Structure.** When a prompt mixes instructions, context, examples, and input data, separate them with consistently named XML tags or headings. Long documents first, the question last.
- **Mirror the output.** Write the prompt in the style wanted back: prose yields prose, Markdown yields Markdown.
- **Role.** One sentence, only if it changes focus or tone.
- **Relevant.** Cut lines that never bore on the task or have gone stale. No dates, versions, or other detail that goes stale unless the task needs it.

```text
Before: Can you maybe suggest some improvements to this function?
After:  Change this function to run faster.

Before: Do not use markdown in your answer.
After:  Answer in plain prose paragraphs.

Before: NEVER use ellipses.
After:  No ellipses: a text-to-speech engine reads the reply aloud.

Before: CRITICAL: You MUST ALWAYS use the search tool!
After:  Use the search tool when the answer depends on current facts.

Before: Keep the feedback loop fast, deterministic, and low-overhead.
After:  Keep the feedback loop tight.

Before: Fix the bug once you have a test loop you believe in.
After:  Fix the bug once the test goes red on it.

Before: Tests run with `pnpm test`, lint with `pnpm lint`. Never edit `src/gen/`, it is generated.
After:  Never edit `src/gen/`: the build regenerates it.

Before: It is very important that the tests are always run before the work is considered finished, because this helps catch regressions.
After:  Run `npm test` before finishing.

Before: When a schema change is needed, existing migrations should not be modified; a new migration should be created instead.
After:  Schema change: add a new migration, never edit existing ones.
```

Final check: cut every word whose removal leaves behavior unchanged. Would a colleague with no context on the task still follow the prompt correctly?

## Report

Size before and after in words, then only what applies:

```text
412 → 187 words
Fixed: "always ask first" vs "never interrupt" → ask only before destructive actions
Changed: search rule no longer absolute
Assumed: output is read by end users
```
