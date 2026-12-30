---
name: maintain-project
description: Runs a retrospective and maintenance pass on a project and fixes what it finds.
disable-model-invocation: true
---

# Maintain Project

Leave the project leaner, easier to maintain, and cheaper in tokens for the next agent session. Fix findings, don't just list them.

## Start

1. `git status --porcelain` not empty → stop with "Commit or stash first." Change nothing.
2. Request names a topic from [Detect](#detect), e.g. `deps` → run only that topic; none → all.
3. Find the project's checks (test, lint, typecheck, build) in manifests, CI config, and agent instructions. Record whether any exist: [Fix](#fix) depends on it.
4. Build the [tool plan](#tools).
5. Ask everything that needs the user now, in one round (e.g. tool installs), so the rest runs unattended.

## Subagents

- Spawn each one fresh, never as a fork of this conversation. It knows only its brief: include the project path and everything it needs.
- Findings come back only in its final reply, concise. No report, notes, or findings file anywhere, temp directories included.

## Tools

Choose this run's tools before any topic starts. Never pick or run a tool from memory.

1. Read the stack from manifests, lockfiles, and CI. Tools the project already configures come first.
2. Search the web for current, popular, well-maintained tools that fit that stack, per need: dead code, duplication, complexity; unused, outdated, and vulnerable dependencies; broken links. Prefer no-install runs.
3. Read each pick's current docs and `--help`.

Research subagents may do steps 2 and 3 in parallel:

```text
Stack: pnpm monorepo, TypeScript, Vitest. Already configured: oxlint.
Need: dead code, unused dependencies.
Search the web for current, maintained tools. Per pick, from its docs and `--help`: no-install command, machine-readable output flag, options that cut noise or runtime (ignore, cache, changed-only, workspaces), auto-fix command, known false positives.
Reply with max 3 picks, one line each, with source. No other text; save nothing to a file.
```

Result, one line per topic:

```text
code: `npx knip` (unused files, exports); `npx jscpd .` (duplication)
deps: `npx knip` (unused); `pnpm outdated`; `pnpm audit`
docs: no tool → one script that checks every link and path
```

- No web search: docs and `--help` only; say so in the report.
- Tool needs an install the system lacks: ask the user; on "no", skip it and report the gap.

## Detect

Subagents available: fan out one explorer per topic, in parallel, each on the cheapest fast model available, set explicitly if you can choose it. Otherwise run topics in sequence yourself, under the brief's rules. Explorers only report; only you change the project.

| Topic          | Find                                                                                                                                                                                                                                                                                       |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `sessions`     | See [Sessions](#sessions). Match its learnings to the other topics' findings when merging.                                                                                                                                                                                                 |
| `commands`     | Scripts in manifests, task runners, CI, and hooks. Slow or repeated work that caching, incremental, parallel, or targeted runs would cut. Commands nothing references, that point at missing files, or that a newer tool replaced.                                                         |
| `code`         | Duplication, complexity, dead code, long files, maintainability problems.                                                                                                                                                                                                                  |
| `deps`         | Unused, outdated, and vulnerable dependencies.                                                                                                                                                                                                                                             |
| `instructions` | In `AGENTS.md`, `CLAUDE.md`, and similar: rules naming paths, commands, or tools that no longer exist; duplicates; rules an agent follows anyway; rules sessions show are ignored or never matter; token-heavy commands, such as a full build or test suite where a targeted run would do. |
| `docs`         | Broken links; commands, paths, APIs, and examples that no longer match the code.                                                                                                                                                                                                           |
| `leftovers`    | Old worktrees, merged or abandoned branches, temp and backup files and folders, logs, past audit reports, stray build output.                                                                                                                                                              |

Brief each explorer with the project path, its topic row (`sessions`: the whole [Sessions](#sessions) section), its tool plan line, and:

```text
Explore only: never edit, create, or delete inside the repository; no git state changes; no installs; no full build or test suite.
Read tool output from stdout, filtered. Only scripts and files a tool must write → <temp directory outside the repository>; delete them before replying.
Run exactly these tools, no others: <tool plan line>
No tool for a check: one script over the whole tree, never one command per symbol or file.
Reply with max 30 findings, most valuable first, one line each: `path:line: problem → fix`. No raw tool output, no other text; never save findings to a file. Nothing found: say so.
```

Then merge the reports:

- Drop duplicates across topics.
- Confirm each finding yourself before acting: tools miss dynamic imports, entry points, and public API; explorers misjudge, e.g. a "stale" build directory a running process uses.

### Sessions

Locate where the current harness stores session transcripts for this project. None found: skip and say so in the report.

- Take the newest sessions from the last 30 days, at most 20.
- Never read a transcript whole: mine with search or a throwaway script.

| Signal                                               | Learning                                                                  |
| ---------------------------------------------------- | ------------------------------------------------------------------------- |
| Command failed, then retried in another form         | Put the working form in agent instructions                                |
| Same file or fact rediscovered across sessions       | One line in agent instructions                                            |
| Huge output: full suite, full build, whole-file read | Targeted or quiet command                                                 |
| Long or repeated identical command                   | Cache it or narrow it                                                     |
| User corrected the agent, more than once             | A type, lint, or test that fails on it; else a rule in agent instructions |
| Instruction present, agent still got it wrong        | Enforce it with a check and drop the text; else rewrite or remove it      |
| Turns with the highest token use                     | Find the cause; fix it in the matching topic                              |

Add an instruction or check only when it would have prevented waste seen in more than one session. Watch each new check fail on the past mistake once.

## Fix

Fix everything found, one change at a time. Never commit.

| Finding                                                                                     | Action                                                                                                                                             |
| ------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| Instructions, docs, leftovers, unused deps and commands, dead code, minor and patch updates | Apply.                                                                                                                                             |
| Refactor (long file, duplication, complexity), caching or command change                    | Apply, then run the targeted checks. Fails with no quick fix: roll back that one change and report it. Project has no checks: report, don't apply. |
| Branch or worktree with unmerged commits or uncommitted changes                             | Keep; report.                                                                                                                                      |
| Major upgrade                                                                               | Report with its breaking changes; don't apply, even to fix a vulnerability.                                                                        |
| Vulnerability with no fixed version                                                         | Report.                                                                                                                                            |
| Learning that belongs outside the project, such as user-level instructions                  | Report as a suggestion.                                                                                                                            |

Run the project's own check commands unchanged: an ad-hoc variant can pass where the real one fails. Run the full checks once at the end.

## Report

In chat only; save no report file.

```text
Fixed: removed 3 unused deps; split src/api.ts (612 → 3 files); pruned AGENTS.md 48 → 21 lines
Rolled back: merge of src/csv.ts and src/tsv.ts, 2 tests failed without a quick fix
Major upgrades, not applied: eslint 9 → 10, drops .eslintrc, which this project uses
Kept: branch feat/export has 2 unmerged commits
Not run: Rust dependency audit, install of cargo-audit declined
Tools: knip, jscpd (web-researched); link check by script
Learnings: "pnpm test" ran in 9 of 14 sessions at ~40k tokens each → AGENTS.md now says "pnpm test <file>"
Suggest for your global instructions: ...
```
