# Fast, cheap GitHub Actions CI

Guidelines for CI that gives quick feedback and bills few minutes. Prices, limits and action versions were checked on 2027-01-01; [Sources](#sources) lists where each comes from.

## Start here

Five changes give most workflows the biggest improvement. Apply them in this order:

1. [Cancel outdated PR runs](#cancel-outdated-runs).
2. [Run each commit once](#run-each-commit-once), not on both `push` and `pull_request`.
3. [Set `timeout-minutes`](#set-a-timeout-on-every-job) on every job. The default is 6 hours.
4. [Cache dependencies](#cache-dependencies) with the setup action's built-in cache.
5. [Merge tiny jobs](#merge-tiny-jobs). Each job is billed as at least one full minute.

Starting from nothing? Copy the [reference workflow](#reference-workflow).

## Reference workflow

A Node project with cheap change detection, one job for quick checks, sharded tests, and a single required check.

```yaml
name: CI

on:
  pull_request:
  push:
    branches: [main]
  merge_group:

permissions: {}

concurrency:
  group: ${{ github.workflow }}-${{ github.event.pull_request.number || github.sha }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}

jobs:
  changes:
    runs-on: ubuntu-slim
    timeout-minutes: 5
    permissions:
      pull-requests: read
    outputs:
      code: ${{ github.event_name != 'pull_request' || steps.filter.outputs.code == 'true' }}
    steps:
      - uses: dorny/paths-filter@v4
        if: github.event_name == 'pull_request'
        id: filter
        with:
          predicate-quantifier: some-with-excludes
          filters: |
            code:
              - '**'
              - '!docs/**'
              - '!**/*.md'

  check:
    needs: changes
    if: needs.changes.outputs.code == 'true'
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v7
        with:
          persist-credentials: false
      - uses: actions/setup-node@v7
        with:
          node-version: 24
          cache: npm
      - run: npm ci
      - run: npm run lint
      - run: npm run typecheck
      - run: npm run build

  test:
    needs: changes
    if: needs.changes.outputs.code == 'true'
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    permissions:
      contents: read
    strategy:
      matrix:
        shard: [1, 2]
    steps:
      - uses: actions/checkout@v7
        with:
          persist-credentials: false
      - uses: actions/setup-node@v7
        with:
          node-version: 24
          cache: npm
      - run: npm ci
      - run: npx vitest run --shard=${{ matrix.shard }}/${{ strategy.job-total }}

  gate:
    name: ci-gate
    if: always()
    needs: [changes, check, test]
    runs-on: ubuntu-slim
    timeout-minutes: 5
    steps:
      - if: contains(needs.*.result, 'failure') || contains(needs.*.result, 'cancelled')
        run: exit 1
```

Adjust it to your project:

- **Small test suite:** delete the `test` job and run the tests in `check`.
- **Few docs-only PRs:** delete the `changes` job. It costs a billed minute and delays every other job.
- **Branch protection:** require only `ci-gate`.

## Know what you pay for

Standard runners are free on public repositories, so optimize those for speed. On private repositories you pay per minute:

| Runner | Label | Price per minute | Compared with Linux x64 |
| --- | --- | --- | --- |
| Linux, 1 core | `ubuntu-slim` | $0.002 | 0.33x |
| Linux arm64, 2 cores | `ubuntu-24.04-arm` | $0.005 | 0.83x |
| Linux x64, 2 cores | `ubuntu-24.04` | $0.006 | 1x |
| Windows, 2 cores | `windows-2025` | $0.010 | 1.67x |
| macOS, 3 or 4 cores | `macos-26` | $0.062 | 10.3x |

- **Jobs round up.** A 10-second job is billed as one minute.
- **Plans include dollars, not minutes.** Each month, Free includes $12, Pro and Team $18, and Enterprise Cloud $300. $12 buys 2,000 minutes on Linux x64.
- **Storage has its own allowance.** Artifacts cost $0.25 per GB-month beyond the plan's allowance. Caches are free up to 10 GB per repository.
- **Self-hosted runners have no GitHub charge.** GitHub announced a $0.002 per minute fee for 2026, then postponed it without a new date.

Set a budget for Actions in the billing settings and enable the option that stops usage at the limit. Without that option, a budget only sends alerts.

## Measure first

Find the slow part before you change anything. Replace `RUN_ID` with an ID from the first command.

Recent runs with their duration:

```bash
gh run list --workflow ci.yml --limit 20 \
  --json databaseId,event,conclusion,startedAt,updatedAt \
  --jq '.[] | "\((.updatedAt|fromdate) - (.startedAt|fromdate))s\t\(.event)\t\(.conclusion)\t\(.databaseId)"'
```

The five slowest steps in a run:

```bash
gh run view RUN_ID --json jobs --jq '[.jobs[] | .name as $job | .steps[] | select(.conclusion != "skipped") | {job: $job, name, s: ((.completedAt|fromdate) - (.startedAt|fromdate))}] | sort_by(-.s)[:5][] | "\(.s)s\t\(.job)\t\(.name)"'
```

Estimated billed minutes for a run, with each job rounded up:

```bash
gh run view RUN_ID --json jobs --jq '[.jobs[] | select(.conclusion != "skipped") | ((.completedAt|fromdate) - (.startedAt|fromdate)) / 60 | ceil] | add'
```

For trends, open **Insights** in the repository or organization. **Actions Usage Metrics** shows minutes per workflow, and **Actions Performance Metrics** shows run times, queue times and failure rates.

## Skip work you don't need

### Run each commit once

`on: [push, pull_request]` tests every PR commit twice. Use `pull_request` for PRs and `push` only for `main`:

```yaml
on:
  pull_request:
  push:
    branches: [main]
```

### Cancel outdated runs

A new push makes the previous PR run useless. Cancel it, but let every commit on `main` finish:

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.event.pull_request.number || github.sha }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
```

Never cancel a deploy halfway. Queue deploys instead:

```yaml
concurrency:
  group: deploy-production
  queue: max
```

Without `queue: max`, only one run can wait, and a newer run replaces it. That default is fine if only the latest version has to ship.

### Skip jobs, not required workflows

How you skip decides whether the PR can merge:

| What is skipped | Required check shows | PR can merge |
| --- | --- | --- |
| Workflow, by `paths`, `branches` or `[skip ci]` | Pending | No |
| Job, by `if:` | Success | Yes |

- **Required checks:** detect changes in a job and skip later jobs with `if:`, as in the [reference workflow](#reference-workflow).
- **Optional workflows:** use `paths`. It is free, because no runner starts.

```yaml
on:
  pull_request:
    paths:
      - 'docs/**'
      - '.github/workflows/docs.yml'
```

### Require one gate job

Require a single job that checks all the others. You can then rename jobs or change a matrix without editing branch protection.

```yaml
jobs:
  test:
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    steps:
      - run: make test

  gate:
    name: ci-gate
    if: always()
    needs: [test]
    runs-on: ubuntu-slim
    timeout-minutes: 5
    steps:
      - if: contains(needs.*.result, 'failure') || contains(needs.*.result, 'cancelled')
        run: exit 1
```

- **Keep `if: always()`.** Without it, a failed job skips the gate, and a skipped gate counts as success.
- **Check `cancelled` too.** Otherwise a canceled or timed-out job can pass.
- **List every job in `needs`.** The gate can't see a job that is missing there.
- **Avoid `continue-on-error` on required jobs.** It hides the failure from the gate.

### Set a timeout on every job

One stuck Linux job can run for 6 hours and cost $2.16. Set the limit to about twice the normal duration:

```yaml
jobs:
  test:
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    steps:
      - run: make test
```

### Save slow suites for the merge queue

With a merge queue, run quick checks on every push and the slow suite once before merging:

```yaml
on:
  pull_request:
  merge_group:

jobs:
  e2e:
    if: github.event_name == 'merge_group'
    runs-on: ubuntu-24.04
    timeout-minutes: 30
    steps:
      - run: make e2e
```

Required workflows need the `merge_group` trigger, or the queue never gets their result. Check that your plan includes merge queues for private repositories.

### Test only affected packages

In a monorepo, let the build tool find what changed. It needs Git history to compare against:

```yaml
steps:
  - uses: actions/checkout@v7
    with:
      fetch-depth: 0
      filter: blob:none
      persist-credentials: false
  - run: npx turbo run lint test build --affected
```

Use `--affected` only on PRs. It compares your branch with `main`, so on `main` it can find no changes and test nothing. Run all tasks there.

Nx has `nx affected`. Turborepo and Nx also offer a remote cache, so CI can reuse results from earlier runs.

## Make jobs faster

### Cache dependencies

Start with the cache built into the setup action. It picks the right path and key:

```yaml
steps:
  - uses: actions/setup-node@v7
    with:
      node-version: 24
      cache: npm
  - run: npm ci
```

| Tool | Setting |
| --- | --- |
| Node | `cache: npm`, `yarn` or `pnpm`. Install pnpm before `setup-node`. |
| Python with pip | `cache: pip` in `actions/setup-python` |
| Python with uv | `enable-cache: true` in `astral-sh/setup-uv`. Use a full version such as `v10.4.2`; there is no `v10` tag. |
| Go | On by default in `actions/setup-go` |
| Java | `cache: gradle` or `maven` in `actions/setup-java` |
| Rust | `Swatinem/rust-cache@v2` |

If installing is still slow, cache the installed folder and skip the install when nothing changed:

```yaml
steps:
  - uses: actions/cache@v6
    id: deps
    with:
      path: node_modules
      key: modules-${{ runner.os }}-${{ runner.arch }}-node24-${{ hashFiles('package-lock.json') }}
  - if: steps.deps.outputs.cache-hit != 'true'
    run: npm ci
```

Don't add `restore-keys` here. A partial match would restore a `node_modules` folder from another lockfile.

**Measure whether the cache helps.** One [benchmark](https://www.runners.io/blog/github-actions-cache-or-rebuild-break-even) found that restoring took 2.3 s where a fresh `pnpm install` took 0.9 s. Its advice is to skip caching when the install takes about 3 s or less.

### Save large caches only on `main`

PRs can read caches from `main`, but no other PR can read a PR's cache. Large PR caches fill the 10 GB limit and push out the useful ones. Restore everywhere and save on `main`:

```yaml
steps:
  - uses: actions/cache/restore@v6
    id: build-cache
    with:
      path: .turbo
      key: turbo-${{ runner.os }}-${{ github.sha }}
      restore-keys: turbo-${{ runner.os }}-
  - run: npx turbo run build --cache-dir=.turbo
  - if: github.ref == 'refs/heads/main'
    uses: actions/cache/save@v6
    with:
      path: .turbo
      key: ${{ steps.build-cache.outputs.cache-primary-key }}
```

To see what fills the limit, run `gh cache list --sort size_in_bytes`.

### Merge tiny jobs

Every job starts a new machine, checks out the code and installs dependencies. Three 40-second jobs are billed as 3 minutes. The same commands in one job share the setup and often fit in 1 or 2.

Split a job only for one of these reasons:

- Its work takes much longer than its setup.
- It needs another operating system, other permissions or other secrets.
- It can often be skipped.

### Run steps in parallel

Steps in one job can run at the same time and share one setup:

```yaml
steps:
  - run: npm ci
  - parallel:
      - name: Lint
        run: npm run lint
      - name: Typecheck
        run: npm run typecheck
      - name: Build
        run: npm run build
```

Use `background` for a server that the next steps need:

```yaml
steps:
  - id: server
    run: npm start
    background: true
  - run: curl --retry 30 --retry-delay 1 --retry-connrefused -fsS http://localhost:3000
  - run: npm run test:integration
  - cancel: server
```

- At most 10 background steps run at once.
- Neither keyword works inside a composite action.
- A private Linux runner has only 2 cores, so CPU-heavy steps gain less.

### Split slow tests into shards

Sharding buys speed with extra minutes, because every shard repeats the setup. For 12 minutes of tests and 1 minute of setup:

| Shards | Wait | Billed | Cost on Linux x64 |
| --- | --- | --- | --- |
| 1 | 13 min | 13 min | $0.078 |
| 4 | 4 min | 16 min | $0.096 |
| 12 | 2 min | 24 min | $0.144 |

Stop adding shards when setup takes as long as the tests in each shard. Use `strategy.job-total` for the total, so a changed matrix can't silently skip tests:

```yaml
jobs:
  test:
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    strategy:
      matrix:
        shard: [1, 2, 3, 4]
    steps:
      - run: npx playwright test --shard=${{ matrix.shard }}/${{ strategy.job-total }}
```

Vitest and Jest use the same `--shard` flag. For pytest, use the `pytest-split` plugin.

Keep `fail-fast` at its default, `true`, to stop paying after the first failure. Set it to `false` when you need every result.

### Keep the matrix small on PRs

Test one version on PRs and all of them on `main`:

```yaml
jobs:
  test:
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    strategy:
      matrix:
        node: ${{ fromJSON(github.event_name == 'pull_request' && '[24]' || '[22, 24, 26]') }}
    steps:
      - uses: actions/setup-node@v7
        with:
          node-version: ${{ matrix.node }}
```

Apply the same idea to macOS, where one minute costs as much as ten on Linux.

### Check out less

`actions/checkout` already fetches one commit. Set `fetch-depth: 0` only for tools that read history, such as release or changelog tools. In a large monorepo, fetch only the folders a job needs:

```yaml
steps:
  - uses: actions/checkout@v7
    with:
      persist-credentials: false
      sparse-checkout: |
        apps/web
        packages/ui
```

### Cache Docker layers

Read the cache on PRs, and write it only on `main`:

```yaml
jobs:
  image:
    runs-on: ubuntu-24.04
    timeout-minutes: 20
    permissions:
      contents: read
      packages: write
    steps:
      - uses: actions/checkout@v7
        with:
          persist-credentials: false
      - uses: docker/setup-buildx-action@v4
      - if: github.event_name == 'push'
        uses: docker/login-action@v4
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ github.token }}
      - uses: docker/build-push-action@v7
        with:
          context: .
          push: ${{ github.event_name == 'push' }}
          tags: ghcr.io/acme/app:latest
          cache-from: type=gha
          cache-to: ${{ github.event_name == 'push' && 'type=gha,mode=max' || '' }}
```

- `mode=max` also caches the intermediate stages of a multi-stage build.
- If images fill the 10 GB limit, store the cache in your registry with `type=registry`.
- Build arm64 images on `ubuntu-24.04-arm`. Emulating arm64 with QEMU is much slower.

### Keep artifacts small

Artifacts stay for 90 days by default. Shorten that for files that only pass between jobs, and skip compression for files that are already compressed:

```yaml
steps:
  - uses: actions/upload-artifact@v7
    with:
      name: dist
      path: dist.tar.gz
      retention-days: 1
      compression-level: 0
```

Artifact names must be unique within a run. In a matrix, add the matrix value to the name.

## Choose the right runner

| Job | Runner |
| --- | --- |
| Labels, comments, gates, change detection | `ubuntu-slim` |
| Most builds and tests | `ubuntu-24.04` |
| The same, if your dependencies support arm64 | `ubuntu-24.04-arm`, 17% cheaper per minute |
| Work that can use many cores | A larger runner, after measuring |

- **`ubuntu-slim` has limits.** It has 1 core, stops jobs after 15 minutes, and can't run Docker-in-Docker.
- **Pin the version.** `ubuntu-latest` moved from Ubuntu 24.04 to 26.04 in late 2026, which changed tools without a commit.
- **Self-hosted runners suit steady, heavy use.** You pay for the machines and maintain them. Don't use them on public repositories, where a fork's PR could run code on your machine.

A larger runner saves money only if it is fast enough to make up for its price:

| Linux x64 runner | Price per minute | Cheaper if the job takes less than |
| --- | --- | --- |
| 4 cores | $0.012 | 50% of the 2-core time |
| 8 cores | $0.022 | 27% of the 2-core time |
| 16 cores | $0.042 | 14% of the 2-core time |

Larger runners need a Team or Enterprise Cloud plan and are also billed on public repositories.

## Reuse setup

| | Composite action | Reusable workflow |
| --- | --- | --- |
| Use it to share | Steps | Whole jobs |
| Extra jobs billed | None | One for each job inside |
| Secrets | Pass them as inputs | `secrets:` or `secrets: inherit` |

For a shared setup, use a composite action. Save this as `.github/actions/setup/action.yml`:

```yaml
name: Setup
description: Install Node and dependencies
runs:
  using: composite
  steps:
    - uses: actions/setup-node@v7
      with:
        node-version: 24
        cache: npm
    - run: npm ci
      shell: bash
```

Check out the repository before you call it:

```yaml
steps:
  - uses: actions/checkout@v7
    with:
      persist-credentials: false
  - uses: ./.github/actions/setup
  - run: npm test
```

## Keep it safe

These rules add little or no run time.

### Grant only the permissions a job needs

Start with none. Each job then lists what it uses:

```yaml
permissions: {}

jobs:
  test:
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v7
        with:
          persist-credentials: false
      - run: make test
```

### Lock your actions

Tags can be moved to malicious code. This happened to `tj-actions/changed-files` in 2025 and `trivy-action` in 2026. Lock every action, including the ones it depends on, to a commit:

```bash
gh extension install github/gh-actions-lock
gh actions-lock
```

Commit the `.github/workflows/actions.lock` file it creates, and run the command again when you change a `uses:` line. Two cases need extra care:

- **Reusable workflows aren't locked.** Pin those to a full commit SHA.
- **Local actions that use other actions stop the command.** `gh actions-lock --migrate-local-actions` rewrites those references.

Let Dependabot update the actions and the lockfile in one grouped PR, so you pay for one CI run instead of one per action. Save this as `.github/dependabot.yml`:

```yaml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: weekly
    cooldown:
      default-days: 7
    groups:
      actions:
        patterns: ['*']
```

### Treat PR text as data

A PR title placed directly in `run:` can execute commands. Pass it through an environment variable:

```yaml
steps:
  - env:
      TITLE: ${{ github.event.pull_request.title }}
    run: echo "$TITLE"
```

Never check out or run a PR's code in a `pull_request_target` workflow. Those workflows can access your secrets.

### Replace cloud keys with OIDC

OIDC gives a job short-lived credentials, so there is no key to leak or rotate:

```yaml
jobs:
  deploy:
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    environment: production
    permissions:
      contents: read
      id-token: write
    steps:
      - uses: aws-actions/configure-aws-credentials@v6
        with:
          role-to-assume: arn:aws:iam::123456789012:role/deploy
          aws-region: eu-west-1
```

npm and PyPI support the same approach under the name trusted publishing.

## Check your workflows

Run both tools before you push a workflow change:

```bash
brew install actionlint
actionlint
uvx zizmor .github/workflows
```

`actionlint` finds syntax and expression errors. `zizmor` finds security problems.

`actionlint` 1.7.12 rejects `parallel`, `background`, `cancel` and `queue: max`, because it was released before GitHub added them. Those errors are safe to ignore.

When a run fails for an outside reason, rerun only the failed jobs:

```bash
gh run rerun RUN_ID --failed
```

For flaky tests, use the test runner's own retry option. It retries one test instead of the whole job and shows which test is flaky.

## Sources

**Cost and runners**

- [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
- [Runner prices](https://docs.github.com/en/billing/reference/actions-runner-pricing)
- [Runner sizes and limits](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
- [2026 price changes and the postponed self-hosted fee](https://github.blog/changelog/2025-12-16-coming-soon-simpler-pricing-and-a-better-experience-for-github-actions/)
- [`ubuntu-latest` move to 26.04](https://github.com/actions/runner-images/issues/14748)

**Workflow behavior**

- [Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency)
- [Required checks and skipped jobs](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)
- [Merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue)
- [Parallel steps](https://github.blog/changelog/2026-06-25-actions-steps-can-now-be-run-in-parallel/)

**Speed**

- [Dependency caching](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching)
- [When a cache costs more than it saves](https://www.runners.io/blog/github-actions-cache-or-rebuild-break-even), a third-party benchmark
- [Docker cache in GitHub Actions](https://docs.docker.com/build/ci/github-actions/cache/)
- [Docker multi-platform builds](https://docs.docker.com/build/ci/github-actions/multi-platform/)
- [`dorny/paths-filter`](https://github.com/dorny/paths-filter)

**Security**

- [Secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use)
- [Workflow lockfiles](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles)
- [Dependabot options](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference)
- [OIDC on AWS](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws)
- [tj-actions incident](https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-tj-actionschanged-files-cve-2025-30066-and-reviewdogaction) and [Trivy incident](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23)
