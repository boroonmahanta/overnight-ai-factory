#!/usr/bin/env python3
"""The time and tokens line (day kit format 1) for an AI session, from its files on this laptop.

DK6 of the day kit (ADO 4437, 17 December 2026). One command for each engine whose sessions are
on disk. It prints the line for one session, or for several sessions of one engine added together.

- Copilot CLI, the GitHub Copilot app, and VS Code's Copilot Chat on the Copilot CLI engine share
  one store: ~/.copilot/session-state/<session id>/ (or $COPILOT_HOME/session-state).
- Claude Code (terminal, desktop app, VS Code extension): ~/.claude/projects/<folder>/<id>.jsonl.

What it reads. Nothing else is printed, written or sent:
- Copilot: from workspace.yaml only the id, client_name and cwd lines (never name, which holds the
  first prompt). From events.jsonl each event's type and time, the events that set the model
  (start, resume, model change), and the numbers in each per-call usage record; where a session
  has no per-call records (VS Code), the totals in its end-of-session summary.
- Claude Code: each entry's session, ID and time, and each response's model and token counts.
Each JSON line is parsed and everything but those fields is dropped at once.

How it counts:
- active: the gaps between consecutive events, with any gap over --idle-cap minutes (default 10)
  counted as zero. For several sessions, each session's whole minutes, added. A Copilot session's
  close (its end-of-session event and sessionEnd hooks) is left out: the app closes a session by
  itself after 10 idle minutes, which would otherwise count as 10 active minutes.
- Copilot: output is outputTokens; processed is inputTokens plus outputTokens, because Copilot's
  input count already holds the cache reads and writes; cache reads is cacheReadTokens; AI credits
  is the calls' nano-credits divided by 1,000,000,000, to two decimals.
- Claude Code: as tools/session_usage.py: processed is input, cache writes, cache reads and output
  added up. AI credits none.
- model: the model that wrote the most output, then how it was chosen: (auto) when Copilot's Auto
  picked it, (manual) when the person or their settings named it, (auto and manual) when its calls
  were both, (unknown) when the files do not say. Claude Code has no Auto, so it is always (manual).

Usage:
  python3 -I tools/usage_line.py --latest                        # the newest session on this laptop
  python3 -I tools/usage_line.py --latest --cwd . --engine copilot-cli
  python3 -I tools/usage_line.py --session af7d6b79              # one session, by ID prefix
  python3 -I tools/usage_line.py --session 9b66d639 57518f91     # several, added into one line
Options: --started and --done (yyyy-mm-dd, default open), --shared <story ID>, --date (default
today), --engine, --cwd, --idle-cap <minutes>, --json, --copilot-home, --claude-root.
"""
import argparse
import json
import os
import re
import sys
from datetime import date, datetime
from pathlib import Path

ENGINES = {"github/cli": "copilot-cli", "github/autopilot": "copilot-app", "vscode-agent-host": "vscode"}
ALL_ENGINES = ("copilot-cli", "copilot-app", "vscode", "claude-code")
NANO_PER_CREDIT = 1_000_000_000
DAY = re.compile(r"\d{4}-\d{2}-\d{2}$")


class UsageError(Exception):
    pass


def _int(v):
    return v if isinstance(v, int) and not isinstance(v, bool) else int(v) if isinstance(v, float) else 0


def _time(s):
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except (AttributeError, ValueError):
        return None


def _active_minutes(stamps, idle_cap):
    stamps = sorted(stamps)
    return sum(g for g in ((b - a).total_seconds() / 60 for a, b in zip(stamps, stamps[1:])) if g <= idle_cap)


def _dict(v):
    return v if isinstance(v, dict) else {}


class Session:
    def __init__(self, sid, engine, source):
        self.sid, self.engine, self.source = sid, engine, source
        self.stamps = []
        self.calls = []  # each: key, model, how, read, output, cache_read, nano
        self.notes = []
        self.cwd = None


# Copilot ---------------------------------------------------------------------------------------

def copilot_store(home):
    return Path(home or os.environ.get("COPILOT_HOME") or Path.home() / ".copilot") / "session-state"


def _workspace(folder):
    info = {}
    path = folder / "workspace.yaml"
    if not path.is_file():
        return info
    with path.open(encoding="utf-8") as f:
        for line in f:
            m = re.match(r"(id|client_name|cwd): ?(.*)$", line.rstrip("\r\n"))
            if not m or m.group(1) in info:
                continue
            v = m.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] == "'":
                v = v[1:-1].replace("''", "'")
            elif len(v) >= 2 and v[0] == v[-1] == '"':
                v = v[1:-1]
            info[m.group(1)] = v
    return info


