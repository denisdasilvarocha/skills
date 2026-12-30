# create-skill

Create, shorten or review agent skills that load at the right moment and cost few tokens.

## Usage

The agent loads it by itself before it creates, edits or reviews a `SKILL.md`. To start it yourself:

```text
/create-skill <what the skill should do>
```

## Examples

```text
/create-skill rotate and merge PDF files
/create-skill condense skills/deploy-aws without losing behavior
review the description of my release-notes skill
```

Descriptions name the moment to load the skill:

```yaml
# Before
description: Helps with PDFs.

# After
description: Use before reading, creating, or editing a PDF file (text extraction, forms, merging).
```

## Scripts

Run them from this directory. `quick_validate.py` needs PyYAML.

```sh
python3 scripts/init_skill.py rotate-pdf --path ~/my-skills --resources scripts
python3 scripts/quick_validate.py ~/my-skills/rotate-pdf
```

The first creates a starter skill. The second checks frontmatter, naming, links and leftover TODOs, so it fails until you fill in the starter. It takes several skills at once.

A new or rewritten skill also gets a trial run: the same request with and without it, in fresh agents. You get `ready` or `draft`, and what was not tested.

## More

Full instructions: [SKILL.md](SKILL.md)
