import { readFile } from "node:fs/promises"
import path from "node:path"
import { fileURLToPath } from "node:url"
import { Model, Plugin } from "@opencode/plugin"
import { readAgents } from "./agents.ts"
import { mcpServers } from "./mcp-servers.ts"
import { readSkills } from "./skills.ts"

const root = fileURLToPath(new URL("..", import.meta.url))

export default Plugin.define({
  id: "dreams",
  async setup(ctx) {
    const [skills, agents, delegation, adhd] = await Promise.all([
      readSkills(root),
      readAgents(root),
      readFile(path.join(root, "instructions/delegation.md"), "utf8"),
      readFile(path.join(root, "instructions/adhd.md"), "utf8"),
    ])
    const instructions = `${delegation}\n${adhd}`

    await ctx.skill.transform((editor) => {
      for (const skill of skills) editor.add(skill)
    })

    await ctx.agent.transform((editor) => {
      for (const { name, description, system, permissions, "opencode-model": model } of agents) {
        editor.update(name, (agent) => {
          agent.description = description
          agent.mode = "subagent"
          agent.system = system
          if (model) agent.model ??= Model.Ref.parse(model)
          agent.permissions.push(...permissions)
        })
      }

      for (const { id, mode, hidden } of editor.list()) {
        if (mode === "subagent" || hidden) continue
        editor.update(id, (agent) => {
          const current = agent.instructions
          agent.instructions =
            typeof current === "object"
              ? { ...current, selected: `${current.selected}\n\n${instructions}` }
              : [current, instructions].filter(Boolean).join("\n\n")
        })
      }
    })

    await ctx.mcp.transform((editor) => {
      for (const [name, config] of Object.entries(mcpServers)) editor.set(name, config)
    })
  },
})
