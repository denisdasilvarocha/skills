# create-agents-md

Write or tidy a repository's root `AGENTS.md`, keeping only lines an agent would otherwise miss or get wrong.

## Usage

Runs only when you invoke it:

```text
/create-agents-md
```

## Examples

```text
/create-agents-md
/create-agents-md our AGENTS.md is outdated, update it
```

What stays and what goes:

```text
Keep: Never edit `src/gen/`; change `schema.graphql`, run `vp run codegen`.
Cut:  Use 2-space indentation.    (formatter does it)
Cut:  Write clean, tested code.   (generic)
```

You get the edited file, the list of cut lines, and the rules a linter or hook could enforce instead.

> [!WARNING]
> Updating an existing file also cuts hand-written lines without asking. Commit it first, so you can restore any you want back.

## More

Full instructions: [SKILL.md](SKILL.md)
