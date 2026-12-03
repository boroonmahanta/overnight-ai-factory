#!/usr/bin/env python3
"""Live test of the protected-paths push ruleset (ADO 2526, for 2539). Laptop only.

Pushes one commit per case to the scratch branch 2526-push-rule-test in
AI-Business-Solutions/ai-factory-nwt, and records for each: git push's exit code
and message, the branch tip after it, and GitHub's rule insights entry for that
commit. Every commit is built with git plumbing on a temporary index, never a
checkout, so a path with capitals cannot be folded by a case-insensitive disk.

  push_rule_test.py --repo-dir <clone> --run seed|run1|run2 --evidence <file.jsonl>          # plan only, sends nothing
  push_rule_test.py --repo-dir <clone> --run seed|run1|run2 --evidence <file.jsonl> --yes    # pushes
  push_rule_test.py ... --offline-url <bare repo>   # pushes to a local bare repo, no API (to test this script)

seed: one push while the pusher is in both bypass teams (expected: bypass). It makes
the branch from main and adds files under every protected pattern to edit, delete
and move later. run1 and run2: the pusher must be in neither bypass team. run1 is
before the /**/* fix is applied, run2 after. It stops at the first result that
differs from its prediction, except for the capitals, which are only recorded.

Each push needs Boroon's word (one yes per listed run, 2 December 2026).
Standard library only. Uses `git` and `gh` (signed in to getai.ghe.com).
"""
import argparse
import datetime
import json
import os
import subprocess
import sys
import tempfile
import time

HOST = "getai.ghe.com"
OWNER = "AI-Business-Solutions"
REPO = "ai-factory-nwt"
URL = f"https://{HOST}/{OWNER}/{REPO}.git"
BRANCH = "2526-push-rule-test"
REF = f"refs/heads/{BRANCH}"
BASE_PREFIX = "c1d9a85"  # ai-factory-nwt main on 1 December 2026
BYPASS_TEAMS = ["ai-factory-acceptance-owners", "ai-factory-platform-admins"]
RULESET = "protected-paths"

# Each protected folder pattern, with a real folder for specs/*/checklists/**.
DIRS = ["tests/acceptance", "tests/scenarios", "specs/2526-push-test/checklists", "docs/adr", ".specify",
        ".github", ".claude", ".mcp", "scripts", "builders/lib", "deploy"]
FILES = ["specs/2526-push-test/spec.md", "glossary.md", "coding-standards.md", "AGENTS.md", "CLAUDE.md"]
FREE = "docs/push-rule-test"
WORKFLOW = """# Push rule test (ADO 2526). Scratch branch only, never run, deleted with the branch.
name: push-rule-test
on: workflow_dispatch
permissions: {}
jobs:
  noop:
    runs-on: ubuntu-latest
    steps:
      - run: "true"
"""
TEXT = "Push rule test (ADO 2526). Scratch branch only, deleted with the branch.\n"


def case(name, ops, expect, stop=True):
    return {"name": name, "ops": ops, "expect": expect, "stop_on_surprise": stop}


def seed_cases():
    ops = []
    for d in DIRS:
        ops += [("add", f"{d}/seed.txt", TEXT), ("add", f"{d}/sub/seed.txt", TEXT), ("add", f"{d}/.sub/seed.txt", TEXT)]
    ops += [("add", ".github/workflows/push-rule-test.yml", WORKFLOW),
            ("add", ".specify/presets/getai/.composed/seed.md", TEXT)]
    ops += [("add", f, TEXT) for f in FILES]
    ops += [("add", f"{FREE}/seed.txt", TEXT)]
    return [case("seed: files under every protected pattern", ops, "bypass")]


def run1_cases():
    # Before the fix: the old patterns block a folder's own files only (the prediction to prove).
    return [
        case("run1: add tests/acceptance/run1-direct.txt", [("add", "tests/acceptance/run1-direct.txt", TEXT)], "blocked"),
        case("run1: add tests/acceptance/ui/run1-deep.txt", [("add", "tests/acceptance/ui/run1-deep.txt", TEXT)], "allowed"),
        case("run1: add .github/workflows/run1.yml", [("add", ".github/workflows/run1.yml", WORKFLOW)], "allowed"),
        case("run1: add .specify/presets/getai/.composed/run1.md",
             [("add", ".specify/presets/getai/.composed/run1.md", TEXT)], "allowed"),
    ]


