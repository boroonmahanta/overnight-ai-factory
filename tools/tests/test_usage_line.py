"""Tests for tools/usage_line.py (DK6, ADO 4437).

The fixtures in fixtures/usage_line/ are four real test sessions with no client data, stripped by
strip_session.py to the fields the script reads:
- af7d6b79: Copilot CLI 1.0.116, one prompt, Auto chose mai-code-2-flash (17 December 2026).
- b57bd80f: the GitHub Copilot app 1.2.0 (runtime 1.0.106-8), the same prompt twice: first on
  Auto (GPT-6 Luna), then on Claude Opus 5.5 picked by hand; closed by the app after 10 idle minutes.
- 23fe9fee: spike 0.17's VS Code test session: only an end-of-session summary, no workspace.yaml.
- 0bb86652: spike 0.20's `claude -p` test session (Claude Code CLI).
- eeeeeeee: a made-up empty app folder, like the ones the app leaves when it opens.
The expected numbers were checked by hand against the unstripped files (docs/plans/day-kit/usage-script.md).

Run: python3 -B -m unittest discover -s tools/tests
"""
import contextlib
import importlib.util
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures" / "usage_line"


def _load(name, folder=HERE.parent):
    spec = importlib.util.spec_from_file_location(name, folder / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


usage_line = _load("usage_line")
session_usage = _load("session_usage")
strip_session = _load("strip_session", HERE)

CLI = "af7d6b79-ba0f-4cea-b666-8e4ddb91fec9"
APP = "b57bd80f-c0a6-4954-9304-9b7421533d99"


def run(*args, copilot=FIXTURES / "copilot", claude=FIXTURES / "claude" / "projects"):
    out, err = io.StringIO(), io.StringIO()
    argv = list(args) + ["--copilot-home", str(copilot), "--claude-root", str(claude)]
    if "--date" not in args:
        argv += ["--date", "2026-12-17"]
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = usage_line.main(argv)
    return code, out.getvalue().strip(), err.getvalue().strip()


class Lines(unittest.TestCase):
    def test_copilot_cli_session(self):
        code, out, _ = run("--session", "af7d6b79")
        self.assertEqual(code, 0)
        self.assertEqual(out, "Time and tokens | 2026-12-17 | copilot-cli | session af7d6b79 | model mai-code-2-flash (auto) "
                              "| active 0 h 00 min | output 29 | processed 37,127 | cache reads 19,456 | AI credits 0.20 "
                              "| source session-files | started open | done open")

    def test_copilot_app_session(self):
        # Auto wrote 29 output tokens, Claude Opus 5.5 (picked by hand) 74, so Opus is the model.
        # The app closed the session 10 idle minutes after the last call: not active time (6, not 16).
        code, out, _ = run("--session", "b57bd80f")
        self.assertEqual(code, 0)
        self.assertEqual(out, "Time and tokens | 2026-12-17 | copilot-app | session b57bd80f | model claude-opus-5.5 (manual) "
                              "| active 0 h 06 min | output 103 | processed 185,362 | cache reads 92,533 | AI credits 30.65 "
                              "| source session-files | started open | done open")

    def test_claude_code_session_matches_session_usage(self):
        code, out, _ = run("--session", "0bb86652")
        self.assertEqual(code, 0)
        self.assertEqual(out, "Time and tokens | 2026-12-17 | claude-code | session 0bb86652 | model claude-sonnet-5-5 (manual) "
                              "| active 0 h 00 min | output 4 | processed 60,696 | cache reads 0 | AI credits none "
                              "| source transcript | started open | done open")
        rows = session_usage.collect(FIXTURES / "claude" / "projects" / "-tmp-dk6-test", 10)
        self.assertEqual((rows[0]["output"], rows[0]["processed"], rows[0]["cache_read"]), (4, 60696, 0))

    def test_vscode_summary_needs_engine_then_uses_summary(self):
        code, _, err = run("--session", "23fe9fee")
        self.assertEqual(code, 1)
        self.assertIn("give --engine", err)
        code, out, err = run("--session", "23fe9fee", "--engine", "vscode")
        self.assertEqual(code, 0)
        self.assertIn("end-of-session summary", err)
        self.assertEqual(out, "Time and tokens | 2026-12-17 | vscode | session 23fe9fee | model gpt-6-luna (unknown) "
                              "| active 0 h 00 min | output 150 | processed 82,726 | cache reads 27,633 | AI credits 0.65 "
                              "| source session-files | started open | done open")

    def test_dates_and_shared(self):
        code, out, _ = run("--session", "af7d6b79", "--date", "2026-12-21", "--started", "2026-12-21",
                           "--done", "2026-12-22", "--shared", "4438")
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith("Time and tokens | 2026-12-21 | copilot-cli |"))
        self.assertTrue(out.endswith("| started 2026-12-21 | done 2026-12-22 | shared 4438"))

    def test_bad_dates_and_shared_refused(self):
        for bad in (["--started", "21 Dec"], ["--done", "2026-12"], ["--date", "open"], ["--shared", "DK7"]):
            with self.subTest(bad=bad), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    usage_line.main(["--session", "af7d6b79"] + bad)

    def test_json(self):
        code, out, _ = run("--session", "b57bd80f", "--json")
        self.assertEqual(code, 0)
        r = json.loads(out)
        self.assertEqual(r["sessions"], [APP])
        self.assertEqual((r["model"], r["model_choice"], r["calls"]), ("claude-opus-5.5", "manual", 4))
        self.assertEqual((r["output"], r["processed"], r["cache_reads"], r["active_min"]), (103, 185362, 92533, 6))
        self.assertEqual(r["nano_credits"], 30652436000)
        self.assertEqual(r["ai_credits"], 30.652436)
        self.assertTrue(r["line"].startswith("Time and tokens | 2026-12-17 | copilot-app"))


