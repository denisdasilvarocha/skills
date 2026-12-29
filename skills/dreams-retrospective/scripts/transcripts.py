import collections
import json
import os
import re
import sqlite3
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

SELF = "dreams-retrospective"
SKILL_TOOLS = {"skill"}
LAUNCH_TOOLS = {"agent", "task", "subagent"}
CLAUDE_ROOT = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
DATA_HOME = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share")
CONFIG_HOME = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config")

SECRET = re.compile(
    r"(?i)\b(sk-[\w-]{12,}|gh[pousr]_\w{12,}|github_pat_\w+|xox[a-z]-[\w-]+|AKIA\w{16}|eyJ[\w-]+\.[\w-]+\.[\w-]+)"
    r"|(?<=bearer )[\w.~+/-]{12,}"
    r"|((?:api[_-]?key|token|secret|password)[\"']?\s*[:=]\s*[\"']?)[^\s\"',}]{8,}"
)
INJECTED = re.compile(
    r"<(system-reminder|background-result|task-notification|skill_content|local-command-\w+|command-(?:message|args))\b.*?</\1>",
    re.DOTALL,
)
PLUGIN_PREFIX = re.compile(r"^(?:dreams|denis(?:dasilvarocha)?):")
COMMAND = re.compile(r"<command-name>/?([^<]+)</command-name>")


@dataclass
class Event:
    kind: str
    text: str = ""
    name: str = ""
    error: str = ""
    size: int = 0
    seconds: float = 0


@dataclass
class Session:
    id: str
    harness: str
    parent: str = ""
    agent: str = "main"
    directory: str = ""
    updated: float = 0
    tokens: collections.Counter = field(default_factory=collections.Counter)
    events: list = field(default_factory=list)
    skills: list = field(default_factory=list)
    uses: list = field(default_factory=list)


def clean(text, limit):
    text = SECRET.sub(lambda m: (m.group(2) or "") + "[redacted]", str(text))
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[: limit - 1] + "…"


def content_text(content):
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return ""
    return "\n".join(b.get("text") or "" for b in content if isinstance(b, dict))


def skill_name(raw):
    return str(raw).strip().rsplit(":", 1)[-1]


def add_skill(session, raw):
    session.skills.append(skill_name(raw))
    session.uses.append((skill_name(raw), len(session.events)))


def add_user(session, text):
    for name in COMMAND.findall(text):
        add_skill(session, name)
    text = COMMAND.sub("", INJECTED.sub("", text)).strip()
    if text:
        session.events.append(Event("user", text))


def add_tool(session, name, tool_input, error, size, seconds=0):
    if name.lower() in SKILL_TOOLS and not error:
        add_skill(session, tool_input.get("id") or tool_input.get("skill") or "?")
    if name.lower() in LAUNCH_TOOLS and not error:
        agent = tool_input.get("agent") or tool_input.get("subagent_type") or "general"
        session.uses.append((skill_name(agent), len(session.events)))
    text = json.dumps(tool_input, ensure_ascii=False)
    session.events.append(Event("tool", text, name, error, size, seconds))


def opencode_error(state):
    meta = state.get("metadata") or {}
    if state.get("status") == "error":
        error = state.get("error") or {}
        return error.get("message") or json.dumps(error)
    output = content_text(state.get("content"))
    if meta.get("error"):
        return output or str(meta["error"])
    if meta.get("exit"):
        return f"exit {meta['exit']}: {output[-300:]}"
    return ""


def load_opencode(since):
    path = DATA_HOME / "opencode" / os.environ.get("OPENCODE_DB", "opencode.db")
    if not path.exists():
        return []
    db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    sessions = {}
    query = (
        "select id, parent_id, agent, directory, tokens_input, tokens_output,"
        " tokens_cache_read, tokens_cache_write, time_updated from session_v2 where time_updated >= ?"
    )
    for sid, parent, agent, directory, *tokens, updated in db.execute(
        query, (since * 1000,)
    ):
        session = Session(
            sid,
            "opencode",
            parent or "",
            agent if parent else "main",
            directory,
            updated / 1000,
        )
        session.tokens.update(
            dict(zip(("input", "output", "cache_read", "cache_write"), tokens))
        )
        sessions[sid] = session
    for sid, session in sessions.items():
        parts = collections.defaultdict(list)
        rows = db.execute(
            "select message_id, data from session_part where session_id = ? order by message_id, ordinal",
            (sid,),
        )
        for message_id, data in rows:
            parts[message_id].append(json.loads(data))
        rows = db.execute(
            "select id, type, data from session_message where session_id = ? order by seq",
            (sid,),
        )
        for message_id, kind, data in rows:
            data = json.loads(data)
            if kind == "user":
                for skill in data.get("skills") or []:
                    add_skill(
                        session,
                        skill.get("id") or skill.get("name")
                        if isinstance(skill, dict)
                        else skill,
                    )
                add_user(session, data.get("text") or "")
            elif kind == "compaction":
                session.events.append(Event("compaction"))
            elif kind == "assistant":
                for part in parts[message_id] or data.get("content") or []:
                    if part["type"] == "text":
                        session.events.append(
                            Event("assistant", part.get("text") or "")
                        )
                    elif part["type"] == "tool":
                        state = part.get("state") or {}
                        tool_input = state.get("input")
                        timing = part.get("time") or {}
                        size = len(content_text(state.get("content")))
                        add_tool(
                            session,
                            part["name"],
                            tool_input if isinstance(tool_input, dict) else {},
                            opencode_error(state),
                            size,
                            max(
                                0,
                                (timing.get("completed") or 0)
                                - (timing.get("ran") or timing.get("completed") or 0),
                            )
                            / 1000,
                        )
                        for call in (state.get("metadata") or {}).get(
                            "toolCalls"
                        ) or []:
                            error = (
                                "nested call failed"
                                if call.get("status") == "error"
                                else ""
                            )
                            add_tool(
                                session, call["tool"], call.get("input") or {}, error, 0
                            )
    db.close()
    return list(sessions.values())


