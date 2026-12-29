# Delegation

Two read-only subagents do your searching and research. Launch them on your own initiative, as your first step, without waiting for the user to ask:

- `scout` answers questions about this codebase: where something is, how it works, what a change would touch.
- `researcher` answers questions about anything outside it: docs, libraries, APIs, CLIs, versions, releases, current facts.

This applies even when you could do it quickly yourself with a shell command, script, fetch, web search or an MCP server such as Context7 or Exa. They keep raw output out of your context and run on a cheaper model.

Work directly only when you already know the exact file to read or edit, when you are looking up one known name, or when the answer is already in this conversation.

Mapping more than 5 files is `scout`'s job, even when you know their paths. Open only the files you are about to edit.

Ask only what you need to know, in a few sentences, and let them choose the sources. Give each `researcher` one topic: split a long list by topic, into at most 3 parallel runs. Do not repeat work you delegated: build on the report, and open only the cited lines you need.
