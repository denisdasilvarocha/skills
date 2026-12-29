#!/usr/bin/env python3

import argparse
import collections
import re
import sys
from pathlib import Path

from transcripts import CLAUDE_ROOT, CONFIG_HOME, clean, load


def signature(event):
    text = re.sub(r"https?://\S+|(?:~|\.{0,2})/[^\s\"':,)]+", "PATH", event.error[:400])
    text = re.sub(r"\b[0-9a-f]{8,}\b|\b\w*\d\w*\b", "N", text)
    return event.name, clean(text, 90)


def report_errors(sessions, args):
    groups = collections.defaultdict(list)
    for session in sessions:
        for index, event in enumerate(session.events):
            if event.error:
                groups[signature(event)].append((session, index))
    ranked = sorted(
        groups.values(), key=lambda g: (len({s.id for s, _ in g}), len(g)), reverse=True
    )
    shown = [g for g in ranked if len({s.id for s, _ in g}) >= args.min_sessions]
    print(
        f"{sum(map(len, ranked))} errors in {len(ranked)} groups, {len(shown)} in {args.min_sessions}+ sessions"
    )
    for group in shown[: args.limit]:
        session, index = group[0]
        event = session.events[index]
        agents = collections.Counter(s.agent for s, _ in group)
        fixed = next(
            (
                e
                for e in session.events[index + 1 : index + 12]
                if e.name == event.name and not e.error
            ),
            None,
        )
        print(
            f"\n{event.name}: {len(group)}x in {len({s.id for s, _ in group})} sessions, {dict(agents.most_common(4))}"
        )
        print(f"  error: {clean(event.error, 260)}")
        print(f"  input: {clean(event.text, 260)}")
        if fixed:
            print(f"  next success: {clean(fixed.text, 260)}")
        print(f"  ref: {session.id}:{index}")


def report_corrections(sessions, args):
    seen, rows = set(), []
    for session in sessions:
        users = [i for i, e in enumerate(session.events) if e.kind == "user"]
        for index in users[1:] if not session.parent else []:
            text = clean(session.events[index].text, 300)
            if text not in seen:
                seen.add(text)
                rows.append((session, index, text))
    print(
        f"{len(rows)} follow-up user messages, showing {min(len(rows), args.limit)} from {args.offset}"
    )
    for session, index, text in rows[args.offset : args.offset + args.limit]:
        print(
            f"{session.id}:{index} [{','.join(dict.fromkeys(session.skills)) or '-'}] {text}"
        )


def report_match(sessions, args):
    pattern = re.compile(args.regex)
    groups = collections.defaultdict(list)
    for session in sessions:
        used = [i for name, i in session.uses if name == args.needs]
        hits = []
        for index, event in enumerate(session.events):
            text = f"{event.name} {event.text}".lstrip()
            found = (
                event.kind == args.kind and index not in used and pattern.search(text)
            )
            if found:
                hits.append((index, text[max(0, found.end() - 80) : found.end() + 80]))
        if not args.needs:
            verdict = "matched"
        elif not used:
            verdict = "never used"
        elif not hits:
            verdict = "used without a match"
        else:
            verdict = "used first" if used[0] < hits[0][0] else "used too late"
        if hits or used:
            groups[verdict].append((session, hits, used))
    print(
        ", ".join(f"{len(rows)} {verdict}" for verdict, rows in groups.items())
        or "no match"
    )
    for verdict, rows in groups.items():
        print(
            f"\n{verdict.upper()}: ref | agent | matches | loaded or launched at | around the first match"
        )
        for session, hits, used in rows[: args.limit]:
            index, text = hits[0] if hits else (used[0], "")
            uses = ",".join(map(str, used[:5])) or "-"
            print(
                f"{session.id}:{index} | {session.agent} | {len(hits)} | {uses} | {clean(text, 170)}"
            )