def read_copilot(folder):
    ws = _workspace(folder)
    s = Session(ws.get("id") or folder.name, ENGINES.get(ws.get("client_name", "")), "session-files")
    s.cwd = ws.get("cwd")
    events = folder / "events.jsonl"
    if not events.is_file():
        return s
    choice, named, auto_chosen, summary, foreign = None, set(), False, None, 0
    with events.open(encoding="utf-8") as f:
        for line in f:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if not isinstance(e, dict):
                continue
            t, d = e.get("type"), _dict(e.get("data"))
            stamp = _time(e.get("timestamp"))
            # The app closes a session itself after 10 idle minutes; the close is not work.
            closing = t == "session.shutdown" or (t in ("hook.start", "hook.end") and d.get("hookType") == "sessionEnd")
            if stamp and not closing:
                s.stamps.append(stamp)
            if t in ("session.start", "session.resume", "session.model_change"):
                m = d.get("newModel") if t == "session.model_change" else d.get("selectedModel")
                if isinstance(m, str) and m:
                    choice = m
                    if m == "auto":
                        auto_chosen = True
                    else:
                        named.add(m)
            elif t == "session.usage_record":
                u = _dict(d.get("usage"))
                acc = _dict(u.get("accounting"))
                if acc.get("sequence") is not None:
                    key = ("copilot", acc.get("sourceSessionId") or s.sid, acc.get("sequence"))
                else:
                    key = ("copilot-event", e.get("id") or len(s.calls))
                if acc.get("sourceSessionId") and acc.get("sourceSessionId") != s.sid:
                    foreign += 1
                flag = u.get("isAuto")
                if isinstance(flag, bool):
                    how = "auto" if flag else "manual"
                else:
                    how = "auto" if choice == "auto" else "manual" if choice else "unknown"
                s.calls.append({
                    "key": key, "model": u.get("model") or "unknown", "how": how,
                    "read": _int(u.get("inputTokens")), "output": _int(u.get("outputTokens")),
                    "cache_read": _int(u.get("cacheReadTokens")),
                    "nano": _int(_dict(u.get("copilotUsage")).get("totalNanoAiu")),
                })
            elif t == "session.shutdown":
                summary = d
    if s.calls and len({c["key"] for c in s.calls}) < len(s.calls):
        seen, kept = set(), []
        for c in s.calls:
            if c["key"] not in seen:
                seen.add(c["key"])
                kept.append(c)
        s.calls = kept
    if foreign:
        s.notes.append(f"{s.sid[:8]}: {foreign} call(s) recorded for another session are counted here")
    if not s.calls and summary:
        for model, m in _dict(summary.get("modelMetrics")).items():
            u = _dict(_dict(m).get("usage"))
            how = "manual" if model in named else "auto" if auto_chosen else "unknown"
            s.calls.append({
                "key": ("copilot-summary", s.sid, model), "model": model, "how": how,
                "read": _int(u.get("inputTokens")), "output": _int(u.get("outputTokens")),
                "cache_read": _int(u.get("cacheReadTokens")), "nano": _int(_dict(m).get("totalNanoAiu")),
            })
        if s.calls:
            s.notes.append(f"{s.sid[:8]}: no per-call records; counts from the end-of-session summary")
    return s


def copilot_folders(store):
    if not store.is_dir():
        return []
    return [p for p in store.iterdir() if p.is_dir()]


# Claude Code -----------------------------------------------------------------------------------

def claude_root(root):
    return Path(root) if root else Path.home() / ".claude" / "projects"


def claude_project_name(path):
    return re.sub(r"[^A-Za-z0-9-]", "-", path)


def claude_transcripts(root):
    if not root.is_dir():
        return []
    return [f for proj in root.iterdir() if proj.is_dir() for f in proj.glob("*.jsonl")]


