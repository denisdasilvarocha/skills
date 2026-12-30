---
name: create-skill
description: Use before creating, editing, or reviewing a SKILL.md or skill description.
---

# Create Skill

Outcome: a skill that loads at the right moment, changes what the agent does, and costs the fewest tokens that keep its behavior.

Scale the effort: a small edit needs the edit and [Validate](#validate), a new or rewritten skill all sections. Ask only when missing information matters and can't be inferred.

## Principles

- **Concise.** Keep a sentence only if removing it would change the agent's decisions or output. Say each thing once, as a terse imperative. Omit what a capable agent already knows: generic advice, standard tool usage, speculative edge cases. Never cut constraints, triggers, exact commands, paths, or authorization boundaries.
- **Examples where they earn it.** Show a format, a command, an output, or a rule that reads two ways, once each. Agents copy examples closely, so keep them correct and representative.
- **In scope.** Support the requested task: no product swaps, unrelated configuration, or implied permission for external actions. Don't turn an example, past failure, or personal preference into a universal rule.
- **As specific as the risk.** Open-ended work: outcome and decision criteria, approach left to the agent. Exact steps and absolute wording only where deviation breaks correctness, safety, or a fragile workflow. Workflows that retry or change external systems need a stopping condition.
- **Checks over prose.** What a script, test, or permission can enforce goes there, not into a sentence the agent can skip. Prose is for judgment.
- **Self-contained.** Reference another skill or tool only when the workflow requires it and it exists in the target environment.

```text
Before: It is important to always make sure that you run the test suite before you consider the task to be finished, since this helps catch regressions.
After:  Run `npm test` before finishing.

Open-ended: Write a summary a new teammate can act on.
Fragile:    Run `scripts/migrate.py --dry-run` first; apply only if it exits 0.
Stopping:   Retry a failed deploy at most 2 times, then stop and report the error.
```

## Name

Lowercase letters, digits, hyphens; under 64 characters; folder name = skill name. Short, and says the action or the tool it covers: `interview`, not `create-interview`.

```text
Good: rotate-pdf, gh-address-comments, deploy-aws
Bad:  PDF_Tools, my-helpful-skill-for-documents, misc
```

## Description

The only part visible before loading. One sentence, at most 160 characters, no quotes, no `: ` inside (it breaks unquoted YAML):

1. `Use before <the agent's first concrete action>`: a command, file edit, or access it is about to make. This also triggers mid-task, when the user never names the topic.
2. Optional `(<keywords>)` when tasks don't name the tool, e.g. `run the tests` → `vp`.
3. Optional boundary for likely misrouting: `Not for ...`.

Skip what the skill does; the name and body cover it. Name only actions where the body helps: a trigger that fires on routine work gets ignored.

```yaml
# Good
description: Use before reading, creating, or editing a PDF file (text extraction, forms, merging).

# Poor
description: Extracts text from PDFs. Use when working with PDF documents.
```

Keep automatic loading, and an existing skill's policy, unless the user asks for explicit-only:

```yaml
description: Upgrades a project's PDF templates to the current brand.
disable-model-invocation: true
```

- Its description is for the user only: what it does, no trigger.
- Sensitive operations are no reason for explicit-only. Ask right before the mutation: `Ask for approval before running gh release create.`

## Files

```text
skill-name/
|-- SKILL.md      Shared purpose, workflow, constraints, routing
|-- scripts/      Logic otherwise rewritten each time, or that must be deterministic
|-- references/   Detail only some tasks need: one mode, schema, or format each
`-- assets/       Files used in the output: templates, images, fonts
```

- Location: the user's choice, else the target agent's standard skills directory.
- Create only what the workflow needs: no placeholders, changelog, or README unless packaging requires it. Before removing a file, check what uses it.
- Link each reference where it is needed and say when to read it: `For tracked changes, read [references/redlining.md](references/redlining.md).` Read on almost every load → move it into `SKILL.md`.
- Say that `scripts/` is in the skill's directory, not the working directory, and show each script's invocation.

New skill, never over an existing one (`scripts/` here and below is in this skill's directory):

```bash
python3 scripts/init_skill.py <skill-name> --path <skills-directory> [--resources scripts,references,assets]
```

## Body

Write for an agent that opens it cold, mid-task: the outcome first, then non-obvious context, workflow, and real constraints. End with what to report when the result isn't obvious, including what was not done or not verified. Prescribe no structure or steps the task doesn't need.

Editing: keep optional frontmatter such as `metadata`. Condensing: list the skill's behaviors first, then confirm each survives.

## Validate

```bash
python3 scripts/quick_validate.py <path/to/skill-folder>...
```

It checks frontmatter, naming, links, and leftover TODOs. Then reread every line, references included, and cut what changes nothing.

## Prove

A new or rewritten skill that was never run is a draft. Skip this for small edits.

1. Pick 1-2 realistic requests, worded as a user would, and one near-miss that should not load it.
2. Run each in a fresh agent and a temporary workspace, with the skill and without it (or with the old version). No subagents → follow the skill yourself once, and report that nobody independent ran it.
3. Stub every command that reaches outside (publish, deploy, push, mail), and confirm that the stub is what runs before the trial starts: wrappers such as `npm run` can still find the real one.
4. Give only the request, the skill, and the files it needs. Don't say that it is a test, what changed, or what you expect.
5. Judge the files and the transcript, not the agent's own summary. Same result without a section → cut it. Wrong result → fix that line instead of adding rules around it.
6. Skill ships a check → watch it fail once on a real mistake.

Ask first if a run needs extra access, touches production, or costs substantial time or money.

## Report

```text
ready | draft: <what was not run or failed>
Changed: skills/rotate-pdf/SKILL.md, 640 → 410 words
Proven: "merge these scans" with and without the skill; near-miss "summarize this PDF" did not load it
Open: encrypted files not tried
```
