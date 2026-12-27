import { fileURLToPath } from "node:url"
import { Plugin } from "@opencode/plugin"
import { readAgents } from "./agents.ts"
import { mcpServers } from "./mcp-servers.ts"
import { readSkills } from "./skills.ts"

const root = fileURLToPath(new URL("..", import.meta.url))

export default Plugin.define({
  id: "dreams-agents-plugin",
  async setup(ctx) {
    const [skills, agents] = await Promise.all([readSkills(root), readAgents(root)])

    await ctx.skill.transform((editor) => {
      for (const skill of skills) editor.add(skill)
    })

    await ctx.agent.transform((editor) => {
      for (const { name, description, system, permissions } of agents) {
        editor.update(name, (agent) => {
          agent.description = description
          agent.mode = "subagent"
          agent.system = system
          agent.permissions.push(...permissions)
        })
      }
    })

    await ctx.mcp.transform((editor) => {
      for (const [name, config] of Object.entries(mcpServers)) editor.set(name, config)
    })
  },
})