def read_claude(root, sid):
    s = Session(sid, "claude-code", "transcript")
    files = []
    for proj in (p for p in root.iterdir() if p.is_dir()):
        f = proj / f"{sid}.jsonl"
        if f.is_file():
            files.append(f)
            s.cwd = s.cwd or proj.name
        sub = proj / sid
        if sub.is_dir():
            files.extend(sorted(sub.rglob("*.jsonl")))
    seen_uuid, seen_msg = set(), set()
    for path in files:
        with path.open(encoding="utf-8") as f:
            for line in f:
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(e, dict) or e.get("sessionId") != sid:
                    continue
                uid, stamp = e.get("uuid"), _time(e.get("timestamp"))
                if uid and stamp and uid not in seen_uuid:
                    seen_uuid.add(uid)
                    s.stamps.append(stamp)
                msg = e.get("message")
                if e.get("type") != "assistant" or not isinstance(msg, dict) or not isinstance(msg.get("usage"), dict):
                    continue
                mid = msg.get("id")
                if not mid or mid in seen_msg:
                    continue
                seen_msg.add(mid)
                u = msg["usage"]
                cache_read = _int(u.get("cache_read_input_tokens"))
                s.calls.append({
                    "key": ("claude", mid), "model": msg.get("model") or "unknown", "how": "manual",
                    "read": _int(u.get("input_tokens")) + _int(u.get("cache_creation_input_tokens")) + cache_read,
                    "output": _int(u.get("output_tokens")), "cache_read": cache_read, "nano": None,
                })
    return s


# Choosing sessions -----------------------------------------------------------------------------

def _same_folder(a, b):
    if not a or not b:
        return False
    return os.path.realpath(a) == os.path.realpath(b)


def find_by_prefix(prefix, store, root):
    found = {}
    for p in copilot_folders(store):
        if p.name.startswith(prefix):
            found[p.name] = ("copilot", p)
    for f in claude_transcripts(root):
        if f.stem.startswith(prefix):
            found.setdefault(f.stem, ("claude", f.stem))
    if not found:
        raise UsageError(f"no session ID starts with {prefix}")
    if len(found) > 1:
        raise UsageError(f"{prefix} matches {len(found)} sessions; give more of the ID")
    return next(iter(found.values()))


def find_latest(store, root, engine, cwd):
    best = None
    if engine in (None, "copilot-cli", "copilot-app", "vscode"):
        for p in copilot_folders(store):
            ev = p / "events.jsonl"
            if not ev.is_file():
                continue
            if engine or cwd:
                ws = _workspace(p)
                if engine and ENGINES.get(ws.get("client_name", "")) != engine:
                    continue
                if cwd and not _same_folder(ws.get("cwd"), cwd):
                    continue
            t = ev.stat().st_mtime
            if best is None or t > best[0]:
                best = (t, ("copilot", p))
    if engine in (None, "claude-code"):
        names = None
        if cwd:
            names = {claude_project_name(os.path.abspath(cwd)), claude_project_name(os.path.realpath(cwd))}
        for f in claude_transcripts(root):
            if names is not None and f.parent.name not in names:
                continue
            t = f.stat().st_mtime
            if best is None or t > best[0]:
                best = (t, ("claude", f.stem))
    if best is None:
        raise UsageError("no session found" + (f" for engine {engine}" if engine else "") + (f" in {cwd}" if cwd else ""))
    return best[1]


def load(found, root, engine):
    kind, ref = found
    s = read_copilot(ref) if kind == "copilot" else read_claude(root, ref)
    if s.engine is None:
        if engine is None:
            raise UsageError(f"{s.sid[:8]}: its files do not say which tool made it; give --engine")
        s.engine = engine
    elif engine and s.engine != engine:
        raise UsageError(f"{s.sid[:8]} was made by {s.engine}, not {engine}")
    return s


# The line --------------------------------------------------------------------------------------

def combine(sessions, idle_cap):
    engines = {s.engine for s in sessions}
    if len(engines) != 1:
        raise UsageError("sessions from different engines: " + ", ".join(sorted(engines)) + "; one line per engine")
    for s in sessions:
        if not s.calls:
            raise UsageError(f"{s.sid[:8]}: no token counts in its files yet")
    sessions = sorted(sessions, key=lambda s: (min(s.stamps).timestamp() if s.stamps else float("inf"), s.sid))
    seen, calls = set(), []
    for s in sessions:
        for c in s.calls:
            if c["key"] not in seen:
                seen.add(c["key"])
                calls.append(c)
    by_model = {}
    for c in calls:
        if c["model"] == "<synthetic>":
            continue
        m = by_model.setdefault(c["model"], {"output": 0, "calls": 0, "how": set()})
        m["output"] += c["output"]
        m["calls"] += 1
        m["how"].add(c["how"])
    if by_model:
        model = max(sorted(by_model), key=lambda k: (by_model[k]["output"], by_model[k]["calls"]))
        known = by_model[model]["how"] - {"unknown"}
        how = "auto and manual" if known == {"auto", "manual"} else known.pop() if known else "unknown"
    else:
        model, how = "unknown", "unknown"
    nanos = [c["nano"] for c in calls]
    return {
        "engine": sessions[0].engine,
        "sessions": [s.sid for s in sessions],
        "model": model,
        "model_choice": how,
        "active_min": sum(round(_active_minutes(s.stamps, idle_cap)) for s in sessions),
        "output": sum(c["output"] for c in calls),
        "processed": sum(c["read"] + c["output"] for c in calls),
        "cache_reads": sum(c["cache_read"] for c in calls),
        "nano_credits": None if any(n is None for n in nanos) else sum(nanos),
        "source": sessions[0].source,
        "calls": len(calls),
        "notes": [n for s in sessions for n in s.notes],
    }


