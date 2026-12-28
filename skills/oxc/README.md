# oxc

Point the agent to the current [Oxc](https://oxc.rs) docs for Oxlint, Oxfmt, the parser, transformer, minifier and resolver.

## Usage

The agent loads it by itself before its first `oxlint` or `oxfmt` command or config edit. To start it yourself:

```text
/oxc <task>
```

## Examples

```text
/oxc migrate this project from ESLint to Oxlint
/oxc replace Prettier with Oxfmt
turn on type-aware linting in oxlint
why does oxlint report no-console here?
```

The agent reads the matching page before it acts. For the first example, that is [Migrate from ESLint](https://oxc.rs/docs/guide/usage/linter/migrate-from-eslint.md).

## More

All linked pages: [SKILL.md](SKILL.md)