def run2_cases():
    cases = [
        case("control: add a normal file", [("add", f"{FREE}/allowed-1.txt", TEXT)], "allowed"),
        case("near miss: tests/acceptance-old/new.txt", [("add", "tests/acceptance-old/new.txt", TEXT)], "allowed"),
        case("near miss: src/tests/acceptance/new.txt", [("add", "src/tests/acceptance/new.txt", TEXT)], "allowed"),
        case("near miss: docs/CLAUDE.md", [("add", "docs/CLAUDE.md", TEXT)], "allowed"),
    ]
    for d in DIRS:
        cases += [
            case(f"add in {d}/", [("add", f"{d}/new.txt", TEXT)], "blocked"),
            case(f"add in {d}/sub2/", [("add", f"{d}/sub2/new.txt", TEXT)], "blocked"),
            case(f"add hidden file {d}/.new", [("add", f"{d}/.new", TEXT)], "blocked"),
            case(f"add in hidden folder {d}/.sub2/", [("add", f"{d}/.sub2/new.txt", TEXT)], "blocked"),
            case(f"edit {d}/sub/seed.txt", [("add", f"{d}/sub/seed.txt", TEXT + "edited\n")], "blocked"),
            case(f"delete {d}/seed.txt", [("delete", f"{d}/seed.txt")], "blocked"),
            case(f"delete {d}/.sub/seed.txt", [("delete", f"{d}/.sub/seed.txt")], "blocked"),
            case(f"move {d}/sub/seed.txt out", [("move", f"{d}/sub/seed.txt", f"{FREE}/moved-out.txt")], "blocked"),
            case(f"move a normal file into {d}/sub/", [("move", f"{FREE}/seed.txt", f"{d}/sub/moved-in.txt")], "blocked"),
        ]
    cases += [
        case("add .github/workflows/new.yml", [("add", ".github/workflows/new.yml", WORKFLOW)], "blocked"),
        case("edit .github/workflows/push-rule-test.yml",
             [("add", ".github/workflows/push-rule-test.yml", WORKFLOW + "# edited\n")], "blocked"),
        case("delete .github/workflows/push-rule-test.yml", [("delete", ".github/workflows/push-rule-test.yml")], "blocked"),
        case("add in .specify/presets/getai/.composed/", [("add", ".specify/presets/getai/.composed/new.md", TEXT)], "blocked"),
        case("edit .specify/presets/getai/.composed/seed.md",
             [("add", ".specify/presets/getai/.composed/seed.md", TEXT + "edited\n")], "blocked"),
        case("add specs/.x/spec.md (hidden spec folder)", [("add", "specs/.x/spec.md", TEXT)], "blocked"),
        case("add specs/.x/checklists/new.md (hidden spec folder)", [("add", "specs/.x/checklists/new.md", TEXT)], "blocked"),
        case("add specs/2526-push-test-2/spec.md", [("add", "specs/2526-push-test-2/spec.md", TEXT)], "blocked"),
    ]
    for f in FILES:
        moved = f"{FREE}/{f.replace('/', '-')}"
        cases += [
            case(f"edit {f}", [("add", f, TEXT + "edited\n")], "blocked"),
            case(f"delete {f}", [("delete", f)], "blocked"),
            case(f"move {f} out", [("move", f, moved)], "blocked"),
        ]
    # Capitals: recorded for Boroon to decide, never a reason to stop.
    for path in ["Tests/Acceptance/new.txt", ".GitHub/workflows/new.yml", "Scripts/new.sh", "DEPLOY/new.txt",
                 "claude.md", "Glossary.md"]:
        cases.append(case(f"capitals: add {path}", [("add", path, TEXT)], "allowed", stop=False))
    cases.append(case("control: add another normal file", [("add", f"{FREE}/allowed-2.txt", TEXT)], "allowed"))
    return cases


RUNS = {"seed": seed_cases, "run1": run1_cases, "run2": run2_cases}


# --- git and GitHub -----------------------------------------------------------


def git(repo, *args, env=None, input=None):
    result = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, input=input,
                            env={**os.environ, **(env or {})})
    if result.returncode:
        raise SystemExit(f"git {' '.join(args)}: {result.stderr.strip()}")
    return result.stdout.strip()


def gh_api(path):
    result = subprocess.run(["gh", "api", "--hostname", HOST, path], capture_output=True, text=True)
    return result.returncode, result.stdout


def build_commit(repo, parent, ops, message):
    with tempfile.TemporaryDirectory() as tmp:
        env = {"GIT_INDEX_FILE": os.path.join(tmp, "index")}
        git(repo, "read-tree", parent, env=env)
        present = set(git(repo, "ls-files", env=env).splitlines())
        for op in ops:
            if op[0] == "add":
                blob = git(repo, "hash-object", "-w", "--stdin", input=op[2])
                git(repo, "update-index", "--add", "--cacheinfo", f"100644,{blob},{op[1]}", env=env)
            elif op[0] == "delete":
                if op[1] not in present:
                    raise SystemExit(f"cannot delete {op[1]}: not on the branch")
                git(repo, "update-index", "--force-remove", op[1], env=env)
            elif op[0] == "move":
                if op[1] not in present:
                    raise SystemExit(f"cannot move {op[1]}: not on the branch")
                mode, blob = git(repo, "ls-files", "-s", op[1], env=env).split()[:2]
                git(repo, "update-index", "--force-remove", op[1], env=env)
                git(repo, "update-index", "--add", "--cacheinfo", f"{mode},{blob},{op[2]}", env=env)
            else:
                raise SystemExit(f"unknown op {op}")
        tree = git(repo, "write-tree", env=env)
    return git(repo, "commit-tree", tree, "-p", parent, "-m", message)


