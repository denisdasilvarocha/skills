# JavaScript

Pick the manager from `packageManager` in `package.json`, else the lockfile. `vite-plus` in `package.json` or the catalog → use the Vite+ row: `vp` wraps the detected manager, whose catalog and constraint notes below still apply.

| Manager | List outdated                                                | One dep past its range             | Dedupe        | Lockfile check                   |
| ------- | ------------------------------------------------------------ | ---------------------------------- | ------------- | -------------------------------- |
| Vite+   | `vp outdated -r` (exit code of the wrapped manager)          | `vp update -r --latest <pkg>`      | `vp dedupe`   | `vp install --frozen-lockfile`   |
| npm     | `npm outdated` (exits 1 when any)                            | `npm install <pkg>@latest -w <ws>` | `npm dedupe`  | `npm ci`                         |
| pnpm    | `pnpm outdated -r` (exits 1 when any)                        | `pnpm up -r --latest <pkg>`        | `pnpm dedupe` | `pnpm install --frozen-lockfile` |
| Yarn 2+ | No command: `yarn npm info <pkg>... --fields version --json` | `yarn up <pkg>`                    | `yarn dedupe` | `yarn install --immutable`       |
| Bun     | `bun outdated -r`                                            | `bun update -r --latest <pkg>`     | `bun dedupe`  | `bun install --frozen-lockfile`  |

- Catalogs: pnpm and Bun update the catalog entry. `yarn up` replaces `catalog:` with a literal version: edit the catalog in `.yarnrc.yml` and run `yarn install` instead.
- These commands move `devDependencies` but leave `peerDependencies`: widen those by hand.
- `latest` is a dist-tag, not always the highest stable version.
- Move `@types/<pkg>` with its package. `@types/node` follows the supported Node.js major, not the latest.

Constraints:

| Manager | File                          | Keys                                                                                                                              |
| ------- | ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| npm     | `package.json`, `.npmrc`      | `overrides`, `engines`; `min-release-age` (days)                                                                                  |
| pnpm    | `pnpm-workspace.yaml`         | `update.ignoreDeps` (older: `updateConfig.ignoreDependencies`), `overrides`, `patchedDependencies`, `minimumReleaseAge` (minutes) |
| Yarn    | `package.json`, `.yarnrc.yml` | `resolutions`, `patch:` specifiers; `npmMinimalAgeGate`                                                                           |
| Bun     | `package.json`, `bunfig.toml` | `overrides`, `resolutions`, `patchedDependencies`; `install.minimumReleaseAge` (seconds)                                          |

## Upgrading Vite+ Itself

```bash
vp migrate --no-interactive
```

- Moves `vite-plus` and the `vite` alias to `@voidzero-dev/vite-plus-core` together, to the version of the `vp` that runs it. `vp update --latest vite-plus` leaves the alias behind.
- Global `vp` (`vp --version`) older than the latest `vite-plus` release → `npx --package=vite-plus@latest vp migrate --no-interactive`. `vp upgrade` changes the user's machine, not the repo: ask first.
- Keep the `vite` and `vitest` overrides and catalog entries it manages. Re-pin `vitest`, if pinned, to the version the new `vite-plus` depends on.
- Read https://viteplus.dev/guide/upgrade-project and the release notes. Bundled Vite, Vitest, Oxlint, Oxfmt, and Rolldown move too: research their breaking changes.
