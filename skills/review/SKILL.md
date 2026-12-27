---
name: review
description: Reviews code changes, fixes bugs, simplifies, and reports.
argument-hint: "[PR #10 | branch | commit | path] [report-only]"
disable-model-invocation: true
---

# Review

Fix what is wrong, simplify, verify, report. Report without editing when the request says `report-only` or wants only findings, or when the target isn't checked out; don't switch branches to fix it.

## Target

Pick without asking; first match wins:

1. The request names a PR, branch, or commit: that.
2. `git status --porcelain` shows changes: those local changes only.
3. Otherwise: the current branch against the default branch.

A path narrows the target to that path. Empty diff → say so and stop.

```bash
# Local changes
git diff HEAD
git ls-files --others --exclude-standard    # untracked files, missing from git diff

# Branch
git diff --merge-base origin/main

# PR #10 into main, on GitHub
git fetch origin main && git fetch origin pull/10/head
git diff origin/main...FETCH_HEAD
```

- PR: take its target branch, title, and description from the hosting service.
- Run the diff with `--stat` first, then with `-- . ':!*.lock' ':!*-lock.json' ':!*-lock.yaml'`. Skip generated, vendored, and snapshot files.
- Large diff: one feature at a time, loading its part when you reach it.
- Read past the diff only to answer a question: a caller, the enclosing function, an existing util.
- State the goal of the change in one sentence. It is the yardstick for every line.

## Baseline

Before editing, run the repository's tests, type check, lint, and format check, scoped to the change where supported. Failures the change didn't cause go in the report. Leave lint, format, and type errors to these tools; don't hunt for them by reading. Target not checked out → use its CI results instead.

## Find

A bug needs a concrete trigger: input or state → wrong result.

- **New logic:** per hunk and its enclosing function, which input, state, or timing makes it wrong? Boundaries, null, missing `await`, swallowed error, race, half-done update.
- **Security:** does untrusted input reach a query, shell, path, HTML, or URL? Is each new entry point authorized? Secrets in code or logs?
- **Regressions:** what did each removed or changed line guarantee, and who relied on it? Search the callers of every changed signature, return value, error, and default.
- **Cause:** a fix that patches one call site or hardcodes the reported value misses the general case.
- **Performance:** only where input size or call frequency makes it matter: a query per item, repeated work in a loop, independent awaits in sequence, unbounded growth.
- **Tests:** break the changed line. No test fails → missing or weak test.
- **Maintainability:** one rule in two places, misleading names, unrelated jobs in one function, local conventions broken. Neighboring code and repository rules beat your preference.

## Verify

Before editing, try to refute each finding: read the code that would prevent it, or run the trigger.

| Verdict   | Means                                       | Do                                            |
| --------- | ------------------------------------------- | --------------------------------------------- |
| Confirmed | Trigger → wrong result, nothing prevents it | Fix                                           |
| Plausible | Real mechanism, unproven trigger            | List as not fixed, with what would confirm it |
| Refuted   | Handled elsewhere, or intended by the goal  | Drop                                          |

Then reread the diff once, only for what the list misses.

## Simplify

Ablate: delete each piece the diff adds. What concretely breaks? Nothing → cut it.

| Piece                                 | Try                                                            | Keep if                                       |
| ------------------------------------- | -------------------------------------------------------------- | --------------------------------------------- |
| Helper, wrapper, layer, file          | Inline or merge into its consumer                              | 2+ consumers, or it hides real complexity     |
| Parameter, option, config, generic    | Hardcode the one used value                                    | A caller varies it today                      |
| Guard, fallback, try/catch            | Delete                                                         | A real input, failure, or attacker reaches it |
| State, flag, cache                    | Derive from existing data                                      | Deriving is wrong or measurably slow          |
| Hand-written type or util, dependency | Use what the repository, language, or a current dependency has | No equivalent handles the edge cases          |
| Test                                  | Delete                                                         | It alone protects a behavior                  |
| Comment                               | Delete                                                         | It says why, not what                         |
| Line unrelated to the goal            | Revert                                                         | Never                                         |

No check covers a piece → trace its callers, or keep it.

Then simplify what stays, same behavior: early returns over nesting, one path over two near-identical ones, plain expressions over clever ones. Aim for the fewest concepts to hold, not the fewest lines.

## Fix

1. Bugs: failing test, then fix.
2. Everything else in small batches, checks after each.
3. Reread your own edits once, run all checks, stop.

- Undo a failed edit by reversing that edit. Never `git restore`, `checkout`, `stash`, or `reset`: the work under review may be uncommitted.
- A fix that fails twice: undo it and report.
- Apart from bug fixes, behavior and public APIs stay the same. Unclear intent → report, don't guess.
- Edit only code in the diff and what a fix or cut requires. Report the rest.
- Never pass a check by suppressing it or weakening a test.
- Commit, push, or comment on the PR only when asked.

## Report

Exactly this layout. Worst first; cells under 12 words. Omit empty sections.

```md
## 🔍 Review: local changes · 4 files

> 10% off orders of 10+ units, plus a receipt

🔴 1 bug · 🟠 1 performance · 🟡 1 test · ✂️ 1 simplified · ⚠️ 1 not fixed

### Fixed

|     | Where                 | Problem                         | Fix                    |
| --- | --------------------- | ------------------------------- | ---------------------- |
| 🔴  | `src/auth.ts:42`      | Token expiring now still passes | `<` → `<=`, test added |
| 🟠  | `src/orders.ts:18`    | One query per order             | One `IN` query         |
| 🟡  | `test/auth.test.ts:7` | Passes with any expiry          | Asserts the boundary   |

### Simplified

|     | Where           | Cut              | Why                 |
| --- | --------------- | ---------------- | ------------------- |
| ✂️  | `src/cli.ts:12` | `parseOptions()` | One caller, inlined |

### Not fixed

|     | Where         | Problem                        | Why not          |
| --- | ------------- | ------------------------------ | ---------------- |
| ⚠️  | `src/db.ts:9` | Connection stays open on error | Outside the diff |

### Checks

| Tests | Types | Lint                     | Format         | Diff             |
| ----- | ----- | ------------------------ | -------------- | ---------------- |
| ✅ 42 | ✅    | ❌ 1, was failing before | ➖ none set up | +142 -8 → +61 -8 |
```

- 🟡 covers tests and maintainability.
- Report-only: `Found` replaces `Fixed` and `Simplified`, with a `Suggested fix` column.
- Nothing found: title `## ✅ Review: ...`, goal, `Nothing to fix.`, checks.
