# dreams-retrospective

Find what past sessions show about this plugin and your global `AGENTS.md` or `CLAUDE.md`: repeated errors, your corrections, wasted tokens and rules that do nothing. Then fix what you pick.

## Usage

The agent loads it by itself when you ask to improve the plugin from past sessions. Start it from a clone of this repository. To start it yourself:

```text
/dreams-retrospective
```

It covers the last 30 days of Claude Code and OpenCode sessions, whichever of the two you run it in. Claude Code deletes transcripts after 30 days by default.

## Examples

```text
/dreams-retrospective
/dreams-retrospective last 7 days, only the researcher agent
/dreams-retrospective only cut tokens that load in every session
```

It reports first and asks which findings to apply:

```text
1. agents/researcher.md: state that `read-code` accepts at most 200 lines
   33 errors in 18 sessions, e.g. ses_ab12:25 | +15 tokens per run
Dropped: 9 one-project, 3 already fixed, 2 temporary
```

It never commits, so you can review everything with `git diff`. Changes to your global files are outside the repository and do not show up there.

## Scripts

`scripts/sessions.py` needs Python 3.9 or later and no packages. It only reads your sessions. Run it from this directory:

```sh
scripts/sessions.py errors --days 7
scripts/sessions.py weight --plugin ../..
```

It masks common secret formats, but its output still contains your prompts and paths. Token counts for files are estimates: characters divided by 4.

## More

Full instructions: [SKILL.md](SKILL.md)