class Choosing(unittest.TestCase):
    def test_latest_by_engine_and_folder(self):
        self.assertIn("session af7d6b79", run("--latest", "--engine", "copilot-cli")[1])
        self.assertIn("session 0bb86652", run("--latest", "--engine", "claude-code")[1])
        self.assertIn("session b57bd80f", run("--latest", "--cwd", "/tmp/dk6-app-test")[1])

    def test_cwd_needs_latest(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            usage_line.main(["--session", "af7d6b79", "--cwd", "/tmp"])

    def test_unknown_and_ambiguous_prefix(self):
        code, _, err = run("--session", "deadbeef")
        self.assertEqual((code, "no session ID starts with deadbeef" in err), (1, True))
        code, _, err = run("--session", "")
        self.assertEqual(code, 1)
        self.assertIn("matches", err)

    def test_empty_session_refused(self):
        code, _, err = run("--session", "eeeeeeee")
        self.assertEqual(code, 1)
        self.assertIn("no token counts", err)

    def test_engines_never_mixed(self):
        code, _, err = run("--session", "af7d6b79", "b57bd80f")
        self.assertEqual(code, 1)
        self.assertIn("one line per engine", err)

    def test_wrong_engine_refused(self):
        code, _, err = run("--session", "af7d6b79", "--engine", "copilot-app")
        self.assertEqual(code, 1)
        self.assertIn("made by copilot-cli", err)


def _copy_session(tmp, src_id, new_id, keep_source=False):
    """A second CLI session made from the fixture: a copy with a new ID, or a fork that keeps the source's records."""
    store = tmp / "copilot" / "session-state"
    shutil.copytree(FIXTURES / "copilot" / "session-state" / src_id, store / new_id)
    for name in ("events.jsonl", "workspace.yaml"):
        p = store / new_id / name
        text = p.read_text(encoding="utf-8")
        if name == "workspace.yaml" or not keep_source:
            text = text.replace(src_id, new_id)
        p.write_text(text, encoding="utf-8")
    return store


class AddingSessions(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(FIXTURES / "copilot", self.tmp / "copilot")
        self.addCleanup(shutil.rmtree, self.tmp)

    def test_two_sessions_added(self):
        _copy_session(self.tmp, CLI, "11111111-2222-4333-8444-555555555555")
        code, out, _ = run("--session", "af7d6b79", "11111111", copilot=self.tmp / "copilot")
        self.assertEqual(code, 0)
        self.assertIn("| session 11111111+af7d6b79 |", out)  # same start time: by ID
        self.assertIn("| output 58 | processed 74,254 | cache reads 38,912 | AI credits 0.39 |", out)

    def test_fork_records_counted_once(self):
        # A copy that keeps the original's accounting IDs: its calls are the original's, so they count once.
        _copy_session(self.tmp, CLI, "33333333-2222-4333-8444-555555555555", keep_source=True)
        code, out, err = run("--session", "af7d6b79", "33333333", copilot=self.tmp / "copilot")
        self.assertEqual(code, 0)
        self.assertIn("| output 29 | processed 37,127 |", out)
        self.assertIn("recorded for another session", err)

    def test_same_session_twice_counted_once(self):
        code, out, _ = run("--session", "af7d6b79", "af7d6b79-ba0f")
        self.assertEqual(code, 0)
        self.assertIn("| session af7d6b79 | model mai-code-2-flash (auto) | active 0 h 00 min | output 29 |", out)


def _event(t, data, ts, eid):
    return json.dumps({"type": t, "id": eid, "timestamp": ts, "data": data})


def _usage(model, out, is_auto=None, seq=1, sid="99999999-0000-4000-8000-000000000000"):
    u = {"model": model, "inputTokens": 100, "outputTokens": out, "cacheReadTokens": 40, "cacheWriteTokens": 10,
         "accounting": {"sourceSessionId": sid, "sequence": seq}, "copilotUsage": {"totalNanoAiu": 1_000_000_000}}
    if is_auto is not None:
        u["isAuto"] = is_auto
    return {"usage": u}


class ModelChoice(unittest.TestCase):
    SID = "99999999-0000-4000-8000-000000000000"

    def session(self, events, client="github/cli", extra_yaml=""):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp)
        folder = tmp / "copilot" / "session-state" / self.SID
        folder.mkdir(parents=True)
        (folder / "workspace.yaml").write_text(f"id: {self.SID}\ncwd: /tmp/x\nclient_name: {client}\n{extra_yaml}", encoding="utf-8")
        (folder / "events.jsonl").write_text("\n".join(events) + "\n", encoding="utf-8")
        return tmp

    def line(self, tmp, *extra):
        code, out, err = run("--session", "99999999", *extra, copilot=tmp / "copilot")
        self.assertEqual(code, 0, err)
        return out

    def test_flag_on_the_call_wins(self):
        tmp = self.session([
            _event("session.model_change", {"newModel": "auto"}, "2026-12-17T00:00:00Z", "a"),
            _event("session.usage_record", _usage("gpt-6-luna", 10, is_auto=False), "2026-12-17T00:00:01Z", "b"),
        ])
        self.assertIn("model gpt-6-luna (manual)", self.line(tmp))

    def test_no_flag_uses_the_choice_in_force(self):
        tmp = self.session([
            _event("session.model_change", {"newModel": "auto"}, "2026-12-17T00:00:00Z", "a"),
            _event("session.usage_record", _usage("mai-code-2-flash", 5, seq=1), "2026-12-17T00:00:01Z", "b"),
            _event("session.model_change", {"newModel": "claude-sonnet-5.5"}, "2026-12-17T00:01:00Z", "c"),
            _event("session.usage_record", _usage("claude-sonnet-5.5", 50, seq=2), "2026-12-17T00:01:01Z", "d"),
        ])
        self.assertIn("model claude-sonnet-5.5 (manual)", self.line(tmp))

    def test_same_model_both_ways(self):
        tmp = self.session([
            _event("session.usage_record", _usage("gpt-6-luna", 5, is_auto=True, seq=1), "2026-12-17T00:00:01Z", "b"),
            _event("session.usage_record", _usage("gpt-6-luna", 5, is_auto=False, seq=2), "2026-12-17T00:00:02Z", "c"),
        ])
        self.assertIn("model gpt-6-luna (auto and manual)", self.line(tmp))

    def test_choice_not_recorded(self):
        tmp = self.session([_event("session.usage_record", _usage("gpt-6-luna", 5), "2026-12-17T00:00:01Z", "b")])
        self.assertIn("model gpt-6-luna (unknown)", self.line(tmp))

    def test_never_prints_text(self):
        secret = "CLIENT-NAME-SHOULD-NEVER-APPEAR"
        tmp = self.session([
            _event("user.message", {"content": secret}, "2026-12-17T00:00:00Z", "a"),
            _event("session.usage_record", _usage("gpt-6-luna", 5, is_auto=True), "2026-12-17T00:00:01Z", "b"),
            _event("assistant.message", {"content": secret, "model": "gpt-6-luna"}, "2026-12-17T00:00:02Z", "c"),
        ], extra_yaml=f"name: '{secret}'\n")
        for extra in ((), ("--json",)):
            code, out, err = run("--session", "99999999", *extra, copilot=tmp / "copilot")
            self.assertEqual(code, 0)
            self.assertNotIn(secret, out + err)

    def test_long_gaps_not_active(self):
        tmp = self.session([
            _event("session.start", {}, "2026-12-17T00:00:00Z", "a"),
            _event("session.usage_record", _usage("gpt-6-luna", 5, is_auto=True), "2026-12-17T00:09:00Z", "b"),
            _event("user.message", {}, "2026-12-17T01:00:00Z", "c"),
            _event("session.usage_record", _usage("gpt-6-luna", 5, is_auto=True, seq=2), "2026-12-17T01:05:00Z", "d"),
        ])
        self.assertIn("| active 0 h 14 min |", self.line(tmp))


class Stripping(unittest.TestCase):
    def test_keeps_counts_drops_text(self):
        e = {"type": "session.usage_record", "id": "x", "timestamp": "t", "data": {"usage": {
            "model": "m", "isAuto": True, "inputTokens": 3, "outputTokens": 2, "cacheReadTokens": 1,
            "apiCallId": "secret-call", "copilotUsage": {"totalNanoAiu": 9, "tokenDetails": [1]},
            "accounting": {"sourceSessionId": "s", "sequence": 1, "usageId": "long"}}}}
        self.assertEqual(strip_session.strip_copilot_event(e), {"type": "session.usage_record", "id": "x", "timestamp": "t",
            "data": {"usage": {"model": "m", "isAuto": True, "inputTokens": 3, "outputTokens": 2, "cacheReadTokens": 1,
                               "accounting": {"sourceSessionId": "s", "sequence": 1}, "copilotUsage": {"totalNanoAiu": 9}}}})
        msg = {"type": "user.message", "id": "y", "timestamp": "t", "data": {"content": "client text"}}
        self.assertEqual(strip_session.strip_copilot_event(msg)["data"], {})


if __name__ == "__main__":
    unittest.main()
