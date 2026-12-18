#!/usr/bin/env python3
"""Add an AI session's time and tokens line (day kit format 1) to its ADO story, as you.

DK7 of the day kit (ADO 4438, 17 December 2026). It runs tools/usage_line.py --json for the
session, then makes one write to the story:
- the line goes at the end of the story's body (System.Description). The text already there is
  kept exactly as it was, so no line is ever edited or removed;
- where the work item type has the fields (Factory Builds User Story, Bug and Task), AI Tokens
  (Custom.AiTokens) and Agent Minutes (Custom.AgentMinutes) are set to the story's totals: the
  processed tokens and active minutes of the body's lines added up, each session counted once,
  by its last line. On any other type only the line is written, and it says so. AI Tokens is an
  ADO Integer field: past 2,147,483,647 the fields are left alone, with a note.

Safety:
- It runs as you: `az rest` with your own `az login`. No PAT and no app identity, and the script
  never sees a token (az fetches it for ADO's resource ID and keeps it).
- One write per run: a JSON Patch whose first operation tests /rev. If the story changed after it
  was read, ADO refuses the whole write and nothing changes. Run it again to read the new body.
- It refuses a line for a session already in the body. A session that went on after its line was
  written gets a new line only with --again (format 1's rule, docs/plans/day-kit/formats.md): the
  new line covers the whole session so far, may add sessions joined with + but never drop one,
  and its numbers must have grown.
- Shared sessions (format 1's "| shared <ID>") are not handled yet: --shared is refused, and a
  shared line already in a body is left out of the totals, with a note.
- Only HTML bodies (ADO's default) are handled; a Markdown body is refused.

DK9 may expose this as an MCP tool: the whole write is record_usage(), given usage_line's JSON
and an ADO client (AzAdo here).

Usage:
  python3 -I tools/record_story_usage.py --story 4438 --session 9b66d639 --started 2026-12-17
  python3 -I tools/record_story_usage.py --story 4438 --session 9b66d639 --again
  python3 -I tools/record_story_usage.py --story 4438 --latest --dry-run
Passed on to usage_line.py: --session or --latest, --engine, --cwd, --date, --started, --done,
--idle-cap, --copilot-home, --claude-root. Also: --again, --dry-run, --org.
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import quote

ORG = "https://dev.azure.com/getai"
ADO_RESOURCE = "499b84ac-1321-427f-aa17-267ca6975798"  # Azure DevOps; az rest gets its own token for it
API = "api-version=7.1"
AI_TOKENS, AGENT_MINUTES = "Custom.AiTokens", "Custom.AgentMinutes"
ADO_INT_MAX = 2_147_483_647  # AI Tokens is an ADO Integer field (32-bit)
LINE_START = "Time and tokens"
LABELS = ("session", "model", "active", "output", "processed", "cache reads", "AI credits",
          "source", "started", "done", "shared")
USAGE_LINE = Path(__file__).resolve().with_name("usage_line.py")


class Refused(Exception):
    """The write would break a rule. Nothing was written."""


class AdoError(Exception):
    """az or ADO failed. Nothing was written."""


class Conflict(AdoError):
    """The story changed after it was read. Nothing was written."""


# Reading a body --------------------------------------------------------------------------------

_BREAKS = re.compile(r"<br\s*/?>|</?(?:div|p|li|ul|ol|tr|td|th|h[1-6]|pre|blockquote)\b[^>]*>", re.I)
_TAG = re.compile(r"<[^>]*>")


def body_text_lines(body):
    """The body's text, one entry per line, whichever HTML shape holds it (<div>, <br> or <p>)."""
    text = html.unescape(_TAG.sub("", _BREAKS.sub("\n", body or ""))).replace("\xa0", " ")
    return [" ".join(t.split()) for t in text.splitlines() if t.strip()]


def _number(v):
    v = (v or "").replace(",", "")
    return int(v) if v.isdigit() else None


def parse_line(text):
    """A format 1 line as a dict, or None if the text is not one."""
    parts = [p.strip() for p in text.split("|")]
    if len(parts) < 3 or parts[0] != LINE_START:
        return None
    r = {"text": text, "engine": parts[2]}
    for p in parts[3:]:
        for label in LABELS:
            if p.startswith(label + " "):
                r.setdefault(label, p[len(label) + 1:].strip())
                break
    r["ids"] = [i for i in r.get("session", "").split("+") if i]
    r["processed_n"] = _number(r.get("processed"))
    m = re.fullmatch(r"(\d+) h (\d+) min", r.get("active", ""))
    r["active_n"] = int(m.group(1)) * 60 + int(m.group(2)) if m else None
    return r


