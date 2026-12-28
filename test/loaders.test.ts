import assert from "node:assert/strict"
import { readdir, readFile } from "node:fs/promises"
import path from "node:path"
import { test } from "node:test"
import matter from "gray-matter"
import { readAgents } from "../src/agents.ts"
import { mcpServers } from "../src/mcp-servers.ts"
import { readSkills } from "../src/skills.ts"

const root = path.resolve(import.meta.dirname, "..")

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

test("both harnesses define the same MCP servers", async () => {
  const manifest = JSON.parse(await readFile(path.join(root, ".claude-plugin/plugin.json"), "utf8"))
  assert.deepEqual(Object.keys(mcpServers).sort(), Object.keys(manifest.mcpServers).sort())
})

const writeTools = ["Edit", "Write", "NotebookEdit", "PowerShell", "Agent"]

for (const name of ["scout", "researcher"]) {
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
    .map((tool: string) => tool.replace("mcp__plugin_dreams_", "").replace("__", "_"))
  const opencode = data.permissions
    .map(({ action }: { action: string }) => action)
    .filter((action: string) => servers.some((server) => action.startsWith(`${server}_`)))
  assert.ok(claude.length)
  assert.deepEqual(opencode.sort(), claude.sort())
})

test("researcher can run only read-only gh commands in OpenCode", async () => {
  const researcher = (await readAgents(root)).find(({ name }) => name === "researcher")
  assert.ok(researcher)
  const rules = researcher.permissions.filter(({ action }) => action === "shell")
  const allowed = rules.filter(({ effect }) => effect === "allow").map(({ resource }) => resource)
  assert.ok(allowed.length)
  for (const resource of allowed)
    assert.match(resource, /^gh (--help|(help|search|(release|issue) (list|view)|pr (list|view|diff|checks)|repo (list|view|read-dir)) \*)$/)
  assert.deepEqual(rules.at(-1), { action: "shell", resource: "*>*", effect: "deny" })
})
