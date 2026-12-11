# Slice 5: the repo's Azure Boards ID, the live 412 and the Done check (ADO 2552)

ADO 2552, Session 89 (app title 76), 11 December 2026. Run from the laptop with the owner's own sign-ins: `gh` on `getai.ghe.com`, and `az` for ADO and Azure. Times are UTC. The IDs are in a comment on ADO 2552, not here, as this repo is public. That covers the repo's Azure Boards ID, the scratch story, the gate pull request's run and the deployments.

**Result: 2552 is Done, at the owner's word, on 11 December 2026.** All eight acceptance criteria are met. Two were accepted with a limit, both stated below: the HTTP 412 was sent from the laptop, not by the Function, and the Function writing a pull request link itself is unit tested and deployed, not seen live.

## What was made, and where it ended

| Thing | Where | Made by | End |
|---|---|---|---|
| Gate pull request 59, branch `2552-azure-boards-repo-id` into `release` | `GetAI-IP/factory-gates` | `gh` | **Merged** by the owner; `release` at `532bd12` |
| A redeploy of the Function | `rg-getai-factory-aue` | `infra/deploy.sh`, once | **Succeeded**, from `GetAI-IP/factory-control` `main` at `6c17688` |
| Scratch User Story "Scratch: 2552 criterion 4, stale revision test (Session 89)", no tags | The project | `az`, as the owner | Left in Building; its clean-up (to Removed) waits on the owner's word |
| A comment on 2552 with the IDs and the Done check | ADO | The ADO connector, as the owner | Kept |

## Steps and results

### 1. The gate pull request

- The schema `lcp/project.schema.json` refuses unknown keys, so the ID alone would have failed `check_projects.py`. The pull request therefore changes two hashed files: the schema gains `azure_boards_repo_id` on a repo entry (optional, a lower-case GUID), and `projects/nwt/project.json` gains the value, read from the links the Azure Boards app wrote in slice 4.
- `scripts.sha256` was regenerated in the same pull request with `manifest.py make`; only those two lines changed. So the owner did not need to regenerate the manifest before the merge.
- One new test (the field is optional; an empty string, a non-GUID, capitals, a GUID without hyphens, a number and null are refused) and one README paragraph.
- Local checks, in a fresh clone with no `.DS_Store`, on Python 3.15: `manifest.py verify`, `check_projects.py` and `make_rulesets.py check` passed. 976 tests ran, 4 skipped by design, 1 failed (finding 1). `self-test` on the pull request was green.
- The owner merged it at 10:33; read back, `release` is at the merge commit.

### 2. The redeploy

- Before it: no deployment in the resource group was running or accepted, and no `deploy.sh` process was on the laptop.
- `infra/deploy.sh`, once, 10:36 to 10:39, from a fresh clone that was clean and at `origin/main` (`6c17688`; nothing has merged there since slice 2). It built `projects.json` from a fresh clone of `factory-gates` at `release` `532bd12` (1 project, 1 repo, 16 files in the package). The Bicep step said `Succeeded`, the zip deploy returned 202, and the webhook secret's reference read back `Resolved`.
- **The proof is partial.** The same tool run on the same `release` commit gives a `projects.json` whose Northwind repo entry holds the ID, equal to the one in the ADO comment. The deployed package itself was not read back: the owner's account has no data role on the Function's storage, and none was granted (finding 2).
- **The Function writing a pull request link was not seen live.** It acts only on pull requests into `main` or `integration`, and any such pull request starts a gate run. The owner chose not to spend one and accepted the unit tests and the deploy as the evidence.

### 3. Criterion 4: a stale revision is refused live

On the scratch story, with writes sent from the laptop as the owner to the organisation-level work item API (the one the Function uses), each after a read:

| Step | `/rev` test sent | Answer | Story after |
|---|---|---|---|
| A note, to move the revision on | 1 | HTTP 200 | rev 2, New |
| A state write to Building, stale | 1 | **HTTP 412**, `TestPatchOperationFailedException` ("value 2 was not equal to test value 1") | rev 2, New, unchanged |
| The same state write | 2 | HTTP 200 | rev 3, Building |

