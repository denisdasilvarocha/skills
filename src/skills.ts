import { glob, readFile } from "node:fs/promises"
import path from "node:path"
import { Skill } from "@opencode/plugin"
import matter from "gray-matter"
import * as z from "zod/v4"

const Frontmatter = z.object({
  name: z.string(),
  description: z.string(),
  "disable-model-invocation": z.boolean().default(false),
})

export async function readSkills(root: string): Promise<Skill.Info[]> {
  const files = await Array.fromAsync(glob("skills/*/SKILL.md", { cwd: root }))
  return Promise.all(files.map((file) => readSkill(path.join(root, file))))
}

async function readSkill(file: string): Promise<Skill.Info> {
  const { data, content } = matter(await readFile(file, "utf8"))
  const frontmatter = Frontmatter.parse(data)
  return {
    id: Skill.ID.make(path.basename(path.dirname(file))),
    name: Skill.Name.make(frontmatter.name),
    description: frontmatter.description,
    autoinvoke: !frontmatter["disable-model-invocation"],
    path: Skill.Info.fields.path.make(file),
    content: content.trim(),
  }
}
