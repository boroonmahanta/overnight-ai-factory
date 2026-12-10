# The orchestrator's code (2552): the repo, the design, the tests

ADO 2552, Session 84, 10 December 2026. Written by the code side session. The repo is private on `getai.ghe.com`; IDs (the ruleset's, run IDs) are left out, as this planning repo is public.

(Meant for `docs/plans/orchestrator-2552/code-notes.md` in the parent's worktree. A hook stops a side session writing there, so the parent copies it in.)

## The repo

- **`GetAI-IP/factory-control`**, made by `gh` as the owner: private, default branch `main`, first commit a short README pushed straight to `main` before any rule.
- **Ruleset `main-protection`**, copied from `GetAI-IP/factory-manifestos`'s (read first): `refs/heads/main`, active, no bypass; deletion and force pushes blocked; pull request required with 0 approvals, stale reviews dismissed on push, no code owner review, no last-push approval, no thread resolution, `require_extra_approval_for_unattributed_changes` true (as manifestos has it), merge, squash and rebase allowed. Read back and compared field for field with manifestos': the same.
- **Laptop clone:** `/Users/Local VS Code/factory-control`, beside the owner's other `getai.ghe.com` clones in `/Users/Local VS Code/` (not inside the planning repo).
- **Pull request 1:** https://getai.ghe.com/GetAI-IP/factory-control/pull/1, branch `2552-orchestrator-function` into `main`. Not merged: the owner merges.

## The gate's check names

Read from the check runs on `AI-Business-Solutions/ai-factory-nwt` pull requests (all nine, 10 December 2026). Through the caller each is `lcp-gate / <job name>`:

- `lcp-gate / map lane`
- `lcp-gate / protected paths and locked scenarios`
- `lcp-gate / generators, drift and pack (PR code, no credentials)`
- `lcp-gate / trusted manifest check, export-diff plan and lints (no Dataverse credentials)`
- `lcp-gate / import into Test, locked and held-out scenarios, evaluator`
- `lcp-gate / merge danger (deterministic floor, review agent may only raise)`

One more check run, **`merge-danger`** (no prefix, conclusion `neutral`), appeared on the merged PR 3's head: the gate's combine step posts it. It is not a gate job, so the Function ignores it, as it ignores the merge danger job.

## Design choices

- **Layout:** `function_app.py` (one route, thin) and a package `orchestrator/` that is standard library only, except `signin.py`, the one module that imports `azure-identity`. So 89 of the tests need no packages.
- **Order in a delivery:** the signature first (401), then the event (202 for others), the settings and the project list (500 if missing or invalid), the repo (202 if not listed, not `factory: enabled`, or in another ADO organisation than `ADO_ORG_URL`), then each story.
- **Answers:** 200 handled, 202 ignored, 400 signed but unreadable, 401 bad or missing signature, 500 not configured or a write that did not happen (so GitHub shows a failed delivery to re-send; note 3).
- **`ping`** reads `connectionData` as the orchestrator, logs the display name and answers `pong: signed in to Azure DevOps as <name>`, so the delivery's response in GitHub shows it too. It writes nothing and does not need the repo listed.
- **Reads and writes** go to the organisation-level work item API (`{org}/_apis/wit/workitems/{id}`, api 7.1), read with `$expand=relations`; the project is then checked from `System.TeamProject`. Every PATCH, notes included, starts with `test /rev`. State is set with `add` on `/fields/System.State`, the note with `add` on `/fields/System.History`.
- **Stale revision** (412 or 409): read again once and decide again; a second stale answer gives up with no third write.
- **The guard's refusal** (from the guard notes: HTTP 400 `RuleValidationException`) is not retried: the Function writes a note on the same revision saying ADO refused the move and to check that the orchestrator is in "Factory State Movers".
- **Notes:** plain text, HTML-escaped, joined into one `System.History` per write, ending `[factory-control]`. A move: "Moved to <state>: <cause>." A refusal: "Not moved to <state>: <cause>. The story is in <state>, and the state map moves it to <state> only from <list>. The orchestrator never forces a move, so a person should check the board." The cause names the GitHub user (`sender.login`): the pusher for a branch, the opener, pusher or merger for a pull request, and the check name, conclusion and PR number for a gate result.
- **Already in the target:** nothing written. **Wrong type or project, or no such item:** nothing written at all, not even a note.
- **Night merged into `main`:** a note only (night work merges into `integration`).
- **Night gate failure** moves from Testing only, as plan 5.11's row; the human row also moves from Awaiting review.
- **Night PR rows** take `opened`, `reopened` and `synchronize`, so a retry's push after a failed gate brings the story back to Testing.
- **Fix words:** `Fix`, `Fixes`, `Fixed`, the 14 D.2 state names, **Removed** (added: it is a state on User Story), and the four category names, right before `AB#<id>` (space or colon between, any case), in the title or body. On `opened`, and on `edited` only for phrases the edit added, so other edits are quiet. The note goes on the branch's story.
- **PR links:** written when the repo has `azure_boards_repo_id` and the description does not say `AB#<branch story>` (not only when it has no `AB#` at all: a PR naming another story would otherwise leave the branch's story unlinked). Checked against the story's relations first, ignoring case, so never written twice. On `opened`, `reopened`, `synchronize` and `edited`.
- **Night functions with no live trigger:** `night.queue_for_night`, `night.park` (also writes `Custom.BlockedReason` and `Custom.ParkType`, the type checked against D.1's picklist) and `night.caps_exhausted`.
- **`tools/build_projects.py --gates <clone> --out <file>`:** refuses unless the clone's `HEAD` equals its `origin/release`, then reads `projects/*/project.json` from the commit with `git ls-tree` and `git cat-file` (never the working tree; links refused), checks `project_id` against the folder, refuses a repo listed twice, and writes a list of `project_id`, `ado` and `repos`. The infra session proposed a `git archive` export; the HEAD check needs a clone, so a fresh `git clone --branch release` in a temporary folder is the way (answered in `code-to-infra.md`).
- **`PROJECTS_FILE`:** relative paths are read from the folder that holds `function_app.py` (agreed with the infra session: `projects.json`). `.gitignore` keeps it out of the repo; `.funcignore` leaves `infra/`, `tests/`, `tools/`, `.github/` and Markdown out of the package.
- **`requirements.txt`:** made with `pip-compile --generate-hashes` in a scratch venv, with pip's `--uploaded-prior-to` set to 26 November 2026 (two weeks), from `azure-functions==1.25.0` and `azure-identity==1.27.0`: 17 packages, every one hashed. Proven by `pip download --require-hashes --only-binary=:all:` for Linux CPython 3.12.
- **`self-test`:** the gate's own action pins (checkout v7.0.1, setup-python v7.1.0), `permissions: {}` with `contents: read` on the job, Python 3.12, installs `requirements.txt` with `--require-hashes`, then the tests.

## Tests

**92**, standard library `unittest`, no network (`tools/build_projects.py`'s tests use local git repos in a temporary folder):

- one test per state map row: 6 human rows and 8 night rows, each run from every D.2 state (and Removed), checking the move from each allowed state, no write when already there, and a note only from any other state;
- the release PR, closed unmerged, merge danger and other conclusions ignored, the protected states never left;
- the signature (good, and nine kinds of bad; 401 with no read or write; the secret used as the string's bytes);
- the `/rev` guard: the test op carries the revision read, one re-read on a stale answer, a second gives up with 500, a concurrent change to Done gives a note not a move;
- the skip note, the guard's refusal, wrong type or project, missing item, no tags;
- fix words, links, a PR naming other `AB#` moving only the branch's story;
- the project list and filters, settings, the ADO client's calls and answers, `ping`;
- `build_projects.py`: origin/release only, the commit not the working tree, misnamed folder, link, none;
- `function_app.py`: one anonymous POST route `github`, 401 unsigned, and a signed ping through both credentials with the right client IDs and scopes (needs the packages);
- the repo's own files (hashes on every requirement, the workflow read-only and pinned, `.funcignore`).

Run on the laptop: 92 pass with the pinned packages (Python 3.14 venv), 89 pass and 3 skip without them. `self-test` on pull request 1: see the report to the parent.

## Findings

1. **`azure-functions` 2.x needs Python 3.13** (its `requires_python`), so a Python 3.12 Function pins the last 1.x line, 1.25.0. Moving to 3.13 later is a choice for the owner.
2. **`get_functions()` in azure-functions 1.25 fails on a second call** ("does not have a unique function name"), so tests read it once.
3. **The laptop has no Python 3.12 or pip-tools** (3.14 and 3.15 only). The pins were made in a scratch venv; `self-test` runs 3.12.
4. **The owner's `factory-gates` clone in the planning folder is behind `release`,** so `build_projects.py` would refuse it until it is fast-forwarded; the deploy should clone fresh.
5. **The gate's `projects/nwt/project.json` has no `azure_boards_repo_id`, and the schema refuses unknown keys,** so the link step stays off until the gate PR adds the field (2552 slice 5, "regenerate the manifest first").

## Open items

- No `dependabot.yml` in the repo; pins are updated by hand (regenerate the whole `requirements.txt`).
- Not tested live: the sign-in from Azure (needs the infra session's deploy and a signed `ping`), 401 live, one live 412, and the moves on a scratch story (criteria 1, 2, 4 and 8).
- The night rows' live triggers (the night plan, PARK, caps) wait for Stage 3.
- A `check_run` event's `sender` for an Actions check run is not checked live; the note names whatever GitHub sends.

## Review fixes (factory-control PR 3, 10 December 2026)

An independent review of PR 1 (merged) found six defects. PR 3 fixes them on branch `2552-review-fixes`, from `main` after PR 2, with code and tests only (no `infra/`). Each failing input has a test in `tests/test_review_fixes.py`: all 22 fail on PR 1's code and pass on PR 3's, and `self-test` passes with 111 tests on Python 3.12. Open, not merged; the owner merges.

1. **The commit must match.** A gate result counts only when the PR entry's `head.sha` is the check run's `head_sha`. So an older commit's pass no longer moves a story to Awaiting review, and an older failure no longer sends a passed story back.
2. **No forks.** A pull request counts only when its head and base repos are the event's repo: the same repo ID, and the same full name where both give one. A fork's PR, opened or merged, moves nothing.
3. **Each check run entry must be the event's repo.** Entries carry only a repo's ID, short name and API URL, so the ID decides, for head and base.
4. **Only the GitHub Actions app counts.** Read from the gate's real check runs on `ai-factory-nwt`: the app's ID is 106 and its slug `github-actions`, for all six gate checks and `merge-danger`. Both must match, and the ID must be a number.
5. **ASCII digits only** in the branch patterns and `AB#` (`[0-9]`, not `\d`).
6. **Rule errors are told apart.** A `RuleValidationException` is a state refusal only when its errors list names `System.State` or its message names `'State'`, as the guard's does ("The field 'State' contains the value 'Testing' that is not in the list of supported values"). Any other rule error is logged and the note names it. Neither is retried, and the note is its own write on the same revision.

Findings:

- In the gate's check runs, `pull_requests[].head.sha` is the PR's head commit, and both repo objects carry `id` but no `full_name`.
- The note HTML escapes `<`, `>` and `&` but not quotes, so a quote in a named error shows as is (safe in text).