def timestamp(row):
    raw = row.get("timestamp")
    return datetime.fromisoformat(raw.rstrip("Z")).timestamp() if raw else 0


def load_claude_file(path):
    is_child = "subagents" in path.parts
    parent = path.parts[path.parts.index("subagents") - 1] if is_child else ""
    session = Session(
        path.stem,
        "claude",
        parent,
        "subagent" if is_child else "main",
        updated=path.stat().st_mtime,
    )
    calls, started, seen = {}, {}, set()
    with path.open(encoding="utf-8", errors="replace") as lines:
        for line in lines:
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            kind = row.get("type")
            if kind == "system" and row.get("subtype") == "compact_boundary":
                session.events.append(Event("compaction"))
            if kind not in ("user", "assistant"):
                continue
            if row.get("entrypoint") == "opencode":
                return None
            session.directory = session.directory or row.get("cwd") or ""
            if is_child and row.get("attributionAgent"):
                session.agent = PLUGIN_PREFIX.sub("", row["attributionAgent"])
            message = row.get("message") or {}
            content = message.get("content")
            blocks = (
                [{"type": "text", "text": content}]
                if isinstance(content, str)
                else content or []
            )
            if kind == "assistant" and message.get("id") not in seen:
                seen.add(message.get("id"))
                usage = message.get("usage") or {}
                session.tokens.update(
                    input=usage.get("input_tokens") or 0,
                    output=usage.get("output_tokens") or 0,
                    cache_read=usage.get("cache_read_input_tokens") or 0,
                    cache_write=usage.get("cache_creation_input_tokens") or 0,
                )
            for block in blocks:
                block_type = block.get("type")
                if block_type == "text" and kind == "assistant":
                    session.events.append(Event("assistant", block["text"]))
                elif (
                    block_type == "text"
                    and not row.get("isMeta")
                    and not row.get("isCompactSummary")
                ):
                    add_user(session, block["text"])
                elif block_type == "tool_use":
                    add_tool(session, block["name"], block.get("input") or {}, "", 0)
                    calls[block["id"]] = session.events[-1]
                    started[block["id"]] = timestamp(row)
                elif block_type == "tool_result" and block.get("tool_use_id") in calls:
                    event, output = (
                        calls[block["tool_use_id"]],
                        content_text(block.get("content")),
                    )
                    event.size = len(output)
                    event.seconds = max(
                        0, timestamp(row) - started[block["tool_use_id"]]
                    )
                    event.error = (output or "error") if block.get("is_error") else ""
    return session


def load(args):
    since = time.time() - args.days * 86400
    sessions = load_opencode(since)
    for path in (CLAUDE_ROOT / "projects").glob("**/*.jsonl"):
        if path.name == "journal.jsonl" or path.stat().st_mtime < since:
            continue
        session = load_claude_file(path)
        if session and session.events:
            sessions.append(session)
    counts = collections.Counter(s.harness for s in sessions)
    print(
        f"read {counts['claude']} Claude Code, {counts['opencode']} OpenCode sessions",
        file=sys.stderr,
    )
    if args.project:
        root = str(Path(args.project).expanduser().resolve())
        sessions = [
            s
            for s in sessions
            if s.directory == root or s.directory.startswith(root + os.sep)
        ]
    own = {s.id for s in sessions if SELF in s.skills}
    sessions = [s for s in sessions if s.id not in own and s.parent not in own]
    if args.agent:
        sessions = [s for s in sessions if s.agent == args.agent]
    return sorted(sessions, key=lambda s: s.updated, reverse=True)