def story_totals(lines):
    """Processed tokens and active minutes over format 1 lines, each session once, by its last line."""
    kept, notes = [], []
    for r in lines:
        if "shared" in r:
            notes.append(f"left out of the totals, as shared sessions are not handled yet: {r['text']}")
            continue
        if not r["ids"] or r["processed_n"] is None or r["active_n"] is None:
            notes.append(f"left out of the totals, as it cannot be read: {r['text']}")
            continue
        kept = [k for k in kept if not set(k["ids"]) & set(r["ids"])]
        kept.append(r)
    return sum(k["processed_n"] for k in kept), sum(k["active_n"] for k in kept), notes


# Planning the write ----------------------------------------------------------------------------

def plan_write(item, type_fields, usage, again=False):
    """The JSON Patch that adds usage's line to item, or Refused. Reads and writes nothing."""
    f = item.get("fields") or {}
    sid, wtype = item.get("id"), f.get("System.WorkItemType")
    fmt = str((item.get("multilineFieldsFormat") or {}).get("System.Description", "html"))
    if fmt.lower() != "html":
        raise Refused(f"story {sid}'s body is {fmt}, not HTML; only HTML bodies are handled")
    if usage.get("shared"):
        raise Refused("shared sessions are not handled yet (DK7); write that line by hand")
    line = usage.get("line") or ""
    new = parse_line(line)
    if not new or not new["ids"] or new["processed_n"] is None or new["active_n"] is None:
        raise Refused("usage_line.py gave no readable format 1 line")
    body = f.get("System.Description") or ""
    lines = [r for r in map(parse_line, body_text_lines(body)) if r]
    ids, names = set(new["ids"]), "+".join(new["ids"])
    earlier = [r for r in lines if set(r["ids"]) & ids]
    if earlier and not again:
        raise Refused(f"session {names} already has a line on story {sid}; if the session went on "
                      "after that line, run again with --again")
    if again:
        if not earlier:
            raise Refused(f"session {names} has no line on story {sid} yet; run without --again")
        dropped = sorted({i for r in earlier for i in r["ids"]} - ids)
        if dropped:
            raise Refused(f"session {'+'.join(dropped)} is on an earlier line on story {sid} but not on "
                          "the new one; a later line may add sessions, never drop one")
        last = earlier[-1]
        if last["processed_n"] is not None and new["processed_n"] <= last["processed_n"]:
            raise Refused(f"session {names} has not grown since its last line on story {sid} "
                          f"(processed {new['processed']}, last line {last['processed']}); nothing to add")
    new_body = body + "<div>" + html.escape(line, quote=False) + "</div>"
    ops = [{"op": "test", "path": "/rev", "value": item.get("rev")},
           {"op": "add", "path": "/fields/System.Description", "value": new_body}]
    processed, active, notes = story_totals(lines + [new])
    has_fields = AI_TOKENS in type_fields and AGENT_MINUTES in type_fields
    if has_fields and processed > ADO_INT_MAX:
        has_fields = False
        notes.append(f"the story's {processed:,} tokens pass ADO's integer limit for AI Tokens; only the line is written")
    elif has_fields:
        ops += [{"op": "add", "path": f"/fields/{AI_TOKENS}", "value": processed},
                {"op": "add", "path": f"/fields/{AGENT_MINUTES}", "value": active}]
    if AI_TOKENS not in type_fields or AGENT_MINUTES not in type_fields:
        notes.append(f"story {sid} is a {wtype} with no AI Tokens and Agent Minutes fields; only the line is written")
    return {"ops": ops, "line": line, "body": new_body, "fields": has_fields,
            "ai_tokens": processed, "agent_minutes": active, "notes": notes}


def record_usage(story_id, usage, ado, again=False, dry_run=False):
    """Add usage's line (usage_line.py --json) to the story, and set its totals where it can.

    The one write, for this script and for DK9. ado needs get_item, type_fields and patch_item.
    Raises Refused, Conflict or AdoError, and then nothing was written.
    """
    item = ado.get_item(story_id)
    f = item.get("fields") or {}
    wtype, project = f.get("System.WorkItemType"), f.get("System.TeamProject")
    plan = plan_write(item, ado.type_fields(project, wtype), usage, again)
    result = {"story": story_id, "type": wtype, "project": project, "rev_before": item.get("rev"),
              "line": plan["line"], "fields": plan["fields"], "ai_tokens": plan["ai_tokens"],
              "agent_minutes": plan["agent_minutes"], "notes": plan["notes"], "written": False,
              "rev_after": None}
    if dry_run:
        return result
    after = ado.patch_item(story_id, plan["ops"])
    result.update(written=True, rev_after=after.get("rev"))
    back = body_text_lines((after.get("fields") or {}).get("System.Description"))
    if not back or back[-1] != " ".join(plan["line"].split()):
        result["notes"].append(f"ADO took the write, but story {story_id}'s body does not end with the line; read it")
    return result


# ADO through az --------------------------------------------------------------------------------

