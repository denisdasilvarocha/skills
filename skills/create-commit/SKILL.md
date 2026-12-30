---
name: create-commit
description: Use before the first `git commit` or `git push`.
---

# Create Commit

Commit every change (staged, unstaged, untracked) as small, focused commits, then push. Don't ask to approve the plan.

Preparing or updating a pull request: commit only the changes that belong to it, name the rest in the report, and skip [Push](#push). The PR workflow decides when and how to push.

## Group

- Inspect `git status --porcelain` and `git diff HEAD`.
- One logical change per commit: a fix, a feature, a refactor, docs, deps. Split unrelated hunks of one file into separate commits.
- Order commits so dependencies land first: `refactor` the helper before the `feat` that uses it.
- Skip likely secrets (`.env*`, `*.pem`, keys, credentials, tokens in diffs): leave uncommitted, name them in the report.

Stage whole files with `git add <path>`. Stage hunks non-interactively: write the file's diff to a patch, delete the hunks meant for later commits, apply to the index:

```bash
git diff -- src/auth.ts > "${TMPDIR:-/tmp}/auth.patch"
git apply --cached --recount "${TMPDIR:-/tmp}/auth.patch"
git diff --cached -- src/auth.ts
```

## Message

Conventional Commits 1.0.0:

```text
<type>[(scope)][!]: <description>

[body]

[footers]
```

```text
feat(lang): add Polish language
docs: correct spelling of CHANGELOG
feat(api)!: send an email when a product ships
```

```text
fix: prevent racing of requests

Introduce a request id and dismiss responses other than the latest.

Remove timeouts that mitigated the race; they are obsolete now.

Reviewed-by: Z
Refs: #123
```

```text
feat!: drop support for Node 6

BREAKING CHANGE: use JavaScript features not available in Node 6.
```

```text
revert: restore legacy login flow

Refs: 676104e, a215868
```

- Type: required noun, then optional `(scope)`, optional `!`, then `: `.
- `feat`: new feature (SemVer MINOR). `fix`: bug fix (PATCH). Others allowed: `build`, `chore`, `ci`, `docs`, `perf`, `refactor`, `revert`, `style`, `test`.
- Scope: noun for a codebase section, in parentheses: `fix(parser):`. Reuse scopes from `git log`.
- Description: directly after `: `; short summary, imperative, lowercase, no trailing period.
- Body: optional, only to explain why; starts one blank line after the description; free-form paragraphs.
- Footers: optional, one blank line after the body; `Token: value` or `Token #value`; token uses `-` for spaces (`Acked-by`); value may span lines until the next token.
- Breaking change (any type, SemVer MAJOR): `!` right before `:`, and/or footer `BREAKING CHANGE: <description>` (uppercase; `BREAKING-CHANGE` is equivalent). With only `!`, the description states the break.
- Pass body and footers as extra paragraphs: `git commit -m "<subject>" -m "<body>" -m "<footers>"`.

## Hooks

Hook fails: fix the cause, re-stage, commit again. Never `--no-verify`. Same hook fails twice → stop and report.

## Push

After the last commit, on any branch including `main`:

- `git push`; no upstream → `git push -u origin <branch>`.
- Rejected as non-fast-forward → `git pull --rebase`, push again.
- Rebase conflict → `git rebase --abort`, stop, report; commits stay local.

## Report

List the new commits (`git log --oneline <start>..HEAD`), skipped files, and push result.
