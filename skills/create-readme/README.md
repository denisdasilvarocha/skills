# create-readme

Write or improve a README that shows examples first and contains only facts from the repository.

## Usage

The agent loads it by itself before it creates, edits or reviews a README. To start it yourself:

```text
/create-readme
```

## Examples

```text
/create-readme
/create-readme review the README and fix outdated commands
write a README for packages/cli
```

Descriptions become examples:

```text
Before: The tool can convert files to many different formats easily.
After:  `mdconv notes.md --to pdf`  →  `notes.pdf`
```

It asks which badges you want and whether to add a banner or logo, runs the safe local commands it documents, and asks before it deletes a section.

## More

- Full instructions: [SKILL.md](SKILL.md)
- Complete sample README: [references/example.md](references/example.md)
- Banner and logo rules: [references/banner.md](references/banner.md)
