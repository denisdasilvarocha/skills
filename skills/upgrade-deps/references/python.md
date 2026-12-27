# Python

| Manager   | List outdated                                         | One dep past its constraint                                      | Lockfile check                         |
| --------- | ----------------------------------------------------- | ---------------------------------------------------------------- | -------------------------------------- |
| uv        | `uv tree --outdated --depth 1` (all members)          | `uv add '<pkg>>=<version>'`, with `--package <member>` or `--group <group>` | `uv lock --check`           |
| Poetry    | `poetry show --outdated -T`                           | `poetry add <pkg>@latest`, with `--group <group>`                | `poetry check --lock`                  |
| PDM       | `pdm outdated`                                        | `pdm update -u <pkg>`, with `-dG <group>` for dev groups         | `pdm lock --check`                     |
| pip-tools | `pip list --outdated` (includes transitive deps)      | Edit the `.in` file, then `pip-compile -P <pkg>`                 | Rerun `pip-compile`; no diff           |

- `uv lock --upgrade`, `poetry update`, and `pip-compile -U` stay inside declared constraints. `uv add <pkg>` without a version leaves an existing constraint unchanged.
- `poetry add` and `pdm update -u` rewrite the constraint in their own style: restore the project's style, e.g. upper bounds.
- Published library: these commands raise the lower bound, which drops versions its users may have. Keep the old lower bound and raise only the upper one unless the code needs the new version.
- Raising `requires-python` is consumer-facing.

Constraints:

| Manager | Where                           | Keys                                                                                 |
| ------- | ------------------------------- | ------------------------------------------------------------------------------------ |
| uv      | `[tool.uv]` or `uv.toml`        | `constraint-dependencies`, `override-dependencies`, `exclude-newer`, `sources` (forks) |
| Poetry  | Poetry config                   | `solver.min-release-age` (days)                                                      |
| pip     | Files passed with `-c`          | Constraint files                                                                     |
