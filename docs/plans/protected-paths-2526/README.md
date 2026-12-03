# Protected paths in subfolders (ADO 2526, under 2521)

Session 76, 1 to 2 December 2026, on the laptop. App title "63. Stage 1 - Fix - Protected paths in subfolders (2526)".

**Status (3 December 2026):** **the gap is proven live** (run 1, below). The fix, **gate PR 44** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/44), was **merged by Boroon** (`release` at `aaa139f`) and **applied live at his word** with `--only protected-paths`. **Run 2 proved the fixed rule live** from outside both bypass teams, for every protected pattern: 128 blocked cases, each its own push and each blocked by `protected-paths`, and 5 normal pushes allowed. **GitHub ignores case:** all 6 capital-letter variants were blocked too. **Boroon chose to make `locks` ignore case as well** ("Yes, both ignore case"). That change is **gate PR 46** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/46), **merged by Boroon** on 3 December (`release` at `1a90e08`, read back clean). **The scratch branch is deleted** (3 December), and 2526's ADO description is corrected. **2526 is Closed** (Boroon, 3 December).

## Run 2 (3 December 2026, 11:32 to 11:36 UTC+11, at Boroon's word)

Before it, the three sessions that work on `ai-factory-nwt` (61, 62 and 64) were asked not to push there, and were given the all-clear after it. The runner (`--manage-teams`) took Boroon out of both bypass teams and read that back. It made 133 pushes to `2526-push-rule-test` only, then added him back to both as maintainer and read that back too. A separate read-back afterwards agreed. No other branch changed during the run, and rule insights shows no other push in that time.

| Cases | Pushes | Result |
|---|---|---|
| Controls and near misses (a normal file twice, `tests/acceptance-old/`, `src/tests/acceptance/`, `docs/CLAUDE.md`) | 5 | **Allowed**, each `pass` in rule insights |
| Each of the 11 folder patterns: add directly, in a subfolder, a hidden file, in a hidden folder; edit in a subfolder; delete directly and in a hidden folder; move out; move a normal file in | 99 | **Blocked** |
| `.github/workflows/`: add, edit and delete a workflow | 3 | **Blocked** |
| `.specify/presets/getai/.composed/`: add, edit | 2 | **Blocked** |
| Hidden spec folder: `specs/.x/spec.md`, `specs/.x/checklists/new.md` | 2 | **Blocked** |
| The 5 protected files: edit, delete, move out; add a new `specs/*/spec.md` | 16 | **Blocked** |
| Capitals: `Tests/Acceptance/new.txt`, `.GitHub/workflows/new.yml`, `Scripts/new.sh`, `DEPLOY/new.txt`, `claude.md`, `Glossary.md` | 6 | **Blocked** (predicted allowed) |

**Every one of the 128 blocks was the push rule's own:** git's exit code was not 0, GitHub's message was "GH013: Repository rule violations ... File path is restricted", the branch tip did not move, and rule insights shows `fail` from `protected-paths` and no other rule. No message mentions a missing permission, the `.github/workflows/` cases included. Boroon's sign-in has the `workflow` scope, and the seed push had written a workflow file with it. Moves count one violation, for the protected side.

**Capitals (decided by Boroon on 3 December 2026: option (a), "Yes, both ignore case").** GitHub matches these paths without regard to case, as if Ruby's `FNM_CASEFOLD` were set. GitHub does not document this. So the push rule blocks more than `locks`, which is case sensitive. The gate's copy of GitHub's matcher (`github_fnmatch`) and the README's "Capitals" paragraph assume case sensitivity, so they are wrong on this point. It does no harm today, since the parity samples have no capitals. A capital-letter variant matters because a case-insensitive disk (macOS, Windows) checks `Tests/Acceptance/x` out into the same folder as `tests/acceptance/`. The options:
- **(a) Make `locks` case-insensitive too, and teach `github_fnmatch` the same (recommended).** Both locks then agree and fail closed. Add capital samples to the parity check, and correct the README. A small gate pull request. CODEOWNERS matching on GitHub is not tested for case.
- (b) Leave `locks` case sensitive, and only correct `github_fnmatch` and the README. The push rule alone then guards capital variants.

