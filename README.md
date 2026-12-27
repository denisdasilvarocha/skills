# dreams-agents-plugin

One repository, two harnesses: a Claude Code marketplace and plugin that is also an OpenCode v2 plugin. Both load the same skill and agent files.

## Install

### From GitHub

**Claude Code**

```sh
claude plugin marketplace add denisdasilvarocha/dreams-agents-plugin
claude plugin install dreams-agents-plugin@dreams-agents-plugin
```

**OpenCode v2**

```sh
opencode plugin add github:denisdasilvarocha/dreams-agents-plugin#main
```

### From a local clone

Run these commands from the root of the clone. Both harnesses read the files in place, so keep the directory.

**Claude Code** ([docs](https://code.claude.com/docs/en/discover-plugins))

```sh
claude plugin marketplace add ./
claude plugin install dreams-agents-plugin@dreams-agents-plugin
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
  "plugins": ["/absolute/path/to/dreams-agents-plugin"]
}
```

`opencode plugin list` shows it with version `local`.

## What's inside

| Component | Example | Claude Code | OpenCode |
| --- | --- | --- | --- |
| Skill | [`skills/create-commit/SKILL.md`](skills/create-commit/SKILL.md) | `/dreams-agents-plugin:create-commit` | `create-commit` |
| Agent | [`agents/scout.md`](agents/scout.md) | `dreams-agents-plugin:scout` | `scout` |
| Agent | [`agents/researcher.md`](agents/researcher.md) | `dreams-agents-plugin:researcher` | `researcher` |
| MCP servers | [`context7`, `exa`, `github`, `icloud`](#mcp-servers) | [`plugin.json`](.claude-plugin/plugin.json) | [`src/mcp-servers.ts`](src/mcp-servers.ts) |

Claude Code reads these files directly. OpenCode has no marketplace format, so [`src/index.ts`](src/index.ts) registers the skills and agents through its plugin API, along with its own MCP server list.

## Automatic delegation

The main agent launches two read-only agents without being asked:

| Agent | Finds | Sources | Claude Code | OpenCode |
| --- | --- | --- | --- | --- |
| [`scout`](agents/scout.md) | Files, code and project context | Read, grep, glob | `haiku`, low effort | `opencode-go/deepseek-v4.1-flash#low` |
| [`researcher`](agents/researcher.md) | Docs, versions and current facts | Context7, Exa and GitHub, then built-in web search and fetch | `haiku`, low effort | `opencode-go/deepseek-v4.1-flash#low` |

[`instructions/delegation.md`](instructions/delegation.md) tells it when to do so. Claude Code loads that file with a [`SessionStart` hook](hooks/hooks.json), OpenCode through [`src/index.ts`](src/index.ts).

In OpenCode, set `agents.<name>.model` in `opencode.json` to use another model, for example without an OpenCode Go subscription.

Claude Code asks before it uses web and MCP tools, and a plugin cannot grant them. To let `researcher` work without prompts, add this to `~/.claude/settings.json`. The rules apply to the whole session. The `github` rules cover only read tools:

```json
{
  "permissions": {
    "allow": [
      "WebSearch",
      "WebFetch",
      "mcp__plugin_dreams-agents-plugin_context7__*",
      "mcp__plugin_dreams-agents-plugin_exa__*",
      "mcp__plugin_dreams-agents-plugin_github__get_*",
      "mcp__plugin_dreams-agents-plugin_github__list_*",
      "mcp__plugin_dreams-agents-plugin_github__search_*",
      "mcp__plugin_dreams-agents-plugin_github__issue_read",
      "mcp__plugin_dreams-agents-plugin_github__pull_request_read"
    ]
  }
}
```

## MCP servers

| Server | Transport | Setup |
| --- | --- | --- |
| [`context7`](https://context7.com/docs/howto/oauth) | Remote | Sign in with OAuth |
| [`exa`](https://exa.ai/docs/get-started/exa-mcp) | Remote | Sign in with OAuth |
| [`github`](https://github.com/github/github-mcp-server) | Remote | Set `GITHUB_PERSONAL_ACCESS_TOKEN` to a [personal access token](https://github.com/settings/personal-access-tokens/new) |
| `icloud` | Local | Put `icloud-headless-mcp` on `PATH`, then run its `app-password` and `login` commands |

To sign in, run `/mcp` in Claude Code or `/mcps` in OpenCode and select the server.

GitHub's hosted server accepts OAuth only from clients with their own registered GitHub app, so it uses a token here.

> [!WARNING]
> `icloud` runs with `--access write`: agents can change your mail, calendar, contacts, notes, reminders and files. Use `--access read` in both files to prevent that.

## Add your own

**Skill**: create `skills/<name>/SKILL.md` with `name` and `description`.

**Agent**: create `agents/<name>.md`. Restrict it for each harness separately:

```yaml
---
name: reviewer
description: Reviews code changes for bugs and missing tests.
model: haiku # Claude Code
effort: low # Claude Code
opencode-model: opencode-go/deepseek-v4.1-flash#low # OpenCode, effort after the hash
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

**MCP server**: define it once per harness, under the same name. `vp run test` fails if the names differ.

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
}
```

Claude Code servers belong in `plugin.json` and not in a root `.mcp.json`, which Claude Code would also load as project config whenever this repository is open.

## Development

Requires Node.js 22.18 or later and [Vite+](https://viteplus.dev).

```sh
vp install
vp run typecheck
vp run test
vp run validate
```

Keep `package-lock.json` committed: Claude Code installs the plugin's dependencies only with an npm or Bun lockfile.

Try local changes in Claude Code for one session, without installing:

```sh
claude --plugin-dir .
```

For OpenCode, see [From a local clone](#from-a-local-clone).

To release, raise `version` in both `.claude-plugin/plugin.json` and `package.json`. Claude Code users get updates only when it changes.