class AzAdo:
    """ADO's REST API through `az rest`, as the signed-in engineer. az holds the token, not this script."""

    def __init__(self, org=ORG, az=None):
        self.org = org.rstrip("/")
        self.az = az or shutil.which("az")

    def _rest(self, method, url, ops=None):
        if not self.az:
            raise AdoError("az is not installed or not on the PATH")
        cmd = [self.az, "rest", "--method", method, "--resource", ADO_RESOURCE, "--url", url, "--output", "json"]
        path = None
        try:
            if ops is not None:
                fd, path = tempfile.mkstemp(prefix="record-story-usage-", suffix=".json")
                with os.fdopen(fd, "w", encoding="utf-8") as fh:
                    json.dump(ops, fh)
                cmd += ["--headers", "Content-Type=application/json-patch+json", "--body", "@" + path]
            p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        finally:
            if path:
                os.unlink(path)
        if p.returncode != 0:
            err = (p.stderr or "").strip()
            if "Precondition Failed" in err or "TF26071" in err:
                raise Conflict("the story changed after it was read")
            raise AdoError("az rest failed: " + (err.splitlines()[-1] if err else f"exit {p.returncode}"))
        try:
            return json.loads(p.stdout)
        except ValueError:
            raise AdoError("az rest gave no JSON") from None

    def get_item(self, story_id):
        return self._rest("get", f"{self.org}/_apis/wit/workitems/{int(story_id)}?{API}")

    def type_fields(self, project, wtype):
        url = f"{self.org}/{quote(project, safe='')}/_apis/wit/workitemtypes/{quote(wtype, safe='')}/fields?{API}"
        return {x.get("referenceName") for x in self._rest("get", url).get("value", [])}

    def patch_item(self, story_id, ops):
        return self._rest("patch", f"{self.org}/_apis/wit/workitems/{int(story_id)}?{API}", ops)


# The command -----------------------------------------------------------------------------------

def run_usage_line(args):
    """usage_line.py --json for the session, as a dict. Its notes pass through to the error output."""
    p = subprocess.run([sys.executable, "-I", str(USAGE_LINE), *args, "--json"],
                       capture_output=True, text=True, encoding="utf-8")
    if p.stderr:
        print(p.stderr.rstrip("\n"), file=sys.stderr)
    if p.returncode != 0:
        raise Refused("usage_line.py gave no line (above)")
    return json.loads(p.stdout)


def parse_args(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--story", required=True, help="the ADO work item ID")
    pick = ap.add_mutually_exclusive_group(required=True)
    pick.add_argument("--session", nargs="+", metavar="ID", help="session ID prefixes, as usage_line.py takes them")
    pick.add_argument("--latest", action="store_true", help="the session written to most recently")
    for opt in ("--engine", "--cwd", "--date", "--started", "--done", "--idle-cap", "--copilot-home", "--claude-root"):
        ap.add_argument(opt, help="passed on to usage_line.py")
    ap.add_argument("--shared", help=argparse.SUPPRESS)
    ap.add_argument("--again", action="store_true", help="a new line for a session that went on after its line")
    ap.add_argument("--dry-run", action="store_true", help="show the line and the write; write nothing")
    ap.add_argument("--org", default=ORG, help=f"the ADO organisation (default {ORG})")
    a = ap.parse_args(argv)
    if not a.story.isdigit():
        ap.error("--story takes an ADO work item ID")
    if a.shared:
        ap.error("--shared is not handled yet (DK7); write a shared session's line by hand")
    return a


def usage_args(a):
    out = ["--session", *a.session] if a.session else ["--latest"]
    for name in ("engine", "cwd", "date", "started", "done", "idle_cap", "copilot_home", "claude_root"):
        v = getattr(a, name)
        if v is not None:
            out += ["--" + name.replace("_", "-"), v]
    return out


def main(argv=None, ado=None):
    a = parse_args(argv)
    try:
        usage = run_usage_line(usage_args(a))
        r = record_usage(int(a.story), usage, ado or AzAdo(a.org), a.again, a.dry_run)
    except Conflict as e:
        print(f"record_story_usage: story {a.story}: {e}. Nothing was written. Run it again to read the new body.",
              file=sys.stderr)
        return 1
    except (Refused, AdoError) as e:
        print(f"record_story_usage: {e}. Nothing was written.", file=sys.stderr)
        return 1
    for n in r["notes"]:
        print(f"record_story_usage: {n}", file=sys.stderr)
    print(r["line"])
    totals = f"; AI Tokens {r['ai_tokens']:,}, Agent Minutes {r['agent_minutes']:,}" if r["fields"] else ""
    if r["written"]:
        print(f"Written to story {r['story']} ({r['type']}): rev {r['rev_before']} to {r['rev_after']}{totals}")
    else:
        print(f"Dry run, nothing written. Story {r['story']} ({r['type']}) is at rev {r['rev_before']}; "
              f"the line would be added{totals}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
