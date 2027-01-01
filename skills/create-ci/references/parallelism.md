# Parallelism

Cheapest first: parallel steps, then shards, then a larger runner.

## Parallel Steps

Steps in one job can run at the same time and share its setup (GitHub added this in June 2026):

```yaml
steps:
  - run: npm ci
  - parallel:
      - name: Lint
        run: npm run lint
      - name: Typecheck
        run: npm run typecheck
  - id: server
    run: npm start
    background: true
  - run: curl --retry 30 --retry-delay 1 --retry-connrefused -fsS http://localhost:3000
  - run: npm run test:integration
  - cancel: server
```

- At most 10 at once. `wait: <id>` or a bare `wait-all:` makes background outputs available.
- `wait`, `wait-all`, and `cancel` don't support `if:`. Composite actions can't contain `parallel` or `background`.
- Private Linux runners have 2 cores: CPU-heavy steps gain little.

## Shards

Every shard repeats the setup, so shards buy speed with billed minutes. 12 minutes of tests, 1 minute of setup:

| Shards | Wait   | Billed |
| ------ | ------ | ------ |
| 1      | 13 min | 13 min |
| 4      | 4 min  | 16 min |
| 12     | 2 min  | 24 min |

Stop when the setup takes as long as one shard's tests. Take the total from `strategy.job-total`, so a changed matrix can't silently skip tests:

```yaml
strategy:
  matrix:
    shard: [1, 2, 3, 4]
steps:
  - run: npx playwright test --shard=${{ matrix.shard }}/${{ strategy.job-total }}
```

Vitest and Jest take the same flag. pytest needs `pytest-split`: `--splits ${{ strategy.job-total }} --group ${{ matrix.shard }}`.

## Matrix

Keep `fail-fast: true`, the default, unless every result is needed. Fewer versions on PRs, all on the default branch:

```yaml
matrix:
  node: ${{ fromJSON(github.event_name == 'pull_request' && '[24]' || '[22, 24, 26]') }}
```

## Monorepo

Affected-only runs compare Git history; a shallow checkout marks everything as changed:

```yaml
- uses: actions/checkout@v7
  with:
    fetch-depth: 0
    filter: blob:none
    persist-credentials: false
- if: github.event_name == 'pull_request'
  run: npx turbo run lint test build --affected
- if: github.event_name != 'pull_request'
  run: npx turbo run lint test build
```

On the default branch `--affected` compares the branch with itself and can test nothing, so run everything there. Nx: `nx affected`, with `nrwl/nx-set-shas`. A job that needs few folders → `sparse-checkout`.

## Merge Queue

Quick checks on each push, the slow suite once before merging: `if: github.event_name == 'merge_group'` on the slow job. Every required workflow needs the `merge_group` trigger, or the queue never gets its result. `merge_group` has no `paths` filter.
