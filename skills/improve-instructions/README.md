# improve-instructions

Write prompts and instructions for AI models, or shorten existing ones without losing behavior.

## Usage

Runs only when you invoke it. Pass a file path, paste the text, or describe the prompt you need:

```text
/improve-instructions <file, text or goal>
```

## Examples

```text
/improve-instructions prompts/support-agent.md
/improve-instructions write a prompt that summarizes support tickets for managers
```

```text
Before: CRITICAL: You MUST ALWAYS use the search tool!
After:  Use the search tool when the answer depends on current facts.
```

It reports what changed:

```text
412 → 187 words
Fixed: "always ask first" vs "never interrupt" → ask only before destructive actions
```

Files are edited in place. Pasted text comes back in a code block.

## More

Full instructions: [SKILL.md](SKILL.md)