**The case change: gate PR 46, merged (3 December 2026).** Branch `gate-2526-ignore-case`, commit `1dedcad`, from `release` at `ffffb94`.
- `locks` matches with `re.IGNORECASE`, through one function (`protected_matcher` in `check_protected_paths.py`) that the parity check uses too.
- `github_fnmatch` folds A to Z only, as Ruby's `FNM_CASEFOLD` does. Checked on Ruby 2.6.10: an accented e does not match its capital, and `s` does not match the long s (U+017F). Python folds more letters, so `locks` may block more than GitHub, never less.
- The parity check runs every sample as written, in capitals, in small letters and capitalised. So either lock going back to case sensitive fails `make_rulesets.py check`.
- Ruby's recorded answers were recorded again with `FNM_CASEFOLD`: 3 of the 270 changed, all of them capitals, and 8 rows were added (run 2's capitals, and letters outside A to Z).
- The patterns sent do not change, so `protected-paths.json` and the live ruleset stay as they are, and no apply is needed.
- Hashed files changed: `lcp/check_protected_paths.py` and `lcp/make_rulesets.py`. `scripts.sha256` is regenerated, 128 files, and equals a fresh `manifest.py make`.
- **Checks:** 917 tests pass (907 on `release` plus 10 new), 4 skipped by design, with the live Ruby cross-check. The manifest, hash and rulesets checks are clean. **Broken on purpose 13 ways, each caught** by a test that checks what it broke, and the unbroken copy passed.
- **Not changed, on purpose:** the Merge Danger floor and the CODEOWNERS check still match case sensitively (`glob_to_regex` is unchanged). GitHub documents CODEOWNERS paths as case sensitive, so a capital-letter path has no code owner.
- **Then, each at Boroon's word and asked separately** (after he said no gate run was going and Northwind's pull request 3 was merged): the branch was pushed, with no "bypassed rule" line, and **gate PR 46** opened. `self-test` passed (run 43255931, 1 min 21 s) and showed as required. **Boroon merged it** (03:25 UTC, `release` at `1a90e08`). **Read back in a fresh clone:** the tree is the same as the tested head, 917 tests pass (4 skipped by design), and the manifest, hash (128 files) and rulesets checks are clean.

The raw evidence for all 133 pushes is in `live-evidence.jsonl` in the laptop's shared notes folder.

## Live results so far (3 December 2026, each step at Boroon's word)

| Step | What happened | Rule insights |
|---|---|---|
| Gate push and PR | `gate-2526-protected-paths-subfolders` (`6620cf9`) pushed, no "bypassed rule" line; gate PR 44 opened; `self-test` green. Rebased to `b264de4` after gate PR 43 merged | |
| Seed push, Boroon in both teams | Branch `2526-push-rule-test` made from `main` (`c1d9a85`) at `9607ccc`, 41 files. Let through: "Bypassed rule violations ... Found 16 violations". **Ruby with both flags predicts exactly 16** for the old patterns, and 40 for `/**/*` | 8516136 `bypass` |
| Boroon removed from both bypass teams by API | Read back: in neither. Each team kept its other member | |
| Run 1: add `tests/acceptance/run1-direct.txt` | **Blocked**: "GH013: Repository rule violations ... File path is restricted ... Found 1 violation". Tip unchanged | 8516211 `fail`, `protected-paths` `fail` |
| Run 1: add `tests/acceptance/ui/run1-deep.txt` | **Allowed** (the gap) | 8516216 `pass` |
| Run 1: add `.github/workflows/run1.yml` | **Allowed** (the gap, with the `workflow` scope present) | 8516221 `pass` |
| Run 1: add `.specify/presets/getai/.composed/run1.md` | **Allowed** (the gap, hidden folder) | 8516231 `pass` |
| Boroon added back to both teams as maintainer | Read back: maintainer and active in both, 2 members each | |
| Gate PR 44 merged by Boroon | 3 December, 00:29 UTC, `release` at `aaa139f`. Read back in a fresh clone: the tree is the same as the tested head `b264de4`, 843 tests pass (4 skipped by design), and the manifest, hash (119 files) and rulesets checks are clean | |
| The apply, at his word | `apply . --yes --only protected-paths` from that clone: one `PUT` to 56001, `updated`. Read back: the 11 patterns end in `/**/*`, still `active`, the same two bypass teams and conditions, `ignored_file_paths` `[]`. `plan` reads `unchanged` for it. The other three rulesets are untouched (still updated 30 November), and the bypass audit is clean | |

