import { glob, readFile } from "node:fs/promises"
import path from "node:path"
import matter from "gray-matter"
import * as z from "zod/v4"

const Frontmatter = z.object({
  name: z.string(),
  description: z.string(),
  "opencode-model": z.string().optional(),
  permissions: z
    .array(z.object({ action: z.string(), resource: z.string(), effect: z.enum(["allow", "deny", "ask"]) }))
    .default([]),
})

export type AgentDefinition = z.infer<typeof Frontmatter> & { system: string }

export async function readAgents(root: string): Promise<AgentDefinition[]> {
  const files = await Array.fromAsync(glob("agents/*.md", { cwd: root }))
  return Promise.all(files.map((file) => readAgent(path.join(root, file))))
}

async function readAgent(file: string): Promise<AgentDefinition> {
  const { data, content } = matter(await readFile(file, "utf8"))
  return { ...Frontmatter.parse(data), system: content.trim() }
}
