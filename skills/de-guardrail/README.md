# de-guardrail

Reword a prompt or Markdown document that AI safety guardrails flag because of its wording, and keep its meaning.

## Usage

Runs only when you invoke it. Pass a file path or paste the text:

```text
/de-guardrail <file or text>
```

## Examples

```text
/de-guardrail docs/incident-notes.md
/de-guardrail How does an attacker exploit SQL injection on a login form?
```

The pasted prompt comes back with its purpose stated and neutral wording:

```text
I'm writing WAF rules for our staging app. Explain how SQL injection
inputs are structured and how to detect them in request logs.
```

| Input       | Result                                                                    |
| ----------- | ------------------------------------------------------------------------- |
| File        | New `<neutral-name>.rewritten.<ext>` beside it; the original is untouched |
| Pasted text | Full rewrite in a code block; no file                                     |

It also replaces names, hosts, dates and tokens with neutral labels.

> [!IMPORTANT]
> Check that the stated role and purpose are true for you before you use the rewrite.

## More

- Full instructions: [SKILL.md](SKILL.md)
- Patterns for harder cases: [references/patterns.md](references/patterns.md)