No tags were added and no dates changed. The Function's own answer to a 412 (read again once, decide again, never force) is covered by its unit tests, not seen live.

### 4. The Done check

| # | Criterion, in short | Evidence |
|---|---|---|
| 1 | Runs in `rg-getai-factory-aue`, writes as `getai-factory-orchestrator`, no secret or certificate | Live since slice 2; ADO shows that name as the changer of the scratch stories' moves |
| 2 | Acts only on signed deliveries; a bad or missing signature gets 401 | Live, slice 2 |
| 3 | Moves only as the state map allows, each with a note naming who caused it; skips with a note where the board disagrees; a unit test per row | Six live moves in slice 4, each with its note; the night rows and the skip note are unit tested (111 tests) |
| 4 | Reads and sends a `/rev` test before every state write; reads again once on a stale revision; one 412 seen live | Unit tested; the 412 in step 3 above, sent from the laptop |
| 5 | Only repos in a `project.json`, only User Stories and Bugs in that project, no tags | Unit tested; live, deliveries for branches that name no story got 202 and moved nothing, and the scratch stories carry no tags |
| 6 | The guard is live before Fri 18 Dec and holds against a `Fixes AB#` merge, while the orchestrator can still move the story | Live, slices 1 and 3 |
| 7 | The Azure Boards app on `AI-Business-Solutions` for `ai-factory-nwt`, listed by the connection; the repo's ID in `project.json`; the Function writes the link itself when there is no `AB#` | The install and connection in slice 3; the ID by gate pull request 59; the link unit tested and deployed, not seen live (accepted by the owner) |
| 8 | A scratch story moved by a real branch, pull request, gate result and merge, each read back | Live, slice 4 |

2552 was then read, moved from Building to Done with a `/rev` test and a note, and read back: Done, the same tags and the same dates.

## Findings

None blocks anything. They are one open item in `docs/progress.md`.

1. **One gate test fails on the laptop and passes in `self-test`:** `test_lcp_verify_runs_the_trusted_copy_as_evidence_on_its_own_kit` in `tests/test_workflow.py` (the step's shell returns 0 where the test expects 1). It fails the same way on untouched `release` at `0cfa39e`, three times out of three, on Python 3.15 on macOS; `self-test` runs Python 3.11 on Linux. Not looked into.
2. **Nobody can read the Function's deployed package back.** The storage has shared keys off, and only the Function's identity has a data role. A read-only data role for the owner, or a small signed "what config am I running" answer from the Function (project and repo names only), would make a deploy checkable without a webhook.
3. **The pull request link by the Function has never run live.** The first Northwind pull request whose description does not name its branch's story will be the first time. The holiday pull requests name theirs with `AB#<id>`, so it may not come up; worth one look in the week of human pull requests.
4. **The live 412 was not the Function's.** Making the Function meet a stale revision needs a second writer in the same second; nothing in normal use does that on purpose.
5. **`project.schema.json` now has an optional field that only `factory-control` reads.** `factory-control`'s own parser accepts capitals and lowers them; the gate's schema accepts lower case only, which is the stricter of the two.

## What is left

Nothing for 2552 itself. Four things follow from it, each with its next step; the same list is the open item in `docs/progress.md`.

1. **The scratch story's clean-up.** At the owner's word: read it, set it to Removed with a `/rev` test, read it back.
2. **The Function writing a pull request link, live.** In the week of human pull requests from Fri 18 Dec, leave `AB#<id>` out of one pull request's description on purpose, then read the story back for the link, written by `getai-factory-orchestrator`. The reminder is on the first holiday story's row in `docs/plans/schedule.md`.
3. **Reading back what a deploy is running** (finding 2) is now its own Stage 2 story in ADO, related to 2552 and on the schedule's not-dated list. Until it is built, prove a redeploy the way step 2 above did.
4. **The laptop-only test failure** (finding 1). The next session that changes `factory-gates` runs that one test on Python 3.11 on the laptop, and fixes the test in its own gate pull request if the test is at fault. `self-test` decides in the meantime.
