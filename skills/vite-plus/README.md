# vite-plus

Point the agent to the current [Vite+](https://viteplus.dev) docs before it uses `vp` or `vpx`.

## Usage

The agent loads it by itself before it edits Vite+ config, migrates a project, or runs a `vp` or `vpx` command other than the project's usual checks. To start it yourself:

```text
/vite-plus <task>
```

It does not cover plain Vite projects.

## Examples

```text
/vite-plus migrate this project to Vite+
/vite-plus cache the build task in GitHub Actions
add zod to this project
set up commit hooks with vp
```

The agent reads the matching page before it acts. For the first example, that is [Migrate to Vite+](https://viteplus.dev/guide/migrate.md).

## More

All linked pages: [SKILL.md](SKILL.md)
