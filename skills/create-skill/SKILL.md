---
name: create-skill
description: Use before creating, editing, or reviewing a SKILL.md or skill description.
---

# Create Skill

Create skills that give agents useful, non-obvious guidance without constraining unrelated work.

## Principles

**Concise and token-efficient.** Every loaded token costs context. Use the fewest tokens that preserve behavior and outcome:

- Keep a sentence only if removing it would change the agent's decisions or output.
- Say each thing once. No preamble, filler, hedging, recaps, or motivation the agent doesn't need to act.
- Prefer terse imperative bullets over prose; fragments are fine.
- Omit what a capable agent already knows: generic advice, standard tool usage, speculative edge cases.
- Never cut real constraints, invariants, triggers, exact commands, paths, or authorization boundaries.
- When condensing an existing skill, list its behaviors first and confirm each survives.

```text
Before: It is important to always make sure that you run the test suite before you consider the task to be finished, since this helps catch regressions.
After:  Run `npm test` before finishing.
```

**Show, don't tell.** Agents follow shown examples more reliably than described rules. Wherever behavior can be shown, show it: code, commands, input → output, before/after, good/bad, a filled-in template. Keep examples minimal, representative, and correct; add a one-line rule only when the example alone is ambiguous.

```text
Tell: Commit messages should use imperative mood, start with a lowercase type and scope, and keep the subject short.
Show: Commit messages: `fix(auth): reject expired tokens`
```

**Preserve user intent and scope.** Support the requested task; don't replace the user's chosen product, expand the assignment, modify unrelated configuration, or imply permission for extra external actions. Don't turn an example, past failure, or personal preference into a universal rule. Approval to complete a task doesn't expand scope or execution permissions. For retrying or externally mutating workflows, define a stopping condition proportional to risk.

```markdown
Retry a failed deploy at most 2 times, then stop and report the error.
```

**Match specificity to risk.** Open-ended work: describe outcome and decision criteria; leave the approach to the model. Preferred shape: offer examples or configurable scripts. Fixed steps, deterministic scripts, absolute language, narrow parameters: only where deviation causes a concrete problem (correctness, safety, permissions, fragile workflow). Preserve non-obvious operational invariants; distinguish requirements from optional recommendations or local conventions; don't restate policies enforced elsewhere.

```markdown
Open-ended: Write a summary a new teammate can act on.
Fragile: Run `scripts/migrate.py --dry-run` first; apply only if it exits 0.
```

**Cheap, precise discovery.** Name and description are visible before loading. Name the agent's own action that must trigger the skill, plus keywords that identify relevant tasks; add exclusions only to prevent likely misrouting. No catchalls. Keep skills self-contained; reference another skill or tool only when the workflow requires it and it exists in the target environment. Specialized review, hardening, or audit skills apply when requested or genuinely needed, not whenever work touches the subject.

**Progressive disclosure.**

1. Name + description: visible during selection → short, discriminating.
2. `SKILL.md` body: loaded when the skill applies → shared purpose, essential workflow, real constraints, routing.
3. Resources: read or run only when the current task needs them → mode-specific guidance, schemas, examples, procedures.

Keep the entrypoint as short as the task permits; a size limit is not a target. Move conditional detail into references when it improves clarity or context use. Simple skills need no router or extra files.

## Anatomy

```text
skill-name/
|-- SKILL.md      Required: YAML frontmatter (name, description) + body
|-- scripts/      Optional executable helpers
|-- references/   Optional docs loaded as needed
`-- assets/       Optional files used in output
```

Create only what the workflow needs: no speculative directories, placeholders, examples, README, install guide, changelog, or duplicated quick reference unless a task or packaging requirement calls for it. Preserve supported optional frontmatter, such as existing `metadata`.

- **scripts/**: logic otherwise rewritten repeatedly, or where deterministic execution improves reliability: repeated transforms, reliable API operations, data processing. E.g. `scripts/rotate_pdf.py`. Run new or changed scripts to verify. Agents can usually run them without reading them; inspect only to patch or adapt.
- **references/**: context-specific docs: schemas, API docs, policies, format-specific procedures, substantial examples. E.g. `references/schema.md`, `references/policies.md`, `references/api_docs.md`. Link each from `SKILL.md` or another resource, stating when to read it. One source of truth; don't duplicate the entrypoint. No copied manuals, exhaustive catalogs, or generic tutorials. Large references: add search terms or a short contents section. Before removing existing resources, inspect their callers and purpose.
- **assets/**: files for output, not instructions: templates, images, fonts, boilerplate. E.g. `assets/logo.png`, `assets/slides.pptx`, `assets/font.ttf`, `assets/frontend-template/`. Don't load as instructions unless the task requires inspecting them.

### Routing Example

Multi-mode skill: keep shared guidance and mode selection in `SKILL.md`, one reference per mode, load only the chosen one:

```text
cloud-deploy/
|-- SKILL.md
`-- references/
    |-- aws.md
    |-- gcp.md
    `-- azure.md
