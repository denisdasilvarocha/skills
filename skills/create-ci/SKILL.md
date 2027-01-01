---
name: create-ci
description: Use before creating, editing, reviewing, or speeding up CI or a GitHub Actions workflow or action. Not for fixing code that fails a check.
---

# Create CI

Outcome: GitHub Actions CI that runs the project's real checks, gives fast feedback, bills few minutes, and never lets a broken PR merge.

- Repo docs and existing conventions override the defaults here.
- Repo uses another CI system → ask before adding GitHub Actions.
- Ask before changing anything outside the working tree: repository settings, secrets, deleted caches, triggered runs.

## 1. Inspect

- Check commands, package manager, runtime version, and lockfile, from the manifests, task runner, and docs. Run each check command locally once; CI only calls commands that exist.
- Existing `.github/workflows/`, `.github/actions/`, and `.github/dependabot.yml`.
- Default branch, and public or private: standard runners are free on public repos, so there optimize only for time.
- Required checks, since they name jobs:

```bash
gh api 'repos/{owner}/{repo}/rules/branches/<default-branch>' --jq '.[] | select(.type == "required_status_checks") | .parameters.required_status_checks[].context'
gh api 'repos/{owner}/{repo}/branches/<default-branch>/protection/required_status_checks' --jq '.contexts[]'
```

Not readable → say so in the report; don't assume there are none.

## 2. Create or Improve

**Create:** start from [assets/ci.yml](assets/ci.yml), a Node example. Replace its commands, runtime, and default branch with the project's own, then cut what the project doesn't need:

- Tests take under about 5 minutes → no `test` job; run them in `check`.
- Few docs-only PRs → no `changes` job. It costs a billed minute and delays every other job.
- Only one job left → no `gate`; require that job.
- No merge queue → no `merge_group`.

Project declares a range of runtime versions (`requires-python`, `engines`) → test at least the oldest and the newest it supports. Quick tests: both in one job.

**Improve:** measure before editing, and fix the largest cost first.

```bash
gh run list --workflow <file> --limit 20 --json databaseId,event,conclusion,startedAt,updatedAt --jq '.[] | "\((.updatedAt|fromdate) - (.startedAt|fromdate))s\t\(.event)\t\(.conclusion)\t\(.databaseId)"'
# Slowest steps of one run
gh run view <id> --json jobs --jq '[.jobs[] | .name as $job | .steps[] | select(.conclusion != "skipped") | {job: $job, name, s: ((.completedAt|fromdate) - (.startedAt|fromdate))}] | sort_by(-.s)[:5][] | "\(.s)s\t\(.job)\t\(.name)"'
# Billed minutes of one run
gh run view <id> --json jobs --jq '[.jobs[] | select(.conclusion != "skipped") | ((.completedAt|fromdate) - (.startedAt|fromdate)) / 60 | ceil] | add'
```

- No run history → judge from the files and call every saving an estimate.
- Keep every check, and every OS and version in the matrix. Running fewer of them on PRs is a trade-off: propose it, don't apply it.
- Keep the names of required checks. A renamed or removed one blocks every PR until the settings change: keep the old name, or give the user the exact settings change.

## 3. Rules

**Runs**

- `pull_request` for PRs, `push` only for the default branch. Both on PR branches test each commit twice.
- Cancel outdated PR runs, never runs on the default branch or deploys. Use the `concurrency` block from the template.
- `timeout-minutes` on every job, about twice its normal duration. The default is 6 hours.
- A workflow skipped by `paths`, `branches`, or `[skip ci]` leaves its required check pending and blocks the merge. A job skipped by `if:` passes. So use `paths` only on workflows that aren't required, and `if:` on jobs otherwise.

**Jobs**

- Each job bills at least one full minute and repeats the setup. Split only when the work takes much longer than the setup, needs another OS, permissions, or secrets, or can often be skipped.
- Several jobs → one `gate` job as the only required check, as in the template: `if: always()`, every job in `needs`, fails on `failure` and `cancelled`. Without `always()` a failed job skips the gate, and a skipped check passes.
- No `continue-on-error` on a job the gate covers: it reports success.
- Pin the runner version, e.g. `ubuntu-24.04`; `ubuntu-latest` moves. `ubuntu-slim` (1 core, 15-minute limit, no Docker-in-Docker) for gates, labels, and change detection.
- `retention-days` on every artifact upload; the default is 90.
- Setup repeated in several jobs → a composite action in `.github/actions/<name>/action.yml`. It adds no billed job; a reusable workflow does.

**Safety**

- `permissions: {}` at the top, then only what each job uses. `persist-credentials: false` on checkout unless a later step uses Git credentials.
- Untrusted text (PR titles, branch names, comments) reaches `run:` only through `env:`.
- Never check out or run PR code under `pull_request_target` or `workflow_run`.

**Action versions**

Look up each one; remembered versions are outdated, and some actions have no major tag (`astral-sh/setup-uv`):

```bash
gh api repos/<owner>/<action>/releases/latest --jq .tag_name
gh api repos/<owner>/<action>/commits/<tag> --jq .sha
```

- `.github/workflows/actions.lock` exists → keep tags, and run `gh actions-lock` after changing any `uses:` line.
- No lockfile → pin to the full SHA with the tag as a comment: `uses: actions/checkout@<sha> # v7.0.1`. Mention `gh extension install github/gh-actions-lock` as an option; it also locks the actions those actions use.
- Calls to reusable workflows in other repos → always a full SHA.
- Nothing updates the actions → add `github-actions` to Dependabot, weekly, with one group for all, so that an update costs one CI run.

## 4. References

| Task                                                            | Read                                                     |
| --------------------------------------------------------------- | -------------------------------------------------------- |
| Cache dependencies, build output, or Docker layers; artifacts   | [references/caching.md](references/caching.md)           |
| Parallel steps, shards, matrix, monorepo, merge queue           | [references/parallelism.md](references/parallelism.md)   |
| Costs, arm64, macOS, Windows, larger or self-hosted runners     | [references/runners.md](references/runners.md)           |
| Deploy, publish a package or image, cloud credentials           | [references/deploy.md](references/deploy.md)             |

## 5. Verify

```bash
actionlint
uvx zizmor .github/workflows
```

`actionlint` up to 1.7.12 wrongly rejects `parallel`, `background`, `wait`, `cancel`, `cache-mode`, `queue: max`, and the `ubuntu-26.04` labels. Fix every other finding, or say why it stays. A linter that isn't installed → say it didn't run.

Linters don't prove that CI works. Only a real run does; no run yet → say so.

## Report

```text
Changed: .github/workflows/ci.yml, 5 jobs → 2
Before → after: 7 → 3 billed minutes per PR push (estimate, no run yet)
Checked: actionlint and zizmor clean; lint, test, build pass locally
You need to: require `ci-gate` in branch protection instead of `lint` and `test`
Proposed, not done: run macOS only on `main`, saves about 40 billed minutes a day
```