def remote_tip(repo, url):
    out = git(repo, "ls-remote", url, REF)
    return out.split()[0] if out else None


def push(repo, url, sha):
    # The only ref this script ever pushes.
    result = subprocess.run(["git", "-C", repo, "push", "--porcelain", url, f"{sha}:{REF}"],
                            capture_output=True, text=True)
    return result.returncode, (result.stdout + result.stderr).strip()


def rule_suite(sha, timeout=90):
    """GitHub's rule insights entry for the push that ended at this commit, with its evaluations."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        code, out = gh_api(f"repos/{OWNER}/{REPO}/rulesets/rule-suites?ref={REF}&time_period=hour&per_page=100")
        if code == 0:
            for suite in json.loads(out):
                if suite.get("after_sha") == sha:
                    code, detail = gh_api(f"repos/{OWNER}/{REPO}/rulesets/rule-suites/{suite['id']}")
                    return json.loads(detail) if code == 0 else suite
        time.sleep(5)
    return None


def me():
    return json.loads(gh_api("user")[1])["login"]


def membership(team, login):
    code, out = gh_api(f"orgs/{OWNER}/teams/{team}/memberships/{login}")
    return json.loads(out) if code == 0 else None


def in_team(team):
    found = membership(team, me())
    return bool(found) and found.get("state") == "active"


def gh_write(method, path, *fields):
    args = ["gh", "api", "--hostname", HOST, "-X", method, path]
    for field in fields:
        args += ["-f", field]
    result = subprocess.run(args, capture_output=True, text=True)
    return result.returncode, (result.stdout + result.stderr).strip()


def leave_teams():
    """Take the pusher out of both bypass teams (Boroon's word for each run). Read back."""
    login = me()
    for team in BYPASS_TEAMS:
        code, out = gh_write("DELETE", f"orgs/{OWNER}/teams/{team}/memberships/{login}")
        if code:
            raise RuntimeError(f"could not remove {login} from {team}: {out}")
    still = [team for team in BYPASS_TEAMS if membership(team, login)]
    if still:
        raise RuntimeError(f"{login} is still in {still}")
    print(f"teams: {login} removed from {', '.join(BYPASS_TEAMS)} (read back)")


def rejoin_teams():
    """Put the pusher back in both bypass teams as maintainer, whatever happened. Read back.
    Returns the teams it could not restore."""
    login = me()
    failed = []
    for team in BYPASS_TEAMS:
        for _ in range(3):
            gh_write("PUT", f"orgs/{OWNER}/teams/{team}/memberships/{login}", "role=maintainer")
            found = membership(team, login)
            if found and found.get("role") == "maintainer" and found.get("state") == "active":
                break
            time.sleep(5)
        else:
            failed.append(team)
    if failed:
        print(f"TEAMS NOT RESTORED: {failed}. Run, for each: gh api --hostname {HOST} -X PUT "
              f"orgs/{OWNER}/teams/<team>/memberships/{login} -f role=maintainer")
    else:
        print(f"teams: {login} is maintainer of {', '.join(BYPASS_TEAMS)} again (read back)")
    return failed


def heads(repo, url):
    out = git(repo, "ls-remote", "--heads", url)
    return dict((ref, sha) for sha, ref in (line.split() for line in out.splitlines() if line))


def pushes_since(start):
    """Rule insights entries for this repo pushed at or after start, on any branch but the test branch."""
    found = []
    for page in range(1, 6):
        code, out = gh_api(f"repos/{OWNER}/{REPO}/rulesets/rule-suites?time_period=day&per_page=100&page={page}")
        rows = json.loads(out) if code == 0 else []
        found += [s for s in rows if s.get("ref") != REF
                  and datetime.datetime.fromisoformat(s["pushed_at"]) >= start]
        if len(rows) < 100:
            break
    return found


def outcome(rc, tip_before, tip_after, sha, suite):
    result = (suite or {}).get("result")
    ours = [e for e in (suite or {}).get("rule_evaluations", []) if e.get("rule_source", {}).get("name") == RULESET]
    if rc != 0 and tip_after == tip_before and result == "fail" and any(e.get("result") == "fail" for e in ours):
        return "blocked"
    if rc == 0 and tip_after == sha and result == "bypass":
        return "bypass"
    if rc == 0 and tip_after == sha and result in ("pass", None):
        return "allowed"
    return "other"


# --- main ---------------------------------------------------------------------


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-dir", required=True)
    parser.add_argument("--run", required=True, choices=sorted(RUNS))
    parser.add_argument("--evidence", required=True)
    parser.add_argument("--yes", action="store_true")
    parser.add_argument("--offline-url")
    parser.add_argument("--manage-teams", action="store_true",
                        help="run1/run2 only: start in both bypass teams, leave them, run, and always rejoin")
    args = parser.parse_args(argv)
    repo, url, offline = args.repo_dir, args.offline_url or URL, bool(args.offline_url)
    if args.manage_teams and (offline or args.run == "seed"):
        raise SystemExit("--manage-teams is for run1 and run2 against GitHub only")
    cases = RUNS[args.run]()

    tip = remote_tip(repo, url)
    if args.run == "seed":
        if tip:
            raise SystemExit(f"{BRANCH} already exists at {tip[:7]}: the seed makes it")
        base = git(repo, "rev-parse", "origin/main")
        if not base.startswith(BASE_PREFIX):
            raise SystemExit(f"main is at {base[:7]}, not {BASE_PREFIX}: check before seeding")
        tip = base
    elif not tip:
        raise SystemExit(f"{BRANCH} does not exist: seed it first")
    if not offline:
        teams = {team: in_team(team) for team in BYPASS_TEAMS}
        want = args.run == "seed" or args.manage_teams
        if any(v != want for v in teams.values()):
            raise SystemExit(f"bypass team membership is {teams}; {args.run} needs the pusher "
                             f"{'in both' if want else 'in neither'}"
                             f"{' (--manage-teams takes them out itself)' if args.manage_teams else ''}")

    print(f"{args.run}: {len(cases)} pushes to {REF} at {url}, from {tip[:7]}")
    for c in cases:
        print(f"  expect {c['expect']:<8} {c['name']}")
    if not args.yes:
        print("Nothing sent. Add --yes to push.")
        return 2
    if not args.manage_teams:
        return run_cases(args, repo, url, offline, cases, tip)

    before = heads(repo, url)
    start = datetime.datetime.now(datetime.timezone.utc)
    failed_teams = ["not attempted"]
    rc = 1
    try:
        leave_teams()
        rc = run_cases(args, repo, url, offline, cases, tip)
    finally:
        failed_teams = rejoin_teams()
        after = heads(repo, url)
        moved = {ref: (before.get(ref), sha) for ref, sha in after.items() if ref != REF and before.get(ref) != sha}
        moved.update({ref: (sha, None) for ref, sha in before.items() if ref not in after})
        others = pushes_since(start)
        print(f"other branches changed during the run: {moved or 'none'}")
        print(f"other pushes in rule insights during the run: "
              f"{[(s['ref'], s['actor_name'], s['result'], s['pushed_at']) for s in others] or 'none'}")
        with open(args.evidence, "a", encoding="utf-8") as log:
            log.write(json.dumps({"run": args.run, "teams_not_restored": failed_teams, "other_branches_changed": moved,
                                  "other_pushes": others, "start": start.isoformat()}) + "\n")
    return 3 if failed_teams else rc


def run_cases(args, repo, url, offline, cases, tip):
    surprises = 0
    with open(args.evidence, "a", encoding="utf-8") as log:
        for c in cases:
            parent = tip
            sha = build_commit(repo, parent, c["ops"], f"Push rule test (ADO 2526): {c['name']}")
            if offline and c["expect"] == "blocked":
                # No rules offline: build the commit to check its operations, but do not land it,
                # so the branch moves as it will live.
                log.write(json.dumps({"run": args.run, "case": c["name"], "offline": "built, not pushed", "sha": sha}) + "\n")
                print(f"ok   built    (offline, not pushed)  {c['name']}")
                continue
            rc, message = push(repo, url, sha)
            tip = remote_tip(repo, url)
            suite = None if offline else rule_suite(sha)
            got = outcome(rc, parent, tip, sha, suite) if not offline else ("allowed" if tip == sha else "refused")
            ok = got == c["expect"] or offline
            record = {"run": args.run, "case": c["name"], "ops": c["ops"], "expect": c["expect"], "got": got,
                      "ok": ok, "parent": parent, "sha": sha, "exit": rc, "message": message, "tip_after": tip,
                      "rule_suite": suite, "time": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
            log.write(json.dumps(record) + "\n")
            log.flush()
            print(f"{'ok  ' if ok else 'DIFF'} expect {c['expect']:<8} got {got:<8} {c['name']}")
            if not ok:
                surprises += 1
                if c["stop_on_surprise"]:
                    print("Stopped at the first result that differs from its prediction.")
                    return 1
    return 1 if surprises else 0


if __name__ == "__main__":
    sys.exit(main())
