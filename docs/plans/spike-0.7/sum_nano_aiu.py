#!/usr/bin/env python3
"""Sum Copilot CLI nano AIU from OpenTelemetry file-exporter JSONL (spike 0.7, ADO 2432).

Reads the files Copilot CLI writes with COPILOT_OTEL_FILE_EXPORTER_PATH (one JSON
object a line, spans and metrics). Counts every model call once: the sum is over
`chat <model>` spans only, never `invoke_agent` spans, so a subagent's calls are
not counted a second time through its parent. Prints credits (nano AIU / 1e9) by
UTC day and model, the root agent spans' own total as a cross-check, and any
`invoke_agent` span nested under another one (a subagent).

Usage: python3 -I sum_nano_aiu.py FILE.jsonl [FILE.jsonl ...]
Standard library only. Reads only the files named; writes nothing.
"""
import collections
import datetime
import json
import sys

NANO = "github.copilot.nano_aiu"


def day_of(start):
    # The file exporter writes startTime as [seconds, nanoseconds].
    seconds = start[0] if isinstance(start, list) else start / 1e9
    return datetime.datetime.fromtimestamp(seconds, datetime.timezone.utc).date().isoformat()


def main(paths):
    by_day_model = collections.defaultdict(int)
    chat_calls = collections.Counter()
    report = []
    for path in paths:
        spans = {}
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                item = json.loads(line)
                if item.get("type") == "span":
                    spans[item["spanId"]] = item
        agents = {sid: s for sid, s in spans.items() if s["name"].startswith("invoke_agent")}

        def agent_above(span):
            # The nearest invoke_agent span above this one, if any.
            parent = spans.get(span.get("parentSpanId"))
            while parent is not None:
                if parent["spanId"] in agents:
                    return parent
                parent = spans.get(parent.get("parentSpanId"))
            return None

        roots = [s for s in agents.values() if agent_above(s) is None]
        nested = [s for s in agents.values() if agent_above(s) is not None]
        chat_total = 0
        for span in spans.values():
            if not span["name"].startswith("chat "):
                continue
            attrs = span.get("attributes", {})
            nano = int(round(attrs.get(NANO, 0)))
            key = (day_of(span["startTime"]), attrs.get("gen_ai.request.model", "?"))
            by_day_model[key] += nano
            chat_calls[key] += 1
            chat_total += nano
        root_total = sum(int(round(s.get("attributes", {}).get(NANO, 0))) for s in roots)
        report.append({
            "file": path,
            "chat_spans": sum(1 for s in spans.values() if s["name"].startswith("chat ")),
            "chat_nano_aiu": chat_total,
            "root_agents": [s["name"] for s in roots],
            "root_nano_aiu": root_total,
            "nested_agents": [s["name"] for s in nested],
            "root_equals_chat_sum": root_total == chat_total,
        })

    for row in report:
        print(json.dumps(row))
    grand = 0
    for (day, model), nano in sorted(by_day_model.items()):
        grand += nano
        print(f"{day}  {model}  {chat_calls[(day, model)]} calls  {nano} nano AIU  {nano / 1e9:.6f} credits")
    print(f"total  {grand} nano AIU  {grand / 1e9:.6f} credits")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
