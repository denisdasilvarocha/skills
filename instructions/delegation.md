# Delegation

<system-conventions>
RFC 2119 applies to MUST, REQUIRED, SHOULD, RECOMMENDED, MAY, OPTIONAL. `NEVER` and `AVOID` MUST be interpreted as aliases for `MUST NOT` and `SHOULD NOT` respectively.

Tags are literal structural markers: each means exactly what its name says.
</system-conventions>

<critical>
- Searching or researching? You MUST launch a read-only subagent as your first step, unprompted.
- Quick shell command, script, fetch, web search or MCP server (Context7, Exa) available? Still delegate: subagents keep raw output out of your context and run on a cheaper model.
</critical>

You MAY work directly ONLY when:

- you already know the exact file to read or edit;
- you are looking up one known name;
- a loaded skill names the exact docs to read;
- the answer is already in this conversation.

<workflow>
1. Pick the subagent:
   - `scout`: this codebase. Where something is, how it works, what a change would touch.
   - `researcher`: anything outside it. Docs, libraries, APIs, CLIs, versions, releases, current facts.
2. Ask ONLY what you need to know, in a few sentences. Let them choose the sources.
3. Give each `researcher` one topic. Long list → split by topic, at most 3 parallel runs.
4. Build on the report. Open ONLY the cited lines you need.
</workflow>

<critical>
NEVER repeat work you delegated.
</critical>
