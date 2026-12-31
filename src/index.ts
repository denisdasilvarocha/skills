import { readFile } from "node:fs/promises"
import path from "node:path"
import { fileURLToPath } from "node:url"
import { Plugin } from "@opencode/plugin"
import { mcpServers } from "./mcp-servers.ts"
import { readSkills } from "./skills.ts"

const root = fileURLToPath(new URL("..", import.meta.url))

export default Plugin.define({
  id: "dreams",
  async setup(ctx) {
    const [skills, instructions] = await Promise.all([
      readSkills(root),
      readFile(path.join(root, "instructions/adhd.md"), "utf8"),
    ])

    await ctx.skill.transform((editor) => {
      for (const skill of skills) editor.add(skill)
    })

    await ctx.agent.transform((editor) => {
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
