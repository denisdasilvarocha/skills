<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/assets/logo-light.svg">
    <img alt="dreams: crescent moon with two stars" src=".github/assets/logo-light.svg" width="128">
  </picture>
</p>

# dreams

Skills, agents and MCP servers for Claude Code and OpenCode v2, from one repository.

[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-24292f)](https://code.claude.com/docs/en/plugins) [![OpenCode v2 plugin](https://img.shields.io/badge/OpenCode_v2-plugin-24292f)](https://opencode.ai/docs/plugins) [![Node.js 22.18+](https://img.shields.io/badge/Node.js-22.18%2B-24292f)](https://nodejs.org)

## Quick start

**Claude Code**

```sh
claude plugin marketplace add denisdasilvarocha/skills
claude plugin install dreams@dreams
```

**OpenCode v2**

```sh
opencode plugin add github:denisdasilvarocha/skills#main
```

Then sign in to the [MCP servers](#mcp-servers).

## Features

- 15 [skills](#skills) for commits, branches, pull requests, READMEs, dependency upgrades and more
- 2 read-only [agents](#agents), launched without being asked
- 3 [MCP servers](#mcp-servers): `context7`, `exa`, `icloud`
- Same skill and agent files in both harnesses

## Install from a local clone

Both harnesses read the files in place, so keep the directory.

```sh
git clone https://github.com/denisdasilvarocha/skills.git
cd skills
```

**Claude Code** ([docs](https://code.claude.com/docs/en/discover-plugins))

```sh
claude plugin marketplace add ./
claude plugin install dreams@dreams
```

After an edit, run `/reload-plugins` or start a new session.

**OpenCode v2** ([docs](https://opencode.ai/docs/plugins))

`opencode plugin add` accepts only npm and Git packages. Install the dependencies, which OpenCode does not do for local plugins:

```sh
npm ci --omit=dev
```

Then add the absolute path to `plugins` in `~/.config/opencode/opencode.json`, or in a project's `opencode.json` to load it only there:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": ["/absolute/path/to/skills"]
}
```

`opencode plugin list` shows it with version `local`:

```text
ID      VERSION  SOURCE
dreams  local    /absolute/path/to/skills
```

## Usage

| Component | Claude Code             | OpenCode        |
| --------- | ----------------------- | --------------- |
| Skill     | `/dreams:create-commit` | `create-commit` |
| Agent     | `dreams:scout`          | `scout`         |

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

| Skill                                                                 | Use                                                                          |
| --------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| [`create-agents-md`](skills/create-agents-md/README.md)               | Create or edit `AGENTS.md`, `CLAUDE.md` or agent rules                       |
| [`create-interview`](skills/create-interview/README.md)               | Settle every open decision in an idea or plan                                |
| [`create-scaffold-project`](skills/create-scaffold-project/README.md) | Scaffold a working starter for a purpose and stack                           |
| [`de-guardrail`](skills/de-guardrail/README.md)                       | Reword a prompt or document that triggers AI safety guardrails, same meaning |
| [`improve-instructions`](skills/improve-instructions/README.md)       | Write and shorten prompts and instructions                                   |
| [`maintain-project`](skills/maintain-project/README.md)               | Retrospective and maintenance pass on a project                              |

```text
/dreams:create-scaffold-project Rust MCP server with rmcp and mise
```

### Agents

The main agent launches both without being asked:

| Agent                                | Finds                            | Sources                                                                       |
| ------------------------------------ | -------------------------------- | ----------------------------------------------------------------------------- |
| [`scout`](agents/scout.md)           | Files, code and project context  | Read, grep, glob                                                              |
| [`researcher`](agents/researcher.md) | Docs, versions and current facts | Context7, Exa and read-only `gh` commands, then built-in web search and fetch |

[`instructions/delegation.md`](instructions/delegation.md) tells it when to do so.

### Response style

[`instructions/adhd.md`](instructions/adhd.md) shapes the main agent's replies for readers with ADHD: next action first, short numbered steps, no filler. Say `normal mode` to turn it off for the session.

## Configuration

| Setting                                  | Default                                | Description                                                                                   |
| ---------------------------------------- | -------------------------------------- | --------------------------------------------------------------------------------------------- |
| `agents.<name>.model` in `opencode.json` | `opencode-go/deepseek-v4.1-flash#high` | OpenCode model for `scout` or `researcher`. Change it if you have no OpenCode Go subscription |
| `model`, `effort` in [`agents/`](agents) | `haiku`, `low`                         | Claude Code model and effort for `scout` and `researcher`                                     |

### MCP servers

| Server                                              | Transport | Setup                                                                                 |
| --------------------------------------------------- | --------- | ------------------------------------------------------------------------------------- |
| [`context7`](https://context7.com/docs/howto/oauth) | Remote    | Sign in with OAuth                                                                    |
| [`exa`](https://exa.ai/docs/get-started/exa-mcp)    | Remote    | Sign in with OAuth                                                                    |
| `icloud`                                            | Local     | Put `icloud-headless-mcp` on `PATH`, then run its `app-password` and `login` commands |

To sign in, run `/mcp` in Claude Code or `/mcps` in OpenCode and select the server.

> [!WARNING]
> `icloud` runs with `--access write`: agents can change your mail, calendar, contacts, notes, reminders and files. To prevent that, use `--access read` in both [`plugin.json`](.claude-plugin/plugin.json) and [`src/mcp-servers.ts`](src/mcp-servers.ts).

### GitHub

`researcher` uses the [GitHub CLI](https://cli.github.com). Install `gh` and sign in with `gh auth login`. It is told to run only commands that read, such as `gh search` and `gh release view`. OpenCode enforces that; Claude Code gives it all of Bash, under your own permission rules.

### Let `researcher` work without prompts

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

## Development

Requires Node.js 22.18 or later and [Vite+](https://viteplus.dev).

```sh
git clone https://github.com/denisdasilvarocha/skills.git
cd skills
vp install
vp run typecheck
vp run test
vp run validate
```

Try local changes in Claude Code for one session, without installing:

```sh
claude --plugin-dir .
```

For OpenCode, see [Install from a local clone](#install-from-a-local-clone).

How each harness loads the files:

| Component               | Claude Code                                 | OpenCode                                               |
| ----------------------- | ------------------------------------------- | ------------------------------------------------------ |
| Skills, agents          | Directly                                    | [`src/index.ts`](src/index.ts), through the plugin API |
| MCP servers             | [`plugin.json`](.claude-plugin/plugin.json) | [`src/mcp-servers.ts`](src/mcp-servers.ts)             |
| Main agent instructions | [`SessionStart` hook](hooks/hooks.json)     | [`src/index.ts`](src/index.ts)                         |

> [!IMPORTANT]
> Keep `package-lock.json` committed: Claude Code installs the plugin's dependencies only with an npm or Bun lockfile.

To release, raise `version` in both `.claude-plugin/plugin.json` and `package.json`. Claude Code users get updates only when it changes.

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

Define it once per harness, under the same name. `vp run test` fails if the names differ.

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
