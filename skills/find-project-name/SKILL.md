---
name: find-project-name
description: Use before suggesting a name for a project, app, library, CLI, or repository. Not for naming variables, files, or branches.
---

# Find Project Name

Recommend names from the user's description of what they are building. No description: ask what it does.

## Style

One lowercase word, usually 3-12 letters and 1-2 syllables, easy to say and type. It hints at what the project does or how using it feels:

| Source           | Name    | Project                                                   |
| ---------------- | ------- | --------------------------------------------------------- |
| Sound            | `ding`  | Toast notification library                                |
| Clipped spelling | `tinkr` | Lua framework for World of Warcraft rotations and scripts |
| Action           | `snag`  | Screenshot tool                                           |
| Object           | `crumb` | Request tracing library                                   |
| Animal           | `mole`  | System cleaner that digs through your files for junk      |
| Effect           | `hush`  | CLI that mutes noisy logs                                 |

```text
Bad: NotifyHub, toast-kit, toastify, notifly, LuaForge
```

- Draw candidates from several sources. Clip a spelling only if it still reads aloud correctly, in at most 2 names per list.
- Skip names of well-known projects in the same field and words with an offensive meaning.
- Check availability (package registry, GitHub, domain) only when asked. Never call a name available without checking.

## Output

8 names, best first, then the pick. For "a CLI that finds and deletes unused files":

```markdown
- `moth`: quietly eats what you forgot in the closet
- `husk`: the empty shell left behind
- `cull`: removes the weak ones
- `dregs`: what's left at the bottom
- ...

Pick: `moth`. Short, visual, and it does what the tool does.
```

On feedback, return a new list in the direction the user liked, without repeats.
