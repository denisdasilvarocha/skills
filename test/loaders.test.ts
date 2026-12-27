import assert from "node:assert/strict"
import { readFile } from "node:fs/promises"
import path from "node:path"
import { test } from "node:test"
import { readAgents } from "../src/agents.ts"
import { mcpServers } from "../src/mcp-servers.ts"
import { readSkills } from "../src/skills.ts"

const root = path.resolve(import.meta.dirname, "..")

test("loads the hello skill", async () => {
  const skill = (await readSkills(root)).find(({ id }) => id === "hello")
  assert.equal(skill?.autoinvoke, true)
  assert.ok(skill?.content)
})

test("reviewer agent cannot edit files or run commands", async () => {
  const reviewer = (await readAgents(root)).find(({ name }) => name === "reviewer")
  const denied = reviewer?.permissions.filter(({ effect }) => effect === "deny").map(({ action }) => action)
  assert.deepEqual(denied, ["edit", "shell", "subagent"])
})

test("both harnesses define the same MCP servers", async () => {
  const manifest = JSON.parse(await readFile(path.join(root, ".claude-plugin/plugin.json"), "utf8"))
  assert.deepEqual(Object.keys(mcpServers).sort(), Object.keys(manifest.mcpServers).sort())
})