def report_agents(sessions, args):
    groups = collections.defaultdict(list)
    for session in sessions:
        groups[(session.harness, session.agent)].append(session)
    print(
        "harness agent | runs | tokens/run: fresh, cached, output | calls/run | errors/run | tool minutes/run | compactions"
    )
    for (harness, agent), runs in sorted(groups.items(), key=lambda g: -len(g[1]))[
        : args.limit
    ]:
        total, count = sum((s.tokens for s in runs), collections.Counter()), len(runs)
        tools = [e for s in runs for e in s.events if e.kind == "tool"]
        fresh = (total["input"] + total["cache_write"]) // count
        compactions = sum(e.kind == "compaction" for s in runs for e in s.events)
        print(
            f"{harness} {agent} | {count} | {fresh}, {total['cache_read'] // count}, {total['output'] // count}"
            f" | {len(tools) / count:.1f} | {sum(bool(e.error) for e in tools) / count:.1f} | {sum(e.seconds for e in tools) / count / 60:.1f} | {compactions}"
        )
    calls = collections.defaultdict(list)
    for session in sessions:
        for event in session.events:
            if event.kind == "tool":
                calls[event.name].append(event)
    print(
        "\ntool | calls | total output tokens | largest | total minutes | slowest seconds"
    )
    ranked = sorted(calls.items(), key=lambda c: -sum(e.size for e in c[1]))
    for name, events in ranked[: args.limit]:
        sizes, seconds = [e.size // 4 for e in events], [e.seconds for e in events]
        print(
            f"{name} | {len(events)} | {sum(sizes)} | {max(sizes)} | {sum(seconds) / 60:.0f} | {max(seconds):.0f}"
        )


def tokens_of(path):
    return len(path.read_text(encoding="utf-8")) // 4


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    block = text.split("---", 2)[1] if text.startswith("---") else ""
    match = re.search(r"^description:\s*(.*(?:\n[ \t]+.*)*)", block, re.MULTILINE)
    return (match.group(1) if match else ""), "disable-model-invocation: true" in block


def report_weight(sessions, args):
    plugin = Path(args.plugin).expanduser()
    if not (plugin / "skills").is_dir():
        sys.exit(f"No skills/ in {plugin}: pass the plugin source with --plugin")
    roots = [s for s in sessions if not s.parent]
    print(
        f"tokens are characters / 4; {len(roots)} main sessions, {len(sessions) - len(roots)} subagent runs"
    )
    always = [
        (tokens_of(p), str(p)) for p in sorted((plugin / "instructions").glob("*.md"))
    ]
    for path in (CLAUDE_ROOT / "CLAUDE.md", CONFIG_HOME / "opencode/AGENTS.md"):
        if path.exists():
            always.append((tokens_of(path), str(path)))
    for path in [
        *(plugin / "skills").glob("*/SKILL.md"),
        *(plugin / "agents").glob("*.md"),
    ]:
        description, manual = frontmatter(path)
        if not manual:
            always.append(
                (len(description) // 4, f"description of {path.relative_to(plugin)}")
            )
    print("\nALWAYS LOADED: tokens | source")
    for tokens, source in sorted(always, reverse=True):
        print(f"{tokens} | {source}")
    loads, repeats = collections.Counter(), collections.Counter()
    for session in sessions:
        for name, count in collections.Counter(session.skills).items():
            loads[name] += 1
            repeats[name] += count - 1
    inputs = "\n".join(e.text for s in sessions for e in s.events if e.kind == "tool")
    print("\nON DEMAND: tokens x sessions = total | repeat loads | skill")
    rows = []
    for path in (plugin / "skills").glob("*/SKILL.md"):
        name, tokens = path.parent.name, tokens_of(path)
        rows.append((tokens * loads[name], tokens, loads[name], repeats[name], name))
    for total, tokens, count, repeat, name in sorted(rows, reverse=True):
        print(f"{tokens} x {count} = {total} | {repeat} | {name}")
        for ref in sorted((plugin / "skills" / name).glob("references/*")):
            print(
                f"    {tokens_of(ref)} | mentioned {inputs.count(f'{name}/references/{ref.name}')}x | {ref.name}"
            )


def report_show(sessions, args):
    session_id, _, index = args.ref.rpartition(":")
    session = next((s for s in sessions if s.id == session_id), None)
    if not session:
        sys.exit(f"No session {session_id} in the last {args.days} days")
    print(
        f"{session.harness} {session.agent} {session.directory} skills={session.skills}"
    )
    start = max(0, int(index) - args.around)
    for number, event in enumerate(
        session.events[start : int(index) + args.around + 1], start
    ):
        print(
            f"\n[{number}] {event.kind} {event.name}\n{clean(event.text, args.chars)}"
        )
        if event.error:
            print(f"ERROR: {clean(event.error, args.chars)}")


def main():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--days", type=int, default=30)
    common.add_argument("--project", help="only sessions started in this directory")
    common.add_argument(
        "--agent", help="only runs of this agent; main is the main agent"
    )
    common.add_argument("--limit", type=int, default=40)
    parser = argparse.ArgumentParser(
        description="Digest past Claude Code and OpenCode sessions into compact, cited reports."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser(
        "agents", parents=[common], help="cost per agent and tool"
    ).set_defaults(run=report_agents)
    weight = commands.add_parser(
        "weight", parents=[common], help="token weight of plugin files times loads"
    )
    weight.add_argument("--plugin", default=".")
    weight.set_defaults(run=report_weight)
    errors = commands.add_parser(
        "errors", parents=[common], help="tool errors grouped across sessions"
    )
    errors.add_argument("--min-sessions", type=int, default=2)
    errors.set_defaults(run=report_errors)
    corrections = commands.add_parser(
        "corrections", parents=[common], help="follow-up user messages"
    )
    corrections.add_argument("--offset", type=int, default=0)
    corrections.set_defaults(run=report_corrections)
    match = commands.add_parser(
        "match",
        parents=[common],
        help="sessions with matching calls, and whether a skill or agent was used first",
    )
    match.add_argument("regex")
    match.add_argument("--needs", help="skill or agent that should come first")
    match.add_argument("--kind", choices=["tool", "assistant"], default="tool")
    match.set_defaults(run=report_match)
    show = commands.add_parser("show", parents=[common], help="events around one ref")
    show.add_argument("ref")
    show.add_argument("--around", type=int, default=4)
    show.add_argument("--chars", type=int, default=600)
    show.set_defaults(run=report_show)
    args = parser.parse_args()
    args.run(load(args), args)


if __name__ == "__main__":
    main()