```

User picks AWS → read only `references/aws.md`. Same pattern for domains or deliverable types. A short skill can route only advanced operations:

```markdown
## Documents

Handle ordinary edits directly.

- For tracked changes, read [references/redlining.md](references/redlining.md).
- For document internals, read [references/ooxml.md](references/ooxml.md).
```

Illustrations, not required structure. No routing layer when there is nothing to route.

## Create or Update

Scale effort to the request: a complex new skill may need use cases, resources, init, writing, validation; a narrow update needs a focused edit and validation.

- Ask clarifying questions only when missing info matters and can't be inferred. If the task is clearly explained, proceed without requesting examples.
- Location: respect the user's; otherwise the target agent's standard skills directory.
- Resources: for new or substantially revised skills, consider real requests; add resources only when concrete benefit justifies them:
  - Repeated PDF transformation → `scripts/rotate_pdf.py`
  - App-building workflow → `assets/frontend-template/`
  - Data analysis → `references/schema.md` to avoid rediscovering table relationships

### Invocation

Keep automatic discovery unless the user explicitly asks for explicit-only; ask only when genuinely unclear and it matters. Preserve an existing skill's invocation policy unless asked to change it. Explicit-only:

```yaml
disable-model-invocation: true
```

Its description is for the user only: one sentence on what it does, no triggers.

Don't infer explicit-only from sensitive operations or required approvals: keep the skill discoverable and require authorization right before the actual mutation:

```markdown
Draft the release notes. Ask for approval before running `gh release create`.
```

### Naming

Lowercase letters, digits, hyphens; under 64 chars; short and action-oriented; namespace by tool or domain when it aids discovery; folder name = skill name.

```text
Good: rotate-pdf, gh-address-comments, deploy-aws
Bad:  PDF_Tools, my-helpful-skill-for-documents, misc
```

### Initialize

`scripts/` here and under Validate is in this skill's directory, not the working directory.

```bash
python3 scripts/init_skill.py <skill-name> --path <output-directory> [--resources scripts,references,assets] [--examples]
```

```bash
python3 scripts/init_skill.py my-skill --path <skills-directory>
python3 scripts/init_skill.py my-skill --path <skills-directory> --resources references
```

Creates the directory and a concise `SKILL.md` starter; resource dirs and example files only when requested. Request only needed resources. Use `--examples` only when placeholders help; replace or remove them before finishing. Never re-initialize an existing skill.

### Write

`description`: usually one sentence, under 160 characters:

1. `Use before <the agent's first concrete action>`: a command, file edit, or access it is about to make. This also triggers mid-task, when the user never names the topic.
2. Optional `(<keywords>)` when tasks don't name the tool, e.g. `run the tests` → `vp`.
3. Optional boundary for likely misrouting: `Not for ...`.

Skip what the skill does; the name and body cover it. Write it without quotes and avoid `: ` inside it, which breaks unquoted YAML.

```yaml
# Good
description: Use before reading, creating, or editing a PDF file (text extraction, forms, merging).

# Poor
description: Helps with PDFs.
description: Extracts text from PDFs. Use when working with PDF documents.
```

Body: only what another agent instance needs to do the task well: outcome, non-obvious context, real constraints, relevant references or tools. Show formats, commands, and expected output as examples. Preserve the user's explicit choices and authorization boundaries. Don't prescribe structure, process, or step count the task doesn't need.

### Validate and Iterate

```bash
python3 scripts/quick_validate.py <path/to/skill-folder>
```

Checks only frontmatter, naming, and leftover TODO placeholders. Also check:

- Description triggers as intended: try a few prompts that should trigger it and near-misses that shouldn't.
- Description stays discriminating; instructions preserve user intent; references are discoverable; scripts work.
- Token pass: reread every line of `SKILL.md` and references; cut or tighten anything whose removal leaves behavior and outcome unchanged.
- Show pass: replace prose describing a format, command, or output with an example of it.

When testing is warranted, verify observable behavior or meaningful invariants, not wording, headings, or regex matches. Iterate from real usage or demonstrated failures; prefer narrow corrections over accumulating universal rules.

## Forward-Testing

Use an independent subagent pass only when complexity or risk makes behavioral validation worthwhile and delegation is available and authorized. Ordinary creation or small edits don't need it.

Give a realistic user request, the skill, and minimum raw artifacts. Withhold the intended answer, suspected bug, proposed fix, and prior conclusions unless the evaluation needs them:

```text
Use the skill-name skill at /path/to/skill-name to complete this realistic request.
```

- Scope to permitted resources and side effects; use an isolated temp workspace so artifacts don't enter the working tree or contaminate later runs.
- Ask approval if it needs extra authorization, touches live production, or costs substantial time or money.
- Review the actual outcome and artifacts; change only what observed behavior supports.
