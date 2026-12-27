---
name: create-branch
description: "Use before the first file change of a task on `main` or `master`."
---

# Create Branch

Before the first file change of a task, run `git branch --show-current`. Continue only on `main` or `master`. Read-only tasks never prompt.

## Ask

Use the question tool:

- Question: `Create a Branch?`
- Options: `Yes`, `No, stay on <branch>` (e.g. `No, stay on main`)

On "No", work on the current branch and don't ask again this session.

## Create

1. Clean tree (`git status --porcelain` empty): `git pull --ff-only`. On failure, report the error and continue.
2. Dirty tree: skip the pull; uncommitted changes move to the new branch.
3. `git switch -c <type>/<description>`, then report the name.

## Name

`<type>/<description>`. Types:

| Type       | Use                                 |
| ---------- | ----------------------------------- |
| `feat/`    | New feature                         |
| `fix/`     | Bug fix                             |
| `hotfix/`  | Urgent fix                          |
| `release/` | Release prep, e.g. `release/v1.2.0` |
| `chore/`   | Non-code: deps, docs, config        |

Description: lowercase `a-z`, `0-9`, hyphens between words, dots only for versions; no leading, trailing, or consecutive hyphens/dots; short. Add a referenced ticket number, lowercased.

```text
"add login page"          → feat/add-login-page
"fix #42 header overlap"  → fix/42-header-overlap
"PROJ-123 new login"      → feat/proj-123-new-login
"bump node to 20.11"      → chore/upgrade-node-v20.11
Bad: Feature/Add-Login, feat/new--login, fix/header_bug, fix/-header
```
