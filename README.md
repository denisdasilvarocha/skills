<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/assets/logo-light.svg">
    <img alt="dreams: crescent moon with two stars" src=".github/assets/logo-light.svg" width="128">
  </picture>
</p>

# dreams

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

| Skill                                                     | Use                                                |
| --------------------------------------------------------- | -------------------------------------------------- |
| [`create-branch`](skills/create-branch/README.md)         | Before the first file change on `main` or `master` |
| [`create-commit`](skills/create-commit/README.md)         | Before the first commit or push                    |
| [`create-pr`](skills/create-pr/README.md)                 | Clean up, check and open a pull request            |
| [`create-readme`](skills/create-readme/README.md)         | Create, edit or review a README                    |
| [`create-skill`](skills/create-skill/README.md)           | Create, edit or review a skill                     |
| [`find-project-name`](skills/find-project-name/README.md) | Name a project, app, library, CLI or repository    |
| [`oxc`](skills/oxc/README.md)                             | Oxlint, Oxfmt and other Oxc tools                  |
| [`upgrade-deps`](skills/upgrade-deps/README.md)           | Upgrade dependencies, breaking versions included   |
| [`vite-plus`](skills/vite-plus/README.md)                 | `vp` and `vpx` in Vite+ projects                   |

These run only when you invoke them:

| Skill                                                                 | Use                                                    |
| --------------------------------------------------------------------- | ------------------------------------------------------ |
| [`create-agents-md`](skills/create-agents-md/README.md)               | Create or edit `AGENTS.md`, `CLAUDE.md` or agent rules |
| [`create-interview`](skills/create-interview/README.md)               | Settle every open decision in an idea or plan          |
| [`create-scaffold-project`](skills/create-scaffold-project/README.md) | Scaffold a working starter for a purpose and stack     |
| [`improve-instructions`](skills/improve-instructions/README.md)       | Write and shorten prompts and instructions             |
| [`maintain-project`](skills/maintain-project/README.md)               | Retrospective and maintenance pass on a project        |

To start one yourself, type `/create-commit` in Claude Code or `@create-commit` in OpenCode.

## Plugins

> [!WARNING]
> The plugins are heavily personalized and won't really work for other people. They add my own agents, models, response style and MCP servers, one of them with write access to iCloud. Install the skills instead.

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

[MIT](LICENSE). [`create-skill`](skills/create-skill/LICENSE.txt) and [`create-interview`](skills/create-interview/LICENSE.txt) are adapted from other projects and keep their own licenses. The response style is from [i-have-adhd](https://github.com/ayghri/i-have-adhd).
