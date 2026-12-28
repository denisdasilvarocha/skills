# upgrade-deps

Upgrade dependencies to their latest stable versions, migrate the code, and open one reviewable pull request.

## Usage

The agent loads it by itself before it upgrades dependencies. Start with a clean working tree; it stops on a dirty one. To start it yourself:

```text
/upgrade-deps [packages or workspaces]
```

## Examples

```text
/upgrade-deps
/upgrade-deps react and react-dom
update all dependencies in packages/api
```

For each breaking upgrade it checks which changes affect your code:

```text
acme-http 3.2.0 → 5.1.0
- 4.0 removes `retry: number`      affects us: src/api/client.ts:14, src/jobs/sync.ts:40
- 4.0 drops callback API           does not affect us: no callback call sites
```

- One commit for all non-breaking upgrades, one per breaking upgrade
- Asks before any upgrade your users would notice
- Leaves ignored and intentionally pinned versions alone

## Supported ecosystems

[JavaScript](references/javascript.md), [Python](references/python.md), [Rust](references/rust.md), [Go](references/go.md), [JVM](references/jvm.md), [.NET](references/dotnet.md), [Ruby](references/ruby.md) and [PHP](references/php.md). For others it uses the package manager's own docs.

## More

Full instructions: [SKILL.md](SKILL.md)
