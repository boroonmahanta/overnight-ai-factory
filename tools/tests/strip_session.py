#!/usr/bin/env python3
"""Make a test fixture from a real session's files, keeping only what tools/usage_line.py reads.

DK6 (ADO 4437). The fixtures in tools/tests/fixtures/usage_line/ were made with this from test
sessions with no client data. It keeps an allowed list of fields (event types, times, IDs, model
names, the model-choice fields and the token and credit counts) and drops everything else:
prompts, answers, tool calls, file paths, and the folder the session ran in.

Usage:
  python3 -I tools/tests/strip_session.py copilot <session folder> <out folder> [--cwd <fake path>]
  python3 -I tools/tests/strip_session.py claude <transcript.jsonl> <out file>
"""
import argparse
import json
import re
import sys
from pathlib import Path

TOP = ("type", "id", "timestamp", "parentId")
COPILOT_DATA = {
    "session.start": ("sessionId", "copilotVersion", "startTime", "selectedModel"),
    "session.resume": ("resumeTime", "selectedModel"),
    "session.model_change": ("source", "newModel", "previousModel"),
    "session.auto_mode_resolved": ("chosenModel", "routingMethod"),
    "session.shutdown": ("shutdownType", "totalNanoAiu", "totalPremiumRequests", "currentModel", "sessionStartTime"),
    "hook.start": ("hookType",),
    "hook.end": ("hookType",),
}
USAGE = ("model", "isAuto", "initiator", "inputTokens", "outputTokens", "cacheReadTokens", "cacheWriteTokens", "reasoningTokens")
METRIC_USAGE = ("inputTokens", "outputTokens", "cacheReadTokens", "cacheWriteTokens", "reasoningTokens")
CLAUDE_TOP = ("type", "uuid", "timestamp", "sessionId", "requestedModel")
CLAUDE_USAGE = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")


def pick(d, keys):
    return {k: d[k] for k in keys if isinstance(d, dict) and k in d}


def strip_copilot_event(e):
    out = pick(e, TOP)
    t, d = e.get("type"), e.get("data") if isinstance(e.get("data"), dict) else {}
    if t == "session.usage_record":
        u = d.get("usage") or {}
        usage = pick(u, USAGE)
        acc = pick(u.get("accounting") or {}, ("sourceSessionId", "sequence"))
        if acc:
            usage["accounting"] = acc
        cu = pick(u.get("copilotUsage") or {}, ("totalNanoAiu",))
        if cu:
            usage["copilotUsage"] = cu
        out["data"] = {"usage": usage}
    else:
        data = pick(d, COPILOT_DATA.get(t, ()))
        if t == "session.shutdown":
            data["modelMetrics"] = {
                m: {"usage": pick(v.get("usage") or {}, METRIC_USAGE), "totalNanoAiu": v.get("totalNanoAiu"),
                    "requests": pick(v.get("requests") or {}, ("count", "cost"))}
                for m, v in (d.get("modelMetrics") or {}).items()
            }
        out["data"] = data
    return out


def strip_copilot(folder, out, cwd):
    out.mkdir(parents=True, exist_ok=True)
    ws = folder / "workspace.yaml"
    if ws.is_file():
        keep = []
        for line in ws.read_text(encoding="utf-8").splitlines():
            m = re.match(r"(id|client_name|created_at|updated_at): ", line)
            if m:
                keep.append(line)
            elif line.startswith("cwd: "):
                keep.append(f"cwd: {cwd}")
        (out / "workspace.yaml").write_text("\n".join(keep) + "\n", encoding="utf-8")
    ev = folder / "events.jsonl"
    if ev.is_file():
        lines = []
        for line in ev.read_text(encoding="utf-8").splitlines():
            try:
                e = json.loads(line)
            except ValueError:
                continue
            lines.append(json.dumps(strip_copilot_event(e), separators=(",", ":")))
        (out / "events.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")


def strip_claude(path, out):
    lines = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        o = pick(e, CLAUDE_TOP)
        msg = e.get("message")
        if e.get("type") == "assistant" and isinstance(msg, dict):
            m = pick(msg, ("id", "model"))
            if isinstance(msg.get("usage"), dict):
                m["usage"] = pick(msg["usage"], CLAUDE_USAGE)
            o["message"] = m
        lines.append(json.dumps(o, separators=(",", ":")))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("kind", choices=("copilot", "claude"))
    ap.add_argument("source", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--cwd", default="/tmp/dk6-test")
    a = ap.parse_args(argv)
    if a.kind == "copilot":
        strip_copilot(a.source, a.out, a.cwd)
    else:
        strip_claude(a.source, a.out)


if __name__ == "__main__":
    sys.exit(main())
