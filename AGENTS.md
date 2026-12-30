# dreams

One plugin for two harnesses, Claude Code and OpenCode v2. Most mistakes here come from changing one side only.

## Commands

- Check every change: `npm run typecheck`, `npm test`, `npm run validate`. There is no CI, linter or formatter.
- `validate` needs the `claude` CLI, and PyYAML for the skill checks. Missing icon and privacy URL notices are expected; only the final result counts.
- One test: `node --test --test-name-pattern="same MCP servers" test/loaders.test.ts`
- Try it in Claude Code: `claude --plugin-dir .`
- Check one skill: `python3 skills/create-skill/scripts/quick_validate.py skills/<name>`. It rejects unknown frontmatter keys and broken links; the tests do not.

## How each harness loads files

- Claude Code reads `skills/`, `agents/`, `.claude-plugin/plugin.json` and `hooks/hooks.json` directly. It never runs `src/`.
- OpenCode runs `src/index.ts`, which registers everything through the plugin API. It ignores `plugin.json` and `hooks/`.
- `instructions/delegation.md` and `instructions/adhd.md` are injected into every main agent: by the `SessionStart` hook in Claude Code, by `src/index.ts` in OpenCode.

## Keep in sync

- **MCP servers**: `.claude-plugin/plugin.json` and `src/mcp-servers.ts`. Do not add a root `.mcp.json`: Claude Code would also load it as this repo's project config.
- **Agent access**: `tools` applies only to Claude Code, `permissions` only to OpenCode. An agent with only one is unrestricted in the other. Put the `*` deny first in `permissions`, then the allows.
- **MCP tool names in agents**: `mcp__plugin_denisdasilvarocha_<server>__<tool>` in `tools`, `<server>_<tool>` in `permissions`. `*` as the tool grants the whole server.
- **`researcher` shell access**: OpenCode enforces the `shell` rules in `agents/researcher.md`. Claude Code ignores command patterns in `tools`, so there only the prompt limits it. In both, `gh` can also write: only the prompt keeps it to reading.
- **Agent models**: `model` and `effort` for Claude Code, `opencode-model` (`provider/model#effort`) for OpenCode. Tests pin the values.
- **New agents**: the tests require every agent to be read-only on the pinned model. Exempt one that must write in `test/loaders.test.ts`.
- **README**: it covers the skills; the plugins get only a short warning and the install commands. Its tables say what each skill does and how, in a few simple words. Update them when you change a skill. The banner lists every skill too: edit `SKILLS` in `.github/banner/index.html`, then render it with `hyperframes render --format png-sequence -f 25 -o <frames>` and `img2webp -loop 0 -lossless -min_size -d 40 <frames>/*.png -o .github/assets/banner.webp`.
- **Skill READMEs**: every skill has a short `README.md` for users, with usage and examples. Update it when the skill's behavior changes. Do not link it from `SKILL.md`.

## Skills

- Create new skills under `skills/`.
- Before you create, edit, condense or review a skill, load `create-skill` (`skills/create-skill/SKILL.md`) and follow it. Use it as the only guide, not other skills as examples.
- Standalone: everything a skill needs lives in its own folder, with no references to other skills.
- Harness-agnostic: describe the action instead of naming a harness's tool, command, path or feature.
- `name` must equal the directory name. `disable-model-invocation: true` makes a skill manual-only in both harnesses.

## Code

- Node runs the TypeScript directly, with no build step. Use `.ts` import extensions, `import type`, and no enums, namespaces or parameter properties.
- Packages imported by `src/` belong in `dependencies`: OpenCode loads the source.
- Never commit an npm or Bun lockfile: with one, Claude Code installs the npm packages for every user, though only OpenCode needs them.

## Release

Every time you commit changes, bump the patch version once, without asking: `0.5.0` → `0.5.1`. Bump minor or major only when the user asks.

Commit the changes first. Then set the same `version` in `.claude-plugin/plugin.json` and `package.json`, commit as `chore: release X.Y.Z`, and push everything together. Claude Code users get updates only when the version changes.
