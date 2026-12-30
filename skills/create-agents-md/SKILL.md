---
name: create-agents-md
description: Writes or tidies a repository's root AGENTS.md, keeping only what an agent would otherwise get wrong.
disable-model-invocation: true
---

# Create AGENTS.md

Write the repository-root `AGENTS.md`. Root only; no nested files, no agent-specific variants such as `CLAUDE.md`.

**Line test:** keep a line only if an agent working without it would miss it or get it wrong. Every rule costs work on each task, so a true but useless line does harm.

```text
Keep: Never edit `src/gen/`; change `schema.graphql`, run `vp run codegen`.
Cut:  Use 2-space indentation.    (formatter does it)
Cut:  `src/components/`: components    (name says it)
Cut:  Write clean, tested code.    (generic)
```

## Gather

Use only facts you find; never fill gaps with defaults. Don't ask the user for rules; look them up.

- **Commands**: manifest scripts, task runner, CI. Find how to run one test file, the full check CI requires, and setup traps.
- **Companion changes**: files changed together in `git log --stat -30`, contributing docs: changelog, changeset, docs.
- **Practices** that differ from the language or framework default and no tool enforces.
- **Generated or protected files**, and what to edit instead.
- **Docs** to read before touching an area.
- **Past agent mistakes**: user corrections and repeated failed commands in this project's agent session logs, if readable; `git log -i --grep='revert\|fix' -30`; PR review comments; existing agent rules. Add a rule for a mistake that recurs or that the user corrected.

Run each test, lint, and type-check command once before listing it. Never run ones that deploy, publish, or rewrite files. Fix or omit a broken command.

## Write

- Under the title: 2-3 sentences on what the project is; exempt from the line test.
- `## Code Map`: max 20 lines; key paths an agent would otherwise search for, no self-explanatory names.
- Everything else: max 60 lines. Over the limit: drop the lines that cost least to miss.
- Concise, terse prose throughout; fragments are fine. Omit empty sections. No commit or PR style.

```markdown
# AGENTS.md

CLI that syncs invoices from Stripe to a local SQLite file. Used by accountants, runs offline after sync.

## Code Map

- `src/kernel/`: step loop and plugin contract, not OS code
- `src/sync/cursor.ts`: resume point for interrupted syncs

## Commands

- One test file: `vp test run tests/auth.test.ts`
- Before finishing: `vp check && vp test`

## Every change

- User-visible: add `.changeset/<name>.md` with `'pkg': patch` and one sentence

## Rules

- Never edit `src/gen/`; change `schema.graphql`, run `vp run codegen`
- Read `FORMAT.md` before changing the wire format
```

## Update

Edit an existing `AGENTS.md` in place: fix stale facts, add what is missing, and cut every line that fails the line test, hand-written ones included, without asking.

## Report

List the cut lines, and rules a linter or hook could enforce instead. Don't configure either.
