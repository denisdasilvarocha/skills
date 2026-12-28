# create-pr

Clean up the branch, run the checks, and open a pull request a reviewer understands from the description alone.

## Usage

The agent loads it by itself before it creates or prepares a pull request. To start it yourself:

```text
/create-pr
```

## Examples

```text
/create-pr
/create-pr only prepare it, don't push
open a PR for this branch
```

Messy history becomes one commit per change:

```text
Before: wip
        fix review stuff
        feat: add retry, fix sidebar, bump deps

After:  refactor(upload): extract request builder
        feat(upload): retry once with chunked transfer
        test(upload): cover 413 retry
```

After opening the PR it watches CI and fixes failures, for at most 3 rounds. It opens a draft when a check fails or work is missing.

It never merges unless you ask, and it asks before it deletes unmerged or unknown work.

## More

- Full instructions: [SKILL.md](SKILL.md)
- Example descriptions: [references/description.md](references/description.md)
- Before and after captures for UI changes: [references/ui-evidence.md](references/ui-evidence.md)