def format_line(r, day, started, done, shared=None):
    h, m = divmod(r["active_min"], 60)
    credits = "none" if r["nano_credits"] is None else f"{r['nano_credits'] / NANO_PER_CREDIT:,.2f}"
    parts = [
        "Time and tokens", day, r["engine"], "session " + "+".join(s[:8] for s in r["sessions"]),
        f"model {r['model']} ({r['model_choice']})", f"active {h} h {m:02d} min",
        f"output {r['output']:,}", f"processed {r['processed']:,}", f"cache reads {r['cache_reads']:,}",
        f"AI credits {credits}", f"source {r['source']}", f"started {started}", f"done {done}",
    ]
    if shared:
        parts.append(f"shared {shared}")
    return " | ".join(parts)


def _day_or_open(v):
    if v == "open" or DAY.match(v):
        return v
    raise argparse.ArgumentTypeError("use yyyy-mm-dd or open")


def _day(v):
    if DAY.match(v):
        return v
    raise argparse.ArgumentTypeError("use yyyy-mm-dd")


def parse_args(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    pick = ap.add_mutually_exclusive_group(required=True)
    pick.add_argument("--session", nargs="+", metavar="ID", help="session ID prefixes; several are added into one line")
    pick.add_argument("--latest", action="store_true", help="the session written to most recently")
    ap.add_argument("--engine", choices=ALL_ENGINES)
    ap.add_argument("--cwd", help="with --latest: only sessions started in this folder")
    ap.add_argument("--date", type=_day, default=date.today().isoformat(), help="the day measured (default today)")
    ap.add_argument("--started", type=_day_or_open, default="open")
    ap.add_argument("--done", type=_day_or_open, default="open")
    ap.add_argument("--shared", metavar="STORY", help="the other story's ID, for a session on two stories")
    ap.add_argument("--idle-cap", type=float, default=10)
    ap.add_argument("--json", action="store_true", help="print the numbers as JSON as well as the line")
    ap.add_argument("--copilot-home", help="Copilot's home folder (default $COPILOT_HOME or ~/.copilot)")
    ap.add_argument("--claude-root", help="Claude Code's projects folder (default ~/.claude/projects)")
    a = ap.parse_args(argv)
    if a.shared and not a.shared.isdigit():
        ap.error("--shared takes the other story's ADO ID")
    if a.cwd and not a.latest:
        ap.error("--cwd goes with --latest")
    return a


def main(argv=None):
    a = parse_args(argv)
    store, root = copilot_store(a.copilot_home), claude_root(a.claude_root)
    try:
        if a.latest:
            found = [find_latest(store, root, a.engine, a.cwd)]
        else:
            found = [find_by_prefix(p, store, root) for p in a.session]
        sessions, ids = [], set()
        for f in found:
            s = load(f, root, a.engine)
            if s.sid not in ids:
                ids.add(s.sid)
                sessions.append(s)
        r = combine(sessions, a.idle_cap)
    except UsageError as e:
        print(f"usage_line: {e}", file=sys.stderr)
        return 1
    for n in r["notes"]:
        print(f"usage_line: {n}", file=sys.stderr)
    line = format_line(r, a.date, a.started, a.done, a.shared)
    if a.json:
        out = {k: v for k, v in r.items() if k != "notes"}
        out.update(date=a.date, started=a.started, done=a.done, shared=a.shared, line=line,
                   ai_credits=None if r["nano_credits"] is None else round(r["nano_credits"] / NANO_PER_CREDIT, 6))
        print(json.dumps(out, indent=1))
    else:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
