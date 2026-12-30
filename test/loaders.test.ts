import assert from "node:assert/strict"
import { execFileSync } from "node:child_process"
import { readdir, readFile } from "node:fs/promises"
import path from "node:path"
import { test } from "node:test"
import matter from "gray-matter"
import { readAgents } from "../src/agents.ts"
import plugin from "../src/index.ts"
import { mcpServers } from "../src/mcp-servers.ts"
import { readSkills } from "../src/skills.ts"

const root = path.resolve(import.meta.dirname, "..")
const manifest = JSON.parse(await readFile(path.join(root, ".claude-plugin/plugin.json"), "utf8"))

test("loads every skill directory under its own name", async () => {
  const entries = await readdir(path.join(root, "skills"), { withFileTypes: true })
  const directories = entries.filter((entry) => entry.isDirectory()).map(({ name }) => name)
  const skills = await readSkills(root)
  assert.deepEqual(skills.map(({ id }) => id).sort(), directories.sort())
  for (const { id, name, content } of skills) {
    assert.equal(name, id)
    assert.ok(content)
  }
})

test("disable-model-invocation turns off autoinvoke", async () => {
  const skills = await readSkills(root)
  assert.equal(skills.find(({ id }) => id === "create-commit")?.autoinvoke, true)
  assert.equal(skills.find(({ id }) => id === "maintain-project")?.autoinvoke, false)
})

test("both harnesses define the same MCP servers", () => {
  type ClaudeServer = { type?: string; command?: string; args?: string[] }
  const claude = Object.entries<ClaudeServer>(manifest.mcpServers).map(([name, { type, command, args = [], ...rest }]) => [
    name,
    command ? { type: "local", command: [command, ...args], ...rest } : { type: "remote", ...rest },
  ])
  assert.deepEqual(mcpServers, Object.fromEntries(claude))
})

test("both harnesses inject every instructions file into the main agent", async () => {
  const { hooks } = JSON.parse(await readFile(path.join(root, "hooks/hooks.json"), "utf8"))
  const claude = execFileSync("sh", ["-c", hooks.SessionStart[0].hooks[0].command], {
    encoding: "utf8",
    env: { ...process.env, CLAUDE_PLUGIN_ROOT: root },
  })

  const build = { id: "build", mode: "primary", hidden: false, instructions: "", permissions: [] }
  const editor = {
    list: () => [build],
    update: (id: string, change: (agent: object) => void) => change(id === "build" ? build : { permissions: [] }),
  }
  const ignore = { transform: async () => {} }
  const agent = { transform: async (change: (value: typeof editor) => void) => change(editor) }
  await plugin.setup({ skill: ignore, mcp: ignore, agent } as unknown as Parameters<typeof plugin.setup>[0])

  for (const file of await readdir(path.join(root, "instructions"))) {
    const content = await readFile(path.join(root, "instructions", file), "utf8")
    assert.ok(claude.includes(content), `Claude Code misses ${file}`)
    assert.ok(build.instructions.includes(content), `OpenCode misses ${file}`)
  }
})

const writeTools = ["Edit", "Write", "NotebookEdit", "PowerShell", "Agent"]

for (const { name } of await readAgents(root)) {
  test(`${name} is read-only in both harnesses`, async () => {
    const { data } = matter(await readFile(path.join(root, `agents/${name}.md`), "utf8"))
    const tools: string[] = Array.isArray(data.tools) ? data.tools : data.tools.split(", ")
    assert.ok(tools.length)
    assert.deepEqual(tools.filter((tool) => writeTools.includes(tool)), [])
    assert.equal(tools.includes("Bash"), name === "researcher")

    const agent = (await readAgents(root)).find((agent) => agent.name === name)
    assert.deepEqual(agent?.permissions[0], { action: "*", resource: "*", effect: "deny" })
    const allowed = agent.permissions.filter(({ effect }) => effect !== "deny").map(({ action }) => action)
    assert.deepEqual(allowed.filter((action) => ["*", "edit", "execute", "subagent"].includes(action)), [])
    assert.equal(allowed.includes("shell"), name === "researcher")
  })

  test(`${name} runs on its pinned model and effort in both harnesses`, async () => {
    const { data } = matter(await readFile(path.join(root, `agents/${name}.md`), "utf8"))
    assert.equal(data.model, "haiku")
    assert.equal(data.effort, "low")
    assert.equal(data["opencode-model"], "opencode-go/deepseek-v4.1-flash#high")
  })
}

test("researcher can use the same MCP tools in both harnesses", async () => {
  const { data } = matter(await readFile(path.join(root, "agents/researcher.md"), "utf8"))
  const servers = Object.keys(mcpServers)
  const claude = data.tools
    .filter((tool: string) => tool.startsWith("mcp__"))
    .map((tool: string) => tool.replace("mcp__plugin_denisdasilvarocha_", "").replace("__", "_"))
  const opencode = data.permissions
    .map(({ action }: { action: string }) => action)
    .filter((action: string) => servers.some((server) => action.startsWith(`${server}_`)))
  assert.ok(claude.length)
  assert.deepEqual(opencode.sort(), claude.sort())
})

test("researcher can run every gh command and nothing else in the shell in OpenCode", async () => {
  const researcher = (await readAgents(root)).find(({ name }) => name === "researcher")
  assert.ok(researcher)
  const rules = researcher.permissions.filter(({ action }) => action === "shell")
  assert.deepEqual(rules, [{ action: "shell", resource: "gh *", effect: "allow" }])
})

test("both manifests carry the same version", async () => {
  const { version } = JSON.parse(await readFile(path.join(root, "package.json"), "utf8"))
  assert.equal(manifest.version, version)
})

test("the README lists every skill under the way it loads", async () => {
  const readme = await readFile(path.join(root, "README.md"), "utf8")
  const [automatic, manual] = readme.split("These run only when you invoke them:")
  assert.ok(manual)
  const listed = (section: string) => [...section.matchAll(/^\| \[`([^`]+)`\]\(skills\/\1\/README\.md\)/gm)].map(([, name]) => name).sort()
  const skills = await readSkills(root)
  const named = (autoinvoke: boolean) => skills.filter((skill) => skill.autoinvoke === autoinvoke).map(({ id }) => id as string).sort()
  assert.deepEqual(listed(automatic), named(true))
  assert.deepEqual(listed(manual), named(false))
})

test("the banner shows every skill", async () => {
  const banner = await readFile(path.join(root, ".github/banner/index.html"), "utf8")
  const list = banner.match(/const SKILLS = \[([^\]]*)\]/)?.[1] ?? ""
  const shown = [...list.matchAll(/"([^"]+)"/g)].map(([, name]) => name).sort()
  assert.deepEqual(shown, (await readSkills(root)).map(({ id }) => id as string).sort())
})

for (const { id, description, autoinvoke } of await readSkills(root)) {
  test(`${id} has a README and a description in the house style`, async () => {
    const usage = await readFile(path.join(root, "skills", id, "README.md"), "utf8")
    assert.ok(usage.includes(`/${id}`))
    assert.ok(description)
    assert.ok(description.length <= 160, `${description.length} characters`)
    assert.equal(description.startsWith("Use before "), autoinvoke)
  })
}