Every result matched its prediction. The scratch branch is at `3e6a7e5`. `main` (`c1d9a85`) and the PR 3 branch (`58555ef`) did not move. The raw evidence (each push's full message and rule insights entry) is `live-evidence.jsonl` in the laptop's shared notes folder.

**Seen in passing:** the block message offers a link to "request push protection bypass" (`.../exemptions/new/...`). So someone outside the bypass teams can ask for a bypass, and someone who can bypass approves it. Nothing was requested. Who gets these requests, and whether a night identity could make one, belongs in story 1.

## What was wrong

The push ruleset `protected-paths` (org `AI-Business-Solutions`, active since 30 November 2026, covering `ai-factory-nwt` only) sends the gate's list of 16 protected paths unchanged. Eleven of them end in `/**`. GitHub matches "Restrict file paths" with Ruby's `File.fnmatch` and `FNM_PATHNAME`. Under those rules a `**` at the end acts like `*`: `deploy/**` covers `deploy/x` but not `deploy/sub/x`. So files in any subfolder of a protected folder had no push protection. Examples: `tests/acceptance/ui/x.spec.ts`, `.github/workflows/x.yml`, `.github/skills/...`, the vendored spec check, `scripts/sub/x`.

The gate's `locks` job reads the same list with its own matcher, where `**` crosses folders. But it checks agent branches only. The gate README and task 2526 said GitHub could only block "a little more", "never less". That was wrong: it blocked less.

## The evidence (checked again in this session)

- **GitHub's docs** (github/docs at `e350b34`, read 2 December 2026): rulesets use `File.fnmatch` with `File::FNM_PATHNAME`, so `*` does not match `/`. The push rule example protects a whole folder with `test/demo/**/*`. "Restrict file paths" allows 200 entries of up to 200 characters, and has "allowed exceptions" (`ignored_file_paths`). The docs do not say what a pattern ending in `/**` covers.
- **Push 8354201** (Session 74, 1 December 2026, a new branch in `ai-factory-nwt`, four commits, 78 files, 81 commit-and-path pairs). Every file is under a protected path as `locks` reads the list. GitHub reported 11 violations and let it through as a bypass. The rule insights API says only that `protected-paths` failed and was bypassed. It gives no count or file list. The count of 11 comes from GitHub's message to that push, as Session 74 recorded it. This session did not see that message itself.
- **Recount with Ruby 2.6.10** (`File.fnmatch`, on a fresh read-only clone):

| Patterns and flags | Violations (pairs) | Files |
|---|---|---|
| Live patterns, `FNM_PATHNAME` | 10 | 7 |
| **Live patterns, `FNM_PATHNAME` and `FNM_DOTMATCH`** | **11** | **8** |
| `/**/*`, `FNM_PATHNAME` | 74 | 71 |
| `/**/*`, both flags | 81 | 78 |
| Live patterns, no flags | 81 | 78 |

Only one reading gives GitHub's 11. The 11th is `.specify/.gitignore`, which counts only with `FNM_DOTMATCH`, so GitHub also matches hidden files. Every other pair is in a subfolder, so it was not caught.

- **Other patterns:** all 11 patterns that end in `/**` have the gap: `tests/acceptance`, `tests/scenarios`, `specs/*/checklists`, `docs/adr`, `.specify`, `.github`, `.claude`, `.mcp`, `scripts`, `builders/lib`, `deploy`. The five file patterns (`specs/*/spec.md`, `glossary.md`, `coding-standards.md`, `AGENTS.md`, `CLAUDE.md`) do not.
- **Hidden folders:** with `/**/*` and `FNM_DOTMATCH`, Ruby covers hidden files and hidden folders at any depth, such as `.specify/presets/getai/.composed/` (on the pull request 3 branch).
- **Capitals:** Ruby is case sensitive without `FNM_CASEFOLD`, which GitHub does not document. So `Tests/Acceptance/x` and `claude.md` are probably not blocked. The gate's `locks` job is case sensitive too.

This is strong evidence, not proof. The proof is a blocked push from outside both bypass teams (below).

## The fix (approved by Boroon, built, not pushed)

Boroon's word, 1 December 2026: "where a pattern sent to GitHub ends in /**, end it in /**/* instead ... Keep one list of protected paths in the gate." No better fix was found. `/**/*` is GitHub's own documented form.

Branch `gate-2526-protected-paths-subfolders`, first commit `6620cf9` from `release` at `9c0ed5b`, now `b264de4`, rebased onto `05014e6` (see "Merge order"). A copy is in the laptop's shared notes folder as `gate-2526-protected-paths-subfolders.bundle`.

- **One list, unchanged:** `PROTECTED_PATHS` in `check_protected_paths.py` is not touched, so `locks`, CODEOWNERS and `danger-rules.yml` read it as before. `make_rulesets.py` changes the form only when it writes the push ruleset (`github_form`). It refuses a `**` anywhere but the end, and `?`, `[`, `{` or `\`, so a new kind of pattern needs code and tests first.
- **A parity check:** `make_rulesets.py check` now runs the sent patterns through a copy of Ruby's matcher (`github_fnmatch`, both flags), and the list through the gate's matcher. It uses the same samples for every pattern: a file directly in the folder, one deeper, a hidden file, a file in a hidden folder, one in a hidden folder deeper down, a hidden name for a `*` folder, and near misses. It fails if the two differ, and on GitHub's limits. The old test that should have caught the gap checked the ruleset with the gate's own matcher.
- **No allowed exceptions:** `ignored_file_paths: []` is now sent. GitHub shows it as `[]` anyway, so `plan` can read the live ruleset as unchanged, and would show an exception added in the UI as a drift.
- **`apply_rulesets.py --only <name>`** for `plan` and `apply`: one ruleset, and not the custom property. `plan` no longer counts the bypass teams' order as a change (GitHub lists them by ID).
- **Tests:** 841 pass (28 new), 4 skipped by design, Python 3.15 in a virtual environment outside the clone. They cover: Ruby's recorded answers for 270 cases; a live cross-check against Ruby where `ruby` is installed (it ran here); push 8354201 as a regression case (the old patterns give exactly GitHub's 11, the new ones all 81); `--only`. `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` are clean. **`scripts.sha256` is regenerated**: three hashed files changed (`lcp/make_rulesets.py`, `lcp/apply_rulesets.py`, `rulesets/protected-paths.json`), 119 in all.
- **Broken on purpose 30 ways, each caught,** and the unbroken copy passed. The gate README's new section "Protected paths in subfolders (ADO 2526)" lists them, with finding 23. It also corrects "Glob meaning".

## What the apply would send (read only, 2 December 2026)

- `plan` (all) against the live org: `update` for `main-gate`, `integration-gate` and `protected-paths`, `unchanged` for the property and `factory-required-workflows`. The first two show `update` only because GitHub adds default fields. They must not be applied.
- `plan --only protected-paths`: one row, `update` 56001. `apply --only protected-paths` without `--yes` sent nothing.
- Compared field by field with the live ruleset: the name, target, `active` mode, the two bypass teams, the conditions, the rule type and the empty `ignored_file_paths` are the same. **Only the 11 patterns change**, from `X/**` to `X/**/*`.
- The apply, at Boroon's word and only after the gate pull request merges, from a fresh clone of `release`: `python3 lcp/apply_rulesets.py apply . --yes --only protected-paths`, then `plan --only protected-paths` (should read `unchanged`) and a read of the ruleset.

## Merge order with the other gate changes

- Open gate branches on 2 December 2026: `release` at `9c0ed5b` and Dependabot's two (gate PRs 41 and 42, waiting for 3106). Sessions 75 (verifier set) and 64 (first gate run fixes) had pushed no gate branch.
- This change touches no workflow file. It can clash with the other two only in `scripts.sha256` (different lines) and in the README (both may add a finding 23).
- This session recommended merging this one first. **Boroon chose otherwise:** gate PR 43 (Session 77's first gate run fixes) merges before the other gate changes (his word, 2 December 2026, as Session 77 reported it). It merged on 3 December (`release` at `05014e6`, with README findings 23 and 24).
- **So PR 44 was rebased locally onto `05014e6`** (`b264de4`, 3 December). The only conflict was the README findings list, and this change's finding is now 25. `scripts.sha256` merged cleanly and equals a fresh `manifest.py make`. 843 tests pass (815 on `release` plus 28 new), 4 skipped by design, and the manifest, hash and rulesets checks are clean. At Boroon's word (two separate questions, 3 December), the rebase was pushed to PR 44 with `--force-with-lease`, replacing `6620cf9` with no "bypassed rule" line. PR 44's description was then updated to say it is rebased, its finding is 25, and run 1 proved the gap.

## The live test plan (proposal; Boroon decides)

Boroon, 1 December 2026: 2539 must not pass until the live rule is proven from outside both bypass teams, by an identity that can push normal files. Every protected pattern is covered, and each blocked case is its own push.

**Who runs it (proposal):** this session (app title 63). It built the matcher and can compare each result with its prediction. 2539's record gets the result. The `locks` half of the blocked-edit test (an agent branch, `LCP_LANES`) stays with 2539 and is not in this plan.

**The identity (proposal: A).** Boroon's account is a maintainer of both bypass teams (and of the merge reviewers' team). Each team has one other member.
- **A. Boroon steps out of both bypass teams for the test window, then rejoins as maintainer.** He pushes as himself with his usual sign-in, which has the `workflow` scope, so a block on `.github/workflows/` cannot be a missing permission. The org ruleset has no admin bypass, only the two teams. Each team keeps its other member. While he is out, his own pushes to protected paths are blocked too, so the window should be short. The change can be made by API at his word, or by him in the UI.
- B. A scratch GitHub App with Contents and Workflows write on `ai-factory-nwt` only. This is closer to a night identity, but it needs portal steps, a key and a JWT step. It fits story 1 below better than 2539.
- C. A workflow's job token. Not recommended: it cannot write `.github/workflows/` files at all, so those cases would be blocked by permissions, not the rule. It would also need a workflow added to the repo.

**Where:** a scratch branch `2526-push-rule-test` in `ai-factory-nwt`, from `main` (`c1d9a85`). `main` holds no workflows, so no push starts a run. A branch push does not start the gate. PR 3, its branch and its runs are not touched.

**Seed (one push by Boroon while still in the teams, so a bypass):** one commit that adds, for each folder pattern X, `X/seed.txt`, `X/sub/seed.txt` and `X/.sub/seed.txt` (with `specs/2526-push-test/checklists` for `specs/*/checklists`). It also adds `.github/workflows/push-rule-test.yml` (`workflow_dispatch` only, one no-op step, never run), `.specify/presets/getai/.composed/seed.md`, the five protected files (`specs/2526-push-test/spec.md`, `glossary.md`, `coding-standards.md`, `AGENTS.md`, `CLAUDE.md`), and `docs/push-rule-test/seed.txt` (not protected). This push also shows that his sign-in can write workflow files.

**Run 1, before the apply (4 pushes, outside the teams):** add `tests/acceptance/new.txt` (predicted blocked), `tests/acceptance/ui/new.txt`, `.github/workflows/new.yml` and `.specify/presets/getai/.composed/new.md` (all three predicted **allowed**). This turns the inference into proof, and shows that the apply changed something. It does not wait for the gate pull request.

**Run 2, after the apply and its read-back (about 133 pushes, outside the teams), each one commit on the branch's tip:**

| Cases | Pushes | Predicted |
|---|---|---|
| Controls first: a normal file `docs/push-rule-test/allowed.txt`; near misses `tests/acceptance-old/new.txt`, `src/tests/acceptance/new.txt`, `docs/CLAUDE.md` | 4 | allowed |
| Each folder pattern X (11): add `X/new.txt`, `X/sub2/new.txt`, `X/.new`, `X/.sub2/new.txt`; edit `X/sub/seed.txt`; delete `X/seed.txt`; delete `X/.sub/seed.txt`; move `X/sub/seed.txt` out to `docs/push-rule-test/`; move `docs/push-rule-test/seed.txt` in to `X/sub/` | 99 | blocked |
| `.github/workflows/`: add a workflow, edit and delete `push-rule-test.yml` | 3 | blocked |
| `.specify/presets/getai/.composed/`: add a file, edit `seed.md` | 2 | blocked |
| Hidden spec folder: `specs/.x/spec.md`, `specs/.x/checklists/new.md` | 2 | blocked |
| Each protected file (5): edit, delete, move out; and add `specs/2526-push-test-2/spec.md` | 16 | blocked |
| Capitals: `Tests/Acceptance/new.txt`, `.GitHub/workflows/new.yml`, `Scripts/new.sh`, `DEPLOY/new.txt`, `claude.md`, `Glossary.md` | 6 | allowed (results go to Boroon to decide) |
| Control last: another normal file | 1 | allowed |

**Evidence for every push:** `git push`'s exit code and full message; the rule insights entry for that push, matched by its commit (`fail` with `protected-paths` failing for a block, `pass` for an allowed push); and the remote tip, which must not move after a block. A push refused any other way, with no `protected-paths` failure in rule insights, counts as "blocked for another reason", never as a pass. Each commit is built with git plumbing on a temporary index, with no checkout. This way macOS's case-insensitive disk cannot fold the capitals. Before the run, the script checks by API that Boroon is in neither bypass team. It stops at the first result that differs from its prediction.

**Clean-up, at Boroon's word:** he rejoins both teams as maintainer, then the scratch branch is deleted. Rule insights keeps its entries. **Done:** he was added back after each run, and the branch was deleted on 3 December, after attempt 2 of session 61's gate run (checked first: at `539ba51`, no pull request from it; `DELETE` gave HTTP 204; the other branches did not move).

**Decided by Boroon (2 December 2026):** the identity is A (he steps out of both bypass teams for each run); this session runs the tests; one yes covers a whole listed run. Each of these is still asked separately: the gate push, the gate pull request, the apply, the seed push, each run, each team change and the branch deletion.

**The runner:** `push_rule_test.py` in this folder, a copy of what runs from the laptop's scratch folder. It refuses to start unless the pusher's team membership is what the run needs, never pushes any ref but `2526-push-rule-test`, and has an offline mode for testing it against a local bare repo. Tested offline on 2 December 2026: the seed, all 4 run 1 cases and all 133 run 2 cases build. Each delete and move finds its file, and the capitals keep their case. On 3 December, at Boroon's word ("make sure I am added back to both teams at the end"), it gained `--manage-teams`. It starts with him in both bypass teams, takes him out, runs, and always adds him back as maintainer, even if the run stops or fails, then reads that back. It also records every other branch's tip before and after, and any other push in rule insights during the run. Checked: it refuses `--manage-teams` for the seed or offline, and the live dry run sent nothing.

## Not proven

- ~~That GitHub blocks a push to a subfolder under the old patterns~~: proven not to, by run 1 (3 December 2026).
- ~~That GitHub reads `/**/*` as Ruby does for every pattern, and blocks deletes and moves as well as adds and edits~~: proven by run 2. ~~What GitHub does with capitals~~: it blocks them (run 2).
- Still open: CODEOWNERS matching for capital-letter paths (GitHub documents it as case sensitive; not tested live), the Merge Danger floor for them, and the `locks` half of 2539's blocked-edit test (an agent branch).
- Earlier list, kept for the record:
- That GitHub reads `/**/*` as Ruby does for every pattern, and blocks deletes and moves as well as adds and edits (run 2).
- What GitHub does with capitals (run 2).
- That the apply works on GHE.com with `ignored_file_paths` sent. GitHub returns the field on this ruleset, so it is expected to.
