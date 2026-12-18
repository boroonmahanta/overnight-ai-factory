"""Tests for tools/record_story_usage.py (DK7, ADO 4438). No live ADO.

- The sessions are DK6's fixtures (fixtures/usage_line), run through the real tools/usage_line.py.
- The stories are fixtures/record_story_usage/work-items.json, held by FakeAdo, which applies a
  JSON Patch the way ADO does: the /rev test first, then the fields, and the revision goes up.
- The az layer is tested with subprocess.run replaced, so no az command is run.

Run: python3 -B -m unittest discover -s tools/tests
"""
import contextlib
import copy
import importlib.util
import io
import json
import subprocess
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
USAGE_FIXTURES = HERE / "fixtures" / "usage_line"
FIXTURES = HERE / "fixtures" / "record_story_usage"


def _load(name, folder=HERE.parent):
    spec = importlib.util.spec_from_file_location(name, folder / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rsu = _load("record_story_usage")
ITEMS = json.loads((FIXTURES / "work-items.json").read_text(encoding="utf-8"))
TYPE_FIELDS = json.loads((FIXTURES / "type-fields.json").read_text(encoding="utf-8"))
SOURCES = ["--copilot-home", str(USAGE_FIXTURES / "copilot"), "--claude-root", str(USAGE_FIXTURES / "claude" / "projects")]
_USAGE = {}

CLI_LINE = ("Time and tokens | 2026-12-17 | copilot-cli | session af7d6b79 | model mai-code-2-flash (auto) "
            "| active 0 h 00 min | output 29 | processed 37,127 | cache reads 19,456 | AI credits 0.20 "
            "| source session-files | started open | done open")


def usage(session):
    """usage_line.py --json for one of DK6's fixture sessions, measured on 17 December 2026."""
    if session not in _USAGE:
        with contextlib.redirect_stderr(io.StringIO()):
            _USAGE[session] = rsu.run_usage_line(["--session", session, "--date", "2026-12-17", *SOURCES])
    return copy.deepcopy(_USAGE[session])


class FakeAdo:
    """One story, patched as ADO does. changed_meanwhile: someone edits it right after it is read."""

    def __init__(self, name, changed_meanwhile=False):
        self.item = copy.deepcopy(ITEMS[name])
        self.changed_meanwhile = changed_meanwhile
        self.patches = []

    def get_item(self, story_id):
        assert story_id == self.item["id"], story_id
        got = copy.deepcopy(self.item)
        if self.changed_meanwhile:
            self.item["rev"] += 1
            self.item["fields"]["System.Title"] = "Edited by someone else"
        return got

    def type_fields(self, project, wtype):
        assert project == "getai-overnight-ai-factory", project
        return set(TYPE_FIELDS[wtype])

    def patch_item(self, story_id, ops):
        self.patches.append(copy.deepcopy(ops))
        if ops[0] != {"op": "test", "path": "/rev", "value": self.item["rev"]}:
            raise rsu.Conflict("the story changed after it was read")
        for op in ops[1:]:
            assert op["op"] == "add" and op["path"].startswith("/fields/"), op
            self.item["fields"][op["path"][len("/fields/"):]] = op["value"]
        self.item["rev"] += 1
        return copy.deepcopy(self.item)


def record(name, session, **kw):
    ado = FakeAdo(name, kw.pop("changed_meanwhile", False))
    before = copy.deepcopy(ado.item)
    r = rsu.record_usage(before["id"], usage(session), ado, **kw)
    return r, ado, before


class AddsTheLine(unittest.TestCase):
    def test_line_goes_at_the_end_and_the_body_is_kept_byte_for_byte(self):
        r, ado, before = record("div-one-line", "af7d6b79")
        old, new = before["fields"]["System.Description"], ado.item["fields"]["System.Description"]
        self.assertTrue(new.startswith(old))
        self.assertEqual(new, old + "<div>" + CLI_LINE + "</div>")
        self.assertEqual(rsu.body_text_lines(new)[-1], CLI_LINE)
        self.assertTrue(r["written"])
        self.assertEqual((r["rev_before"], r["rev_after"]), (3, 4))

    def test_every_write_is_one_patch_that_tests_rev_first(self):
        _, ado, _ = record("div-one-line", "af7d6b79")
        self.assertEqual(len(ado.patches), 1)
        self.assertEqual(ado.patches[0][0], {"op": "test", "path": "/rev", "value": 3})

    def test_plain_text_body(self):
        _, ado, _ = record("plain-new", "af7d6b79")
        self.assertEqual(ado.item["fields"]["System.Description"],
                         "Scratch for DK0. Removed at the end of the session.<div>" + CLI_LINE + "</div>")
        self.assertEqual((ado.item["fields"]["Custom.AiTokens"], ado.item["fields"]["Custom.AgentMinutes"]), (37127, 0))

    def test_lines_are_found_in_div_br_and_p_bodies(self):
        for name, ids in (("div-one-line", [["11111111"]]), ("br-same-session-twice", [["22222222"], ["22222222"]]),
                          ("p-with-heading", [["33333333"]]), ("plain-new", [])):
            lines = [rsu.parse_line(t) for t in rsu.body_text_lines(ITEMS[name]["fields"]["System.Description"])]
            self.assertEqual([x["ids"] for x in lines if x], ids, name)

    def test_markdown_body_is_refused(self):
        with self.assertRaisesRegex(rsu.Refused, "markdown, not HTML"):
            record("markdown", "af7d6b79")


class Totals(unittest.TestCase):
    def test_fields_are_the_story_totals_not_this_session_alone(self):
        _, ado, _ = record("div-one-line", "af7d6b79")
        self.assertEqual(ado.item["fields"]["Custom.AiTokens"], 50000 + 37127)
        self.assertEqual(ado.item["fields"]["Custom.AgentMinutes"], 20 + 0)

    def test_a_session_counts_once_by_its_last_line(self):
        # 22222222 has two lines (100,000 and 150,000); only the last counts.
        _, ado, _ = record("br-same-session-twice", "b57bd80f")
        self.assertEqual(ado.item["fields"]["Custom.AiTokens"], 150000 + 185362)
        self.assertEqual(ado.item["fields"]["Custom.AgentMinutes"], 25 + 6)

    def test_heading_that_starts_like_a_line_is_not_a_line(self):
        _, ado, _ = record("p-with-heading", "0bb86652")
        self.assertEqual(ado.item["fields"]["Custom.AiTokens"], 6183706 + 60696)
        self.assertEqual(ado.item["fields"]["Custom.AgentMinutes"], 12)

    def test_shared_and_unreadable_lines_are_left_out_with_a_note(self):
        r, ado, _ = record("shared-and-unreadable", "af7d6b79")
        self.assertEqual(ado.item["fields"]["Custom.AiTokens"], 1000 + 37127)
        self.assertEqual(ado.item["fields"]["Custom.AgentMinutes"], 1)
        self.assertEqual(len(r["notes"]), 2)
        self.assertIn("shared sessions are not handled yet", r["notes"][0])
        self.assertIn("cannot be read", r["notes"][1])

    def test_type_without_the_fields_gets_the_line_only(self):
        r, ado, _ = record("epic", "af7d6b79")
        self.assertEqual([op["path"] for op in ado.patches[0]], ["/rev", "/fields/System.Description"])
        self.assertNotIn("Custom.AiTokens", ado.item["fields"])
        self.assertFalse(r["fields"])
        self.assertIn("Epic with no AI Tokens and Agent Minutes fields; only the line is written", r["notes"][-1])

    def test_totals_past_ados_integer_limit_leave_the_fields_alone(self):
        ado = FakeAdo("div-one-line")
        desc = ado.item["fields"]["System.Description"]
        ado.item["fields"]["System.Description"] = desc.replace("processed 50,000", "processed 2,147,480,000")
        r = rsu.record_usage(9101, usage("af7d6b79"), ado)
        self.assertEqual([op["path"] for op in ado.patches[0]], ["/rev", "/fields/System.Description"])
        self.assertFalse(r["fields"])
        self.assertIn("2,147,517,127 tokens pass ADO's integer limit", r["notes"][-1])

    def test_bug_and_task_get_the_fields(self):
        for name, session in (("shared-and-unreadable", "af7d6b79"), ("app-session-earlier", "af7d6b79")):
            r, _, _ = record(name, session)
            self.assertTrue(r["fields"], name)


class Refusals(unittest.TestCase):
    def assertNothingWritten(self, name, session, pattern, **kw):
        ado = FakeAdo(name)
        before = copy.deepcopy(ado.item)
        with self.assertRaisesRegex(rsu.Refused, pattern):
            rsu.record_usage(before["id"], usage(session), ado, **kw)
        self.assertEqual(ado.patches, [])
        self.assertEqual(ado.item, before)

    def test_session_already_in_the_body(self):
        self.assertNothingWritten("app-session-earlier", "b57bd80f", "already has a line on story 9108; .* --again")

    def test_session_inside_a_joined_line(self):
        self.assertNothingWritten("joined-sessions", "b57bd80f", "already has a line on story 9110")

    def test_again_with_no_earlier_line(self):
        self.assertNothingWritten("plain-new", "af7d6b79", "has no line on story 9104 yet", again=True)

    def test_again_when_the_session_has_not_grown(self):
        self.assertNothingWritten("app-session-same", "b57bd80f", "has not grown since its last line", again=True)

    def test_again_never_drops_a_session(self):
        self.assertNothingWritten("joined-sessions", "b57bd80f", "session 77777777 is on an earlier line", again=True)

    def test_shared_usage_is_refused(self):
        u = usage("af7d6b79")
        u["shared"] = "9101"
        ado = FakeAdo("plain-new")
        with self.assertRaisesRegex(rsu.Refused, "shared sessions are not handled yet"):
            rsu.record_usage(9104, u, ado)
        self.assertEqual(ado.patches, [])


class Again(unittest.TestCase):
    def test_again_adds_a_second_line_and_the_last_line_counts(self):
        r, ado, before = record("app-session-earlier", "b57bd80f", again=True)
        old, new = before["fields"]["System.Description"], ado.item["fields"]["System.Description"]
        self.assertTrue(new.startswith(old))
        sessions = [rsu.parse_line(t)["ids"] for t in rsu.body_text_lines(new) if rsu.parse_line(t)]
        self.assertEqual(sessions, [["11111111"], ["b57bd80f"], ["b57bd80f"]])
        # 11111111 (50,000, 20 min) plus b57bd80f's new line (185,362, 6 min); its old line (92,000) no longer counts.
        self.assertEqual(ado.item["fields"]["Custom.AiTokens"], 50000 + 185362)
        self.assertEqual(ado.item["fields"]["Custom.AgentMinutes"], 20 + 6)
        self.assertTrue(r["written"])


class RevisionGuard(unittest.TestCase):
    def test_a_story_changed_meanwhile_is_not_overwritten(self):
        ado = FakeAdo("div-one-line", changed_meanwhile=True)
        with self.assertRaises(rsu.Conflict):
            rsu.record_usage(9101, usage("af7d6b79"), ado)
        self.assertEqual(ado.item["fields"]["System.Title"], "Edited by someone else")
        self.assertEqual(ado.item["fields"]["System.Description"], ITEMS["div-one-line"]["fields"]["System.Description"])
        self.assertNotIn("Custom.AiTokens", ado.item["fields"])
        self.assertEqual(ado.item["rev"], 4)

    def test_dry_run_writes_nothing(self):
        r, ado, before = record("div-one-line", "af7d6b79", dry_run=True)
        self.assertEqual(ado.patches, [])
        self.assertEqual(ado.item, before)
        self.assertFalse(r["written"])
        self.assertEqual((r["ai_tokens"], r["agent_minutes"], r["line"]), (87127, 20, CLI_LINE))


def run_main(*args, ado):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = rsu.main(list(args) + ["--date", "2026-12-17", *SOURCES], ado=ado)
    return code, out.getvalue().strip(), err.getvalue().strip()


class Command(unittest.TestCase):
    def test_runs_usage_line_and_writes(self):
        ado = FakeAdo("plain-new")
        code, out, _ = run_main("--story", "9104", "--session", "af7d6b79", ado=ado)
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines(), [CLI_LINE, "Written to story 9104 (User Story): rev 1 to 2; AI Tokens 37,127, Agent Minutes 0"])
        self.assertEqual(rsu.body_text_lines(ado.item["fields"]["System.Description"])[-1], CLI_LINE)

    def test_started_and_done_pass_through(self):
        ado = FakeAdo("plain-new")
        code, out, _ = run_main("--story", "9104", "--session", "af7d6b79", "--started", "2026-12-17", "--done", "2026-12-17", ado=ado)
        self.assertEqual(code, 0)
        self.assertTrue(out.splitlines()[0].endswith("| started 2026-12-17 | done 2026-12-17"))

    def test_refusal_exits_1_and_says_nothing_was_written(self):
        ado = FakeAdo("app-session-same")
        code, out, err = run_main("--story", "9109", "--session", "b57bd80f", ado=ado)
        self.assertEqual((code, out), (1, ""))
        self.assertIn("already has a line on story 9109", err)
        self.assertIn("Nothing was written.", err)
        self.assertEqual(ado.patches, [])

    def test_conflict_says_run_again(self):
        ado = FakeAdo("plain-new", changed_meanwhile=True)
        code, _, err = run_main("--story", "9104", "--session", "af7d6b79", ado=ado)
        self.assertEqual(code, 1)
        self.assertIn("story 9104: the story changed after it was read. Nothing was written. Run it again", err)

    def test_unknown_session_stops_before_ado(self):
        ado = FakeAdo("plain-new")
        code, _, err = run_main("--story", "9104", "--session", "ffffffff", ado=ado)
        self.assertEqual(code, 1)
        self.assertIn("usage_line: no session ID starts with ffffffff", err)
        self.assertEqual(ado.patches, [])

    def test_shared_flag_is_refused(self):
        with contextlib.redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit) as e:
            rsu.parse_args(["--story", "9104", "--session", "af7d6b79", "--shared", "9101"])
        self.assertEqual(e.exception.code, 2)
        self.assertIn("--shared is not handled yet", err.getvalue())

    def test_story_must_be_an_id(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            rsu.parse_args(["--story", "DK7", "--session", "af7d6b79"])


class AzLayer(unittest.TestCase):
    """AzAdo builds `az rest` commands as the signed-in user; subprocess.run is replaced, nothing runs."""

    def _run(self, ado, call, returncode=0, stdout="{}", stderr=""):
        seen = {}

        def fake_run(cmd, **kw):
            seen["cmd"] = cmd
            if "--body" in cmd:
                seen["body"] = json.loads(Path(cmd[cmd.index("--body") + 1][1:]).read_text(encoding="utf-8"))
                seen["body_file"] = cmd[cmd.index("--body") + 1][1:]
            return subprocess.CompletedProcess(cmd, returncode, stdout, stderr)

        with mock.patch.object(rsu.subprocess, "run", side_effect=fake_run):
            result = call()
        return seen, result

    def test_patch_is_az_rest_with_the_ado_resource_and_a_json_patch_file(self):
        ado = rsu.AzAdo(az="/usr/bin/az")
        ops = [{"op": "test", "path": "/rev", "value": 1}, {"op": "add", "path": "/fields/System.Description", "value": "x"}]
        seen, _ = self._run(ado, lambda: ado.patch_item(4507, ops), stdout='{"rev": 2}')
        cmd = seen["cmd"]
        self.assertEqual(cmd[:4], ["/usr/bin/az", "rest", "--method", "patch"])
        self.assertEqual(cmd[cmd.index("--resource") + 1], "499b84ac-1321-427f-aa17-267ca6975798")
        self.assertEqual(cmd[cmd.index("--url") + 1], "https://dev.azure.com/getai/_apis/wit/workitems/4507?api-version=7.1")
        self.assertEqual(cmd[cmd.index("--headers") + 1], "Content-Type=application/json-patch+json")
        self.assertEqual(seen["body"], ops)
        self.assertFalse(Path(seen["body_file"]).exists())
        self.assertFalse(any("Authorization" in c or "PAT" in c for c in cmd))

    def test_type_fields_url_is_quoted(self):
        ado = rsu.AzAdo(az="/usr/bin/az")
        seen, fields = self._run(ado, lambda: ado.type_fields("getai-overnight-ai-factory", "User Story"),
                                 stdout='{"value": [{"referenceName": "Custom.AiTokens"}]}')
        self.assertEqual(seen["cmd"][seen["cmd"].index("--url") + 1],
                         "https://dev.azure.com/getai/getai-overnight-ai-factory/_apis/wit/workitemtypes/User%20Story/fields?api-version=7.1")
        self.assertEqual(fields, {"Custom.AiTokens"})

    def test_a_failed_rev_test_is_a_conflict(self):
        ado = rsu.AzAdo(az="/usr/bin/az")
        stderr = 'ERROR: Precondition Failed({"message":"TF26071: This work item has been changed by someone else since you opened it."})'
        with self.assertRaises(rsu.Conflict):
            self._run(ado, lambda: ado.patch_item(4507, [{"op": "test", "path": "/rev", "value": 0}]), returncode=1, stderr=stderr)

    def test_other_failures_are_errors(self):
        ado = rsu.AzAdo(az="/usr/bin/az")
        with self.assertRaisesRegex(rsu.AdoError, "Please run 'az login'") as e:
            self._run(ado, lambda: ado.get_item(4507), returncode=1, stderr="ERROR: Please run 'az login' to setup account.")
        self.assertNotIsInstance(e.exception, rsu.Conflict)

    def test_no_az_is_an_error(self):
        ado = rsu.AzAdo(az="")
        ado.az = None
        with self.assertRaisesRegex(rsu.AdoError, "az is not installed"):
            ado.get_item(4507)


if __name__ == "__main__":
    unittest.main()
