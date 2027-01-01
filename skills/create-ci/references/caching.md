# Caching and Artifacts

## Dependencies

Use the cache built into the setup action; it picks path and key.

| Tool   | Setting                                                                                       |
| ------ | --------------------------------------------------------------------------------------------- |
| Node   | `actions/setup-node` with `cache: npm`, `yarn`, or `pnpm`; install pnpm before `setup-node`     |
| pip    | `actions/setup-python` with `cache: pip`                                                       |
| uv     | `astral-sh/setup-uv` with `enable-cache: true`                                                 |
| Go     | `actions/setup-go`, on by default                                                              |
| Java   | `actions/setup-java` with `cache: gradle` or `maven`                                           |
| Rust   | `Swatinem/rust-cache` with `save-if: ${{ github.ref == 'refs/heads/main' }}`                   |

- Install takes about 3 s or less → no cache; restoring one can take longer.
- Install still slow with the cache → cache the installed folder and skip the install on an exact hit. No `restore-keys`: a partial match restores a folder from another lockfile.

```yaml
- uses: actions/cache@v6
  id: deps
  with:
    path: node_modules
    key: modules-${{ runner.os }}-${{ runner.arch }}-node24-${{ hashFiles('package-lock.json') }}
- if: steps.deps.outputs.cache-hit != 'true'
  run: npm ci
```

## Build Output

A PR can read caches from the default branch, but no other PR can read a PR's cache. Each repo gets 10 GB; past that, the least recently used entries go. So restore everywhere and save large caches only on the default branch:

```yaml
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

`gh cache list --sort size_in_bytes` shows what fills the limit. Never cache secrets. Never set `cache-mode: write` on `pull_request_target`, `issue_comment`, or `workflow_run`: it lets outsiders poison the cache.

## Docker Layers

```yaml
- uses: docker/setup-buildx-action@v4
- uses: docker/build-push-action@v7
  with:
    context: .
    push: ${{ github.event_name == 'push' }}
    tags: ghcr.io/acme/app:latest
    cache-from: type=gha
    cache-to: ${{ github.event_name == 'push' && 'type=gha,mode=max' || '' }}
```

- `mode=max` also caches the intermediate stages of a multi-stage build.
- Several images → one `scope=<image>` each, in `cache-from` and `cache-to`.
- Images fill the 10 GB → `type=registry,ref=<image>:buildcache`.
- arm64 image → build it on `ubuntu-24.04-arm`, not with QEMU.

## Artifacts

Kept 90 days by default and billed on private repos. Names are unique per run: in a matrix, add the matrix value.

```yaml
- uses: actions/upload-artifact@v7
  with:
    name: dist-${{ matrix.shard }}
    path: dist.tar.gz
    retention-days: 1
    compression-level: 0
```

`compression-level: 0` only for files that are already compressed. Hidden files need `include-hidden-files: true`.
