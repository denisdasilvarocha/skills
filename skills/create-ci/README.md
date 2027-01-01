# create-ci

Create GitHub Actions CI that is fast, cheap and safe, or improve the CI you already have.

## Usage

The agent loads it by itself before it creates or changes a workflow. To start it yourself:

```text
/create-ci
```

## Examples

```text
/create-ci
/create-ci our CI takes 12 minutes, make it faster
add a workflow that deploys main to AWS
```

For a new project it finds your check commands and writes a workflow that runs them. For existing CI it looks at past runs first, then fixes the biggest cost:

```text
Changed: .github/workflows/ci.yml, 5 jobs → 2
Before → after: 7 → 3 billed minutes per PR push (estimate, no run yet)
```

- Keeps every check, and asks before running fewer of them on pull requests
- Tells you when branch protection needs a change, and never changes it without asking
- Checks the result with `actionlint` and `zizmor`

It covers GitHub Actions only.

## More

- Full instructions: [SKILL.md](SKILL.md)
- Starting point for new workflows: [assets/ci.yml](assets/ci.yml)
- Details: [caching](references/caching.md), [parallelism](references/parallelism.md), [runners and costs](references/runners.md), [deploys](references/deploy.md)
