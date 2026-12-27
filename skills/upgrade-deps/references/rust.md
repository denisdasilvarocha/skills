# Rust

- List: `cargo update --dry-run --verbose`. Versions past the requirement show as `(available: v1.0.19)`. Output includes transitive deps: keep only those declared in a `Cargo.toml`.
- Past the requirement: `cargo add -p <member> <crate>@<version>` updates the existing entry. `cargo update` never edits `Cargo.toml`.
- `[workspace.dependencies]`: edit the version there, then `cargo update <crate>`. `cargo add` replaces `workspace = true` with a literal version.
- Lockfile check: any command with `--locked`.
- Duplicates: `cargo tree --duplicates`.
- Cargo treats `0.x` minor bumps as breaking.
- `rust-version` limits targets; raising it is consumer-facing for a published crate.
- Crates whose types appear in the public API (`pub fn`, trait impls, re-exports) are consumer-facing on every breaking bump.
- Constraints: `[patch.*]`, `git` or `path` deps, `=` requirements, `rust-toolchain.toml`, `resolver.incompatible-rust-versions` in `.cargo/config.toml`.
