# Slice 4: live state moves on `ai-factory-nwt` (ADO 2552)

ADO 2552, Session 88 (app title 75), 11 December 2026. Run from the laptop with the owner's own sign-ins: `gh` on `getai.ghe.com`, and `az` for ADO and Entra. Times are UTC. The IDs are in a comment on ADO 2552, not here, as this repo is public. That covers the scratch story, its branch and pull requests, the gate runs, the webhook deliveries and the repo's Azure Boards ID.

**Result: slice 4 passes, and acceptance criterion 8 is met.** A real branch, pull request, gate result and merge on `ai-factory-nwt` moved a scratch story six times: New, Building, Testing, Building (the gate failed), Testing (a new push), Awaiting review (the gate passed), UAT Ready (merged into `main`). Every move was made by `getai-factory-orchestrator`, read back from ADO with a note naming who caused it, and every delivery that moved it got HTTP 200. Decision 7 is done too: `integration` was brought up to `main` by a pull request before the merge, so the "Northwind Orders User" role stays in `factory-test`.

## What was made, and where it ended

| Thing | Where | Made by | End |
|---|---|---|---|
| Pull request `main` into `integration` (decision 7) | `ai-factory-nwt` | `gh` | **Merged** by the owner, with a merge commit |
| Scratch User Story "Scratch: live state moves on ai-factory-nwt (2552)", no tags | The project | `az`, as the owner | **Removed**, read back |
| Scratch day branch `<id>-scratch-state-moves`, from `main` | `ai-factory-nwt` | `gh` (git refs API) | **Deleted** by GitHub on merge, read back 404 |
| Scratch pull request into `main`: one docs file, then a one-criterion spec | `ai-factory-nwt` | `gh` | **Merged** by the owner, then reverted |
| Revert pull request from `revert-scratch-2552-slice-4` (names no story) into `main` | `ai-factory-nwt` | `git revert -m 1`, `gh` | **Merged** by the owner; `main`'s tree is as before the scratch merge; branch deleted, read back 404 |

## Steps and results

### 1. Read only first (06:30 to 06:45)

- `main` was 15 commits ahead of `integration` and 0 behind: Northwind pull requests 2, 3, 6 and 7 had gone into `main` only. So a pull request into `integration` would have imported a Northwind without the "Northwind Orders User" role, and the managed upgrade would have taken the role out of `factory-test`.
- Only the second engineer's pull request 9 was open. It was not touched.
- `integration` has only the organisation's `protected-paths` rule; `main` also has `main-protection` (a pull request, no deletion, no force push). `factory-required-workflows` (Evaluate) covers both branches, so the gate runs on pull requests into either.
- The repo deletes a pull request's head branch on merge.
- Every recent gate run failed at "import into Test, locked and held-out scenarios, evaluator". The last four failed only at the verifier step, with "no acceptance criterion to check: a human PR must change the spec it meets": the import, the locked scenarios and the Playwright suite passed, and no AI session started, so no AI credits were spent.

### 2. `integration` up to `main` (decision 7)

- The pull request from `main` into `integration` opened at 06:47:42. The orchestrator answered its events with HTTP 202 (ignored): the branch `main` names no story.
- **Its gate run:** the import into `factory-test` passed (06:50 to 06:52), and so did the locked scenario. **The test user's certificate sign-in then failed** at the Playwright step: "no certificate sign-in option after the email". The verifiers did not run. Finding 1.
- The owner merged it at 09:04:05 with "Create a merge commit". Read back: `integration`'s merge commit has `integration`'s old head and `main`'s head as parents, and **both branches have the same tree**. So `integration` holds all of `main`, plus that one merge commit.

### 3. The scratch story and its branch (08:56 to 09:04)

- The story was made in New, with no tags.
- The branch was made from `main` at 09:04:20, by the git refs API.
- **The `create` delivery got HTTP 200 in 3.8 s.** At 09:04:24 the story moved **New to Building**, changed by `getai-factory-orchestrator`, with the note "Moved to Building: branch <branch> created by <the pusher's login>. [factory-control]".

