<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/assets/logo-light.svg">
    <img alt="dreams: crescent moon with two stars" src=".github/assets/logo-light.svg" width="128">
  </picture>
</p>

# dreams

Skills, agents and MCP servers for Claude Code and OpenCode v2, from one repository.

[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-24292f)](https://code.claude.com/docs/en/plugins) [![OpenCode v2 plugin](https://img.shields.io/badge/OpenCode_v2-plugin-24292f)](https://opencode.ai/docs/plugins) [![Agent skills](https://img.shields.io/badge/skills.sh-skills-24292f)](https://www.skills.sh/docs) [![MIT license](https://img.shields.io/badge/license-MIT-24292f)](LICENSE)

## Install

| You want                                                              | Use                                                                       |
| --------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Skills, agents, MCP servers and the [response style](#response-style) | The plugin for [Claude Code](#claude-code) or [OpenCode v2](#opencode-v2) |
| Only the skills, in any coding agent                                  | [skills.sh](#skills-only)                                                 |

### Claude Code

```sh
claude plugin marketplace add denisdasilvarocha/skills
claude plugin install dreams@dreams
```

Start a new session, then run `/mcp` to sign in to the [MCP servers](#mcp-servers).

<details>
<summary>Update or uninstall</summary>

```sh
claude plugin marketplace update dreams
claude plugin update dreams@dreams
```

```sh
claude plugin uninstall dreams@dreams
claude plugin marketplace remove dreams
```

</details>

### OpenCode v2

```sh
opencode plugin add github:denisdasilvarocha/skills#main
```

Run `/mcps` to sign in to the [MCP servers](#mcp-servers). No OpenCode Go subscription? [Change the agents' model](#agent-models).

<details>
<summary>Update or uninstall</summary>

OpenCode follows `main` and updates the plugin by itself. To update now:

```sh
opencode plugin update
```

```sh
opencode plugin remove github:denisdasilvarocha/skills#main
```

</details>

### Skills only

Works with every agent that [skills.sh](https://www.skills.sh/docs) supports. Skip it if you installed the plugin, which already includes the skills.

```sh
npx skills add denisdasilvarocha/skills
```

```sh
npx skills add denisdasilvarocha/skills --list
npx skills add denisdasilvarocha/skills --skill create-commit --skill create-pr
npx skills add denisdasilvarocha/skills --skill '*' --agent claude-code --agent opencode --global
```

The first lists the skills, the second installs two of them, the third installs all of them for every project. Update with `npx skills update`.

## What you get

- 14 [skills](#skills) for commits, branches, pull requests, READMEs, dependency upgrades and more
- 2 read-only [agents](#agents), launched without being asked
- 3 [MCP servers](#mcp-servers): `context7`, `exa`, `icloud`
- A [response style](#response-style) for readers with ADHD, on by default

## Usage

| Component | Claude Code             | OpenCode         |
| --------- | ----------------------- | ---------------- |
| Skill     | `/dreams:create-commit` | `@create-commit` |
| Agent     | `dreams:scout`          | `scout`          |

The skill pages below write `/create-commit`. That is the exact command in Claude Code when you install through skills.sh.

### Skills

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

```text
/dreams:create-scaffold-project Rust MCP server with rmcp and mise
```

### Agents

The main agent launches both without being asked, as [`instructions/delegation.md`](instructions/delegation.md) tells it to:

| Agent                                | Finds                            | Sources                                                                       |
| ------------------------------------ | -------------------------------- | ----------------------------------------------------------------------------- |
| [`scout`](agents/scout.md)           | Files, code and project context  | Read, grep, glob                                                              |
| [`researcher`](agents/researcher.md) | Docs, versions and current facts | Context7, Exa and read-only `gh` commands, then built-in web search and fetch |

### Response style

[`instructions/adhd.md`](instructions/adhd.md) shapes the main agent's replies for readers with ADHD: next action first, short numbered steps, no filler. Say `normal mode` to turn it off for the session.

## Configuration

### MCP servers

| Server                                              | Transport | Setup                                                                                 |
| --------------------------------------------------- | --------- | ------------------------------------------------------------------------------------- |
| [`context7`](https://context7.com/docs/howto/oauth) | Remote    | Sign in with OAuth                                                                    |
| [`exa`](https://exa.ai/docs/get-started/exa-mcp)    | Remote    | Sign in with OAuth                                                                    |
| `icloud`                                            | Local     | Put `icloud-headless-mcp` on `PATH`, then run its `app-password` and `login` commands |

`icloud` is optional. Without the binary it shows as failed and everything else works. To hide it, disable the server in `/mcp` or `/mcps`.

> [!WARNING]
> `icloud` runs with `--access write`: once you set it up, agents can change your mail, calendar, contacts, notes, reminders and files.

### Agent models

| Harness     | Default                                | Change it                                                      |
| ----------- | -------------------------------------- | -------------------------------------------------------------- |
| Claude Code | `haiku`, effort `low`                  | `model` and `effort` in [`agents/`](agents), in your own clone |
| OpenCode    | `opencode-go/deepseek-v4.1-flash#high` | `~/.config/opencode/opencode.json`                             |

The OpenCode default needs an OpenCode Go subscription. To use another model:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "agents": {
    "scout": { "model": "anthropic/claude-haiku-5-5" },
    "researcher": { "model": "anthropic/claude-haiku-5-5" }
  }
}
```

### GitHub

`researcher` uses the [GitHub CLI](https://cli.github.com). Install `gh` and sign in with `gh auth login`. It is told to run only commands that read, such as `gh search` and `gh release view`. OpenCode enforces that; Claude Code gives it all of Bash, under your own permission rules.

<details>
<summary>Let <code>researcher</code> work without prompts in Claude Code</summary>

Claude Code asks before it uses web and MCP tools and may ask before `gh` commands, and a plugin cannot grant them. Add this to `~/.claude/settings.json`. The rules apply to the whole session:

```json
{
  "permissions": {
    "allow": [
      "WebSearch",
      "WebFetch",
      "mcp__plugin_dreams_context7__*",
      "mcp__plugin_dreams_exa__*",
      "Bash(gh --help)",
      "Bash(gh help *)",
      "Bash(gh search *)",
      "Bash(gh release list *)",
      "Bash(gh release view *)",
      "Bash(gh issue list *)",
      "Bash(gh issue view *)",
      "Bash(gh pr list *)",
      "Bash(gh pr view *)",
      "Bash(gh pr diff *)",
      "Bash(gh pr checks *)",
      "Bash(gh repo list *)",
      "Bash(gh repo view *)",
      "Bash(gh repo read-dir *)"
    ]
  }
}
```

</details>

## Development

Requires Node.js 22.18 or later. `validate` also needs the `claude` CLI.

```sh
git clone https://github.com/denisdasilvarocha/skills.git
cd skills
npm ci
npm run typecheck
npm test
npm run validate
```

Try local changes in Claude Code for one session, without installing:

```sh
claude --plugin-dir .
```

In OpenCode, add the absolute path of the clone to `plugins` in `~/.config/opencode/opencode.json`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": ["/absolute/path/to/skills"]
}
```

How each harness loads the files:

| Component               | Claude Code                                 | OpenCode                                               |
| ----------------------- | ------------------------------------------- | ------------------------------------------------------ |
| Skills, agents          | Directly                                    | [`src/index.ts`](src/index.ts), through the plugin API |
| MCP servers             | [`plugin.json`](.claude-plugin/plugin.json) | [`src/mcp-servers.ts`](src/mcp-servers.ts)             |
| Main agent instructions | [`SessionStart` hook](hooks/hooks.json)     | [`src/index.ts`](src/index.ts)                         |

To release, set the same `version` in `.claude-plugin/plugin.json`, `package.json` and `package-lock.json`. Claude Code users get updates only when it changes.

## Contributing

### Add a skill

Create `skills/<name>/SKILL.md` with `name` and `description`, and a short `skills/<name>/README.md` with its usage and examples.

### Add an agent

Create `agents/<name>.md`. Restrict it for each harness separately:

```yaml
---
name: reviewer
description: Reviews code changes for bugs and missing tests.
model: haiku # Claude Code
effort: low # Claude Code
opencode-model: opencode-go/deepseek-v4.1-flash#high # OpenCode, effort after the hash
tools: Read, Grep, Glob # Claude Code
permissions: # OpenCode
  - action: edit
    resource: "*"
    effect: deny
---
```

Without a model, OpenCode uses the main agent's.

> [!WARNING]
> OpenCode ignores `tools`, and Claude Code ignores `permissions`. An agent with only one of them is unrestricted in the other harness.

### Add an MCP server

Define it once per harness, under the same name. `npm test` fails if the names differ.

Claude Code, in [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json) ([docs](https://code.claude.com/docs/en/mcp)):

```json
{
  "mcpServers": {
    "local": { "command": "npx", "args": ["-y", "example-mcp-server"] },
    "remote": { "type": "http", "url": "https://example.com/mcp" }
  }
}
```

OpenCode, in [`src/mcp-servers.ts`](src/mcp-servers.ts) ([docs](https://opencode.ai/docs/mcp-servers/)):

```ts
export const mcpServers: Record<string, Mcp.ServerConfig> = {
  local: { type: "local", command: ["npx", "-y", "example-mcp-server"] },
  remote: { type: "remote", url: "https://example.com/mcp" },
};
```

Claude Code servers belong in `plugin.json` and not in a root `.mcp.json`, which Claude Code would also load as project config whenever this repository is open.

## License

[MIT](LICENSE). Some parts are adapted from other projects under their own licenses: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
