<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset=".github/assets/banner-still.webp">
    <img alt="Skills, next to a grid of 14 cells that light up one by one with each skill's name" src=".github/assets/banner.webp" width="100%">
  </picture>
</p>

# Skills

Personal skills and plugins for Claude Code and OpenCode v2.

## Install

```sh
npx skills add denisdasilvarocha/skills
```

Pick the skills and agents you want from the list, or name a skill:

```sh
npx skills add denisdasilvarocha/skills --skill create-commit
```

Works with every agent that [skills.sh](https://www.skills.sh/docs) supports. Update with `npx skills update`.

## Skills

The agent loads these itself when a task matches:

| Skill                                                     | What it does                                 | How                                                                             |
| --------------------------------------------------------- | -------------------------------------------- | ------------------------------------------------------------------------------- |
| [`create-branch`](skills/create-branch/README.md)         | Keeps new work off `main`                    | Asks first, then creates a branch like `fix/42-header-overlap`                  |
| [`create-commit`](skills/create-commit/README.md)         | Commits and pushes your changes              | Splits them into one small commit per change and leaves out secrets             |
| [`create-pr`](skills/create-pr/README.md)                 | Opens a pull request that is easy to review  | Cleans up the branch, runs the checks, writes the description, fixes failing CI |
| [`create-readme`](skills/create-readme/README.md)         | Writes or improves a README                  | Reads the project, puts examples first, tests the commands and links            |
| [`create-skill`](skills/create-skill/README.md)           | Writes or improves a skill                   | Sets when it loads, cuts useless lines, validates the result                    |
| [`find-project-name`](skills/find-project-name/README.md) | Finds a name for your project                | Suggests 8 short names and picks the best one                                   |
| [`oxc`](skills/oxc/README.md)                             | Helps with Oxlint, Oxfmt and other Oxc tools | Reads the current official docs before acting                                   |
| [`upgrade-deps`](skills/upgrade-deps/README.md)           | Upgrades your dependencies                   | Reads the changelogs, fixes your code, tests it, opens one PR                   |
| [`vite-plus`](skills/vite-plus/README.md)                 | Helps with `vp` and `vpx`                    | Reads the current official docs before acting                                   |

These run only when you invoke them:

| Skill                                                                 | What it does                    | How                                                                            |
| --------------------------------------------------------------------- | ------------------------------- | ------------------------------------------------------------------------------ |
| [`create-agents-md`](skills/create-agents-md/README.md)               | Writes or trims `AGENTS.md`     | Keeps only what an agent would otherwise get wrong                             |
| [`create-interview`](skills/create-interview/README.md)               | Turns an idea into a clear plan | Asks questions until nothing is open, then writes the spec or builds it        |
| [`create-scaffold-project`](skills/create-scaffold-project/README.md) | Starts a new project            | Runs the official generator, then adds a real example, tests and strict checks |
| [`dreams-retrospective`](skills/dreams-retrospective/README.md)       | Improves this plugin            | Finds repeated mistakes in sessions from all projects, fixes the ones you pick |
| [`improve-instructions`](skills/improve-instructions/README.md)       | Writes or shortens a prompt     | Lists every rule first, then checks that none got lost                         |
| [`maintain-project`](skills/maintain-project/README.md)               | Cleans up a project             | Finds dead code, old dependencies and stale docs, then fixes and tests them    |

To start one yourself, type `/create-commit` in Claude Code or `@create-commit` in OpenCode. In other agents, ask for the skill by name.

## Plugins

> [!WARNING]
> The plugins are heavily personalized and won't really work for other people. They add my own agents, models, response style and MCP servers. Install the skills instead.

**Claude Code**

```sh
claude plugin marketplace add denisdasilvarocha/skills
claude plugin install denisdasilvarocha@dreams
```

**OpenCode v2**

```sh
opencode plugin add github:denisdasilvarocha/skills#main
```

## License

[MIT](LICENSE).
