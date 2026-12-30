# dreams-retrospective

Find what past sessions show about this plugin and your global `AGENTS.md` or `CLAUDE.md`: repeated errors, your corrections, skills and agents that were missed or misused, broken rules, wasted tokens and time, and security gaps. Then fix what you pick.

## Usage

Runs only when you invoke it. Start it from a clone of this repository:

```text
/dreams-retrospective
```

It covers the last 30 days of Claude Code and OpenCode sessions from all your projects, whichever of the two you run it in and wherever you start it. To limit it to one project, name that project. Claude Code deletes transcripts after 30 days by default.

## Examples

```text
/dreams-retrospective
/dreams-retrospective last 7 days, only the researcher agent
/dreams-retrospective only sessions from ~/code/shop
/dreams-retrospective only cut tokens that load in every session
/dreams-retrospective were skills and agents used when they should be?
/dreams-retrospective security audit of the plugin
```

It reports first and asks which findings to apply:

```text
1. [security] agents/helper.md:9: remove `Write`, unused in 40 runs
2. [use] skills/create-pr: missed in 5 of 11 sessions that ran `gh pr create`, e.g. ses_ab12:80
   Change: name `gh pr create` in the description | +4 tokens per session
Dropped: 9 one-project, 3 already fixed, 2 temporary
```

It never commits, so you can review everything with `git diff`. Changes to your global files are outside the repository and do not show up there.

## Scripts

`scripts/sessions.py` needs Python 3.9 or later and no packages. It only reads your sessions. Run it from this directory:

```sh
scripts/sessions.py errors --days 7
scripts/sessions.py weight --plugin ../..
scripts/sessions.py match '^(shell|Bash) .*gh pr create' --needs create-pr
```

It masks common secret formats, but its output still contains your prompts and paths. Token counts for files are estimates: characters divided by 4.

## More

Full instructions: [SKILL.md](SKILL.md)