# create-branch

Ask whether to create a branch before the first file change on `main` or `master`, then name it consistently.

## Usage

The agent loads it by itself before its first edit on `main` or `master`. To start it yourself:

```text
/create-branch add login page
```

## Examples

| Task                   | Branch                      |
| ---------------------- | --------------------------- |
| add login page         | `feat/add-login-page`       |
| fix #42 header overlap | `fix/42-header-overlap`     |
| PROJ-123 new login     | `feat/proj-123-new-login`   |
| bump node to 20.11     | `chore/upgrade-node-v20.11` |

Answer "No" and it stays on the current branch and doesn't ask again that session.

## More

Full instructions: [SKILL.md](SKILL.md)