### 4. The pull request (09:08)

- One docs file was committed to the branch by the contents API, and the pull request opened into `main` with the repo's body template and `AB#<id>` alone.
- **The `opened` delivery got HTTP 200 in 2.0 s.** At 09:08:04 the story moved **Building to Testing**, as the orchestrator, with the note "Moved to Testing: PR <n> by <login> (opened, into main)."
- The Azure Boards app linked the commit (revision 3) and the pull request (revision 4) to the story, as "Azure Boards". Those links carry the repo's Azure Boards ID, which slice 5 needs (in the ADO comment).

### 5. The gate fails (09:08 to 09:15)

- `map`, `locks`, `build` and `static` passed. Each success moved nothing: only the import check's success is a pass.
- The import job queued behind pull request 9's gate run (one Test import at a time per repo, `lcp-test-<repo>`). It imported into `factory-test` and passed the locked scenario. **The test user's certificate sign-in failed again** at the Playwright step, the same way as on the `integration` pull request (finding 1), so the run never reached the verifier step it was meant to fail at. A gate failure all the same.
- **The failing `check_run` delivery got HTTP 200 in 2.9 s.** At 09:15:03 the story moved **Testing to Building**, as the orchestrator, with the note "Moved to Building: the gate check "import into Test, locked and held-out scenarios, evaluator" failed on PR <n> (by <login>)." The `merge danger` job was skipped, and its delivery got HTTP 202.
- Pull request 9 merged at 09:09:56 (its `closed` delivery got HTTP 200). It names a Task, so the orchestrator wrote nothing.

### 6. The spec, and the gate passes (09:20 to 09:31)

The owner chose to push the spec once more, despite the two sign-in failures. The owner reviewed the scratch spec and its two checklists and found all 32 items satisfied; the session ticked them as the owner's review. Before the push, the gate's own scripts at `release` passed it on the laptop: `check_specs.py` (the `locks` step) and `trace_criteria.py` (in `static`). The criterion reuses the locked scenario `ui-order-grid-01`, so nothing under `tests/` changed.

