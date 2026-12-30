# maintain-project

Find and fix what slows a project down: dead code, old dependencies, stale docs, bloated agent instructions and leftovers.

## Usage

Runs only when you invoke it. Commit or stash your changes first; it stops on a dirty working tree.

```text
/maintain-project [topic]
```

| Topic          | Looks for                                                      |
| -------------- | -------------------------------------------------------------- |
| none           | Everything below                                               |
| `sessions`     | Repeated mistakes and wasted tokens in past agent sessions     |
| `commands`     | Slow, unused or broken scripts                                 |
| `code`         | Duplication, complexity, dead code, long files                 |
| `deps`         | Unused, outdated and vulnerable dependencies                   |
| `instructions` | Stale or useless rules in `AGENTS.md`, `CLAUDE.md` and similar |
| `docs`         | Broken links, and commands or examples that no longer match    |
| `leftovers`    | Old worktrees, merged branches, temp files, logs               |

## Examples

```text
/maintain-project
/maintain-project deps
```

It applies the fixes and reports in chat:

```text
Fixed: removed 3 unused deps; split src/api.ts (612 → 3 files); pruned AGENTS.md 48 → 21 lines
Rolled back: merge of src/csv.ts and src/tsv.ts, 2 tests failed without a quick fix
Major upgrades, not applied: eslint 9 → 10, drops .eslintrc, which this project uses
Kept: branch feat/export has 2 unmerged commits
```

It never commits, so you can review everything with `git diff`. Without tests or other checks in the project, it reports risky changes instead of applying them. Major upgrades are always reported, never applied.

## More

Full instructions: [SKILL.md](SKILL.md)