- **The push bypassed `protected-paths`.** GitHub listed the three spec files as "Bypassed rule violations": `specs/` is a protected path, and the owner is on the ruleset's bypass list. It was expected, as for 2546's spec.
- **The `synchronize` delivery got HTTP 200 in 3.0 s.** At 09:20:17 the story moved **Building to Testing**, as the orchestrator, with the note "Moved to Testing: PR <n> by <login> (new commits, into main)."
- **The gate passed.** `map`, `locks` (with the spec check), `build` and `static` (with the criteria trace) passed. In the import job: the import into `factory-test`, the locked scenario, **the test user's sign-in and the locked Playwright suite (this time)**, and both verifiers, acceptance and exploratory, each PASS. The acceptance verifier gave three screenshots for AC-1, and used an existing order rather than making one. The verifiers used **36.63 AI credits** together (53 model calls on `claude-sonnet-5.5`, summed from their telemetry with spike 0.7's `sum_nano_aiu.py`), about USD 0.37 at the CLI's price.
- **The passing `check_run` delivery got HTTP 200 in 3.4 s.** At 09:31:17 the story moved **Testing to Awaiting review**, as the orchestrator, with the note "Moved to Awaiting review: the gate check "import into Test, locked and held-out scenarios, evaluator" passed on PR <n> (by <login>)."
- `merge danger` then failed at its merge policy step, red by design on a human pull request (a merge reviewer's approval), and the `merge-danger` check run was neutral. Both deliveries got HTTP 202, and the story stayed in Awaiting review.

### 7. The merge (09:37)

- `integration` had been brought up to `main` first (step 2), as decision 7 asked.
- The owner merged the pull request at 09:37:45, with a merge commit. GitHub deleted the branch (read back 404).
- **The `closed` delivery got HTTP 200 in 3.4 s.** At 09:37:50 the story moved **Awaiting review to UAT Ready**, as the orchestrator, with the note "Moved to UAT Ready: PR <n> by <login> (merged into main)."
- The Azure Boards app linked the merge commit (revision 10), as it had linked each pushed commit (revisions 3 and 7). It never tried a state change: the description said `AB#<id>` alone.

### 8. Clean-up (09:38 onwards, at the owner's word)

1. **The revert:** `git revert -m 1` of the merge, on `revert-scratch-2552-slice-4` from `main`. Its tree equals `main` before the scratch merge (an empty diff). The push again listed the three spec files as bypassed rule violations (deleted under `specs/`). The branch's `create` delivery and its pull request's `opened` delivery got HTTP 202: no story number, so ignored. Its gate run failed at the verifier step, as expected (no spec kept, no AI session; the sign-in passed). The owner merged it at 09:48:42; its `closed` delivery got HTTP 202. Read back: `main`'s tree is the same as before the scratch merge, and GitHub deleted the branch (404). The Azure Boards app linked the revert's merge commit to the removed story (revision 14), with no state change.
2. **The scratch story:** read first (UAT Ready), then moved to **Removed** as the owner, with a `/rev` test and a note; read back Removed, no tags. Removed is not a guarded state.
3. **The branch:** already gone (step 7).

## Findings

1. **The kit's certificate sign-in is flaky.** Three tries in one afternoon: it failed at 06:53 and 09:14, and passed at 09:25 (it had also passed at 02:00 on pull request 9's run). Each failure was the same: after the email and Next, within 30 s Entra showed neither the certificate option nor the account-type chooser, and no AADSTS code. The test user's sign-in log has no entry for either failed try, so it stops before Entra records a sign-in. The log shows a successful sign-in by the same user at 06:54, in the minute of the `lcp-verify smoke` step that followed the first failure. The evidence keeps the heading only, not the page's text, so the page Entra showed is not known. **Why it matters for 2552:** a sign-in failure fails the gate, and the orchestrator moves the story back to Building. A re-run does not bring it back: a re-run sends no `pull_request` event, and the pass row moves only from Testing. So the author must push again. For Northwind's holiday pull requests from Fri 18 Dec this means a red gate and a story in Building now and then, with nothing wrong in the change.
2. **GitHub's Copilot pull request reviewer runs on `ai-factory-nwt` pull requests.** Copilot was requested as a reviewer on the `integration` pull request (08:56) and on pull request 9 (09:05), and ran on the first as a "dynamic" run. It is not part of the gate and moves nothing (its `review_requested` deliveries got HTTP 202). On the scratch and revert pull requests the request went to `ai-factory-acceptance-owners` instead, as CODEOWNERS for `specs/`. Whether it should run on factory repos, and what it costs, is for the owner.
3. **The orchestrator's answers were as designed for every event:** 200 for the six that moved the story and for pull request 9's merge (a Task, nothing written); 202 for check runs that are not a gate result, `created` check runs, `review_requested`, `edited`, and every event on branches that name no story (`main`, `revert-scratch-2552-slice-4`). The Function answered each in 2 to 3.5 s; no delivery failed.
4. **`integration` is behind `main` again**, by pull request 9 and the scratch merge (and its revert, once merged). It does not matter for the role (pull request 9 adds the project's `lcp-verify` copy under `.claude/skills/`, not solution parts), but a pull request into `integration` would not carry pull request 9's files until it catches up.
5. **A human spec push bypasses `protected-paths`** and GitHub says so on the push ("Bypassed rule violations"). `specs/` is protected, so only someone on the bypass list can push a spec on a human branch. That holds for the owner's holiday pull requests; any other author needs the bypass or another route.
6. **The verifiers left test data as before:** the acceptance verifier used an existing order, and the exploratory verifier may have made orders, tagged in Notes (as in 2539). Nothing deletes them.

## What is left for 2552

- **Slice 5:** a gate PR for `azure_boards_repo_id` in `projects/nwt/project.json` (the ID is now known from the app's links; in the ADO comment), regenerate the manifest first, then a redeploy so the Function writes the pull request link itself when a description has no `AB#`.
- **Criterion 4's live 412** (a stale revision refused live) is not shown yet.
- Then 2552's records and Done check, by Thu 17 Dec.
