# Progress log

Read this second, after `CLAUDE.md`. Add a new entry at the top of the log at the end of every session.
Keep entries short. Write for a reader who has no memory of the chat.

Entry template:

```
## Session N, <date>, branch <name>
Done:
Decisions:
Files changed:
Open items:
Next steps:
```

## Current state

- Mostly documents. The first code, the gate, now lives in its own repo **`GetAI-IP/factory-gates` on `getai.ghe.com`**, branch `release` (moved 3 November 2026, Session 9): stage 1 slice 1 and Builds 1 to 3, 154 tests passing there (gate PR 12, merged 4 November 2026). **Gate PR 15** (Session 30, 21 November 2026, ADO 2511) brings it in line with the live-build plan: **merged by Boroon on 21 November 2026**. **Now (26 November 2026):** `release` is at `2080a82` (gate PR 33, pac 2.15.1), with 778 tests passing and 2 scripts left on `pending-scripts.txt` (`cs-runner/run.mjs`, `run_holdout.py`). It has not yet run as a gate on any project repo. No pipelines exist yet. The gate's three read-only token Apps exist since 24 November 2026 (Session 45, ADO 2537). The rulesets are files, not applied. **The first tenant objects exist since spike 0.2** (Session 12, 4 November 2026): the Power Platform environment `factory-lane-1` (Sandbox, Managed, Australia, `https://factory-lane-1.crm6.dynamics.com/`) and the Entra app `getai-fl1-exec` with its application user there (System Administrator).
- **Build 1 is done** (Session 6). PR 11 merged into `main` on 3 November 2026.
- **Build 2 is done** (Session 7). PR 12 merged into `main` on 3 November 2026.
- **Build 3 is done** (Session 8). PR 13 merged into `main` on 3 November 2026.
- **The move is done** (Session 9, 3 November 2026): steps 1 to 11 of "Moving to GHE.com" (now in the new repo's README). `factory-gates/` is deleted from this repo: **PR 14 merged into `main` on 4 November 2026**. Step 12, applying the rulesets, is not started. `GetAI-IP` is the central org; four other orgs will use the gate. **Gate work runs from Boroon's laptop:** cloud sessions cannot reach `getai.ghe.com`.
- **Gate upkeep and the self-test workflow** (Session 10) are on `release` in `GetAI-IP/factory-gates`: **PR 7 merged on 4 November 2026**, with `self-test` green on it. The planning record is PR 15, **merged into `main` on 4 November 2026**.
- **The first Dependabot round is done** (Session 11): #1 to #5 in `GetAI-IP/factory-gates` **merged by Boroon on 4 November 2026**, each with `self-test` green. The follow-up, **gate PR 8** (`pin-upkeep`: `setup-node` cache off, tighter pin tests, a Dependabot group for the artifact pair), **merged by Boroon on 4 November 2026**. `release` was then at `d0e19ed`, with 153 tests passing. **Gate PR 12** (.NET `10.0.x` for pac 2.4.1, Session 12) **merged by Boroon on 4 November 2026**. **The second Dependabot round is done** (Session 24): #9 (`setup-python` 7.1.0), #13 (`upload-sarif` 4.39.3) and #14 (`setup-dotnet` 6.1.0) **merged by Boroon on 13 November 2026**, each with `self-test` green: `release` is at `b37a9f0`, with 154 tests passing.
- **Where things live (Boroon, 4 November 2026).** This planning repo stays on github.com, `boroonmahanta/overnight-ai-factory`, for good. Only the workflows and the automation Apps go on `getai.ghe.com`: the gate (`GetAI-IP/factory-gates`), the held-out tests (`factory-holdout`), the caller repos and the GitHub Apps. This replaces the Session 7 note that the planning repo would move to GHE.com when complete. Planning sessions can still run in Claude's cloud; gate work stays on the laptop.
- **Spike 0.2 passed** (Session 12, 4 November 2026): `pac auth create --githubFederated` works on `getai.ghe.com`, both in a job started by hand and inside a ruleset workflow with a `job_workflow_ref` subject. `pac org who` returned the application user both times. Record and portal steps: `docs/plans/spike-0.2/README.md`. The scratch repos `GetAI-IP/oidc-probe` and `GetAI-IP/oidc-probe-target`, the org ruleset `oidc-probe-required` and the two scratch federated credentials were **deleted on 4 November 2026**, at Boroon's word. `getai-fl1-exec` (no credentials now), its application user and `factory-lane-1` stay for the night shift (Stage 3). Planning PR 18 merged into `main` on 4 November 2026.
- **Spike 0.3 passed on both paths** (Session 13, 6 November 2026): Dataverse MCP accepts an app-only token. A job on `getai.ghe.com`, signed in as `getai-fl1-exec` by GitHub OIDC with no secret, made a read and a create through the Dataverse CLI's local proxy and through the remote `/api/mcp` endpoint, once `getai-fl1-exec` was on `factory-lane-1`'s allowed MCP clients list. Record, portal steps and 13 findings: `docs/plans/spike-0.3/README.md`. The two test rows, the scratch repo `GetAI-IP/mcp-probe` and the federated credential `mcp-probe-fl1-exec` are **deleted** (6 November 2026, at Boroon's word). The allowed MCP client entry `new_getaifl1exec` is **kept for Stage 3**, at Boroon's word. The plan is edited for the result (9 lines, Session 13, at Boroon's word). Planning PR 21 merged into `main` on 6 November 2026.
- **Spike 0.18 done: the YAML exit test fails and the XML fallback passes** (Session 19, 8 November 2026, ADO 2462). On a runner, as `getai-fl1-exec` with no secret, on pac 2.14.1 and the gate's pin 2.4.1, `export` then `unpack`, `clone` and `sync` all wrote the XML layout. The XML tree held a table, a cloud flow, a security role, an environment variable and a connection reference; it packed again signed out and with no network; a second export was byte-identical. The plan now makes the XML layout the low-code lane's source format, with the driver running export then unpack (at Boroon's word). Record: `docs/plans/spike-0.18/README.md`. The scratch (repo `GetAI-IP/export-probe`, credential `export-probe-fl1-exec`, solution `FactorySpike` in `factory-lane-1`) was kept for spike 0.19 and 0.14, and **deleted on 21 November 2026** at Boroon's word.
- **Spike 0.19 passed: the reset returns the lane to its reset commit, byte for byte** (Session 20, 10 November 2026, ADO 2463), in `factory-lane-1` alone, not with 0.10. On a runner, as `getai-fl1-exec` with no secret, a probe-only stand-in for `reset_environment.py` did four things:
  - it imported the reset commit with overwrite and publish, which undid a change to the main flow;
  - it set the lane's environment variable value outside the solution;
  - it found and deleted a flow and a column left in the solution and a flow left outside it;
  - the fresh export, unpacked, equalled the reset commit in all 23 files.

  How to find what the lane identity made outside the solution turned out not to be `solutioncomponent.createdby`: the Default Solution's rows are by SYSTEM. The finder asks each component table for its maker, and finds tables and columns by state against a bootstrap list. The plan is edited for it (11 November 2026, at Boroon's word), with his rule that a table or column found outside the solution stops the lane for a person to check (ADO 2843). Record: `docs/plans/spike-0.19/README.md`. The scratch (0.18's plus one environment variable value) was kept for spike 0.14, and **deleted on 21 November 2026** at Boroon's word.
- **Spike 0.14 has all four parts run** (Sessions 25 to 28, 18 to 21 November 2026, ADO 2461, **Done** on 21 November 2026 at Boroon's word; its dates not moved). Part 1 passes: a flow with no connector, made by the Web API as `getai-fl1-exec`, runs, exports and packs again offline. Part 2: the App Spec apply works as the lane identity for a new app (unattended, never `--allow-destructive`); FlowAgent reads and edits flows as the lane identity but cannot list, turn on, turn off or run them (HTTP 401). Part 3: a stdio shim in front of the Dataverse CLI's local proxy counts every MCP call, holds a cap and retries; a retried create whose answer was lost writes twice; every call that reaches Dataverse is billed, tool errors included. Part 4 (Session 28): Copilot CLI runs Microsoft's skills headless as the lane identity on `claude-sonnet-5.5`; the flow story passed; **the App Spec skill stops at the apply on an existing app**, which needs `--allow-destructive` even for one new column; MCP calls per session 0 and 1. Verdict: passed, with the fallback where it applies. **Part 4b (Session 29, 21 November 2026): option (b), an additive change to the existing app with no App Spec apply (the column by Dataverse MCP, the form and view by the Web API through a trusted helper), passed all 18 checks headless as the lane identity (run 40126806).** **Boroon agreed the approach on 21 November 2026:** (b) at night for additive changes to an existing app (a column on an existing table, shown on an existing form and view) through a trusted Web API helper the driver ships; the App Spec apply for a new app; (a), a PARK with the dry run as evidence, for any other change to an existing app until its route is tried. **Edited into the plan the same day, at Boroon's word** (5.6, 11.1, 14.4, 15.1, Appendix C, by Session 29), **with the rest of the spike's results** (Session 28, branch `claude/session-28-2461-plan-edits`: 5.2, 5.4, 5.6, 5.9, 5.11, 5.14, 11.1, risk 34, 14.4, 15.1, Appendices B.1 and D). Record: `docs/plans/spike-0.14/README.md`.
- **Spike 0.17 passes for all four tools** (Session 31, 21 November 2026, ADO 2466, DG2; **Done** at Boroon's word). Each tool gave a readable export of a test session with no client data. Copilot CLI's `--share` writes the fullest (Markdown with tool calls, file edits and shell output), and it also exports Copilot app and VS Code chat sessions, because all three share `~/.copilot/session-state/`; it runs on a copy of the session, so the original never changes. Claude Code's `/export` writes plain text, in a live terminal session only. The how-to for engineers and the checklist for removing client data: `docs/plans/spike-0.17/README.md`. Exports go to `Factory session exports` in Boroon's OneDrive, through an upload-only "Request files" link that has been there since 21 November 2026 (found in Session 65). Their lasting home is the `Uploads` folder in a private channel of an internal Factory Team, which Boroon made on 21 November 2026; ADO 3019 is **Done** since 30 November 2026, at Boroon's word; he is doing the remaining controls himself (Session 65). **`Uploads` is no longer open to everyone in GET AI:** its organisation-wide edit link is removed (checked 30 November 2026). **Checked 26 November 2026 (Session 59): both folders are empty**, so no engineer has sent an export yet. The Microsoft 365 connector reads it from the laptop and from a cloud session, so mining batches (2548) can run in the cloud; list the folder by its item ID, not its path.
- **Spike 0.10 passes by "export both"** (Session 54, 26 November 2026, ADO 2459, **Done** on 30 November 2026 at Boroon's word): the driver's unmanaged and managed exports, unpacked with `Both`, stay byte-identical and pack both kinds offline with the gate's own script; Test's managed upgrades apply and remove dropped parts, at a higher or the same version. Two gate changes 2539 needs first: a first install without `--stage-and-upgrade`, and a pac pin whose checker writes its report (2.4.1's does not). **The pac pin is done** (gate PR 33, 2.15.1, merged 26 November 2026); **the first-install import is written** (Session 61, 27 November 2026, at Boroon's word): gate PR 35, https://getai.ghe.com/GetAI-IP/factory-gates/pull/35, **merged by Boroon on 27 November 2026, 05:28 UTC** (`release` at `860907a`, its tree the same as the tested head `a1eec9c`). Record: `docs/plans/spike-0.10/README.md`.
- **`factory-test` exists** (Session 46, 24 November 2026, ADO 2541, **Done** on 27 November 2026 at Boroon's word): Sandbox, Managed, checker Block, Australia, `https://factory-test.crm6.dynamics.com/`, with the Test identity `getai-nwt-test` (project `nwt`, the Northwind pilot) as its System Administrator application user. **Since 26 November 2026:** the admins made the test user and its group (Session 54 checked them); Session 58 made a GET AI test CA, the Key Vault `kv-getai-factory-aue` (in `rg-getai-factory-aue`, in the Operations subscription) and the test user's certificate, and gave `getai-nwt-test` Key Vault Secrets User on that secret. **Since 27 November 2026 (Session 60):** the admins' work is read back (the CA in the trust store, certificate sign-in for the group only, the binding rules, multifactor), most of it from the directory audit log, and the test user has Basic User in `factory-test`. **Since 27 November 2026 (Session 61):** `certificateUserIds` is set, an identity admin registered an email method for the user (SSPR), and spike 0.11 signed in as the test user headless with the vault's certificate, saved the state and loaded a page (with gate PR 34's sign-in step, merged 27 November 2026). The test CA key can now be destroyed. Record: `docs/plans/factory-test/README.md`.
- **The Northwind project repo `AI-Business-Solutions/ai-factory-nwt` exists** (Session 48, 24 November 2026, ADO 3059, Building): private, ruleset `main-protection`, `factory = enabled`, environment `lcp-test`, the three-key subject template, the six token secrets and variables, and the federated credential `ai-factory-nwt-lcp-test` on `getai-nwt-test`. The Northwind solution (canvas apps left out) is in `factory-lane-1` and on the repo's `main` and `integration` (pull request 1, merged by Boroon on 25 November 2026). Gate PR 29, merged by Boroon on 24 November 2026 (`release` at `4ab02ca`, 659 tests), adds `projects/nwt/` and teaches the manifest check global choices and the `_managed.xml` halves.
- **Spike 0.6 passed, measured in a collector in the job** (Session 55, 26 November 2026, ADO 2451, **Done** on 26 November 2026 at Boroon's word; record `docs/plans/spike-0.6/README.md`):
  - Copilot CLI with the job's own token is billed to the organisation that owns the repository, by day, repository and model, and the bill equals the CLI's usage files to six decimal places;
  - an agent's `tools:` list limits its tools, and `--model` beats its `model:`;
  - `COPILOT_OTEL_ENABLED=true` alone loses all telemetry;
  - `--max-ai-credits` turns tools off at 90% and ends with exit 1.

  **Billing identity: the job token** (Boroon, 26 November 2026). Application Insights waits on Azure access (as 3060). Nine proposed plan edits wait on him.
- **Spike 0.7's exit test is met, on old data** (Session 81, 7 December 2026, ADO 2432, **Done** the same day at Boroon's word; record `docs/plans/spike-0.7/README.md`): the two verifier sessions of gate run 43232961 sum to 52.006750 credits, and the bill for `ai-factory-nwt` on 3 December is 52.00675. No subagent ran. The CLI's cost from telemetry is the billed cost.
- **Spike 0.13 passed** (Session 82, 9 December 2026, ADO 2448, **Done** the same day at Boroon's word; record `docs/plans/spike-0.13/README.md`). The orchestrator identity `getai-factory-orchestrator` (kept for 2552), as Stakeholder and by GitHub OIDC from `getai.ghe.com`, makes, moves, comments on and links stories on the REST API, with a revision guard. Azure Boards `AB#` links work from GHE.com once the app is installed on the org and the project connected (now `AI-Business-Solutions`, `boards-probe` only). **`Fixes AB#<id>` merged into `main` moves a story straight to Done, by the app**, so "only the orchestrator moves states" needs a guard. The identity can also write the PR link itself. **Edited into the plan and cleaned up the same day, at Boroon's word** (5.3, 5.11, 6.4, 11.1, 14.4, 15.1, C.7). The connection stays, with no repos: the app's install went with the scratch repo, so 2552 installs it again for `ai-factory-nwt`.
- **The factory project is on "Factory Builds"** (Session 83, 9 December 2026, ADO 2554 and 2553, **Done** the same day). A process inherited from Agile, made by code, for the factory project and future factory projects (Boroon): plan D.2's 14 states on User Story and Bug, a Finding type (New, Decided, Done), and D.1's 36 fields. The 19 client projects stay on "Agile build v1", unchanged. Factory User Stories not started are now in New, not Proposed.
- **The orchestrator is live on `ai-factory-nwt`** (Sessions 84 and 85, 10 and 11 December 2026, ADO 2552, slices 1 to 3 of 5; record `docs/plans/orchestrator-2552/`). An Azure Function (Flex Consumption, Python 3.12) in `rg-getai-factory-aue` runs `GetAI-IP/factory-control` `main` at `6c17688` and signs in to ADO as `getai-factory-orchestrator` through a managed identity, with no secret or certificate; a signed ping gets HTTP 200, a bad or missing signature 401. The guard is on in ADO: only the group "Factory State Movers" (the orchestrator and Boroon) can move User Stories and Bugs into Queued, Building, Testing, Awaiting review, Awaiting business, Integrated, UAT Ready, In UAT or Done. **Since 11 December (Session 85):** the webhook on `ai-factory-nwt` is live (`create`, `pull_request`, `check_run`); the Azure Boards app is installed on `AI-Business-Solutions` for `ai-factory-nwt` only, and the project's one GitHub connection lists it; the guard stopped the app's `Fixes AB#` move live, and a real branch create moved a scratch story as the orchestrator. **Since 11 December (Session 88, slice 4): acceptance criterion 8 is met.** A real branch, pull request, gate failure, new push, gate pass and merge into `main` moved a scratch story six times, New to UAT Ready, each move by the orchestrator and read back; `integration` was brought up to `main` by a pull request first (decision 7). **2552 is Done (Session 89, 11 December 2026, at Boroon's word):** gate PR 59 (merged by Boroon, `release` at `532bd12`) put Northwind's Azure Boards repo ID in `projects/nwt/project.json`, with an optional schema field; the Function was redeployed from `factory-control` `main` at `6c17688` with that file; a stale state write was refused live with HTTP 412; all eight acceptance criteria are met (the pull request link by the Function is unit tested and deployed, not seen live, as Boroon accepted). Record: `docs/plans/orchestrator-2552/slice-5-notes.md`. Next: the week of human pull requests from Fri 18 Dec.
- **Northwind's `project.json` is on `release`** (gate PR 56, ADO 2559, **Done** 10 December 2026; merged by Boroon on 9 December 2026, `release` at `747cb42` with gate PRs 53 and 55): Northwind maps to `getai-overnight-ai-factory`, `fl1`, `lcp`, **residency tier T1** (Boroon, 9 December 2026). **A new gate rule waits in 2591** (Boroon, 9 December 2026): a pull request that changes no solution files runs no AI checkers, decided by script from the changed files, before `main-gate` goes active; plan 5.9 and Appendix B need an edit with it.
- **The Ignite re-check is done** (Session 33, 23 November 2026, ADO 3024): `docs/analysis/ignite-2026-recheck.md`. No rename, nothing GA for the night lane's tools, Copilot residency still US and EU only; nine GA items touch the plan, **edited into the plan the same day at Boroon's word**.
- **ADO matches `docs/plans/schedule.md`** (checked read only by Session 59, 26 November 2026): the state, Start Date and Finish Date of every story from 2427 to 3106 in the schedule's order table.
- PR 9 (Session 4) and PR 10 (Session 5) are merged.
- The main plan is V3.1, dated 1 November 2026: `docs/sources/plan-v3.1.md`.
- **The Get AI Engineer's material is assessed** (Session 14, 6 November 2026): `docs/analysis/delivery-vault-assessment.md`. It found the Power Platform standards, patterns and export procedure in the Get AI Engineer's older vault in Azure DevOps, and recommends building live in the lane with the export as the record.
- **Live build is decided (Boroon, 7 November 2026) and edited into the plan** (Session 15). In lane B (low-code), agents build live in the lane. A trusted driver step, not the agent, exports and unpacks the solution, and that export is the PR's source. Builders stay only where Microsoft ships a generator: App Spec, `pac copilot`, code apps, PCF and plug-in source. Pro-code is unchanged. Three spikes must pass before Stage 3: 0.18 (headless YAML export), 0.19 (reset fidelity) and the widened 0.14. `GetAI-IP/factory-gates` now lags the plan; the follow-ups are under Open items.
- Spikes 0.2, 0.3, 0.6, 0.10, 0.13, 0.14, 0.17, 0.18, 0.19 and 0.20 are the plan items tested on real services (0.10's and 0.11's results feed the exit test). Every other item marked `[untested]` in the plan is still untested. The plan is edited for spike 0.2's result (11 lines, Session 12), spike 0.3's (9 lines, Session 13), the live-build decision (Session 15), spike 0.18's result (Session 19) and spike 0.19's (Session 20), each at Boroon's word.
- **The rest of Stage 1's day gate is planned** (Session 17, 7 November 2026, a cloud session): `docs/plans/stage-1-day-gate-plan.md`, nine build sessions DG1 to DG9 for 2545, 2544, 2546 and 2548 with spike 0.17, dated 12 November to 15 December. Boroon decided D1 to D6, and the plan is edited for them. The gate scripts (2538) wait on spike 0.18.
- **DG1 is done** (Session 18, 7 November 2026, a cloud session, brought forward from 12 November): `staging/` with its README, and `staging/factory-manifestos/` with its README and the three project templates (`glossary.md`, `docs/adr/README.md`, the `coding-standards.md` header). 2545 stays open until DG3 (Friday 20 November).
- **DG3 is run** (Session 23, 13 November 2026, a week early): `GetAI-IP/factory-manifestos` exists on `getai.ghe.com` (private, ruleset `main-protection`), and its pull request 1, merged by Boroon on 13 November 2026, holds the low-code coding standards: 50 with the vault's client-token ones kept, anonymised. 2545 is Done.
- **2544 is built: DG4 and DG5 done** (Sessions 35 and 36, 23 November 2026). Spec Kit pinned at 1.4.3, the `getai` and `getai-lcp` presets, the `getai-spec-check` extension and bundle in `staging/factory-manifestos/spec-kit/`; the spec check `staging/factory-gates/spec/check_spec.py` with 98 passing tests, and its byte-identical copy in the extension. The stage 1 exit clause "a spec with an open marker or no scenarios cannot become Factory Eligible" is shown by two fixtures failing. Pull requests 47 and 48 are merged, and **2544 is Done** in ADO (23 November 2026, at Boroon's word).
- **2546's scenario format is written: DG7 part 1** (Session 51, 25 November 2026, ADO 2546 Building). `staging/factory-manifestos/conventions/`: `locked-scenarios.md`, `scenario.schema.json` and two Northwind examples, so 3027 (`run_workflow.py`) can start. The Playwright kit (DG7 part 2) runs in its own session, Session 52.
- **2739 is Done: the staged day-gate files are moved and merged** (Session 57, 26 November 2026, DG8; Done at Boroon's word, on its date). `GetAI-IP/factory-manifestos` pull request 2 (merged by Boroon with a merge commit, `main` at `5fc4d56`) holds the templates, the Spec Kit presets, extension and bundle (1.4.3) and the scenario conventions, with their history; gate PR 32 (merged, `release` at `2709f49`, read back: 778 tests, checks clean) holds the Playwright kit v0 in `playwright/` (axe 4.12.1, the toolkit vendored at `3233f3e`). `staging/` is deleted (planning pull request 71, merged 26 November 2026, DG8 step 4); change the GHE copies. The plan's three lines on staging are edited, at his word (pull request 72). The Spec Kit catalog (DG8 step 5) comes after the exit test. A1's first pass (2740) is Done, and its pin round is ADO 3106 (Wed 2 to Thu 3 Dec).
- **The third-party skills policy (plan 8.3) is applied to every vendored skill** (Session 21, 11 November 2026, a cloud session, ADO 2549): `docs/analysis/skills-policy-check.md`. All 56 shelf skills match upstream at their pins, all are MIT, and all but `poteto-mode` (shelf only) are read in full. The register's rows now have a file, `docs/component-register.md`, and the shelf holds each source's licence text. All 44 live skills name their source commit in their first lines.
- Boroon said more context will be added in later sessions.
- Work is sized with T-shirt sizes (XS to XL), approved on 1 November 2026. See `CLAUDE.md`.

## Open items

- ~~Is 2539 Done?~~ **2539 is Done** (Boroon, 7 December 2026, "Yes, mark it Done"; ADO rev 40, with a closing note). So Stage 1's exit test has passed, and Stage 2 starts with 2448 on Mon 11 Jan (`docs/plans/schedule.md`). Every item of plan 11.2's Stage 1 exit test has passed (Session 78's entry has the table). He accepted two points: `danger`'s merge policy step is red on a human pull request by design (a human merge needs another person's approval), and the full run on pull request 3 (43232961) was on `release` at `ffffb94`, before gate PRs 46 to 48 (none changes the import, the tests or the verifiers; a re-run is optional).
- **Side findings from 2552's slice 3** (Session 85, 11 December 2026; none blocks 2552; details in `docs/plans/orchestrator-2552/slice-3-notes.md`, findings):
  - **Tasks are not guarded:** `Fixes AB#<task>` merged into `main` closes a Task, by the Azure Boards app (shown live). The guard covers User Stories and Bugs only. Northwind's open pull request 9 names a Task (2568). The second engineer was told to write `AB#<id>` alone.
  - **2566 and 2560 stay in Awaiting review.** Their pull requests (6 and 7) merged on 10 December, before the webhook, so no event will move them to UAT Ready. Boroon can move them by hand; he is in "Factory State Movers".
  - **The Azure SDK logs HTTP headers to `AppTraces`** at Information level on every sign-in (values redacted). That spends the 0.1 GB daily cap faster; a `factory-control` change could set the `azure` logger to Warning.
  - **Two steps have no code path with our sign-ins:** changing the app install's repositories (the `gh` OAuth token gets HTTP 403) and deleting an ADO GitHub connection (no public API). Both are portal steps.
- **Left over from 2552, each with its next step** (Session 89, 11 December 2026; none blocks anything; details in `docs/plans/orchestrator-2552/slice-5-notes.md`, "What is left"):
  1. ~~Clean up the scratch User Story of the 412 test.~~ **Done 11 December 2026, at Boroon's word:** read, set to Removed with a `/rev` test, read back (no tags).
  2. ~~See the Function write a pull request link live.~~ **Done 14 December 2026 (Session 90):** `ai-factory-nwt` pull request 14 left `AB#` out on purpose, and the story's pull request link was written by `getai-factory-orchestrator`, in the same revision as the move to Testing; result in a comment on 2552. The step was: Step: in the week of human pull requests from Fri 18 Dec, leave `AB#<id>` out of one holiday pull request's description on purpose, then read the story back for a link written by `getai-factory-orchestrator`; result in a comment on 2552. The reminder is on 3413's row in `docs/plans/schedule.md`. The Function's own handling of a 412 stays unit tested only; nothing to do.
  3. **Read back what a deploy is running: ADO 4352** (new story, Stage 2, under Feature 2551, related to 2552; criteria proposed, not agreed; not dated, on the schedule's not-dated list). Until it is built, prove a redeploy by rebuilding `projects.json` from the same `release` commit, as Session 89 did.
  4. **One gate test fails on the laptop and passes in `self-test`:** `test_lcp_verify_runs_the_trusted_copy_as_evidence_on_its_own_kit`, the same on untouched `release` at `0cfa39e` (Python 3.15 on macOS; `self-test` is 3.11 on Linux). Step: the next session that changes `factory-gates` runs that one test on Python 3.11 on the laptop to tell the Python version from macOS, and fixes the test in its own gate pull request if it is the test. Until then, a local run showing only this failure is not a reason to hold a gate pull request; `self-test` decides.
- **Side findings from 2552's slice 4** (Session 88, 11 December 2026; none blocks 2552; details in `docs/plans/orchestrator-2552/slice-4-notes.md`, findings):
  - **The gate kit's certificate sign-in is flaky:** it failed at 06:53 and 09:14 UTC and passed at 02:00 and 09:25 the same day. After the email, Entra showed no certificate option, with no error code and nothing in the test user's sign-in log. A failure sends the story back to Building, and only a new push brings it back to Testing (a re-run sends no `pull_request` event). It will hit Northwind's holiday pull requests from Fri 18 Dec now and then. A gate change (keep the page's text in the evidence, or retry the sign-in once) is for a gate session.
  - **Copilot's pull request reviewer was requested on `ai-factory-nwt`** pull requests 9 and 10, and ran on 10. Not part of the gate. Whether it should run on factory repos, and its cost, is for Boroon.
  - **`integration` is behind `main` again**, by pull request 9 (the project's `lcp-verify` copy, no solution parts) and the scratch merge and its revert. The role is not affected.
  - **Only someone on `protected-paths`' bypass list can push a spec on a human branch** (`specs/` is protected); GitHub prints "Bypassed rule violations" on such a push.
- **Team settings on `getai-overnight-ai-factory`** (a side chat of Session 85, 11 December 2026; read only, nothing changed):
  - **Backlog level automation is off.** On the team's Stories level, all three rules (activate parent, resolve parent, complete parent) are off, so closing a Task or Bug cannot move its parent story. Nothing to change: only the orchestrator and Boroon should move guarded states.
  - **"Working with bugs" is "Bugs are managed with tasks".** So Bugs sit under stories on the taskboard, not on the Stories backlog or board. The factory treats Bugs like stories: the guard and the state map cover User Story and Bug, and plan V3.1 line 329 sends bugs through their own bug workflow. So "Bugs are managed with requirements" is probably the better fit. Not recorded anywhere else in the repo. **Boroon decides before it changes.**
- **3059's two after-2539 items** (3059 Done at Boroon's word, 8 December 2026; from its ADO body): `workflow_ref` in the federated credential's subject template for `ai-factory-nwt`, and `plan_from_export.py` counting the app and site map twice, once per `_managed.xml` of a `Both` unpack. Neither blocks anything; pick them up in a gate session.
- **Plan 5.7 is still out of date in two places** (found in Session 78, not edited): both branch rulesets list "merge queue", which gate PR 39 took out (GitHub does not accept it in an organisation ruleset); and the `protected-paths` bullet does not mention `/**/*` (gate PR 44) or that it ignores case (gate PR 46). A plan edit, for Boroon's word.
- **The first gate run fixes for 2539: gate PR 43, merged by Boroon on 3 December 2026** (Session 77, `release` at `05014e6`, read back clean): no SARIF upload, `--activate-plugins` on the import in both modes, and 90 days for the evidence artifact (Boroon, 2 December 2026). The plan matches. The caller dropped `security-events: write` in `AI-Business-Solutions/ai-factory-gate-caller` pull request 1, merged by Boroon the same day (`main` at `bcae784`). The next run, 43168866 from Session 74's AC-4 push, **installed Northwind in `factory-test`** with `--activate-plugins`, then failed at the UI suite before the verifiers; Session 74 reports on it. Never use "Re-run failed jobs" on run 42618941: it keeps the old workflow and stops at the upload again.
- **The verifier set for 2539 is gate PR 45** (Session 75, 1 to 3 December 2026), https://getai.ghe.com/GetAI-IP/factory-gates/pull/45, from the gate branch `gate-2539-verifier-set` at `d0ba495`, on `release` at `aaa139f`. **Merged on 3 December 2026** at Boroon's word (`release` at `ffffb94`; read back clean). AC-4 is out of Northwind's spec (Boroon, 3 December 2026; Session 75's entry). As approved (Boroon, 30 November 2026, Session 71: "Yes, all three"): It is one gate pull request under 2539, with no new story. It starts from `release` once the Copilot step fixes (exit test item 3 below) are merged, and must be merged before the rerun on Thu 3 Dec. **They are merged, so it starts from `9c0ed5b`** (30 November 2026, Session 72). Boroon is asked again before it is opened.
  - **In it:** the `lcp-evaluator` agent (no `shell` tool until `lcp-verify` exists), `prompts/lcp-evaluate.md`, and the acceptance and exploratory prompts; a pinned Playwright MCP with only the browser tools it needs, and corrected permission rules; trusted copies of the spec and gate results for the verifier to read; a check that stops the step if an agent or prompt file is missing or empty; a `PASS` that needs screenshots that exist, with one for every criterion in the acceptance focus; tracing blocked, and a clean-up that catches trace files of any name; the sign-in file out of the verifier's reach.
  - **Not in it:** `lcp-verify` (2566), the regression prompt (nothing starts it until the inventory exists), the rubrics, and the review's agent and prompts (2592, Stage 3). So 2539 won't prove that AI can review a PR or raise its score.
  - **Traces:** screenshots only. **The plan edits for the set are made** (Session 75, 3 December 2026, at Boroon's word): 5.7, 5.9, 8.2, B.3, C.2, Appendix A's `verify-in-test` and a 14.4 row. **Boroon confirmed the seven choices** in the gate README the same day. ~~The README still says "to confirm"~~: gate PR 47 marks them confirmed (Session 78, merged 7 December 2026).
  - This closes the two open items Session 68 found (the gate's missing AI files, and traces). Both are removed from this list, and the trace note in `docs/plans/spike-0.11/README.md` is updated.
- **Decide the no-spec case before Stage 3** (the verifier set's choice 1; Boroon, 3 December 2026). The verifiers check the specs a human pull request changes, or an agent pull request's own locked spec. So a human pull request that changes no spec (docs only, say) cannot pass them, and neither can a merge queue run of an agent pull request, which has no lane. Decide before the night lane. The answer will need a gate change.
- **Appendix A's `danger` lags the gate** (found by Session 75, 3 December 2026; Boroon asked for this item). It lacks gate PR 40's lines (Node `22.x`, no `COPILOT_OTEL_ENABLED`, one telemetry file per review, `--model claude-sonnet-5.5` and `--disable-builtin-mcps`) and the team reader App's token for the merge policy (gate README finding 19, ADO 2537). `verify-in-test` has gate PR 40's lines since Session 75. A plan edit, for Boroon's word.
- **What the Stage 1 exit test (2539, now Fri 4 Dec; was Fri 27 Nov) still needs** (gathered by Session 59 on 26 November 2026; brought up to date by Session 61 on 27 November 2026, 05:45 UTC, with ADO read the same day). 2539's own test: a human PR on Northwind runs the full gate in Test and posts evidence, and a seeded `tests/acceptance/` or `scripts/` edit is blocked by the push ruleset and by `locks`. ADO: 2539 Proposed, due Fri 4 Dec. **Done on 7 December 2026 (Session 78), at Boroon's word.**
  - **Done today:** the first-install import (gate PR 35, `solution_in_test.py`, merged, `release` at `860907a`); the test user's sign-in (2447 Done; gate PR 34, merged); the test user's Northwind access as a role in the solution ("Northwind Orders User", `ai-factory-nwt` pull request 2, merged); 2541 Done; **the gate's Playwright step** (gate PR 36, https://getai.ghe.com/GetAI-IP/factory-gates/pull/36, Session 62, **merged by Boroon on 27 November 2026, 11:40 UTC**, `release` at `93b68b8`, its tree the same as the tested head `846105b`; read back by Session 61: 802 tests, 4 skipped by design, manifest, hash and rulesets checks clean, 119 hashed files, `pending-scripts.txt` 2). Boroon chose `gate.json` for its settings and a lookup of the app's ID in Test after the import (`app_in_test.py`). It reads the settings before the import, adds a second `azure/login` right before the tests, uses spike 0.11's six variables, runs the tests with `--trace=off`, and deletes `.auth/` before any evidence is uploaded. Not run in a gate job yet, and the app ID lookup waits on Northwind being in `factory-test`.
  1. **The rulesets: 2520, 2529, 2521** (**2521: the four rulesets are live on `AI-Business-Solutions` since 30 November**, applied from `release` at `0f46ce4` at Boroon's word, after gate PRs 38 and 39 (Session 69); **2521 is Done** (Mon 7 Dec, Session 79, at Boroon's word: 2526 and 2527 Closed, 2528 moved to Stage 3 under 2576, 2525 moved to 2539); 2520 is Building, with a placeholder date of Mon 31 May 2027; **2529 is turned on, and Done**; Boroon, org admin). They are `main-gate` (55991), `integration-gate` (55996) and `factory-required-workflows` (56006) in Evaluate, and `protected-paths` (56001) active. The first gate run was on 1 December (Session 74), so Evaluate does start the gate. Neither half of the blocked edit has been tested. **`protected-paths` probably misses files in subfolders** (2526, Session 74's entry). Decide on this before the blocked-edit test. **2520 is on hold and counts as passed** (Boroon, 30 November 2026, Session 66), so 2521 and 2539 do not wait on it. 2529 did not need to wait for it: see the `self-test` bullet below.
     - **Modes (Boroon, 30 November 2026, Session 69):** `main-gate`, `integration-gate` and `factory-required-workflows` stay in Evaluate until he says otherwise, after 2539 too. `protected-paths` is active.
     - **`protected-paths` misses every subfolder of a protected folder** (2526, Session 76, `docs/plans/protected-paths-2526/`). GitHub reads a final `/**` as the folder's own files only. **Proven live by run 1 on 3 December 2026.** The fix (send `/**/*`) is gate PR 44, merged and **applied on 3 December**. **Run 2 then proved the fixed rule live** from outside both bypass teams, for every pattern and every kind of change (128 blocks). GitHub also blocks capital-letter variants. Boroon chose that `locks` follows (3 December 2026): gate PR 46, merged. **2539 must not pass until the live rule is proven from outside both bypass teams, by an identity that can push normal files, for every protected pattern, with each blocked case in its own push** (Boroon, 1 December 2026). The test plan there waits on his choices. **Met by run 2 (Session 76).**
     - **Expect one red step in 2539:** the last step in `danger` (`merge_policy.py`) needs a merge reviewer's approval, and authors cannot approve their own pull requests. In Evaluate it should not block the merge. Proposed: accept it as expected and record why.
     - **Done: both halves passed.** The push ruleset in run 2 (Session 76), and `locks` on 3 December (Session 78: runs 43373731 and 43373736 failed `locks` on `agent/fl1/2539-1` and `agent/fl1/2539-2`, and the project repo's `vars` reached the gate). The plan as it was: **Test the blocked edit in two parts:** `locks` checks agent branches only, so push the edit to one, such as `agent/fl1/2539-1`, and open the pull request (`fl1` must be in `LCP_LANES`. On 30 November 2026 it was not set on `ai-factory-nwt` or as an org variable that repo can read. Set it first, or `map` fails the agent branch as an unknown lane. Whether a ruleset run reads the project repo's variables is not tested). For the push ruleset, the push must come from outside both bypass teams. Try a workflow's job token (untested), with one person's push as the backup.
     - **The check names (2525, under 2539 since Session 73):** the first gate run confirmed `lcp-gate / <job name>`, such as `lcp-gate / map lane`. No check is called just `lcp-gate`, the name both branch rulesets pin. Change that before either one is active. 2525 is still New in ADO. **Done (Session 78):** gate PR 47 pins all six, merged 7 December; both rulesets applied the same day at Boroon's word, still in Evaluate; 2525 Closed.
  2. **3060, the evidence storage** (**Done** on its date, Mon 30 Nov, at Boroon's word): **built on 30 November 2026** (Session 68; `factory-test` README, section 2b). `stgetaifactoryaue`, its `nwt` container, the 400-day rule and the roles exist, and `EVIDENCE_ACCOUNT` is set. The Test identity writes the evidence (Boroon). `LCP_KEYVAULT` is not needed: since gate PR 36 the vault's name is in `gate.json`. **Gate PR 37** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/37) signs in again before the copy and gives each workflow run and attempt its own folder. Boroon merged it the same day, 03:48 UTC (`release` at `d7379c8`, read back clean). The first gate run tested it: five files reached Blob as the Test identity (Session 74). GitHub's own copy is kept for 90 days, the repo's limit, not 400.
  3. **The Copilot step fixes from spike 0.6: done** (Session 72). Gate PR 40, https://getai.ghe.com/GetAI-IP/factory-gates/pull/40, **merged by Boroon on 30 November 2026, 08:14 UTC** (`release` at `9c0ed5b`, its tree the same as the tested head `448bd54`, read back clean: 813 tests). Both jobs use Node `22.x`, and both AI steps pass `--model claude-sonnet-5.5` and `--disable-builtin-mcps` and give each session its own telemetry file. Not run in a gate job. **`danger`'s telemetry is still lost when the job ends** (gate README finding 20). The upload step is left for 2592 (Boroon, "Yes, open as is"). `lcp-evaluator` gets `shell` only once `lcp-verify` exists, as agreed for the verifier set.
  3a. **The verifier set (Session 75): gate PR 45**, https://getai.ghe.com/GetAI-IP/factory-gates/pull/45. **Merged on 3 December 2026** at Boroon's word (`release` at `ffffb94`, its tree the same as the tested head `d0ba495`; read back in a fresh clone: 907 tests, 4 skipped by design, manifest, hash and rulesets checks clean, 128 hashed files, `pending-scripts.txt` 2). **AC-4 is out of Northwind's spec** (Boroon, 3 December 2026), so its three criteria can each be shown in the app. Not run in a gate job yet. **Run 43232961 (3 December) ran it on pull request 3: both verifiers PASS** (Session 74's entry).
  4. **DG9 (2546): Done on 3 December 2026, at Boroon's word; AC-4 and the accessibility test moved to the new story 3282.** The human PR's content was done in Session 74, on 1 December: a spec and four locked tests, in `ai-factory-nwt` pull request 3 (https://getai.ghe.com/AI-Business-Solutions/ai-factory-nwt/pull/3), open. The accessibility test comes in a later pull request, with its baseline (axe at 4.12.1). **3 December: AC-4 moved out, so three tests, and all three passed in `factory-test` in run 43232961** (Session 74's entry).
  5. **The first gate run on that PR: run on 1 December, and it failed at the SARIF upload** (https://getai.ghe.com/AI-Business-Solutions/ai-factory-nwt/actions/runs/42618941, Session 74). It confirmed the Test credential's subject, the checker on pac 2.15.1 and the evidence copy to Blob. It did not reach the import, so it did not install Northwind or the role in `factory-test`. `run_workflow.py`, the kit and the verifiers have still not run in a gate job. **Fix the upload before the next run,** and consider adding `--activate-plugins` to the same change (proposed session "64. Stage 1 - Fix - First gate run fixes (2539)"). **3 December (Session 74's entry): gate PR 43 fixed it.** Run 43168866 installed Northwind, and its attempt 2 passed AC-2 and AC-3. **Run 43232961 (on `ccc2b31`) then passed every test and both AI verifiers**. Only `danger`'s merge policy failed, as expected. Still to test for 2539: the blocked edit.
  6. **Done on 3 December, by Boroon, after run 43168866 installed Northwind. It was:** `pac admin assign-user --environment https://factory-test.crm6.dynamics.com/ --user factory-test-nwt@getai.com.au --role "Northwind Orders User"`. `factory-test` held neither Northwind nor the role on 27 November 2026, 04:33 UTC.
  7. **Optional:** the retry on 0x80060888 in `run_workflow.py` (reads straight after an upgrade; less likely on a first install).
  - **Part of Stage 1's exit, not 2539 itself: 2548 (mining): Done on 30 November 2026, at Boroon's word.** **Since 30 November 2026 (D5, Session 65): 20 of Boroon's own sessions by default, without waiting for engineers'.** All 20 are reviewed, from extracts, which count as mined (Boroon, 30 November 2026). Seven rules from them are merged (pull requests 78 and 79). Findings: `docs/analysis/session-mining.md`.
  - **Not blocking:** the plan edits below; Boroon destroys the test CA key (`~/factory-test-ca/factory-test-ca.key`, then its passphrase); `integration` (at `8056437`) moves to `ai-factory-nwt` `main` (`c1d9a85`) at his word.
- **Spike 0.7 left one question** (Session 81): whether a subagent's model calls show as `chat` spans, and whether the parent's `nano_aiu` includes them. No subagent has run in any session we hold. It matters only if an agent gets a tool that starts subagents. A new run costs about 5 to 15 AI credits plus a scratch repository (`docs/plans/spike-0.7/README.md`).
- **Plan edits waiting on Boroon's word** (proposals, not made): spike 0.10's ten, except proposal 3, which is made (`docs/plans/spike-0.10/README.md`), spike 0.6's nine (edit 5 narrowed by spike 0.7: reconcile per day, organisation and repository, not per model) and spike 0.20's seven (their READMEs), Session 38's 5.6 and risk 11 (an XML pack drops a component silently), Session 34's Appendix A Copilot install lines (lockfile, not `npm install --global`), the Copilot step fixes (5.2, 7.2, 10.1, a 14.4 row and Appendix A's `danger`; Appendix A's `verify-in-test` has them since Session 75; Session 72's entry), Session 58's role on the test user's certificate (5.3: Key Vault Secrets User on the secret, proved by 2447 on 27 November 2026), spike 0.11's proposals (its README), and 2521's ruleset modes and the merge queue, which an org ruleset cannot hold (5.7, 11.2 and a 14.4 row; Session 69).
- **Branches left off `main` on purpose** (Session 59): `claude/session-21-progress-dashboard` (its three files reached `main` by pull request 77, merged by Boroon on 27 November 2026; the branch can be deleted at his word), `claude/sharp-wright-1muptp` (an agent-made skills review, kept off `main` per `CLAUDE.md`), and two empty branches from 2 November.
- **`run_workflow.py` is written, smallest version that fails closed** (Session 53, 26 November 2026, ADO 3027 **Done** at Boroon's word; DG9 owns its first live run): gate PR 31, https://getai.ghe.com/GetAI-IP/factory-gates/pull/31, from `release` at `5ba13be`, **merged by Boroon on 26 November 2026** (`release` at `f8bbda9`; head `309901b`, `self-test` green, run 41298691). **Read back on `release` the same day:** 778 tests pass (4 skipped by design), `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean, `pending-scripts.txt` 2, the merge's tree the same as the PR's head, both Northwind examples valid with `--check`. Before the merge, locally: 778 tests pass (57 new, 4 skipped by design), `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean, `pending-scripts.txt` down to 2 (`cs-runner/run.mjs`, `run_holdout.py`). Not yet run against Dataverse: the first real run is DG9 or 2539, in `factory-test`, through the gate only. The choices for Boroon are in the gate README, "The locked scenario runner (ADO 3027)". **Next for the gate:** Session 54's two blockers for 2539. **The pac pin is done** (gate PR 33, merged 26 November 2026). **Still waiting on Boroon's word:** the first-install import (add `--stage-and-upgrade` only when the solution is already in Test) and an optional retry in `run_workflow.py` on 0x80060888; Session 53's entry says what each is.
- **`static`'s last four checks are written, smallest versions that fail closed** (Session 50, 25 November 2026, for ADO 2539): gate PR 30, https://getai.ghe.com/GetAI-IP/factory-gates/pull/30, **merged by Boroon on 25 November 2026** (`release` at `5ba13be`, the tree `self-test` passed in run 41120051). Read back the same day: 721 tests pass (4 skipped by design), `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` are clean, and `pending-scripts.txt` holds 3 scripts, all `verify-in-test`'s (`run_workflow.py`, `cs-runner/run.mjs`, `run_holdout.py`). 3027's gate PR now starts from `5ba13be`. The choices for Boroon are in the gate README, "The four smallest-version checks (ADO 2539)". Plan Appendix A's "Lints and limits" step matches it, with a 14.4 row (Boroon's word, 25 November 2026).
- **Done: `factory-manifestos` pull request 1 merged** (Session 23): https://getai.ghe.com/GetAI-IP/factory-manifestos/pull/1, the 50 low-code standards, merged by Boroon on 13 November 2026 (`fd2e268`); 2545 is Done in ADO. The plan now says 50 (5.10, 5.12 and a 14.4 row, edited at Boroon's word, Session 23). Also still open from DG3: Boroon to ask the Get AI Engineer to review the standards (not blocking); `main-protection` there is a second-approver stopgap that 2520 must raise to 1 approval.
- **The Ignite re-check is edited into the plan** (Session 33, at Boroon's word): `docs/analysis/ignite-2026-recheck.md`. Two actions sit outside the plan, for Boroon: the tenant's routing rules and app creation spaces for Copilot Managed Runtime (plan 5.4), and a check that no team on `getai.ghe.com` sets default Copilot plugins (plan 8.3 point 7).
- **The first component register review was due on Monday 23 November 2026,** with the Ignite re-check (done, Session 33) and A1's first pass (done 26 November 2026, ADO 2740). Still not done: the review itself. Session 56 found that all three skill sources have moved under the folders we copy (Addy 39 files, Pocock 1, pstack 97). For each row of `docs/component-register.md`, check the source for changes since its pin (the file says how) and update "Last checked". Also look at: the five principle fragments, whether skills and plugins installed on the claude.ai account belong in the register, and the A1 kits as new rows.
- **`poteto-mode` is not read in full** (shelf only): its `watch-pr` code and tests, and most of `check-plan.mjs` and `worktree-audit.sh`. Read them before any adoption (rule 19).
- **"Agile build v1" differs from plan Appendix D.2** (seen 7 November 2026, Session 15). The process exists in the `getai` organisation, but its User Story states are not D.2's, it has no Spike type, and the D.1 custom fields were not checked. Before Stage 2 changes it, find which projects already use it.
- **The factory's own backlog is in ADO,** project `getai-overnight-ai-factory` (created 7 November 2026, Session 15). Keep it current: at the end of each session, add the session's time and tokens to its stories (`CLAUDE.md`, end step 3), and move the stories it finished to Done.
- **`GetAI-IP/factory-gates` lags the plan after live build** (Session 15, 7 November 2026). **Items 1 to 5 and 7 are done in gate PR 15** (Session 30, 21 November 2026, ADO 2511, https://getai.ghe.com/GetAI-IP/factory-gates/pull/15), **merged by Boroon on 21 November 2026** (`96b6c61`); so are item 9's two names. ADO 2511 is Done. Item 6 moved to 2538 (ADO task 2517, at Boroon's word). Items 8 and the rest of 9 stay with 2538. The list as Session 15 wrote it (read from the clone at `85ad2b5`, the same as `release` then):
  1. `pending-scripts.txt`: delete `lcp/create_schema.py` and `lcp/create_security.py` (verify-in-test); add `lcp/plan_from_export.py` and `lcp/check_inventory.py` under `# static`. `tests/test_workflow.py` keeps this list and the workflow in step.
  2. `.github/workflows/lcp-gate.yml`, to match plan Appendix A:
     - in `build`, the step name and comment for generator-backed builders;
     - in `static`, `fetch-depth: 0`, the "Export-diff plan against the base commit" step and the `export-plan` artifact;
     - in `verify-in-test`, drop the "Schema and security plan" step and download `export-plan` into `evidence/`;
     - `merge_danger_floor.py` (pre-floor and floor) and `verifier_plan.py` read `--plan evidence/export-plan.json` instead of `--schema-plan` and `--security-plan`.
  3. `lcp/check_builders.py`: narrow it to generator-backed parts. Its docstring still says agents edit per-component builders. Decide how a project declares its generator-backed builders: keep `workflows/build/*.py` as thin wrappers around Microsoft's generators, or use a declared list. Consider failing any builder that writes under `src/`, which only the driver writes now. Update `tests/test_check_builders.py` and the fixture `tests/fixtures/builder-project/`: its builder is a per-component builder.
  4. `README.md`: the rows and findings about per-component builders (the `check_builders.py` and fixture rows, the `build` job steps, and the findings on `workflows/build/`).
  5. `templates/CODEOWNERS`: the commented `/workflows/build/` line. `builders/lib/**` stays protected in `check_protected_paths.py` and `rulesets/protected-paths.json`, as the plan keeps it.
  6. When `lcp/danger-rules.yml` is written: the new B.1 rows and the rule names `export-additive` and `export-flow-logic`.
  7. Regenerate `scripts.sha256` with `lcp/manifest.py` after the script changes.
  8. (Added Session 17, D3.) A job in `lcp-gate.yml` that runs the gate's trusted `spec/check_spec.py` on spec PRs and checks the hash of the copy vendored under `.specify/`. The script itself is built in 2544 (DG5) and reaches `factory-gates` in the move (DG8). For 2538. **Built in 2538's slice C** (Session 42, 23 November 2026), as a step in `locks` with `lcp/check_specs.py`, and the script came into `factory-gates` early; on gate branch `verify-in-test`, not merged yet. **Checked in Session 36 (DG5): still right.** What DG5 settled for the job: the vendored copy is at `.specify/extensions/getai-spec-check/scripts/check_spec.py` (seen in a real `specify extension add --dev` on 1.4.3); run `python3 -I gate/spec/check_spec.py --spec pr/specs/<ado-id>-<name>/spec.md --profile <lcp|pcp> --repo pr` once for each spec folder the PR changes (its `spec.md` or `checklists/`); exit 1 fails the job, and the output is plain lines (`FAIL [rule] path:line: message`, `WARN [design-leak] ...`). Take `--profile` from the project manifest or lane map, not from the spec's own header: the script fails a header whose `profile` differs from `--profile`, and that check means nothing if the job reads the value it checks. `spec/check_spec.py` joins `scripts.sha256` when DG8 regenerates it.
  9. (Added Session 19, spike 0.18.) The XML source layout, not YAML: `lcp/pack_offline.py` calls its `--source` "the YAML-format solution folder" (help and docstring), and `lcp-gate.yml`'s `build` step is named "Pack the solution offline (YAML source format)"; plan Appendix A now says "XML source layout". When the manifest check is written, it reads the declared root components from `Other/Solution.xml`; when `danger-rules.yml` is written, its B.1 rows use the XML folders (`Entities/`, `Workflows/`, `Roles/`, `environmentvariabledefinitions/`) and connection references come from the export-diff plan. Consider moving the pac pin from 2.4.1 to 2.14.1 (identical output for the five types tested; read its release notes first, A1). For 2511 and 2538. **Correction from spike 0.19 (Session 20):** `Other/Solution.xml`'s `RootComponents` does not list every root component; in `FactorySpike` it left out the environment variable and the connection reference, which are only in `environmentvariabledefinitions/` and `Other/Customizations.xml`. So the manifest check reads the whole tree, not only `Other/Solution.xml` (`docs/plans/spike-0.19/reset_probe.py`, `read_commit`, does this).
  - **Not on `pending-scripts.txt`:** `export_lane.py`, `reset_environment.py` (now with leftover removal and the proof) and the lane drift check. They run in the execution workflow in `factory-control`, not in `lcp-gate.yml`. They are Stage 3 builds, after spikes 0.18 and 0.19.
  - **2538 is Done** (Sessions 38 and 40 to 43, 24 November 2026; gate PRs 21 to 25, merged by Boroon). Items 6, 8 and the rest of 9 went into it.
- **The gate's managed pack cannot come from the driver's export as tried so far** (found in Session 30, gate README finding 11; untested). `build` packs `solution_managed.zip` from `pr/src`, and `verify-in-test` runs the checker on it and imports it into Test. Microsoft's SolutionPackager page says the tool cannot convert unmanaged to managed, and pac's help says a Managed pack works only from a folder unpacked with `--packagetype Both`, which needs a managed export too. Spike 0.18 exported unmanaged only. Ways out: the driver exports both kinds and unpacks with `Both`; or the gate imports the unmanaged zip into Test; or a trusted step imports unmanaged into a build environment and exports managed (needs credentials). Settle in spike 0.10 (2459) or before the Stage 1 exit test (2539), then a plan change at Boroon's word (5.6, 5.7, Appendix A). **Settled by spike 0.10 (Session 54, 26 November 2026): "export both" works** (`docs/plans/spike-0.10/README.md`); the plan edits are proposals there, not made.
- **This planning repo is public** (checked 4 November 2026 with `gh repo view`; a signed-out browser could also open it). Anyone can read the plan, the cost model, the org names, `getai.ghe.com`, the gate's design and the identity names. Boroon to decide. Advice: make it private (Settings, General, Danger Zone, Change visibility). The catch: on GitHub Free, rulesets are not enforced on private repos, so `main` loses its ruleset unless the account is on Pro; with Boroon as the only writer that matters less. Making it private stops new readers but does not undo copies already made.
- **Gate work is laptop work (decided 3 November 2026).** Connecting `getai.ghe.com` to Claude's cloud (Git providers) needs a Claude Team or Enterprise plan, and Boroon is on an individual plan. So any change to `GetAI-IP/factory-gates` runs from his laptop: a local Claude Code session, a cloud session attached to a laptop folder by Remote Control, or a cloud session that prepares a patch he applies (as in Session 9). The steps below are kept only in case a Team plan comes later (the docs cover GitHub Enterprise Server and say nothing about `*.ghe.com`).
  - **The steps** (from https://code.claude.com/docs/en/github-enterprise-server, read 3 November 2026; the page covers GitHub Enterprise Server and is silent on `*.ghe.com`). Needs the Owner or Primary Owner role in the Claude org (Team or Enterprise plan) and permission to create GitHub Apps on `getai.ghe.com`. (1) Create the empty private repo `GetAI-IP/factory-gates` (move step 2). (2) claude.ai, Organization settings, Git providers (https://claude.ai/admin-settings/source-control#github-enterprise), GitHub Enterprise section, Connect, "Set up automatically": display name up to 20 characters, hostname `getai.ghe.com`, leave the CA field empty. (3) Continue to GitHub Enterprise, review the pre-filled app, Create GitHub App. (4) Install the app on `factory-gates` only. (5) On claude.ai/code connect your own GitHub Enterprise account from the repository picker, then start a new session with the repo. If the guided redirect is blocked, use "Add manually" (needs app ID, client ID, client secret, webhook secret, private key; copy the webhook URL Claude generates into the app).
  - **Likely trip points, my inference, untested:** the GHE.com API is at `api.getai.ghe.com`, not `/api/v3` as on Server (see `lcp/apply_rulesets.py`), and the page does not say Claude handles that; the app manifest has no Workflows permission, so a push touching `.github/workflows/` (the first push of the split, the step 8 patch) is refused until Workflows read and write is added in the app's settings and approved; an enterprise IP allow list needs Anthropic's outbound IPs; the cloud environment may need `getai.ghe.com` and `api.getai.ghe.com` under Allowed domains.
- **Five orgs, one central gate (Boroon, 3 November 2026).** The enterprise on `getai.ghe.com` is `GetAI`. The central org `GetAI-IP` holds `factory-gates` and the held-out tests (`factory-holdout`). Four orgs will use the gate: `AI-Business-Solutions`, `AI-Managed-Services`, `Cloud-AI-Platforms`, `GetAI-Knowledge`. Org logins have no `_tqa7h098` suffix (checked for `GetAI-IP` by its URL, and for `AI-Business-Solutions` by the API on 30 November 2026, Session 69; assumed for the others). **But the OIDC `workflow_ref` claim does carry it** (`GetAI-IP_tqa7h098/oidc-probe/...`, spike 0.2), while `sub` and `job_workflow_ref` do not. Anything that matches on `workflow_ref` must allow for the suffix. The gate is a repo, a workflow file and rulesets, not a GitHub App; its only Apps are the three read-only token Apps (gate reader, holdout reader, team reader; made 24 November 2026, Session 45). **Design built for `AI-Business-Solutions` (Session 47, 24 November 2026, ADO 2531, Done):** `lcp-gate.yml` is a reusable workflow (gate PR 28, merged by Boroon on 24 November 2026, `release` at `f72128e`); `AI-Business-Solutions/ai-factory-gate-caller` exists, and its org's `factory-required-workflows` ruleset will point at it (2521); one `org.json` per org when a second org has a project. Until then `rulesets/org.json`, `templates/CODEOWNERS` and `templates/caller/` describe `AI-Business-Solutions`. **All four checks are settled:**
  - (a) an org ruleset can only require a workflow its own org can reach: **checked true** live, 24 November 2026 (HTTP 422, "Workflow source repository is not accessible by this organization"). Hence the callers.
  - (b) a private reusable workflow can be shared across the enterprise: **checked true** (access `enterprise`; and a caller in `AI-Business-Solutions` called one, 24 November 2026). Callers and project repos must be private.
  - (c) `job_workflow_ref` names the central workflow when a caller runs it: **checked true within one org** (spike 0.2, 4 November 2026) **and across orgs** (Session 47, run 40800501: `GetAI-IP/factory-gates/.github/workflows/oidc-claims-probe.yml@refs/heads/oidc-claims-probe` from a caller in `AI-Business-Solutions`). That run's `workflow_ref` had no enterprise suffix.
  - (d) the token Apps across orgs: **settled** in Session 45 (the two `GetAI-IP` readers need no install elsewhere; one team reader per project org).
  - Not chosen, possible later: one enterprise ruleset pointing straight at the gate instead of four callers (docs: "Ruleset workflows can be configured at the organization or enterprise level"); Boroon is an enterprise owner.
- **Until a second approver exists** (Boroon, 3 November 2026): `release-protection` in `GetAI-IP/factory-gates` has 0 required approvals, and `factory-gates` is excluded from the `GetAI-IP` org ruleset `protect-main`. Rule 17's "reviewed" is self-review meanwhile, so keep write access to Boroon alone. The second approvers are named (23 November 2026). **On hold (Boroon, 30 November 2026, Session 66): he will make 2520's changes only once the full factory is live and all the engineers are trained to use it. Until then 2520 counts as passed, so it no longer has to come before step 12 (2521).** **Later that day (Session 69): "no second approvals for now, as I am building alone".** That covers every setting that needs another person's approval, 2521's rulesets included. Do not apply it or propose it again before then. The changes, when he says so: set approvals to 1 and tick "Require approval of the most recent reviewable push" on `release-protection` and on `factory-manifestos`'s `main-protection` (and, as Session 66 proposed, on the caller repo's), and put `factory-gates` back under `protect-main`. That ruleset has no exclusion to remove: since 3 November it covers three named repos. **Since 30 November 2026, at Boroon's word ("Yes, move to Read"), the `GetAI-IP` team `ai-factory-platform-admins` has Read, not Write, on `factory-gates` and `factory-manifestos`. Give it Write back before making 2520's changes, or its members' approvals will not count.** Who else can write there is in ADO 2520. `self-test` is already a required status check (see the `self-test` bullet below). A ruleset update replaces the whole rules list, so keep that rule when making these changes.
- **For each new Dependabot pull request in `factory-gates`, the routine:** read the release notes for every major crossed, check the pin against the tag with `git ls-remote`, see `self-test` green on today's `release` (if its run is older than the last merge, `@dependabot rebase` first), then Boroon merges. Close none. If it changes a hashed file (the Copilot CLI lockfile, for example), say "regenerate the manifest first" (`CLAUDE.md`). **Open since 30 November:** gate PR 41 (codeql-action 4.39.5) and gate PR 42 (Copilot CLI 1.0.116; **regenerate the manifest first**). Both wait for 3106, as pins hold through the exit test (Session 72's entry).
- **The gate's three token Apps exist** (Session 45, 24 November 2026, ADO 2537, **Done**; runbook `docs/plans/token-apps/README.md`, IDs in ADO 2537). `ai-factory-gate-reader` (Contents read, `factory-gates` only) and `ai-factory-holdout-reader` (Contents read, `factory-holdout` only), both owned by `GetAI-IP`; `ai-factory-team-reader-abs` (organisation Members read), owned by and installed on `AI-Business-Solutions`, one per project org (Boroon's choice). `GetAI-IP/factory-holdout` exists, empty. Their keys and client IDs are in `AI-Business-Solutions` for selected repos; the gate reader's pair is also on `factory-gates`. **Done (Session 48, 24 November 2026):** `ai-factory-nwt` is selected on all six, by the API. **Rotate the three keys quarterly.** The gate reader's token is proven (gate PR 27, run 40782026); the other two, and a token minted from another org, are first used in 2539.
- **The follow-ups in `GetAI-IP/factory-gates` are done in PR 7** (Session 10), merged 4 November 2026: README step 9 and the move marked done, the `dependabot.yml` comment, and next slice 2, the self-test workflow.
- **`self-test` is a required status check** on `release-protection` since 30 November 2026 (Session 66, ADO 2529, **Done**), at Boroon's word ("Turn it on now"). This replaces his timing of 4 November 2026, and the hold he put on 2529 earlier on 30 November. The rule: the check `self-test`, source GitHub Actions (app ID 106 on `getai.ghe.com`, not github.com's 15368), with "require branches to be up to date" off. **Seen on gate PR 37** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/37, 30 November 2026, Session 68): GitHub reports `self-test` as required there, and it passed (run 42234351). The pull request was blocked while it ran and could be merged after. If it ever stops reporting, every gate merge is blocked, because there is no bypass; taking the rule out needs Boroon's word. It does not catch everything: a pull request can change its own tests, and two that pass separately can still break `release` together.
- **The allowed MCP client entry for `getai-fl1-exec` stays in `factory-lane-1`** (Boroon, 6 November 2026, Session 13): name `getai-fl1-exec`, unique name `new_getaifl1exec`, enabled. It grants nothing while the app has no credential. At Stage 3, either keep it or replace it with one added by code (a GET AI solution with the `getai` publisher, or `dataverse mcp allow`), and give lanes 2 and 3 theirs the same way. The list as it was before the spike is in `docs/plans/spike-0.3/README.md`, step B.
- **The lane's MCP cap is a call count in the driver** (Boroon, 13 November 2026, Session 22; plan 5.11, 5.14, 14.4). Dataverse MCP calls are billed 0.1 Copilot Credit each from the tenant's shared prepaid pool. "Draw from tenant" stays on, with no allocation per lane. The driver counts each session's MCP calls, stops at a cap per session held in the lane config, and retries a failed call up to three times; either stop is a PARK. Still to settle, in spike 0.14 (2461) and the Stage 3 driver spec: the cap's number (from the calls part 4 counts). **Tried in part 3** (Session 27, run 39749076): a stdio shim in front of the local proxy counts and retries (`docs/plans/spike-0.14/mcp_shim.py`); a retried create whose answer was lost **did write twice**, and one with its own row ID did not; the agent's own mistakes (bad query, missing table) came back the same four times, so retrying them only spends calls and would PARK the night on a typo. **Decided (Boroon, 20 November 2026), both as proposed in Session 27:** retry only where it is safe and can help (the table under part 3 in the spike README): no retry on a tool result with `isError`, which goes back to the agent with no PARK; retry no answer, proxy errors and throttling up to three times; retry writes only by row ID, with the shim adding a row ID to every create. And the PARK type `tool_failure` for a call that still fails (`budget` stays for the cap). **In the plan since 21 November 2026** (5.11, 5.14, Appendix D, 14.4; Session 28): the retry rule, `tool_failure`, both never-repeat choices, billing of every call that reaches Dataverse, and the starting cap of 50. **Since Session 28:** the shim follows the accepted rule (21 local checks); the bill confirms every call that reaches Dataverse is billed, tool errors included (20 rows of 0.1 for part 3); part 4's two tiny stories made 0 and 1 MCP calls; the proposed starting cap is 50 per session (spike README, proposal 4).
- **Sources are complete.** Boroon uploaded the whole research folder as a zip. Every file was checked by checksum against the repo, duplicates were skipped, and the rest were added. The other session ("Overnight AI software factory", id `session_019bVvHWrUECf7G5YiXU3fKW`) is no longer needed for sources and can be deleted.
- **Not read in full.** The files added from the zip were saved but not read in this session: the reports V1 and V2, the runtime and costs note, the eight GitHub and Azure notes, the five Power Platform notes and the one-pager. The five workshop slide images were saved but not viewed. The plan condenses most of them. Read one only when a task needs its detail.
- **Decisions still waiting on Boroon** (from `docs/analysis/tshirt-sizing.md`): approve the shortlist of skills to read in full before any are adopted (plan section 8.3); decide whether to write a GET AI router skill that routes by size. The sizes themselves are approved, and the ADO field `Custom.WorkSize` is decided (7 November 2026, Session 16).
- **Done: the second approvers are named and the three CODEOWNERS teams made** (Boroon, 23 November 2026; ADO 3026 Done; names in ADO 2520 and 2521, not here: public repo). So 2520, 2529 and 2521 no longer wait on a person; the Write that 2520 needed on `factory-manifestos` was given on 23 November 2026, and the team went to Read on both repos on 30 November, at Boroon's word, while 2520 is on hold. **2520 is on hold and counts as passed** (Boroon, 30 November 2026; see "Until a second approver exists" above).
- **Spike 0.20 is run** (Session 55, 26 November 2026, ADO 2738, **Done** on 26 November 2026 at Boroon's word; record `docs/plans/spike-0.20/README.md`). Every engine tried landed in one local collector, merged with the night runner's file, and `story_report.py` totals them per story. The desktop app drops `OTEL_RESOURCE_ATTRIBUTES`, so Claude Code's story comes from joining `session.id` to the transcript's branch. Telemetry reads 0.9% to 7.9% above `tools/session_usage.py` because it also counts side calls, so the tool is a floor. VS Code Copilot Chat's token spans were not seen. Left: Application Insights (Azure access, as 3060), managed settings always on (Boroon's admin rights), seven proposed plan edits for Boroon.
- **The gate's Copilot steps, from spike 0.6** (Session 55). **Fixed in gate PR 40, merged by Boroon on 30 November 2026** (Session 72, exit test item 3 above), except `shell`, which waits for `lcp-verify`. What was wrong:
  - `verify-in-test` and `danger` set only `COPILOT_OTEL_ENABLED=true`, which sends to `localhost:4318` and loses every span with exit 0;
  - plan C.2's `lcp-evaluator` has no `shell` in `tools:`, so it could not run `lcp-verify`;
  - neither step passes `--disable-builtin-mcps` or `--model`;
  - `setup-node` with `lts/*` failed on a GHE.com runner on github.com's rate limit, and `22.x` did not.

  Details in `docs/plans/spike-0.6/README.md`, "For the gate".
- **Keep pinned kits current (A1, Boroon, 7 November 2026, Session 17).** Spec Kit moved three releases in five days. Proposed shape in `docs/plans/stage-1-day-gate-plan.md`: a pin register, Dependabot where the ecosystem allows, and a monthly manual pass at the component register review (plan 8.2). **The first pass is ADO 2740, Done** (Session 56, 26 November 2026; read back on the laptop by Session 57): every kit's row in `docs/component-register.md`, no pin moved. **The pin round is ADO 3106** (Wed 2 to Thu 3 Dec, at Boroon's word), after the exit test. The monthly pass stays a checkpoint with the register review.
- **Done: the scratch of spikes 0.14, 0.18 and 0.19 is deleted** (21 November 2026, at Boroon's word, Session 28). In `factory-lane-1`, as the lane identity by the Web API (`tools.yml` modes `scratch-list` and `scratch-delete`): both cloud flows, the role, the environment variable and its value, the connection reference, the App Spec app with its site map, settings and icon, both `fspk_` tables, the solution `FactorySpike` and the publisher `factoryspike`. The icon's delete timed out twice (HTTP 503, SQL timeout) and went through on a third try under Boroon's own sign-in. A last read-only listing found nothing left. Then the repo `GetAI-IP/export-probe` and the federated credential `export-probe-fl1-exec` were deleted. **Kept for Stage 3:** `getai-fl1-exec` (no credentials now), its application user, `factory-lane-1` and the allowed MCP client `new_getaifl1exec`. Every probe and workflow has a copy in `docs/plans/spike-0.14/`, `spike-0.18/` and `spike-0.19/`. Details: the spike 0.14 README, "Scratch".
- **A table or column outside the lane solution stops the lane** (Boroon, 10 November 2026; plan 5.4 step 4). Metadata keeps no maker, so the reset never deletes one that the bootstrap list does not hold: the lane goes Offline, an ADO bug names it, and a person checks by day. **ADO 2843** builds that check (the bug, a runbook, one trial in `factory-lane-1`). It sits under 2575 "Execution workflow and driver" (Stage 3), after 2577 (`reset_environment.py`); not dated, like the rest of Stage 3.
- **Two things for `reset_environment.py` to learn** (Session 20, not built). It cannot find forms or canvas apps by maker (no `createdby` on their tables), and it must allow the lane manifest's own environment variable values, or step 4 deletes what step 3 set. Both are in the 0.19 record.
- **Keep spike runs in one session.** In Session 19 a "btw" side chat on the laptop started its own setup run in `GetAI-IP/export-probe` (run 37180986) while the main session was running the probe. It queued behind the probe and changed nothing (setup only makes what is missing), but two sessions driving one scratch repo and lane can step on each other. Session 20 kept every run in one session; 0.19's workflow shares 0.18's concurrency group, so runs queue.
- **The two copies of the glossary and ADR formats now sit in two repos** (found in Session 18; the move came on 26 November 2026, not 4 December). The skill stays here (`.claude/skills/getai-domain-modeling/`) and the templates are in `GetAI-IP/factory-manifestos`. **Settled (Boroon, 26 November 2026, Session 57):** copies across two repos stay the same by two linked pull requests, one in each repo, merged the same day. The same rule covers the gate's two copies (`check_spec.py`, the scenario schema).
- The Pocock v1.3 transcript ends mid-sentence at 14:28. The zip copy is the same, so the source itself is cut off.
- **Credit funding: accepted (Boroon, 2 November 2026).** Builds for customers can be made on credits. Settled.
- **Spike 0.1's exit test is met at Boroon's word** (Session 80, 7 December 2026, ADO 2427). The enterprise on `getai.ghe.com` is billed through an Azure subscription with SPD credits (its ID in ADO 2427), and GitHub's charges draw on the credits (Boroon knows it for a fact; no invoice was read). GET AI has SPD credits on other subscriptions too, about AUD 55,000 for the year; once they run out, it pays cash. Record: `docs/plans/spike-0.1/README.md`. **2427 is Done** (7 December 2026, at his word), with tasks 2429 to 2431 closed as not needed.

## Log

## DK7 session, 2026-12-17, branch `claude/dk7-4438-record-story-usage` (`tools/record_story_usage.py` writes the line and the totals to a story, as the engineer; run live on a scratch story; 4438 Done)

App title "84. Day-Kit - Build - record_story_usage on a story (DK7)". ADO 4438 (DK7, Epic 4431), three working days before its Tue 22 Dec date. In its own worktree, from `origin/main` at `e26eb0f` (the branch's link to `origin/main` removed by Boroon, so a bare push cannot reach `main`). Nothing changed outside this repo except ADO 4438 and the scratch story 4507. Every ADO write was shown to Boroon first and run at his word.

Done:
- **Acceptance criteria agreed** (nine, Boroon, 17 December 2026) and put in 4438's Acceptance Criteria field, with New to Building, in one patch with a `/rev` test.
- **Built `tools/record_story_usage.py`.** It runs `tools/usage_line.py --json` for a session and makes one JSON Patch to the story: format 1's line at the end of the Description (the old text kept byte for byte), and, on Factory Builds User Story, Bug and Task, AI Tokens and Agent Minutes set to the story's totals (each session once, by its last line; on other types the line only, with a note). The first operation tests `/rev`. It runs as the engineer: `az rest --resource <Azure DevOps>` with their own `az login`, no PAT, no app identity, no token in the script. It refuses a session already in the body unless `--again`, refuses `--shared` and Markdown bodies, and leaves the fields alone past ADO's integer limit (2,147,483,647) for AI Tokens. `--dry-run` writes nothing. The write is one function, `record_usage`, for DK9. Standard library plus `az`.
- **Tests:** `tools/tests/test_record_story_usage.py`, 33 tests, with fixtures in `tools/tests/fixtures/record_story_usage/` (work items in the `<div>`, `<br>`, `<p>` and plain shapes real bodies use, made-up IDs) and DK6's session fixtures through the real `usage_line.py`; the `az` layer with `subprocess.run` replaced. With DK6's 23, 56 pass on Python 3.9.6 and 3.15.0. No live ADO.
- **Live on scratch User Story 4507** (tags `day-kit`, `scratch`, made by Boroon), as Boroon, each step read back: a dry run wrote nothing; the first line (rev 1 to 2; AI Tokens 7,337,115, Agent Minutes 21); a second run refused, nothing sent; a patch tested at a stale rev refused by ADO and reported by the tool as a conflict (4507 stayed at rev 2); an `--again` line (rev 2 to 3; totals moved to the last line, 7,834,994 and 23, not both lines added); then Removed with a `/rev` test (rev 4).
- **`formats.md`:** format 1's rule for a session that goes on after its line was written (a new line covering the whole session so far, only with `--again`, may add sessions, never drop one), totals by each session's last line, and the shared rule's note. **New `docs/plans/day-kit/record-story-usage.md`.** **`CLAUDE.md`:** end-of-session step 3 now runs `record_story_usage`, and a map row for it.
- **ADO 4438:** criteria; New to Building and then to Done, each with a `/rev` test; a comment with each criterion's evidence and the scratch's ID; this session's line written by the tool itself after Done (its first real use).
- `docs/plans/schedule.md`: DK7's row Done Thu 17 Dec, and a Changes entry. No dates move.

Decisions (Boroon, 17 December 2026): the nine criteria; format 1's rule for a session that goes on after its line was written; shared sessions stay out of DK7; the scratch story (made by Boroon).

Files changed: `tools/record_story_usage.py` (new), `tools/tests/test_record_story_usage.py` (new), `tools/tests/fixtures/record_story_usage/` (new), `docs/plans/day-kit/record-story-usage.md` (new), `docs/plans/day-kit/formats.md`, `docs/plans/schedule.md`, `CLAUDE.md`, `docs/progress.md`.

Open items:
- Found along the way, none blocks DK7: which story counts a shared session is still open (format 1 says the one named first in the transcript's file name, which a body does not show), so the tool refuses `--shared`; AI Credits (`Custom.AiCredits`) is not written; AI Tokens is a 32-bit ADO Integer, so a long story could pass 2,147,483,647 (Appendix D may want a Decimal); the day kit stories before DK7 (4432 to 4437) have lines but empty AI Tokens and Agent Minutes, and the tool has no totals-only mode to fill them; ADO adds a space before `</div>` when it stores a line (harmless, the tool reads past it); Markdown bodies are refused; the tool is untested on Windows; `started` and `done` are typed by the engineer, as ActivatedDate can be Queued's day, not Building's.

Next steps: DK8 (4439, Wed 23 Dec) builds plugin v0 from the note on 4439. DK12 moves `record_story_usage` with `usage_line.py` into the vault's `delivery-wrap-up`; DK9 may call `record_usage` as an MCP tool.

Time and tokens, measured at 17:39 UTC+11 and written to the end of 4438's body by `record_story_usage` itself (rev 4 to 5; AI Tokens 10,679,737, Agent Minutes 35): `Time and tokens | 2026-12-17 | claude-code | session bc0a39c8 | model claude-opus-5-5 (manual) | active 0 h 35 min | output 78,909 | processed 10,679,737 | cache reads 10,271,124 | AI credits none | source transcript | started 2026-12-17 | done 2026-12-17`

## DK6 session, 2026-12-17, branch `claude/dk6-4437-copilot-usage` (Copilot's token counts found; `tools/usage_line.py` prints format 1 for every engine on the laptop; 4437 Done)

App title "83. Day-Kit - Build - DK6 Copilot app token counts and the usage script". ADO 4437 (DK6, Epic 4431), two working days before its Mon 21 Dec date. In its own worktree, from `origin/main` at `97427f6`. Nothing changed outside this repo except ADO 4437. Boroon ran the Copilot app test and read its panel himself (no computer use, at his word).

Done:
- **Looked first, read only.** One Copilot CLI test session (`af7d6b79`, run headless from a scratch folder, one prompt, 0.20 credits) and one Copilot app test session (`b57bd80f`, run by Boroon: one prompt on Auto, then the same prompt on Claude Opus 5.5 picked by hand, 30.65 credits). Neither held client data. Also read every older session in the store, counts only.
- **Found:** Copilot CLI and the app write a `session.usage_record` per model call in `events.jsonl`: the model, `isAuto`, input, output, cache reads and writes, reasoning, nano-credits. These are live, and they add up exactly to the end-of-session totals. Copilot's input count already holds the cache. The CLI 1.0.116 dropped `isAuto`; its model-change events still say `auto` or a model's name. VS Code keeps only end-of-session totals. The app closes an idle session after 10 minutes. The app's `data.db` is not read: it lumps cache reads and writes, and holds a GitHub token. Everything is in `docs/plans/day-kit/usage-script.md`.
- **Built `tools/usage_line.py`** on Boroon's go-ahead, with his change that the model says how it was chosen: `(auto)`, `(manual)`, `(auto and manual)` or `(unknown)`. It covers Copilot CLI, the Copilot app, VS Code and Claude Code. It is one file, standard library only, and reads only counts, times and model names. `--json` is for DK7. Claude Code's numbers equal `session_usage.py`'s, session by session.
- **Tests:** `tools/tests/test_usage_line.py`, 23 tests, pass on Python 3.9.6 and 3.15.0. The fixtures are the two test sessions, spike 0.17's VS Code session and spike 0.20's `claude -p` session, stripped by `tools/tests/strip_session.py` to an allowed list of fields, plus one made-up empty folder. Each fixture gives the same line as its unstripped files.
- **Checked by hand:** the CLI line (output 29, processed 37,127, cache reads 19,456, 0.20 credits, `(auto)`) and the app line (output 103, processed 185,362, cache reads 92,533, 30.65 credits, `(manual)`, 6 active minutes) against the files and against each tool's own summary.
- **`formats.md`:** format 1 gains the model marker, credits to two decimals, `+` between added session IDs, and Copilot's processed rule. Lines written before keep their form. **`CLAUDE.md`:** end-of-session step 3 now runs `tools/usage_line.py`, and a map row for it.
- **ADO 4437:** acceptance criteria set; New to Building and then to Done, each with a `/rev` test; a findings comment; this session's line at the end of its body.
- `docs/plans/schedule.md`: DK6's row Done Thu 17 Dec, and a Changes entry. No dates move.

Decisions (Boroon, 17 December 2026): the script's model field says how the model was chosen, Auto or by hand; the proposal as made (one script for every engine, Claude Code included; it lives here until DK12 moves it into the vault's `delivery-wrap-up`).

Files changed: `tools/usage_line.py`, `tools/tests/` (new: the test, the stripper, fixtures), `docs/plans/day-kit/usage-script.md` (new), `docs/plans/day-kit/formats.md`, `docs/plans/schedule.md`, `CLAUDE.md`, `docs/progress.md`.

Open items:
- Found along the way, none blocks DK7: VS Code's Copilot Chat sessions have counts only once closed, and older VS Code sessions have none; Copilot subagents and forks were not seen, so their handling is untested; `~/.copilot/data.db` holds a GitHub token in plain columns (the script never opens it); the CLI 1.0.116 dropped `isAuto` from its usage records; `--latest` can pick another session running at the same time, so name the session; the script is untested on Windows; `session_usage.py` and `usage_line.py` keep the first copy of a Claude Code response, so a live session read twice a second apart can differ by a few hundred tokens; Boroon can now delete the two Copilot test sessions.

Next steps: DK7 (4438, Tue 22 Dec) builds `record_story_usage` on `tools/usage_line.py --json`.

Time and tokens, for this session and its two side chats, measured at 14:57 UTC+11 and also at the end of 4437's body: `Time and tokens | 2026-12-17 | claude-code | session 9b66d639+88652e81+ba32c216 | model claude-opus-5-5 (manual) | active 0 h 44 min | output 107,936 | processed 19,848,857 | cache reads 18,793,930 | AI credits none | source transcript | started 2026-12-17 | done 2026-12-17`

## DK5 session, 2026-12-16 to 12-17, branch `claude/dk5-4436-vault-plugin-source` (the vault is the plugin source; Boroon's five choices and the criteria agreed; 4436 Done)

App title "82. Day-Kit - Decide - DK5 vault as the plugin source". ADO 4436 (DK5, Epic 4431), a day before its Fri 18 Dec date. In its own worktree, from `origin/main` at `26a2004`. Read only on `getai.ghe.com`, except one ruleset made at Boroon's word. Logins, IDs and full hashes are in comments on 4436, 4439 and 4443, not here.

Done:
- **Read the vault, read only** (`gh api`, and its tarball by the API: `git clone` from this session's shell could not resolve `getai.ghe.com`). Head `25ecbb7` (15 December), 15 commits and 42 files after our copy at `19877b8`: a new `practice/` folder (the 50 low-code standards with rule IDs, and 9 patterns, among them Power Platform solution source control), a start-here guide with infographics, a personal skills guide and template, and all four skills edited. The skills sit in `.github/skills/` and link by relative path to `docs/`, `practice/` and `templates/`, so a plugin carries the whole repo. No tags or releases. All four pilot members read it, through AI-Business-Solutions' base Read; its author is the only direct collaborator. No ruleset before 17 December. No secrets, emails, IDs or client names (the synthetic "Northstar" only).
- **Read GitHub's plugin docs.** A marketplace is `.github/plugin/marketplace.json`; a plugin's `source` can be another repo pinned by a full commit `sha`. The new plugin format fixes skills at `skills/`; the legacy one can name the folder. Not documented: GHE.com hosts, a source in another private repo, whether files outside the skills folder reach the install folder, how `update` spots a new version. VS Code and the Copilot app have their own formats.
- **The vault's `main-protection` ruleset**, Boroon's own command, run at his word on 17 December: active on `main`, no bypass, no deletion, no force push, pull request with 0 approvals. Read back; the same as `GetAI-IP/delivery-kit`'s except that delivery-kit dismisses stale reviews (no effect at 0 approvals).
- **ADO:** 4436's criteria in its Acceptance Criteria field and New to Building with a `/rev` test; comments on 4436 (the ruleset; the vault's state, the docs and the five choices); notes on 4439 (what v0 is and what DK8 tests) and 4443 (what DK12 is); this session's time and tokens line at the end of 4436's body. Criteria 1, 2 and 4 are met.
- **The message to the vault's author**, drafted for Boroon to send (a short version, at his ask). Not sent by Claude.
- `docs/plans/schedule.md`: DK5's row and a Changes entry. `CLAUDE.md`: the vault's row (its head, and that it is the plugin source).

Decisions (Boroon, 17 December 2026; the full text is on 4436):
- **(a) Files:** the plugin is built from the vault itself; `delivery-kit`'s marketplace points at it at a pinned commit, nothing copied. At most one small `plugin.json` in the vault, or none if the marketplace entry can name `.github/skills/`. Fallback if GHE.com cannot install from another repo: a copy at a pinned commit in `delivery-kit`, told to the author first.
- **(b) Pin:** the full commit SHA; a vault tag and the plugin's `version` are labels, `version` bumped each release. The author tags; Boroon moves the pin by pull request in `delivery-kit`.
- **(c) Review:** skill changes by pull request in the vault, merged by the author; a release reaches users only when Boroon merges the pin pull request after reading the full diff. No second-approval setting.
- **(d) v0 and DK12:** v0 (DK8) is the four skills as they are at `25ecbb7`, to prove the install as a pilot member in Copilot CLI. DK12 adds the usage step (format 1), transcript names (format 2), the delivery MCP's config and the wording about loading by path, by the author's pull requests, at a new pin.
- **(e) Kept out:** nothing to strip today; each pin pull request checks the diff for client names, people's names, IDs, secrets and links to client systems.
- The four acceptance criteria as proposed, with criterion 4 noting the ruleset already made.

Files changed: `docs/progress.md`, `docs/plans/schedule.md`, `CLAUDE.md`.

Open items:
- Found along the way, none blocks DK5: the 50 low-code standards now sit in two places, the vault's `practice/standards/` and `factory-manifestos`' `practices/lcp/coding-standards.md`, and which one is the source is to settle with the vault's author (noted on 4443); this repo's copy of the vault (`docs/sources/delivery-vault/`, at `19877b8`) is now two releases behind; and `git clone` over HTTPS from the session's shell could not resolve `getai.ghe.com` while `gh api` worked, so the tarball endpoint was the read-only way to read the files.

Next steps: Boroon sends the message. When the vault's author agrees, record it on 4436 with the date (criterion 3), move 4436 Building to Done with a `/rev` test, and add a closing time and tokens line. DK6 (4437) on Mon 21 Dec. DK8 (4439, Wed 23 Dec) does not wait on criterion 3.

Time and tokens: measured 17 December 2026 at 10:15 UTC+11, also in 4436's body: `Time and tokens | 2026-12-17 | claude-code | session 57518f91 | model claude-opus-5-5 | active 0 h 20 min | output 55,294 | processed 9,847,988 | cache reads 9,197,422 | AI credits none | source transcript | started 2026-12-17 | done open`

Continued the same morning:
- **Criterion 3 met: the vault's author agreed to the message in Teams** (17 December, as Boroon reports). Boroon sent it the same morning. The comment on 4436 says so (edited at his word: it first said "marked agreed at Boroon's word, no written reply yet"), and says where any later change goes (4436, and 4439 or 4443).
- **4436 Building to Done** with a `/rev` test, and read back. A closing time and tokens line under the first in its body (below).
- `docs/plans/schedule.md`: DK5's row marked Done Thu 17 Dec, and a Changes entry. ADO dates not moved.
- Next steps now: DK6 (4437) on Mon 21 Dec; DK8 (4439) on Wed 23 Dec builds v0 from the note on 4439.

Time and tokens, for the whole session, measured at 10:20 UTC+11 and added under the first in 4436's body: `Time and tokens | 2026-12-17 | claude-code | session 57518f91 | model claude-opus-5-5 | active 0 h 25 min | output 60,943 | processed 11,741,319 | cache reads 11,073,235 | AI credits none | source transcript | started 2026-12-17 | done 2026-12-17`. Both lines are this one session, so a total counts only the last.

## DK4 session, 2026-12-16, branch `claude/dk4-4435-delivery-repos` (the pilot's Entra group reaches `getai.ghe.com`; a linked team reads both day kit repos; 4435 Done)

App title "81. Day-Kit - Build - DK4 delivery repos and Entra group access". ADO 4435 (DK4, Epic 4431), a day before its Thu 17 Dec date. In its own worktree, from `origin/main` at `8a60aba`. Every change by `az` and `gh` as Boroon, shown first and made at his word, then read back. IDs, names and command results are in a comment on 4435, not here.

Done:
- **Read first, read only.** Both repos were private, `main` as default (each holds only the README of its "Initial commit"; the API's size of 0 first read as empty), with no teams, no direct or outside collaborators, no invitations and no rulesets. GetAI-IP could link only its two existing Entra groups: the pilot's group `g-delivery-kit-users` was not assigned to the enterprise's provisioning app in Entra ("GitHub Enterprise Managed User (OIDC)"), so it had never reached GHE. GitHub's docs say a group must be assigned to that app before a team can link to it. GetAI-IP's base permission is Read, and all four pilot members were already org members.
- **Acceptance criteria agreed by Boroon and put on 4435** (its Acceptance Criteria field), and 4435 moved New to Building with a `/rev` test.
- **Entra:** `g-delivery-kit-users` assigned to the provisioning app with the User role (Boroon is Cloud Application Administrator). The next cycle, about six minutes later, created the group in GHE.
- **GHE:** team `delivery-kit-users` made in GetAI-IP (visible), the creator taken out (GitHub adds the person who makes a team, and a linked team cannot have members added by hand), the team linked to the group, and Read on `delivery-kit` and `delivery-setup`.
- **Read back, all seven criteria met:** both repos private with `main` as default, and `delivery-setup`'s ID unchanged, so DK2's federated credential still matches; the group listed in GetAI-IP; the team's members exactly the group's; Read on both repos; no direct, outside, invited or other-team access; the only writers are GetAI-IP's three org owners; base Read recorded. GitHub reports an org owner's team role as "maintainer", so Boroon shows as one, though he came in with the group sync. The sync logged two "add member" events for people already in the org through an enterprise team; the org's member count did not change.
- **ADO 4435:** a comment with every ID, name, command and result; moved Building to Done with a `/rev` test; this session's time and tokens line (format 1) at the end of its body.
- `docs/plans/schedule.md`: DK4's row marked Done Wed 16 Dec, and a Changes entry. ADO dates not moved.

Decisions (Boroon, 16 December 2026):
- The pilot's group reaches GHE by assigning it to the enterprise's provisioning app, by `az`, accepting that GitHub does not document what happens when a person holds two roles (below).
- **Read on both repos; only the org owners write.** DK11 looks again if `setup_engagement` must run the set-up workflow as the person, which needs Write.
- **GetAI-IP's base Read stays.** So every GetAI-IP member, not just the pilot, reads both repos; the pilot's "access by an Entra group" holds for the team's grant, not for reading.

Files changed: `docs/progress.md`, `docs/plans/schedule.md`.

Open items:
- Found along the way, none blocks DK4: Entra now sends Boroon two roles to GHE, Enterprise Owner (an existing group) and User (the pilot group), and neither GitHub nor Microsoft documents which one wins; his `gh` token has no `read:enterprise` scope, so it was not read back, and he checks in the enterprise settings that he is still an Enterprise Owner (the undo, deleting the new assignment, also takes the pilot group out of GHE); `delivery-setup`'s `main` has no ruleset, so any org owner can push to it and run the set-up app, which DK11 should settle before the workflow lands; GetAI-IP's base Read also lets every member read the org's other private and internal repos, the factory's gate, manifestos, held-out and control repos among them.

Next steps: DK5 (4436) on Fri 18 Dec; DK8 (4439) can now test the marketplace install as a pilot member, who reads `delivery-kit` through the team.

Continued the same evening, at Boroon's word ("Do both"), on two of the open items above:
- **`main-protection` on both day kit repos**, copied from `GetAI-IP/factory-control`'s: `main` only, active, no bypass, no deletion, no force push, pull request with 0 approvals. Read back: each equals factory-control's, and `main` lists the three rules. So no org owner can now push straight to `main` and run the set-up app. Recorded on 4435 (with the ruleset IDs), with a correction to the first comment's "empty".
- **New undated story 4499** under Epic 4493: lower GetAI-IP's base repository permission from Read to None, after checking who relies on it. Its "done when" is proposed, not agreed. `schedule.md`: on the undated list, and a Changes entry.
- Open item left: Boroon's Enterprise Owner check (above). This continuation is in a second time and tokens line on 4435 (below); the first line is never edited.

Time and tokens: measured 16 December 2026 at 22:16 UTC+11, also in 4435's body: `Time and tokens | 2026-12-16 | claude-code | session 8f6b7e95 | model claude-opus-5-5 | active 0 h 25 min | output 49,815 | processed 7,822,886 | cache reads 7,527,764 | AI credits none | source transcript | started 2026-12-16 | done 2026-12-16`. Measured again at 22:33 UTC+11, at Boroon's word, for the whole session (the follow-ups included), and added under the first in 4435's body: `Time and tokens | 2026-12-16 | claude-code | session 8f6b7e95 | model claude-opus-5-5 | active 0 h 42 min | output 81,577 | processed 17,613,142 | cache reads 17,150,899 | AI credits none | source transcript | started 2026-12-16 | done 2026-12-16`. Both lines are this one session, so a total counts only the last.

## DK3 session, 2026-12-16, branch `claude/festive-liskov-cdf3a0` (three read-only checks for the day kit; 4434 Done)

Started from the day kit coordinator session, a day before DK3's Thu 17 Dec date. In its own worktree, from `origin/main` at `6bc6e69`. The checks were read-only. The changes on `getai.ghe.com` and in "Factory Builds" came later the same evening, from two side chats at Boroon's word (check 1 and the end of this entry).

Done:
- **ADO 4434** moved New to Building to Done, each with a `/rev` test, and read back. The three verdicts, their evidence and the portal steps are in a comment on 4434 (IDs and names stay there).
- **Check 1, the enterprise MCP policy: ready, after a portal read and one change by Boroon the same evening.** Enterprise: "MCP servers in Copilot" is "Let orgs decide", the MCP registry URL is empty, registry access is "Allow all", and no configuration source is set (so no MCP allowlist). GetAI-IP had MCP on; AI-Business-Solutions, which holds all 3 seats, had it off, and **Boroon turned it on (16 December 2026)**. Recorded in a second comment on 4434. Seats: the delivery team's Copilot Business seats come directly from the enterprise, not an org, so the org seat API shows none. Such users are not covered by "Let organizations decide"; the enterprise setting "Policies for enterprise-assigned users" is "Enabled everywhere" (read by Boroon), so MCP is on for them too (a third comment on 4434). Before that read: The day kit's delivery MCP (DK9) is a local server run as the engineer, so "MCP servers in Copilot" must be on and the registry setting must allow it. GitHub has no REST endpoint for the MCP policy, the registry URL or "Registry only"; they are read in the portal only (enterprise "AI controls", "MCP"). Every org's Copilot feature default is `enabled`, so the policy is probably on, but the enterprise can override it. Boroon's `gh` token has no enterprise scope, so the enterprise's managed-settings source was not read. No org's `.github-private` holds a `copilot/managed-settings.json`. Only one org has Copilot seats (3), and Boroon has none.
- **Check 2, team default plugins: ready.** The feature is GA for Copilot Business, and its REST route exists on `getai.ghe.com`. All nine org teams answer 404 to Boroon as org owner, which means no team sets default plugins. Code search finds no repository plugin defaults. Plan 8.3 point 7 holds, and DK8 needs no change: the pilot installs plugin v0 itself from a private marketplace repo. Whether `copilot plugin marketplace add OWNER/REPO` finds `getai.ghe.com` is not in GitHub's docs, so DK8 should try the full Git URL.
- **Check 3, the Appendix D fields: ready in Factory Builds, missing on every engagement process.** All 12 usage and costing fields exist in the org and on "Factory Builds" User Story. They are not on its Bug or Task, and not on any type in "Agile build v1" (19 projects), "GET AI Delivery" or "getai Agile". So on engagement stories DK7's `record_story_usage` can write format 1's line to the body only, not AI Tokens or Agent Minutes. Settled the same evening (below): Bug and Task now carry the fields, and every engagement moves to "Factory Builds"; until a project moves, the body line is all DK7 can write there.
- `docs/plans/schedule.md`: DK3's row marked brought forward and Done Wed 16 Dec, and a Changes entry. ADO dates not moved.

Decisions: none.

Files changed: `docs/progress.md`, `docs/plans/schedule.md`; then `CLAUDE.md` and `docs/sources/plan-v3.1.md` (below).

Open items:
- For Boroon, from DK3, none done here:
  - The 14 December Changes entry in `schedule.md` still says the day-kit repos wait for DK3; DK4 follows DK2 since 16 December.

Next steps: DK4 (4435); DK8 tests the marketplace URL on `getai.ghe.com`.

Continued in a side chat the same evening, at Boroon's word (16 December 2026):
- **"Factory Builds" changed by code:** Task is now an inherited type, and Bug and Task carry all 12 usage and cost fields in a "Factory usage" group. "Cost List USD" and "Cost Cash USD" are hidden on the User Story, Bug and Task forms (still written by the ledger, read by reports). Read back. "Agile build v1" not touched.
- **Decision: one ADO process for every engagement.** People and night agents build in the same engagement, and a project has only one process, so every engagement project moves to "Factory Builds" over time: new ones start on it, existing ones move one at a time, and "Agile build v1" retires as its projects finish. An engagement's leads join the guard group only if they must move a night state. DK11 (4442) builds it; recorded on 4442 and 4434. Edited into `CLAUDE.md` and the plan (5.1's table, 6.4, Appendix D, a 14.4 row).
- Open: moving an existing project needs its states and types checked first; DK11 to plan the order.

Time and tokens: measured 16 December 2026 at 21:00 UTC+11, and added to 4434's body in format 1: active time 0 h 24 min; 58,575 output; 15,296,109 processed, of which 14,278,828 were cache reads.

## DK2 session, 2026-12-16, branch `claude/dk2-4433-app-registrations` (both day kit apps registered, consented and read back; 4433 Done)

App title "79. Stage 2 - Build - DK2 set-up and MCP app registrations". ADO 4433 (DK2, Epic 4431), on its date. In its own worktree, from `origin/main` at `e7e0905`. Every change by `az` and Graph as Boroon (Cloud Application Administrator), shown first and made at his word, then read back. IDs are in 4433, not here.

Done:
- **`getai-delivery-setup`** (made by Service Desk's admin account today, three owners, Service Desk's among them): it now requests exactly Graph `Team.Create`, `Channel.Create`, `Sites.Selected` and `Sites.Create.All`, all application, the CEO's approved list. `User.Read` (delegated, the portal's default) removed: the app never signs a person in. No secret, no certificate. Not consented.
- **`getai-delivery-mcp`** (made by Service Desk's admin account today with no owners): owners added, Boroon and Service Desk's admin account. A public client with the redirect `http://localhost` (desktop sign-in through the browser); device code left off. Graph delegated `openid` and `profile` only; `User.Read` removed; no application permissions.
- **The federated credential is not there yet** (checked at the end). Its subject, `repo:GetAI-IP@801576/delivery-setup@5625431:environment:engagement-setup`, matches the repo's OIDC settings on `getai.ghe.com` (immutable subject, default template); the environment `engagement-setup` is limited to `main`.
- **The admin consent request is drafted** for Boroon to send to a Privileged Role Administrator or Global Administrator: each of the four permissions and why, and that `Channel.Create` can add a channel to any Team. Cloud Application and Application Administrators cannot consent to Graph application permissions (Microsoft Learn, "Grant tenant-wide admin consent").
- **ADO:** 4433 New to Building, with a note (IDs, state, what is outstanding) and this session's time and tokens line; a note on 4442 (DK11).
- **Consent granted and read back, later the same day.** Boroon sent the request; an admin in Service Desk granted it. Read back from Graph as Boroon, read only: the set-up app's service principal holds exactly the four app role assignments (`Team.Create`, `Channel.Create`, `Sites.Selected`, `Sites.Create.All`), with no delegated grant, secret or certificate; the federated credential `delivery-engagement-setup` is there, with issuer `https://token.actions.getai.ghe.com`, the subject above and audience `api://AzureADTokenExchange`. The MCP app has admin consent for all users for `openid` and `profile`, two owners, access tokens version 2, and user assignment required, assigned to the pilot's Entra group. Service Desk also made a group of its own for ownership and reviews. The audit log shows who granted each consent and when.
- **ADO:** a read-back note on 4433 (every ID), and 4433 Building to Done, with a closing time and tokens line under the first.
- `docs/plans/schedule.md`: DK2's row marked Done. No dates moved.

Decisions (Boroon, 16 December 2026):
- The four changes above, as proposed.
- **The set-up app's rights outside Entra are DK11's (4442), not DK2's:** ADO "Create new projects" for its service principal, and the Dataverse application user with a custom role. Neither is an Entra permission, the role needs the CRM's table and column names, and granting them now would give rights weeks before use. 4442's note also asks DK11 to test making the channel in the `POST /teams` call, so `Channel.Create` can be dropped.

Files changed: `docs/progress.md`, `docs/plans/schedule.md`.

Open items:
- Found along the way, none blocks DK2: user consent is off in the tenant, so each delegated permission the MCP app adds later (DK7 or DK9, once its downstream scopes are known) needs admin consent too (`openid` and `profile` have it); Service Desk's admin account is assigned directly to both apps' service principals as well as the group, so it can sign in to the MCP app outside the pilot group (tidy up in DK9); 4433's body has two time and tokens lines for this one session (`done open`, then `done 2026-12-16`, as lines are never edited), so a total over a story's lines would count this session twice (DK6 or DK7 should count a session once, by its last line); the MCP app still exposes `api://<its app ID>` with the scope `access_as_user`, added by Service Desk for the hosted design, which grants nothing by itself (DK9 removes it if the local server does not use it); `GetAI-IP/delivery-setup` already exists (made 16 December 2026, with its environment), so DK4 (4435) checks it and adds the Entra group rather than making it.

Next steps: none for DK2. DK3 (4434) runs in its own session; DK4 (4435) follows DK2.

Time and tokens: measured 16 December 2026 at 17:23 UTC+11, for the whole session, also in 4433's body: `Time and tokens | 2026-12-16 | claude-code | session 7bc0c741 | model claude-opus-5-5 | active 0 h 19 min | output 42,765 | processed 6,485,248 | cache reads 6,219,485 | AI credits none | source transcript | started 2026-12-16 | done open`. Measured again at 21:00 UTC+11, when 4433 moved to Done, and added under the first in 4433's body: `Time and tokens | 2026-12-16 | claude-code | session 7bc0c741 | model claude-opus-5-5 | active 0 h 29 min | output 62,423 | processed 11,034,573 | cache reads 10,581,127 | AI credits none | source transcript | started 2026-12-16 | done 2026-12-16`

## DK1 side session, continued, 2026-12-16, branch `claude/dk1-4432-folder-numbers` (the folder set renumbered; 4432 stays Done)

The DK1 session went on after pull request 128 merged (`main` at `e7e0905`). A new branch from `main`, as 128 had merged.

Done:
- Pull request 128's conflicts with pull request 127 (the pilot scope) fixed by merging `main` into the DK1 branch; Boroon merged 128.
- **The folder set changed to Boroon's numbered layout** in `docs/plans/day-kit/formats.md` (format 3, and format 2's pointer to the folder), `CLAUDE.md`'s map row, and ADO 4432's body (rev 4, `/rev` test; still Done).

Decisions (Boroon, 16 December 2026):
- **Nine folders, named exactly:** `00. Project Management`, `01. Meetings`, `02. Discovery`, `03. Design`, `04. Requirements`, `05. Build and Test`, `06. Client Deliverables`, `07. Go-Live and Handover`, `08. Session Transcripts`. His own order, set in two steps the same day (a first version put Requirements, Client Deliverables and Session Transcripts after his six, as 06 to 08). No duplicates: Solution Design is `03. Design`, and meeting transcripts go in `01. Meetings`.
- **`08. Session Transcripts` keeps summaries only** (after pull request 129, branch `claude/dk1-4432-summaries-only`): no raw transcript is kept in the engagement's folders. The summary and the cleaned copy share the format 2 name; the summary is `.md`. Plan 7.3 still lets an engineer keep a raw export in the engagement's channel folder; the formats now say not to (plan not edited).

Files changed: `docs/plans/day-kit/formats.md`, `CLAUDE.md`, `docs/progress.md`.

Open items:
- The numbered set also bends the vault's rule that folders are "not phases"; recorded in `formats.md`. The pilot scope (pull request 127) makes the folder set a versioned file in the central repo; that file should list these nine. And format 1 does not say what to do when a session goes on after its line is written: this session's line in 4432 (measured 15 December at 14:22) is not changed or repeated, as lines are never edited and there is one per session; a rule for DK7.

Next steps: Boroon reviews the branch (no pull request unless asked); DK2 (4433).

Time and tokens: measured 16 December 2026 at 17:36 UTC+11, for the whole session (15 and 16 December), not added to 4432 (see open items): active time 0 h 20 min; 51,334 output; 13,582,116 processed, of which 12,990,017 were cache reads.

## Coordinator side session, 2026-12-16, branch `claude/day-kit-pilot-scope` (the CEO approves the day kit pilot; ADO and schedule to match)
Decisions (Boroon, 16 December 2026, on the CEO's approval):
- **The pilot's scope.** Nothing in the pilot can read or change existing Teams, files or projects.
  - **Set-up app:** OIDC, owned by the platform team with a second owner from Service Desk. Graph `Team.Create` and `Channel.Create`, ADO "Create new projects", Dataverse read on engagement records and write on set-up status only.
  - **Folders:** written by the set-up app with `Sites.Selected`, on one new engagement site at a time, only while Service Desk's grant is in place. The standard folder set is a versioned file in the central repo. Starter templates go under the channel's folder, and the link is written back to the CRM. Re-runs never duplicate or overwrite.
  - **Grant service:** holds `Sites.FullControl.All`, used only to grant that write, after checking the caller, that the site is new and the CRM stage. The grant is removed once the folders exist, and Service Desk logs it. Boroon builds it; Service Desk deploys it, holds its identity (Boroon never holds the secret), approves changes and runs it.
  - **Usage figures:** each engineer's own ADO sign-in.
  - **Delivery MCP:** runs locally, as the signed-in user.
  - **Repos:** both private, access by an Entra group.
- **Before production, with the CEO after the break:**
  - Replace the grant service's `Sites.FullControl.All`.
  - Someone other than the builder reviews changes to the set-up workflow.
  - Agents that read data act as the user.
  - Budgets with hard stops per user and per engagement.
  - A register of tools and permissions, each entry signed off by the CEO.
  - A GET AI MCP and AI reference architecture.
- **Service Desk's owner** of the set-up app and the grant service is named (deploys and owns both; the name is in ADO, not here).
- **`Sites.Create.All` okayed for the pilot by the CEO**, for the spike.
- **A spike before the grant service.** It looks for a way without `FullControl`:
  - First, `Sites.Create.All`. Microsoft's permissions reference says it gives the app `Sites.Selected` plus FullControl on the sites it creates, but `POST /sites` is beta, and whether a `Team.Create` site counts is unverified.
  - Then, set-up as the signed-in person.
  - If either works, there is no grant service.
Done:
- **ADO, read back:**
  - DK2, DK3, DK4, DK8, DK9, DK11, DK14 and DK15 retitled, each with a note.
  - DK4 now follows DK2, not DK3.
  - New spike DK11a (4491, Wed 30 Dec, after DK10, before DK11).
  - DK11b, the grant service (4492), undated.
  - New Epic 4493, "Before production: AI tool controls", with five undated stories (4494 to 4498).
  - No dates moved.
- **`docs/plans/schedule.md`:** the same changes, the pilot's scope, and a Changes entry.
Open items:
- Admin consent for `Sites.Create.All` goes in the DK2 request (the CEO okayed it for the pilot, 16 December 2026).
- The CEO's written delegation, if Boroon is to approve grants as his delegate.
- The plan edit for the day kit and the five principles (11.2 and a 14.4 row): proposed, not made.

## DK1 side session, 2026-12-15, branch `claude/dk1-4432-formats` (the three day kit formats; 4432 Done)

Started from the day kit coordinator session. ADO 4432 (DK1, Epic 4431), a day before its Wed 16 Dec date. In its own worktree, from `origin/main` at `28e97ab`.

Done:
- **All three formats chosen by Boroon** and written in `docs/plans/day-kit/formats.md`: (1) the time and tokens line, one per session at the end of the story body, fields split by ` | `; (2) the transcript name `<ado-id>-<yyyymmdd>-<engine>-<id8>.<ext>`; (3) the six folders `GetAI-IP/delivery-setup` makes in each engagement's channel folder.
- **ADO 4432:** the formats in its body, moved New to Building to Done (each with a `/rev` test), and this session's time and tokens line, in the new format.
- `docs/plans/schedule.md`: 4432 marked Done Tue 15 Dec. `CLAUDE.md`: a map row for `formats.md`.

Decisions (Boroon, 15 December 2026):
- **Format 1:** the fixed line, with his changes: the engine list is open (`claude-code`, `copilot-cli`, `copilot-app`, `vscode`, `cursor`, `codex` and more), and two fields at the end, `started` (the day the story moved to Building) and `done` (the day it moved to Done), labelled. Lines are never edited: a line written before Done keeps `done open`; only a line written at or after Done carries the date.
- **Format 2:** story, start date, engine, the session ID's first 8 characters. `none` when there is no story yet.
- **Format 3:** the vault's four example folders (Discovery, Requirements, Solution Design, Client Deliverables) plus Meeting Transcripts and Session Transcripts, all made by setup. This bends the vault's "only as useful" rule, knowingly.

Files changed: `docs/plans/day-kit/formats.md` (new), `docs/progress.md`, `docs/plans/schedule.md`, `CLAUDE.md`.

Open items:
- Gaps between the formats and what exists today, for the later DK stories: plan 10.2 names the VS Code Copilot engine `copilot-vscode`, the format `vscode`; `tools/session_usage.py` prints neither the new line nor the model (DK6), so `CLAUDE.md`'s end-of-session step 3 still adds the old sentence to the factory's own stories; spike 0.17's how-to still gives the old file name `<tool>-<yyyymmdd>-<n>` (its README, and an untracked draft `docs/plans/spike-0.17/engineer-how-to.md` from another session in the main folder, not touched here).

Next steps: DK2 (4433) on Wed 16 Dec.

Time and tokens: measured 15 December 2026 at 14:22 UTC+11, for the whole session, also in 4432's body: `Time and tokens | 2026-12-15 | claude-code | session d27e6229 | model claude-opus-5-5 | active 0 h 12 min | output 33,690 | processed 6,183,706 | cache reads 5,906,405 | AI credits none | source transcript | started 2026-12-15 | done 2026-12-15`

## Side chat to Session 90, 2026-12-15, branch `claude/progress-side-chat-15-dec` (three loose ends from 3413; 3413 Done)
Done:
- **The three loose ends from 3413, researched.** (1) Who moves a Northwind story on from UAT Ready: already answered in `factory-control` README note 1 (Boroon sets Done by hand); the evidence was missing. (2) Both AI reviews in the danger job failed on every run because `prompts/lcp-review.md`, `review-standards.md`, `review-spec.md` and the `lcp-reviewer` agent do not exist yet (2592); "No prompt provided", exit 1, step still green (`ai-factory-nwt` runs 46043161 and 45457501). (3) The Azure Boards app linked merge commit `c692def` to 3413 (rev 20) with no `AB#`, by Microsoft's merge commit auto-link from the pull request link the orchestrator wrote (rev 17). Links move no state.
- **3413 moved UAT Ready to Done** by Boroon (rev 22), with a note on the evidence: pull request 14 merged, the gate's locked tests passed. David Marsh was asked, by an @mention comment on 3413, to open Active Orders in the app and comment what he saw.
- **`factory-control` pull request 5 (merged):** README note 1 now names the evidence before Done: merged into `main`, locked tests passed, the change opened in the app by Boroon or a reviewer he names, each check noted on the story.
- **`factory-control` pull request 6 (merged):** README notes 7 to 9: the app auto-links merge commits; never a state word or `Fixes` before `AB#`, titles included (GitHub's merge message carries the title); Tasks have no guard.
- **`factory-gates` pull request 63 (merged):** the danger job's review step posts the warning "Reviews not built (2592)" and skips when the prompts or agent are missing. Scoring unchanged: no review, never lower, no auto-merge. Self-test fixed for it and a skip test added.
- **`factory-gates` pull request 64 (merged):** `locks` runs `lcp/check_ab_wording.py`, which fails a PR whose title, description or commits put `fix`/`fixes`/`fixed`, a state name or a state category before `AB#<id>` or `[AB#<id>` (the app's link form). 1006 tests passed locally. Not yet run on a real PR.
- **`factory-gates` pull request 62 closed** (Dependabot, Copilot CLI 1.0.120 to 1.0.124): it failed self-test, as Dependabot does not regenerate `scripts.sha256`.
- Line 217 of this file (Session 90's next steps) corrected: pull request 125.
Decisions (Boroon, 15 December 2026):
- The process guard stays on User Stories and Bugs; Tasks get one only if it proves needed (README note 9).
- Keep the `AB#` check as a net, not a guarantee: the process guard is the control.
- The Copilot CLI pin stays at 1.0.120; a bump is taken on purpose, with `scripts.sha256` regenerated.
Files changed: `docs/progress.md`. In `factory-control`: `README.md`. In `factory-gates`: `.github/workflows/lcp-gate.yml`, `lcp/check_ab_wording.py`, `tests/test_check_ab_wording.py`, `tests/test_workflow.py`, `scripts.sha256`.
Open items:
- David's in-app check on 3413 (a comment on the story).
- Two gaps in the `AB#` check: the gate does not re-run when a title or description is edited (plain `pull_request` trigger), and a bad commit message can only be fixed by a force-push. Decide after a few real runs whether to add a small `edited` workflow and whether commits fail or warn.
- The final merge or squash message is typed at merge time, after the gate; only the process guard stops the app there.
- The check's state list is fixed in the script; add a state there when "Factory Builds" gains one.
Next steps: watch the next Northwind gate run for the 2592 warning and the `AB#` check.

## Session 90, 2026-12-14, branch `claude/session-90-3413-active-orders` (3413 built a day early; pull request open, gate passed; 2562 Done)

App title "77. Stage 2 - Build - Northwind Active Orders view, live build (3413)". ADO 3413 (Feature 3412), size S, day work by Boroon. Planning worktree from `origin/main` at `fbcb9ae`. The session ran from the capacity planning folder, so its transcript is under that project.

Done:
- **Drift check first.** The lane's export of `NorthwindTraders` (unmanaged and managed, unpacked with `Both`, pac 2.15.1) differed from `ai-factory-nwt` `main` (`a8d62e2`) in two ways: Microsoft's version stamp (`9.2.26103.175` to `9.2.26111.171`, in `Other/Customizations.xml` and `Other/Solution.xml`), and **one connection reference in the solution that is not on `main`**, made by the second engineer on 9 December. Stopped and told Boroon. **At his word ("Take it out")** it was removed from the solution with `RemoveSolutionComponent` (a POST; the record and its connection stay in the lane). A second export then equalled `main` apart from the version stamp.
- **The build, live in `factory-lane-1`, at Boroon's word** (calls shown first): one PATCH of the Active Orders view's layout and query (Order Number, Customer, Order Date, Order Status; filter and sort unchanged), `AddAppComponents` to put the view in the Northwind Orders app, then `PublishXml`. As Boroon, by the Web API, the solution header on every write, no DELETE or PUT. Read back: four columns, two views in the app, `ValidateApp` clean.
- **Export and source.** Exported both kinds, unpacked with `Both` into `src/` on branch `3413-active-orders`. The diff: the view, the app and its `_managed.xml`, and the version stamp in two files. Nothing else.
- **Offline checks** from a worktree of `GetAI-IP/factory-gates` at `534d858`: `pack_offline.py` packed both kinds, `check_manifest.py` passed, the spec check passed with 0 warnings.
- **The spec** moved from Draft to Implemented, with a build section under Clarifications.
- **`ai-factory-nwt` pull request 14** (`getai.ghe.com`, into `main`), on the PR body template, with `AB#` left out of the title, description and commit message on purpose; the story is linked by its plain ADO URL.
- **The gate ran in full** (run 46043161, attempt 1, about 12 minutes): `map`, `locks`, `build` and `static` passed; `verify-in-test` passed: the import upgraded Northwind in `factory-test`, the locked API scenario passed (1 of 1), **the UI suite passed (5 of 5, both 3413 tests included)**, the `lcp-verify` smoke passed, and **both AI verifiers gave PASS**. The run has a `run_id`. `merge danger` failed as it should for a human merge: Merge Danger 10 (the spec is a protected path), waiting on a merge reviewer's approval; its two AI reviews gave no answer (exit 1).
- **State moves, all by `getai-factory-orchestrator`, read back from the story's history:** New to Building on the branch, Building to Testing on the pull request, Testing to Awaiting review when the gate's check passed. The failed `merge danger` check moved nothing.
- **The last check left from 2552 passed:** the orchestrator wrote the pull request link itself (the Azure Boards app wrote nothing for this pull request). Comment on 2552.

- **2562's live check, in this session at Boroon's word ("Yes, do it here"), and 2562 Done at his word ("Yes, mark Done").** Read back from Blob as Boroon for run 46043161: the evidence folder is named by the gate run's `run_id`; `runs.json` lists both verifier sessions, each with its own `run_id` in the agreed format, the story from the branch, its caps (400 credits, autopilot with 40 continues) and its three files, all present; every line of each session's telemetry carries that session's own `run_id` and no other; the four files downloaded match the folder's `SHA256SUMS`. Criterion 6 is met, so all six are. Comment on 2562 with the detail; 2562 moved Building to Done with a `/rev` test, read back (tags and dates unchanged). Two notes, both in the comment: an earlier run the same day, on the spec pull request, was strictly the first after the merge (story `none`, as intended for its branch; it failed before any AI session, so it has no `runs.json`), and the review sessions in `danger` are not covered (2592).

Decisions (Boroon, 14 December 2026): take the connection reference out of the solution rather than carry it in this pull request; **drop Created On** from Active Orders, as AC-2 lists four columns as the whole view (the story says "add").

Files changed: `docs/progress.md`, `docs/plans/schedule.md` (3413's row and a change line). In `ai-factory-nwt` (pull request 14): five files under `src/` and `specs/3413-active-orders/spec.md`.

Open items:
- ~~Boroon merges `ai-factory-nwt` pull request 14.~~ **Merged by Boroon on 14 December 2026** (`main` at `c692def`), and read back: the orchestrator moved 3413 from Awaiting review to UAT Ready three seconds later. All four moves (Building, Testing, Awaiting review, UAT Ready) were the orchestrator's. The Azure Boards app linked the merge commit to the story, though nothing carried `AB#`; why is not checked. Acceptance criterion 4 says the pull request carries `AB#3413`; it does not, on purpose, for the 2552 check.
- **The second engineer's connection reference** is in the lane, outside the solution. He was asked what it is for and whether anything else in the lane is not on `main`; no answer recorded yet. The lane has no reset until 2577, so every day build should start with the same export-and-compare.
- **`release` is at `76ef63e`, not `534d858`** (gate PR 58 merged since). The offline checks ran at `534d858`, as asked; the gate itself ran from `release`.
- **The laptop's pac is now 2.16.1.** pac 2.15.1 was installed from NuGet into a temporary folder for this session only.
- The locked test's header comment still says it is expected to fail and has not run. It is a locked file; a later test change can fix it.
- `RemoveSolutionComponent` takes the component as a `solutioncomponent` with the object's ID, not as its own table's type (the first call got HTTP 400 and changed nothing).

Next steps: 3413 moved to Done by Boroon on 15 December 2026 (ADO rev 22, with a note on the evidence: PR 14 merged, the gate's locked tests passed). Northwind stories stop at UAT Ready and Boroon sets Done by hand (`factory-control` README, note 1; note 1 of the six notes below); 2563 (ledger v0), which reads `runs.json`; 3414 on Wed 16 Dec.

Time and tokens (measured 14 December 2026 at 16:42 UTC+11, for the whole session, also in 2562's body; 3413's body holds the 16:31 measure, 0 h 28 min and 34,649 output): session `07080be2`, 0 h 39 min active, 47,406 output, 14,936,050 processed, of which 14,601,993 were cache reads.

## Session 89, 2026-12-11, branch `claude/session-89-2552-slice-5` (slice 5, the live 412 and the Done check; 2552 Done)

App title "76. Stage 2 - Build - Slice 5, live 412 and Done check (2552)". ADO 2552, slice 5 of 5. In its own worktree, from `origin/main` at `cba49c0` (planning pull request 115 merged). Record: `docs/plans/orchestrator-2552/slice-5-notes.md` (no IDs; the IDs are in a comment on ADO 2552).

Done:
- **Slice 5, the gate pull request.** `GetAI-IP/factory-gates` pull request 59 (`getai.ghe.com`): `azure_boards_repo_id` on Northwind's repo entry in `projects/nwt/project.json`, the field in `lcp/project.schema.json` (optional, a lower-case GUID; the schema refused unknown keys), `scripts.sha256` regenerated in the same pull request, one test, one README paragraph. `self-test` green. **Merged by Boroon**; `release` at `532bd12`.
- **The redeploy, at Boroon's word.** `infra/deploy.sh` once, from a fresh clone of `GetAI-IP/factory-control` at `origin/main` `6c17688`, with `projects.json` from `release` `532bd12`; no other deployment was running. Bicep `Succeeded`, zip deploy 202, the secret's reference `Resolved`. The proof is partial: the same build of `projects.json` holds the ID, but the deployed package could not be read back.
- **Criterion 4's live 412, at Boroon's word.** On a scratch User Story (no tags), sent from the laptop as Boroon: a state write with an old `/rev` got HTTP 412 and changed nothing; the same write with the current revision got 200 (New to Building).
- **The Done check.** All eight criteria, each with its evidence, in a comment on 2552 with the IDs. **2552 moved to Done at Boroon's word** (read first, `/rev` test, read back; tags and dates unchanged).
- ADO: the comment; 2552 to Done; this session's time and tokens in 2552's body.

Decisions (Boroon, 11 December 2026): accept criterion 7's link by the Function as unit tested and deployed, without a live proof, rather than spend a gate run on a scratch pull request; 2552 is Done.

Files changed: `docs/plans/orchestrator-2552/slice-5-notes.md` (new), `docs/progress.md`, `docs/plans/schedule.md` (2552's row and a change line), `CLAUDE.md` (the orchestrator map row).

Open items: one, under Open items ("Left over from 2552, each with its next step"). The new story 4352 (read back what a deploy is running) was made at Boroon's word, with the steps written into the open item and the schedule.

Next steps: the week of human pull requests on `ai-factory-nwt` from Fri 18 Dec (3413 first), and 2562 (`run_id` on every run).

Time and tokens (measured 11 December 2026 at 21:45 UTC+11, also in 2552's body): session `f05180b1`, 0 h 25 min active, 30,519 output, 8,028,304 processed, of which 7,760,051 were cache reads.

## Session 88, 2026-12-11, branch `claude/session-88-2552-slice-4` (slice 4; 2552 still Building)

App title "75. Stage 2 - Build - Live state moves on ai-factory-nwt (2552)", started from Session 85's session, then moved to top level at Boroon's word. ADO 2552, slice 4 of 5. In its own worktree, cut from `origin/main` at `479c143`. Record: `docs/plans/orchestrator-2552/slice-4-notes.md` (no IDs; the IDs are in a comment on ADO 2552).

Done:
- **Decision 7: `integration` up to `main`.** `ai-factory-nwt` pull request 10 (`main` into `integration`, 15 commits), opened at Boroon's word and merged by him with a merge commit. Read back: both branches have the same tree. Its gate run imported `main`'s Northwind into `factory-test` (the role stays) and failed at the test user's sign-in (a flake: finding 1).
- **Acceptance criterion 8 is met.** A scratch User Story (no tags) was moved six times on `ai-factory-nwt`, each by `getai-factory-orchestrator`, read back from ADO with its note, and each delivery HTTP 200: branch created (New to Building), pull request 11 opened (Testing), the gate failed (Building), the scratch spec pushed (Testing), the gate passed with both verifiers PASS (Awaiting review, 36.63 AI credits), and Boroon's merge into `main` (UAT Ready). Boroon's choices: a fail then a pass, into `main`, then a revert. He reviewed the scratch spec and its checklists; all 32 items were ticked as his review. The spec reuses the locked scenario `ui-order-grid-01`.
- **Clean-up, at Boroon's word:** GitHub deleted the branch on merge (404); the scratch story Removed, read back; the revert, pull request 12 from `revert-scratch-2552-slice-4` (no story number, so the orchestrator ignored it), merged by Boroon; read back, `main`'s tree is as before the scratch merge and the branch is gone.
- The repo's Azure Boards ID, which slice 5 needs, is now known from the app's links (in the ADO comment).
- ADO: a comment on 2552 with the IDs and results; this session's time and tokens in 2552's body. No state, tag or date changes on 2552.

Decisions (Boroon, 11 December 2026): the sync pull request as proposed, with `AB#2552`; the scratch pull request fails first and then passes, into `main`, then reverted; push the spec once more despite two sign-in failures; clean up both the revert and the story.

Files changed: `docs/plans/orchestrator-2552/slice-4-notes.md` (new), `docs/progress.md`, `docs/plans/schedule.md` (a change line), `CLAUDE.md` (the orchestrator map row).

Open items: one, under Open items ("Side findings from 2552's slice 4").

Next steps: slice 5 (a gate PR for `azure_boards_repo_id` in `projects/nwt/project.json`, regenerate the manifest first, then a redeploy), criterion 4's live 412, then 2552's records and Done check, by Thu 17 Dec.

## Session 85, 2026-12-10 to 12-11, branch `claude/session-85-2552-slice-3` (slice 3; 2552 still Building)

App title "72. Stage 2 - Build - Webhook and Boards app guard test (2552)". ADO 2552, slice 3 of 5. In its own worktree, cut from `claude/session-84-2552-ado-update` at `46381ec` (Session 84's ADO-update note, not yet on `main`). Record: `docs/plans/orchestrator-2552/slice-3-notes.md` (no IDs; the IDs are in a comment on ADO 2552).

Done:
- **The Azure Boards app is back on `AI-Business-Solutions`** (Boroon, in the portal, 11 December): selected repositories, `ai-factory-nwt` and the scratch repo `orchestrator-probe`. Its setup page made a **new** GitHub connection in the project holding both, so no "Add repositories" step was needed. Spike 0.13's old connection stayed, empty.
- **The webhook on `ai-factory-nwt` is live** (by code, after Boroon told the second engineer). It sends `create`, `pull_request` and `check_run`, as JSON, with SSL verified. The secret went from the vault into the request on a pipe, never printed or saved. GitHub's ping got **HTTP 200** ("signed in to Azure DevOps as getai-factory-orchestrator"), and Application Insights shows the same request.
- **The guard test passed.** On `orchestrator-probe`, a `Fixes AB#` pull request merged into `main` left the guarded scratch story in Testing. The app only linked the pull request and the merge commit, and rewrote the description into a link; no comment, no error. **A control on a scratch Task** (no guard) showed the app does still act on `Fixes`: it closed the Task 1.5 s after the merge.
- **The orchestrator moved the story past the guard.** Boroon moved it from Testing to Ready to build first, because the state map moves a branch's story to Building only from unstarted or returned states. Then a real branch create on `ai-factory-nwt` (delivery 200) moved it to Building as `getai-factory-orchestrator`, with a note naming the pusher. The branch is deleted.
- **Clean-up, at Boroon's word, each step read back:**
  - the scratch repo out of the connection, by code;
  - off the app's install, by Boroon in the portal, as code was refused (HTTP 403) and the org audit log names only that repo;
  - the old empty connection removed, by Boroon in the portal, as there is no API;
  - the repo deleted (404), with the app's install still there afterwards;
  - both scratch items Removed.

  Now the app holds `ai-factory-nwt` only, and the project has one connection, listing it.
- **Acceptance criteria:** 6 met; 7's install and connection parts met (the repo ID in `project.json` and the Function writing the link are slice 5). 2552 stays Building.
- ADO: a comment on 2552 with the IDs and the results; this session's time and tokens in 2552's body. No state, tag or date changes.

Decisions (Boroon, 11 December 2026): keep the Azure Boards app on `ai-factory-nwt` after the test ("leave the ADO app in"); remove the old empty connection.

Files changed: `docs/plans/orchestrator-2552/slice-3-notes.md` (new), `docs/progress.md`, `docs/plans/schedule.md` (a change line), `CLAUDE.md` (the orchestrator map row).

Open items: one, under Open items ("Side findings from 2552's slice 3").

Next steps: slice 4 (`integration` up to `main` by a pull request, then a scratch story moved by a real branch, pull request, gate result and merge on `ai-factory-nwt`), slice 5 (a gate PR for `azure_boards_repo_id` in `projects/nwt/project.json` once the app has linked a Northwind pull request; regenerate the manifest first), then 2552's records and Done check, by Thu 17 Dec.

Time and tokens (measured 11 December 2026 at 15:03 UTC+11, also in 2552's body): sessions `6a806a42` and `af9f3641` (its continuation after a rewind), 0 h 43 min active, 81,983 output, 25,767,822 processed.

## Side session (dashboard and sequencing), 2026-12-10, branch `claude/2560-c7-pr-body-template`

At Boroon's word ("update C.7 in planning repo", 10 December 2026), after he merged `GetAI-IP/factory-manifestos` pull request 3 (the PR body template and `pr-body` skill for project repos, ADO 2560):
- **Plan C.7 matches the template.** Its intro gains the one-minute rule, where the template lives and that each project repo copies it; "What and why" gains the Scope and Tradeoffs lines (lines, not sections, so six sections stay, Boroon); "No Fixes, Closes or state name"; "None seen" under Refactor candidates.
- Also today, at his word: 2559 Done (Northwind's residency tier T1 confirmed); gate PR 57 (2568) merged, with a drift check on the project's lcp-verify copy agreed as a follow-up gate PR.
Files changed: `docs/sources/plan-v3.1.md` (C.7), `CLAUDE.md` (plan row, line map), `docs/progress.md`.
Open items: the gate's `verify-in-test` fails closed at the verifier step on any PR that changes no spec (`ai-factory-nwt` pull requests 6, 7 and 9: "no acceptance criterion to check"), so such PRs can never pass once the rulesets leave Evaluate; asked of the second engineer. And `map` gives story `none` for a human branch such as `2566-northwind-verify-profile`, so those runs' `run_id` lacks the story (for 2562).
Next steps: merge `ai-factory-nwt` pull request 7 before Fri 18 Dec, so 3413 uses the template.

## Session 84, 2026-12-10, branch `claude/session-84-2552-orchestrator` (slices 1 and 2; 2552 still Building)

App title "71. Stage 2 - Build - Orchestrator Function and the ADO state map (2552)", with child sessions 71.1 (guard), 71.2 (code), 71.3 (Azure) and 71.4 (the deploy retry, started by 71.3), each started at Boroon's word to keep this session's context small. ADO 2552, set for Tue 15 to Thu 17 Dec and started on Thu 10 Dec, as 2448, 2553 and 2559 are Done. Live by Thu 17 Dec, for Northwind's holiday pull requests from Fri 18 Dec. In its own worktree from `main` at `dcdc945`, rebased on `ca1ac64` before the pull request. Record: `docs/plans/orchestrator-2552/` (`guard-notes.md`, `code-notes.md`, `infra-notes.md`, written by the child sessions, no IDs). IDs are in comments on ADO 2552.

Done:
- **Proposal agreed** (Boroon, 10 December 2026): eight acceptance criteria tied to Stage 2's exit test, the human state map, five slices and the seven choices below. **The criteria are on 2552** (read first, `/rev` test, read back). **Factory Eligible's eight checks are split out** into the new Stage 3 story **4337**, under Feature 2575, related to 2552, no dates; 2552's description says so.
- **Slice 1, the guard (71.1):** the project group "Factory State Movers" with the orchestrator and Boroon, and **one rule each on "Factory Builds" User Story and Bug**: when the current user is not a member, restrict the transition to the nine states above (condition `whenCurrentUserIsNotMemberOfGroup` with the group's identity ID, action `disallowValue` on `System.State`). ADO allows one such rule per group per type (VS1640113), so the nine states are nine actions in one rule. Tested on a scratch story (now Removed): a non-member's move into a guarded state is refused (HTTP 400 RuleValidationException, the same error as an unknown state); moves back to Refining or Needs rework and edits to a story already in a guarded state still work; a new member waits about 80 s for the membership cache. Boroon was outside the group for about 2 minutes.
- **Slice 1, the code (71.2):** `GetAI-IP/factory-control` made (private, `main`, ruleset `main-protection` copied from `factory-manifestos`). **Pull request 1** (the Function: HMAC check, state map with the human rows and plan 5.11's night rows, read and `/rev` test before every write with one re-read, the author note in the same write, the skip note, no tags, the state-word note, PR links once `azure_boards_repo_id` is set; 92 tests) **merged by Boroon**. An independent review then found six defects, two medium (a gate result for an older commit moved the story; a pull request from a fork moved stories); **pull request 3** fixed all six with 22 failing inputs as tests (111 tests), **merged by Boroon**. Gate pass is "lcp-gate / import into Test, locked and held-out scenarios, evaluator" by the GitHub Actions app only; the merge danger checks are ignored. The projects loader refuses a repo listed twice, ignoring case (Session 83's point (a) on gate PR 56).
- **Slice 2, Azure (71.3, 71.4):** Microsoft.Web and Microsoft.Insights registered; Bicep and `deploy.sh` in `infra/` (**pull request 2**, merged by Boroon); a managed identity, Flex plan and Function App, its own storage with shared keys off, Log Analytics capped at 0.1 GB a day and Application Insights; the webhook secret made straight into `kv-getai-factory-aue`, never printed, with Key Vault Secrets User on that secret only; the orchestrator app's federated credential for the identity, added after the first deploy (the app has no secret or certificate). **Pull request 4** (71.4) retries the first deploy's HTTP 403 while the storage role spreads, **merged by Boroon**. **Deployed from `main` at `6c17688`** (pull requests 1 to 4) **and proved**: a signed ping gets HTTP 200, "signed in to Azure DevOps as getai-factory-orchestrator"; unsigned and wrongly signed get 401; Application Insights shows each with its delivery ID. No webhook on any repo yet. Cost: on demand only, cents a month.
- Acceptance criteria met so far: 1 (signs in as the orchestrator, no secret) and the live half of 2 (401). 3 to 5 are unit tested and wait on live events; 6 to 8 wait on slices 3 to 5.
- **ADO brought up to date** (at Boroon's word, each item read first and written with a `/rev` test, read back): **2552 moved to Building**; a comment on 2552 with `factory-control` pull requests 1 to 4, the redeploy at `6c17688` and planning pull request 111; the time and tokens lines below in 2552's body; **Feature 2551 moved to In Progress** (2554, 2553 and 2559 Done, 2552 Building). Tags and dates not changed.

Decisions (Boroon, side chat, 10 December 2026): every state move also writes a note on the story naming who caused it, for example "Moved to Testing: PR 8 by <author>" (the pusher, for a new branch), because ADO shows the orchestrator as the changer of every move. Human and night moves follow the same standards. The night rows stay as plan 5.11 has them (Queued at the start, caps to Needs rework, PARK, night merges into `integration` only).

Decisions on the seven choices (Boroon, side chat, 10 December 2026; all as recommended):
1. **Hosting:** Azure Functions Flex Consumption, Python, in `rg-getai-factory-aue`, with a managed identity that `getai-factory-orchestrator` trusts (no secret). Not Actions polling, which would use about 8,600 Actions minutes a month at a 5-minute poll.
2. **Webhooks:** one per factory repo, made by code (`create`, `pull_request`, `check_run`), with an HMAC secret kept only in Key Vault and GitHub. Not an organisation webhook: client repos' events stay out, the blast radius is smaller, and his `gh` login needs no `admin:org_hook`.
3. **`factory-control`:** a new `GetAI-IP/factory-control`, private, ruleset `main-protection` (pull request, 0 approvals), a `self-test` workflow; Boroon merges. Not in `factory-gates`.
4. **The guard:** a process rule with an ADO group "Factory State Movers" (the orchestrator and Boroon), tested live on a scratch repo and story before Fri 18 Dec; a fallback goes to him if the Azure Boards app gets past it.
5. **The repo ID for links:** an optional field in `project.json`, by a gate PR (regenerate the manifest first), after his portal steps.
6. **Factory Eligible's eight checks:** split out of 2552 into a new Stage 3 story.
7. **`integration` up to `main`** by a pull request on Tue 15 Dec, before the live merge test, so the Northwind role in `factory-test` is kept before 3413.

Open items:
- **Six notes for 2552 (Boroon, side chat, 10 December 2026; none blocks the plan; they go in `factory-control`'s README once it exists):** (1) Northwind stories stop at UAT Ready, as Northwind has no UAT or production deploy; Boroon sets Done by hand; note it for Stage 2's exit test. (2) Only the branch's story moves: a pull request naming several `AB#` moves just that one; one story per pull request. (3) A missed webhook delivery (a cold start, say) is not retried by the Function; GitHub's failed deliveries can be re-sent by hand, and a catch-up job comes later if it happens often. (4) Once the guard is on, only Boroon and the orchestrator can move states, so the second engineer can't move them by hand; Boroon tells them. (5) Release pull requests (`integration` into `main`) are not handled yet: finding their stories needs GitHub read access the Function lacks; it matters only for night work (Stage 3). (6) If the board and the code disagree, the orchestrator never forces a move: it skips, writes a note on the story, and a person fixes the board. Also an idea (Boroon, side chat): a later check that flags any `factory=enabled` repo without the orchestrator's webhook. **Findings from the child sessions:** Prod Ready, New, Refining, Ready to build, Needs rework and Removed are left out of the guard on purpose (people set them), so a state word such as "Prod Ready AB#" could still let the Azure Boards app move a story into one of them; the rule is on the process "Factory Builds" but its group is in the factory project, so decide before an engagement project moves to that process; Application Insights marks a 401 as a success, so an alert must filter on the result code; two deploys of one commit at once collide harmlessly, so one person or session deploys at a time; limiting inbound traffic to GitHub's address ranges and an alert on refused deliveries are not done; `azure-functions` 2.x needs Python 3.13, so 1.25.0 is pinned.

Files changed: `docs/progress.md`, `docs/plans/orchestrator-2552/` (new: three notes files), `docs/plans/schedule.md` (a change line), `CLAUDE.md` (two map rows).

Next steps: slice 3 (Boroon's two portal steps, the scratch repo `orchestrator-probe`, the webhook on `ai-factory-nwt`, the guard test against the Azure Boards app), slice 4 (`integration` up to `main` by a pull request, then a scratch story moved by a real branch, PR, gate result and merge), slice 5 (a gate PR for `azure_boards_repo_id` in `project.json`; regenerate the manifest first), then 2552's records and Done check, all by Thu 17 Dec.

Time and tokens so far (measured 10 December 2026 at 16:40 UTC+11, also in 2552's body; measured again when 2552 ends): the main session `e51e3bd1` 1 h 51 min, 183,948 output, 34,699,904 processed; 71.1 `9b4cccd5` 0 h 19 min, 41,535 output, 13,372,784 processed; 71.2 `2f2b5485` 0 h 39 min, 170,071 output, 31,221,991 processed; 71.3 `65ff4f62` 1 h 08 min, 121,502 output, 37,104,586 processed; 71.4 `59e1c5b3` (its own worktree's transcripts) 0 h 13 min, 28,096 output, 6,774,010 processed. Together 4 h 10 min active, 545,152 output, 123,173,275 processed. Earlier note: the child sessions' transcript prefixes, for `tools/session_usage.py --session`: 71.1 (guard) `9b4cccd5`, in the main folder's transcripts; 71.2 (code) `2f2b5485` (it already added its own line to 2552's body: 29 min active, 133,296 output, 19,775,458 processed); 71.3 (infra) `65ff4f62`.

## Session 83, 2026-12-09, branch `claude/session-83-2554-2553-ado-process`

App title "70. Stage 2 - Build - ADO process states and custom fields (2554, then 2553)", with the child session "70.1. Stage 2 - Build - Factory Builds process (2554, 2553)" doing the ADO work. ADO 2554, then 2553, set for Fri 11 and Sat 12 Dec and started early, as 2448 finished on Wed 9 Dec (Boroon called the day Thu 10 Dec; the laptop said Wed 9 Dec). In its own worktree from `main` at `a6ec717`. All ADO changes by REST as Boroon, each work item read first and edited with a test on `/rev`.

Done:
- **Read only first** (2554's own instruction): 20 projects in the `getai` organisation used "Agile build v1", the factory project and 19 others (client projects; their names are not copied into this public repo). So it was not changed. **Boroon chose a separate process for the factory, "Factory Builds"** (9 December 2026), and then that it serves future factory projects too.
- **The portal's "Create copy of process" failed** on "Agile build v1" with VS403083 ("state Closed already in use"): its custom types each have their own Closed. So "Factory Builds" was **built by code from Agile** (`typeId` `dc938439-51da-40ae-a6a0-e022df6ee6ad`), with only what the factory uses, at Boroon's word ("build Factory Builds by code").
  - **User Story and Bug:** D.2's 14 states in D.2's categories, Resolved included (ADO accepted it). Agile's Active, Resolved and Closed are hidden; adding the custom Done hides Closed by itself. User Story keeps Removed (three factory stories are in it).
  - **Epic and Feature:** Proposed, Not Started, In Progress, Done, Removed, as the factory's 41 Epics and Features already used. Agile's New, Active, Resolved and Closed are hidden.
  - **Task:** unchanged (New, Active, Closed, Removed).
  - **Finding:** a new type with New, Decided and Done only (ADO's default Active removed; Closed went when Done was added).
- **The project moved:** `getai-overnight-ai-factory` is on "Factory Builds", by `POST {project}/_apis/wit/projectProcessMigration` (api 7.1; HTTP 200). Read back: the project's process is "Factory Builds"; the process list shows it with 1 project, and "Agile build v1" with the 19 others.
- **86 User Stories moved from Proposed to New**, each read first and patched with a `/rev` test; none failed, none left in Proposed.
- **The Stories board** now has one column per D.2 state, in D.2's order (New incoming, Done outgoing, 5 work in progress each in between), read back. Its old columns Analysis, PROD Ready, In PVT and Blocked are gone. The team tracks bugs with tasks, so Bug's states are not on the Stories board. The RAID and Milestones boards went with the old process's client types; they held no factory items.
- **Tasks 2555 to 2557 Closed** with a note each.
- **2553: D.1's 36 fields made** in the organisation and added to "Factory Builds" User Story; the three triage fields on Bug too, and Finding Rule and Finding Count on Finding. Picklists: Lane Profile (`pro-code`, `lcp`), Residency Tier, Factory Verdict, PARK Type (with `tool_failure`), Work Size (XS to XL), Discovery Type, Triage Source (with AutoTask and PRTG), Triage Outcome. D.1's "Text" is plain text, "Decimal" is double, "Date" is date and time. **`Custom.WorkSize` did not exist** (CLAUDE.md said it was made on 7 November; it was only decided then), so it was made now. A "Factory" page on the User Story and Bug forms, and a Finding group on its form, hold them.
  - ADO refused two things, both worked round: a hyphen in a field's name (VS402800), so "One-Way Door" is **"One Way Door"** (its reference name `Custom.OneWayDoor` is as D.1 has it); and a boolean field that is not required (VS403099), so the five booleans are **required with default false**, as ADO makes every boolean.
  - **Read back:** the factory project's User Story type has all 36, each with D.1's type and picklist values; story 2553 answers for all 36 (no error, none set); validate-only saves in the project (nothing made) accepted all 36 on a User Story, the 3 triage fields on a Bug and the 2 on a Finding; picklists refuse other values (`pp`, `XXL`, `other`). No test values were written to real stories.
- `tools/progress_snapshot.py`: New, Refining and Ready to build count as not started on the dashboard, with Proposed kept for Epics and Features. `CLAUDE.md`: the ADO lines name "Factory Builds".
- **2554 and 2553 Done in ADO.** Neither story had written acceptance criteria. What stood in: for 2554, its description (check who uses the process before changing it; make the User Story states match D.2) and the brief's "read the process back and record what changed"; for 2553, its description (11.2 and Appendix D, with Lane Profile and Triage Source with AutoTask and PRTG) and the brief's "read every field back on a User Story in the factory project". All met, as above.

Decisions: a separate process, "Factory Builds", for the factory project and future factory projects; client projects stay on "Agile build v1" (Boroon, 9 December 2026). Built by code, as the copy fails.

Files changed: `CLAUDE.md` (ADO lines, Work Size line), `tools/progress_snapshot.py` (`category()`), `docs/progress.md`, `docs/plans/schedule.md` (a change line).

Open items:
- **ADO process follow-ups, for Boroon's word:** plan Appendix D's first line still says "Agile build v1" for every engagement project and the factory project; it should name "Factory Builds", and say which process engagement projects in the night lanes use. "Factory Builds" has none of "Agile build v1"'s client types (Dependancy, Assumption, Risk, Issue, Deliverable, Milestones, Sub_deliverable) or its RAID and Milestones boards; add them only if a factory project needs them. Finding has no backlog level or board yet (gardening, Stage 4). ADO's copy of "Agile build v1" fails with VS403083, so a copy for a client is also by code. The booleans are required with default false and "One-Way Door" is "One Way Door" (D.1 says neither).

Next steps: 2559 (Stage 2), then 2552 from Tue 15 Dec.

**Later on 9 December (the child session, branch `claude/session-83-records-2559-2591`), at Boroon's word:**
- **Reviewed gate PR 56** (ADO 2559, the second engineer's `project.json`), read only: all four acceptance criteria met. The full suite on its head passed (967 tests, 4 skipped by design). Four points, none blocking, are in the open item below.
- **Northwind's residency tier is T1** (Boroon, 9 December 2026). Posted on 2559 at his word. Gate PR 56 already set T1.
- **Boroon merged gate PRs 51, 56, 53 and 55 the same evening.** 51 is Dependabot's Copilot CLI 1.0.120, with its manifest regenerated. 56 is `project.json`, 53 is `lcp-verify`'s skill text and 55 is the trusted `lcp-verify smoke` in Test, evidence only. `release` is at `747cb42`. 53 and 55 merged after 56 with no fresh `self-test` on the combination, so `release` was read back from a download of that commit:
  - the manifest, rulesets and project checks are clean;
  - 968 tests ran, 4 skipped by design, and all but one passed;
  - the failure is gate PR 55's new test, which also fails on 55's own commit on this Mac (macOS bash 3.2), while its `self-test` on Linux was green. So it is a Mac-only failure.
- **The second engineer's ten questions** (on gate PR 55, for 2566, 2559 and 2560): **Boroon answered all ten there himself** (9 December 2026, 07:09 UTC). His answers, the decisions among them:
  - 2566: `lcp-verify app` runs as the person signed in to the lane for now; at night it runs as a lane test user (2572, January).
  - 2566: the gate runs its own copy, checked against its hash list. The project's copy gets a VERSION file holding the full factory-gates commit, changed only by a reviewed pull request.
  - 2566 waits on nothing for its four commands. Spike 0.12 (2460) is only for `agent`, which is not in the story.
  - 2566: `flow` is covered by criteria 1 and 4; the planted bug for criterion 2 can be a view column. The "Stamp new order" flow is in the lane but not in Git: bring it in by a Northwind story with its own criterion, or delete it from the lane when 2566 ends.
  - 2566: `smoke` stays evidence only until 2591.
  - 2559: Northwind is T1, and #56 needed no new hash list.
  - 2560: no planning-repo pull request is needed for the PR template (the "pair of pull requests" rule doesn't cover it). Plan C.7 keeps its six sections, with Scope and Tradeoffs as lines under "What and why"; a session here updates C.7 to match after the template merges, at Boroon's word.
  - 2560: ai-factory-nwt #7 merges the same day as factory-manifestos #3, before Fri 18 Dec. Each holiday pull request from 18 Dec changes its story's spec in `specs/`, or its gate check goes red as #6 and #7 did.
- **New gate rule (Boroon, 9 December 2026):** a pull request that changes no solution files (only tests, templates or `.github/`) runs no AI checkers. A script decides this from the changed files, never the AI, so pull requests like ai-factory-nwt 6 and 7 stop going red. **Added as an acceptance criterion on 2591** ("Verifiers scaled by the pre-floor"; read first, rev 6, dates not changed). It lands before `main-gate` goes from Evaluate to active. Plan 5.9 and Appendix B need an edit as part of 2591, as they say one to three checkers, never zero.

Later open item (one):
- **After gate PRs 55 and 56:**
  - (a) Four points from the PR 56 review:
    - two `project.json` files can claim the same repo (2552 should check each repo appears once, ignoring case);
    - the shared schema checker in `run_workflow.py` lets a trailing newline pass a pattern;
    - a project folder without `project.json` is skipped by design;
    - the vault records the ADO organisation as a URL, the manifest as a bare name.
  - (b) Gate PR 55's new test fails on any Mac (bash 3.2).
  - (c) Plan C.7 waits for the PR template (factory-manifestos #3) to merge, then a session updates it to match, at Boroon's word.
  - (d) The "Stamp new order" flow in `factory-lane-1` is not in Git: it goes into Northwind by a story, or is deleted from the lane when 2566 ends.

**10 December (the same child session), at Boroon's word:**
- **2559 is Done.** Boroon moved it in ADO at 09:33 on 10 December (rev 16), with his note on the criteria; read back, dates not changed.
- **Gate PR 55's step is in plan Appendix A** ("lcp-verify smoke (trusted copy, evidence only)", after the locked Playwright suite in `verify-in-test`), as `release` has it at `747cb42`, with "section 5.9" for "plan 5.9" in its comment. Compared line by line, `verify-in-test` in the plan matches `release`, apart from comments, pins and the org names. No 14.4 row: the step's choices are Boroon's answers on gate PR 55, recorded above. CLAUDE.md's line map is moved for the 36 new lines.
- **The second engineer is no longer named** in these records (the repo is public; last night's commit had the name).

Time and tokens (measured before the last commit; also in 2554's and 2553's bodies): the parent, sessions `6ab40dbc` and `85af438b` (`--root` the main folder's transcripts), active time 0 h 30 min, from 09 Dec 15:17 to 09 Dec 15:48 (UTC+11), 39,510 output, 9,207,252 processed, of which 8,864,577 were cache reads; the child, session `31bee896` (`--root` this worktree's transcripts), active time 0 h 31 min, from 09 Dec 15:48 to 09 Dec 16:18, 46,600 output, 15,860,977 processed, of which 15,620,843 were cache reads. Together 1 h 01 min. The session prefix `bd755a0c` is the app's ID for the parent, not a transcript's, so the tool does not find it. **The child's whole session, measured on 10 December** (`--root` the main folder's transcripts; the worktree's copy stops at 17:08 on 9 December, so an earlier reading of 0 h 43 min was short): active time 2 h 28 min, from 09 Dec 15:48 to 10 Dec 10:46 (UTC+11), 159,069 output, 55,614,614 processed, of which 54,544,204 were cache reads. Less the 0 h 31 min in 2554's and 2553's bodies, that leaves 1 h 57 min (112,469 output, 39,753,637 processed, of which 38,923,361 cache reads) for the later work. It is in the bodies of 2559, 2591 and 2566 as one piece of work, not split per story.

## Session 82, 2026-12-08 to 12-09, branch `claude/session-82-2448-ado-ghe`

App title "69. Stage 0 - Spike - ADO and GHE.com (2448)". ADO 2448, spike 0.13, the first Stage 2 story. On the laptop, in its own worktree from `main` at `359928c`. Record: `docs/plans/spike-0.13/README.md`.

Done:
- **8 December:** desk checks (nine points) and the plan, the probe workflow and script. Nothing made.
- **9 December, at Boroon's word** ("make the app, its ADO entry, the test repo and the credential, and run Part 1"), all by code as him:
  - the Entra app `getai-factory-orchestrator` and its service principal (no secret, no permissions); **kept for 2552**;
  - its ADO entry, **Stakeholder** in `getai-overnight-ai-factory` Contributors, by the Service Principal Entitlements API; **kept for 2552**;
  - the scratch repo `AI-Business-Solutions/boards-probe` (private, no `factory` property) and the credential `boards-probe-orch`.
- **Part 1 passed:** by GitHub OIDC from `getai.ghe.com`, as Stakeholder, the identity read the project, made three scratch stories (3418 to 3420), moved one through four states (a stale revision refused, HTTP 412), commented, added a Hyperlink, and read the project's GitHub connections.
- **Boroon connected the project** to `AI-Business-Solutions`, `boards-probe` only. The org was not listed until the Azure Boards app was installed on it first (selected repos only).
- **Part 2:** `AB#` links work from GHE.com (commit, PR and merge commit, within seconds, by "Azure Boards"). **`Fixes AB#` merged into `main` moved a story from Proposed straight to Done**; into `integration`, nothing. Boroon said "You merge them" for the three scratch PRs, so Claude merged them as him.
- **Part 3 passed:** the identity wrote a GitHub Pull Request link in the app's own form, and the artifact query indexes it the same.
- 2448 moved to **Building** in ADO, with the IDs in its body (kept out of this public repo).
- **The plan is edited for the findings, at Boroon's word** ("update docs with these findings and progress.md file too and then clean up", 9 December 2026): 5.3 (the orchestrator identity), 5.11 (the results, links, and the app moving states with a guard still to choose), 6.4 (`AB#<id>` alone; the app per org for the project's repos only; the guard), 11.1's 0.13 row, 15.1, C.7 and a 14.4 row.
- **The clean-up, at the same word:** 3418 to 3420 set to Removed by the identity; the credential `boards-probe-orch` and the repo `boards-probe` deleted and read back gone. The app `getai-factory-orchestrator` and its ADO entry are kept for 2552. **Deleting the repo also removed the Azure Boards app's install from `AI-Business-Solutions`**, and the project's connection now holds no repos (finding 20).

Decisions: the plan edits and the clean-up, at Boroon's word. Which guard keeps state changes to the orchestrator is not decided.

Files changed: `docs/plans/spike-0.13/` (new: `README.md`, `probe.yml`, `boards_probe.py`), `docs/sources/plan-v3.1.md` (5.3, 5.11, 6.4, 11.1, 14.4, 15.1, C.7), `docs/progress.md`, `docs/plans/schedule.md` (2448's row and a change line), `CLAUDE.md` (map rows).

Open items:
- **Boroon's holiday pull requests to `ai-factory-nwt` (from Fri 18 Dec) must say `AB#<id>` alone,** never `Fixes AB#<id>` or a state name before it, or the app moves the Northwind story to Done when the PR merges into `main` (finding 17). The guard for this (a gate check or a process rule) belongs with 2552, 2554 or 2560. **And before then, the app is installed again on `AI-Business-Solutions` for `ai-factory-nwt` only, and the connection given that repo** (portal steps, for 2552; finding 20).
- `tools/session_usage.py` run from a worktree looks only in the worktree's transcript folder, so it missed this session's second day. Pass `--root ~/.claude/projects/-Users-Local-VS-Code-10-overnight-ai-factory` (as here).

Next steps: none for 2448. **Done in ADO on 9 December 2026, at Boroon's word** ("mark 2448 Done"), on its start date. Next: 2554 on Fri 11 Dec.

Time and tokens (session `e70e889a`, measured before the last commit; also in 2448's body): active time 1 h 34 min (gaps over 10 minutes not counted), from 08 Dec 17:51 to 09 Dec 15:07 (UTC+11). Tokens: 133,155 output; 42,605,471 processed in all, of which 41,149,428 were cache reads. From 1 local transcript(s).

## Session 80, 2026-12-07, branch `claude/session-80-2427-spike-0-1`

Done (ADO 2427, spike 0.1, read only; nothing changed in Azure, GitHub or ADO):
- Read `CLAUDE.md`, this file, the schedule, ADO 2427 and its tasks 2428 to 2431, plan 9.1, 9.2 and the 0.1 row.
- Checked by `az` and `gh` what exists. Boroon has no Azure billing role, so billing profiles, credits and invoices are hidden from him. The credited subscription is probably "GET AI - BP C - AI Managed Services Operations" (`az` caches its old name, "GET AI - Operations - SPD Benefit"); "BP C" is Microsoft's label for the profile holding the Solutions Partner Azure credit and the GitHub Copilot credit (via Azure). Boroon is Owner of `rg-getai-factory-aue` only; the subscription has one Owner, a tenant admin account. GitHub's Azure validation app has had tenant-wide consent since 22 September 2026. The enterprise has no cost centres; whether it is billed through Azure has no API, and the browser pane is not signed in by SSO.
- Read GitHub's Azure billing and cost centre pages and Microsoft's partner credits page. A cost centre gets its own Azure subscription only if the enterprise is already billed through Azure, and only in the UI. AI credits follow the user, not the repository.
- Wrote `docs/plans/spike-0.1/README.md`: what exists, what the docs say, the seven steps left (code first; three UI steps where GitHub has no API, and one portal step because `az` cannot assign billing roles), and the proposed dates.
- **Boroon settled the rest the same day.** The enterprise is already billed through Azure, by a subscription with SPD credits, "GET AI - BP C - Azure & Github Copilot" (its ID in ADO 2427; not the one guessed). He has had Owner on it since the same day, and its billing property, read as him, is on the MCA billing account "Get AI Pty Ltd", billing profile "GET AI - BP C - Azure & Github Copilot", invoice section "PartnerBenefits". Its Cost Management, read as him, shows GitHub's meters (AI credits, seats, package storage) from 2 December 2026 and none before, all at AUD 0.00 so far; so November's GitHub usage was paid GitHub's usual way. GitHub's charges draw on the credits: he knows it for a fact. Other services may use the credits too, and GET AI has SPD credits on other subscriptions, about AUD 55,000 for the year. Once they run out, it pays cash. So the exit test is met at his word, not by an invoice read, and steps 2 to 7 are not needed.

Decisions:
- **A session's job ends when its story's acceptance criteria are met and recorded (Boroon, 7 December 2026).** Anything else it finds, including plan edits to match merged code, goes in this file as one open item, not as a question. The side session on `claude/rule-session-ends-at-acceptance` put it in `CLAUDE.md` first; the merge with `main` kept its wording.

Files changed: `docs/plans/spike-0.1/README.md` (new), `docs/progress.md`, `docs/plans/schedule.md` (2427's row and a change line), `CLAUDE.md` (a map row). `main` was merged into this branch before its pull request, keeping both sides in `progress.md` and `schedule.md`.

Open items (found along the way, not 2427's work):
- Plan 9.1, 9.2, 11.1 (the 0.1 row) and risk 29 are out of step with what Boroon settled on 7 December 2026: GitHub draws on SPD credits, the enterprise bills to an SPD credit subscription, credits are on several subscriptions (about AUD 55,000 a year), and cash follows when they run out. 9.2's Mode B row ("a separate profile with no credits", "its own cost centre tied to the cash subscription") and 11.1's test cost centre no longer match.

Next steps: none for 2427. **Done in ADO on 7 December 2026, at Boroon's word**, with tasks 2429 to 2431 closed as not needed; its dates are not changed (schedule marked).

## Session 79, 2026-12-07, branch `claude/session-79-2521-finish`

ADO 2521's last two tasks, on its due date. On the laptop, in its own worktree from `main` at `9952cb1`. Boroon asked for only what 2521 needs.

Checked first, reads only: `release` is at `0bef98a`. No run is queued or going on `ai-factory-nwt` or `ai-factory-gate-caller`. The only open gate pull request is Dependabot's 42.

Done:
- **2527, the three README choices.** Boroon took the recommended answer on each, and none needs a gate change:
  - **Org-level rulesets with the `factory = enabled` condition: confirmed.** They have been live since 30 November and cover only `ai-factory-nwt`.
  - **Force pushes on `integration`: kept allowed for now, to be decided with the release flow in Stage 3.** Plan V3.1 dropped V2.1's evening reset (the 21:47 kickoff in 5.5 has no reset). But `main` needs linear history, so after a squashed or rebased release pull request, `integration` may still need resetting to match `main`. Live now: allowed. `integration-gate` has no rule against them and is in Evaluate, and only `protected-paths` is enforced on that branch.
  - **No `*` line in CODEOWNERS: confirmed.** There is none in the gate's `templates/CODEOWNERS` or in `ai-factory-nwt`'s `.github/CODEOWNERS`.
  - Recorded in 2527's description (rev 2). **Closed** at his word (rev 3, Completed).
- **2528, the identity register check, moved to Stage 3** at his word. The live audit already fails on any App, bot, repository role, or team other than the two allowed. Only a machine account that is an ordinary user account gets through. The check belongs with the nightly preflight that runs the audit.
  - **Smallest version that fails closed (proposed, not built):** a list of allowed logins for each bypass team in `rulesets/org.json`. `audit` fails on a member not on the list, a missing or empty list, or members it cannot read. One gate pull request, with no new token.
  - 2528 is now under 2576 ("Execution workflow: lane lock and preflight"), retitled "Add an identity register check to the bypass audit" and tagged `stage-3` (rev 3). The first update kept `stage-1` next to `stage-3`, which was fixed straight away.
- **2521 is Done** at his word (rev 21, from Building). Of its tasks, 2522, 2523, 2524, 2526 and 2527 are Closed, 2525 is under 2539, and 2528 is under 2576. Its body has this session's time and tokens.
- **The schedule:** 2521's Finish Date in ADO had been Mon 7 Dec since revision 20 (3 December), but `schedule.md` still said Thu 3 Dec. The row now matches ADO and says Done.

Decisions (Boroon, 7 December 2026): the four answers above, each the recommended option. Then "Close both": 2527 Closed and 2521 Done. Then a working rule: a session's job ends when its story's acceptance criteria are met and recorded, and anything else it finds, including plan edits to match merged code, goes in this log as one open item, not as a question. This branch added it to `CLAUDE.md`, but pull request 100 had already put it on `main` in its own words, so the merge of `main` kept `main`'s wording and dropped this branch's copy.

Files changed: `docs/progress.md` and `docs/plans/schedule.md`. `main` was merged into this branch before its pull request, keeping both sides in `progress.md` and `schedule.md`. ADO: 2527 (description, Closed), 2528 (parent, title, tags, description) and 2521 (Done, time and tokens). No gate, ruleset, Azure or Dataverse change. The main plan is not changed.

Open items (one line each, not chased):
- The gate README's `integration-gate` bullet still says "Confirm with Boroon that the evening reset is still wanted". Change it in the next gate pull request that touches the README.
- Plan V3.1 does not say how `integration` stays in step with `main` after a release pull request (a reset or a merge back). Decide in Stage 3.

Next steps: Stage 2, from January (`docs/plans/schedule.md`). 2539 is Done (Session 78).

Time and tokens (session `daaabf2b`, measured before the commit; also in 2521's body): active time 0 h 14 min (gaps over 10 minutes not counted), from 07 Dec 13:06 to 07 Dec 13:20 (UTC+11). Tokens: 30,513 output; 8,540,258 processed in all, of which 8,270,290 were cache reads. From 1 local transcript(s).

## Session 81, 2026-12-07, branch `claude/session-81-2432-spike-0-7`
Done: **spike 0.7 (ADO 2432) is run, on old data only, and its exit test is met.** Record: `docs/plans/spike-0.7/README.md`.
- **The day:** 3 December 2026 (UTC), `AI-Business-Solutions/ai-factory-nwt`. Gate run 43232961 ran the two verifier sessions. The other two runs that day (43373731, 43373736) stopped at `locks`, before any AI job.
- **The sum:** 52.006750 credits (`nano_aiu` / 1e9 over 71 `chat` spans, from the two telemetry files in the run's `evidence` artifact).
- **The bill:** 52.00675 credits, the repository's one "Copilot AI Credits" row for that day. **0.000% off.** The CLI's own `totalNanoAiu` agrees too.
- **Subagents:** none ran, and the verifiers' 20 tools include none that starts one, so nothing was counted twice. The script sums `chat` spans only.
- So the CLI's cost from telemetry is the billed cost, not an estimate.

Decisions: **2432 is Done** (Boroon, 7 December 2026: "Yes, move to Done"), on its date. ADO and the schedule match.
Files changed: `docs/plans/spike-0.7/README.md` and `sum_nano_aiu.py` (new), `docs/progress.md`, `docs/plans/schedule.md` (2432's row), `CLAUDE.md` (one map row).
Open items:
- **Not answered:** whether a subagent's model calls show as `chat` spans, and whether the parent's `nano_aiu` includes them. Only matters if an agent gets a tool that starts subagents. A new run would cost about 5 to 15 AI credits (USD 0.05 to 0.15) plus a scratch repository. Not started.
- **Spike 0.6's proposed edit 5 needs narrowing:** the bill reconciles per day, organisation and repository, not per model. The by-model endpoint is organisation-wide and ignores `repository=` (spike 0.7 finding 1).
- `AI-Business-Solutions`' included seat credits seem to have run out on 2 December, so its gate usage is paid from 3 December [inference] (spike 0.7 finding 2).

Next steps: none for 2432.

Time and tokens (session `d59e8cd1`, measured before the commit; also in 2432's body): active time 0 h 13 min (gaps over 10 minutes not counted), from 07 Dec 13:06 to 07 Dec 13:19 (UTC+11). Tokens: 25,910 output; 5,178,900 processed in all, of which 4,997,015 were cache reads. From 1 local transcript(s).

## Side session (dashboard and sequencing), 2026-12-08, branch `claude/northwind-holiday-stories`
Done, at Boroon's word:
- **The help for Stage 2.** A second engineer joins Stage 2 for three days this week and next (name in ADO, not here, as this repo is public). He has Write on `GetAI-IP/factory-gates` and `factory-manifestos` and System Administrator in `factory-lane-1`. 2559, 2560 and 2566 (with tasks 2567 to 2569) carry full briefs and acceptance criteria, and 2566 a note from Boroon that it can start as soon as the earlier stories are done; no dates moved.
- **The project wiki** `getai-overnight-ai-factory.wiki` exists, with one page, "Starter brief for engineers joining the factory", linked from 2559, 2560 and 2566.
- **The Northwind holiday stories:** Feature 3412 and stories 3413 to 3417 (Fri 18 Dec to Mon 4 Jan), each with a brief and acceptance criteria, in the schedule and on the dashboard.
Files changed: `docs/plans/schedule.md`, `docs/progress.md`.
Open items: who builds and who writes the locked tests for each of 3413 to 3417 (they swap; the second engineer is available to Fri 18 Dec).
Next steps: 2448 (spike 0.13) on Wed 9 Dec.

## Side session (dashboard and sequencing), 2026-12-08, branch `claude/date-stages-3-4`
Done, at Boroon's word ("date Stage 3 and 4 stories and update the dashboard"): **26 Stage 3 and 4 stories dated in ADO** (`docs/plans/schedule.md`, "Stages 3 and 4"). Stage 3 runs Thu 14 Jan to its exit test on **Mon 8 to Tue 9 Mar** (nights Wed 3 to Fri 5 Mar); Stage 4 runs Wed 10 Mar to its exit test on **Mon 5 to Wed 7 Apr**. Off Tue 26 Jan, Fri 26 Mar and Mon 29 Mar. The dashboard's top line now names the next stage exit test, and its chart marks all three (`EXITS` in the page's script, as no exit test is an ADO story); its plan order follows the schedule.
Files changed: `docs/plans/schedule.md`, `docs/plans/progress-dashboard.md`, `docs/progress.md`.
Open items: 2604's ADO description still says `factory-holdout` is not created (it exists since 24 November 2026, empty); its history now says so.
Next steps: 2448 (spike 0.13) on Wed 9 Dec.

## Side session (dashboard and sequencing), 2026-12-08, branch `claude/close-3059-move-2465`
Done, at Boroon's word ("close 3059 and move 2465 to January"): **3059 Done** in ADO (rev 10, with a note); **2465 (spike 0.15) moved to Tue 19 Jan 2027** in ADO (rev 6), after 2460. Both read back.
Decisions: Stage 1 is over (2539 Done, 7 December); the remaining Stage 0 spikes run before the first build that needs them (plan 11.1), so none is needed to end Stage 1.
Files changed: `docs/plans/schedule.md` (2465's row and the change log), `docs/progress.md` (this entry and an open item for 3059's two after-2539 items).
Open items: 3059's two after-2539 items (in Open items).
Later the same day, at his word: **3106 moved to Wed 20 Jan** (ADO rev 7) and **2455 to Thu 21 Jan** (ADO rev 6). Nothing is scheduled for the rest of 2026.
Later again, at his word: **the holiday plan** (`docs/plans/schedule.md`, "Holiday plan"). Stage 2 runs Wed 9 Dec to its exit test on **Wed 6 Jan**, with spikes 0.4 (2457) and 0.16 (2455) before he is away (7 to 13 Jan), so Stage 3 starts Thu 14 Jan with 2572. 17 stories dated or moved in ADO; **2558 Done** (the internal project exists). Boroon's holiday pull requests make up the exit test's week of human PRs: from Fri 18 Dec, human PRs to `ai-factory-nwt` carrying `AB#<id>`.
The dashboard (same day, at his word): its top line now says Stage 1's exit test closed on Mon 7 Dec and counts the days to Stage 2's exit test on Wed 6 Jan (`STAGE2_EXIT` in the page's script, as that test has no ADO story); the chart's marker is Stage 2's exit test; and the plan order (`plan-order.json`) follows the holiday plan. `docs/plans/progress-dashboard.md` says so.
Next steps: 2448 (spike 0.13) on Wed 9 Dec. **Northwind's pull requests move states in `getai-overnight-ai-factory`** (Boroon, 8 December 2026, for 2559; recorded in its ADO history): no Northwind project of its own, so `projects/nwt/project.json` maps to the factory project, and the holiday pull requests carry `AB#<id>` of Northwind stories made there. Plan 6.4's one project per engagement is not edited; this is a pilot exception.

## Side session (dashboard and sequencing), 2026-12-07, branch `claude/rule-session-ends-at-acceptance`
Done: a new standing rule in `CLAUDE.md`, "How Boroon likes to work", in his words.
Decisions: **a session ends at its acceptance criteria** (Boroon, 7 December 2026). "A session's job ends when its story's acceptance criteria are met and recorded. Anything else it finds, including plan edits to match merged code, goes in progress as one open item, not as a question." Why: after 2539's criteria were met, its session kept asking for the 5.7 and B.1 plan edits.
Files changed: `CLAUDE.md`, `docs/progress.md`.
Open items: none from this session.
Next steps: plan catch-up edits (5.7 for gate PR 47, B.1 for gate PR 48) wait for a batch session Boroon chooses to start.

## Session 78, 2026-12-03 to 12-07, branch `claude/session-78-2539-locks-check-names`

ADO 2539, the Stage 1 exit test. On the laptop. Boroon's request (3 December): in one gate pull request from `release` at `1a90e08`, (1) the `locks` half of the blocked-edit test, (2) the check names (2525) and (3) the seven verifier choices marked as confirmed; show each change before writing it; check no gate run is going before a push; open the pull request and stop. Once it is merged and read back, ask whether the Merge Danger floor and the CODEOWNERS check should treat capital-letter paths as protected. The app was quit once mid-session, which wiped the scratchpad. The unpushed work was rebuilt with the same hashes in `~/factory-scratch/session-78/`, with a git bundle kept there.

Done:
- **The `locks` half of the blocked-edit test passed (3 December),** each live step at his word.
  - `LCP_LANES` was set to `fl1` on `ai-factory-nwt` (10:14 UTC).
  - Boroon's sign-in pushed two agent branches from `main` at `39e082d`. He is in both bypass teams, so the push ruleset did not apply to him, which stands in for "the ruleset off". `agent/fl1/2539-1` (`59b690c`) adds one line to `tests/acceptance/ui/ui-order-form-01.spec.ts`. `agent/fl1/2539-2` (`53a2259`) adds `scripts/seeded-edit.sh`; `scripts/**` was shown to be on the protected list first. Each push went through as a bypass of `protected-paths`, "Found 1 violation" (rule insights 8670686 and 8670691).
  - On pull requests 4 and 5, runs 43373731 and 43373736 called the gate at `release` `1a90e08`. `map lane` passed (`ALLOWED: fl1`). `protected paths and locked scenarios` failed with "An agent PR changed a protected path. Failing." and the one path. `build` passed, and `static`, `verify-in-test` and `danger` were skipped, so nothing reached Test and no AI session started. All six check names appeared from app 106, even for the skipped jobs. The runs also showed the project repo's `vars` reach the gate, which the gate README listed as untested.
  - Boroon closed both pull requests unmerged on 6 December, and both branches are gone. `LCP_LANES` was removed on 7 December and read back. `main` and `integration` (`8056437`) did not move.
- **Gate PR 47:** https://getai.ghe.com/GetAI-IP/factory-gates/pull/47, branch `gate-2539-check-names-locks`, `d516727` from `1a90e08`.
  - `make_rulesets.py`'s `GATE_CHECKS` lists the six `lcp-gate / <job name>` checks, and both branch rulesets pin them at app 106. `integration-gate` still adds `lane/drift` once its App has an ID. A new test in `test_caller.py` holds the pins to the workflow's and the caller's job names.
  - The README records the `locks` result (step 7, "Proven live", Callers), the seven verifier choices as confirmed, and finding 31.
  - 918 tests pass, the checks are clean, 3 hashed files changed (128 in all), and a copy broken 12 ways was caught each time. `self-test` passed (run 44045171, required).
  - **Merged by Boroon on 7 December** (`release` at `b2f4b8a`). Read back in a fresh clone: the tree equals the tested head, 918 tests pass, and the checks are clean.
- **Capitals (Boroon, 7 December): "Ignore case, only to raise" for the floor, and "Keep it, add a test" for CODEOWNERS.** **Gate PR 48:** https://getai.ghe.com/GetAI-IP/factory-gates/pull/48, branch `gate-2539-capitals`, `5e390cf` from `b2f4b8a`.
  - `merge_danger_floor.py` matches each path as spelt and ignoring case, and takes the higher row: a higher floor, then a stricter rung, then the row as spelt. `src/**` stays case sensitive. `docs/ADR/x` was 0 and `Tests/Acceptance/x` and `certs/x.PFX` were 3; all three are now 10. `Docs/x` and `Agents/x` stay unlisted at 3, `never`.
  - `danger-rules.yml` gets a comment only.
  - Four new tests. One holds that no path row with a higher floor has a looser rung. Another holds that every capital spelling of every protected sample has no CODEOWNERS owner, as on GitHub.
  - In the README: the Capitals bullets, finding 32, and the test count (it still said 907).
  - 922 tests pass, the checks are clean, 2 hashed files changed, and a copy broken 10 ways was caught each time. `self-test` passed.
  - **Merged by Boroon on 7 December** (`release` at `0bef98a`). Read back: 922 tests, the checks are clean, 128 hashed files.
- **Applied live at his word (7 December):** `main-gate` (55991) and `integration-gate` (55996), each with `apply --yes --only`, from `release` at `0bef98a`.
  - Read back: both pin the six checks at app 106, and both are still in Evaluate. Every field sent equals live.
  - `plan` still says `update` for these two, only because GitHub adds `allowed_merge_methods`, `require_extra_approval_for_unattributed_changes` and `required_reviewers`. The other two read `unchanged`. The bypass audit is clean.
  - Not yet seen: a pull request running through the new names.
- **ADO, at his word:** 2539 is in Building, with this session's notes and time and tokens (rev 39; the old body kept). 2525 is Closed (rev 2, reason Completed), with its answer. **Then 2539 is Done** (rev 40), with a closing note on what passed and the two points he accepted.
- **Plan edits, each shown first, at his word ("Yes, write them"):**
  - 5.7's `main-gate` and `integration-gate` bullets pin every gate job's check.
  - Appendix B.1 has a paragraph on capitals.
  - Two 14.4 rows: "The gate's check names" and "Capitals in path rules".
- **The exit test, checked against plan 11.2** (Stage 1), for Boroon to decide whether 2539 is Done. Every item has passed:

| Exit test item | Result | Evidence |
|---|---|---|
| A seeded edit blocked by the push ruleset | Passed | Run 2, 3 December: 128 blocks from outside both bypass teams (Session 76) |
| ...and, with the ruleset off, by `locks` | Passed | This session: runs 43373731 and 43373736 |
| A component with missing files fails the manifest check | Passed, by tests | `check_manifest.py` on a real export, broken 17 ways (2538); not a seeded live run |
| A spec with an open marker or no scenarios cannot become Factory Eligible | Passed, by tests | The spec check's fixtures (2544, Done); `locks` runs the check |
| A human PR runs the full gate in Test and posts evidence | Passed, with one red step | Run 43232961 on pull request 3, `release` at `ffffb94`: five jobs passed, both verifiers PASS, 36 files to Blob; `danger`'s merge policy red |
| 20 sessions mined | Passed | 2548, Done |

  Two things for him to accept first:
  - The merge policy step is red by design: a human merge needs an approval from `ai-factory-merge-reviewers`, and he cannot approve his own pull request.
  - The full run predates gate PRs 46 to 48, none of which changes the import, the tests or the verifiers. A re-run on pull request 3 is optional (about 12 minutes and 52 AI credits).

Decisions (Boroon):
- **3 December:**
  - Write items 2 and 3 as drafted.
  - Run the `locks` test, asking before each live step.
  - Show that `scripts/` is protected before pushing `agent/fl1/2539-2`.
  - Leave the ruleset apply and 5.7 until after the merge.
  - Set `LCP_LANES`; push both branches; open both pull requests.
- **6 December:** he closed both pull requests.
- **7 December:**
  - For gate PR 47: write the README record, push, and open the pull request. He merged it.
  - Capitals as above: write, push, and open gate PR 48. He merged it.
  - Apply both rulesets.
  - ADO: 2539 to Building with notes, and close 2525.
  - Write the 5.7 and B.1 edits.
  - "Yes, mark it Done": 2539 is Done, accepting the red merge policy step and the full run on the older gate.

Files changed: `docs/sources/plan-v3.1.md` (5.7, B.1, two 14.4 rows), `docs/progress.md`, `CLAUDE.md` (the plan and gate rows), `docs/plans/schedule.md` (2539's row and a dated note). Elsewhere:
- **`factory-gates`:** gate PRs 47 and 48, both merged.
- **`ai-factory-nwt`:** two scratch branches and pull requests 4 and 5, closed unmerged and gone; `LCP_LANES`, set and removed.
- **`AI-Business-Solutions`:** `main-gate` and `integration-gate` updated.
- **ADO:** 2539 (notes, then Done) and 2525 (Closed).
- No Azure or Dataverse change.

Open items:
- ~~Is 2539 Done?~~ Done at his word, 7 December 2026.
- Plan 5.7 is still out of date in two places (Open items above).
- The verifier set's no-spec case, before Stage 3 (unchanged).
- The three story drafts from Session 76 still wait for his review.
- A planning pull request for this branch only when he asks.

Next steps: Stage 2, from 2448 on Mon 11 Jan (`docs/plans/schedule.md`). The open items above.

Time and tokens (session `3aa35359`, the whole session up to these records, measured before the commit; 2539's body has an earlier reading, taken before the plan edits): active time 1 h 58 min (gaps over 10 minutes not counted), from 03 Dec 16:17 to 07 Dec 13:05 (UTC+11). Tokens: 180,548 output; 57,600,245 processed in all, of which 55,674,337 were cache reads. From 1 local transcript.

## Session 76, 2026-12-01 to 12-03, branches `claude/session-76-2526-protected-paths` and `claude/session-76-2526-ignore-case`

Task 2526 (under 2521): the subfolder gap in the live `protected-paths` push ruleset. On the laptop. The app title is "63. Stage 1 - Fix - Protected paths in subfolders (2526)". Session 74 started it, and it was moved to the top level. This session asked the session titled "64. Stage 1 - Fix - First gate run fixes (2539)" to take log Session 77. No reply was seen. The app was closed overnight, and the work went on on 2 December. Everything is in `docs/plans/protected-paths-2526/`.

Checked first: no one else had started this. `release` was still `9c0ed5b`, and the only open gate pull requests were Dependabot's 41 and 42. The live ruleset was unchanged since 30 November.

Done:
- **The evidence, checked again, reads only.** The live ruleset, rule insights for push 8354201 (it says only `fail` and `bypass`, with no count), GitHub's docs at the source, and a recount with Ruby 2.6.10's `File.fnmatch` on a fresh clone of `ai-factory-nwt`. Only the live patterns with `FNM_PATHNAME` and `FNM_DOTMATCH` give GitHub's count of 11. `/**/*` gives all 81. The count of 11 is from Session 74's record of GitHub's message, not seen again here. Strong evidence, not proof.
- **The gate fix, built and tested, not pushed:** local branch `gate-2526-protected-paths-subfolders`, commit `6620cf9`, from `release` at `9c0ed5b`, in a fresh clone in this session's scratch folder. A copy is in the shared notes folder as a git bundle. The list in `check_protected_paths.py` is unchanged. `make_rulesets.py` sends `/**/*` where it ends in `/**`, and its `check` now compares GitHub's matcher with the gate's on the same samples. The change also sends `ignored_file_paths: []`, adds `apply_rulesets.py --only`, and stops `plan` counting the bypass teams' order as a change. The gate README is corrected. Its old "never less" was wrong.
- **Checks:** 841 tests pass (28 new), 4 skipped by design, on Python 3.15 in a virtual environment outside the clone. That includes a live cross-check against Ruby. `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` are clean. **`scripts.sha256` is regenerated:** three hashed files changed, 119 in all. Broken on purpose 30 ways, each caught, and the unbroken copy passed.
- **The dry run, reads only:** `plan --only protected-paths` shows `update` for 56001 alone, and an apply would change only the 11 patterns. The mode, bypass teams, conditions and rule type stay the same. `apply` without `--yes` sent nothing.
- **Drafted, not built:** the live test plan, and three stories for Boroon to review (`story-drafts.md`). They are not in ADO.
- **3 December, each step at Boroon's word, asked separately:**
  - **Gate push and gate PR 44:** https://getai.ghe.com/GetAI-IP/factory-gates/pull/44, from `gate-2526-protected-paths-subfolders` (`6620cf9`), with no "bypassed rule" line on the push. `self-test` is green (run 43160271), and the PR is mergeable and linked to this session. Not merged.
  - **Seed push** (Boroon in both teams): the branch `2526-push-rule-test` in `ai-factory-nwt`, from `main` at `9607ccc`, 41 files. GitHub said "Bypassed rule violations ... Found 16 violations" (rule insights 8516136). **Ruby with both flags predicts exactly 16** for the old patterns, so this second count was seen first-hand.
  - **Boroon removed from both bypass teams by API**, then **run 1 (4 pushes)**, all as predicted. A file directly in `tests/acceptance/` was **blocked** (GH013, rule insights 8516211 `fail` from `protected-paths`). `tests/acceptance/ui/`, `.github/workflows/` and `.specify/presets/getai/.composed/` were **allowed** (8516216, 8516221, 8516231 `pass`). **So the gap is proven live from outside both bypass teams.** Then he was added back to both as maintainer, and it was read back.
  - The block message offers a link to request a bypass. Recorded for story 1, and nothing was requested.
  - `main`, the PR 3 branch and the ruleset did not change. The raw evidence is `live-evidence.jsonl` in the shared notes folder. `push_rule_test.py` (the runner, tested offline first) is in the plan folder.
  - **Gate PR 44 merged by Boroon** (`release` at `aaa139f`). It was read back in a fresh clone: the tree is the same as the tested head, 843 tests pass, and the checks are clean. **The apply, at his word:** `apply --yes --only protected-paths`, one `PUT` to 56001. Read back: the 11 patterns end in `/**/*`, the rest is unchanged, `plan` reads `unchanged`, the other three rulesets are untouched, and the audit is clean.
  - **Run 2, at his word (11:32 to 11:36):** sessions 61, 62 and 64 were held off `ai-factory-nwt` and then given the all-clear. The runner took him out of both teams, made 133 pushes, and added him back as maintainer (read back twice). **All 128 blocked cases were blocked by `protected-paths`** (GH013, tip unchanged, rule insights `fail` from that rule only, no permission refusal). That covers adds directly, in subfolders and in hidden folders, edits, deletes and moves, for every pattern, `.github/workflows/` included. **All 5 normal pushes were allowed.** **The 6 capital-letter variants were blocked too**, against the prediction: GitHub ignores case here. No other push to the repo happened during the run.
  - **Gate PR 43 merged first** (Session 77's first gate run fixes; Boroon chose that order, as Session 77 reported). `release` is at `05014e6`. PR 44 was rebased onto it locally (`b264de4`). The only conflict was the README findings list, so this change is now finding 25. The manifest was unchanged by the rebase. 843 tests pass and all 30 breaks are caught. At his word (two separate questions), the rebase was pushed with `--force-with-lease` and PR 44's description updated.
  - **The records:** `main` was merged into this branch, keeping both sides of the two conflicts (`progress.md` and `schedule.md`), and planning PR 95 was opened at his word: https://github.com/boroonmahanta/overnight-ai-factory/pull/95. **He merged it** at 12:53. So the rest below is on a new branch, `claude/session-76-2526-ignore-case`, from `main` at `91963e1`, and is not on `main` yet.
- **Later on 3 December, at his word:**
  - **Capitals: "Yes, both ignore case."** Built and tested on a new local gate branch, **`gate-2526-ignore-case`, commit `1dedcad`, from `release` at `ffffb94`** (after gate PR 45). **Not pushed.** A bundle copy is in the shared notes folder. `locks` matches with `re.IGNORECASE` through one function, `protected_matcher`, which `make_rulesets.py`'s parity check also uses. Our copy of GitHub's matcher folds A to Z only, as Ruby's `FNM_CASEFOLD` does: checked on Ruby 2.6.10, an accented e does not match its capital. Python folds more letters, so `locks` may block more than GitHub, never less. The parity check now runs every sample as written, in capitals, in small letters and capitalised. The recorded Ruby answers were recorded again with `FNM_CASEFOLD`: 3 of 270 changed, all capitals, and 8 rows were added. The sent patterns do not change, so the live ruleset needs no apply. Hashed files changed: `check_protected_paths.py` and `make_rulesets.py`; `scripts.sha256` regenerated (128 files). **917 tests pass** (907 on `release` plus 10 new), 4 skipped by design. The manifest, hash and rulesets checks are clean, and the manifest equals a fresh `make`. **Broken on purpose 13 more ways, each caught** by a test that checks what it broke, and the unbroken copy passed. The gate README has "Capitals", "Proven live" and finding 30.
  - **Not changed, on purpose:** the Merge Danger floor and the CODEOWNERS check still match case sensitively (`glob_to_regex` is unchanged). GitHub documents CODEOWNERS paths as case sensitive, so a capital-letter path has no code owner. Neither was tested for case.
  - **The scratch branch `2526-push-rule-test` is deleted** in `ai-factory-nwt`. Checked first: it was at `539ba51` and no pull request came from it. Then `DELETE`, HTTP 204. Read back: `main` (`c1d9a85`), `integration` and `2546-northwind-order-tests` are untouched. He said this once attempt 2 of session 61's gate run was over.
  - **The gate pull request waited** until Boroon said no gate run was going and Northwind's pull request 3 had merged. Then, each at his word and asked separately: the branch was pushed (no "bypassed rule" line), and **gate PR 46** opened: https://getai.ghe.com/GetAI-IP/factory-gates/pull/46. Before the push, a fresh clone of `1dedcad` passed all 917 tests and every check again. `self-test` passed (run 43255931) and showed as required. **Boroon merged it** (03:25 UTC, `release` at `1a90e08`). **Read back in a fresh clone:** the tree is the same as the tested head, 917 tests pass (4 skipped by design), and the manifest, hash (128 files) and rulesets checks are clean.
  - **2526's ADO description is corrected** (rev 2), as he asked: it said GitHub would block "a little more, never less", which was wrong. It now says what GitHub does, the fix, the live proof, the case change and what is not in the task. Proposed: Closed, since every part of the task is done and what is left belongs to 2539 or is a new choice. **At his word ("Close it, open PR"), 2526 is Closed** (rev 3, reason Completed).
  - `main` (pull requests 93 to 96) was merged into `claude/session-76-2526-ignore-case` with no conflicts.
  - **A slip in ADO, put right at once:** updating the time and tokens paragraph in 2521's body, a failed read left an empty value, and the update still ran, so **revision 17 blanked 2521's body** (02:28 UTC). Revision 18, a few minutes later, restored it from revision 16 with only that paragraph changed, and was read back equal. State and dates did not change. Revision 17 stays in the history. The fix for next time: one script with every step checked, and no shell substitution.

Decisions (Boroon, 1 December 2026, in one message):
1. "I approve preparing the fix: where a pattern sent to GitHub ends in /**, end it in /**/* instead. Confirm the evidence first, and tell me if you find a better fix. Keep one list of protected paths in the gate." No better fix was found.
2. 2539 must not pass until the live rule is proven from outside both bypass teams, by an identity that can push normal files. Every protected pattern is covered, with each blocked case in its own push. The cases are adds directly in the folder, in subfolders and in hidden folders, and edits, deletes and moves. Each must be shown to be blocked by `protected-paths`, not by missing permissions (`.github/workflows/` with care). Capitals are tried and brought to him. A normal file must be shown to push.
3. Plan those tests, and agree with him which session runs them. Ask separately before each gate push, pull request, ruleset apply and live test push. Never merge.
4. Draft three stories for review, not in ADO: night agents never use his sign-in or a bypass identity (with a day-session design); `locks` checks who made the change; the check name and enforcement while building alone.

Decisions (Boroon, 2 to 3 December 2026, each a separate question): push the gate branch; for the live tests, he steps out of both bypass teams (not a scratch App or a job token); this session runs them; one yes covers a whole listed run; open gate PR 44; the seed push; remove him from both teams; run 1; add him back as maintainer.

Decisions (Boroon, 3 December 2026): capitals option (a), "Yes, both ignore case"; build and test the gate branch, but do not open (or merge) its pull request until session 61 reports its new gate run; delete the scratch branch after attempt 2, which he then said was over; "Don't merge anything into `release`." Later: no gate run is going, so go ahead one step at a time; push the gate branch (yes); open the gate pull request (yes); he merged it; correct 2526's description and propose its state, without changing the state; ask before opening the planning pull request. Then: "Close it, open PR": set 2526 to Closed, open the planning pull request and stop; he merges it.

Also: he declined opening `getai.ghe.com` in the built-in browser. A permission prompt to read Session 74's raw transcript was cancelled when his message arrived, and it was not asked again.

Files changed: `docs/plans/protected-paths-2526/` (new: `README.md`, `story-drafts.md`, `push_rule_test.py`), `docs/progress.md`, `CLAUDE.md` (a map row), `docs/plans/schedule.md` (2521's row). In `factory-gates`, the branches and gate PRs 44 and 46, both merged by Boroon. In `ai-factory-nwt`, the scratch branch `2526-push-rule-test` only, now deleted. In `AI-Business-Solutions`, Boroon's membership of the two bypass teams, removed and restored. Beyond the one apply above, no ruleset, Azure or Dataverse change, and no ADO date change. ADO: time and tokens in 2521's body; 2526's description corrected and its state set to Closed, at his word.

Open items, all for Boroon:
- ~~Capitals~~: (a) chosen; gate PR 46, merged and read back.
- ~~2526's state~~: Closed at his word.
- ~~Delete the scratch branch~~: deleted on 3 December.
- Whether the Merge Danger floor and the CODEOWNERS check should treat capitals as protected too (not in this change).
- Review the three story drafts. ~~Correct 2526's description~~ (done, rev 2).
- The `locks` half of 2539's blocked-edit test (an agent branch, `LCP_LANES`) is still 2539's.

Next steps: Boroon's choices above. The push rule half of 2539's blocked-edit test has passed live. 2521 is due Thu 3 Dec and 2539 Fri 4 Dec.

Time and tokens (session `352e7a7c`, up to gate PR 46's read-back, 2526's description and these records, measured before the commit; also in 2521's body): active time 2 h 42 min (gaps over 10 minutes not counted), from 01 Dec 17:01 to 03 Dec 15:57 (UTC+11). Tokens: 289,685 output; 75,184,159 processed in all, of which 72,647,041 were cache reads. From 1 local transcript.

## Session 77, 2026-12-01 to 12-03, branch `claude/session-77-2539-first-run-fixes`

The first gate run fixes, for ADO 2539. On the laptop. The app title is "64. Stage 1 - Fix - First gate run fixes (2539)". Session 74 proposed it, and Boroon started it on 1 December. It was nested, so it was moved to the top level. It has its own worktree, from `main` at `e21eeeb`. The gate, the caller and `ai-factory-nwt` were read in fresh clones. The app was quit on 1 December partway through the reading; the session carried on on 2 December. Session 76 ("63. Stage 1 - Fix - Protected paths in subfolders (2526)") started at the same moment and took log number 76. **Finished: Boroon merged gate PR 43 (https://getai.ghe.com/GetAI-IP/factory-gates/pull/43), and `release` is read back clean at `05014e6`.** Boroon also merged the caller's matching change, `AI-Business-Solutions/ai-factory-gate-caller` pull request 1 (https://getai.ghe.com/AI-Business-Solutions/ai-factory-gate-caller/pull/1), and its `main` is read back at `bcae784`. The plan is edited to match. The next run (43168866) installed Northwind in `factory-test` with `--activate-plugins`.

Checked first (2 December): `release` was still `9c0ed5b` and the caller `ee88cf9`. Run 42618941 was the only gate run, and pull request 3's head was still `58555ef`. Session 75 had pushed no gate branch. Boroon had chosen to move AC-4 out of pull request 3 ("Yes, move AC-4", in Session 74), so Session 74 is preparing that change and will push it only after this fix merges, at his word.

**What stopped the run** (job 116052706's log and annotations, read in full): `github/codeql-action/upload-sarif` 4.39.3 failed with "Resource not accessible by integration", naming GitHub's "get a workflow run" API. It also logged that `checkout_path: pr` "does not appear to be a git repository", as information only. The evidence artifact asked for 400 days and got "Using 90 instead". The job token had `contents: read`, `copilot-requests: write`, `metadata: read` and `security-events: write`, and no `actions`.

Decisions (Boroon, 2 December 2026, all as recommended, in one set of four questions):
1. **The SARIF upload: "Remove it".** The step and `security-events: write` go from `verify-in-test` and from the caller template. `checker_gate.py` already decides, and the SARIF stays in `evidence/`. Keeping the upload would need `actions: read` (GitHub's SARIF example: "only required for workflows in private repositories") and GitHub Code Security on every project repo, USD 30 per active committer a month (github.com/security/plans, no date on the page). Not hidden with `continue-on-error`.
2. **`--activate-plugins`: "Add it now",** in both modes. AC-4 has left pull request 3, but the next run is Northwind's first install in `factory-test`, so it is added before that.
3. **Retention: "Set 90".** The evidence artifact keeps 90 days, the project repo's limit. The Blob copy is the record (400 days for `nwt`). No GitHub setting was changed. A repo admin or org owner can raise the limit to 400 under Settings, Actions, General.
4. **Merge order: "This fix first".** Session 75's verifier and Session 76's protected paths update onto it, and the later one regenerates `scripts.sha256` if both changed it. Both sessions were sent a note.
5. **The gate push: "Yes, push the branch"**, asked on its own.
6. **The gate pull request: "Yes, open it"**, asked on its own, after Boroon was sent its title and body.

What Microsoft's documents say about `--activate-plugins` (read 2 December 2026):
- `pac`'s help: "Activate plug-ins and workflows on the solution". It is the import's `PublishWorkflows`, "whether any processes (workflows) included in the solution should be activated after they are imported". `StageAndUpgrade` has the same setting, so an upgrade with the flag turns a workflow on too.
- Power Automate: it applies to classic workflows only. Cloud flows go back to their exported state if their connection references get connections, and an update leaves an existing flow's state alone.
- Power Apps: the same option turns on plug-in steps that come in turned off, and it is on by default in the portal's import.
- **Not documented:** a classic workflow's state after an install without the flag; whether an upgrade without it keeps an earlier state; whether a workflow that fails to turn on fails the import; whether a workflow saved as a draft in the source is turned on.
- Northwind has four classic background workflows, all on in the source, and no plug-ins, cloud flows or connection references. Session 48 imported it into the lane with the flag, and all four were on. The order workflow sets the status only when the sample-data status field holds a value, so it does not change orders typed in the app (AC-1 to AC-3).

**Done, in `GetAI-IP/factory-gates`,** branch `gate-2539-first-run-fixes`, one commit, `217c7ba`, from `release` at `9c0ed5b`:
- `lcp-gate.yml`, `verify-in-test` only: the upload step and `security-events: write` are gone; the import adds `--activate-plugins` in both modes; the evidence artifact asks for 90 days. No verifier step changed.
- `templates/caller/lcp-gate.yml`: `security-events: write` is gone, so the caller still grants exactly what the gate's jobs ask for. It is hashed, so `scripts.sha256` is regenerated.
- `tests/test_workflow.py`: two new tests (no code scanning upload or `security-events` anywhere, with the SARIF in `evidence/`; every artifact kept 1 to 90 days, the evidence 90, after the Blob copy) and two changed (the checker step, and the import run with a stand-in `pac` in both modes, which must pass `--activate-plugins` once in each). `test_caller.py` needed no change.
- The README: a section "The first gate run fixes (ADO 2539)", findings 23 and 24, and the lines that described the upload.
- Checked with Python 3.15 in `~/.venvs/factory-gates`, after deleting Finder's files: 815 tests pass (4 skipped by design), and `manifest.py verify`, the hash check and `make_rulesets.py check` are clean. The import step's own shell with a stand-in `pac` gives `--activate-plugins --async` for an install and `--activate-plugins --stage-and-upgrade --async` for an upgrade, and fails a bad mode before `pac` runs.
- Proved by breaking a copy 17 ways, the manifest made again in each copy except the last: the flag dropped, only in one mode (each way), misspelt, twice, or with a second import; the upload back in two places; `security-events` back in the gate, left in the caller, or in another job; the evidence at 400 days, with no retention, or as text; another upload at 91 days; the checker step allowed to fail; the caller changed with a stale manifest. All 17 were caught, and the unbroken copy passed.
- **Pushed** on 2 December (no "bypassed rule" line; read back at `217c7ba`). **Gate PR 43 opened** on 3 December. `self-test` passed, it is the one required check on `release`, and the pull request merges cleanly. Its hashed file came with a new `scripts.sha256` and `self-test` is green, so no "regenerate the manifest first" prompt was needed.

**After the merge** (3 December 2026):
- **Boroon merged gate PR 43** (merge commit `05014e6`). Read back in a fresh clone: its tree is the same as the tested head `217c7ba`; 815 tests pass (4 skipped by design); `manifest.py verify`, the hash check and `make_rulesets.py check` are clean; 119 hashed files, one changed (the caller template). Sessions 75 and 76 were told it merges first.
- **How the next run gets the new `release`** (GitHub's "Reusing workflow configurations"): "Re-running all jobs in a workflow will use the reusable workflow from the specified reference", but "Re-running failed jobs or a specific job in a workflow will use the reusable workflow from the same commit SHA of the first attempt". So "Re-run failed jobs" on run 42618941 would stop at the upload again. A re-run keeps the run's commit, so it would still hold AC-4.
- Decisions (Boroon, 3 December 2026, all as recommended): **the next run starts with Session 74's AC-4 push** ("AC-4 push"), after he reconfirms the spec and approves that push there; **Session 74 reports on it** ("Session 74"); **the caller push** ("Yes, push it") and **the caller pull request** ("Yes, open it"), asked separately; **the plan edits** ("Yes, edit the plan"). Session 74 was sent the first two answers, and that its own asks (the spec and the push) are still to come.
- That run will be Northwind's first install in `factory-test`. The UI tests should fail until the test user gets "Northwind Orders User" after the install, which stops the run before the verifier sessions [inference]. After the role and Session 75's verifier, "Re-run all jobs" on that run would test the upgrade mode, with both flags.
- **The caller change:** branch `gate-2539-drop-security-events`, commit `5b6ba24`, from the new template (the live caller was the old template, byte for byte). Pushed (no "bypassed rule" line; read back), with no run started: the caller runs only on pull requests. **Pull request 1 opened.** Its own `lcp-gate` run (43163566) failed at `map`, at the gate reader token step ("The 'client-id' ... input must be set"), as expected: the caller repo has no gate reader settings (gate README, "Callers"). It ran the new gate with the new caller, and started cleanly. **Boroon merged it** (merge commit `bcae784`). Read back in a fresh clone: the caller's two files equal `templates/caller/` on `release` at `05014e6`, byte for byte, and no `security-events` is left.
- **The next run, read only here (Session 74 reports on it):** run 43168866 on pull request 3 (head `9b8025d`, Session 74's AC-4 push) called the gate at `05014e6`. `map`, `locks`, `build` and `static` passed. In `verify-in-test`, the checker passed, the question answered `install`, and the import, with `--activate-plugins` and no `--stage-and-upgrade`, printed "Solution Imported successfully": **Northwind's first install in `factory-test` worked.** The locked scenarios and the app lookup passed too. The Playwright suite failed, which stopped the job before the verifier sessions (no AI session started); the test user does not have "Northwind Orders User" yet. No upload step ran, and there was no retention warning.
- **The plan, edited at Boroon's word:** Appendix A's `verify-in-test` (no `security-events` and no upload step, `--activate-plugins` on the import, 90 days for the evidence artifact, with the gate's comments); 5.7's job table; 7.2's Actions copy (90 days, the Blob copy the record); the 3060 row in 14.4, which said 400 days matched the Actions copy; and a new 14.4 row, "The first gate run fixes". Checked: the job's permissions and the three changed steps and their comments match `release`, apart from the action pins.

Tested in a gate job (run 43168866): the run with no upload step, the 90-day artifact, and the first install with `--activate-plugins`. **Still not tested:** whether the four workflows are on in Test after it (not read here: this session made no Dataverse call); an upgrade with both flags (spike 0.10 upgraded without `--activate-plugins`); the UI tests passing, which need the test user's role; the verifiers (Session 75's gate PR 45, merged on 3 December after run 43168866, so not in that run); and `danger`.

Files changed here: `docs/progress.md`, `docs/sources/plan-v3.1.md` (5.7, 7.2, 14.4, Appendix A), `CLAUDE.md` (the plan row, the gate row, the plan map's line numbers and its 14.4 and Appendix A notes). The schedule is not changed: no story finished and no date moved. No GitHub, Azure or Dataverse setting was changed, and no ADO state or date. No gate run on `ai-factory-nwt` was started, rerun or cancelled (the only run this session started is the caller pull request's own), and pull request 3 was not touched. ADO: 2539's body gains this session's summary and its time and tokens.

Open items, for Boroon:
- **Give the test user "Northwind Orders User"** now that run 43168866 has installed Northwind. Session 74 reports on that run and owns the next steps on pull request 3.
- Check that Northwind's four workflows are on in `factory-test` (not read here).
- Dependabot's gate PR 41 (`upload-sarif` 4.39.5) has nothing left to update. It was not touched.
- A question, not a proposed edit: should production imports (plan 5.15, as `getai-<proj>-deploy`) also use `--activate-plugins`, so Test and production match?

Time and tokens (session `78f0878a`, measured before the last commit; also in 2539's body): active time 1 h 02 min (gaps over 10 minutes not counted), from 01 Dec 17:01 to 03 Dec 11:07 (UTC+11). Tokens: 135,479 output; 40,554,214 processed in all, of which 38,660,821 were cache reads. From 1 local transcript. This includes the subagent that read GitHub's documents.

## Session 75, 2026-12-01 to 12-03, branches `claude/session-75-2539-verifier-set` and `claude/session-75-2539-verifier-plan-edits`

The verifier set for ADO 2539, approved by Boroon on 30 November 2026 (Session 71). On the laptop. The app title is "62. Stage 1 - Build - Gate verifier (2539)". Session 71 (app title 59) started it, and it was already at the top level. It has its own worktree. This branch was made from `origin/main` at `e21eeeb`, with no tracking. The gate was changed in a fresh clone. **Gate PR 45**, https://getai.ghe.com/GetAI-IP/factory-gates/pull/45, opened on 3 December 2026 at Boroon's word ("rebase onto the new `release`, regenerate `scripts.sha256`, open the gate pull request and wait for `self-test` to go green. Then merge it"), from the gate branch `gate-2539-verifier-set` at `d0ba495`, on `release` at `aaa139f` (after gate PR 44). `self-test` passed on that head (run 43191821, 1 min 19 s) and GitHub showed it as required; `scripts.sha256` changed with the hashed files, so no "regenerate the manifest first" was needed. **Merged on 3 December 2026, 00:33 UTC, at his word** (merge commit, `release` at `ffffb94`, its tree the same as the tested head `d0ba495`), and read back in a fresh clone: 907 tests, 4 skipped by design, manifest, hash and rulesets checks clean, 128 hashed files, `pending-scripts.txt` 2. No AI call was made, and nothing ran in a gate job.

Checked first: `release` was `9c0ed5b`, with no other gate branch, and only Dependabot's gate PRs 41 and 42 open, so no one had started the set. On 3 December, gate PR 43 (the first gate run fixes, Session 77, app title 64) was open, and Boroon wanted it merged first. Session 77 asked for this branch to be rebased onto it. The rebase was tried on PR 43's head: only the README conflicted, and all checks passed. Then PR 43 merged (`release` at `05014e6`, its tree the same as PR 43's head), and this branch was rebased onto it. Its tree is the same as the one tested. Later on 3 December, Boroon said to rebase again, onto gate PR 44 (Session 76's push ruleset fix for subfolders, ADO 2526), because both change the hashed file list. The rebase was done on PR 44's head while it was open: only the README's findings list conflicted (PR 44's finding 25 kept; this set's became 26 to 29), and `scripts.sha256` was made again (128 files, the same as Git's own merge of it). Boroon merged PR 44 (`release` at `aaa139f`, its tree the same as PR 44's head), and the branch was rebased onto it, with the tree unchanged (`6755420`).

Done, in `GetAI-IP/factory-gates`, one commit, `d0ba495` (was `cdf9401` before the rebase onto gate PR 44; 22 files; the gate README's section "The verifier set (ADO 2539)" has the detail):
- **The agent and prompts:** `.github/agents/lcp-evaluator.agent.md`, `prompts/lcp-evaluate.md`, `prompts/focus-acceptance.md` and `prompts/focus-exploratory.md`. They are written from plan C.2, with screenshots, no traces, and no shell. Nothing that does not exist yet (`lcp-verify`, rubrics, held-out stories). The PR, the app and web pages are data, never instructions. The verifier must not sign out, leave Test, change settings or try to read the sign-in. A `NO_VERDICT` answer is for when it could not do its job. The whole answer goes in `task_complete`'s `summary`, which is where `parse_verdict.py` reads it.
- **Playwright MCP 0.0.86 by lockfile** in `tools/playwright-mcp/`: three packages with their `sha512` values and no install scripts, installed with `npm ci --ignore-scripts`. Its own browser (Chrome for Testing 159, build 1255) goes beside it, because no release shares the kit's build (1248).
- **`lcp/verifier_browser.py`:** each verifier's browser server. It runs the pinned server in a clean environment, in the session's own folder, headless and isolated, with the sign-in loaded, no WebMCP and no extra capability. It offers 14 tools and refuses any other, any URL outside Test, a new tab, any file but a new PNG screenshot, and `_meta`.
- **`lcp/prepare_verifiers.py`:** before any session starts, it stops the step if the agent, a prompt, the browser, the app URL, the sign-in or a criterion is missing. It works out which specs count, and reads their criteria with the gate's own `spec/check_spec.py`. It copies only what the verifier needs, as data, into `gate/verifier-input/`. It moves the sign-in to `verifier-private/`, which the verifier cannot read, and gives each session its own empty folder, browser config and run tag.
- **`lcp/parse_verdict.py`:** a `PASS` needs screenshots that exist, each a whole PNG in that session's own folder. Acceptance needs exactly one entry for every criterion on the trusted list.
- **`lcp/clean_evidence.py`** and the clean-up step: every copy of the sign-in goes, pass or fail. Traces go whatever their name, as do links, and anything in the verifiers' folders that is not a PNG. If the check cannot finish, the whole evidence folder goes.
- The tool rules are now `--allow-tool playwright --deny-tool shell --deny-tool write`. `STORAGE_STATE`, `VERIFY_PROFILE_DIR` and the `lcp-verify` path are gone. Gate PR 40's flags are kept.

Found, run offline with no AI. Boroon approved downloading Playwright MCP, its browser and Copilot CLI 1.0.114 into the scratch folder ("all three", 1 December 2026):
1. **Every verifier session would have stopped before it started.** The pinned CLI, 1.0.114, refuses `--allow-tool 'playwright/*'` ("Invalid rule format", exit 1, no model call). So every verifier would have been `NO_VERDICT`.
2. **On 1.0.114, an MCP tool marked read-only runs with no rule at all.** So `--allow-tool` cannot be the list of what runs.
3. **`browser_navigate` can run page code.** Playwright MCP 0.0.86 runs a `javascript:` URL in the signed-in page, and the code could fetch the app as the test user. `data:` and `chrome:` pages open too. `file:` and `view-source:file:` are blocked.
4. **Traces are never named `trace.zip`.** The `.network` file held the made-up session cookie.
5. The browser server got the CLI's environment, including the variables that request the job's OIDC token.
6. A screenshot the verifier names goes in the client's folder unless the server is started with `--ignore-roots`.
7. The CLI describes `task_complete`'s `summary` as "a summary of what was accomplished", so the agent file says to put the whole answer there.
8. The verifier can read `gate/` and the system temp folder, and not the private folder, the PR, the evidence or `/etc` (on the pin, with a stand-in model).

Tested:
- **The real pinned CLI, server and browser together, in the verifier step's own shell, with two sessions at once.** Only the model's replies, the site, its address in the browser config, and the sign-in were stand-ins. It took 8 seconds. Every forbidden action was refused, and the cookie was only in the private folder. A criterion left out, a missing screenshot, and a `PASS` with no browser each became `NO_VERDICT`.
- **907 tests pass** on the final tree (4 skipped by design), with gate PRs 43 and 44: 64 more than `release` before the set (879 before the rebase onto PR 44). The manifest (128 files), hash and rulesets checks are clean. The new tests also ran on Python 3.9.
- **175 deliberate breaks in copies.** 171 were caught. Two weak tests, a test whose file name matched its message, and one break that was not done properly were fixed, and then all four were caught. One break made its test hang, so the tests now have time limits. On 3 December all 175 ran again on the rebased commit `cdf9401`, and all 175 were caught, with no test left waiting. They were not run again after the rebase onto gate PR 44, which changes none of the files they break.
- **The prepare script on the real Northwind branch** (`ai-factory-nwt`, `2546-northwind-order-tests`, read only in a scratch copy, then deleted): it found the spec and its four criteria. **AC-4 is now out of that spec:** Northwind pull request 3 at `9b8025d` lists AC-1 to AC-3, and says AC-4 moves with its scenario to the later pull request (read only, 3 December 2026).

**AC-4: settled (Boroon, 3 December 2026: "we chose to move it out, and that's done"), option 1 below.** A `PASS` needs a screenshot for every criterion (his rule of 30 November). AC-4 starts from a new order with the sample-data status "Shipped". `nwind_sampledataorderstatus` is on no form or view, and there is no editable grid, so the verifier cannot check it in the app. It would answer `NO_VERDICT`, and the gate would fail there. Session 61 (DG9, log 74) found this too. Its spec says AC-4's evidence is its scenario result. It was told by message and a note in the shared folder, and was asked to change nothing on that word. The options:
1. Move AC-4 and its scenario to the later pull request (recommended here and by Session 74).
2. Put the field on the order form, which is a change to the solution.
3. Let a passed scenario count for a criterion the app cannot show. This relaxes the rule of 30 November, and needs a gate change.

Choices for Boroon in the gate README, "The verifier set": which specs count (a human PR's changed specs; an agent PR's own); the browser check as a script; every criterion needs a screenshot; screenshots only in the browser folders; `NO_VERDICT` as the verifier's own answer; a project with no UI suite cannot pass the verifiers; no evidence kept when the clean-up check cannot finish.

Not tested: any of it in a gate job, so also not the server's and browser's install on the runner; a real model, and so the prompts; the CLI's rules on Linux; two verifiers sharing the real sign-in (spike 0.16, ADO 2455, Thu 10 Dec); where a link in the app leads; what a compromised package could read as the job's user.

Plan edits this needed: Appendix A's `verify-in-test` (the install, the verifier step and the clean-up); 5.7's trusted-script list (`prepare_verifiers.py`, `verifier_browser.py`, `clean_evidence.py`); 5.9's click-through paragraph (Playwright MCP behind the gate's check; no `lcp-verify`, rubrics or held-out stories yet; the verifier's inputs; `NO_VERDICT`); C.2 (the tools by name, no shell, the output format with `screenshots` and `NO_VERDICT`, the answer in `task_complete`); B.3 (a `PASS` needs screenshots that exist); 8.2 (Playwright MCP now pinned); and a 14.4 row for these decisions. **Made later on 3 December, at Boroon's word (below).**

Files changed: `CLAUDE.md` (the gate row), `docs/progress.md`, `docs/plans/schedule.md`, `docs/component-register.md` (a Playwright MCP row), `docs/plans/spike-0.11/README.md` (the trace note). The main plan is not changed. In `GetAI-IP/factory-gates`, the new branch only. ADO: a comment on 2539. Nothing changed in Azure, Dataverse, Entra, GitHub settings, rulesets or `ai-factory-nwt`. The scratch downloads and probe folders are deleted.

**Files that could clash:** Sessions 74, 76 and 77 have records on their own branches, not on `main` when this was written. All change `docs/progress.md` (the top of the log and the exit test list). Sessions 74 and 77 probably also change `docs/plans/schedule.md` (the Tue 1 to Thu 3 rows) and `CLAUDE.md` (the gate row). Session 74 changes the Spec Kit row of `docs/component-register.md`, and this branch adds a row below Playwright's. If two change the same place, keep both sides. (All four reached `main` by planning pull requests 93 to 96, merged by Boroon on 3 December 2026.)

**3 December 2026, later: the plan edits are made, and the seven choices are confirmed.** Branch `claude/session-75-2539-verifier-plan-edits`, made from `main` at `c06168a` after planning pull request 93 (this session's records) merged. Boroon asked for the plan edits, each shown before it was written, and based on what run 43232961 showed, not only on what was expected. He also asked for the seven choices in plain words with a recommendation, and no gate change while app title 63 changes the gate (the case fix). He saw the full draft diff and said: "Yes, all of it. Write the edits as drafted."
- **The seven choices in the gate README are confirmed as written.** None needs a gate change now. The no-spec case in choice 1 is to be decided before Stage 3 (an open item, at his word). The README still lists them as "to confirm"; that changes in a later gate change.
- **What run 43232961 showed, read from its job log** (read only): Playwright MCP and its Chromium (Chrome for Testing 159, build 1255) installed on the runner (the whole install step, with pac and Copilot CLI, took 56 s). `prepare_verifiers.py` found 3 criteria. **Two verifiers ran at once on the one real sign-in**, and both passed in under 3 minutes. The clean-up deleted 8 files in the browser folders that were not screenshots and found no trace; 15 screenshots and 36 files in all reached Blob. From Session 74's report: about 52 AI credits, and at least five tagged test orders left in `factory-test`.
- **The plan is edited** (`docs/sources/plan-v3.1.md`):
  - **5.7:** the jobs table names the verifier sessions; `prepare_verifiers.py`, `verifier_browser.py` and `clean_evidence.py` join the trusted scripts; the manifest covers the two lockfiles.
  - **5.9:** the click-through paragraph is rewritten: the gate's browser check and why it is a script, no shell or file writes, what the verifier gets, screenshots only, a screenshot for every criterion (so AC-4 moved to 3282), `NO_VERDICT`, the test data it leaves, and the first run's results. The parallel sessions sentence loses "[untested]", and says the regression focus has no prompt yet. The verdicts table gains a `NO_VERDICT` row.
  - **8.2:** Playwright MCP is pinned by lockfile; `verifier_browser.py` is thin glue.
  - **B.3:** "Verifier finding without evidence" becomes the `NO_VERDICT` row.
  - **C.2:** the gate's agent file at `ffffb94`, word for word, after a short intro.
  - **Appendix A's `verify-in-test`:** the install, the verifier step and the clean-up, with gate PR 40's lines for this job (Node `22.x`, no `COPILOT_OTEL_ENABLED`, one telemetry file per session, `--model` and `--disable-builtin-mcps`). Compared line by line, it matches `release` at `ffffb94` apart from comments, pins and the org names; gate PR 46 (`release` at `1a90e08`, merged later the same day) does not change the workflow. One comment differs on purpose: two verifiers on one sign-in passed in run 43232961. `danger` is not changed (an open item).
  - **14.4:** a row, "The verifier set".
- **`CLAUDE.md`:** the plan row, the gate row (the choices confirmed), the Appendix A row and the line table.
- Not pushed, and no pull request: "Don't open the pull request until I say. 63's planning pull request goes first, then you update from main."

Open items, for Boroon:
- Decide the no-spec case (choice 1) before Stage 3.
- Appendix A's `danger`: gate PR 40's lines and the team reader token.
- The gate README's choices still say "to confirm": change in a later gate change.

- **Then, at his word** ("PR 97 is merged. Update your branch from main now, keeping both sides of any conflicts ... open your planning pull request. Stop there and I'll merge it."): `main` at `e638e38` (Session 76's pull request 97, the case fix's records) was merged into this branch. One conflict, `CLAUDE.md`'s gate row, kept both sides. The branch was pushed and its planning pull request opened. Boroon merges it.

Next steps: Boroon merges this branch's planning pull request. After 63's case fix, Boroon will ask about 2539's leftovers: the `locks` half of the blocked-edit test, and the check names (2525). 2539 is still Fri 4 Dec.

Time and tokens (session `3e934b75`, the whole session, up to the plan edits and the merge of `main`; this replaces the earlier line, so do not add them; measured before the last commit; also in a comment on 2539): active time 2 h 41 min (gaps over 10 minutes not counted), from 01 Dec 14:44 to 03 Dec 16:12 (UTC+11). Tokens: 373,669 output; 93,634,301 processed in all, of which 90,739,893 were cache reads. From 1 local transcript.

## Session 74, 2026-12-01 to 12-03, branch `claude/session-74-2546-northwind-pr-content`

DG9 (ADO 2546): the content of the human pull request for the first gate run. On the laptop. The app title is "61. Stage 1 - Build - Northwind PR content (DG9, 2546)". Session 72 started this session. It was nested, so it was moved to the top level. It has its own worktree, from `main` at `e21eeeb`. `ai-factory-nwt`, `factory-gates` and `factory-manifestos` were read in fresh clones. **The content is pushed** as `2546-northwind-order-tests` in `AI-Business-Solutions/ai-factory-nwt` (head `58555ef`), at Boroon's word. Boroon reviewed it and ticked both checklists first. Pull request 3 is open, at Boroon's word: https://getai.ghe.com/AI-Business-Solutions/ai-factory-nwt/pull/3. It started the first gate run, which **failed before the import**. This run did not install Northwind in `factory-test`. The fix has its own proposed session.

Checked first: no one else had started DG9. `ai-factory-nwt` had only `main` (`c1d9a85`) and `integration` (`8056437`), no open pull request and no Actions run. The gate's `release` was `9c0ed5b`.

Decisions (Boroon, 1 December 2026; the first four were as recommended):
1. **Content:** "Four tests, no src/". The accessibility test comes in a later pull request.
2. **Scenarios:** "You own them". Boroon approves each expected result, reviews the files and ticks both checklists before the push. The merge locks them. The spec says there is no independent approver. If `src/` changes later, the tests get their own earlier pull request.
3. **Base branch:** "main".
4. **Spec Kit:** "Same PR, own commit". This also approved downloading 41 Python packages from PyPI (10.8 MB) into a scratch environment. They were installed by their hashes.
5. **The spec and its four expected results:** "Yes, confirmed", after being sent the spec, both checklists and the four tests. This does not cover the ticks, the push or the pull request.
6. **The checklists:** Boroon ticked all 32 items with one command. Only the ticks changed.
7. **The push:** "Yes, push the branch", asked separately. It does not cover the pull request.
8. **The pull request:** "Open now, Claude watches", asked separately, after Boroon was sent its exact text. This session reports each job's result. It does not rerun, cancel or fix anything unless Boroon says so. The other answers offered were for Boroon to watch it, to wait for the import fix, and not to open it yet.

Done, in a fresh clone of `ai-factory-nwt`, on the branch `2546-northwind-order-tests` (head `58555ef`, from `main` at `c1d9a85`). A copy is saved as `2546-northwind-order-tests.bundle` in the shared notes folder on the laptop:
- **Commit `9099132`, Spec Kit 1.4.3:** 71 files in `.specify/` and `.github/skills/`, installed the way `factory-manifestos` `spec-kit/README.md` says. Spec Kit itself came from the wheel in pip's cache, built from the pinned commit `980b3d0`. The spec check is the same as the gate's copy, byte for byte. The `--dev` install made one skill a symbolic link. It is now a real file with the same content, and the `--dev` cache is removed.
- **Commit `858375c`, the content:** `specs/2546-northwind-orders/` (the spec and both checklists, unticked then) and four tests. Nothing under `src/` changes.
- **Commit `9bdf3cd`:** one line in the spec records Boroon's confirmation.
- **Commit `58555ef`:** Boroon's 32 ticks, and nothing else.

| Criterion | What must be true | Test |
|---|---|---|
| AC-1 | A new order keeps the typed number and notes when it is opened again | `ui-order-form-01` |
| AC-2 | An order saved without a number gets one of four or more digits | `api-order-number-01` |
| AC-3 | Searching for an order's number lists only that order, and it opens | `ui-order-grid-01` |
| AC-4 | An order with the sample-data status "Shipped" gets the status Shipped within five minutes | `wf-order-status-shipped-01` |

Changes from the examples, after checking them against `src/` and Microsoft's documents:
- **The order date was in the wrong format.** `nwind_orderdate` shows only a date, but its behaviour is "user local". Microsoft says the Web API then treats it as a date and time. The example sends only a date, which Dataverse may refuse [inference]. The test sends `${today}T00:00:00Z`.
- **The form test types with key presses and Tab.** The toolkit's README says `fill()` alone does not update the form's data. The test checks that data before it saves, tags the order straight after, then opens it again to check both values. The example never checked the notes.

Checked offline, with the gate's own scripts from `release` at `9c0ed5b`, called as `lcp-gate.yml` calls them (Python 3.15, pac 2.15.1):
- **All 21 steps pass on `58555ef`.** Before Boroon ticked the checklists, only the spec check failed, because of the 32 unticked items.
- **What the gate works out:** lane `none`, 0 export-diff findings, pre-floor 10 and two verifiers (acceptance and exploratory).
- **UI tests:** the kit was installed in a copy with `npm ci --offline`. The tests type-check (our own check, not a gate step), and `--list` finds both.
- **Names:** every table, column and workflow ID in the tests is in `src/`. The gate does not compare a test's criteria with the spec's map, so that was checked separately. They agree.
- **26 deliberate breaks in copies, all caught,** and the unbroken control passed. 24 were caught by the gate's scripts, and two by the type check.
- **All 78 changed files match the gate's list of protected paths** (18 under `.github/skills/`, 53 under `.specify/`, 3 under `specs/` and 4 under `tests/`). GitHub's push rule counted far fewer. See below.

**Not tested before the pull request:** anything against Dataverse, a browser or a gate job. So not the Save command's name, the search results list, the order date format or the workflow's state after import.

**The push, 1 December, 16:29 (UTC+11):** it used Boroon's sign-in, by name, with the branch and commit checked in the same command. GitHub printed "Bypassed rule violations", and its rule insights say `bypass` for `protected-paths` (56001, push 8354201). `main` (`c1d9a85`) and `integration` (`8056437`) did not change. No run started.

**The first gate run, 1 December, 16:33:11 to 16:36:19 (UTC+11), a day early: it failed.** Run 42618941, attempt 1, https://getai.ghe.com/AI-Business-Solutions/ai-factory-nwt/actions/runs/42618941. Nothing was rerun, cancelled or fixed.

| Check name on GitHub | Result |
|---|---|
| `lcp-gate / map lane` | Passed, 8 s |
| `lcp-gate / protected paths and locked scenarios` | Passed, 9 s (the spec check too) |
| `lcp-gate / generators, drift and pack (PR code, no credentials)` | Passed, 28 s |
| `lcp-gate / trusted manifest check, export-diff plan and lints (no Dataverse credentials)` | Passed, 13 s |
| `lcp-gate / import into Test, locked and held-out scenarios, evaluator` | **Failed, 2 min 11 s, at the SARIF upload** |
| `lcp-gate / merge danger (deterministic floor, review agent may only raise)` | Skipped |

- **Evaluate starts the gate.** The run started 11 seconds after the pull request opened, by the commands' own clocks. A look at about nine seconds found none. The caller used `lcp-gate.yml@release` at `9c0ed5b`.
- **Check names (2525):** the table has all six. The app is `github-actions`. None is called just `lcp-gate`, the name both branch rulesets pin. 2525 is still New.
- **Worked for the first time:** the Test identity signed in with pac and Azure by GitHub OIDC, so the credential's subject (`ai-factory-nwt-lcp-test`) is right. The solution checker took 36 s on pac 2.15.1, wrote its report and found nothing. The Test identity copied five evidence files to Blob, to `nwt/gate/nwt-20261201-none-lcp_evaluator-1/42618941-1/`.
- **What stopped it:** `github/codeql-action/upload-sarif` failed with "Resource not accessible by integration", naming GitHub's "get a workflow run" API. GitHub's SARIF example gives `actions: read` as "only required for workflows in private repositories". Neither the gate nor its caller grants it, and a called workflow cannot have more permissions than its caller. So the caller needs it too.
- **Probably the next failure:** GitHub says private repos need Code Security for code scanning, and it is disabled on `ai-factory-nwt`. So `actions: read` alone will probably not be enough [inference]. Its price was not checked. `checker_gate.py` already decides whether the checker passes, and its SARIF is kept as evidence. Also, the upload step said its `checkout_path: pr` "does not appear to be a git repository". That did not stop it.
- **Not reached:** the import, the scenarios, the app lookup, the UI tests, the pre-floor and the verifiers. So **this run did not install Northwind in `factory-test`**, and the role cannot be assigned yet. No AI session started, so no AI credits were used. The storage state clean-up passed.
- **GitHub keeps its evidence copy for 90 days, not 400.** The repo's limit is 90 days ("Using 90 instead"), so it expires on 1 March 2027. The Blob rule is still 400 days. Boroon was told 400 days before the pull request was opened, and that is true only of the Blob copy.
- **The app's CI watch stayed off.** It uses the Auto-fix switch, which Boroon has not asked for. The run was read while the records were being written, and it finished in that time.

**The live `protected-paths` ruleset probably misses files in subfolders** (task 2526, due Thu 3 Dec). **This is a security gap, and it affects 2539's blocked-edit test:**
- GitHub counted **11** violations in this push. It listed 10, and none was in a subfolder. Every commit was counted, so a file changed twice counts twice.
- If `/**` at the end of a pattern covers only files directly in that folder, the four commits have exactly 11 violations. If it also covers subfolders, as the gate's list reads it, they have 81.
- Ruby's `File.fnmatch` agrees, with folders kept separate and hidden files included. With the live patterns it finds exactly 11 violations, in 8 of the 78 files. With `/**/*` in place of each trailing `/**`, it finds all 81, in all 78 files. That this is how GitHub matches is an inference.
- So 70 of the 78 files seem to have no push protection. These include `tests/acceptance/ui/` and `api/`, `.github/skills/` and the vendored spec check. The same pattern covers other folders, such as `.github/workflows/`, so they probably have the same gap [inference].
- GitHub's documents use `test/demo/**/*` to protect a whole folder. They do not say what a pattern ending in `/**` covers. They say `*` does not match `/`, but that example is about branch names.
- 2526 and the gate README say any difference would block "a little more", "never less". This push shows the opposite. `make_rulesets.py` sends the gate's list to GitHub unchanged.
- The gate's `locks` job still covers subfolders for agent branches, because it uses its own matcher. It skips human branches.
- This is strong evidence from one push, not proof. The proof is a push to a subfolder from outside both bypass teams. If the blocked edit in 2539 goes in `tests/acceptance/ui/`, the push rule will probably not stop it.
- **Not changed:** the ruleset, the gate and 2526. A fix needs a gate change and Boroon's word to apply it.
- **Correction:** before the push, Boroon was told that all 78 files match `protected-paths`. That used the gate's matcher, not GitHub's.

**Later on 1 December: the verifier, AC-4 and this pull request.** Session 75 ("62. Stage 1 - Build - Gate verifier (2539)") is building the verifier that Session 71 planned. It sent this session a note, and had pushed nothing to the gate when this was written. The note is `session-75-verifier-note-for-dg9.md`, in the laptop's shared notes. This session has changed nothing in the pull request because of it.
- **AC-4:** Session 75 also found, from the source, that the verifier cannot check it in the app. If it follows its instructions, it would answer `NO_VERDICT`, and the gate would fail there. AC-1 to AC-3 look possible in the app, but this has not been run. Its new script found all four criteria on the branch.
- **The options, for Boroon:** (1) take AC-4 out of this pull request, (2) add the field to the order form, or (3) let a passed scenario count when the app cannot show a criterion, which relaxes the rule of 30 November. Session 75 recommends (1). So does this session: move AC-4 and its scenario together to the later pull request that has the accessibility test. The trade-off is that no workflow scenario runs in the exit test. Option 3 is worth a decision before the first project whose logic does not show in an app.
- **Tested on throwaway copies:** all 21 offline steps pass with AC-4 and its scenario removed. They also pass with only AC-4 removed, so the gate does not notice a scenario that names a missing criterion. That is why both should move.
- **If Boroon chooses (1):** this session edits the spec, then Boroon reconfirms it and checks the ticks again. The push needs a new yes, and would probably start another gate run. So push only after the SARIF upload fix has merged.
- **Keep the spec in this pull request until the verifier has run.** Session 75 says the verifier counts only specs that the pull request changes. If the spec were merged first, there would be no criteria and the step would stop. So do not merge pull request 3 yet.

Found, not fixed (each is outside this pull request):
- **Northwind's workflow may be off in Test** [inference]. The gate imports without `--activate-plugins`. Microsoft says the setting behind that flag turns workflows on after an import, but not what happens without it. Session 48 used the flag in the lane, and the workflows were on. If the workflow is off, AC-4's test fails. That needs a gate change, so it was not worked around. The import never ran, so the first install can still include the flag.
- **A verifier cannot check AC-4 in the app.** Its input, `nwind_sampledataorderstatus`, is on no Orders form. Session 71's agreed rule wants a screenshot for every criterion in the acceptance focus. The spec says AC-4's evidence is its scenario result.
- **The accessibility test will probably fail at first** [inference]. Its baseline of platform faults is empty, and only a gate pull request can fill it.
- **The shared examples need the same fixes:** the date in the `factory-manifestos` example, and its rule for date-only columns in `locked-scenarios.md`, which should go by behaviour, not format. Also how the gate kit's form example types.
- **In `factory-manifestos`:** the two GET AI checklists still show `__SPECKIT_COMMAND_IMPLEMENT__`. This branch's copies say `/speckit-implement`. Its README does not say that `--dev` makes a symbolic link.
- **In `ai-factory-nwt`:** `.specify/memory/constitution.md` is Spec Kit's blank template, and there is no `coding-standards.md` or `glossary.md`.

Files changed: `CLAUDE.md` (the gate row), `docs/progress.md`, `docs/plans/schedule.md`, `docs/plans/stage-1-day-gate-plan.md` (DG9), `docs/component-register.md` (the Spec Kit row). The main plan is not changed. In `ai-factory-nwt`, only the new branch and pull request 3. The gate run writes to `factory-test` and the evidence storage. This session changed no GitHub, Azure or Dataverse settings, and no ADO state or date. It proposed two sessions, and neither had started when this was written: "64. Stage 1 - Fix - First gate run fixes (2539)" and "63. Stage 1 - Fix - Protected paths in subfolders (2526)". The first replaced two earlier cards, and the second replaced one with the same title, because the old ones had a title number already in use, the wrong verifier session, or both. It also sent Session 71 a note about AC-4. ADO: 2546's body and a comment on 2539, with no state or date changes.

Open items, all for Boroon:
- **AC-4:** choose one of the three options above. Session 75 is asking too, so one answer is enough. **Settled 1 and 3 December:** moved out, then to its own story, 3282.
- **Do not merge pull request 3** until the verifier has run on it. **Met 3 December:** the verifiers ran in run 43232961. Boroon merges it.
- **First: start "64. Stage 1 - Fix - First gate run fixes (2539)".** Every gate run will stop at the SARIF upload until it is fixed. Northwind's first install can then include `--activate-plugins`. After the fix merges, Boroon decides about the rerun. Session 74 does not rerun anything.
- **Rerun, at Boroon's word ("Re-run all jobs" on run 43168866; "Never use 'Re-run failed jobs'"):** sent on 3 December at 11:42:12 (UTC+11) through GitHub's endpoint for re-running every job (`POST .../actions/runs/43168866/rerun`, HTTP 201), after checking that attempt 1 was complete and pull request 3 was still at `9b8025d`. **Attempt 2 uses `release` at `ffffb94`**, the newest gate. Since attempt 1, gate PR 44 (protected paths in subfolders) and gate PR 45 (the verifier set) had merged. So a rerun of all jobs does pick up the new `release`, as Session 77 said. Its result is in the 3 December section below.
- **Done:** the test user has "Northwind Orders User" (exit test item 6). Boroon assigned it on 3 December 2026, after run 43168866, with `pac admin assign-user` (pac reported "Successfully assigned"; not read back by the Web API). Next: decide when to run again. Use "Re-run all jobs", and wait for the verifier set if the verifiers should run.
- Decide about the ruleset gap (2526) before 2539's blocked-edit test. The fix has its own proposed session. **Fixed by Session 76** (gate PR 44, applied 3 December).
- 2546 will probably miss its Wed 2 Dec date. DG9 is done only when its tests pass in `factory-test`. Before that, the upload fix must merge, a run must install Northwind, and the test user must get its role. A run after that can test the UI. The accessibility test comes later still. **Done Thu 3 Dec**, a day after its Finish Date, which was not moved (below).

**3 December 2026: AC-4 moved out, and the next gate run.**
- **AC-4:** Boroon chose to move it out on 1 December ("Yes, move AC-4"). The edit made then did not run, because its permission prompt closed first. It was made on 3 December instead, as commit `2ea1f13`. AC-4 and its scenario, `wf-order-status-shipped-01`, move together to the later pull request that has the accessibility test. The spec lost User Story 3 and every line that was only for it. A new Clarifications answer records the move. His 1 December confirmation was taken out until he confirmed this version, and his 32 ticks were not touched.
- **Gate PR 43 had merged** (Session 77, "64. Stage 1 - Fix - First gate run fixes (2539)"; `release` at `05014e6`). It removes the SARIF upload, imports with `--activate-plugins` in both modes, and keeps GitHub's evidence copy for 90 days. Session 77 passed on Boroon's answers from its own session: the next run on pull request 3 starts with this session's push, and this session reports on it. It also warned never to use "Re-run failed jobs" on run 42618941, because GitHub says that reuses the first attempt's workflow commit.
- **Boroon's answers, 3 December, asked together:** "Yes, confirmed" (the spec without AC-4, his ticks still standing) and "Yes, push it" (the push, and the new title and text for pull request 3). Commit `9b8025d` adds "Confirmed shared understanding: Boroon, 2026-12-03" in a new Clarifications session.
- **Checked offline first,** against `release` at `05014e6`: all 21 steps pass on `2ea1f13` and on `9b8025d`, and the UI tests type-check and list. The pre-floor is 10 (77 protected paths), with two verifiers and 0 export findings.
- **The push, 10:23 (UTC+11):** from `58555ef` to `9b8025d`, by name, with the pull request's state, the remote head and the commit checked in the same command. GitHub printed "Bypassed rule violations" and listed **3**: the deleted scenario, and the spec once for each of the two commits. It did not list the edited `tests/acceptance/api/api-order-number-01.yaml`. That is a second, separate sign of the subfolder gap (2526). Pull request 3 is now titled "Northwind orders: the first spec and three locked tests (ADO 2546)", with the new text.
- **The second gate run, 43168866, 10:23:30 to 10:37:53 (UTC+11): it failed at the UI tests, as expected. Northwind is now installed in `factory-test`.** https://getai.ghe.com/AI-Business-Solutions/ai-factory-nwt/actions/runs/43168866. Attempt 1, with the gate at `05014e6`. Boroon asked for this report ("report on run 43168866 but don't push, don't rerun, and don't merge pull request 3"). Nothing was pushed, rerun, cancelled or merged.

| Check name on GitHub | Result |
|---|---|
| `lcp-gate / map lane` | Passed, 8 s |
| `lcp-gate / protected paths and locked scenarios` | Passed, 9 s (the spec check too) |
| `lcp-gate / generators, drift and pack (PR code, no credentials)` | Passed, 30 s |
| `lcp-gate / trusted manifest check, export-diff plan and lints (no Dataverse credentials)` | Passed, 11 s |
| `lcp-gate / import into Test, locked and held-out scenarios, evaluator` | **Failed, 13 min 29 s, at the UI tests** |
| `lcp-gate / merge danger (deterministic floor, review agent may only raise)` | Skipped |

- **Worked, mostly for the first time:**
  - The sign-ins worked again, and the checker found nothing (35 s).
  - **Northwind's first install into `factory-test`:** `solution_in_test.py` chose `install`, and the managed import with `--activate-plugins` took 7 min 25 s. It stays there.
  - **AC-2's test passed** (`api-order-number-01`, 2.2 s), and it deleted the order it made. This is `run_workflow.py`'s first live run against Dataverse.
  - **The app lookup worked:** `app_in_test.py` found `nwind_NorthwindOrdersModeldriven`, active and managed. Test's ID for it is in the run's evidence, not here.
  - **The test user's certificate sign-in passed** in the gate (45 s). The canvas sign-in was skipped, as the project has no canvas app.
  - The storage state was deleted, and 27 evidence files reached Blob, under `nwt/gate/nwt-20261202-none-lcp_evaluator-1/43168866-1/`. GitHub keeps its copy until 2 March 2027 (90 days).
- **Failed: both UI tests** (`ui-order-form-01` and `ui-order-grid-01`), each on its first try and on its retry. The screenshots show Dynamics 365's error page: "You don't have permissions to these records or something may be wrong with the site map." The app never opened. `ui-order-grid-01` then failed with `$P_CRM is not defined`, because it called `Xrm.WebApi` on that error page. The test user has Basic User only, and the app is shared with "Northwind Orders User" (and the two admin roles). So **the test user's missing role is the likely cause** [inference, as expected]. Whether the tests' own steps work is still untested.
- **Not reached:** the pre-floor, the verifiers and `danger`. No AI session started, so no AI credits were used.
- **Then:** Boroon assigned it on 3 December 2026, after run 43168866, with `pac admin assign-user` (pac reported "Successfully assigned"; not read back by the Web API). So the next run can test the UI. Still for Boroon: Then decide when to run again, and whether to wait for the verifier set (Session 75). Session 77 says "Re-run all jobs" uses the `release` of that time. The next import will be an upgrade at the same version, which spike 0.10 found works.
- **Attempt 2 of run 43168866, 11:42:12 to 11:53:42 (UTC+11), with `release` at `ffffb94`: AC-2 and AC-3 passed. AC-1's UI test failed, because it looks for the Save command by a name that is too short.** Boroon asked for "Re-run all jobs" and then for this report ("Check the run"). Nothing was pushed, rerun again, cancelled or merged.

| Check name on GitHub | Result |
|---|---|
| `lcp-gate / map lane` | Passed, 7 s |
| `lcp-gate / protected paths and locked scenarios` | Passed, 8 s |
| `lcp-gate / generators, drift and pack (PR code, no credentials)` | Passed, 26 s |
| `lcp-gate / trusted manifest check, export-diff plan and lints (no Dataverse credentials)` | Passed, 10 s |
| `lcp-gate / import into Test, locked and held-out scenarios, evaluator` | **Failed, 9 min 12 s, at AC-1's UI test** |
| `lcp-gate / merge danger (deterministic floor, review agent may only raise)` | Skipped |

- **Worked:**
  - The checker found nothing again (35 s).
  - **The first upgrade:** `solution_in_test.py` chose `upgrade`, from 1.0.0.6 to the same version, and the import took 1 min 31 s.
  - **AC-2 passed again** (1.6 s), and deleted its order.
  - The test user's certificate sign-in passed (34 s). Entra went to the certificate by itself.
  - **AC-3 passed, the first UI test to pass in the gate** (`ui-order-grid-01`, 37 s). As the test user, it opened the app, searched the Orders list for a made-up order number, saw only that order and opened it. So the role Boroon assigned works.
  - No trace was found in the evidence. 19 files reached Blob, under `nwt/gate/nwt-20261203-none-lcp_evaluator-2/43168866-2/`.
- **Failed: AC-1** (`ui-order-form-01`), on its first try and on its retry. Each time the test typed the order number and notes, and the form's data held both. It then waited 60 s for a command named exactly "Save (CTRL+S)" and stopped. The page's snapshot shows the command's full name is "Save (CTRL+S) Save this Order.". Its description is part of its name, so an exact match on "Save (CTRL+S)" never finds it. **This answers the spec's open question,** and it is a fault in the test, not in Northwind. The order was never saved, so no row was left [inference].
- **Not reached:** the held-out set, the pre-floor, the verifiers and `danger`. No AI session started, so no AI credits were used. **The verifiers have still not run on pull request 3.**
- **The fix, pushed at Boroon's word ("yes, fix it, run the offline checks, then push"):** commit `ccc2b31` on pull request 3. `ui-order-form-01.spec.ts` now looks for "Save (CTRL+S) Save this Order.", and its header says what the first run found. The spec answers its open question, and its testability contract gives the full name. His confirmation and 32 ticks stand, as the change is a looked-up fact.
  - **Checked offline first,** against `release` at `ffffb94`: all 21 steps pass (lane `none`, 0 export findings, pre-floor 10 from 77 protected paths, two verifiers). Gate PR 45's `prepare_verifiers.py` functions, called directly, find the one spec folder and its criteria AC-1 to AC-3. The UI tests type-check and list with the kit.
  - **The push, 13:08 (UTC+11):** from `9b8025d` to `ccc2b31`, with the pull request's state, the remote head and the clean tree checked in the same command. GitHub printed "Bypassed rule violations" and listed **2**: the spec and `tests/acceptance/ui/ui-order-form-01.spec.ts`. **A file in a subfolder is now listed, so Session 76's fix (gate PR 44) works on a live push.**
  - **The third gate run, 43232961,** started at 13:08:56 (UTC+11): https://getai.ghe.com/AI-Business-Solutions/ai-factory-nwt/actions/runs/43232961. Its result is below.
- **The third gate run, 43232961, 13:08:56 to 13:20:30 (UTC+11), attempt 1, on `ccc2b31`, with `release` at `ffffb94`: every test and both AI verifiers passed. Only `danger`'s last step failed, as expected.** Boroon asked for this report ("Check the run"). Nothing was pushed, rerun, cancelled or merged.

| Check name on GitHub | Result |
|---|---|
| `lcp-gate / map lane` | Passed, 8 s |
| `lcp-gate / protected paths and locked scenarios` | Passed, 9 s |
| `lcp-gate / generators, drift and pack (PR code, no credentials)` | Passed, 29 s |
| `lcp-gate / trusted manifest check, export-diff plan and lints (no Dataverse credentials)` | Passed, 10 s |
| `lcp-gate / import into Test, locked and held-out scenarios, evaluator` | **Passed, 10 min 1 s** |
| `lcp-gate / merge danger (deterministic floor, review agent may only raise)` | **Failed at its last step, the merge policy, as expected** |
| `merge-danger` (posted by `danger`'s combine step) | Neutral: "Merge Danger 10 (high, two-way door)" |

- **`verify-in-test`, step by step:**
  - The checker found nothing (36 s). The import was an upgrade at the same version, 1.0.0.6 (1 min 42 s).
  - **AC-2 passed** (1.6 s, 1 row deleted).
  - **All three locked UI tests passed, first try, no retry** (2.8 min in all): the test user's sign-in (32 s), **AC-1** (`ui-order-form-01`, 94 s; the steps after Save ran for the first time) and **AC-3** (`ui-order-grid-01`, 36 s).
  - The held-out set and Copilot Studio steps were skipped, as the project has neither.
  - **The pre-floor was 10, so two verifiers ran, the gate's first AI sessions** (gate PR 45, Session 75). `prepare_verifiers.py` found 3 criteria in `specs/2546-northwind-orders`. **acceptance: PASS** (61 s), with a screenshot for each criterion. **exploratory: PASS** (2 min 51 s), with 15 screenshots of other things it tried. `parse_verdict.py`: strictest verdict PASS. `verdict_gate.py`: "Verdict gate passed: checker, locked and held-out cases, and every verifier."
  - **AI credits, by the CLI's own count:** about 17.2 (acceptance) and 34.8 (exploratory), so about 52 in all, or about USD 0.52 at USD 0.01 a credit. Each session counted one premium request. Not checked against the billing API.
  - The storage state was deleted, no trace was found, and 36 evidence files reached Blob under `nwt/gate/nwt-20261203-none-lcp_evaluator-1/43232961-1/`.
- **`danger`:**
  - The floor is 10: 77 protected paths, plus 1 for more than 25 changed files, held at 10.
  - **The two AI reviews did not run**: "No prompt provided", because `prompts/lcp-review.md`, `review-standards.md` and `review-spec.md` do not exist. That is expected: the review agent and its prompts are 2592 (Stage 3). The combine scored each as "no review", which never lowers the score or allows auto-merge, so no credits were used.
  - **The merge policy failed, as expected:** "Human merge required: score 10, class at L1", waiting for an approving review from `ai-factory-merge-reviewers`. Authors cannot approve their own pull requests, and `main-gate` is in Evaluate, so this should not block Boroon's merge.
- **What the verifiers left in `factory-test`:** by their own notes, at least five test orders (numbers 7731, 1003, 1004, 1005 and one with odd characters), with their run tag in Notes. This is by design: the agent may enter test data and tag it, and nothing in the gate deletes those orders. They will build up with each run. Not checked in Dataverse.
- **The verifiers' other notes,** none counted as a fault: Order Number holds 8 characters, so longer input is cut. Keyboard use was checked only in part (Ctrl+S saves, Tab moves). A "Fill forms faster with AI" dialog shows on the first form load. The console shows errors with no visible effect.
- **So DG9's three tests pass in `factory-test`,** and the human pull request has run the full gate with evidence (2539's first half). The verifier has run on pull request 3, so it no longer needs to stay open for that. The accessibility test and AC-4 are still to come in a later pull request.

**3 December 2026, later: 2546 is Done, and AC-4 and the accessibility test have their own story.**
- **Boroon's decision:** "Yes, new story. AC-4 and the accessibility test move to their own story, so 2546 can be Done - update from main, open planning pull request, and I merge it."
- **ADO 3282, new** (User Story, Proposed, parent 2542, tags `factory-build; lcp; session-74; stage-1`, priority 2, 2546 as its predecessor, no dates): "Northwind: AC-4 (sample order status) and the accessibility test, in their own pull request". Its body says what each part needs, and that Boroon must first choose how an AI verifier can check AC-4. The choices: add the column to an Orders form, let a passed scenario count when the app cannot show a criterion, or keep AC-4 off the verifier's list some other way. The scenario can be restored from `58555ef`. Work Size M, proposed.
- **ADO 2546 is Done** (from Building), with a note in its body. Its dates are not changed: it finished Thu 3 Dec, a day after its Finish Date, Wed 2 Dec. Pull request 3 is not merged: Boroon merges it.
- **This branch was updated from `main`** (at `91963e1`, after Sessions 75, 76 and 77's pull requests 93 to 95), keeping both sides: the gate row in `CLAUDE.md` (main's account of gate PRs 43 and 45, and this session's runs), the 2521 row and this week's table in `schedule.md` (main's 2521 row, which is newer), and the exit test list and session entries in this file (Sessions 76, 77 and 75 above this one).

Next steps: done on 3 December: AC-4 moved out and the next run started (above). Before that, the plan was: the first gate run fixes and the verifier set (Session 75; Session 71 planned it), both merged in an order Boroon agrees, then a run at Boroon's word. After a run installs Northwind, the test user's role, then another run. 2526's ruleset gap needs a decision before 2539's blocked-edit test. 2539 is still Fri 4 Dec.

Time and tokens (session `d39ee046`, up to the first gate run's result; measured before this commit; also in 2546's body): active time 0 h 49 min (gaps over 10 minutes not counted), from 01 Dec 11:20 to 01 Dec 16:44 (UTC+11). Tokens: 185,536 output; 40,829,369 processed in all, of which 39,116,836 were cache reads. From 1 local transcript. This includes the subagents that read web pages.

Time and tokens (session `d39ee046`, the whole session up to the second gate run's report on 3 December; this replaces the line above, so do not add them; measured before the last commit; also in 2546's body): active time 1 h 33 min (gaps over 10 minutes not counted), from 01 Dec 11:20 to 03 Dec 11:11 (UTC+11). Tokens: 254,344 output; 76,152,983 processed in all, of which 73,487,827 were cache reads. From 1 local transcript. This includes the subagents that read web pages.

Time and tokens (session `d39ee046`, the whole session up to the report on run 43232961; this replaces every line above, so do not add them; measured before the last commit; also in 2546's body): active time 2 h 08 min (gaps over 10 minutes not counted), from 01 Dec 11:20 to 03 Dec 13:37 (UTC+11). Tokens: 315,942 output; 108,686,251 processed in all, of which 105,726,658 were cache reads. From 1 local transcript. This includes the subagents that read web pages.

Time and tokens (session `d39ee046`, the whole session, up to the new story, 2546 Done and the planning pull request; this replaces every line above, so do not add them; measured before the merge commit; also in 2546's body): active time 2 h 16 min (gaps over 10 minutes not counted), from 01 Dec 11:20 to 03 Dec 13:46 (UTC+11). Tokens: 350,160 output; 119,417,753 processed in all, of which 116,360,788 were cache reads. From 1 local transcript. This includes the subagents that read web pages.

## Session 72, 2026-11-30 to 12-01, branch `claude/session-72-2539-copilot-step-fixes`

The Copilot step fixes from spike 0.6, for ADO 2539, in their own gate change. On the laptop; the app title is "60. Stage 1 - Build - Copilot step fixes (2539)". Session 71 started this session after Boroon chose "Separate session". It was already at the top level. It has its own worktree. The planning branch was made from `main` at `892bcf0`, then moved up to `4764d45` (Session 73) before its first commit. The gate was changed in a fresh clone. **Finished:** Boroon merged gate PR 40, and `release` is read back clean at `9c0ed5b`.

Done:
- **Checked first:** `release` was still `0f46ce4`, with no other branch and no open pull request, so no one else had started. Checked again before the push.
- **Gate branch `gate-2539-copilot-step-fixes`, head `448bd54`, from `release` at `0f46ce4`.** Three files change: `.github/workflows/lcp-gate.yml`, `README.md` and `tests/test_workflow.py`. No hashed file changes, so `scripts.sha256` does not change. In both `verify-in-test` and `danger`:
  1. **Node:** `22.x`, not `lts/*`. In the pinned `setup-node`'s code (read, not run), `lts/*` must read Node's version list from github.com. It tries three times, a few seconds apart, then the step fails. `22.x` looks in the runner's cache first, and can download from nodejs.org if that list fails. Node 22 meets all 42 Node ranges in the Playwright kit's lockfile and the only one in Copilot CLI's. The CLI's own packages name none (npm's metadata).
  2. **Telemetry:** each session has its own `COPILOT_OTEL_FILE_EXPORTER_PATH`: `evidence/otel-verifier-<focus>.jsonl` or `evidence/otel-review-<axis>.jsonl`, by full path. `COPILOT_OTEL_ENABLED` is gone: the path turns telemetry on by itself, and spike 0.6's file test did not set it. The attributes are kept, and content capture stays off.
  3. **Model:** `--model claude-sonnet-5.5` (plan 9.3).
  4. **Built-in MCP servers:** `--disable-builtin-mcps`. The CLI's help (1.0.116, on the laptop; the pin's was not read) names only `github-mcp-server` and `githubiq`. In spike 0.14 (1.0.113), servers passed with `--additional-mcp-config` still connected with the flag on. So it should not turn off Playwright MCP, when the verifier set adds it.
- **Gate PR 40**, https://getai.ghe.com/GetAI-IP/factory-gates/pull/40, opened at Boroon's word on 30 November 2026, from the branch above. Before opening it, `release`, the branch and the open pull requests were checked again, and nothing had moved. `self-test` shows as required there: the live rule's only check is `self-test`, from app 106. It passed on that head (run 42319916, with the same 813 tests), and GitHub says the pull request can be merged. The manifest does not need regenerating, as no hashed file changes. It was **merged by Boroon on 30 November 2026, 08:14 UTC**.
- **Read back on `release` at `9c0ed5b`, in a second fresh clone:** 813 tests pass (4 skipped by design), and the manifest, hash (119 files) and rulesets checks are clean. Its tree is the same as the tested head `448bd54`, only the three files changed since `0f46ce4`, and `pending-scripts.txt` still holds 2 scripts. No other gate pull request is open.
- **Found: a telemetry file's name can fail a good pull request.** `parse_verdict.py` takes any `verifier-*.jsonl` file as a verifier session. With a telemetry file named `verifier-acceptance-otel.jsonl`, a real `PASS` log came out as `NO_VERDICT`. The names used avoid this, and a test keeps it that way.
- **Two new tests.** One checks both `setup-node` steps and every Node range in the two lockfiles. The other runs each AI step's own shell with a stand-in `copilot`, then the real `parse_verdict.py`. **31 deliberate breaks in copies, all caught:** 5 for Node, 17 for telemetry, 4 for the model, 3 for the MCP flag, and 2 that cut the command short. The unbroken control copy passed. They ran before the last commit, which changes only the README.
- **Checks on the final files:** 813 tests pass (811 before; 4 skipped by design), and the manifest, hash (119 files) and rulesets checks are clean. The known random failure in `test_merge_policy.py` did not happen. No AI session was run, and no credits were used. From the CLI, only its version and help were read.

**Not tested:** any of it in a gate job. Also `claude-sonnet-5.5` in `AI-Business-Solutions` (spike 0.6 ran in `GetAI-IP`); if the CLI refuses the name there, each session should stop at once, which should give `NO_VERDICT` or "no review" [inference]. Also sessions in parallel with a telemetry file each (spike 0.16, 2455), and Playwright MCP with the new flag (the gate has none yet).

**`danger`'s telemetry: left for 2592 (Boroon, "Yes, open as is").** The job writes the files but uploads nothing, so they are lost with its review logs and `danger.json` (gate README finding 20). No upload step is added. The options put to him:
1. **Leave it for 2592 (recommended, and chosen).** The review's agent file does not exist until then, so its sessions should stop before any AI call [inference, from spike 0.6's "No such agent"]. 2539 should have no review telemetry to lose.
2. **Upload the files as a second artifact** at the end of `danger`, under its own name, kept for 400 days. It needs no new sign-in or permission, but it does not reach Blob, so it does not fully meet rule 16.
3. **Copy to Blob from `danger`.** Not recommended: it puts an Azure sign-in in the job where AI reads the pull request. The only identity set up for this now is the Test identity, a System Administrator in `factory-test`.
4. **A separate job copies the artifact to Blob.** It keeps that sign-in away from the AI, but needs option 2 first and an identity to write with. A separate writer is looked at again before the first client project.

For 2592, the recommendation is option 2, then option 4 once the writer is decided. He has not decided how 2592 should do it.

**Plan edits this needs, none made:**
- **Appendix A:** in `verify-in-test` and `danger`, remove `COPILOT_OTEL_ENABLED`, use `node-version: 22.x`, and add the telemetry file, `--model claude-sonnet-5.5` and `--disable-builtin-mcps` to both AI steps, with the gate's comments (spike 0.6, proposal 8). Plus a 14.4 row.
- **5.2:** always pass `--model` and `--disable-builtin-mcps` (part of proposal 3). Its other parts are about the night driver.
- **5.2 and 10.1:** never set `COPILOT_OTEL_ENABLED=true` alone, and use the file exporter until Application Insights exists (proposal 4). The gate's file names add the focus or axis, because sessions run in parallel.
- **7.2:** it says `COPILOT_OTEL_ENABLED=true`, Application Insights, and content capture on for factory runs. The gate uses the file exporter with content capture off. No spike 0.6 proposal covers this section, and whether capture stays off is Boroon's choice.
- **Not part of this:** proposal 7 (`shell` for `lcp-evaluator`) waits for `lcp-verify`. Proposals 1, 2, 5, 6 and 9 are about the spike's results, billing and open questions, not these steps.

Decisions (Boroon, 30 November 2026): "Separate session", for these fixes, given in Session 71. They come first, and the verifier set follows from the new `release`. Later the same day, asked "Open the gate pull request into `release`?": **"Yes, open as is"**. The other answer offered was "Add upload first". This covers opening gate PR 40 and leaving `danger`'s upload for 2592. It does not cover merging it or any plan edit. He then merged it himself ("Merged, read it back"). On 1 December 2026, asked "Open the planning pull request for these records?": **"Yes, open it"**. The other answer offered was "Plan edits first", so no plan edit is approved.

Files changed: `CLAUDE.md` (the gate, spike 0.6 and Appendix A rows), `docs/progress.md`, `docs/plans/schedule.md`, `docs/plans/spike-0.6/README.md`. The main plan is not changed. In `GetAI-IP/factory-gates`, gate PR 40's three files. ADO: a comment on 2539; its state and dates are not changed. Nothing changed in Azure, Dataverse, GitHub settings, rulesets or `ai-factory-nwt`.

Open items:
- **For Boroon:** pass `release` at `9c0ed5b` to Session 71, whose verifier set starts from it, and decide on the plan edits above. This branch's pull request into `main` was opened at his word on 1 December 2026, for him to merge. These records are not on `main` until then.
- **Two Dependabot pull requests opened in `factory-gates` on 30 November, after gate PR 40.** Both start from `9c0ed5b`. They were read only, not changed. Boroon's rule is that pins hold through the exit test, so both wait for the pin round (3106, Wed 9 Dec) unless he says otherwise:
  - **Gate PR 42** (Copilot CLI 1.0.114 to 1.0.116), https://getai.ghe.com/GetAI-IP/factory-gates/pull/42: **regenerate the manifest first.** It changes two hashed files (`tools/copilot/package.json` and its lockfile) but not `scripts.sha256`. `self-test` failed, only on the two manifest tests, so GitHub blocks the merge. The gate's README says what to check before this pin moves.
  - **Gate PR 41** (codeql-action 4.39.3 to 4.39.5), https://getai.ghe.com/GetAI-IP/factory-gates/pull/41: no hashed file, and `self-test` passed. It changes `lcp-gate.yml`, as the verifier set will.
- **Found along the way, not fixed:** `danger`'s telemetry attributes have no `run_id`, though plan 7.2 asks for one. The gate README's `tests/` row still says 721 tests, and its Copilot pin section still says both steps `wait` under `set -e`, though both now use `|| true`.
- **Files that could clash:** Session 71's records and planning pull requests 89, 90 and 91 are all in this branch's base, so none of them clash. `claude/session-73-2683-done` (`d84403e`, not on `main` when this was written) changes only `docs/progress.md`, and a trial merge with this branch had no conflicts. Session 71's next records will probably change `docs/progress.md`, `docs/plans/schedule.md` and `CLAUDE.md`. If both change the same place, keep both sides. On the gate, its verifier set changes the same two AI steps, so it must start from `9c0ed5b`.

Next steps: the verifier set (Session 71) from `9c0ed5b`, merged before the rerun on Thu 3 Dec. The first gate run is on Wed 2 Dec, and 2539 is on Fri 4 Dec.

Time and tokens (session `ecc0aaed`, the whole session up to opening this branch's pull request; measured before the commit, also in the comment on 2539): active time 1 h 03 min (gaps over 10 minutes not counted), from 30 Nov 17:32 to 01 Dec 09:20 (UTC+11). Tokens: 109,247 output; 19,695,231 processed in all, of which 18,673,975 were cache reads. From 1 local transcript. It is in the folder named after the worktree.

## Session 73, 2026-11-30, branch `claude/session-73-2521-dates`

2521's due date, and its task 2525. On the laptop, in the session that ran the day's scheduled dashboard sync. The records were changed in their own worktree, from `main` at `892bcf0`.

Boroon asked whether 2521 was done, then how it could be due today when it needs the gate run. The rulesets are live, but the story was not finished. Its task 2525 (the real check names) needs the first gate run, which is part of 2539, and 2521 comes before 2539. The gate run is part of Stage 1, so it does not have to wait for Stage 1 to finish.

Decided (Boroon, 30 November 2026, "Yes, move both"; he was asked: "Move 2525 under 2539, and 2521's due date to Thu 3 Dec?"):
- 2525 moves from 2521 to 2539.
- 2521's Finish Date moves from Mon 30 Nov to Thu 3 Dec.

Checked:
- **Before the change:** 2526 and 2527 were read first, and neither needs the gate run. 2526 checks how GitHub matches the protected paths, once the push ruleset is applied, which it now is. 2527 is Boroon's answers on three choices: org-level rulesets with the property condition (settled by the apply), force pushes allowed on `integration` for the evening reset, and no `*` line in CODEOWNERS.
- **After the change, read back:** 2525 is New, under 2539. 2521 is Building, due Thu 3 Dec, and still comes before 2539. Its Start Date and other links have not changed. A change of parent did not raise 2525's revision number (still 1), so check the parent itself.
- `az devops invoke` failed before it sent the update (it chose the address for creating an item). `az rest` worked, with a revision check on each item.

Files changed: `docs/plans/schedule.md`, `docs/progress.md`. ADO: 2525's parent, 2521's Finish Date, and the time and tokens line in 2521's body. Earlier, the scheduled sync updated the dashboard's two datasets. The dashboard shows the new date after the next sync. `CLAUDE.md`, the main plan and the gate are not changed.

Open items:
- 2526, 2527 (for Boroon) and 2528, by Thu 3 Dec. 2528's identity register check is not built or estimated, and no one has said what the register holds or where it lives. Its description still says the audit has run only against a fake GitHub, but the live audit ran clean on 30 November (Session 69).
- 2525: fix the pinned check name, if it is wrong, before either branch ruleset is made active.
- This branch has a pull request into `main`, opened at Boroon's word (30 November 2026), for him to merge. These records are not on `main` until then. Session 72 (the Copilot step fixes) has its own branch. If it adds its entry at the same place in this log, keep both.

Next steps: not changed, apart from 2521's three tasks: the Copilot step fixes, DG9 (2546) and the first gate run on Wed 2 Dec, then 2539 on Fri 4 Dec.

Time and tokens (session `0a88fdea`, with the daily sync, measured before the commit; also in 2521's body): active time 0 h 13 min (gaps over 10 minutes not counted), from 30 Nov 18:05 to 30 Nov 18:19 (UTC+11). Tokens: 17,613 output; 4,735,709 processed in all, of which 4,511,584 were cache reads. From 1 local transcript(s).

## Session 71, 2026-11-30, branch `claude/session-71-2539-verifier-files`

What the gate's AI steps need for the Stage 1 exit test (ADO 2539). On the laptop; the app title is "59. Stage 1 - Build - Gate verifier and review files (2539)". It was nested under 58, so it was moved to the top level. In its own worktree, from `main` at `e83de02`. The gate was read in a fresh clone (`release` at `0f46ce4`, no open pull requests) and not changed. **Not finished:** the gate build waits for the Copilot step fixes. They had not started when this was checked (no branch, open pull request or session found), and then got their own session (Open items below).

Found. Nothing ran in a real gate, and no AI session was run:
- **Missing files:** Session 68's list is right, but adding the files is not enough.
- **Confirmed offline with the gate's own scripts:**
  - An empty verifier log is `NO_VERDICT`, and `verdict_gate.py` fails. Empty review logs are "no review", and the combine carries on with the floor.
  - **A missing prompt does not stop the verifier step.** Its shell was run with a stand-in `copilot` that always answers `PASS`. With both prompts missing and no evidence, the verdict was `PASS`. With no agent file, the real CLI stops first ("No such agent", spike 0.6); a stand-in that did the same gave `NO_VERDICT`.
  - **A `PASS` needs no evidence:** `parse_verdict.py` checks evidence only on failed criteria, and never checks that the files exist.
  - A PR that adds a spec and locked tests gets pre-floor 10, so it starts two verifiers (acceptance and exploratory). A docs-only PR starts one.
- **Read in the workflow:**
  - `danger` has no `if:`, so it is skipped when `verify-in-test` fails: no Merge Danger score, check run or merge policy.
  - The pre-floor and verifier steps are skipped after a failed step. The first run (Wed 2 Dec) will very likely stop at the UI tests, because the test user only gets its Northwind role after that run [inference]. So the verifiers would first start on the rerun (Thu 3 Dec).
  - Nothing installs or sets up Playwright MCP, and nothing reads `STORAGE_STATE`.
- **Not run on the pinned CLI** (1.0.114). From the CLI's help (1.0.116) and spike 0.14 (1.0.113):
  - Both AI steps run in `gate/` and probably cannot read `../pr` or `../evidence`. `--add-dir ../pr` is not a safe fix, because it also loads that folder's skills and agents as trusted.
  - The documented permission rules are `<server>(tool)` and `shell(cmd:*)`. The gate uses forms such as `playwright/*`, so browser calls are probably denied.
  - The sign-in file is inside the verifier's working folder, so the verifier could probably read it. Its logs are kept for 400 days [inference].
- **Traces:** the gate's clean-up only catches files named `trace.zip`. What Playwright MCP names its traces was not confirmed, so one could be uploaded [unverified].
- **ADO:** 2539, 2566 and 2591 were read in full, and none covers these files. 2592 (Stage 3, "Two-axis review with Merge Danger; no auto-merge") covers the review, and was not among the stories Session 68 named. Plan 11.2 lists the verifiers and the review in Stage 3, so the verifier set brings a small part forward. Two verifiers sharing one sign-in is untested until spike 0.16 (2455, Thu 10 Dec).

Done: nine trace edits in `docs/sources/plan-v3.1.md` (5.8, three in 5.9, 5.10, two in 7.1, C.2 and C.5). The plan kept its 2,894 lines (before `main` was merged in), so these edits do not change the line map in `CLAUDE.md`. `git diff --check` is clean, and a search found no line that still asks for a Playwright trace. 754, 1147 and C.5 were not on Session 68's list.

Decisions (Boroon, 30 November 2026): "Yes, all three", to this session's three recommendations:
1. **Smallest set:** the verifier only, not the review. The first open item lists what is in it.
2. **Traces:** screenshots only. This covers the plan edits in 5.8 to 5.10, 7.1, C.2 and C.5, and two gate fixes: the trace clean-up and the sign-in file.
3. **Story and order:** under 2539, with no new story, after the Copilot step fixes and in its own gate pull request. Boroon is asked again before it is opened.

Later the same day: "Separate session", for the Copilot step fixes; and "open the pull request for the session 71 records", for this branch. It covers the records and the nine plan edits, not the gate work. It was not merged when this was written. The verifier set's records go on a new branch from `main` once it merges.

Files changed: `docs/sources/plan-v3.1.md`, `CLAUDE.md` (the plan row), `docs/plans/spike-0.11/README.md` (the trace note), `docs/plans/schedule.md`, `docs/progress.md`. ADO: a comment on 2539; its state, dates and description are not changed. Nothing changed in `GetAI-IP/factory-gates`, `ai-factory-nwt`, Azure or GitHub settings.

Open items:
- **The Copilot step fixes are in their own session**, "60. Stage 1 - Build - Copilot step fixes (2539)", started on 30 November 2026. Asked whether this session should do them first, Boroon chose "Separate session". It builds and tests on a gate branch, and asks Boroon before it opens the pull request. It leaves the verifier files, the permission rules, traces and the sign-in file to this session. The verifier set waits for its pull request to merge.
- **Planning pull request 89 is merged** (https://github.com/boroonmahanta/overnight-ai-factory/pull/89, `main` at `de6b440`), so `main` was merged in here. The plan merged cleanly. `CLAUDE.md` and this log conflicted, and both sides are kept. Its two open items are closed. The plan is now 2,968 lines, and main's line map still matches it.

Next steps: the Copilot step fixes (Tue 1 Dec), then the verifier set. DG9 (2546) and the first gate run (Wed 2 Dec) do not wait for the set; the rerun (Thu 3 Dec) does. 2539 is on Fri 4 Dec.

Time and tokens (session `f8e8bad6`, the whole session up to opening this branch's pull request; later work is added as its own line; measured before the commit, also in a comment on 2539, where it replaces the earlier figure): active time 0 h 21 min (gaps over 10 minutes not counted), from 30 Nov 17:15 to 30 Nov 17:54 (UTC+11). Tokens: 94,552 output; 17,046,336 processed in all, of which 16,501,337 were cache reads. From 1 local transcript.

## Session 68, 2026-11-30, branch `claude/session-68-gate-35-36-plan-edits`

The plan edits for gate PRs 35 and 36 (ADO 2539). This is the same session as the Session 68 entry below, later the same day. On the laptop, in the same worktree, from `main` at `e83de02`.

Done, all in `docs/sources/plan-v3.1.md`:
- **Gate PR 35, the first-install import** (spike 0.10, proposal 3): Appendix A has the `in-test` step and the import that upgrades only what Test already holds. 5.7's job table and trusted-script list cover it (`solution_in_test.py`).
- **Gate PR 36, the Playwright step** (spike 0.11 README, items 1, 2, 3, 5 and 6): in Appendix A, the settings are read before the checker and the import; the app's ID is looked up in Test; there is an Azure sign-in straight before the suite; the suite's settings come from `gate.json`, with `--trace=off`; and the storage state is deleted after the verifiers. 5.7's list adds `app_in_test.py` and what `project_settings.py` now reads. **Item 4 is not made:** it changes a comment only the gate has.
- **14.4:** two new rows at the end, one for each gate PR. The proposal for gate PR 35 did not list a row; it has one because 14.4 is the decision log. The gate PR 36 row says which two choices were Boroon's (`gate.json` and the app lookup). The rest is as merged in that pull request.

Checked:
- **`verify-in-test` in the plan against the gate** (`release` at `0f46ce4`), both read as YAML: 34 steps in each, in the same order, with three `azure/login` steps, and the same job settings. Apart from comments and pins, four steps differ, all from before: `getai` for `GetAI-IP` in three, and `setup-node`'s cache flag. The other jobs were not compared.
- The three table rows have the right number of columns, `git diff --check` is clean, and the line map in `CLAUDE.md` matches the headings. `KEYVAULT_NAME` is left only in the new 14.4 row, which says what the step was before.

Decisions (Boroon, 30 November 2026): "make the plan edits for gate PRs 35 and 36". Every other proposed plan edit still waits on him.

Files changed: `docs/sources/plan-v3.1.md`, `docs/plans/spike-0.10/README.md`, `docs/plans/spike-0.11/README.md`, `CLAUDE.md` (the plan and spike 0.10 rows, the line map, and its 14.4 and Appendix A rows), `docs/progress.md`. `docs/plans/schedule.md` is not changed, as no story or date moved. ADO: a comment on 2539; its state, dates and description are not changed. Nothing changed in `GetAI-IP/factory-gates`, Azure or GitHub settings.

Open items, for Boroon (both under Open items above):
- **The gate has no files for its AI steps**, which 2539 needs.
- **Traces:** whether verifiers save them.

Next steps: those two decisions, then the Copilot step fixes from spike 0.6 and DG9 (2546), all before the exit test (2539) on Fri 4 Dec. The Session 69 entry has where 2521 stands.

Time and tokens (session `4b48e80b`, only what was used after 3060's figure, so add the two; it includes checking Session 70's work; measured before the commit, also in a comment on 2539): active time 0 h 23 min (gaps over 10 minutes not counted), from 30 Nov 14:53 to 30 Nov 17:14 (UTC+11). Tokens: 56,311 output; 11,018,002 processed in all, of which 10,842,963 were cache reads. From 1 local transcript.

## Session 70, 2026-11-30, branch `claude/session-70-3060-plan-edits`

ADO 3060's four plan edits, at Boroon's word. On the laptop, in a sub session (its app title starts with 58.1) with its own worktree, from `main` at `b3063f7`. Session 69 (2521) is on its own branch, not on `main` when this was written.

Done, all in `docs/sources/plan-v3.1.md`:
- **5.1, the "Evidence, traces, ledger" row:** for now the Test identity writes the gate's evidence copy, with write access to its own project's container only. A separate writer is looked at again before the first client project. The managed identity stays for the rest, traces and the ledger included.
- **7.2:** each project has its own retention rule on its own container. Northwind's deletes a file 400 days after its last change, and it can be recovered for 30 more days. No length is set for client projects. The sentence on the 400-day Actions artefact is not changed.
- **Appendix A, `verify-in-test`:** a fresh `azure/login` straight before the evidence copy, and a folder for each workflow run and attempt, with the gate's reason comments (gate PR 37, read from `release` at `d7379c8`).
- **14.4:** a new last row, "The gate's evidence storage and upload". It says the CLI code was read, not run, and what no gate job has tested yet.

Checked:
- From the hash step to the end of the evidence copy, Appendix A differs from the gate only in the action tag and the missing Dependabot comment. The YAML block parses (Ruby's parser); `verify-in-test` goes from 29 steps to 30, and both sign-ins have the same `with` values.
- **Appendix A still lacks gate PR 35's and gate PR 36's changes,** so `verify-in-test` as a whole does not match the gate. The plan has two `azure/login` steps and the gate has three.
- Both table rows have the right number of columns, and `git diff --check` is clean. A new search for the evidence writer and the upload folder found no other line that contradicts the edits. The line map in `CLAUDE.md` was checked against the headings; the markers for 5.4, 5.7, 5.11 and 5.14 did not move.

Decisions (Boroon, 30 November 2026): "make the plan edits for 3060 in a sub session". That covers these four edits only. Every other proposed plan edit still waits on him (Open items).

Files changed: `docs/sources/plan-v3.1.md`, `docs/plans/factory-test/README.md` (finding 8 and section 2b), `CLAUDE.md` (the plan row, the line map, and its 14.4 and Appendix A rows), `docs/progress.md`. `docs/plans/schedule.md` is not changed, as no story or date moved. ADO: 3060's description only; it stays Done, with its dates and links unchanged. Nothing changed in `GetAI-IP/factory-gates`, Azure or GitHub settings.

Open items:
- **For Boroon:** merge this branch's pull request, opened the same day at his word ("open the pull request"). It was not merged when this was written.
- Session 69's branch changes the same "Plan edits waiting on Boroon's word" bullet, adds its entry at the same place in this log, and changes `CLAUDE.md`. A trial merge of the two branches conflicts only in this file. Whichever merges second needs both sides kept. In that bullet, keep 2521's part and leave 3060's out.
- Not tested in a gate job: an upload as the Test identity, the new sign-in and the new folder. 2539's first run does that.

Next steps: not changed by this session. 2521, the Copilot step fixes from spike 0.6 and DG9 (2546), all before the exit test (2539) on Fri 4 Dec.

Time and tokens (session `4da4f3fc`, measured before the commit, also in 3060's body as its own line, beside Session 68's): active time 0 h 08 min (gaps over 10 minutes not counted), from 30 Nov 15:02 to 30 Nov 15:58 (UTC+11). Tokens: 27,380 output; 2,894,416 processed in all, of which 2,626,491 were cache reads. From 1 local transcript. Its transcript is in the folder named after the worktree, not the main one.

## Session 69, 2026-11-30, branch `claude/session-69-2521-rulesets`

ADO 2521, the four rulesets (move step 12): **applied on 30 November 2026.** The first try failed and created no ruleset. The second, after gate PR 39, created all four. On the laptop; the app title is "57. Stage 1 - Build - Apply the four rulesets (2521)". The records are in their own worktree, from `main` at `ac7649d`, with `main` merged in twice since (`b3063f7`, then `2154db1` with Session 70), both sides kept. The gate change was made in a fresh clone, not in the shared folder.

Done:
- **Read-only checks and a dry run.** `AI-Business-Solutions` had no org rulesets yet. Its login has no suffix. The three teams, the caller repo and the `factory` property exist, and only `ai-factory-nwt` has `factory = enabled`. `resolve` and `plan` ran for real for the first time, reads only.
- **Found, before anything was applied:**
  - The GitHub Actions app ID was github.com's 15368. On `getai.ghe.com` it is 106 (check runs in both orgs). `resolve` cannot look it up there, and `plan` does not catch a wrong ID.
  - A cross-org call reported its check as `probe / claims`, so the gate's checks will probably be `lcp-gate / <job name>`, not the pinned `lcp-gate`. No ruleset run has shown this yet.
  - `main-gate` and `integration-gate` were generated as active, with one approval and no bypass. The gate's merge policy needs a merge reviewer's approval too.
  - `locks` skips human branches, which changes how 2539 tests the blocked edit (see Open items).
- **Gate PR 38**, https://getai.ghe.com/GetAI-IP/factory-gates/pull/38, branch `gate-2521-rulesets-evaluate`, head `a0949af`, from `release` at `d7379c8`. **Merged by Boroon on 30 November 2026, 04:26 UTC** (`release` at `8c07c4a`, its tree the same as that head). Read back in a fresh clone: 809 tests pass (4 skipped by design), and the manifest, hash (119 files) and rulesets checks are clean. Merging it applied nothing.
  - It fills in the IDs. A new `branch_gates_enforcement` in `org.json` sets the mode of both branch rulesets, and a missing mode is an error. The rules themselves are not changed. The README is updated, including that step 12 no longer waits for 2520.
  - It was first built on `93b68b8`. Gate PR 37 merged before the push, so the work was moved onto `d7379c8` before its one commit.
  - Locally: 809 tests pass (4 skipped by design; six new). The manifest, hash (119 files) and rulesets checks are clean. Six hashed files changed, and `scripts.sha256` is regenerated. The tests caught eight deliberate breaks in copies of the branch; these ran before the move, which changed none of the files they use. `self-test` is green (run 42241591) and shows as required.
- **`plan` on the new files, before the move (reads only):** the property is unchanged, and all four rulesets would be created.
- **The first apply failed, and no ruleset was created** (at his word, from `release` at `8c07c4a`). `plan` still showed the property unchanged and four rulesets to create. `apply --yes` stopped at its first request, creating `main-gate`: HTTP 422, "Invalid property /rules/5", which is `merge_queue`. Read back: the org still had no rulesets, and the rules on `ai-factory-nwt`'s `main` and `integration` are the same as before.
  - **Cause:** GitHub's published API format does not accept `merge_queue` when creating an org ruleset, only a repository ruleset. The org docs do list it in what GitHub sends back. `main-gate` and `integration-gate` both had it. The fake GitHub in the tests accepted any rule, and `plan` does not check rule types, so neither caught it. This session should have checked the files against that format before asking him to apply them.
  - **Nothing else fails that format:** checked offline against GitHub's published create-org-ruleset format, the other two rulesets pass as they are, and both branch rulesets pass without `merge_queue`. That is not a live test.
- **Gate PR 39**, https://getai.ghe.com/GetAI-IP/factory-gates/pull/39, branch `gate-2521-no-merge-queue`, head `d4b32ca`, from `release` at `8c07c4a`. **Merged by Boroon on 30 November 2026, 05:32 UTC** (`release` at `0f46ce4`, its tree the same as that head). At his word it was made in a sub-session, "57.1. Stage 1 - Build - Merge queue fix (2521)" (Claude session `41908417`). He stopped 57.1 at its first commit and push, then told this session "Yes, carry on". 57.1 asked him itself before it committed.
  - It takes `merge_queue` out of both branch rulesets; every other rule and the modes are unchanged. A test allows only the 21 rule types GitHub accepts in an org ruleset, and the fake GitHub now refuses any other type, as the real one did. The README is updated.
  - This session reviewed it and ran the checks on its head, then on `release`: 811 tests pass (4 skipped by design; two new), and the manifest, hash (119 files, three of them changed) and rulesets checks are clean. All four rulesets pass the offline format check. `self-test` was green (run 42276271) and showed as required. 57.1's three deliberate breaks were all caught.
  - 57.1's first run of the unchanged tests had 10 failures, all in one `test_merge_policy.py` test. It looks for its fake token, `t0k`, in output that includes a random folder name, and that name contained it. It could fail `self-test` by chance. It is not fixed. If it happens, check that this is the cause, then rerun.
- **Applied, from `release` at `0f46ce4`, 05:33 UTC.** `plan` was the same as the one he had approved. `apply --yes` left the `factory` property unchanged and created all four rulesets: `main-gate` (55991), `integration-gate` (55996) and `factory-required-workflows` (56006) in Evaluate, and `protected-paths` (56001) active. Checked afterwards, reads only:
  - The audit (`apply_rulesets.py audit`, its first real run) says `bypass audit: clean`.
  - Every value sent is live. GitHub added three default fields to the pull request rule in `main-gate` and `integration-gate` (`allowed_merge_methods`, `require_extra_approval_for_unattributed_changes` and `required_reviewers`), and an empty `ignored_file_paths` to `protected-paths`.
  - `plan` says `update` for all but `factory-required-workflows`, only because GitHub adds default fields our files do not set. Do not apply again to clear that. This session had first told him everything should read `unchanged`.
  - `protected-paths` is in force on `ai-factory-nwt`'s `main` and `integration`. The repo's own `main-protection` has not changed. It is still the only repo with `factory = enabled`, and `ai-factory-gate-caller` shows only its own ruleset. `ai-factory-nwt` had no open pull requests and no Actions runs, so the gate has not run there.
- **Corrected in the chat:** this session first listed 2520 and 2529 as things to wait for. By then, 2520 was on hold and counted as passed, and 2529 was on.
- **Renamed the session**, at Boroon's word. It also added his decision on second approvals to Claude's project memory on the laptop.

Decisions (Boroon, 30 November 2026):
- **No second approvals for now:** "2520 counts as passed already, and no second approvals for now, as I am building alone".
- **Prepare the gate pull request:** "Yes, prepare it". He was asked whether to go with the approach this session had suggested and prepare the pull request. The approach: automatic checks may block work, but people do not until 2520's conditions are met. A story with only a second approval left gets a note on 2520 and moves on. Optionally, a teammate reviews merged gate changes each week. Three rulesets stay in Evaluate until he says otherwise, and auto-merge stays off until second approvals are on. He did not answer the parts one by one. Nothing was set up for the weekly review, and the auto-merge setting was not checked.
- **Apply the rulesets:** "Merged, apply them". He had been told it would be `plan`, `apply --yes`, `plan` again and `audit`, and that `apply` and `audit` were untested. It covers the files as merged, not a change to their rules.
- **Prepare the fix:** "Yes, prepare it", then "as a sub session". He was asked whether to prepare it as a gate pull request, then apply the rulesets once he has merged it. He stopped the sub-session at its first commit and push, and did not say why. Asked whether it should carry on and open the fix's pull request: "Yes, carry on".
- **Apply the rulesets, after gate PR 39:** "Merged, apply them". He had been told that `plan` might then say `update`, and that this session would not apply again just to clear it.
- **Open this branch's pull request:** "open the pull request for the session 69 records".
- **ADO:** "Yes, update them". He was asked whether to close 2522, 2523 and 2524 and move 2521 to Building.

Files changed: `CLAUDE.md` (the gate row), `docs/plans/schedule.md`, `docs/progress.md`. In `GetAI-IP/factory-gates`, on gate PR 38's branch: `README.md`, `lcp/make_rulesets.py`, `rulesets/` (all five files), `scripts.sha256`, `tests/test_apply_rulesets.py`, `tests/test_make_rulesets.py`. ADO: 2521's description and state (Building), and tasks 2522, 2523 and 2524 (Closed), all read back; 2521's dates are not changed. On gate PR 39's branch: `README.md`, `lcp/make_rulesets.py`, `rulesets/main-gate.json`, `rulesets/integration-gate.json`, `scripts.sha256` and the same two test files. On `getai.ghe.com`: the four rulesets, and no other setting. The main plan is not changed.

Open items:
- **Before 2539's blocked-edit test:** set `LCP_LANES` (see the exit test item above).
- **`plan` compares exactly,** so it says `update` whenever GitHub adds default fields. Possible later fix, not started: compare only the fields we send.
- **For Boroon:** merge this branch's pull request. It was not merged when this was written.
- **If a merge queue is wanted later,** it needs a repository ruleset in each project repo (plan 5.7 has it in both org rulesets). Until then there is none.
- **Not tested:** a ruleset running the gate through the caller (including in Evaluate), and the check names.
- **Left from 2521's tasks, all still New (2522, 2523 and 2524 are Closed):** the real check names, from the first gate run (2525); GitHub's fnmatch against the protected paths (2526); his answers on the open choices, though applying settled org-level rulesets with the property condition (2527); and the identity register check (2528; its live audit has run).

Next steps: the Copilot step fixes from spike 0.6 and DG9 (2546), all before the exit test (2539) on Fri 4 Dec.

Time and tokens (session `3c79beca`, measured before the last commit, also in 2521's body): active time 1 h 02 min (gaps over 10 minutes not counted), from 30 Nov 12:50 to 30 Nov 16:35 (UTC+11). Tokens: 150,048 output; 25,493,774 processed in all, of which 24,716,129 were cache reads. From 1 local transcript.

Time and tokens, sub-session 57.1 (session `41908417`, also in 2521's body as its own line): active time 0 h 26 min (gaps over 10 minutes not counted), from 30 Nov 16:02 to 30 Nov 16:28 (UTC+11). Tokens: 34,092 output; 4,980,851 processed in all, of which 4,759,117 were cache reads. From 1 local transcript. Its transcript is in the folder named after its worktree.

## Session 68, 2026-11-30, branch `claude/session-68-3060-evidence-storage`

ADO 3060, the evidence storage for the gate. On the laptop. The records are in their own worktree (its folder is named `session-67-3060`), from `main` at `1b18d49`. Session 66's entry already calls another session Session 67, so this one is 68. The gate change was made in a separate clone, not in the shared folders.

Done:
- **Read-only checks first:** Boroon is Owner of `rg-getai-factory-aue`, which held only the vault. No policy assignments were listed for it, and the account name was free. `EVIDENCE_ACCOUNT` was not set, and the gate (`release` at `93b68b8`) uploads as the Test identity.
- **Made the storage, each part read back** (`docs/plans/factory-test/README.md`, section 2b): the account `stgetaifactoryaue`, the private container `nwt`, the 400-day rule on `nwt/`, 30-day soft delete, and two roles on the container only (the Test identity writes, Boroon reads). Boroon's sign-in lists the container, and a list with no sign-in is refused.
- **Set `EVIDENCE_ACCOUNT`** in `ai-factory-nwt`'s `lcp-test` environment and read it back. First checked that the gate's app ID is the identity with the role.
- **Gate PR 37**, https://getai.ghe.com/GetAI-IP/factory-gates/pull/37, from `release` at `93b68b8`, head `aaa5d92`, **merged by Boroon on 30 November 2026, 03:48 UTC** (`release` at `d7379c8`, its tree the same as that head). It adds a third `azure/login` right before the evidence copy, and a Blob folder for each workflow run and attempt. `self-test` is green (run 42234351). Locally: 803 tests ran and passed, 4 of them skipped by design (1 new); the manifest, hash (119 files) and rulesets checks are clean; the tests caught all 12 breaks to a copy of the workflow. The README's line on the breaks was added after that local run. **Read back on `release` after the merge:** the same 803 tests pass (4 skipped by design), and the three checks are clean. No hashed file changed, so the manifest does not need to be made again.
- **A correction:** the question to Boroon about the gate fix said an upload fails if the file exists, as the Azure CLI's help says. The code of 2.88.0 (read, not run) logs an error, skips the file and exits 0, so the older evidence would stay under a green step. The fix he approved covers this too.
- **2529's last check is done:** GitHub reports `self-test` as required on gate PR 37 (`isRequired` is true). The pull request was blocked while it ran and could be merged after it passed.

Decisions (Boroon, 30 November 2026, in one dialog):
- Northwind's evidence is kept for 400 days ("400 days"). Each client project gets its own rule.
- The Test identity writes the evidence ("Test identity"). As that option said, a separate writer is looked at again before the first client project.
- Create the storage and set `EVIDENCE_ACCOUNT` ("Yes, create all").
- Fix the gate's upload step in its own pull request ("Yes, open the PR").
- Later the same day, not in that dialog: **3060 is Done** ("Yes, mark it Done"). Its dates and links are not changed.

Files changed: `CLAUDE.md` (the gate and `factory-test` rows), `docs/plans/factory-test/README.md`, `docs/plans/schedule.md`, `docs/progress.md`. In `GetAI-IP/factory-gates`, on gate PR 37's branch `gate-3060-evidence-upload`: `.github/workflows/lcp-gate.yml`, `README.md`, `tests/test_workflow.py`. ADO: 3060's state (Building, then Done) and description. Boroon merged pull request 85 (https://github.com/boroonmahanta/overnight-ai-factory/pull/85) the same day (`main` at `ac7649d`). The records of 3060 moving to Done are on a new branch from there, `claude/session-68-3060-done`, and change only `docs/plans/schedule.md` and `docs/progress.md`. The main plan is not changed.

Open items:
- **For Boroon:** the plan edits in the README's section 2b (proposed, not made).
- **Not tested:** an upload as the Test identity, and the new sign-in and folder in a gate job. 2539's first run does all three.
- **Application Insights** (left over from spikes 0.6 and 0.20, "waits on Azure access, as 3060"): Boroon is now Owner of a resource group it could go in. Nothing was made, and whether its Azure providers are registered was not checked.
- The gate clone is in the session's scratch folder. Nothing there needs keeping, as its branch is pushed.

Next steps: 2521, the Copilot step fixes from spike 0.6 and DG9 (2546), all before the exit test (2539) on Fri 4 Dec.

Time and tokens (session `4b48e80b`, measured just before 3060 moved to Done, also in 3060's body): active time 0 h 47 min (gaps over 10 minutes not counted), from 30 Nov 12:50 to 30 Nov 14:53 (UTC+11). Tokens: 64,517 output; 10,820,425 processed in all, of which 10,168,737 were cache reads. From 1 local transcript(s).

## Session 66, 2026-11-30, branch `claude/session-66-2520-approvals`

ADO 2520 (undo the second-approver stopgaps): checked, then put on hold by Boroon. Later the same day, ADO 2529 (make `self-test` a required check) was turned on. On the laptop, in its own worktree, from `main` at `8d3faba`.

Done:
- **Read-only checks on `getai.ghe.com`** (`gh api`). The checks changed nothing; the one change, to a team's access, came later (below). What this public log needs (the rest is in ADO 2520):
  - `release-protection` in `GetAI-IP/factory-gates` and `main-protection` in `GetAI-IP/factory-manifestos` still have 0 approvals.
  - **`protect-main` has no exclusion to remove.** Since 3 November it covers three named repos, not all of them. It allows only squash merges. Recent gate pull requests were merged with merge commits, so expect squash only if it covers `factory-gates` again (GitHub's docs do not say how differing merge methods combine).
  - The platform admins' Write on `factory-manifestos` was in place when checked. This log still listed it as missing.
  - The "extra approval for unattributed changes" setting is safe for our pull requests. GitHub's docs say it applies only to pull requests Copilot opens without a person attached, and not at 0 approvals.
- **Proposed four ruleset changes; none made.** They are in ADO 2520.
- **One access change, at Boroon's word:** the `GetAI-IP` team `ai-factory-platform-admins` went from Write to Read on `factory-gates` and `factory-manifestos` (`gh api`, PUT on the team's repo access, `permission=pull`). Read back on both repos: the team has Read, its other two members have Read, and Boroon still has admin. Its members and the rulesets are not changed, and neither repo had an open pull request. To undo it, make the same call with `permission=push`.
- **Sent the decision to the session "Self-test required status check"**, at Boroon's word, with his exact words. The message says he did not mention 2529, so it is not a yes or a no to that story. It was in that session's inbox, not yet read, when this was written.
- **Turned 2529 on, at Boroon's word** (later the same day; `gh api`, one PUT on `release-protection` that sent back every existing rule, plus the new one). First checked: the ruleset had not changed since 3 November, no gate pull request was open, and `self-test` reports under GitHub Actions ID 106. It had run on all 22 gate pull requests from 15 to 36. Only 18 failed, and it was merged red. **Read back:** the three existing rules and the ruleset's name, target, enforcement, conditions and empty bypass list are unchanged, and the new rule is in force on `release`. Not yet seen on a pull request. The exact rule is in ADO 2529.
- **Told that session 2529 is on.** It replied that it had checked the rule read only, had pushed nothing, and was asking Boroon what to do with its hold records (Session 67, branch `claude/session-67-2529-hold`, not on the remote then). This session changed nothing in its worktree.
- **Passed on Boroon's instruction to that session:** "tell the self-test session to discard its hold records". They looked discarded already: its worktree was clean, its branch had no commits of its own, and there was no stash or Session 67 branch on the remote. The message had not been read when it was sent.
- **Closed 2529, at Boroon's word:** ADO moved from Building to Done. Its state was read back, and its dates and links are not changed.

Decisions (Boroon, 30 November 2026):
- **2529 is Done:** "close 2529 if not already done". The check on the next gate pull request is still to do.
- **2529 is turned on:** "Turn it on now". He had asked "does 2529 really need to wait?". Before he answered, this session told him the hold was already recorded ("No, keep it on hold", Session 67), and gave the reasons and risks. This replaces that hold and his timing of 4 November. 2520 stays on hold.
- **2520 is on hold:** "not yet, i will only make this change once the full factory is live and all the engineers are trained to use it, so this step stays assumed as passed till then". It is not Done. Its ADO state, dates and links did not change then; its state and Finish Date changed later (below).
- **Later the same day, 2520 moved to Building, due Mon 31 May 2027:** "leave 2520 as WIP with a due date moved out to after the rest of the stories are completed and we can actually test the factory on a real build". Building is the board's in-progress state. He did not choose 31 May: this session worked it out as a placeholder (how is in `docs/plans/schedule.md`, Changes). Its Start Date and links are not changed. The update was read back from ADO.
- **The platform admins team has Read on both repos until then:** "Yes, move to Read". It needs Write again before 2520's changes.

What follows from the first decision (this session's reading, not his words):
- 2521 and 2539 do not wait on 2520. This replaces the rule that 2520 comes before step 12 (2521). 2521's ADO text ("once ... the stopgaps are undone") and the gate README's move step 6 still say otherwise; neither is changed.
- Rule 17's review stays self-review until then, and "Regenerate the manifest first" still applies.

Files changed: `CLAUDE.md` (the gate row and the schedule row), `docs/plans/schedule.md`, `docs/progress.md`. ADO: 2520's description, state and Finish Date. Boroon merged pull request 81 (https://github.com/boroonmahanta/overnight-ai-factory/pull/81) on 30 November 2026 (`main` at `494239d`); the state and date change came after it, so its records are on a new branch from there, `claude/session-66-2520-due-date`. He merged that the same day, as pull request 82 (https://github.com/boroonmahanta/overnight-ai-factory/pull/82; `main` at `f3319ba`). Its description says 2529 is not decided, which is now out of date. 2529's records are on `claude/session-66-2529-self-test`, from `f3319ba`, and change `CLAUDE.md` (the gate row), `docs/plans/schedule.md` and `docs/progress.md`. Boroon merged that the same day, as pull request 83 (https://github.com/boroonmahanta/overnight-ai-factory/pull/83; `main` at `83622f5`). The records of 2529 moving to Done are on `claude/session-66-2529-done`, from `83622f5`, and change only `docs/plans/schedule.md` and `docs/progress.md`. ADO, for 2529: the descriptions of 2529 and 2520, and 2529's state. On `getai.ghe.com`: that team's access to the two repos, and the one new rule in `release-protection`; no file in `factory-gates` changed. The main plan is not changed. Claude's own project memory on the laptop has a note, so other sessions there know before this branch reaches `main`.

Open items, for Boroon:
- The other findings in ADO 2520, including who else has admin on the two repos.

Next steps: 2521; 3060's storage beside it. On the next gate pull request, check that `self-test` shows as required.

Time and tokens (the whole session, in both 2520's and 2529's bodies, so count it once; session `6c8f23c9`, measured before the last commit; a web lookup subagent's use may not be counted): active time 0 h 44 min (gaps over 10 minutes not counted), from 30 Nov 12:48 to 30 Nov 14:22 (UTC+11). Tokens: 127,317 output; 22,698,645 processed in all, of which 22,086,742 were cache reads. From 1 local transcript. From a worktree, run the script with `--root ~/.claude/projects/-Users-Local-VS-Code-10-overnight-ai-factory`: by default it looked in a folder named after the worktree, and this session's transcript was not there.

## Session 65, 2026-11-30, branch `claude/session-65-3019-factory-home`

ADO 3019 restarted (the Factory home for session exports), and 2548's change of plan recorded. On the laptop, in its own worktree, cut from `claude/session-64-2459-done` at `7ff8121`, so it sits on top of Sessions 60 to 64. It does not hold `main`'s pull requests 77 to 79. A side chat forked from this session did 2548's reviews.

Done:
- **3019, read-only checks** (the Microsoft 365 connector, and the built-in browser under Boroon's sign-in; no setting, sharing or membership changed, no link made):
  - `Uploads` and the OneDrive folder `Factory session exports` each hold 0 files, listed by item ID from the laptop.
  - **"Request files" now shows on `Uploads`.** An admin told Boroon on 23 November that step 3 was done. At this session's first check it did not show there (command bar, row menu and its More menu, again after a reload), though it did on the OneDrive folder. It showed at a second check later the same day, so the settings that turn it on now work.
  - **`Uploads` is no longer open to everyone in GET AI.** It had an edit link that worked for anyone in GET AI who had it. Boroon removed it, and a later check the same day showed no links in Manage access: only Boroon and the channel site's own groups have access. This is about `Uploads` only, not the OneDrive folder's upload-only link.
  - The channel's site has Boroon as owner, his account and his admin account as members, and no visitors.
  - **The OneDrive folder already has an upload-only "Request files" link, from 21 November.** Current state now says so; the spike 0.17 README still says it is not made.
  - **From Microsoft's pages:** a Team's site starts at "New and existing guests", not "Anyone"; a private channel's files can still be opened through an organisation-wide link; and on a private channel's site the default link type is changed with PowerShell (one Microsoft page says the admin centre can do it too).
- **2548, all 20 sessions reviewed** (the side chat), from extracts, not whole sessions. By its report, Boroon approved the last 11 and agreed every finding, A to AA. Seven findings became rules in `CLAUDE.md`: pull requests 78 (four rules) and 79 (three more, and changes to two), **both merged by Boroon on 30 November 2026**. One repeated correction (Y) has no action, with its reason. The findings are in `docs/analysis/session-mining.md`, anonymised; this session did not recheck them against the sessions.
- **3019 is Done in ADO, at Boroon's word** (its state only; the description, dates and links are unchanged). He is doing the remaining controls himself.
- **D5 changed** in the day-gate plan (with DG6's batches and the risk note) and in the main plan's 14.4 row. Plan 7.3 is not changed.
- **Sessions 60 to 65 brought together** (later the same day, at Boroon's word): branch `claude/session-65-records-sync`, from `main` at `bf84258`, merges `claude/session-60-progress-records` and `claude/session-65-3019-factory-home` (which holds Sessions 60 to 64). Four conflicts, two each in `CLAUDE.md` and this log, were fixed by keeping both sides' changes; the open item on branches left off `main` keeps `main`'s newer text. Two entries are numbered Session 60, as they were written. It goes to `main` by pull request, for Boroon to merge.

Decisions (Boroon, 30 November 2026):
- Mining uses 20 of his own sessions by default and doesn't wait for engineers' ("Yes, update them"). This replaces D5's limit of 10.
- The reviews from extracts count as "mined" for 2548 ("Yes, they count").
- 2548 is Done ("Yes, mark it Done"); its dates are not changed.
- 3019 is Done ("please move 3019 to done"); its dates are not changed. He is doing the remaining controls himself, so they are not recorded as gaps.
- From the side chat's report, not confirmed in this session: the list of 20 sessions, with two swapped the same day. The mix is 20 of Boroon's and 0 of engineers': 15 on the factory build and 5 from one internal project; 18 Claude Code and 2 Copilot. All 20 are reviewed. They do not cover engineers' client delivery work.

Files changed: `CLAUDE.md` (the plan row and a row for the findings file), `docs/analysis/session-mining.md` (new), `docs/plans/stage-1-day-gate-plan.md`, `docs/plans/schedule.md`, `docs/progress.md`, `docs/sources/plan-v3.1.md` (the D5 part of one 14.4 row). ADO: 2548's description, and its state (Done); 3019's state (Done), and its description (its dates paragraph, and this session's time and tokens).

Open items, for Boroon:
- **2548** (Done): whether 3019 stays its predecessor in ADO.
- Whether plan 7.3 should make engineers' exports optional.

Next steps: 2520, then 2529, then 2521; 3060's storage beside them. 2548 and 3019 are Done, so 2548's batches 2 and 3 are not needed.

Time and tokens (session `380489da`, measured before the last commit, in 3019's body; the side chat's own time is not counted): active time 0 h 42 min (gaps over 10 minutes not counted), from 30 Nov 10:58 to 30 Nov 12:37 (UTC+11). Tokens: 113,272 output; 29,940,974 processed in all, of which 29,333,557 were cache reads. From 1 local transcript(s).

## Session 64, 2026-11-30, branch `claude/session-64-2459-done`

The dashboard's daily sync (30 November), then, at Boroon's word, the dashboard's order and 2459. On the laptop; the records in a temporary worktree. The branch is cut from `claude/session-63-stage-1-catch-up` at `fa1b77a`, so it sits on top of Sessions 60 to 63 and, like it, does not hold `main`'s pull request 77 or `claude/session-60-progress-records`.

Done:
- **2459 (spike 0.10) is Done in ADO**, closed 30 November 2026 and read back. Its dates are unchanged. No other story changed.
- **The dashboard's order.** "Next up" sorted by start date, then ADO number, so late stories came first and 2521 came before 2529. It now sorts by due date, then the plan's order, and leaves out stories past their finish date, which have their own list: 2520, 2529, 2521, 3060, 2548, 2546. "Every scheduled story" still sorts by start date, with open stories that start the same day in the plan's order. "Past their finish date" keeps its rule.
- **The plan's order is a third dataset on the page, `plan_order`** (a file, `plan-order.json`, of `id` and `position`, from Session 63's schedule). The daily sync does not write it. When the order within a day changes, upload a new file and update that dataset; a story it leaves out comes last for its day.
- The dashboard was synced again after 2459 closed and read back on the open page: 26 of 42 scheduled stories done, and 3019 the only one past its finish date. No old files were deleted.

Decisions (Boroon, 30 November 2026): 2459 is Done; record it here.

Files changed: `CLAUDE.md` (the spike 0.10 row), `docs/plans/schedule.md` (2459's row, last week's table, a Changes entry), `docs/progress.md`. No plan edit.

Open items:
- For Boroon: whether 3019 is Done (the admins' settings and the channel's "Request files" link were not checked today); spike 0.10's ten plan edits; merging the branches from Sessions 60 to 64. Session 63's other open items stand.
- The daily sync reads the schedule from `main`, so 3060's track goes blank on the dashboard at the next sync until these branches are merged.
- `docs/plans/progress-dashboard.md` does not describe the new order or `plan_order` yet: it is on `main` (pull request 77), not on this branch. Update it once the branches are together.

Next steps: 2520, then 2529, then 2521; 3060's storage beside them.

Time and tokens (session `2b4204b2`, measured before these edits, not added to a story as it did no build work on one): active time 0 h 18 min; 21,167 output tokens; 5,013,885 processed in all, of which 4,742,645 were cache reads. From 1 local transcript.

## Session 63, 2026-11-30, branch `claude/session-63-stage-1-catch-up`

The catch-up plan for Stage 1. It began as the dashboard's daily sync on Sat 28 Nov; Boroon then asked for a plan, and chose it on Mon 30 Nov. On the laptop, in a temporary worktree. The branch is cut from `claude/session-61-2447-test-user-signin` (with Sessions 60 and 62's marks, not on `main` yet), so it sits on top of it. It does not hold `main`'s pull request 77 or `claude/session-60-progress-records`.

Done:
- The new dates, in `docs/plans/schedule.md` (the rows, a day-by-day table for this week, and a Changes entry) and in ADO (Start and Finish Dates only).
- No work on the stories themselves: no gate, tenant or state change.

Decisions (Boroon, 30 November 2026): the weekday plan ("Weekday plan, Fri 4"), with the Stage 1 exit test on Fri 4 Dec.

Files changed: `CLAUDE.md` (the schedule row), `docs/plans/schedule.md`, `docs/progress.md`.

Open items, for Boroon:
- how long evidence is kept and who writes it, needed for 3060 today;
- up to 10 of his own sessions for 2548, needed for its first batch today, and whether the how-to and the "Request files" link went to the engineers;
- whether 2459 and 3019 are Done;
- merging the branches from Sessions 60 to 63.

Next steps: 2520, then 2529, then 2521; 3060's storage beside them.

Time and tokens (session `28ab4303`, measured before these edits, not added to a story as it did no story's work): active time 0 h 02 min; 11,228 output tokens; 2,114,745 processed in all, of which 1,626,563 were cache reads. From 1 local transcript.

## Session 62, 2026-11-27, branch `claude/session-62-gate-playwright-step-adb233`

ADO 2539, the Stage 1 exit test: the gate's "Locked Playwright suite (certificate test user)" step, by its own gate PR (spike 0.11's proposal 2). Started by Session 61 at Boroon's word ("write the Playwright step PR in a new session"). On the laptop (desktop app), in its own worktree, cut from `claude/session-61-2447-test-user-signin` at `bec8902` (Sessions 60 and 61, not on `main` yet), so this branch sits on top of it. The `factory-gates` worktree is inside this session's folder, at `.gate-2539/` (kept out of this repo's git by `.git/info/exclude`), because the app refuses writes to a worktree outside the session's folder; branch `gate-2539-playwright-step`, from `release` at `860907a`.

Done:
- **Asked Boroon first, one dialog.** Two findings while reading made the app's ID its own question:
  - Northwind's export holds no app ID: `src/AppModules/nwind_NorthwindOrdersModeldriven/AppModule.xml` on `ai-factory-nwt` `main` (`c1d9a85`) has the unique name only. So Test's ID comes from the import, and `factory-test` has no Northwind yet.
  - Microsoft's toolkit reads `appid` from the app's URL to build its grid and form URLs, so `main.aspx?appname=` alone, which Microsoft supports, is not enough.
- **Gate PR 36**, https://getai.ghe.com/GetAI-IP/factory-gates/pull/36, branch `gate-2539-playwright-step`, head `846105b`, into `release`. **`self-test` green (run 41723646); open, for Boroon to merge.** In `verify-in-test`:
  - the `settings` step moves up, after `setup-python`, before the checker and the import;
  - `gate.json` gains a required `ui`: `false`, or exactly `test_user`, `keyvault`, `test_user_cert` and `mda_app`, each checked against a narrow pattern;
  - new `lcp/app_in_test.py`, after the import, only when `ui` is set: asks Test, as the Test identity, for the app by its unique name, and writes `url=<Test URL>/main.aspx?appid=<Test's ID>`. It refuses an app that is missing, unmanaged, inactive, doubled or has no GUID;
  - a second `azure/login`, the same as the first, straight before the suite;
  - the suite runs only when `ui` is set, with the six sign-in variables spike 0.11 saw work, plus `TEST_SPECS_DIR` and `LCP_EVIDENCE_DIR`. It fails before any install when `tests/acceptance/ui` holds no spec. It installs with `npm ci --ignore-scripts --no-audit --no-fund --no-update-notifier` and Chromium, and runs with `--trace=off`. `KEYVAULT_NAME` and `LCP_KEYVAULT` go;
  - "Delete the test user's storage state" comes straight after the verifier sessions, `if: always()`, before the evidence is hashed, copied or uploaded. It also deletes any `trace.zip` in `evidence/`, and fails if either was left;
  - `projects/nwt/gate.json` holds Northwind's test user, vault, certificate and app.
- **Why `--trace=off`:** the kit's config keeps a trace on the first retry. A trace records the signed-in session's network, cookies included [inference], into `evidence/`, which goes to Blob for 400 days. The retry stays (plan 5.8).
- **Found:** `ai-factory-nwt`'s `LCP_TEST_ENV_URL` has no trailing slash, so the kit README's earlier proposal (`${{ vars.LCP_TEST_ENV_URL }}main.aspx`) would have built `...dynamics.commain.aspx`. The script joins them with one slash.
- **Checks, locally:**
  - 802 tests pass (12 new, 4 skipped by design);
  - `manifest.py verify`, `sha256sum --check --strict` (119 files) and `make_rulesets.py check` are clean;
  - 19 breaks of a copy (10 in the workflow, 9 in the two scripts), each caught by a test.
- **Read only, nothing changed in any tenant:** the lookup's exact query, once in `factory-lane-1` as Boroon. It answered as the script expects: `statecode` 0, and `ismanaged` false, which the script refuses, as Test holds managed only. The app's ID there is in neither repo. `factory-test` holds no Northwind app yet.
- **The plan's Appendix A edit, proposed, not made:** `docs/plans/spike-0.11/README.md`, "Plan edit for gate PR 36": the steps, the 5.7 trusted-script list and a 14.4 row.
- **Records:**
  - in gate PR 36: the gate README (a new section "The Playwright step (ADO 2539)", the file table, the manifest counts, the `test_workflow.py` bullet) and the kit README ("The gate step", the variable table, `--trace=off`, open item 2's role);
  - here: this file, `docs/plans/schedule.md` (2539's row and Friday's row, no date moves), the spike 0.11 README and `CLAUDE.md`'s gate row;
  - ADO 2539: a comment with the PR, the choices, the checks and this session's time and tokens. Its state is not moved (Proposed).

Decisions (Boroon, 27 November 2026, in one dialog):
- the Playwright step's test user, vault, certificate and app, and whether a project has UI tests, come from the project's `gate.json` ("gate.json (Recommended)");
- the app's ID is looked up in Test after the import ("Look it up in Test (Recommended)").

Files changed: `CLAUDE.md`, `docs/progress.md`, `docs/plans/schedule.md`, `docs/plans/spike-0.11/README.md`. In `factory-gates`, on branch `gate-2539-playwright-step`: `.github/workflows/lcp-gate.yml`, `lcp/project_settings.py`, `lcp/app_in_test.py` (new), `projects/nwt/gate.json`, `tests/test_project_settings.py`, `tests/test_app_in_test.py` (new), `tests/test_verdict_gate.py`, `tests/test_workflow.py`, `README.md`, `playwright/README.md`, `scripts.sha256`.

Open items:
- **Gate PR 36, for Boroon to merge.** Hashed files change in it (`lcp/project_settings.py`, `lcp/app_in_test.py`, `playwright/README.md`, `projects/nwt/gate.json`), but `scripts.sha256` changed with them and `self-test` is green, so "regenerate the manifest first" is not needed. If another gate PR merges first, rebase this one and make its manifest again.
- **`LCP_KEYVAULT`** in `ai-factory-nwt`'s `lcp-test` environment is not needed once PR 36 is merged; not set, and nothing changed there. `EVIDENCE_ACCOUNT` is still needed (3060).
- **Plan Appendix A**, at Boroon's word (the spike 0.11 README).
- **Not tested:**
  - any of it in a gate job (2539's first run);
  - the app's ID in Test, and whether it equals `factory-lane-1`'s;
  - whether the Blob copy's `az` session lasts through long verifier sessions (the same 7-minute question; for 3060);
  - `setup-node` with `lts/*` in `verify-in-test`, which failed on a GHE.com runner in spike 0.6. Its fix goes with spike 0.6's Copilot step fixes, in a later gate PR;
  - the verifier step still points at `.auth/mda.json` for a project with no UI suite (none yet).
- The `.gate-2539/` worktree stays until PR 36 is merged; then remove it with `git worktree remove` from the `factory-gates` clone.

Next steps: Boroon merges gate PR 36; then 3060's storage, 2520, 2529 and 2521, then 2539's first gate run on `ai-factory-nwt`. Its import brings the role "Northwind Orders User" and the app into `factory-test`, then Boroon assigns the role to the test user before the UI suite can pass.

Time and tokens (session `6662f51e`, measured before the last commit): active time 0 h 28 min (gaps over 10 minutes not counted, including the wait for Boroon's answer), from 27 Nov 16:30 to 27 Nov 22:37 (UTC+11). Tokens: 88,651 output; 19,554,399 processed in all, of which 18,776,364 were cache reads. From 1 local transcript.

## Session 61, 2026-11-27, branch `claude/session-61-2447-test-user-signin`

ADO 2447, spike 0.11: the `factory-test` test user signs in by certificate, headless in CI. Named "53. Stage 0 - Spike - Test user sign-in (2447)". On the laptop (desktop app), in its own worktree (`.claude/worktrees/session-61-2447`, from `origin/main` at `c7435f5`, with Session 60's branch merged in: it was not on `main` yet, and this session builds on it), and a `factory-gates` worktree (`.claude/worktrees/gate-2447-kit-signin`, from `release` at `2080a82`). The only session using `factory-test` and `getai-nwt-test` while it ran. Record: `docs/plans/spike-0.11/README.md`.

**Result: the exit test passes** (run 41622946, 03:12 UTC), with the kit's sign-in step fixed by **gate PR 34** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/34, **merged by Boroon on 27 November 2026**, `release` at `5826414`). As `getai-nwt-test` on a `getai.ghe.com` runner, with no secret in any repo: it read the certificate's secret with only Key Vault Secrets User on it; signed in as the test user by certificate, headless, with `CI` set, in 36 s, under Conditional Access (multifactor by the issuer rule); saved the storage state (23 cookies); and loaded `main.aspx` in `factory-test` as the test user from it (`WhoAmI`: the test user). Then the state was deleted.

Done:
- **`certificateUserIds`:** `[]` at 00:54 UTC; Boroon said the admin had set it; read back at 02:08 UTC, exactly the README value (the audit log: one "Update user" at 01:00:45 UTC, that field only).
- **The probe, at Boroon's word** ("Yes, write them"): `docs/plans/spike-0.11/` (`probe.yml` with modes `vault`, `signin`, `diagnose`; `signin_probe.py`; `diagnose.cjs`; `check_vars.sh`; `specs/ui-signin-probe-01.spec.ts`). Nothing is uploaded; the storage state, screenshots and evidence are deleted at the end of every job, and that step passed on every run.
- **The scratch, at Boroon's word** ("Yes, make both"): the private repo `GetAI-IP/signin-probe` (repo 5474206) and the federated credential `signin-probe-lcp-test` on `getai-nwt-test` (02:12 UTC). **Deleted at his word** ("Yes, close it out"): the credential at 03:39:25 UTC, then the repo at 03:39:27 UTC; read back gone (the repo HTTP 404; `getai-nwt-test` holds only `ai-factory-nwt-lcp-test`, no secret or certificate).
- **Six runs** (41604351 to 41622946, on Ubuntu 26.04 with Edge 157 already installed):
  1. `vault`: pass. Secrets User on the secret is enough; listing the vault and reading the certificate object are refused (HTTP 403). It stayed so in every run.
  2. `signin`, the kit on `release`: fail. `playwright-ms-auth` 0.0.19 never clicks "Use a certificate or smart card": its `isVisible` checks do not wait (Playwright: the timeout "is ignored").
  3. `diagnose` (the same sign-in with waits, printing each Entra page, saving no state): the link was there; certauth HTTP 200; then SSPR registration, **AADSTS50125** (the sign-in log at 02:21:46 UTC; Conditional Access success, no policy applied). No policy was changed; a message for the identity team was drafted.
  4. `vault` with a 7-minute wait: pass.
  5. `signin` with the first version of the fix: Entra went to certauth by itself, with no link (the user had signed in by certificate in run 3), then "Stay signed in?"; no SSPR page, because **an identity admin had registered an email method for the user at 02:51 UTC** (a GET AI team mailbox; the audit log's "Admin registered security info"). The step was still waiting for the link and failed with a clear message.
  6. `signin` with gate PR 34 as opened: **pass**, as above.
- **Gate PR 34, at Boroon's word** ("Yes, write it"), branch `gate-2447-kit-signin`: `playwright/lib/sign-in.setup.ts` drives Entra's pages itself with waits (the package's own Key Vault provider and certificate route; the link, the account-type chooser, or no link; "Stay signed in?"), saves the state with `storageState()`, fails with the page's heading and any AADSTS code, and keeps `authenticate()` only for a password outside CI; `playwright/lib/entra.ts` (new, no browser); five new kit checks and one against `isVisible` with a timeout; the kit README; `scripts.sha256` (117 files). Locally: 778 tests pass (4 skipped by design), `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean; the kit's 14 checks pass, type check passes. The tested code is byte-identical to the PR's.
- **The first-install import, gate PR 35, at Boroon's word** ("Write the first-install import fix"; https://getai.ghe.com/GetAI-IP/factory-gates/pull/35, branch `gate-2539-first-install-import`, from `release` at `5826414`): spike 0.10's finding 5, `--stage-and-upgrade` fails on a first install. A new step `in-test` before the import runs **`lcp/solution_in_test.py`**: it reads the managed zip's unique name and version (PR data, with the gate's XML guards), asks Test for that solution with `run_workflow.py`'s client and token as the Test identity, and writes `mode=install` or `mode=upgrade`; it fails on an unmanaged copy in Test, two rows, an unmanaged zip, an unreadable manifest or a Web API error. The import adds `--stage-and-upgrade` only for `upgrade`, and fails before `pac` on any other mode. Locally: 790 tests pass (12 new, 4 skipped by design), manifest, hashes (118 files) and rulesets clean. **Run for real, read-only, with Boroon's `az` sign-in standing in for the job's token:** against `factory-test` on the gate's pack of Northwind, `mode=install` ("not in Test: a first install"); against `factory-lane-1`, where Northwind is unmanaged, it refused, exit 1. Plan Appendix A's import step is a proposal at his word.
- **Gate PR 36, the Playwright step** (written by Session 62, handed off at Boroon's word): **merged by Boroon on 27 November 2026, 11:40 UTC** (`release` at `93b68b8`, its tree the same as the tested head `846105b`). **Read back on `release` here:** 802 tests pass (4 skipped by design), `manifest.py verify`, `sha256sum --check --strict` (119 files) and `make_rulesets.py check` clean, `pending-scripts.txt` 2. Then the three merged gate worktrees and their local branches were removed (`.gate-2539` in Session 62's folder, `gate-2539-first-install`, `gate-2447-kit-signin`), each clean and in `release` first. Session 62's planning branch is merged into this one (one clash in this file, kept from this session with PR 36's result added).
- Records: the spike README (result, six runs, eleven findings, the message, four proposals); `factory-test` README (where it stands, the test user's row, findings 14 and 17 settled, 16 confirmed, 17 and 18 new, the CA key); this file; `docs/plans/schedule.md` (2447's status only, no date moves); `CLAUDE.md` (the spike 0.11, `factory-test` and gate rows); ADO 2447's body; a comment on ADO 2541 (the CA key).
- Not touched: any tenant policy, `factory-test`'s data, the gate's workflow, and the test CA key in `~/factory-test-ca`.

Decisions (Boroon, 27 November 2026): write the probe and workflow; make the scratch repo and the credential; write the kit's sign-in fix as a gate PR; close the spike out (delete the scratch, 2447 to Done); **the test user's access to Northwind comes from a role in the Northwind solution** ("Role in the solution"), not from a role assigned by hand in `factory-test`; make that role ("Yes, make it"); write the first-install import fix ("Write the first-install import fix").

Files changed: `CLAUDE.md`, `docs/progress.md`, `docs/plans/schedule.md`, `docs/plans/factory-test/README.md`, `docs/plans/factory-test/northwind_role.py` (new), `docs/plans/spike-0.11/` (new). In `ai-factory-nwt`, on branch `2546-northwind-orders-user-role`: `src/Roles/Northwind Orders User.xml`, the app's two `AppModule` files, `src/Other/Solution.xml`. In `factory-gates`, on branch `gate-2539-first-install-import`: `lcp/solution_in_test.py`, `tests/test_solution_in_test.py`, `tests/test_workflow.py`, `.github/workflows/lcp-gate.yml`, `README.md`, `scripts.sha256`. On branch `gate-2447-kit-signin`: `playwright/lib/sign-in.setup.ts`, `playwright/lib/entra.ts`, `playwright/kit-tests/kit.check.ts`, `playwright/README.md`, `scripts.sha256`.

Open items:
- **Gate PR 34: merged by Boroon on 27 November 2026, 03:37 UTC** (`self-test` green, run 41624586; `release` at `5826414`, its tree the same as the tested head `b34abb8`). Whichever other 2539 gate PR comes next rebases on it and makes its manifest again if it changes hashed files.
- **The gate's Playwright step** (proposal 2): done as gate PR 36 (Session 62), merged by Boroon on 27 November 2026, with its settings in `gate.json` (his choice).
- **The test CA key can be destroyed** (proposal 4): Boroon deletes `~/factory-test-ca/factory-test-ca.key`, then its passphrase from his password manager.
- **Plan 5.3's role** (proposal 3): Key Vault Secrets User on the secret, at Boroon's word.

Next steps: gate PRs 35 and 36 are merged (`release` at `93b68b8`). Then 2546's DG9 and 2539, as the open item "What the Stage 1 exit test (2539) still needs" lists.

**The test user's access to Northwind** (the kit README's open item 2; `factory-test` README, finding 19). Read in `factory-lane-1` as Boroon: Basic User held none of the 96 privileges on Northwind's 12 user-owned tables, the app `nwind_NorthwindOrdersModeldriven` was shared only with System Administrator and System Customizer, and `NorthwindTraders` 1.0.0.6 held no security role. Boroon chose a role in the solution ("Role in the solution"), then **"Yes, make it"**:
- **Made in `factory-lane-1`** (27 November 2026, 03:53 UTC, as Boroon, by the Web API with the solution header; script `docs/plans/factory-test/northwind_role.py`, modes `make` and `show`): "Northwind Orders User", root business unit, in `NorthwindTraders`. `nwind_orders`: Create, Write, Delete, Append at user level, Read and Append To at organisation level; the other 11 tables: Read and Append To at organisation level; no Assign or Share. The app is shared with it and published. Read back: matches the design. **Dataverse also gave the new role 9 privileges of its own** (organisation level: read on SDK messages, their steps and images, plug-in types and assemblies, SharePoint documents; read, write and create on SharePoint data); kept.
- **The export as the source:** a fresh export just before the change equalled `ai-factory-nwt` `main` byte for byte (215 files). After it, exported both kinds and unpacked with `Both` (216 files): the diff is the role file, the app's role list in its two halves, and the role as a root component, nothing else.
- **The gate's offline steps pass on the commit** (from `release` `5826414`): lane `none`, protected paths, specs, builders, both packs, the manifest (1 security role), every lint, and the export-diff plan (`role_added`, the app twice); the **Merge Danger pre-floor is 7** (high, two-way door, auto-merge never), with 2 verifier sessions.
- **Pull request 2 in `ai-factory-nwt`**, https://getai.ghe.com/AI-Business-Solutions/ai-factory-nwt/pull/2, branch `2546-northwind-orders-user-role`, into `main`: **merged by Boroon on 27 November 2026, 04:25 UTC** (`main` at `c1d9a85`; `integration` still at `8056437`, moved at his word). No gate ran on it (2521).
- **After the merge:** the role reaches `factory-test` with the gate's first managed import of Northwind (which waits on the first-install import fix), then Boroon assigns it to the test user (`pac admin assign-user --environment https://factory-test.crm6.dynamics.com/ --user factory-test-nwt@getai.com.au --role "Northwind Orders User"`). `integration` moves with `main` at his word. **Checked 27 November 2026, 04:33 UTC:** `factory-test` holds neither `NorthwindTraders` nor the role yet; Boroon's first try at the assign stopped in zsh on the command's `<...>` placeholder, and would have failed anyway (no role).

ADO 2447: Proposed, then Building, then **Done at Boroon's word** (rev 7, 03:40 UTC), with a Session 61 section in its body. Its dates are not moved. ADO 2541: a comment that the test CA key can now be destroyed.

Time and tokens (session `05ed2ab1`, `--root` the main folder's project transcripts): to 2447's close-out (in its body), active time 1 h 29 min, from 26 Nov 17:08 to 27 Nov 14:40 (UTC+11); tokens 189,510 output, 48,376,125 processed, of which 47,681,726 cache reads. **Whole session, measured before the last commit** (after 14:40, the Northwind role, in ADO 2546's comment, to 15:02; then the first-install import, in ADO 2539's comment): active time 2 h 07 min (gaps over 10 minutes not counted), from 26 Nov 17:08 to 27 Nov 16:27 (UTC+11). Tokens: 287,852 output; 95,898,212 processed in all, of which 94,925,353 were cache reads. From 1 local transcript.

## Session 60, 2026-11-27, branches `claude/session-60-progress-snapshot-main` and `claude/session-60-progress-records`

After the morning's dashboard sync (146 stories, 23 of 41 scheduled done, 94 sessions), which still ran the script from `claude/session-21-progress-dashboard`, Boroon asked whether the snapshot should go on `main`, then said "Yes, open the PR". On the laptop (desktop app), in a worktree outside the shared folder, from `origin/main` at `c7435f5`. No gate, tenant or ADO change.

Done:
- **The dashboard's three files brought to `main`** from `claude/session-21-progress-dashboard` (6 commits ahead of `main`, 239 behind): `tools/progress_snapshot.py`, `docs/plans/progress-dashboard.md`, and `tools/session_usage.py`'s `--json` option. `main` had not touched any of the three since the branch left it, so they come over as they are. `session_usage.py --json` checked: 94 rows.
- **Left behind:** the branch's 11 November edits to `CLAUDE.md` and this log, which are out of date. In their place: a `CLAUDE.md` row for each new file, this entry and the open item on branches left off `main`.
- **Not added:** the branch's extra end step in `CLAUDE.md` (sync the dashboard at each session's end). The daily scheduled sync does that job now; adding the step is Boroon's call.

Decisions: the dashboard script lives on `main` (Boroon, 27 November 2026).

Files changed: `tools/progress_snapshot.py` (new), `docs/plans/progress-dashboard.md` (new), `tools/session_usage.py`, `CLAUDE.md`, `docs/progress.md`.

- **Pull request 77 merged by Boroon on 27 November 2026** (`main` at `483c043`).
- **Dashboard synced again, from `main`** (at Boroon's word, 27 November 2026, 01:06 UTC): 146 stories, 24 of 41 scheduled done (one more than the morning), 93 sessions. Old snapshot files kept. The session count fell from 94 to 93 between the two runs; not looked into.

Open items: `claude/session-21-progress-dashboard` can be deleted, at Boroon's word; the how-to's line about that fallback branch, and the scheduled task's fallback, can then go. Why the session count fell by one is not checked.

Next steps: none for this work.

Time and tokens (no story body: this session belongs to no ADO story; session `02fef4e3`, measured before the commit): active time 0 h 16 min (gaps over 10 minutes not counted), from 27 Nov 11:26 to 27 Nov 16:40 (UTC+11). Tokens: 14,551 output; 3,704,110 processed in all, of which 3,385,600 were cache reads. From 1 local transcript.

## Session 60, 2026-11-27, branch `claude/session-60-2541-test-user`

ADO 2541: finish bootstrapping `factory-test` with its test user. Named "52. Stage 1 - Add - Test user certificate sign-in (2541)". On the laptop (desktop app), in its own worktree (`.claude/worktrees/session-60-2541`, from `origin/main` at `c7435f5`). The brief said the identity admin had just loaded the test CA's `.cer` and the test user's `certificateUserIds` value.

Done:
- **Read back the admins' work, read only, as Boroon** (Graph through `az rest`; 27 November 2026, 00:27 to 00:38 UTC). Records: README "What exists now" and findings 13 to 16.
  - The test user: enabled, member, AU, one Power Apps Premium licence, the only member of `factory-cba-test-users` (security group, not mail enabled).
  - **Could not read directly** (HTTP 403 for Boroon on v1.0 and beta): the PKI container and its CA, and the certificate sign-in policy. Microsoft lists Privileged Authentication Administrator or Authentication Administrator for the first, and the CLI's token has neither `PublicKeyInfrastructure.Read.All` nor `Policy.Read.All`. **Read instead from the directory audit log**, which shows each change's old and new values:
    - the PKI container `factory-test-ca` (made 26 November, 03:54 UTC) holds one root CA, `CN=GET AI factory test CA, O=GET AI`, added at 06:03 UTC with no CRL. Its subject key identifier `84C7154B…` matches the test CA's public certificate, read from `~/factory-test-ca/factory-test-ca.pem` (the key was not touched);
    - certificate sign-in went from off (target All users) to on for `factory-cba-test-users` only (04:03 UTC). The test CA is also scoped to that group (06:09 UTC), which was not asked for;
    - an authentication rule on the test CA's issuer: **multifactor, affinity High** (06:07 UTC). The tenant defaults stay single factor and Low. Multifactor means no Conditional Access exclusion is needed (README step 6, the admins' choice);
    - the username binding `IssuerAndSerialNumber` to `certificateUserIds`, priority 4, High (04:06 UTC), added after the three bindings already there. It is policy-wide, not for this CA alone (finding 15).
  - **The test user's `certificateUserIds` is empty** (finding 14). It read `[]` on v1.0 and beta with `ConsistencyLevel: eventual`, a tenant search for the value finds nobody, and the audit log has no change to the user after 26 November 03:53 UTC. Re-read at 00:37 UTC, still empty. Microsoft's CBA page says a High affinity rule removes every Low binding, so 2447 cannot sign in until the admins set it.
- **Step 7: Basic User for the test user in `factory-test`** (Boroon: "Yes, assign it now"). `pac admin assign-user --environment <id> --user factory-test-nwt@getai.com.au --role "Basic User"`, pac 2.15.1, 00:35 UTC, 17 s. Read back by the Web API: one user, root business unit, Basic User only, Read-Write access mode, enabled, licensed.
- `docs/plans/factory-test/README.md`: where it stands; five rows in "What exists now" (the test user, trust store, certificate sign-in, binding rules, the user's role) and the Test CA row's read-back; section 1's status, step 6's strength and step 7; findings 13 to 16.
- `docs/plans/schedule.md`: 2541's status (Done), 2447's note (it now waits only on `certificateUserIds`, moved to it from 2541), and a Changes entry. No date moves.
- This file: the `factory-test` line in Current state, item 2 of "What the Stage 1 exit test still needs", and this entry. `CLAUDE.md`: the `factory-test` row.
- ADO 2541: a Session 60 section in its body, with this session's time and tokens (rev 12). Then, at Boroon's word, **Done** (rev 13), with the time line updated to the whole session. ADO 2447: a comment saying it now carries `certificateUserIds`.

Found: OpenSSL 4.0.3 printed a different SHA-1 fingerprint when `-fingerprint` and `-ext` were in one `openssl x509` command. On its own, it agrees with `shasum`, and with the README's thumbprints (finding 16).

Decisions (Boroon, 27 November 2026):
- Basic User now, before `certificateUserIds` is set.
- **2541 to Done now**, with `certificateUserIds` tracked under 2447. ADO 2541 is Done; 2447 has a comment saying so. Its dates are not moved.
- **2447 runs in a new session**, later, once the admins say `certificateUserIds` is set.

Files changed: `CLAUDE.md`, `docs/progress.md`, `docs/plans/schedule.md`, `docs/plans/factory-test/README.md`.

Time and tokens (in 2541's body; session `cdf4b4b9`, measured before the last commit, `--root` the main folder's project transcripts): active time 0 h 19 min (gaps over 10 minutes not counted), from 26 Nov 17:07 to 27 Nov 11:42 (UTC+11). Tokens: 53,520 output; 12,683,084 processed in all, of which 12,193,271 were cache reads. From 1 local transcript.

Open items:
- **For 2447: the admins set the test user's `certificateUserIds`** to the value in README section 2, step 3. Boroon to ask them.
- The CA key stays in `~/factory-test-ca` until 2447 signs in (Session 58).

Next steps (2447, in a new session):
1. Read `certificateUserIds` back as Boroon: `GET /users/factory-test-nwt@getai.com.au?$select=authorizationInfo` with `ConsistencyLevel: eventual`. It must equal the README value exactly.
2. Spike 0.11: the test user signs in from the vault's certificate (`kv-getai-factory-aue`, secret `factory-test-nwt`), read as `getai-nwt-test`. Expect a multifactor claim (the rule is multifactor), and check the sign-in log names the `IssuerAndSerialNumber` binding.

## Session 59, 2026-11-26, branch `claude/session-59-records-sync`

Boroon asked what is open today, then: "bring everything that is pending up to date". On the laptop (desktop app), in its own worktree (`.claude/worktrees/session-59-records-sync`, from `origin/main` at `014d14c`). Records only: no gate, tenant or ADO change. No session was running when it started.

Found: the local `main` in the main folder was 136 commits behind (at Session 32), and ten session branches held records that never reached `main`.

Done:
- **Merged every pending session branch into this one**, oldest first, keeping every entry: Session 32's `Uploads` note, 34 (2509), 37 (the this-week schedule), 38 and 40 (2538), 53's close-out, 54 (spike 0.10), 55 (spikes 0.6 and 0.20), 56's closing summary and 58's 2541 work (the test CA, vault and certificate). Where `main` had a newer version of the same line (the schedule's rows, `CLAUDE.md`'s gate row), `main`'s won.
- **Two approved edits that had never reached `main`:** Session 37's plan edit (11.1 and a 14.4 row: each Stage 0 spike runs before the first build that needs it; Boroon, "yes, do it", 23 November 2026) and Session 34's "Regenerate the manifest first" rule in `CLAUDE.md`.
- **This log:** today's entries put in session order (58, 58, 57, 56, 55, 54, 53), and 38 above 37; a blank line before every heading. Note: two of today's sessions both called themselves Session 58 (the pac pin and 2541); their branch names tell them apart.
- **Current state and Open items brought up to date:** the gate at `2080a82`; spike 0.10's two gate changes (pac done, the first-install import not); `factory-test`'s vault and certificate; the exports' home and that it is empty; the spikes run on real services; the second approvers (named 23 November); the copies across two repos (Session 57's rule). Seven "Done" items whose own text said to drop them after one session are dropped. New at the top of Open items: what 2539 still needs, the plan edits waiting on Boroon, and the branches left off `main`.
- `docs/plans/schedule.md`: the week table's marks for Wed 25 to Fri 27, 2447's note, the mining cut-off's note, and a Changes entry. No date moved.
- `CLAUDE.md`: the plan's line map (11 onwards moved by Session 37's edit), the plan row, and the `factory-test` row (Session 58's vault and certificate).
- **ADO read, not changed:** the state, Start and Finish Dates of 23 items (2427 to 3106, the schedule's order table, and Feature 2464) match the schedule.
- **The two export folders are empty** (read by the Microsoft 365 connector: `Uploads` by its item ID, and `Factory session exports`, last changed 21 November). So no engineer export has arrived for 2548, and today is the D5 cut-off.
- **The main folder's local `main` fast-forwarded** to `origin/main` (`014d14c`). Its untracked `docs/plans/spike-0.17/engineer-how-to.md` (21 November) is left as it was: not this session's.

Left off `main` on purpose: `claude/session-21-progress-dashboard` (Boroon to say), `claude/sharp-wright-1muptp` (`CLAUDE.md` keeps it off), and two empty branches from 2 November.

Files changed: `CLAUDE.md`, `docs/progress.md`, `docs/plans/schedule.md`, `docs/sources/plan-v3.1.md` (Session 37's edit, merged), and everything the merged branches carry (`docs/plans/spike-0.6/`, `spike-0.10/`, `spike-0.20/`, `factory-test/`, `spike-0.17/README.md`).

Time and tokens (no story body: this session belongs to no ADO story; session `bc4ce0bb`, measured before the commit): active time 0 h 11 min (gaps over 10 minutes not counted), from 26 Nov 16:46 to 26 Nov 16:58 (UTC+11). Tokens: 53,425 output; 18,160,450 processed in all, of which 17,819,219 were cache reads. From 1 local transcript.

Next steps: the list at the top of Open items, "What the Stage 1 exit test still needs".

## Session 58, 2026-11-26, branch `claude/session-58-pac-2-15-1-0cecec`

ADO 2539 (the Stage 1 exit test, Fri 27 Nov): the gate's pac pin from 2.4.1 to 2.15.1. On the laptop (desktop app), started by another session; named "51. Stage 1 - Build - Gate pac pin to 2.15.1 (2539)". Planning branch in its own worktree from `main` at `38ae0aa`. Gate branch `gate-2539-pac-2-15-1` in a fresh clone in the scratchpad, from `release` at `2709f49`. No gate PR was open when it started (Session 53 had none yet), so this one went first.

Read for it: `CLAUDE.md`; the top of this file with Session 57's entry; the register's pac row and A1's pac part; plan Appendix A's `PAC_VERSION` and .NET lines; spike 0.10's README on Session 54's branch `claude/session-54-2459-test-env` (finding 11 and what its probe ran on each version); in `factory-gates`, every line that names 2.4.1.

Decision (Boroon, 26 November 2026, given to the session that started this one): **"Yes, move to 2.15.1"**, before the exit test. An exception to his rule that every pin holds through the exit test (his only earlier exception was the `Both` pack case).

Done:
- **NuGet checked** (26 November 2026): pac 2.15.1 is listed, not deprecated, and every tool file is under `tools/net10.0`, so `setup-dotnet` `10.0.x` stays. The newest is 2.16.1.
- **Gate PR 33**, https://getai.ghe.com/GetAI-IP/factory-gates/pull/33 (commit `2a194ed`, `self-test` green, run 41366501), for Boroon to merge:
  - `lcp-gate.yml`: `PAC_VERSION: "2.15.1"`, its comment now says why (the old one, "matches Microsoft's OIDC sample", was true only of 2.4.1); the two `setup-dotnet` comments name 2.15.1.
  - `tests/test_workflow.py`: the checked pac and .NET pair is 2.15.1 and `10.0.x`.
  - `README.md`: a section, "The pac pin (ADO 2539)", finding 21, the status line, and five lines that named 2.4.1 as the pin. History is left as history, and so is `lcp/pack_offline.py`'s docstring (it names what the spikes ran, and it is hashed).
  - **Nothing hashed changed**, so `scripts.sha256` is as on `release`: no "regenerate the manifest first".
- **Checks** (venv `~/.venvs/factory-gates`, Python 3.15, Finder's files deleted first): 778 tests pass (4 skipped by design); `manifest.py verify`, `sha256sum --check --strict` (116 files) and `make_rulesets.py check` clean. A copy broken two ways (`PAC_VERSION` 2.16.1; one `setup-dotnet` on `8.0.x`) failed the pin test both times.
- `docs/component-register.md`: the pac row (the gate's pin 2.15.1 by gate PR 33, at Boroon's word, and why; its "Last checked"), the "Decided" paragraph (a second exception), the A1 summary's pac line, and a "What happened" line under pac's notes. No other pin moved.
- ADO: a Session 58 section in 2539's body (with this session's time and tokens) and in 3106's body (pac's part done early; the round may still move pac to the newest). No new story, no date moved.
- `docs/plans/schedule.md`: 2539's and 3106's notes (and 2539's stale "gate PR 30, open" now says merged), and a Changes entry. No date moved.
- `CLAUDE.md`: the `factory-gates` row names gate PR 33.

Found:
- Spike 0.10 ran 2.15.1 for the lane identity's federated sign-in, the export, the `Both` unpack, the offline pack and the checker; it imported into Test and signed in as the Test identity on 2.4.1 only. So 2.15.1's `pac solution import` and the Test identity's sign-in on 2.15.1 are first tried in 2539's run. Said in gate PR 33 and the gate README.
- The gate README's `tests/` row still says 721 tests (778 since gate PR 31), as Session 57 found. Not changed here (outside the pin).

- **Plan edited at Boroon's word** ("Yes, edit the plan", 26 November 2026, after pull request 74 opened): Appendix A's `PAC_VERSION` line (1775) and two .NET comments (1908, 2066) now match gate PR 33 byte for byte; 5.3 (line 491) says the gate pins 2.15.1 and why; a 14.4 row, "The gate's pac pin". `CLAUDE.md`'s plan row lists the edit, and its line map moves sections 15 and the appendices down one line.

Files changed: `CLAUDE.md`, `docs/progress.md`, `docs/component-register.md`, `docs/plans/schedule.md`, `docs/sources/plan-v3.1.md`. In `factory-gates` (gate PR 33): `.github/workflows/lcp-gate.yml`, `tests/test_workflow.py`, `README.md`.

Time and tokens (in 2539's body; session `48f1543d`, measured before the last commit): active time 0 h 36 min (gaps over 10 minutes not counted), from 26 Nov 16:00 to 26 Nov 16:36 (UTC+11), the plan edit included. Tokens: 55,408 output; 13,344,354 processed in all, of which 13,014,786 were cache reads. From 1 local transcript.

Open items:
- **Done: Boroon merged gate PR 33 and pull request 74** (26 November 2026; below).
- **Session 53's gate PR** for the other two 2539 fixes (the first-install import check, the retry on 0x80060888) starts from `release` at `2080a82`. Gate PR 33 touched no hashed file, so there is no manifest clash; expect a small text merge in the gate README if it adds a section there.
- **3106** may still move pac from 2.15.1 to the newest after the exit test, by its own gate PR, and edit the plan's lines again at Boroon's word.

Planning pull request: https://github.com/boroonmahanta/overnight-ai-factory/pull/74, **merged by Boroon on 26 November 2026**.

Next steps:
1. Done: gate PR 33 and pull request 74 merged, and `release` read back.
2. 2539's run is the first time the gate runs pac 2.15.1 on a runner, including the import into Test and the Test identity's sign-in.

**Later the same day (26 November 2026).** Boroon merged gate PR 33 (05:36 UTC, `release` at `2080a82`) and planning pull request 74 (05:39 UTC, `main` at `93ad637`, with the plan edit). Then, at his word ("read release back, update progress.md"), on branch `claude/session-58-pac-readback` from `main` at `93ad637`:
- **`release` read back** from a fresh clone, Finder's files deleted first. The merge's tree is the same as gate PR 33's head (`2a194ed`), which `self-test` passed (run 41366501). `PAC_VERSION` is 2.15.1, and both `setup-dotnet` steps are `10.0.x` with the 2.15.1 comment. 778 tests pass (4 skipped by design). `manifest.py verify`, `sha256sum --check --strict` (116 files) and `make_rulesets.py check` are clean, and `pending-scripts.txt` holds 2 (`cs-runner/run.mjs`, `run_holdout.py`). No gate PR is open.
- **The plan on `main` matches `release`**: Appendix A's `PAC_VERSION` line and two .NET comments are the same, byte for byte.
- The records that said "open for Boroon" now say merged: `CLAUDE.md`'s gate row and plan row, the register's pac row, the schedule's 2539 note and Changes entry, and the Session 58 sections of ADO 2539 and 3106. No date moves, no state moves.
- Planning pull request 75, https://github.com/boroonmahanta/overnight-ai-factory/pull/75, opened at Boroon's word, for him to merge.
- Time and tokens, the whole session including this read-back (in 2539's body, replacing the earlier line; session `48f1543d`, measured before the closing commit): active time 0 h 42 min (gaps over 10 minutes not counted), from 26 Nov 16:00 to 26 Nov 16:43 (UTC+11). Tokens: 68,774 output; 17,485,312 processed in all, of which 17,113,889 were cache reads. From 1 local transcript.

## Session 58, 2026-11-26, branch `claude/session-58-2541-test-ca`

On the laptop (desktop app), in its own worktree (`.claude/worktrees/session-58-2541-test-ca`, from `origin/main` at `38ae0aa`). Started as a second session for ADO 2739, then moved to 2541 at Boroon's word.

Done:
- **Stood down on 2739.** Session 57 was already running on it, with `factory-manifestos` PR 2 and gate PR 32 open. Boroon: "Yes, stand down". Nothing was made for 2739 here: no ADO update, pull request, branch or commit.
- **2541: the test CA is made** (Boroon, "Yes, make it now"). The identity admins asked for the `.cer` for the trust store (step 3 of the message Boroon sent on 24 November). The plan made the CA only when signing the test user's certificate, after the Key Vault, which waits on the resource group. The CA does not need the vault, so it was made now:
  - `docs/plans/factory-test/test-ca.cnf` (new; no secret): the CA's subject and extensions, and the test user's certificate extensions for the later signing, with the commands in its header. Checked first with a throwaway key and a dummy signing request in the scratchpad (deleted after).
  - The real run, in Boroon's Terminal panel: an RSA 3072 key encrypted with AES-256 under a passphrase he typed and keeps in his password manager, then the self-signed root. `O=GET AI, CN=GET AI factory test CA`, valid to 25 November 2028, no CRL point. Read back: the key file is encrypted, the `.cer` holds the public certificate only, the PEM and `.cer` match. The serial, the SHA-1 thumbprint and the SHA-256 fingerprint are in the README (section 2, step 3).
  - The files are only on Boroon's laptop, in `~/factory-test-ca` (mode 700). The `.cer` is the file to send.
- **The resource group exists, in another subscription** (3060 step 1). The admin made `rg-getai-factory-aue` in `GET AI - Operations - SPD Benefit`, not `AzureCSP_GetAI_CloudandDataPlatforms` (found by a side session of Boroon's; read back here by `az`): `australiaeast`, Succeeded, Boroon Owner on the group only; the Key Vault provider registered, `kv-getai-factory-aue` free. README section 2 and a comment on ADO 3060 (with the subscription ID) say so. Searching for it made `az` install its `resource-graph` extension (Microsoft's; `az extension remove --name resource-graph` takes it off).
- **Boroon sent the admins the `.cer`** (26 November 2026); they will upload it after lunch.
- **The Key Vault and the test user's certificate exist** (3060 step 2, 2541; Boroon, "Yes, create them", each read back by `az`):
  - `kv-getai-factory-aue` in `rg-getai-factory-aue`, Australia East, Azure RBAC, soft delete 90 days; Boroon is Key Vault Administrator on it.
  - The certificate `factory-test-nwt`: the vault made the key (RSA 3072, exportable) and the request; Boroon signed it with the test CA in his Terminal panel; it was merged back. Issued by the test CA, to 26 November 2027, secret content type `application/x-pkcs12` (what the Playwright kit needs). Chain checked with `openssl verify`; the public key matches the request.
  - `getai-nwt-test` has **Key Vault Secrets User on the secret `factory-test-nwt` only**, not Certificate User on the certificate as the README and 3060 had it: the kit reads the certificate as a secret. Told to Boroon before he agreed. 2447 proves the read.
  - The `certificateUserIds` value for the admins (Microsoft's format, serial bytes reversed): `X509:<I>O=GET AI,CN=GET AI factory test CA<SR>1f6ff3f2628c7c9ab4adf2c3640ba4d8428e8504`. In the README with how they can check it.
  - The evidence storage account (3060 step 3) is not made: it needs Boroon's choice of how long evidence is kept.
- **ADO 2541 (rev 10):** a Session 58 section in its body and this session's time and tokens. It stays Building; no date moved. **ADO 3060:** two comments (the subscription; the vault and certificate). It stays Proposed.

Files changed: `docs/plans/factory-test/test-ca.cnf` (new), `docs/plans/factory-test/README.md` (where it stands; the "What exists now" table; section 1 step 4; section 2 steps 1 and 3), `docs/plans/schedule.md` (2541's status only; no date moves), `docs/progress.md` (this entry).

Open items:
- **Boroon: send the admins the `certificateUserIds` value** above, for the test user (step 5 of his message). If they want to check it, `~/factory-test-ca/factory-test-nwt.cer` is the user's public certificate.
- **The CA key is kept for now** (Boroon, 26 November 2026), in `~/factory-test-ca`, until 2447 signs in as the test user; then destroy it at his word (delete `~/factory-test-ca/factory-test-ca.key`, then its passphrase from his password manager; the key is encrypted, so a plain delete is enough) and note it in the README and ADO 2541.
- 3060's storage account: how long evidence is kept (Boroon); then the account, its `nwt` container and Storage Blob Data Contributor for `getai-nwt-test` on that container. And `LCP_KEYVAULT` (`kv-getai-factory-aue`) and `EVIDENCE_ACCOUNT` in `ai-factory-nwt`'s `lcp-test` environment (3059).
- Plan 5.3 and 3060 still say Certificate User on the certificate; a plan edit, at Boroon's word, if 2447 confirms the secret-scoped role.

Next steps:
1. The admins upload the `.cer`, make the test user and its group, turn on certificate sign-in for the group, add the binding rules and set `certificateUserIds`.
2. Boroon gives the test user Basic User in `factory-test` (README section 1, step 7).
3. 2447 (spike 0.11) signs in as the test user from the vault's certificate.

## Session 57, 2026-11-26, branch `claude/session-57-2739-move-staging`

ADO 2739 (DG8, D1), and Session 56's open items for 2740. On the laptop (desktop app), Laptop C, in its own worktree (`.claude/worktrees/session-57-2739`, from `origin/main` at `3b05634`, with Session 56's branch `claude/intelligent-wright-r9lpw9` merged in; both log entries kept, and the register keeps Session 56's kit rows, which already held pull request 68's). Session named "50. Stage 1 - Build - Move staging to GetAI-IP (2739)", top level, as Boroon asked. An earlier session started with an older brief for 2739 ("Move day-gate files to GetAI-IP") was interrupted at once, then stood down and changed nothing (its last message; the GHE repos hold only this session's branches).

Read for it: `CLAUDE.md`, the top of this file with Session 56's entry, `docs/component-register.md` ("Kits", "A1 first pass"), `staging/README.md`, D1 and DG8 in `docs/plans/stage-1-day-gate-plan.md`, `docs/plans/schedule.md`; in `factory-gates` (`release` at `f8bbda9`, after gate PR 31): both workflows, `dependabot.yml`, `tools/copilot/`, `requirements-test.txt`, `lcp/manifest.py`, `pending-scripts.txt`, the README, `tests/test_manifest.py` and `test_check_spec.py`'s skip; in `factory-manifestos` (`main` at `fd2e268`): the README and the ruleset.

Decisions (Boroon, 26 November 2026, asked in this session):
1. **The pin-round story's dates: Wed 2 to Thu 3 Dec.**
2. **The kit moves as a pure move.** The gate's "Locked Playwright suite" step is not changed in gate PR 32; its fix (the kit README) comes by its own gate PR once the test user exists and the values' source is chosen.
3. **The private Spec Kit catalog (DG8 step 5) comes after the Stage 1 exit test,** not in the move.
4. **Copies across two repos stay the same by two linked pull requests,** one in each repo, each linking the other, merged the same day (DG8 step 6). Applied to the glossary and ADR formats, and, by this session, to the two gate copies (`check_spec.py` and the scenario schema). Written in the `factory-manifestos` README and `CLAUDE.md`.

Done:
- **ADO:** 2740 moved to Done (Boroon's word, 26 November), Finish Date not moved, with a "Session 56" section in its body (the first pass, the updates due, his decisions, the read-back, and Session 56's time and tokens line). **New story 3106**, "A1 pin round 1: move the kits checked in 2740's first pass, and add Dependabot coverage": User Story, Proposed, tags `factory-build`, `stage-1`, `session-57`, parent 2542, Wed 2 to Thu 3 Dec, predecessors 2539, 2739 and 2740; the spec from Session 56's entry, corrected for the read-back (Copilot CLI from 1.0.114; Dependabot already watches `/tools/copilot`). **This process has no Work Size field**, so "M, proposed" is in its body. 2739 moved to Building.
- **Read back from `factory-gates`** (fresh clone, `release` at `f8bbda9`; read only, no pin moved): all nine action pins match their tags (`git ls-remote`), each comment the version alone; **create-github-app-token is already 3.4.0** (Dependabot's gate PR 17, merged 23 November); no Dependabot pull request is open (codeql-action 4.39.5 came out after the Monday 23 November run). **Copilot CLI is 1.0.114** (gate PR 18), and Dependabot already watches its lockfile weekly. `PAC_VERSION` is 2.4.1. `requirements-test.txt`: PyYAML 6.0.3 alone, 48 hashes (6.0.4 exists, 21 November, not read). The register is corrected: the actions and Copilot CLI rows, a PyYAML row, the summary, the Dependabot proposal (point 2 is in place), "Read back on the laptop", and the item gone from "Not in the register yet".
- **`GetAI-IP/factory-manifestos` pull request 2** (https://getai.ghe.com/GetAI-IP/factory-manifestos/pull/2): a subtree split of `staging/factory-manifestos/` (10 commits, Sessions 18 to 52) merged beside the standards, then one commit adapting five files for the new home (the README, written for the repo; `spec-kit/README.md`, the bundle README and a `bundle.yml` comment, since the catalog comes later; `locked-scenarios.md`, the kit's new place), and a README line for the schema copy. **While it ran, `main` took Session 53's planning pull request 69**, which changed `conventions/locked-scenarios.md` (open points 1, 2 and 5, step 4); this branch took `main` (both log entries and both schedule notes kept), the folder was split again, and that update merged into pull request 2's branch too, so the move carries the newest staged files. Every other file is byte for byte as staged; `check_spec.py` matches the gate's, and `scenario.schema.json` the gate's `lcp/scenario.schema.json`. **Merge it with "Create a merge commit"** to keep the history. Spec Kit stays 1.4.3.
- **Gate PR 32** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/32), from `release` at `f8bbda9`, after Boroon merged gate PR 31 (3027): `playwright/`, 72 files byte for byte from `main` (pull request 68); the README (a row, the hashed list, a section on the kit, the schema row's note); `scripts.sha256` made again last (release's 44 lines unchanged, plus 72). Checks: 778 tests pass with none skipped (the four `factory-manifestos` cross-checks ran, since the clones sat side by side, and passed against pull request 2's branch); `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean; the kit, in a copy outside the clone, offline from a copy of Session 52's npm cache (no download): `npm ci --ignore-scripts` (58 packages), type check, `--list` (6 tests in 4 files), 9 self-checks passed; the 52 vendored files match Microsoft's blobs at `3233f3e`. **`self-test` passed on the pull request** (run 41335511). **Nothing hashed changed after the manifest was made**, so no "regenerate the manifest first".
- `CLAUDE.md`: end step 3 says to run `tools/session_usage.py` in cloud sessions too (Session 56's finding); the day-gate sentence and the `staging/` row say where the files went and the rule for copies across two repos. `staging/README.md`, DG8 in the day-gate plan and two register rows say the same. This file's A1 open item points at 2740 and 3106.

Found:
- The shared npm cache on the laptop lacks some of the kit's packages; Session 52's own cache (in its scratchpad) has all 58. A copy of it served an offline install.
- `manifest.py make` hashes whatever is in the tree, `.gitignore` or not: a `node_modules/` or a temp file inside the clone gets listed (it happened once with a temp file here, and was redone). Run `npm ci` in a copy. Written into the gate README.
- The gate README's `tests/` row still says 721 tests; 778 since gate PR 31. Not changed (outside this move); said in gate PR 32.
- Session 54 (2459) had not reported on the `Both` layout by the end of this session, so nothing was done about pac.

Files changed: `CLAUDE.md`, `docs/progress.md`, `docs/component-register.md`, `docs/plans/schedule.md` (2739's status, 2740's note, a 3106 row and a Changes entry; no date moved), `docs/plans/stage-1-day-gate-plan.md` (DG8's note), `staging/README.md`; with Session 56's commits merged in. In GHE: `factory-manifestos` branch `2739-move-staging`, `factory-gates` branch `gate-2739-playwright-kit`.

Time and tokens (in 2739's body; session `a84c1108`, measured before the closing commit): active time 0 h 36 min (gaps over 10 minutes not counted), from 26 Nov 13:19 to 26 Nov 14:58 (UTC+11). Tokens: 77,954 output; 28,225,749 processed in all, of which 27,417,881 were cache reads. From 1 local transcript(s).

Open items:
- **For Boroon:** merge `factory-manifestos` pull request 2 (with a merge commit) and gate PR 32. Then say whether to delete `staging/` here, with a pointer in `CLAUDE.md` (DG8 step 4); 2739 is Done only at his word after that.
- **The gate's Playwright step** still needs its fix (kit README) before the kit can sign in in a gate run: for DG9 or 2539, by its own gate PR, once the test user exists (2541) and Boroon chooses `gate.json` or caller variables for its values. Plan Appendix A's step changes with it, at his word.
- **The private Spec Kit catalog** (DG8 step 5), after the exit test, not dated.
- **codeql-action 4.39.5** by Dependabot's run on Monday 30 November, by the usual routine.
- Until `staging/` is deleted, its files are stale copies: change the GHE copies.

Planning pull request: https://github.com/boroonmahanta/overnight-ai-factory/pull/70, for Boroon to merge.

Next steps:
1. Boroon merges the two GHE pull requests and this planning pull request.
2. DG9 (Fri 27 Nov) runs the kit from `factory-gates` once the test user exists, on axe 4.12.1.
3. 3106 on Wed 2 to Thu 3 Dec.

**Later the same day (26 November 2026).** Boroon merged `factory-manifestos` pull request 2 (04:07 UTC, with a merge commit, so its history is kept: `main` at `5fc4d56`), gate PR 32 (04:08 UTC, `release` at `2709f49`) and planning pull request 70 (04:08 UTC). Then, at his word ("do what needs to be done next"), on branch `claude/session-57-2739-delete-staging` from `main` at `125b87a`:
- **`release` read back** from a clean checkout, Finder's files deleted first: 778 tests pass, `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean, 116 hashed files; its tree is the same as PR 32's head, which `self-test` passed.
- **`staging/` deleted** (98 files), DG8 step 4. `CLAUDE.md`: the `staging/` row is now a pointer to the two GHE repos, the day-gate sentence says the moves are merged, and the `factory-gates` row names gate PR 32 and the manifest trap. The register's Spec Kit, toolkit and Playwright rows and two Dependabot points, the kit's reading notes and the day-gate plan (DG8's note and a line above the D1 layout) now point at the GHE copies. History (log entries, the schedule's notes, finished DG sections) is left as written.
- **The main plan's three lines on staging** (5.12, line 936; 14.4's D1 row, line 1656; a 14.4 row, line 1668): edited later the same day at Boroon's word (below).
- Planning pull request 71, https://github.com/boroonmahanta/overnight-ai-factory/pull/71, **merged by Boroon on 26 November 2026**: `staging/` is gone from `main`.
- **Plan edited at Boroon's word** ("Yes, edit the plan", 26 November 2026), on branch `claude/session-57-2739-plan-edit`: 5.12 says the files were drafted in `staging/` and moved on 26 November, not 4 December; 14.4's day-gate row adds that D1's move came on 26 November and `staging/` was deleted the same day; 14.4's Spec Kit pin row names `spec-kit/README.md` in `factory-manifestos`. Three lines, edited in place; `CLAUDE.md`'s plan row lists the edit. Planning pull request 72, https://github.com/boroonmahanta/overnight-ai-factory/pull/72, **merged by Boroon on 26 November 2026**. Not added: a 14.4 row for today's decisions (the catalog after the exit test, linked pull requests for copies across two repos); they are in the day-gate plan, `CLAUDE.md` and the `factory-manifestos` README.
- **DG8's "done when" is met**: both GHE repos hold the files with tests passing, `staging/` is gone from `main`, and the rule for copies across two repos is written down. Step 5, the Spec Kit catalog, moved to after the exit test at Boroon's word. **2739 moved to Done in ADO at Boroon's word** ("move 2739 to done if nothing else is needed here", after pull request 72 merged; checked first: `staging/` gone from `main`, no stale plan lines, no open gate PR, `release` still `2709f49`). Dates not moved.
- **Seen, for Boroon (a message from the gate session he pasted here):** spike 0.10 (2459) found two blockers for 2539 in the gate as it stands, and the gate session asks to fix both in one gate PR: the import into Test fails on a first install with `--stage-and-upgrade` ("Cannot create a holding solution for missing base"), so a small trusted step would add the flag only when the solution is already in Test; and **pac 2.4.1's checker writes no report**, so `checker_gate.py` fails every PR, and the pin would move to 2.15.1. A third, optional: `run_workflow.py` retries its first reads briefly on error 0x80060888 after an import. **The pac move is not inside Boroon's exception** (every pin holds through the exit test, except pac if 2.4.1 cannot pack the `Both` layout), so it needs his own word. If it moves, the register's pac row, the A1 summary and 3106's pac part change in the same round. Session 57 is finished with `factory-gates` (gate PR 32 merged), so there is no clash: that PR starts from `release` at `2709f49`.
- Time and tokens, the whole session including the plan edit (in 2739's body, replacing the earlier lines; session `a84c1108`, measured before the closing commit): active time 0 h 57 min (gaps over 10 minutes not counted), from 26 Nov 13:19 to 26 Nov 15:18 (UTC+11). Tokens: 116,248 output; 45,853,182 processed in all, of which 44,943,628 were cache reads. From 1 local transcript(s).

## Session 56, 2026-11-26, branch `claude/intelligent-wright-r9lpw9`

ADO 2740, A1's first pass: keep pinned kits current. A cloud session started from the desktop app, a day late (due Wed 25 Nov), so that 2739 can move the kits at checked pins. Session renamed "49. Stage 1 - Upkeep - Pinned kits first pass (2740)", after "46. Stage 1 - Build - Scenario runner (3027)" (Session 53) and the two laptop sessions started with it. It ran alongside laptop Sessions 53 (3027), 54 (2459) and 55 (2451), and touched only `docs/component-register.md`, this entry and the schedule's 2740 row.

Read for it: `CLAUDE.md`, the top of this file, `docs/component-register.md`, A1 in `docs/plans/stage-1-day-gate-plan.md`, plan 8.2 and 8.3, plan Appendix A's install and Copilot steps, the spike 0.3, 0.14, 0.18 and 0.19 records, the Playwright kit on `claude/session-52-2546-playwright-kit` (`package.json`, `package-lock.json`, the toolkit's `PROVENANCE.md`, the kit README and `docs/analysis/playwright-kit-reading-notes.md`), and Sessions 11, 24 and 33's entries.

Done:
- **`docs/component-register.md`**: a "Kits" table with one row per pinned kit, in the existing columns: Spec Kit (checked, and moved into the table: it sat after a blank line, so it did not render as part of the first one), pac, Copilot CLI, the Dataverse CLI, Microsoft's Playwright toolkit, Playwright, axe-core with `@axe-core/playwright`, `playwright-ms-auth`, the kit's other npm packages, `power-platform-skills`, `Dataverse-skills`, and the nine GitHub Actions in `factory-gates` (marked "to read back on the laptop"). Then "A1 first pass, 26 November 2026": how it was checked, a summary table, what changes for us for each update due, other findings, the proposed Dependabot coverage for `factory-gates` (a list, no config), what to read back on the laptop, and how to check a kit. The three skill rows' "Last checked" now say their sources have moved.
- **Release notes read in full for every update due:** Spec Kit 1.4.4 and 1.4.5 (and the code diff for presets, extensions, bundles and the Copilot integration), pac 2.5 to 2.16.1, Copilot CLI 1.0.114 to 1.0.116, Playwright 1.65.0 and 1.65.1, axe-core and `@axe-core/playwright` 4.13.0 to 4.14.1, `create-github-app-token` 3.4.0, CodeQL Action 4.39.4 and 4.39.5. `playwright-ms-auth` 0.0.20 compared with 0.0.19 file by file. The Dataverse CLI publishes no notes.
- **No pin moved anywhere.**
- The schedule's 2740 row says Done (Thu 26 Nov, at Boroon's word).
- The register's toolkit and Playwright rows now say the kit is on `main` (pull request 68, merged while this session ran; the kit's files are the same as on the branch read).

Found (detail in the register):
- **Updates due:** pac 2.4.1 to 2.16.1 (12 releases; still .NET 10; the packager and the checker client move, so `checker_gate.py` needs a 2.16.1 sample, and 2459 decides when); Copilot CLI 1.0.113 to 1.0.116 (small; `-p` exits 1 on an empty last answer; read-only MCP tools now need an allow rule under `--no-ask-user`); Playwright 1.64.1 to 1.65.1 (inert elements, unrendered text left out of accessible names, Node 20 no longer tested); axe 4.12.1 to 4.14.1; two actions by Dependabot. Optional: Spec Kit 1.4.5 (fixes only, inside our `>=1.4.3,<1.5`). Not now: the Dataverse CLI 1.0.95. None: the toolkit, `playwright-ms-auth` (0.0.20 has the same code), the two skill plugin repos (our two folders unchanged) and the kit's other packages (newer majors only, outside Microsoft's ranges).
- **axe-core 4.14.0 turns on `label-content-name-mismatch`** (`wcag21a`, impact "serious"; tagged `experimental` in 4.12.1), so a move changes what the kit fails. The baseline DG9 records belongs to one axe version.
- **The npm name `power-platform-playwright-toolkit` is npm's security placeholder** (`0.0.1-security`, 27 May 2026; a `1.0.4` was taken down). Never install Microsoft's toolkit by name; the kit vendors it by commit.
- **Copilot CLI 1.0.115 and 1.0.116 read more from the repo they run in:** `.claude/CLAUDE.md`, Claude Code hooks, trusted repository settings in `-p`, and `.mcp.json` and `.github/mcp.json`. The gate runs from its own checkout, so it is not affected; before Stage 3, check that these paths are protected in project repos.
- **The three skill sources have moved** under the folders we copy (Addy 39 files, Pocock 1, pstack 97). Not read: that is the component register review's job, still open since 23 November.
- **What this cloud session could reach:** npm, PyPI, NuGet, `git ls-remote` and raw GitHub files, yes; the GitHub API, docs.github.com and `getai.ghe.com`, no (GitHub's docs were read from the `github/docs` source instead); Azure DevOps answered with a sign-in redirect, so no ADO update was made. **`tools/session_usage.py --latest` worked here:** this cloud container keeps a local transcript, unlike what `CLAUDE.md`'s end step 3 says of cloud sessions. Not changed in `CLAUDE.md` (outside this session's three files).

Choices made without asking (say if any is wrong):
- The kits have their own table under the skill sources, with the same columns; "Copied to" says where each kit is pinned.
- Rows the brief did not name but that are pinned: the Dataverse CLI, `playwright-ms-auth` and the kit's other npm packages.
- The actions' versions are the last ones recorded (Sessions 11 and 24), not plan Appendix A's tags, which are older major tags only; both are given, and all nine are marked to read back on the laptop.

Decisions (Boroon, 26 November 2026, asked in this session: "1 keep 4.12.1, 2 yes hold, 3 yes make the story"):
1. **axe stays at 4.12.1 for DG9 and the exit test.** DG9's accessibility baseline is recorded on 4.12.1; the move to 4.14 brings a new baseline by PR.
2. **Every pin holds through the exit test (2539, Fri 27 Nov).** The updates move in one pin round the week after. The one exception: pac moves before the exit test if 2459 finds that 2.4.1 cannot pack what 2.15.1 unpacked with `--packagetype Both`.
3. **A new ADO story for the pin round.** It could not be made from this cloud session (no Azure DevOps access), so it is written out below for the next laptop session to create.

All three are in `docs/component-register.md` ("A1 first pass").

4. **2740 is Done** (Boroon, 26 November 2026, after being told what was still open: the ADO updates, the four read-backs and getting the branch onto `main`). Those three go to Session 57.

Files changed: `docs/component-register.md`, `docs/plans/schedule.md` (2740's status only), `docs/progress.md` (this entry).

ADO updates for 2740, for the next laptop session (Session 57, 2739, per its brief):
- **State:** Done (Boroon, 26 November 2026). Finish Date not moved.
- **Body:** add a section "Session 56 (26 November 2026, cloud)": the first pass is in `docs/component-register.md` ("Kits" and "A1 first pass") on branch `claude/intelligent-wright-r9lpw9`, no pin moved; updates due: pac 2.16.1, Copilot CLI 1.0.116, Playwright 1.65.1, axe 4.14.1 (changes results), two actions by Dependabot; optional Spec Kit 1.4.5; not now the Dataverse CLI; Boroon's three decisions above; the four read-backs; the new pin-round story's ID once made; the time and tokens line below.
- **Time and tokens:** the line below, from this cloud container's own transcript. The two fetch agents' runs may not be in it.
- Dates: none moved.

**New ADO story to create (Boroon, 26 November 2026), in `getai-overnight-ai-factory`:**
- **Type:** User Story. **State:** Proposed. **Tags:** `factory-build`. **Parent:** the same as 2740's. **Work Size:** M, proposed (it changes what the gate runs and fails).
- **Title:** "A1 pin round 1: move the kits checked in 2740's first pass, and add Dependabot coverage".
- **Predecessors:** 2539 (the exit test), 2739 (the move to `GetAI-IP`), 2740.
- **Dates:** the week after the exit test, from Mon 30 Nov; the day at Boroon's word.
- **Body:**
  - Each move is a reviewed pull request that Boroon merges, and updates its rows in `docs/component-register.md` in the same round. Before each, check for any release newer than the 26 November pass and read its notes in full.
  - pac 2.4.1 to the newest (2.16.1 on 26 November), the version chosen with 2459's results, by one gate PR: `PAC_VERSION`, the tests that name it, `checker_gate.py`'s tests with a sample from the new version, and plan Appendix A's two .NET comments (a plan edit, at Boroon's word). If 2459 finds that 2.4.1 cannot pack the `Both` layout, this part moves before the exit test instead.
  - Copilot CLI 1.0.113 to the newest (1.0.116 on 26 November), in the gate's `tools/copilot/` lockfile, with 2451's results, by one gate PR that runs `parse_verdict.py` and the review parser on a log from the new version.
  - Playwright 1.64.1 to 1.65.x and axe-core with `@axe-core/playwright` 4.12.1 to 4.14.x, together, by one kit PR in `factory-gates`: the kit's Node floor to 22, `typecheck`, `--list`, one Northwind run, and a new `a11y-baseline.json` for `label-content-name-mismatch`.
  - Spec Kit 1.4.3 to 1.4.5 or newer, in `GetAI-IP/factory-manifestos`: re-run DG4's install check (`specify extension add --dev` and the hook's script path) and DG5's spec check fixtures.
  - Dependabot coverage for `factory-gates` as a gate PR: the register's list, points 2 to 5 (npm for `tools/copilot` and `playwright`, pip for `requirements-test.txt`, and NuGet for pac only if the gate moves to a .NET tool manifest).
  - Not in this round: the Dataverse CLI (Stage 3), Microsoft's toolkit and two skill plugin repos (at their pins), `playwright-ms-auth` (no code change).
  - Done when every move above is merged and the register rows match.

Time and tokens (for 2740's body; session `6e28fcbf`, measured before the closing commit): active time 0 h 22 min (gaps over 10 minutes not counted), from 26 Nov 12:17 to 26 Nov 13:15 (UTC+11). Tokens: 115,629 output; 36,508,760 processed in all, of which 35,887,769 were cache reads. From 1 local transcript(s).

Open items:
- **To read back on the laptop:** the nine action pins in `factory-gates` and whether Dependabot's pull requests for `create-github-app-token` 3.4.0 and `codeql-action` 4.39.5 are open; the Copilot CLI version in `tools/copilot/package-lock.json`; `PAC_VERSION` (expected 2.4.1); the packages in `requirements-test.txt` (then a register row).
- **The pin-round story is not in ADO yet:** the next laptop session makes it from the spec above and puts its ID in 2740's body and here.
- Before Stage 3: the protected paths for Copilot's repository files in project repos (above).
- The component register review (since 23 November): read the three skill sources' diffs.
- `CLAUDE.md`'s end step 3 and this file's A1 bullet in "Open items" (it still says an ADO story is to be created; it is 2740) can be corrected by a later session.

Next steps:
1. Session 57 (2739) makes the ADO updates above (2740's body and the new pin-round story), reads back the four items, and moves every kit at the pin in the register, axe at 4.12.1.
2. DG9 records the accessibility baseline on axe 4.12.1.
3. The week after the exit test: the pin round under the new story.

Closing summary (added at the end of the session, 26 November 2026):
- **Work completed:** every pinned kit has a row in `docs/component-register.md`, with its pin, where it is pinned, how it is watched, the newest upstream version and whether an update is due; release notes are read in full for each update due; the proposed Dependabot coverage for `factory-gates` is a list; Boroon's three decisions (axe at 4.12.1, pins held through the exit test, a pin-round story) are recorded; 2740 is Done at his word; the pin-round story is written out above. Commits on `claude/intelligent-wright-r9lpw9`: `eece0db` (the register and this entry), `bc38932` (the decisions and the story), `7818f40` (Done, and the kit rows pointed at `main` after pull request 68), and this closing summary. No pull request; no pin moved.
- **The start message for Session 57 was written in this session's chat**, for Boroon to paste into a new top-level laptop session named "50. Stage 1 - Build - Move staging to GetAI-IP (2739)", or the next free number. What it says, so it does not live only in the chat:
  - Start from `origin/main` in its own worktree, then merge `origin/claude/intelligent-wright-r9lpw9` into the branch, keeping every session's entry.
  - Part 1, Session 56's open items, first: 2740 to Done in ADO with its body and time line; create the pin-round story from the spec above, ask Boroon which day in the week of Mon 30 Nov it starts, then date it in ADO and add its schedule row; the four read-backs from `factory-gates` on `release`, read only (Session 53 is the only session that changes it), then confirm or correct the register's actions and Copilot CLI rows and add a row for the gate's Python test packages.
  - Part 2, 2739: the templates, presets and scenario conventions to `GetAI-IP/factory-manifestos` in one pull request, Spec Kit at 1.4.3; the Playwright kit to `factory-gates` only after Boroon merges Session 53's gate PR (3027), at the register's pins, axe at 4.12.1, the toolkit as the vendored copy at `3233f3e` and never from npm by name, `scripts.sha256` rebuilt last. No version moves; if 2459 found that pac 2.4.1 cannot pack the `Both` layout, ask Boroon first.
  - Part 3, at the end: correct `CLAUDE.md`'s end step 3 (`tools/session_usage.py` also works in a cloud session) and this file's A1 bullet in "Open items" (point it at 2740, Done, and the pin-round story).
  - End: one planning pull request from Session 57's branch into `main`, which also carries this session's commits; Boroon merges it.

New next steps, not listed above:
1. Boroon pastes the Session 57 message into a new top-level laptop session.
2. Session 57 opens one planning pull request into `main` that carries this branch's commits too. Until then, Session 56's work is only on `claude/intelligent-wright-r9lpw9`.
3. Whoever runs DG9 for 2546 (Fri 27 Nov) is told that axe stays at 4.12.1 (the register's "A1 first pass" says so), before the baseline is recorded.
4. For 2740's body, use this closing time line in place of the one above: active time 0 h 23 min (gaps over 10 minutes not counted), from 26 Nov 12:17 to 26 Nov 15:56 (UTC+11). Tokens: 122,809 output; 38,916,753 processed in all, of which 37,784,717 were cache reads. From 1 local transcript(s). Measured before this summary's commit.

## Session 55, 2026-11-26, branches `claude/session-55-2451-copilot-cli` and `claude/session-55-2738-time-tokens`

ADO 2451 (spike 0.6, Copilot CLI on GHE.com, due Wed 25 Nov) and then ADO 2738 (spike 0.20, time and tokens on each story, every engine, due Fri 27 Nov), on the laptop (desktop app), track C, a day after 2451's date and a day before 2738's. Session renamed "48. Stage 0 - Spike - Copilot CLI on GHE.com, time and tokens (2451, 2738)", top level, like the others.
- **Worktree:** its own, `.claude/worktrees/session-55-2451`, from `origin/main` at `2c11ae9` (local `main` was stale).
- **Branches:**
  - 2451's work is on `claude/session-55-2451-copilot-cli`;
  - 2738's branch, `claude/session-55-2738-time-tokens`, carries its ADO ID as the spike needs and was cut from 2451's branch;
  - **the 2738 branch holds all of Session 55's work.**
- **Other sessions at the same time,** each in its own worktree: 53 (3027, the only one changing `factory-gates`), 54 (2459), 56 (2740, cloud) and 57 (2739). `factory-gates` was only read, in a separate clone in the scratchpad.

Read for it: `CLAUDE.md`, the top of this file (Sessions 48 to 51; 52 and 53 are not on `main` yet), `docs/plans/schedule.md`, ADO 2451 and 2738, plan 5.2, 9.1 to 9.3, 10.1 to 10.3, 11.1 and Appendices C and D, `docs/plans/spike-0.14/README.md`, `tools/session_usage.py`; in `factory-gates` (`release` `5ba13be`) `lcp-gate.yml`'s `verify-in-test` and `danger`, `tools/copilot/`, `lcp/manifest.py` and the README; Copilot CLI's own help pages (read locally, no model call); GitHub's, Claude Code's and VS Code's docs on billing, custom agents, cost centres and OpenTelemetry (by fetch agents).

Decisions (Boroon, 26 November 2026, asked in this session in one message, then on a question card):
- **The billing identity for Copilot CLI: the job token** (`GITHUB_TOKEN` with `copilot-requests: write`), with client splits by cost centres of repositories. Not in the plan yet.
- For 2738:
  - Claude Code's telemetry by an `env` block in his user settings, for the test only;
  - Copilot CLI on the laptop under his sign-in on two tiny prompts, and VS Code Copilot Chat by his hand;
  - this session to start one tiny desktop session.

Done, 2451 (`docs/plans/spike-0.6/`):
- **The scratch repo** `GetAI-IP/copilot-probe`, private, made at the start and deleted at the end.
  - **The probe:** `probe.yml` with five modes, `case.py`, `otlp_sink.py`, `scrub.py` and three agent files (copies here).
  - **Copilot CLI:** the gate's own pin (1.0.114 from `factory-gates`' lockfile).
  - **Runs:** 10 runs and 26 cases for 2451, plus the 2738 night leg.
  - **Cost:** 86.05 AI credits in all (about USD 0.86), all on `GetAI-IP`.
- **Exit test passed, in a collector in the job** (run 41333481): one executor run with a custom agent and the night's flags, measured by OTLP with `project`, `story_id`, `run_id` and `role`, and billed to `GetAI-IP`, repository `copilot-probe`, model Claude Sonnet 5.5, within a minute. Application Insights waits on Azure access: Boroon has no role on the CSP subscription that can make one.
- **Billing:** the bill (`.../billing/usage`, `.../billing/ai_credit/usage`) names organisation, repository and model by day. Spike 0.14's two days and today's 26 cases equal their usage files to six decimal places.
- **Model:** with no `--model`, the runner's default is Claude Sonnet 5.5; `auto` chose GPT-6 Luna, billed as "Fusion (Standard)" with no discount line; `--model` beats an agent's `model:`.
- **Custom agents:**
  - the gate's layout finds `gate/.github/agents/` with no trust flag;
  - an agent's `tools:` list limits the tools whatever `--allow-tool` says;
  - a `COPILOT_HOME/agents` copy beats the repo's, and the repo's beats an `--add-dir` copy.
- **OpenTelemetry:**
  - file and OTLP/HTTP both work, with every resource attribute;
  - `COPILOT_OTEL_ENABLED=true` alone sends to `localhost:4318` and loses everything with exit 0;
  - the root span's `nano_aiu` is the sum of its `chat` spans'.
- **`--max-ai-credits`:** minimum 30; warnings at 50%, 75% and 90%; tools off at 90%; it ends with `ai_credit_soft_cap_exhausted`, exit 1.
- **ADO 2451:** its body has a Session 55 section; a comment records the pick. Done at Boroon's word (later the same day).

Done, 2738 (`docs/plans/spike-0.20/`):
- **One place:** a collector on the laptop (`127.0.0.1:4318`, 04:06 to 04:46 UTC), merged with the night runner's file. `story_report.py` totals per story, engine and session, with the story from `story_id` or from the session's branch in its transcript.
- **What landed:**
  - Claude Code: the CLI, the desktop app and the VS Code extension;
  - Copilot CLI by day, and the night leg (run 41342356);
  - VS Code Copilot Chat: metrics only.
- **Labels:**
  - the desktop app drops `OTEL_RESOURCE_ATTRIBUTES`; the CLI and the VS Code extension keep them;
  - the branch join put every session under its right story, including two other sessions that resumed in the window (2739 and 3027).
- **Tokens:** Claude Code's main-loop calls equal `tools/session_usage.py` exactly. Telemetry also counts side calls (Haiku calls, prompt suggestions, side questions), so it reads 0.9% to 7.9% higher. The tool is a floor.
- **Restored afterwards:**
  - Boroon's `~/.claude/settings.json` (byte for byte, SHA-256 checked);
  - the collector is stopped;
  - Boroon was asked to take the two VS Code lines out.
- **ADO 2738:** its body has a Session 55 section. Done at Boroon's word (later the same day).

Found along the way:
- The laptop's Copilot CLI default is Auto, which chose `mai-code-2-flash` (on neither residency list), and it updated itself between two prompts.
- The desktop app started the test session in the main folder on `main`, not in this worktree.
- VS Code's Copilot Chat exporter sends chunked bodies: the collector first saved ten of its posts as empty, then was fixed.
- `setup-node` `lts/*` hit github.com's rate limit on a GHE.com runner.
- Claude Code's telemetry carries the user's email and account IDs on every point, so the collected files stay in the scratchpad.

Files changed:
- New: `docs/plans/spike-0.6/` (`README.md`, `probe.yml`, `probe/case.py`, `probe/otlp_sink.py`, `probe/scrub.py`, `agents/*.agent.md`) and `docs/plans/spike-0.20/` (`README.md`, `story_report.py`).
- Changed: `docs/progress.md`, `docs/plans/schedule.md` (marks only, no date moves), `CLAUDE.md` (two repo-map rows, the open question).
- No plan edit: 16 proposed edits are in the two READMEs (9 for 0.6, 7 for 0.20).

Time and tokens (in 2451's and 2738's bodies; sessions `afa29cde`, the side session `b0282934` and the `claude -p` run `0bb86652`, measured before the last commit): active time 2 h 03 min (gaps over 10 minutes not counted), from 26 Nov 12:16 to 26 Nov 15:56 (UTC+11). Tokens: 218,857 output; 68,971,645 processed in all, of which 67,623,850 were cache reads. From 3 local transcripts.

Open items:
- **Boroon:**
  - ~~Done for 2451 and 2738, both at his word~~: both Done in ADO on 26 November 2026, at his word;
  - the plan edits;
  - archive the side session "51. Stage 1 - Spike - Desktop telemetry check (2738)" (it was started for the test).
- **Boroon:** take the two `github.copilot.chat.otel` lines out of VS Code's user settings, if not already done.
- **Application Insights** for both spikes, with 3060, when the CSP subscription's owner gives access.
- **For the gate:** the four Copilot-step findings under Open items above.
- **Merging:** this branch and the other open session branches all add to the top of this log and to the schedule's Changes; whichever merges second takes the other's lines.

Next steps:
1. Boroon: the billing pick is in; the plan edits for 0.6 and 0.20 at his word.
2. 2539 on Fri 27 Nov: the gate's verifier and review sessions can use the job token as they are; the telemetry exporter and the evaluator's `tools:` are worth fixing first.

Later in the session (26 November 2026, after the commit above):
- **What happened:** the side session "51. Stage 1 - Spike - Desktop telemetry check (2738)" (`b0282934`) took a second turn at about 04:55 UTC, on a wrap-up prompt like this one. It added its own entry, "Spike 0.20 telemetry check (side session)", to `docs/progress.md` **in the main checkout, on `main`, uncommitted** (17 lines at the top of the log there). It changed nothing in this worktree.
- **Its one next step is done here:** check the collector for its data, record the result in this log and ADO 2738, and confirm the test settings are off. Its data is in the spike 0.20 record: equal to the transcript, 113,051 tokens. The settings are restored, and its time and tokens are in this entry's line.
- **Not touched:** the main checkout's edit, which is another session's.

New next step:
3. ~~Boroon: decide what to do with the side session's uncommitted entry in the main checkout's `docs/progress.md` (on `main`, which must never be pushed): discard it (`git checkout -- docs/progress.md` there), or move it to a branch. This entry already covers what it records.~~ **Done:** discarded at Boroon's word ("Yes, discard it", 26 November 2026), after checking the diff was still only its 17 lines; the untracked `docs/plans/spike-0.17/engineer-how-to.md` there was left alone.
4. **Done:** 2451 and 2738 moved to Done in ADO at Boroon's word (26 November 2026, 05:09 UTC); the schedule's rows say so.

## Session 54, 2026-11-26, branch `claude/session-54-2459-test-env`

ADO 2459, spike 0.10: Test environment behaviour, by the "export both" route Boroon chose on 23 November 2026. On the laptop (desktop app), laptop track B, a day after its Wed 25 Nov date, kept to what 2539 (Fri 27 Nov) needs. Session renamed "47. Stage 1 - Spike - Test environment behaviour", top level in the sidebar group, at Boroon's word. Planning branch in its own worktree (`.claude/worktrees/session-54-2459`, from `origin/main` at `2c11ae9`; local `main` was stale). `factory-gates` not changed (Session 53 alone may): its files were only read from `release` `5ba13be`. Sessions 52 and 53 have entries on their own branches, not yet on `main`; whichever merges second takes the other's lines here.

Read for it: `CLAUDE.md`; Sessions 48 to 52 (52 from its branch); `docs/plans/schedule.md`; ADO 2459's body; plan 11.1's row 0.10, 5.6, 5.7, 5.8's run-time table and Appendix A's `build` and `verify-in-test`; `docs/plans/factory-test/README.md`; spikes 0.18 and 0.19's probes; in the gate, `lcp-gate.yml`, `pack_offline.py`, `checker_gate.py`, and the `_managed.xml` handling in `check_manifest.py`, `plan_from_export.py` and `lint_accessible_labels.py`.

Done (record: `docs/plans/spike-0.10/README.md`, with copies of the probe):
- Scratch, each part allowed by the brief: repo `GetAI-IP/import-probe` (private); credentials `import-probe-fl1-exec` on `getai-fl1-exec` and `import-probe-lcp-test` on `getai-nwt-test` (by `az`); solution `FactoryImportSpike` (prefix `fspk`) in `factory-lane-1`, imported managed into `factory-test`. Each identity in its own job and GitHub environment; the pack job had no credentials.
- Nine runs (41297271 to 41338391), five versions of the solution. **The exit test passes and the route works:**
  - export both (unmanaged, then `--managed`) and `unpack --packagetype Both` work headless as the lane identity; a second export is byte-identical, within each run and across runs; the managed export adds about 8 to 10 s;
  - the gate's own `pack_offline.py` packs both kinds from the `Both` tree in a no-network sandbox, on pac 2.4.1 and 2.15.1 (identical members); the managed zip says `Managed` 1 and round-trips byte for byte;
  - Test, as `getai-nwt-test` with the gate's flags, applied an additive upgrade (59.5 s) and then **removed a dropped column, table, environment variable and flow, with data in them** (132.2 s); kept data stayed. Every upgrade was an InlineUpgrade, with no `_Upgrade` holding solution left. Upgrades at the **same version** also applied and removed (39.2 s and 34.9 s). A stale settings file caused no error.
  - `Both` adds a `_managed.xml` beside each form (with empty cell labels) and `<Managed>2</Managed>` in `Other/Solution.xml`.
- **Two blockers found for 2539, not fixed (gate changes):**
  1. `--stage-and-upgrade` **fails on a first install** ("Cannot create a holding solution for missing base"). Northwind is not in `factory-test`, so the gate's import step fails on its first run there. A plain managed import installed it (145.5 s).
  2. **pac 2.4.1's checker writes no report file** (two runs); 2.15.1 writes it. The gate pins 2.4.1 and `checker_gate.py` fails with no report, so `verify-in-test` stops at the checker on every PR. The checker works as the Test identity with no API permission (about 34 s).
- Also found: seconds after an upgrade the Web API refused a new column once (0x80060888), for 3027 and the Playwright kit to retry on; settings-file values land as unmanaged rows.
- **Scratch deleted and read back gone** (04:09 UTC): the solution uninstalled from Test (131.7 s) and deleted from the lane, both listings empty (by the probe, and again as Boroon by the Web API); both credentials deleted (`getai-nwt-test` keeps only `ai-factory-nwt-lcp-test`); the repo deleted (HTTP 404). The checker's two reports sit in Microsoft's storage until their 24-hour links expire.
- ADO 2459 **Building**; its body gains a Session 54 section (rev 8) with the result and the time line. Not Done: at Boroon's word only.

**2541 checked (read-only, as Boroon), for the brief:** at 02:13 UTC nothing existed. At 04:14 UTC (15:14 Sydney): the test user `factory-test-nwt@getai.com.au` **exists** (made 03:52 UTC; enabled, member, usage location AU, one Power Apps Premium licence, no `certificateUserIds` yet), and so does the security group `factory-cba-test-users` (made 03:52 UTC; the user its only member). **Not yet:** the resource group `rg-getai-factory-aue` (not in `AzureCSP_GetAI_CloudandDataPlatforms`), so no Key Vault `kv-getai-factory-aue`, and Boroon has no Azure role assignment. Whether the trust store, certificate sign-in and the binding rules are done cannot be read with Boroon's roles. So 2541 still waits on the subscription's owner, and 2447 is not started.

Decisions: none asked. Choices made without asking (say if any is wrong): the first install went in without `--stage-and-upgrade` to carry on; two extra cycles at the same version (states 4 and 5) and a stale settings file, because the driver owns the version and the gate's settings file is static; the checker run on both pac versions once 2.4.1 wrote nothing.

Files changed: `docs/plans/spike-0.10/` (new: `README.md`, `probe.yml`, `import_probe.py`, `check_vars.sh`), `docs/plans/schedule.md` (2459's status only, no date moves), `docs/progress.md`, `CLAUDE.md` (a row for the spike folder). No plan edit: ten proposals in the README.

Time and tokens (in 2459's body; session `b98652da`, measured before the last commit, `--root` the main folder's project transcripts): active time 1 h 23 min (gaps over 10 minutes not counted), from 26 Nov 12:15 to 26 Nov 15:15 (UTC+11). Tokens: 126,749 output; 30,915,974 processed in all, of which 30,050,133 were cache reads. From 1 local transcript.

Open items:
- **For Boroon before 2539 (Fri 27 Nov):** the two gate changes, which only Session 53 may make today: (1) install when the solution is absent from Test, upgrade when present (README proposal 3); (2) the pac pin to 2.15.1 (or 2.16.1 after A1), at least for the checker (proposal 4). **Sent to Session 53** ("46. Stage 1 - Build - Scenario runner (3027)") at Boroon's word ("Yes, send them", 26 November 2026), with the evidence, the proposed fixes, the Web API lag note for 3027, and a warning that the 2739 session may also touch `scripts.sha256`. Delivered; its turn started on it. Session 53 owns the gate PR; Boroon merges it.
- **Ten plan edit proposals** in the README (5.3, 5.6, 5.7, 5.8, 7.4, 11.1, 12, 14.4, Appendix A), none made.
- For the gate later: `plan_from_export.py` and a form's two `_managed.xml` halves; the checker's signed report link in the job log.
- **2541:** the resource group and Owner for Boroon (the subscription's owner), then the vault and certificate (README section 2), the `certificateUserIds` value to the admins, and Basic User in `factory-test`. Then 2447.

Next steps:
1. Boroon reads the result and says whether 2459 is Done.
2. The two gate changes (Session 53 or Boroon), then 2539.

Summary at the end of the session (added 26 November 2026, 15:53 Sydney):
- **Work completed:** spike 0.10 run and passed by "export both" (nine runs, five versions of a scratch solution); two blockers for 2539 found and recorded (`--stage-and-upgrade` fails on a first install; pac 2.4.1's checker writes no report); 2541 checked (the test user and group now exist, the resource group and Key Vault do not); all scratch deleted and read back gone; the record in `docs/plans/spike-0.10/` with the probe's copies and ten plan edit proposals; `schedule.md` (2459's status), `CLAUDE.md` (the spike folder's row) and this entry; ADO 2459 Building with its Session 54 section. Then, at Boroon's word, the two gate changes went to Session 53 by message. Commits `f9a1a05` and `f27d4e6` on `claude/session-54-2459-test-env`, pushed; no planning pull request (the brief said none).
- **Time and tokens, whole session so far** (session `b98652da`, `--root` the main folder's project transcripts): active time 1 h 31 min (gaps over 10 minutes not counted), from 26 Nov 12:15 to 26 Nov 15:53 (UTC+11). Tokens: 144,299 output; 39,851,611 processed in all, of which 38,917,724 were cache reads. ADO 2459's body still holds the earlier figure (1 h 23 min), measured before the last commit; not changed here.

New next steps (not listed above):
3. Before Boroon merges Session 53's gate PR for the two changes: check it covers both (an import without `--stage-and-upgrade` when the solution is not in Test, and a pac pin whose checker writes its report), that `self-test` is green, and that `scripts.sha256` was regenerated after the last hashed change.
4. In 2539's first real gate run, check the two fixes work: Northwind installs into `factory-test` on the first-install path, and `checker_gate.py` finds the checker's report.
5. Boroon says which of the ten plan edit proposals in `docs/plans/spike-0.10/README.md` to edit into the plan, and in which session.
6. Boroon says whether this branch gets a planning pull request. When it merges, this branch and Sessions 52 and 53's branches all add to the top of this log, and this branch also adds a row to `CLAUDE.md`; whichever merges second keeps the other's lines.
7. Update ADO 2459's time and tokens line at the session's real end, if Boroon wants the later figure there.

## Session 53, 2026-11-26, branch `claude/session-53-3027-run-workflow-26844f`

ADO 3027: `lcp/run_workflow.py`, the trusted runner for locked YAML scenarios. On the laptop (desktop app), laptop track A, one of Boroon's four catch-up sessions started on Thu 26 Nov (with 54, 55 and 56) to keep the Stage 1 exit test on Fri 27 Nov. Started by another session; at Boroon's word it was moved to top level, not nested. Planning branch in its own worktree from `main` at `2c11ae9`. Gate branch `gate-3027-run-workflow` in a worktree of the gate clone inside it (`factory-gates/`, from `release` at `5ba13be`); the shared gate clone was not switched. The only session allowed to change `factory-gates` this round.

Read for it: Sessions 48 to 51 here, the schedule, ADO 3027 and its two comments, Session 51's `staging/factory-manifestos/conventions/` (schema, rules, two Northwind examples), plan 5.8 and 5.9, `verify-in-test` in the gate, `simple_yaml.py`, `verdict_gate.py`, `manifest.py`, `test_workflow.py`, the token code in spikes 0.14 and 0.19, and Microsoft's `flowrun` and `asyncoperation` table references.

Done:
- **Gate PR 31**, https://getai.ghe.com/GetAI-IP/factory-gates/pull/31 (commit `309901b`, `self-test` green, run 41298691), **merged by Boroon on 26 November 2026**, `release` at `f8bbda9`, read back the same day: 778 tests (4 skipped by design), manifest, hash and rulesets checks clean, `pending-scripts.txt` 2, the merge's tree the same as the PR's head:
  - `lcp/run_workflow.py`, standard library only, called by `verify-in-test` exactly as Appendix A has it. It checks each file against the schema and the rules the schema cannot express. It looks every table and column up in Test before writing anything. It seeds tagged rows (`lcp-run:<run ID>/<case ID>`), each with its own row ID, then does the row trigger. It polls until every row and plug-in trace expectation holds at once, or times out. It reads the run record as a secondary signal only: a classic workflow's system job by the trigger's row, or a cloud flow's `flowrun` by flow and start time. It cleans up, pass or fail, and writes `scenarios.json` in `verdict_gate.py`'s shape plus a `cases` list. It exits 0 once the file is written. With Test unreachable or no token, every case fails with the reason and the file is still written. `--check` checks the files offline.
  - `lcp/scenario.schema.json`: a byte-identical, hashed copy of DG7's schema (settles open point 5).
  - 57 new tests: 56 in `tests/test_run_workflow.py`, against a fake Web API that copies Northwind's behaviour in Test, and 1 in `test_workflow.py` that holds the step's call and flags. They cover Session 51's 10 good and 31 bad variants, the rules, discovery, every step, each retry case, the token exchange and the urllib transport against a local server. `tests/fixtures/scenarios/` holds the two Northwind examples, unchanged.
  - `pending-scripts.txt` down to 2. `verdict_gate.py`'s docstring no longer says no writer is written. README rows and a section, "The locked scenario runner (ADO 3027)". `scripts.sha256` rebuilt last.
- **Read back locally** (venv `~/.venvs/factory-gates`, Python 3.15, Finder's files deleted first): 778 tests pass, 4 skipped by design; `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean; both Northwind examples pass `--check`. I broke a copy 10 ways (true read as 1, clean-up's `createdon` dropped, job not matched by row, update retried on no answer, `count: 0` alone passing at once, `&` unencoded, lost-create check removed, no new token on 401, plug-in exception not failing, tag sweep removed): each failed a test. I also checked one real urllib round trip against a local server (a 429 with `Retry-After`, then the `Date` header).
- `staging/factory-manifestos/conventions/locked-scenarios.md`: open points 1, 2 and 5 say what the runner settled, and step 4 says how `count: 0` is read.
- The schedule's 3027 row and Changes, and 2539's row. No date moved.
- ADO: **3027 Done**, at Boroon's word after the merge and read-back (Thu 26 Nov; dates not changed). **DG9 owns the first live run** (Boroon), in place of the story's own "once in `factory-test` before DG9"; DG9 step 3 in `docs/plans/stage-1-day-gate-plan.md` and a comment on 2546 say so. 3027's body has a Session 53 section with the time and tokens.

Choices made without asking (in the gate README for Boroon; say if any is wrong):
- **The HTTP trigger is not built.** A `kind: http` case fails, with the reason. How the Test identity gets a trigger address is untried, and Northwind has no HTTP flow.
- **A lookup is set only with `ref:`.**
- **`count: 0` holds at every read after the trigger**, and alone it waits the whole timeout. Otherwise "no task row is made" would pass before the flow ran. This is stricter than Session 51's step 4 wording, which is now updated to match.
- **A filter's clean-up deletes only rows created since the case began**, because the Test identity is System Administrator and a loose filter could match imported data.
- **A cloud flow's run is matched by flow and start time only**; a false fail is possible if an earlier case's run fails late. A classic workflow's job is matched by its row.
- **`run` with no `status` expects `succeeded`.** A missing folder means no cases. The suite has one hour.
- **The token comes from the job's OIDC token exchanged at Entra as the Test identity**, not `az`: the import before this step can take 30 minutes, and `az`'s federated sign-in cannot get a new token after 5 (spike 0.14 finding 9). Redirects are refused.

Files changed: `docs/progress.md`, `docs/plans/schedule.md`, `staging/factory-manifestos/conventions/locked-scenarios.md`, `CLAUDE.md` (the gate and Test environment rows, after the merge), `docs/plans/stage-1-day-gate-plan.md` (DG9 owns the live run). In `factory-gates` (gate PR 31): `lcp/run_workflow.py`, `lcp/scenario.schema.json`, `lcp/verdict_gate.py`, `pending-scripts.txt`, `scripts.sha256`, `README.md`, `tests/test_run_workflow.py`, `tests/test_workflow.py`, `tests/fixtures/scenarios/`. No plan edit: plan 5.8 and Appendix A already say what the runner does and how it is called.

Time and tokens (in 3027's body; session `f634c578`, measured before the last commit): active time 0 h 40 min (gaps over 10 minutes not counted), from 26 Nov 12:11 to 26 Nov 13:21 (UTC+11). Tokens: 136,624 output; 15,097,631 processed in all, of which 14,570,952 were cache reads. From 1 local transcript.

Open items:
- **Done: Boroon merged gate PR 31** (26 November 2026, `release` at `f8bbda9`), read back clean. `CLAUDE.md`'s gate and Test environment rows say so.
- **Not tested against Dataverse.** The Web API names for `flowrun` (`_workflow_value`, `starttime`, the `status` strings), `asyncoperation` (`_regardingobjectid_value`, `_workflowactivationid_value`) and `plugintracelog` come from Microsoft's table reference; no spike has read them. A wrong one only makes the run signal "unknown", except `plugintracelog`, where a `plugin_trace` check would fail.
- **Plug-in trace logging** must be on in `factory-test` before any `plugin_trace` check can pass (2541 or 2459). Northwind's examples have none.
- **The two copies of the schema** (`conventions/scenario.schema.json` in `GetAI-IP/factory-manifestos` since Session 57, and the gate's `lcp/scenario.schema.json`) stay byte for byte the same, by two linked pull requests merged the same day (Session 57's rule).
- **Done: 3027 moved to Done** at Boroon's word (26 November 2026). DG9 owns the first live run.
- **Merging:** this branch and the other catch-up sessions' branches all add to the top of this log and to the schedule's Changes; whoever merges second takes the other's lines.

Planning PR: https://github.com/boroonmahanta/overnight-ai-factory/pull/69, opened at Boroon's word on 26 November 2026, after `main` (pull requests 67 and 68, Session 52) was merged into the branch with both log entries kept. **Merged by Boroon on 26 November 2026.**

**Later the same day (26 November 2026).** Session 54 (spike 0.10, ADO 2459) sent this session a message: Boroon had said "Yes, send them". It asked for two gate changes that 2539 needs before Friday, because only this session was allowed to change `factory-gates`. The record is `docs/plans/spike-0.10/README.md` (findings 5 and 11, proposals 3 and 4) on Session 54's branch `claude/session-54-2459-test-env` (commit `f9a1a05`). **Nothing was changed.** I passed it to Boroon and asked whether to make the gate PR; he has not said yet. Session 57's entry also notes it, and says why the pac move needs his own word. The three items:
1. **The import into Test fails on a first install.** `verify-in-test` imports with `--stage-and-upgrade`, and on a solution not yet in Test pac 2.4.1 fails: "Cannot create a holding solution for missing base" (Session 54's run 41298256). Northwind is not in `factory-test`, so 2539's first run stops there. Session 54's fix: a trusted step reads the solution's unique name from the zip's `solution.xml` and asks Test (`solutions?$filter=uniquename eq '<name>'`) as the Test identity. It adds `--stage-and-upgrade` only when the solution is already there.
2. **pac 2.4.1's solution checker writes no report.** It exits 0, but the output folder stays empty (runs 41298256 and 41301746), so `checker_gate.py` fails every PR with "no SARIF report". pac 2.15.1 writes it. The fix: move `PAC_VERSION` from 2.4.1 to 2.15.1, after reading the release notes (A1). The other way out is a second pac install for the checker step alone.
3. **Optional, for `run_workflow.py`:** once, seconds after an upgrade (run 41304331), a read of a column the upgrade had just added failed with 0x80060888 ("Could not find a property named ..."). The runner could retry its first reads on that error for a short while after the import.

The gate PR would start from `release` at `2709f49` (after Session 57's gate PR 32), with `scripts.sha256` made again last. Plan Appendix A's import step and pac pin would follow at Boroon's word.

Left on the laptop: this session's gate worktree, `.claude/worktrees/session-53-3027-run-workflow-26844f/factory-gates`, detached at `f8bbda9`. Its branch `gate-3027-run-workflow` is merged. A new session should make its own worktree from `release`, not reuse this one. It can be removed with `git -C "<main folder>/factory-gates" worktree remove <that path>`.

Time and tokens, whole session (measured at the end; ADO 3027's body still holds the 40-minute measure above, not updated because Boroon asked for nothing else): active time 0 h 55 min (gaps over 10 minutes not counted), from 26 Nov 12:11 to 26 Nov 15:48 (UTC+11). Tokens: 160,836 output; 27,897,442 processed in all, of which 26,867,794 were cache reads. From 1 local transcript.

Next steps:
1. Done: gate PR 31 merged and `release` read back; 3027 Done; planning PR 69 merged.
2. **Boroon decides** whether a gate PR fixes Session 54's two blockers (and whether it carries the optional retry), and gives his own word on the pac move. If yes, a fresh laptop session writes it from `release` at `2709f49`: the import step, pac 2.15.1, tests, the README and the manifest made again last. Then the plan's Appendix A at his word.
3. DG9 or 2539 runs the Northwind examples through the gate in `factory-test`, once that PR, 3060 and the test user (2541) are in place. Watch the run's first reads, the run-record names, `scenarios.json` and clean-up.

## Session 52, 2026-11-25, branch `claude/session-52-2546-playwright-kit`

ADO 2546, DG7 part 2: the Playwright kit v0. A side session started by "44. Stage 1 - Build - Scenario conventions and Playwright kit" (Session 51, branch `claude/session-51-2546-scenarios`, which writes the conventions, the schema and the YAML examples), when Boroon split 2546 in two on 25 November 2026. On the laptop (desktop app), in its own worktree (`.claude/worktrees/session-51-2546`, from `origin/main` at `dae3155`; the folder keeps the number it was briefed with, before the parent renumbered).

Decisions (Boroon, 25 November 2026, each asked in this session):
- Download 71 files of `microsoft/power-platform-playwright-samples` at `3233f3e` into the scratchpad (the toolkit's 50, the licence, notice, package files and lockfile, and 17 sample files). Yes, all three sets.
- Download the 58 npm packages the kit needs, at Microsoft's lockfile versions, checked by sha512, including `playwright-ms-auth` 0.0.19 from one person's npm account. Yes, all 58.

Decision (Boroon, 26 November 2026, asked by the scenario session and passed here by message): **"Yes, on its branch"**, to three edits on this branch, so one pull request carries them with the kit:
- `staging/factory-manifestos/conventions/locked-scenarios.md`, "UI tests (Playwright)": the canvas class is `CanvasAppRuntimePage`, for a published app, not `CanvasAppPage`, which drives Power Apps Studio for authoring only.
- The same section gains a bullet: a canvas test also carries the tag `@canvas`, which puts it in the kit's canvas project; every other UI test runs in the model-driven project.
- **A plan edit:** `docs/sources/plan-v3.1.md`, 5.8's table, the UI row (line 717): `CanvasAppPage` becomes `CanvasAppRuntimePage`.

Done:
- **The toolkit read in full**, all 50 files, by four reader agents of this session (a quarter each), plus `playwright-ms-auth`'s code by this session: `docs/analysis/playwright-kit-reading-notes.md` (18 findings). The agents' full reports are in the session's shared notes folder on the laptop.
- **Vendored unchanged** in `staging/factory-gates/playwright/vendor/power-platform-playwright-toolkit/` with the repo's `LICENSE` and `NOTICE.md` (52 files matching GitHub's blob hashes) and our `PROVENANCE.md`. Three rows in `docs/component-register.md`: the toolkit, `playwright-ms-auth`, and the other npm packages.
- **The kit:** `playwright.lcp.config.ts` (specs from `TEST_SPECS_DIR`, `*.spec.ts` and `*.test.ts`; one worker, no full parallel, one retry in CI, trace on first retry; HTML and JUnit; projects `sign-in`, `model-driven` and `canvas` with storage states `.auth/mda.json` and `.auth/canvas.json`); a lockfile built from Microsoft's with the same sha512 values; helpers in `lib/` (accessible-name selector with no CSS route, run tag and tagged rows deleted after each test, axe-core against `a11y-baseline.json`, keyboard-only journey, sign-in); three Northwind model-driven examples (`ui-order-grid-01`, `ui-order-form-01`, `ui-order-a11y-01`, criteria `@AC-3` to `@AC-5` as stand-ins); nine self-checks with no browser. README in the folder.
- **Checks with no sign-in, all pass** (scratch copy): `npm ci --ignore-scripts` (58 packages), the type check (vendored toolkit included), `--list` (6 tests in 4 files, also from a folder outside the kit), the self-checks with the gate's own `--reporter=html,junit` (9 passed; JUnit and HTML land in the evidence folder). Two deliberate breaks (no criteria tag, a CSS selector) each failed.
- **The sign-in variables are settled from the code** (Session 46 finding 5 was not right): `playwright-ms-auth` reads `MS_AUTH_EMAIL`, `MS_AUTH_CREDENTIAL_TYPE`, `MS_AUTH_CREDENTIAL_PROVIDER`, `MS_AUTH_KEYVAULT_ENDPOINT` (a URL) and `MS_AUTH_KEYVAULT_SECRET_NAME`; nothing reads `KEYVAULT_NAME`, `AZURE_KEYVAULT_URL` or `AZURE_CERTIFICATE_NAME`. **The gate step's change is written down** in the kit's README ("The change to the gate step"), for a gate pull request later at Boroon's word; the gate repo is not touched.

Found (reading notes):
- `playwright-ms-auth` signs in with **Microsoft Edge** (`msedge` channel). GitHub's hosted Ubuntu 24.04 image has Edge 157; a self-hosted runner needs it. It reads the certificate as a Key Vault secret and takes it as a certificate only if the content type is `application/x-pkcs12`. It signs in to Azure through the Azure CLI first, so the job's existing `azure/login` serves.
- It is one person's package (5 stars), at 0.0.x, though its licence names Microsoft. It runs in the job that holds the Test identity's session. Recorded as a risk; pinned by sha512, no install scripts.
- With `--reporter=html,junit` on the command line, Playwright drops the config's reporter paths and JUnit would go to standard output. The config now sets `PLAYWRIGHT_JUNIT_OUTPUT_FILE` and `PLAYWRIGHT_HTML_OUTPUT_DIR`, which Playwright reads first.
- The gate step never installs Playwright's browsers; `npm ci` does not.
- The toolkit's `saveRecord()` asks for a button named "Save", which also matches "Save & Close", and its model-driven launch waits a fixed 30 seconds each time. `GenUxPage` can delete every app whose name starts with a prefix; specs must never use it.
- The run tag column `nwind_sampledataoriginalid` is not on Northwind's Orders form, so the kit writes the tag with `Xrm.WebApi` in the signed-in app, as the test user.

Files changed: `staging/factory-gates/playwright/` (new: config, package files, `tsconfig.json`, `.gitignore`, `a11y-baseline.json`, `README.md`, `lib/` 7 files, `kit-tests/kit.check.ts`, 3 example specs, `vendor/` 53 files), `docs/analysis/playwright-kit-reading-notes.md` (new), `docs/component-register.md` (3 rows), `staging/README.md` (the `factory-gates/` row and a rule for the kit), `docs/progress.md`; on 26 November, at Boroon's word above, `staging/factory-manifestos/conventions/locked-scenarios.md` (the canvas class and the `@canvas` bullet) and `docs/sources/plan-v3.1.md` (5.8's UI row), then `CLAUDE.md` (the plan row lists that edit). Not changed: `docs/plans/schedule.md` (2546 is not finished; DG9 is left).

Time and tokens (in 2546's body, rev 10; session `59f19359`, the whole session to 26 November, its four reader agents included, measured before the last commit, `--root` the main folder's project transcripts; it replaces the line measured on 25 November before the first commit): active time 1 h 10 min (gaps over 10 minutes not counted), from 25 Nov 21:02 to 26 Nov 12:25 (UTC+11). Tokens: 214,199 output; 43,280,931 processed in all, of which 41,960,946 were cache reads. From 1 local transcript.

Open items:
- **For the scenario session (Session 51) and Boroon:** nothing in its draft conventions differs from the kit. Two additions for that file: canvas UI tests carry `@canvas` (the kit's project split), and the UI examples use `@AC-3` to `@AC-5`. Hand-over note in the shared notes folder. **Done 26 November:** `@canvas` and the canvas class are in the conventions, at Boroon's word; the `@AC-3` to `@AC-5` stand-ins need no change (the scenario session).
- **`CLAUDE.md`'s plan row** now lists this session's plan edit (5.8's UI row, the canvas class), added at Boroon's own word in this session on 26 November 2026.
- **The gate step change** (kit README): the five variables, `LCP_EVIDENCE_DIR`, `--ignore-scripts`, the browser install, and (proposed) the test user, certificate name, app ID and a `ui` switch from the project's `gate.json` through `project_settings.py`, with that step moved above the Playwright step. A gate pull request at Boroon's word; plan Appendix A's step to match, also at his word.
- **For 2541 and 3060:** the test user's certificate as a Key Vault certificate in PKCS#12; "Key Vault Secrets User" for the Test identity on that vault or secret; a security role for the test user that can create, read and delete `nwind_orders` rows.
- **For DG9 (2546 part 2):** sign-in straight at the model-driven app's URL is untested (Microsoft's script goes through the maker portal first); the Save command's accessible name; Ctrl+S in headless Chromium; the axe baseline's first entries; run times against plan 5.8.
- `playwright-ms-auth` 0.0.20, Playwright 1.65.1 and axe 4.14.1 exist; not taken (A1).
- `CLAUDE.md`'s `staging/` row still lists only DG1's files; whoever next edits it adds the spec-kit and `playwright/` folders.

Pull request 67 (https://github.com/boroonmahanta/overnight-ai-factory/pull/67), opened 26 November 2026 at Boroon's word, after main (pull requests 65 and 66) was merged into the branch. **Merged by Boroon on 26 November 2026** (`e89db34`). 2546 stays Building, not closed: DG9 (the run in `factory-test`, Fri 27 Nov) is part of it and not done.

Next steps:
1. Boroon decides the gate step change (kit README), for a gate pull request.
2. 2739 moves `playwright/` to `factory-gates` with the rest of `staging/`.
3. DG9 runs the examples in `factory-test` once 2541 and 2447 are done.

## Session 51, 2026-11-25, branch `claude/session-51-2546-scenarios`

ADO 2546, DG7 part 1: the locked scenario format. On the laptop (desktop app), the documents track, a day after DG7's Tue 24 Nov start. Session renamed "44. Stage 1 - Build - Scenario conventions and Playwright kit", like the others. Planning branch in its own worktree (`.claude/worktrees/session-50-2546`, from `origin/main` at `dae3155`), because other sessions share the folder. First named Session 50; renamed to 51 when it was found that the session "Unblock the gate's static job for 2539" had already logged itself as Session 50 (gate PR 30).

Read for it: DG7 in `docs/plans/stage-1-day-gate-plan.md`; plan 5.8, 5.9 and Appendix A's `verify-in-test`; ADO 2546 and 3027; Sessions 42, 46 and 48's entries; in the gate (`release` at `4ab02ca`) `lcp-gate.yml`'s scenario and Playwright steps, `simple_yaml.py`, `check_spec.py`'s ID rule, `protected-paths.json`, `templates/CODEOWNERS` and the DG5 fixture spec 90101 with its stand-in tests; in `AI-Business-Solutions/ai-factory-nwt` (`main`) the Orders and Customers tables, the order status choice and the classic workflow "Sample Data Load Order Option Sets".

Decisions (Boroon, 25 November 2026, asked in this session):
- **DG7 is split in two.** This session writes the scenario format, which 3027 waits on. The Playwright kit goes to its own session, because Microsoft's toolkit (`microsoft/power-platform-playwright-samples`, MIT, commit `3233f3e`, `packages/power-platform-playwright-toolkit/`, 49 files, 407 KB) must be read in full first (rule 19) and needs his OK to download.
- **The kit session is top level, not nested** (his note on the card). It is "45. Stage 1 - Build - Playwright kit v0", Session 52, branch `claude/session-52-2546-playwright-kit`. Its brief did not come through with the card, so it went by message, then a second message corrected its number from 51 to 52.

Done (`staging/factory-manifestos/conventions/`):
- **`scenario.schema.json`**: one JSON Schema (2020-12), version 1, for workflow scenarios (`kind: workflow`, `tests/scenarios/`) and Web API tests (`kind: api`, `tests/acceptance/api/`), per D4: `seed`, one `trigger` (row create, update or delete, or a flow's HTTP trigger), `expect` (`rows` by `ref` or `filter`, `plugin_trace`, and `run` as a secondary signal only), timeout and polling. Written for the gate's own YAML reader.
- **`locked-scenarios.md`**: rules for every type (who writes and approves, the locks, IDs and file names, criteria, run tags, clean-up, one at a time, no real data, the held-out set), then one section per type in plan 5.8, the format in short, what the schema cannot check (for the runner), and six open points.
- **Two Northwind examples** in `examples/northwind/tests/`, testing what Northwind already does, so they pass on an unchanged import: `wf-order-status-shipped-01` (its classic workflow sets an order's status to 2, Shipped, when an order is created with the sample-data status "Shipped") and `api-order-number-01` (the autonumber order number, `{SEQNUM:4}`; Northwind has no plug-ins or business rules).
- **Checked:** both examples parse the same with the gate's `simple_yaml.py` and PyYAML (the gate's test venv), and fit the schema; 9 good variants pass and 30 broken copies fail. The validator is a scratch one for the keywords the schema uses (no JSON Schema library is installed), so this is not a full-library check. The first run caught one real problem: the gate's reader refuses a key named `null`, so the check is `empty`.
- `staging/factory-manifestos/README.md`, DG7 in the day-gate plan and the schedule's 2546 row and Changes say so.
- ADO: **2546 Building**, body gains a Session 51 section (rev 8), keeping Session 50's note; a comment on **3027** with where the format is, the good and bad cases to keep as runner tests, and the open points.

Choices made without asking (say if any is wrong):
- IDs `wf-`, `api-`, `ui-`, `agent-`, `set-`, and `ho-` before any of them for the held-out set; a file is named after its ID, as `check_spec.py` and Session 50's `trace_criteria.py` already read it, so neither needs a change.
- Run tag `lcp-run:<run ID>/<test ID>`, written by the runner into a `tag_column` the test names, a text column of at least 100 characters. Not the primary name: Northwind's is the order number, 8 characters. Northwind's tables all have `nwind_sampledataoriginalid` (100).
- A run record never decides a case: not found is unknown, found with another status fails. Web API tests have none. Northwind's workflow deletes its succeeded jobs, so its example expects "unknown".
- Serial runs are worked out by the runner from the tables a scenario names; no field for it.
- Logical names only; the runner looks up Web API names and lookup links (Northwind's orders are `nwind_orderses`).
- The Copilot Studio conversation format is left to the Direct Line runner's build; only its folder, ID and `criteria` are set. Built-in test sets are CSV under `tests/acceptance/agents/sets/`.

Found:
- Northwind as imported has no cloud flows, plug-ins or business rules: only four classic background workflows, each setting a choice from a sample-data text column on create. A real HTTP-triggered flow scenario needs a project change (2539's PR could add one).
- Another session wrote 2546's body at the same time (Session 50, rev 7); the update with a revision check stopped and was redone on top of it.

Files changed: `staging/factory-manifestos/conventions/` (new: `locked-scenarios.md`, `scenario.schema.json`, `examples/northwind/tests/scenarios/wf-order-status-shipped-01.yaml`, `examples/northwind/tests/acceptance/api/api-order-number-01.yaml`), `staging/factory-manifestos/README.md`, `docs/plans/stage-1-day-gate-plan.md`, `docs/plans/schedule.md`, `docs/progress.md`. No plan edit: plan 5.8 already says what the format holds.

Time and tokens (in 2546's body; session `48ae32f0`, measured before the last commit, `--root` the main folder's project): active time 0 h 32 min (gaps over 10 minutes not counted), from 25 Nov 20:49 to 25 Nov 21:20 (UTC+11). Tokens: 79,096 output; 15,838,700 processed in all, of which 15,404,972 were cache reads. From 1 local transcript.

Open items:
- **3027 can start** from the format on this branch (or `main` once merged). It settles the open points it owns: the HTTP trigger's address, `flowrun` versus `asyncoperation`, and whether the gate keeps a hashed copy of the schema beside the runner.
- **Plug-in trace logging** must be on in `factory-test` before any `plugin_trace` check can pass (2541 or 2459).
- **The Northwind spec for 2539** must map real criteria to these two IDs (the examples use `AC-1` and `AC-2` as stand-ins), and the files move to `ai-factory-nwt` by pull request there.
- **Merging:** this branch and Session 50's (`claude/sad-mclaren-013be5`) both add to the top of this log and to the schedule's Changes; whichever merges second takes the other's lines.
- **Session 52** (the kit) reports in its own session; it is top level, so no note comes here.

Planning PR: https://github.com/boroonmahanta/overnight-ai-factory/pull/64, opened at Boroon's word on 25 November 2026, for him to merge.

Next steps:
1. 3027 (`run_workflow.py`) on Laptop A, from this format.
2. Session 52: the Playwright kit, then DG9 on Fri 27 Nov.

## Session 50, 2026-11-25, branch `claude/sad-mclaren-013be5`

For ADO 2539 (the Stage 1 exit test), on the laptop (desktop app), started by another session. Every real gate run stopped at `static`: its "Lints and limits" step called four unwritten scripts (`lint_canvas_yaml.py`, `lint_accessible_labels.py`, `trace_criteria.py`, `check_inventory.py`), so `verify-in-test` never started (Session 48's finding 10, in `docs/plans/factory-test/README.md` on Session 48's branch, which has no planning PR yet). No story wrote them before 2539: 2538 left three for DG7 (2546) and one for 2588. Planning branch in this worktree, fast-forwarded to `main` at `dae3155`. The gate branch `gate-static-lints` is in a worktree of the gate clone inside it, `factory-gates/`, from `origin/release` at `4ab02ca` (after gate PR 29); the shared gate clone was not switched.

Read for it: Session 48's entry and hand-over note, finding 10, ADO 2539, 2546, 2588, 2538 and 3027, and in the gate the README, `pending-scripts.txt`, `tests/test_workflow.py`, `lcp-gate.yml`, `spec/check_spec.py`, `check_specs.py`, the four written lints and `check_protected_paths.py`.

Decision (Boroon, 25 November 2026, asked in this session, of three options): **write all four now, each the smallest version that fails closed**, tested on the real Northwind export. Not chosen: take the four calls out of `static` for Stage 1; or write three and take `check_inventory.py` out until 2588.

Done: **gate PR 30**, https://getai.ghe.com/GetAI-IP/factory-gates/pull/30 (branch `gate-static-lints`, commit `3911834`; `self-test` green, run 41120051), open for Boroon to merge.
- `lint_canvas_yaml.py` fails any canvas source (`.pa.yaml`, `.fx.yaml`), packed canvas app (`.msapp`) or `CanvasApps` folder, with the reason.
- `lint_accessible_labels.py`: every control on a model-driven form or dashboard has a name, either a cell label or, for a cell bound to a column, the column's display name. Microsoft documents that an empty label falls back to it, and spike 0.19's real export needs this. It fails canvas apps, code apps, PCF controls and HTML web resources, which it cannot check yet.
- `trace_criteria.py`: on every spec, changed or not, every `AC-<n>` maps to a file in `tests/acceptance/` or `tests/scenarios/`, read with the gate's own `spec/check_spec.py`. An agent PR needs one spec for its story.
- `check_inventory.py`: until 2588, every agent PR fails, and so does any inventory beside `src/`. A human PR passes.
- The step now passes `map`'s lane and story. `pending-scripts.txt` is down to `verify-in-test`'s three. 62 new tests, 721 in all, pass. Manifest, hash and ruleset checks are clean. The whole step passes on `ai-factory-nwt` `main` (72 form files, 216 control cells). A copy broken 31 ways was caught every time, after one test gap was fixed.

Found: Northwind's forms label all 216 control cells. Dataverse-made forms (spike 0.19's reset commit) leave the name cell's label empty, so a check without the display-name fallback would fail real exports.

Files changed: here `docs/progress.md`, `docs/plans/schedule.md`, `docs/sources/plan-v3.1.md` (Appendix A's step, a 14.4 row) and `CLAUDE.md`; in `GetAI-IP/factory-gates` (gate PR 30) `lcp/lint_canvas_yaml.py`, `lcp/lint_accessible_labels.py`, `lcp/trace_criteria.py`, `lcp/check_inventory.py` and their four test files (new), `.github/workflows/lcp-gate.yml`, `pending-scripts.txt`, `tests/test_workflow.py`, `scripts.sha256`, `README.md`. ADO: 2539 (Session 50 section), 2546 and 2588 (a note each).

Time and tokens: see ADO 2539's body (Session 50 section).

Open items:
- **Boroon: merge gate PR 30** once `self-test` is green. Regenerate the manifest first if 3027's gate PR merges before it.
- Choices for Boroon, in the gate README: new arguments for the trace and inventory checks; a label in any language counts; HTML web resources, PCF controls and code apps fail outright; the floor still lists scenario coverage and shared use as unchecked.
- **Done, at Boroon's word (25 November 2026, "Yes, edit it"):** plan Appendix A's "Lints and limits" step now matches gate PR 30 byte for byte (the `map` lane and story, the four new calls and comments), with a 14.4 row, "`static`'s last four checks". 5.7's trusted-script list is not changed: it names the full checks these grow into. `CLAUDE.md`: the plan row, the 14.4 summary, the Appendix A row and the line map (sections 14 to E move by up to 8 lines).
- After this, a real run still stops in `verify-in-test`: `run_workflow.py` (3027, which waits on DG7), the Playwright kit (DG7), Key Vault and storage (3060) and the test user (2541). When DG7 adds specs to `ai-factory-nwt`, each criterion's scenario must be in a locked folder, or the trace fails.
- Finding 10 in `docs/plans/factory-test/README.md` (Session 48's branch) can say gate PR 30 settles it, once that branch lands.

Planning PR: https://github.com/boroonmahanta/overnight-ai-factory/pull/66, opened at Boroon's word on 25 November 2026, for him to merge. Gate PR 30 was merged by Boroon on 25 November 2026 (10:09 UTC), after this entry was written. Later the same day, at Boroon's word, another laptop session merged `main` into this branch and Session 48's (pull request 65), keeping both sides, and fixed the lines gate PR 30's merge left out of date: this file's "Current state", `CLAUDE.md`'s Appendix A row here, and on Session 48's branch `CLAUDE.md`'s `factory-test` and `factory-gates` rows and the `factory-test` README (finding 10 settled, the Test identity's credential). It also read `release` back at `5ba13be` in a separate copy of the gate clone, with the shared clone not switched: 721 tests pass (4 skipped by design), the manifest, hash and rulesets checks are clean, and 3 scripts are pending, all `verify-in-test`'s.

Next steps: 1. Boroon merges gate PR 30, then a read-back of `release`. 2. 3027 and DG7, then 2539.

## Session 49, 2026-11-24, branch `claude/session-49-2541-test-user-vault`

ADO 2541 again, on the laptop (desktop app), the evening of its Tue 24 Nov date, to see what could move after Session 46. Session renamed "43. Stage 1 - Add - factory-test test user and Key Vault", at Boroon's word ("name the session like the rest of the sessions, dont nest it"): top level in the sidebar group, no parent session. Planning branch in its own worktree (`.claude/worktrees/session-49-2541`, from `main` at `e9807b8`), because Session 48 (3059) has uncommitted edits to `docs/plans/factory-test/README.md` in its worktree.

Found (reads only, as Boroon by `az`, about 22:00 UTC+11):
- The test user `factory-test-nwt@getai.com.au`, the group `factory-cba-test-users` and the resource group `rg-getai-factory-aue` do not exist yet. So nothing of 2541's rest can be done today.
- `getai-nwt-test` has no federated credential yet. The Northwind repo `AI-Business-Solutions/ai-factory-nwt` exists since 24 November 2026 (Session 48, 3059), with its OIDC subject template and the `lcp-test` environment. 3059's own body (item 5) makes this credential from the first gate run's subject, so it is not done here.

Decisions (Boroon, 24 November 2026, asked in this session):
- **The admins' message is sent**; waiting on them. Their names are still not in ADO 2541.
- **Plan 5.3 is not edited now** (Session 46's two findings: the Connection reference table's audit, and the Test identity's App permissions).
- **Northwind reaches `factory-test` only through the gate**, as a managed import (2459, or a gate run on a pull request to `ai-factory-nwt`), never by a hand-made unmanaged import. DG9's step 1 now says so.

Files changed: `docs/plans/factory-test/README.md` (where it stands, the Northwind line confirmed, the message marked sent), `docs/plans/stage-1-day-gate-plan.md` (DG9 step 1), `docs/plans/schedule.md` (2541's status and a Changes line), `docs/progress.md`. No date moves. ADO 2541: body gains a Session 49 section (rev 8); still Building.

Time and tokens (in 2541's body; session `634dba04`, measured before the last commit, `--root` the main folder's project transcripts): active time 0 h 08 min (gaps over 10 minutes not counted), from 24 Nov 21:59 to 24 Nov 22:07 (UTC+11). Tokens: 19,205 output; 2,579,656 processed in all, of which 2,374,624 were cache reads. From 1 local transcript.

Open items:
- **2541 did not finish on its Tue 24 Nov date.** It stays Building until the identity admins (the test user, its licence, the group, the test CA in the trust store, certificate sign-in) and the CSP subscription's owner (the resource group, Owner for Boroon) act. Then, back here: the vault and the certificate by CLI (README, section 2), the `certificateUserIds` value to the admins, Basic User in `factory-test`, and the CA key decision.
- **2447 (spike 0.11, Thu 26 Nov) needs the test user and the vault**, so it slips if the admins are not done by Wednesday. Dates move only at Boroon's word.
- The admins' names, for ADO 2541, when Boroon gives them.
- Session 48's README edit (section 3, the Northwind repo) and this session's (sections at the top, "Not done on purpose" and the message) touch different lines; whichever pull request merges second takes the other's in a merge from `main`.

Planning PR: https://github.com/boroonmahanta/overnight-ai-factory/pull/63, opened at Boroon's word on 25 November 2026, for him to merge.

Next steps:
1. Wed 25 Nov: 2459 (spike 0.10) in `factory-test`, with `getai-nwt-test` (needs only those two).
2. When the admins are done: finish 2541, then 2447.

## Session 48, 2026-11-24, branch `claude/session-48-3059-nwt-repo-7bd26a`

ADO 3059, the Northwind project repo, on the laptop (desktop app), not dated (needed before 2539). Started by another session ("42. Stage 1 - Add - Northwind project repo"), then moved to top level at Boroon's word ("dont nest this session"). Planning branch in its own worktree, from `origin/main` at `e9807b8`. The gate branch is in a worktree of the gate clone inside it, `factory-gates/`, from `origin/release` at `f72128e`; the shared gate clone was not switched. The project repo was worked in a clone in the session scratchpad.

Read for it: Sessions 46 and 47's entries and the open item "Five orgs, one central gate"; `docs/plans/factory-test/README.md` sections 3 and 4; ADO 3059 and its comments; Session 47's hand-over note; in the gate, `lcp-gate.yml`, `project_settings.py`, `apply_rulesets.py`, `check_manifest.py` with its tests, `manifest.py`, `merge_policy.py`'s trust file handling, `lane_map.py`.

Decisions (Boroon, 24 November 2026, each asked in this session):
- Make the repo now: private, first commit with a README and CODEOWNERS from the gate's template, Write for the three `ai-factory-*` teams, repository ruleset `main-protection` copied from the caller's until 2521; `integration` from `main` once the source has merged.
- Make the org property `factory` now, with `apply_rulesets.py`'s definition, and set `factory = enabled` on the repo.
- The subject template keeps the three keys (`repo`, `context`, `job_workflow_ref`); `workflow_ref` is revisited after 2539.
- Download `NorthwindTraders_final.zip` and read it; then leave the **canvas apps out** (strip them from a copy before import); import into `factory-lane-1`; export, unpack with `Both`, run the gate's offline checks, and open a PR into `main`.
- **One gate PR** for `projects/nwt/` and the manifest check's new kinds.
- **Make the federated credential now from the expected subject**, since no run can show it yet (finding 10 below).

Done (each create at Boroon's word, each read back; IDs in ADO 3059; record `docs/plans/factory-test/README.md` sections 3 and 4):
- **`AI-Business-Solutions/ai-factory-nwt`**: private; `main` with the README and CODEOWNERS (no CODEOWNERS errors); the three teams on Write; ruleset `main-protection` (read back identical to the caller's); the org property `factory` (only org admins set values) and `factory = enabled` here; environment `lcp-test` (no branch policy) with `TENANT_ID`, `LCP_TEST_APP_ID`, `LCP_TEST_ENV_URL`; repository variables `PROJECT_ID` = `nwt` and `LCP_AUTOMERGE_ENABLED` = `false`; the subject template; the repo on all six token secrets and variables.
- **The federated credential `ai-factory-nwt-lcp-test`** on `getai-nwt-test`, from the expected subject.
- **Northwind:** downloaded (666,816 bytes, unmanaged, 1.0.0.6, prefix `nwind`); a copy without its five canvas apps (`docs/plans/factory-test/strip_canvas.py`); imported into `factory-lane-1` as Boroon (4 min 24 s, then published; the four classic workflows on, the app there); exported unmanaged and managed; unpacked with `Both` (215 files). **`ai-factory-nwt` pull request 1** (https://getai.ghe.com/AI-Business-Solutions/ai-factory-nwt/pull/1), into `main`, for Boroon to merge.
- **Gate PR 29** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/29, branch `gate-3059-nwt-onboarding`, on `f72128e`): `projects/nwt/gate.json` (no held-out set, no agents), `projects/nwt/test.settings.json` (from `pac solution create-settings`; all lists empty); `check_manifest.py` knows global choices (`OptionSets/`, type 9) and the `_managed.xml` halves of a `Both` unpack; a second real fixture, `tests/fixtures/export-both/` (cut down by `docs/plans/factory-test/cut_fixture.py`); 8 new tests, 659 in all, 4 skipped by design, all pass; seven deliberate breaks each failed; `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean; `scripts.sha256` regenerated; README (the manifest check section, finding 11, rows, test count).
- ADO 3059 **Building**, body rewritten with all of the above, what waits, and the time line.

Found (README findings 9 to 12 in `docs/plans/factory-test/README.md`):
- `PROJECT_ID` must be a repository variable, not only an environment one: `danger` reads it (OpenTelemetry and `projects/<id>/trust.yml`) and has no environment. ADO 3059's body had it in `lcp-test` only.
- **The manifest check failed Northwind 12 times** beyond the canvas apps: five global choices (files and root components) and the app's and site map's `_managed.xml`. A missing global choice file packs with exit 0 and drops the choice (pac 2.15.1, unmanaged and managed). Gate PR 29 fixes the check.
- **A managed pack from a `Both` unpack works offline** (gate finding 11, open since Session 30): the managed zip says `Managed` 1 and holds the same kinds. Whether it imports into Test is 2459's or 2539's.
- **A real gate run stops at `static` today**: "Lints and limits" calls four unwritten scripts (`lint_canvas_yaml.py`, `lint_accessible_labels.py`, `trace_criteria.py`, `check_inventory.py`), so `verify-in-test` never starts. No story writes them before 2539.
- The export-diff plan counts the app and site map twice, once per `_managed.xml` (`other_added`). Not changed.

Time and tokens (in 3059's body; session `4b33720c`, whole session including the merges and `integration` on 25 November, measured before the last commit, `--root` this worktree's own project folder): active time 1 h 06 min (gaps over 10 minutes not counted), from 24 Nov 21:37 to 25 Nov 20:11 (UTC+11). Tokens: 143,321 output; 46,975,749 processed in all, of which 45,973,393 were cache reads. From 1 local transcript.

Files changed:
- Here: `docs/progress.md`, `docs/plans/schedule.md`, `docs/plans/factory-test/README.md`, `docs/plans/factory-test/strip_canvas.py` and `cut_fixture.py` (new), `CLAUDE.md` (the `factory-test` and `factory-gates` rows).
- In `GetAI-IP/factory-gates` (gate PR 29): `lcp/check_manifest.py`, `tests/test_check_manifest.py`, `tests/fixtures/export-both/` (new), `projects/nwt/gate.json` and `test.settings.json` (new), `scripts.sha256`, `README.md`.
- In `AI-Business-Solutions/ai-factory-nwt` (new): `README.md`, `.github/CODEOWNERS` on `main`; `src/` on `northwind-source` (pull request 1).

Later in the session (25 November 2026):
- **Boroon merged both pull requests**: gate PR 29 on 24 November 2026 (11:33 UTC; `release` at `4ab02ca`, the same tree as the tested `c52fb9e`) and `ai-factory-nwt` pull request 1 on 25 November 2026 (09:07 UTC; `main` at `8056437`, 215 files under `src/`). Both branches were deleted on merge.
- **`release` read back:** 659 tests OK (4 skipped by design); `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean; 7 scripts still pending. The gate worktree and its local branch are removed.
- **`integration` made from `main`** in `ai-factory-nwt`, at Boroon's word ("Yes, after I merge"); both read back at `8056437`.
- ADO 3059: a comment records all three; it stays Building.
- Proposed and started by Boroon: the session "Unblock the gate's static job for 2539" (finding 10).

Open items:
- **Done: Boroon merged gate PR 29 and `ai-factory-nwt` pull request 1; `integration` is made; `release` is read back** (above). 3027's gate PR now starts from `4ab02ca`.
- **The four unwritten `static` lints block 2539** (finding 10). Ways out, for Boroon: write them (three wait on DG7's format, one on the inventory design, 2588), or decide what `static` runs for the exit test. Until then no run reaches `verify-in-test`, the Test sign-in or the credential. Now in its own session, "Unblock the gate's static job for 2539", started by Boroon on 25 November 2026.
- **3060:** `LCP_KEYVAULT` and `EVIDENCE_ACCOUNT` go into `lcp-test` once the vault and storage exist.
- **The credential is unconfirmed** until a run reaches `verify-in-test`; AADSTS700213 names the right subject if it is wrong.
- **Not done from 3059's list:** the spec folder and `tests/acceptance/` (DG7, 2546).
- **Hardening:** `workflow_ref` in the subject template, after 2539 shows its value on a ruleset run.
- **Follow-up:** `plan_from_export.py`'s double count of `_managed.xml` app and site map files.
- **Plan edits for Boroon** (none made): 5.6 could say the project's source is unpacked with `Both` (the managed pack works offline); and Appendix A or 5.7 that `PROJECT_ID` is a repository variable.

Planning PR: https://github.com/boroonmahanta/overnight-ai-factory/pull/65, opened at Boroon's word on 25 November 2026, for him to merge.

Next steps:
1. Done: both pull requests merged; `integration` made.
2. Boroon decides how `static` passes for 2539 (finding 10), in its own session.
3. 2521 applies the rulesets (the property is in place); 2459 imports into `factory-test`.

## Session 47, 2026-11-24, branch `claude/awesome-newton-e32499`

ADO 2531, the callers build, on the laptop (desktop app), track C, a day before its Wed 25 Nov start. Started from Session 46's session, then moved to top level and renamed "41. Stage 1 - Build - Reusable gate workflow and callers", at Boroon's word. Planning branch in its own worktree (`.claude/worktrees/awesome-newton-e32499`, from `main` at `3fd9565`). The gate branch is in a worktree of the gate clone inside it, `factory-gates/`; the shared gate clone was not switched.

Read for it: Sessions 44 to 46's entries and the open item "Five orgs, one central gate"; ADO 2531 and its four tasks; in the gate repo `lcp-gate.yml`, `make_rulesets.py`, `apply_rulesets.py`, `org.json`, the README; spike 0.2's `probe.yml`, `required.yml` and claims; GitHub's Enterprise Cloud docs on reusable workflows, OIDC with reusable workflows, ruleset rules, troubleshooting rules and enterprise code governance (24 November 2026).

Decisions (Boroon, 24 November 2026, each asked in this session):
- Run check (a) live with a disabled probe ruleset, then delete it. Yes.
- The caller repo is **`ai-factory-gate-caller`**.
- Create it now in `AI-Business-Solutions`, with its two files; run the check (c) probe on two scratch branches; give it a `main-protection` ruleset like `factory-holdout`'s. Yes to all three.
- Boroon is an enterprise owner of `GetAI` (asked, because enterprise rulesets could replace the callers).

Done:
- **Check (a) settled: an org ruleset cannot require a workflow from another org.** A ruleset posted to `AI-Business-Solutions` (enforcement disabled, targeting a repo name that does not exist) naming `factory-gates`' `lcp-gate.yml` got HTTP 422, "Workflow source repository is not accessible by this organization". Nothing was created. `factory-gates`' Actions access already reads `enterprise`, so that setting allows calling, not requiring. Callers are needed.
- **Check (c) settled across orgs: `job_workflow_ref` names the called workflow.** A claims-only probe on a scratch branch of `factory-gates`, called from a scratch branch of the new caller repo (run 40800501), gave `job_workflow_ref` `GetAI-IP/factory-gates/.github/workflows/oidc-claims-probe.yml@refs/heads/oidc-claims-probe`. `repository` and `sub` were the caller's. `workflow_ref` named the caller's file **with no enterprise suffix**, unlike spike 0.2's ruleset run, so the suffix may belong to ruleset workflows only. The called job did not see `factory-gates`' own variables. Both scratch branches deleted. So the Test identity's pin to `lcp-gate.yml@refs/heads/release` holds across orgs.
- Check (d) was settled by Session 45. Check (b) was already true.
- **Gate PR 28** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/28, branch `gate-reusable-workflow`, on `release` at `1c22a4a`): `lcp-gate.yml` is `on: workflow_call` only, no inputs, the three App keys by name, none required, so it no longer runs on the gate's own pull requests. `templates/caller/` holds the caller's `lcp-gate.yml` (runs on `pull_request` and `merge_group`; one job calling the gate at `@release`, never a commit, with the gate jobs' permissions together, the three keys by name, never `secrets: inherit`) and its CODEOWNERS (platform admins). `org.json` has `caller_repository`, `caller_repository_id` and `caller_workflow_ref` (`refs/heads/main`) in place of `gate_repository*`, and `factory-required-workflows` now points at the caller. New `test_caller.py` (7) and two workflow tests: 651 tests, 4 skipped by design; all 25 deliberate breaks failed. README section "Callers". `scripts.sha256` regenerated. `self-test` green (run 40798066), and no `lcp-gate` run on the PR.
- **`AI-Business-Solutions/ai-factory-gate-caller`** (at Boroon's word): private; first commit holds a README and the two template files from the gate branch; Actions access "Accessible from repositories in the organization"; repository ruleset `main-protection` copied from `factory-holdout` (pull requests only, no force push, no deletion, no bypass, 0 approvals until 2520). IDs in ADO 2531.
- ADO: 2531 **Building**, body rewritten with all of the above and the time line; tasks 2532 (a), 2533 (c) and 2534 (d) Closed with their results; 2535 Active.

Also from GitHub's docs (Enterprise Cloud, read 24 November 2026), new to the factory:
- Ruleset workflows "can't use most CodeQL actions", except `upload-sarif`, also inside a called workflow. The gate uses only `upload-sarif`.
- Ruleset workflows "do not run on events triggered by the `GITHUB_TOKEN`". The night driver must open its pull requests with an App token, or the gate never runs on them.
- A private workflow runs only on private repos, so project repos must be private.
- Enterprise rulesets can also require workflows. One enterprise ruleset pointing straight at the gate could replace the four callers. Not tried: whether it accepts another org's repo is not stated, it needs an enterprise custom property, and `apply_rulesets.py` speaks only the org endpoints.

Time and tokens (in 2531's body; session `b3ced6a1`, whole session including the release check and close, measured before the last commit, with `--root` set to this worktree's own project folder): active time 0 h 45 min (gaps over 10 minutes not counted), from 24 Nov 17:30 to 24 Nov 20:41 (UTC+11). Tokens: 134,317 output; 32,802,056 processed in all, of which 31,714,016 were cache reads. From 1 local transcript.

Files changed:
- Here: `docs/progress.md`, `docs/plans/schedule.md`, `CLAUDE.md` (the `factory-gates` row).
- In `GetAI-IP/factory-gates` (gate PR 28): `.github/workflows/lcp-gate.yml`, `templates/caller/lcp-gate.yml` and `CODEOWNERS` (new), `rulesets/org.json`, `rulesets/factory-required-workflows.json`, `lcp/make_rulesets.py`, `lcp/apply_rulesets.py`, `tests/test_caller.py` (new), `tests/test_workflow.py`, `tests/test_make_rulesets.py`, `tests/test_apply_rulesets.py`, `README.md`, `scripts.sha256`.
- In `AI-Business-Solutions/ai-factory-gate-caller` (new): `README.md`, `.github/workflows/lcp-gate.yml`, `.github/CODEOWNERS`.

Open items:
- **Done: gate PR 28 and planning PR 61 merged by Boroon on 24 November 2026** (gate PR 28 at 08:24 UTC). Checked on `release` (`f72128e`, the same tree as the tested `82c6ce3`): 651 tests OK (4 skipped by design); `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean; 7 scripts left on `pending-scripts.txt`. The caller repo's two files equal `templates/caller/` on `release`. The gate worktree and its local branch are removed; the remote branch was deleted on merge. **ADO 2531 Done** at Boroon's word ("close 2531"), with task 2535 Closed, the whole session's time line in its body, and a comment recording the merges. Its Start and Finish Dates are not changed. Recorded on branch `claude/session-47-2531-done`, planning PR https://github.com/boroonmahanta/overnight-ai-factory/pull/62, opened at Boroon's word on 24 November 2026, for him to merge.
- **Done: `ai-factory-platform-admins` has Write on the caller repo.** Boroon gave it on 24 November 2026; read back in Session 48 (the team's permission on `ai-factory-gate-caller` is `push`).
- **For 2521:** `apply_rulesets.py resolve` fills `caller_repository_id` (and the team and App IDs); then check what check names a ruleset run reports through the caller (`lcp-gate / map lane` and so on), since `main-gate` and `integration-gate` pin a check named `lcp-gate` that may never appear.
- **Plan edits for Boroon** (none made): Appendix A's `on:` (now `workflow_call` with three secrets) and its header; 5.7 part 1 (the org ruleset points at the org's caller repo, which calls the gate at `release`); a 14.4 row for the callers and the name `ai-factory-gate-caller`; risk 5 could say "across orgs: `job_workflow_ref` checked 24 November 2026".
- **Hardening to decide:** any workflow in a project repo can now call the gate, and the Test credential's subject (`repo`, `context`, `job_workflow_ref`) would accept it. It still runs only the gate's trusted jobs, and agents cannot add a workflow (`.github/**` is protected). Adding `workflow_ref` to the project repo's subject template (3059) would pin the caller too; take its value from the first real run.
- The other three orgs' callers, and one `org.json` per org, when each has a project.

Planning PR: https://github.com/boroonmahanta/overnight-ai-factory/pull/61, opened at Boroon's word on 24 November 2026, for him to merge.

Next steps:
1. Done: Boroon merged gate PR 28 and planning PR 61; 2531 is Done.
2. 3059 makes `ai-factory-nwt`; then 2521 resolves the caller's ID and applies the rulesets in Evaluate mode.

## Session 46, 2026-11-24, branch `claude/session-46-2541-factory-test`

ADO 2541: bootstrap `factory-test` with its Test identity and test user. On the laptop (desktop app), track B (the tenant), on its Tue 24 Nov date in Session 37's schedule. Planning branch in its own worktree (`.claude/worktrees/session-46-2541`, from `main` at `8249d1e`), because Session 45 (2537) works in the same folder. Session renamed "40. Stage 1 - Add - factory-test, test identity and test user", at Boroon's word, after "39. Stage 1 - Add - Gate token Apps".

Done (by CLI as Boroon, each create at his word, each read back; record `docs/plans/factory-test/README.md`, IDs in ADO 2541):
- **`factory-test`**: `https://factory-test.crm6.dynamics.com/`, Sandbox, Australia (`australiaeast`), AUD, no security group. Managed Environment on, solution checker **Block**. Dataverse auditing on for the organisation and the Workflows table.
- **`getai-nwt-test`**: Entra app and service principal, single tenant, no secret, no certificate, no API permission, no federated credential yet. Application user in `factory-test` with System Administrator. `getai-fl1-exec` has no user there.
- ADO 2541: **Building**, body rewritten with the result, the IDs and what waits.

Decisions (Boroon, 24 November 2026, asked in this session):
- The Northwind pilot's project code is **`nwt`**: `getai-nwt-test`, `factory-test-nwt@getai.com.au`, `projects/nwt/` in `factory-gates`.
- Claude makes what Boroon's roles allow, by pac and az signed in as him, asking before each create.
- The factory's Key Vault goes in the subscription `AzureCSP_GetAI_CloudandDataPlatforms`.
- The test user and its certificate sign-in are asked of the identity admins (a draft message in the README).

Found (README, Findings):
1. Boroon's account has Power Platform Administrator and Cloud Application Administrator in Entra, and **only Reader** on the CSP subscription. So it cannot make the test user, give its licence, set up certificate sign-in, read the authentication methods or Conditional Access policies, or make the Key Vault.
2. The Connection reference table's auditing cannot be turned on (`CanBeChanged` false); plan 5.3 asks for it.
3. Microsoft's Build Tools page now asks only for the application user with System Administrator, not the API permissions plan 5.3 cites. None added; add PowerApps-Advisor `Analysis.All` only if the checker fails as the Test identity.
4. Right after the change, one admin API read still said `Basic`; with `$expand=properties.governanceConfiguration` it reads `Standard` and `block`. The preflight should read it that way.
5. The gate's Playwright step passes `KEYVAULT_NAME`, but Microsoft's toolkit reads `MS_AUTH_EMAIL`, `AZURE_KEYVAULT_URL`, `AZURE_CERTIFICATE_NAME` and `AZURE_TENANT_ID`. For 2546 and 2447.
6. No ADO story made the Northwind project repo, the Key Vault or the evidence Blob (now 3059 and 3060, below).
7. 19 spare Power Apps Premium licences.
8. **Not imported: Northwind.** An unmanaged import into Test would sit under the gate's managed imports as an unmanaged layer, so Northwind reaches Test through the gate (2459 or 2539). DG9's step 1 ("if 2541 has not") needs Boroon's word.

Files changed: `docs/plans/factory-test/README.md` (new), `docs/progress.md`, `CLAUDE.md` (a row for the new folder), `docs/plans/schedule.md` (2541's status, 3059 and 3060 under "Not dated yet", a Changes line; added after pull request 57, the dashboard sync, brought Session 37's redraft to `main` and was merged into this branch). No date moves.

Time and tokens (in 2541's body; session `93361b73`, measured before the last commit, `--root` the main folder's project transcripts): active time 0 h 23 min (gaps over 10 minutes not counted), from 24 Nov 11:01 to 24 Nov 12:53 (UTC+11). Tokens: 52,247 output; 13,712,079 processed in all, of which 12,927,829 were cache reads. From 1 local transcript.

Open items:
- **Boroon: send the admins' message** (README, "Draft message to the admins"; their names to go in ADO 2541). Two asks: the Entra identity admins (the test user, its licence, a group, the test CA in the trust store, certificate sign-in for that group only, binding rules for that CA, and whether Conditional Access asks it for MFA); the CSP subscription's owner (a resource group `rg-getai-factory-aue` in Australia East, with Boroon as Owner on it).
- **2447 (spike 0.11, Thu 26 Nov) needs the test user and the vault,** so it slips if the admins are not done by then. Dates move only at Boroon's word.
- **Then, back here:** the vault and the certificate by CLI (README, step 2), the test user's `certificateUserIds` value to the admins, Basic User in `factory-test`, and the CA key decision (destroy, or keep in a separate vault).
- **The federated credentials**: the Northwind project repo's, once a story makes that repo; triage's at Stage 2 or later; a scratch one if 2459 runs from a scratch repo.
- **Possible plan edits** (Boroon to decide, none made): 5.3's audit sentence (Connection reference cannot be audited here) and its "App permissions" for the Test identity (Microsoft's page no longer asks for them).
- **Done: two new stories, at Boroon's word** ("Yes, add both", 24 November 2026), both Proposed and not dated (dates at his word): **ADO 3059** "Northwind project repo for the Stage 1 exit test" (under Feature 2536; after 2541, before 2539) and **ADO 3060** "Azure resources for the gate: Key Vault and evidence storage" (under Feature 2540; before 2447 and 2539). 3060 also asks who writes evidence to Blob: plan 5.1 names an evidence-writer managed identity, but the gate uploads as the Test identity (README finding 8).
- Feature 2540 is still "Not Started" in ADO; it could move to In Progress at Boroon's word.

Planning PR: https://github.com/boroonmahanta/overnight-ai-factory/pull/58, opened at Boroon's word on 24 November 2026, **merged by Boroon the same day** (`1d58bf8`). `main` (pull request 57) was merged into the branch first; the only clash was the top of this log.

Later in the session (branch `claude/session-46-3059-nwt-source`, from `main` after pull request 58, in the same worktree):
- **3059's open items settled by Boroon** (24 November 2026): the repo is **`ai-factory-nwt`**, and the solution comes from Microsoft's page "Install Northwind Traders database and apps" (https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/northwind-install). Then the org: **`AI-Business-Solutions`** (Boroon, the same day, added to pull request 59), so the repo is `AI-Business-Solutions/ai-factory-nwt`. Its first gate run is also the gate's first across orgs (spike 0.2 tested within one org only), so 2531, the callers build, may be needed first; noted in 3059 and the README.
- The page's file is `NorthwindTraders_final.zip` on `download.microsoft.com`, 666,816 bytes, last modified 29 January 2025 (headers only; not downloaded, which needs Boroon's word). It holds the tables, choices and business processes, the Northwind Orders canvas and model-driven apps, a Sample Data canvas app that loads the rows after a consent prompt, and tutorial "Begin Part" canvas apps.
- ADO 3059's body now carries the name, the file and two things to watch: the gate's manifest check fails closed on `CanvasApps/`, so a reviewed gate PR must add the kind from the real export (or the canvas apps stay out of the repo's solution) before 2539; and loading sample data is a day step for a person, or the locked scenarios seed their own rows. A fork of this session had already added a comment to 3059 saying the same; no branch of its own.
- README: section 3 names the repo and adds `EVIDENCE_ACCOUNT`; a new section 4, "The Northwind solution".
- Planning PR: https://github.com/boroonmahanta/overnight-ai-factory/pull/59, opened at Boroon's word on 24 November 2026, for him to merge.

Next steps:
1. Boroon sends the admins' message. Done: pull request 58 merged.
2. Wed 25 Nov: 2459 (spike 0.10) in `factory-test`, with `getai-nwt-test`.
3. When the admins are done: finish 2541 (vault, certificate, role), then 2447.

## Session 45, 2026-11-24, branch `claude/session-45-2537-token-apps`

ADO 2537: the gate's three token Apps, on its date. On the laptop (desktop app), session renamed "39. Stage 1 - Add - Gate token Apps". The planning branch is in its own worktree (`.claude/worktrees/session-45-2537`, from `main` at `8249d1e`, later merged up to `2380313`). The gate branch is in a worktree of the gate clone inside it, `factory-gates/`. The shared gate clone was not switched.

Read for it: Sessions 43 and 44's entries; in the gate repo `lcp-gate.yml`'s token steps and README sections "The team reader token" and "Moving to GHE.com"; GitHub's docs on registering and installing Apps, private keys, organisation secrets and ruleset workflows (Enterprise Cloud, read 24 November 2026).

Decisions (Boroon, 24 November 2026, all as recommended):
- **One team reader App per project org**, owned by that org, not one enterprise-owned App. A leaked key shows only that org's members. So whether GHE.com has enterprise-owned Apps was not checked.
- **Make `GetAI-IP/factory-holdout` now, empty**, so the holdout reader can be installed and tested.
- **IDs and keys for selected repos only**: org variables and secrets in `AI-Business-Solutions` with access "selected repositories" (none yet), and the gate reader's pair also on `factory-gates`, so the gate's own pull requests test the token.
- **`client-id` with the variables renamed**, in the gate and in plan Appendix A.
- Boroon named the Apps with an `ai-` prefix (`ai-factory-...`), like the org's teams.

Done:
- **`GetAI-IP/factory-holdout`** (by Claude, at Boroon's word): private, a README as its only commit, ruleset `main-protection` copied from `factory-gates`'s `release-protection` (pull requests only, 0 approvals until a second approver exists, no force push, no deletion, no bypass). Its pull request 1 corrects the App's name in the README: https://getai.ghe.com/GetAI-IP/factory-holdout/pull/1, merged by Boroon on 24 November 2026.
- **The runbook**, `docs/plans/token-apps/README.md`: the three Apps, the portal fields, the key commands Boroon runs himself, rotation, what a leaked key exposes, and what was checked.
- **The Apps** (made by Boroon in the portal, with a side session): `ai-factory-gate-reader` and `ai-factory-holdout-reader` (owner `GetAI-IP`, Contents read, one repo each), `ai-factory-team-reader-abs` (owner `AI-Business-Solutions`, organisation Members read). Checked by API: each installation has exactly its permission and no events. Boroon stored the four keys; Claude never handled them. Claude set the four client ID variables. The org entries have access "selected repositories", none selected.
- **Gate PR 27** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/27, branch `gate-reader-client-id`, on `release` at `7663cc9`): `client-id` in the five gate reader steps and the holdout step; a test that pins every token step's inputs and jobs (643 tests, 4 skipped by design; the test failed on all 12 deliberate breaks); README section "The token Apps (ADO 2537)", with what the run showed. No hashed file changed, so `scripts.sha256` is unchanged. `self-test` green. **Merged by Boroon on 24 November 2026** (06:17 UTC): `release` is at `1c22a4a`, with the same tree as the tested `49c1456`.
- **The first real token** (`lcp-gate` run 40782026 on gate PR 27): `map` and `locks` minted the gate reader token by `client-id`, checked out `release`, passed the hash check, and revoked the token at the end. No `app-id` warning. `lane_map.py` mapped the branch to lane `none`, and the run stopped at `build`: "no solution source to pack: pr/src is missing or empty". That is where a gate pull request should stop. Until today every gate pull request stopped at `map`'s token step.
- **Plan Appendix A**, at Boroon's word: the six token steps on `client-id` with the renamed variables, and a sentence in "The gate reader keys are secrets". The YAML still parses, with all six jobs.
- ADO 2537 **Done** (24 November 2026, at Boroon's word, after both merges), with the IDs, the choices, the check and the time line in its body, and a comment recording the merges. Schedule: 2537 done on its date.

Time and tokens (in 2537's body; session `cf66f678`, measured before the last commit; run with `--root` set to `~/.claude/projects/-Users-Local-VS-Code-10-overnight-ai-factory` and `--session cf66f678`). Active time 0 h 31 min (gaps over 10 minutes not counted), from 24 Nov 11:01 to 24 Nov 17:07 (UTC+11). Tokens: 75,763 output; 18,510,060 processed in all, of which 17,706,941 were cache reads. From 1 local transcript. The side session that helped make the Apps is not counted.

Files changed:
- Here: `docs/plans/token-apps/README.md` (new), `docs/sources/plan-v3.1.md` (Appendix A), `docs/plans/schedule.md`, `docs/progress.md`, `CLAUDE.md` (the `factory-gates` row and a map row).
- In `GetAI-IP/factory-gates` (gate PR 27): `.github/workflows/lcp-gate.yml`, `tests/test_workflow.py`, `README.md`.
- In `GetAI-IP/factory-holdout`: `README.md` (first commit; pull request 1).

Open items:
- **Done: gate PR 27 and holdout PR 1 merged by Boroon on 24 November 2026.** Checked on `release` (`1c22a4a`): 643 tests OK (4 skipped by design); `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean; 7 scripts left on `pending-scripts.txt`. The gate worktree and its local branch are removed; the remote branch was deleted on merge. 2537 is Done.
- **Before 2539:** add the Northwind project repo to the six `AI-Business-Solutions` variables and secrets (`PUT .../actions/secrets/<NAME>/repositories/<repo-id>`, and the same for variables). The holdout and team reader tokens, and a token minted from another org for `GetAI-IP`'s installation, are first tried there.
- **Plan edit for Boroon** (none made): Appendix A's `danger` job still lacks the team reader token step (Session 44's open item), and a 14.4 row could record today's choices (one team reader per org, `factory-holdout` made early, selected repos only).
- `GetAI-IP`'s base permission is read, so every `GetAI-IP` member can read `factory-holdout` once it holds tests (Stage 4). Agents are not members. Revisit before the held-out set is written.
- Seen, not touched: another App, `get-ai-project-setup`, is installed on `GetAI-IP` with wide write permissions (administration, contents, repository creation, organisation administration). It is not the factory's.
- Rotate the three keys quarterly; the first by about 24 February 2027.

Planning PR: https://github.com/boroonmahanta/overnight-ai-factory/pull/60, opened at Boroon's word on 24 November 2026, for him to merge. It merges `main` up to `cb8c15e` (Session 46): both log entries and map rows kept, and this session's schedule change line moved into the Changes list, where it belongs.

Next steps:
1. Done: Boroon merged gate PR 27 and holdout PR 1; 2537 is Done.
2. Boroon merges planning PR 60.
3. Wed 25 Nov, as scheduled: 2451 (spike 0.6), then 2531 on Laptop C.

## Dashboard sync, 2026-11-24, branch `claude/schedule-sync-2026-11-24`

Done:
- Reran `tools/progress_snapshot.py` and synced the "Factory build progress" dashboard three times (143 stories, 16 of 40 scheduled done, 71 sessions). Old snapshot files kept.
- ADO: 2538's Finish Date moved from Thu 26 to Tue 24 Nov, the day it was done, at Boroon's word. A one-day shift of 2537, 2541, 3019, 2546 and 2459 was made on a misread clock and undone within minutes; their dates are as Session 37 set them.
- `docs/plans/schedule.md` now carries Session 37's redraft (its branch `claude/session-37-stage-1-this-week` is not merged, and is behind `main`), merged with Sessions 36 and 39's rows: 2538 Done Tue 24 Nov, 3026 kept, 3027 added (Wed 25 to Thu 26 Nov, Laptop A), and the "This week" table's Laptop A column updated.
Decisions:
- Boroon, 24 November 2026: dashboard syncs need no pull request. This branch is pushed, with no pull request.
Files changed: `docs/plans/schedule.md`, `docs/progress.md`.
Open items:
- When Session 37's branch merges, take this branch's `schedule.md`: it holds all of Session 37's rows plus the later ones.
Next steps:
- Today (Tue 24 Nov): 2537, 2541, 3019 and the 2546 draft, as in the schedule.

## Session 44, 2026-11-24, branch `claude/focused-pare-44ad71`

Gate README finding 19 settled in code: **gate PR 26** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/26, branch `gate-merge-policy-token`, commit `0294a7c`, on `release` at `0db69f6` after gate PR 25). `self-test` is green on Python 3.11, 642 tests OK (run 40659146). `lcp-gate` is red at `map lane`, as on every gate PR (run 40659141). **Merged by Boroon on 24 November 2026** (10:46 UTC+11): `release` is at `7663cc9`, with the same tree as the tested `0294a7c`.
- Where it ran: on the laptop (desktop app), as a side session started by Session 43's session. The planning branch is in its own worktree, from `main` and brought up to `ea618a5` (Session 43's merge). The gate branch is in a worktree of the gate clone inside it, `factory-gates/`. The shared gate clone was not switched.

Read for it: Session 43's entry; in the gate repo `lcp/merge_policy.py`, `danger` in `lcp-gate.yml`, `rulesets/org.json`, the tests for both, and README findings 19 and 20.

**What GitHub's docs say** (Enterprise Cloud docs, read 24 November 2026; no live check needed):
- The job token's permissions "are limited to the repository that contains your workflow". None of its `permissions:` keys is at organisation level.
- Both `GET /orgs/{org}/teams/{team}` and `.../memberships/{user}` need the organisation permission Members (read). User and App installation tokens can hold it.
- A token that cannot see a team can get a 404, which GitHub also uses for "not a member". So the policy as written would have shown every approver as outside the team, with no hint at the token.
- The pinned `create-github-app-token` (v3.4.0) takes `client-id`, `owner` and `permission-members: read`. It errors when the App lacks a permission it asks for, and revokes the token in its post step.

**Decision (Boroon, 24 November 2026): a dedicated read-only App,** "New team-reader App", not more permissions on the gate reader App.

Done (gate PR 26):
- **`lcp-gate.yml`, `danger`:** a token step just before the policy, after both review sessions have ended, so no agent runs while the token exists.
  - Its inputs: `client-id: vars.TEAM_READER_CLIENT_ID`, `private-key: secrets.TEAM_READER_KEY`, `owner: github.repository_owner`, `permission-members: read`.
  - Only the policy step reads the token, as `TEAM_READER_TOKEN`. `GH_TOKEN` stays the job token, for the PR and its reviews.
- **`lcp/merge_policy.py`:** each token is used only for its own calls. The team is read first. If that fails, the answer names another team, or a membership read fails with anything but 404, the policy says "the team reader token cannot read @org/team ..., so no approval can count", and names finding 19. A missing team token on the human path is exit 2. The auto-merge path needs neither token.
- **Tests:** 6 new, 642 in all (4 skipped by design). The fake GitHub shows the team only to the team reader token and the PR only to the job token, and every policy test fails if either token reaches the other's calls or shows in any output. Proved by breaking a copy 18 ways; all 18 failed.
- **README:** finding 19 settled in code; a new section "The team reader token (finding 19)" with the docs, the App to make, the workflow, across orgs and the tests; the file table, counts and next slice 6.
- `scripts.sha256` made last. `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` are clean.

**Across orgs (the callers' check (d)), half settled by the docs:**
- A private App "can only be installed on the account that owns the app". The gate reader and holdout reader read only `GetAI-IP` repos, so they need no install anywhere else, only their ID and key in each project org.
- The team reader reads the project org's own teams, so it must be installed on each project org. That means one App per org, owned by that org, or one App owned by the `GetAI` enterprise, which "can only be installed on your enterprise or organizations within your enterprise". The docs don't say whether GHE.com with data residency has enterprise-owned Apps.

ADO: 2538 stays **Done**. Its body gains this session's result and time line, and a comment records the merge. 2537's body gains the third App.

Time and tokens (in 2538's body; session `1980209e`, measured before the last commit; from a worktree, with `--root` set to this worktree's own project folder and `--session`). Active time 0 h 18 min (gaps over 10 minutes not counted), from 24 Nov 10:08 to 24 Nov 10:39 (UTC+11). Tokens: 88,492 output; 17,440,022 processed in all, of which 16,933,544 were cache reads. From 1 local transcript.

Files changed:
- Here: `docs/progress.md`.
- In `GetAI-IP/factory-gates` (gate PR 26): `.github/workflows/lcp-gate.yml`, `lcp/merge_policy.py`, `tests/test_merge_policy.py`, `tests/test_workflow.py`, `README.md`, `scripts.sha256`.

Open items:
- **Done: gate PR 26 merged by Boroon on 24 November 2026.** `release` is at `7663cc9`, with the same tree as the tested `0294a7c` (`2dded0e`); the remote branch was deleted on merge. Checked on `release`: 642 tests OK (4 skipped by design); `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` are clean; 7 scripts left on `pending-scripts.txt`. The gate worktree and its local branch are removed.
- **2537 (Tue 1 Dec) now makes three Apps.** The third is `factory-team-reader`: organisation Members read only, installed on `AI-Business-Solutions`, with the org variable `TEAM_READER_CLIENT_ID` and the secret `TEAM_READER_KEY`. First check in the enterprise settings whether the enterprise can own Apps. Until it exists, `danger` fails at the token step, which is the same answer as before: no human merge passes.
- **Plan edit for Boroon** (none made): Appendix A's `danger` job lacks the team reader token step and `TEAM_READER_TOKEN`. Appendix A's job table (the `danger` row) and its note "The gate reader keys are secrets" could name the third App.
- Not tested: the App and the token step on `getai.ghe.com`; what GitHub answers there to the job token on a team endpoint (403 or 404; both are handled); whether an org installation can select no repositories.
- `CLAUDE.md`'s `factory-gates` row is still several sessions behind (not edited). When it is: `release` is at `7663cc9`, with 642 tests, 7 pending scripts and the team reader token.

Planning PR: https://github.com/boroonmahanta/overnight-ai-factory/pull/56, opened at Boroon's word on 24 November 2026, for him to merge.

Next steps:
1. Done: Boroon merged gate PR 26.
2. Boroon merges planning PR 56.
3. 2537: make the three Apps, then the first real `lcp-gate` run.

## Session 43, 2026-11-24, branch `claude/xenodochial-carson-eb7fd6`

ADO 2538, slice B2: `merge_danger_combine.py` and `merge_policy.py`, the last two Merge Danger scripts, as **gate PR 25** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/25, branch `merge-danger-combine`, commit `b0251f1`, on `release` at `3a4db23` after slice C's gate PR 24). `self-test` is green on Python 3.11 (run 40647126). `lcp-gate` is red at `map lane`, as on every gate PR. Open, for Boroon to merge.
- Where it ran: on the laptop (desktop app). The planning branch is in its own worktree (`.claude/worktrees/xenodochial-carson-eb7fd6`, from `main`, brought up to `0916057` with Session 42's merge). The gate branch is in a worktree of the gate clone inside it, `factory-gates/`. The shared gate clone was not switched.
- Started by Session 41's session as a side session. At Boroon's word it was moved to the top level and renamed "37. Stage 1 - Build - Merge Danger combine and policy", after "36. Stage 1 - Build - Checker, verdicts and spec check" (Session 42).
- This record is **pull request 55** (https://github.com/boroonmahanta/overnight-ai-factory/pull/55), branch `claude/xenodochial-carson-eb7fd6`, into `main`, opened at Boroon's word on 24 November 2026. Boroon merges.

Read for it:
- Sessions 41 and 42's entries.
- Plan 5.10 and Appendix B (B.4 to B.6).
- `lcp-gate.yml`'s `danger` job.
- The gate README's floor and slice C sections.
- `merge_danger_floor.py`, `simple_yaml.py`, `rulesets/org.json`, `apply_rulesets.py` and its fake GitHub.
- Slice C's `parse_verdict.py` and its fixture.

Decision (Boroon, 24 November 2026): **one real review run on the laptop under his Copilot sign-in** ("Yes, run it"), before any code:
- Copilot CLI 1.0.113, on a made-up two-commit diff in the session scratchpad, with no client data.
- The danger step's flags apart from `--agent`, with a 50-credit cap.
- 95 events, exit 0, one premium request.
- Without autopilot there is no `task_complete`. The answer is the content of the last `assistant.message`, with `phase: final_answer`. The tool-calling message is `phase: commentary` and empty. A `result` event follows, with `exitCode` and `usage.codeChanges`.
- A cut-down copy is the fixture `tests/fixtures/review/copilot-1.0.113-standards.jsonl`.

Done (gate PR 25):
- **`lcp/merge_danger_combine.py`** (5.10, B.4). The final score is the highest of the full floor and each review's `raise_to`.
  - A review is **no review** when its log is missing, the session did not finish, it exited non-zero, or it gave no answer.
  - It is **invalid** when the answer is not one B.4 JSON object (bare, or in one ```json fence), names the other axis, misses a field, raises without a written reason, ends on a commentary message, or the session changed files.
  - Neither lowers anything: an invalid answer's readable raise still counts. Both make `reviews_complete` false, so the policy never auto-merges.
  - It writes `danger.json`, then posts a neutral `merge-danger` check run on the head commit. The check run was tested against a fake GitHub only.
- **`lcp/merge_policy.py`** (5.10, B.5). Anything but a PASS verdict is not mergeable, whoever approves.
  - It never auto-merges when any of these hold: anything `unchecked`; the base is `main` or anything but `integration`; a protected path; a floor of 4 or more; a `never` row; a review missing or suspecting drift; the switch off.
  - Otherwise auto-merge needs one class in `trust.yml`, signed off at L2 or above, that holds every row that fired, with the score within the rung's limit.
  - Without auto-merge, the PR needs an approving review on the head commit from an active member of the team that `org.json`'s new `merge_reviewers_team` names, with no team member's latest review requesting changes.
  - In a merge group, the PR number comes from the queue branch.
- **`lcp-gate.yml`, `danger`:**
  - the review wait is `wait "$pid" || true`, as slice C's finding 17;
  - the combine gets `--head-sha`;
  - the policy gets `--verdict`, `--org`, `--pr`, `--head-sha` and `--merge-group-head-ref`, and its `BASE_REF` falls back to the merge group's base.
- `rulesets/org.json` gains `merge_reviewers_team`. `make_rulesets.py` and `apply_rulesets.py` ignore it.
- 73 new tests, 636 in all (4 skipped by design), passing.
  - `test_merge_danger_combine.py` has 37 and `test_merge_policy.py` 35.
  - `test_workflow.py` gains 1, and two more scripts in its flags test.
  - One test makes `danger.json` and `verdict.json` with the real combine and `parse_verdict.py` on their real fixtures, then runs the policy on them.
- Proved by breaking a copy 60 ways.
  - Two survived the first run. One was a typo in the break. The other was a real gap: a trust file that is a link to nothing was read as "no trust file". It still blocked auto-merge, but with the wrong reason. A test was added.
- `pending-scripts.txt` is down to 7, none of them 2538's. `scripts.sha256` was made last. `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` are clean.
- README: the file table, the counts, a section "The combine and the merge policy (ADO 2538, slice B2)" with the choices made, and findings 18 to 20.

Found (gate README):
- **18. The review step names no `--model`**, so Copilot CLI's `auto` picked MAI Code 2 Flash ("the best choice out of the models available in your plan"). It raised a one-column additive change from 2 to 7 for a missing column description. Pin `--model` in both Copilot steps once plan 9.3's choice for review is made (spike 0.6), and calibrate the review prompts against real raises.
- **19. The job token probably cannot read team membership** (untested). The policy counts only an active member's approval, and fails closed with "the token must be able to read the team's members". Before the first PR that needs a human merge goes through the gate (the Stage 1 exit test), give `danger` a token with organisation Members read, or confirm `github.token` can read it on `getai.ghe.com`.
- **20. `danger`'s own evidence is never kept.** `danger.json`, the review logs and the decision live only in the job's workspace, against rule 16. The check run keeps the score and its parts. Not changed.

Made by this session without asking (gate README, slice B2 section; say if any is wrong):
- A readable raise counts even from an invalid answer.
- Every B.4 field is required, and extra fields are ignored.
- A review's drift suspicion blocks auto-merge, not a human merge. Its unknowns put an auto-merged PR in the sample.
- The check run is always `neutral`.
- Where several classes hold the rows, the strictest wins. L2 and L3 classes need `signed_off_by`.
- A broken trust file blocks auto-merge, not a human merge. No trust file means every class is at L1.
- A PR in another org than `org.json`'s cannot pass the human path.
- Not done: B.5's second reviewer at 8 and above on client work (nothing in the inputs says which work is client work), and 5.10's comment beside the check run.

ADO: 2538 is **Done** (24 November 2026, after gate PR 25 merged). Its body holds this session's result and the time line; comments record the plan edits and the merge.

Time and tokens (in 2538's body; session `15db2b29`, measured before the last commit; from a worktree, run `tools/session_usage.py` with `--root` set to this worktree's own project folder and `--session`). Active time 0 h 43 min (gaps over 10 minutes not counted), from 24 Nov 00:35 to 24 Nov 09:56 (UTC+11). Tokens: 132,191 output; 23,208,417 processed in all, of which 22,029,450 were cache reads. From 1 local transcript.

Files changed:
- Here: `docs/progress.md`, `docs/sources/plan-v3.1.md` (Appendix A, a 14.4 row), `CLAUDE.md` (the plan row and the line map).
- In `GetAI-IP/factory-gates` (gate PR 25):
  - `lcp/merge_danger_combine.py`, `lcp/merge_policy.py`, `tests/test_merge_danger_combine.py`, `tests/test_merge_policy.py`, `tests/fixtures/review/` (new);
  - `.github/workflows/lcp-gate.yml`, `rulesets/org.json`, `tests/test_workflow.py`;
  - `README.md`, `pending-scripts.txt`, `scripts.sha256`.

Open items:
- **Done: gate PR 25 merged by Boroon on 24 November 2026.** `release` is at `0db69f6`, with the same tree as the tested `b0251f1`; the remote branch was deleted on merge. Checked on `release`: 636 tests OK (4 skipped by design); `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` are clean; 7 scripts left on `pending-scripts.txt`, none of them 2538's. Slice B2 is done, so **2538 is Done** in ADO (all of A, B and C merged, Boroon's rule of 23 November). The gate worktree and its local branch are removed.
- **`docs/plans/schedule.md` is not edited,** because Session 37's unmerged branch rewrites the same rows (2538 becomes Tue 24 to Thu 26 Nov there). When it merges, 2538's row should say: **Done Tue 24 Nov** (Sessions 38 and 40 to 43; gate PRs 21 to 25). Sessions 34 and 37's branches also change `CLAUDE.md`'s plan row and line map, which this session changed too, so expect a conflict there when they merge.
- **Done: plan Appendix A edited at Boroon's word** ("Yes, edit the plan", 24 November 2026), with a 14.4 row:
  - `verify-in-test`'s verifier step waits with `|| true`, and `parse_verdict.py` gets `--plan` (slice C's finding 17);
  - `danger`'s review step waits with `|| true`, the combine gets `--head-sha`, and the policy step gets the gate's flags, `BASE_REF` and comment (B2).
  - The edited YAML parses with PyYAML. `CLAUDE.md`'s plan row and line map are updated.
- **Done: slice C's plan edits too, at Boroon's word** ("Yes, edit slice C's lines too", 24 November 2026):
  - Appendix A: the spec check step in `locks`; the checker step's flags and comment; the SARIF upload's `checkout_path`; the project settings step, the `if:` on the Copilot Studio and held-out steps, and `verdict_gate.py --settings`.
  - 5.7: the `locks` and `verify-in-test` rows of the job table, and the trusted-script list.
  - A 14.4 row for slice C's decisions: `run_workflow.py` waits for DG7 as ADO 3027, the spec check moved in ahead of DG8, and the optional suites by `gate.json`.
  - Compared step by step with the gate (pins, org names and comments ignored): `locks`, `verify-in-test` and `danger` now match. One difference was left: Appendix A still installed Copilot CLI with `npm install --global`.
- **Done: Appendix A's Copilot CLI install, at Boroon's word** ("Yes, edit it", 24 November 2026). `verify-in-test` and a new `danger` step install it from the gate repo's lockfile with `npm ci --ignore-scripts`, as the gate does since ADO 2509 (gate PR 16; plan 5.2 and spike 0.14's 14.4 row already said so). Compared again, all six jobs match `factory-gates` step by step apart from comments, pins and the `setup-node` cache flag. `CLAUDE.md`'s Appendix A row says so.
- **Before the Stage 1 exit test (2539):** finding 19, a token that can read team membership in `danger`. Without one, no human approval counts and no PR can pass `danger`.
- **For spike 0.6 and plan 9.3:** finding 18, the review model.
- `CLAUDE.md`'s `factory-gates` row is not edited (it is several sessions behind; its plan row and line map are). When it is: `release` is at `0db69f6`, with 636 tests and 7 pending scripts, and 2538's slices A, B and C are all merged (gate PRs 21 to 25).
- The scratch review repo and its raw log stay in the session scratchpad. Nothing was kept outside it.

Next steps:
1. Done: Boroon merged gate PR 25, and 2538 is Done.
2. Wed 25 Nov: spike 0.10 (2459), "export both".
3. Finding 19 before the exit test on Fri 27 Nov.

## Session 42, 2026-11-23 to 24, branch `claude/session-42-2538-c`

ADO 2538, slice C: the scripts for `verify-in-test`'s results and the spec job. On the laptop (desktop app), three days before its Thu 26 Nov date. Planning branch in its own worktree (`.claude/worktrees/session-42-2538-c`, from `main` at `3bce4e9`); gate branch `verify-in-test` in a worktree of the gate clone inside it, first off `release` at `973a421`, then rebased onto `70ce7f4` once Boroon merged slice B1 (gate PR 23) during the session. Session renamed "36. Stage 1 - Build - Checker, verdicts and spec check", at Boroon's word, after "35. Stage 1 - Build - Merge Danger rules" (Session 41). Session 41's entry came in with pull request 53, merged into this branch before its pull request; Sessions 38 and 40's are still on their own branches, so when they merge the order is 42, 41, 40, 39, 38.

Decisions (Boroon, 23 November 2026, each my recommendation):
- **`run_workflow.py` waits for DG7**, which writes the scenario format (`scenario.schema.json`, Tue 24 to Wed 25 Nov under the plan to finish Stage 1 this week). It moves out of 2538 to its own story, **ADO 3027**, Stage 1, **Ready to build, Wed 25 to Thu 26 Nov** (Boroon, 24 November 2026: planned, not proposed), after 2538 and DG7 and before DG9 and the exit test, both Fri 27 Nov. Its output (`scenarios.json`) is already fixed by `verdict_gate.py`.
- **`spec/check_spec.py` moves into `factory-gates` now**, byte for byte with its 98 tests and fixtures, ahead of the DG8 move, so the spec job can be tested end to end. `staging/factory-gates/` is deleted here; DG8 moves only `playwright/` (DG7). Until DG8 nothing checks that the extension's copy in `staging/factory-manifestos/` matches the gate's: change both together (staging README and DG8's step 3 say so).
- **The solution checker run twice from the laptop**, under his existing `pac` sign-in (an internal dev environment's profile), Australia geo, nothing saved to the environment: once on the gate's `FactorySpike` test zip (no results), once on a scratch copy with one JavaScript web resource holding known bad calls. Both reports hold only public documentation links; both are now gate fixtures. Scratch copies stayed in the session scratchpad.

Done (gate branch `verify-in-test`, commit `bdf1554`, pushed to GHE; **no gate PR opened**):
- **`lcp/checker_gate.py`**: reads `pac solution check`'s report, fails on High or Critical, and on Accessibility from Medium (B.3; 5.9), on an analysis that did not run, an unknown severity, or anything but one report with one run. Writes the SARIF with artifact paths as repo paths (`src/...`) and `checker-summary.json` with counts; Medium findings floor Merge Danger at 3 through slice B1's `merge_danger_floor.py`, which reads `counts.Medium` (a new test runs the floor on the real summary). Never prints a message or snippet.
- **`lcp/parse_verdict.py`**: each verifier session's final answer from its Copilot CLI log; strictest wins, PASS, NEEDS_WORK, RESTART, NO_VERDICT. NO_VERDICT for a broken answer, a finding without evidence (B.3), a PASS with findings, a session that did not finish, exited non-zero or stopped early, or a planned focus with no log. Exits 0; it never fails the job.
- **`lcp/verdict_gate.py`**: the job's last step. Requires `checker-summary.json`, `scenarios.json`, `conversations.json`, `holdout-summary.json` and `verdict.json`, all `schema_version` 1, clean and PASS. Defines the suite shape for its three unwritten writers. Prints counts and failed IDs only (rule 4).
- **`lcp/check_specs.py`**, a new step in `locks` (not a new job, so the six jobs and the pinned `lcp-gate` check stay): the trusted spec check on every spec folder the PR changes, and the vendored copy's SHA-256 on every PR that holds `.specify/`.
- `lcp-gate.yml`: the checker step's flags, `checkout_path: pr` on the SARIF upload, `--plan` on `parse_verdict.py`, the verifier wait with `|| true`, the spec step. `pending-scripts.txt` down to 9. README: the file table, a slice C section with the choices made, and findings 15 to 17.
- **198 new tests, 553 in all, 4 skipped by design (the spec check's class that compares copies, not beside it here), passing**; `manifest.py verify`, the hash check and `make_rulesets.py check` clean; the new scripts also pass on Python 3.9. Proved by breaking a copy 30 ways; one survived the first run (rename detection hid a checklist moved out of its spec), so a test was added.
- Here: `staging/factory-gates/` deleted; `staging/README.md`, DG8's step 3 in `docs/plans/stage-1-day-gate-plan.md` and `CLAUDE.md`'s staging row say where the spec check went.
- Sent slice B's running session the shapes of `checker-summary.json`, `verdict.json` and the suite files; its B1 already read `counts.Medium` as agreed.

Found (gate README findings 15 to 17):
- **15. `pac solution check` exits 0 whatever it finds** (two Critical results, exit 0). Severity is each result's `properties.severity`; only Critical results carried SARIF's `level: error`. Accessibility is a rule category (11 rules, all Medium).
- **16. In autopilot, a verifier's answer is the `session.task_complete` summary;** the message that calls `task_complete` is empty (real Copilot CLI 1.0.113 log from spike 0.14 part 4, found in an old scratchpad and cut down as a fixture). A parser of the last message would give every PR no verdict.
- **17. The plan's verifier step could end before the verdict is written:** under `set -euo pipefail`, `wait "$pid"` on a failed session ends the step. Fixed in the gate with `|| true`. `danger`'s review step has the same line, for slice B2.

Choices made without asking (gate README, slice C section; say if any is wrong): NO_VERDICT is the strictest verdict; the first line must be exactly the word (`**PASS**` is NO_VERDICT); a verifier's evidence paths are not yet checked to exist (where `lcp-verify` saves them is stage 2's); every evidence file is required, and a case that is neither pass nor fail is listed as failed; only specs the PR changes are checked, and a spec change in a repo with no `.specify/` fails.

ADO: 2538 stays **Building**; its body holds this session's result and time. New story **3027** for `run_workflow.py` (parent 2536; after 2538; before 2546 and 2539), **Ready to build, Wed 25 to Thu 26 Nov** (dates corrected the same session, at Boroon's word, from an older schedule).

Time and tokens (in 2538's body; session `e5d1f0dc`, measured before the last commit; `--latest` finds no transcript from a worktree, so run with `--root` set to the main folder's project and `--session`): active time 1 h 02 min (gaps over 10 minutes not counted), from 23 Nov 22:48 to 24 Nov 00:11 (UTC+11). Tokens: 142,536 output; 40,340,535 processed in all, of which 39,793,937 were cache reads. From 1 local transcript.

Files changed: here, `staging/factory-gates/` (deleted), `staging/README.md`, `docs/plans/stage-1-day-gate-plan.md`, `CLAUDE.md`, `docs/progress.md`. In `GetAI-IP/factory-gates` (branch `verify-in-test`): `lcp/checker_gate.py`, `lcp/parse_verdict.py`, `lcp/verdict_gate.py`, `lcp/check_specs.py`, `spec/check_spec.py` (all new), five new test files and `test_check_spec.py`, `tests/fixtures/checker/`, `tests/fixtures/verifier/`, `tests/fixtures/specs/`, `.github/workflows/lcp-gate.yml`, `tests/test_workflow.py`, `tests/test_merge_danger_floor.py` (one test), `pending-scripts.txt`, `scripts.sha256`, `README.md`.

Open items:
- **Done: gate PR 24 (slice C) merged by Boroon on 24 November 2026.** `release` is at `3a4db23`, with the same tree as the tested `57c53ec`. Checked on `release`: 563 tests OK (4 skipped by design); `manifest.py verify`, the hash check and `make_rulesets.py check` clean; 9 scripts left on `pending-scripts.txt` (B2's two, `run_workflow.py` for 3027, the six left out). Slice C is done; 2538 waits only on B2. The gate worktree is removed. Recorded in a comment on ADO 2538. Before the merge: the gate PR was opened, at Boroon's word (24 November 2026): https://getai.ghe.com/GetAI-IP/factory-gates/pull/24, head `57c53ec` (`bdf1554` plus the side session's two commits, at Boroon's word: `68c9830`, README only, the new dates for `run_workflow.py`; `57c53ec`, the optional suites), on `release` at `70ce7f4`, mergeable; 563 tests and every check pass there (checked in this session). **`self-test` is green on it** (Python 3.11, run 40577911); `lcp-gate`'s `map lane` is red, as expected on this repo's own PRs (gate README, step 10). For Boroon to merge once `self-test` is green on Python 3.11; if `release` moves first, rebase and make the manifest again. Recorded in a comment on ADO 2538.
- **Plan edits for Boroon** (none made): Appendix A's checker step flags, the SARIF upload's `checkout_path`, `--plan` on `parse_verdict.py`, the verifier wait's `|| true` (finding 17), and the spec step in `locks`; 5.7's job table (`locks` now runs the spec check); a 14.4 row for the three decisions above.
- **Done: optional suites (Boroon, 24 November 2026, option 1, over empty results).** Each project declares `holdout` and `agents` in `projects/<project>/gate.json` in the gate repo; `lcp/project_settings.py` gates the held-out and Copilot Studio steps; `verdict_gate.py --settings` requires a suite the project has and notes a skipped one. Gate commit `57c53ec`, 563 tests. **For 2539:** add Northwind's `gate.json` (both false) by a reviewed gate PR.
- `danger`'s review step has the same `wait "$pid"` (finding 17): slice B2.

Pull request: https://github.com/boroonmahanta/overnight-ai-factory/pull/54, this branch into `main`, opened at Boroon's word on 24 November 2026, after `main` (pull request 53, Session 41) was merged in with the log conflict resolved. For Boroon to merge.

Next steps:
1. Done: gate PR 24 merged (24 November 2026).
2. B2 (`merge_danger_combine.py`, `merge_policy.py`), after one real Copilot review output.
3. Wed 25 Nov: spike 0.10 (2459), "export both".

## Session 41, 2026-11-23, branch `claude/session-41-2538-b-floors`

ADO 2538, slice B: Boroon's two decisions, then slice B1 as **gate PR 23** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/23, branch `merge-danger-floor`, commit `8dac7a0`; `self-test` green on Python 3.11, run 40571776; `lcp-gate` red at `map lane`, as on every gate PR). **Merged by Boroon on 23 November 2026**, so `release` is at `70ce7f4`, with the same tree as the tested commit.
- Checked on `release`: 355 tests OK; `manifest.py verify`, the hash check and `make_rulesets.py check` are clean; 12 scripts left on `pending-scripts.txt`.
- Slice B1 is done. Task 2517 is Closed.
- The gate worktree and its local branch are removed. The remote branch was deleted on merge.
- Where it ran: on the laptop (desktop app), a day before B's Wed 25 Nov date, in its own worktree (`.claude/worktrees/session-41-2538-b`, from `main` at `3bce4e9`), because other sessions share the folder.
- The gate work: a worktree of the gate clone at `factory-gates/` inside it, off `release` at `973a421`. The shared gate clone was not switched.
- Session renamed "35. Stage 1 - Build - Merge Danger rules", at Boroon's word, after "34. Stage 1 - Build - Export plan and lints" (Session 40).
- Sessions 38 and 40's log entries are on their own unmerged branches, so this entry sits above Session 39's here.
- This record is **pull request 53** (https://github.com/boroonmahanta/overnight-ai-factory/pull/53), branch `claude/session-41-2538-b-floors`, into `main`, opened at Boroon's word on 23 November 2026. Boroon merges.

Read for it:
- Sessions 38 and 40's entries (their branches).
- The gate README's rule table and finding 14.
- `plan_from_export.py`, `lint_logic_apps.py` and `lcp-gate.yml` on `release`.
- Plan 5.10 and Appendix B.
- The low-code coding standards on GHE (`factory-manifestos`, `practices/lcp/coding-standards.md`), which the plan's default rule says to use where the plan is silent.

Decisions (Boroon, 23 November 2026, each my recommendation):
- **Merge Danger floors for the findings B.2 had no row for:** Session 40's proposals, with three changes.
  - Column security turned **off** goes to 8, like a widened privilege: more people see the data. Turned on stays 7.
  - A relationship or global choice **added** goes to 2, not 3. A new table brings about six system relationships (the real export pair shows six), so at 3 every new table would floor above B.2's "additive table: 2".
  - **New rule:** auditing turned on or off for a table or column, 7. Plan 5.3 turns auditing on everywhere. The export-diff plan reports it as `table_changed` or `column_changed` with `IsAuditEnabled` in `changed`, without the direction, so the floor matches either way.
  - The rest as Session 40 proposed: a narrower range 6, a removed global choice 6, a changed relationship 6, a removed relationship 8, connection references and environment variables removed or changed 5, everything else 3.
- **The flow check's unsafe text:** keep Session 40's seven kinds and add two, from the vault's `ALM-002` and `ALM-007`:
  - a flow's trigger URL, signed or not (`logic.azure.com/workflows/`, `*.environment.api.powerplatform.com`), because a hard-coded child-flow URL makes Test call Dev while every run passes;
  - a secret inside a string (`client_secret=`, `password=` or `pwd=`, an Azure Functions `code=`, `subscription-key=`).
  GUIDs (`TBL-006` allows fixed ones), mailbox addresses and other endpoints stay with the review agent (B.4) and the gardening scan (7.4).
- **ALM-007 in the flow check:** `lint_logic_apps.py` also runs the same list over environment variable default values, and fails any current-value file in the export.
- **Slice B split in two:** B1 now (offline: rules, floor, verifier count, flow-check additions); B2 next (`merge_danger_combine.py`, `merge_policy.py`), after one real Copilot review output has been captured, because they read Copilot CLI's JSON output and call GitHub's API.
- **What the floor cannot check yet** (shared use, which needs the inventory; scenario coverage, which needs `trace_criteria.py`): scored as seen, listed under `unchecked` in the floor's output, and the merge policy never auto-merges while that list is not empty. Not "fail closed at 3".

Done:
- **Plan B.2 edited at Boroon's word:**
  - a row for every export-diff finding, ordered by floor;
  - a paragraph saying how rules map to rows and why the rows were added;
  - a 14.4 row recording both decisions and the defaults check.
  Plan 5.7 and Appendix A still say "unsafe substrings"; the 14.4 row is the definition.
- **Gate PR 23 (slice B1):**
  - `lcp/danger-rules.yml` (task 2517): B.1's path rows (`deploy` and `protected` equal `check_protected_paths.py`'s list), B.2's rows for every plan rule, B.3's gate rules, and the `unchecked` list.
  - `lcp/merge_danger_floor.py`: `--pre` in `verify-in-test`, full in `danger`. A plan rule no row names stops the run.
  - `lcp/verifier_plan.py`: B.6.
  - `lcp/simple_yaml.py`: the gate scripts stay standard library only (D3), so this is a strict reader of the gate's own YAML, tested against PyYAML.
  - `lint_logic_apps.py`: the nine kinds, defaults and value files.
  - `lcp-gate.yml`: `verify-in-test` checks the PR out with `fetch-depth: 0`, because the pre-floor diffs `BASE...HEAD`.
  - 59 new tests, 355 in all.
  - Proved by breaking a copy 39 ways. The one break that survived the first run was a real gap: a literal secret starting with `@` (`Password=@bcd1234;`) slipped through, so the `@` exclusion went and a test was added.
  - `pending-scripts.txt` is down to 12. `scripts.sha256` was made last, adding the four new files and changing `lint_logic_apps.py`. `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` are clean.
  - The README has a section "The Merge Danger floor (ADO 2538, slice B1)", and finding 14 is settled.
- `CLAUDE.md`: the plan row and the line-number map (it was a session behind).

Made by this session without asking (say if any is wrong; gate README, "The Merge Danger floor"):
- Row ids: `docs`, `dev-tests`, `generator`, `agents`, `code-apps`, `reference-data`, `plugins-dependencies`, `deploy`, `secrets`, `protected`, `unlisted-path`; plan rows `export-additive`, `export-flow-logic`, `export-other`, `connection-environment`, `column-one-way`, `choice-removed`, `relationship-changed`, `security`, `auditing`, `privilege-widened`, `column-security-off`, `role-removed`, `column-dropped`, `table-dropped`. Plan B.6's `trust.yml` example names `export-additive`, `export-flow-logic`, `localisation` and `docs`; the others are new.
- A changed path no row names floors at 3 (`unlisted-path`, never auto-merges). No row yet for localisation files (1), interface changes needing `sync_agent_tools.py` (4) or money logic (8, per project): no path shows them, so they fall to 3. The interface change is the one case where 3 is lower than B.1's floor.
- The paths for B.1's "dependency or tool version bumps" (5): `package.json`, `package-lock.json`, `requirements*.txt`, `global.json`, `*.csproj`, `Directory.Packages.props` at any depth, and `.config/dotnet-tools.json`. For "credentials, secrets" (10): `.env`, `.env.*`, `*.pfx`, `*.p12`, `*.pem`, `*.key` at any depth.
- Specs (`specs/*/spec.md`, `specs/*/checklists/**`) floor at 10 with the other protected paths, though B.1's floor-10 row does not list them.
- "More than 25 changed source files" counts every changed path outside the `docs` row. The real pair (a table swapped) is 29 files, so a story that adds a table and more can reach it.
- The checker's Medium count comes from `checker-summary.json` (`counts.Medium`), which `checker_gate.py` must write in slice C. The full run fails without it.
- Each path and each finding takes only its highest row, so a change class (B2) reads the rows that set each part of the floor.

ADO:
- 2538 stays in **Building**. Its body holds the decisions, gate PR 23 and the time line. Comments record the Appendix A edit and the merge.
- Task 2517 is **Closed** (23 November 2026, after the merge). Its body maps each plan rule to its B.2 floor.

Time and tokens (session `166167c4`, measured before the last commit). `--latest` finds no transcript from a worktree, so run with `--root` set to the main folder's project and `--session`. Active time 1 h 07 min (gaps over 10 minutes not counted), from 23 Nov 22:33 to 24 Nov 00:00 (UTC+11). Tokens: 186,314 output; 42,615,920 processed in all, of which 41,983,360 were cache reads. From 1 local transcript.

Files changed:
- Here: `docs/sources/plan-v3.1.md` (B.2, a 14.4 row, Appendix A's `verify-in-test` checkout), `CLAUDE.md`, `docs/progress.md`.
- In `GetAI-IP/factory-gates` (gate PR 23):
  - `lcp/danger-rules.yml`, `lcp/merge_danger_floor.py`, `lcp/simple_yaml.py`, `lcp/verifier_plan.py` (new);
  - `lcp/lint_logic_apps.py`, `.github/workflows/lcp-gate.yml`;
  - four test files (new) and two changed;
  - `README.md`, `pending-scripts.txt`, `scripts.sha256`.

Open items:
- **Done: gate PR 23 merged by Boroon** (23 November 2026, `70ce7f4`). Kept here one session for the record.
- **Slice C's gate worktree** (`.claude/worktrees/session-42-2538-c/factory-gates`, branch `verify-in-test`) is still on `973a421`. It must rebase on `70ce7f4` and make the manifest last, as agreed.
- **Done: plan Appendix A's `verify-in-test` now checks the PR out with `fetch-depth: 0`**, as gate PR 23 has it (Boroon, "Yes, edit the plan", 23 November 2026); the Session 41 row in 14.4 says so. Kept here one session for the record.
- **Not tested against a real export:** the two new kinds of unsafe text and an environment variable value file. No fixture holds one.
- **A site map entry added comes out as `other_changed` (3),** not B.1's small-addition 2: the export-diff plan does not read site maps. Conservative; teach the plan site maps if a story class needs them at L2.
- **Agreed with the slice C session (ADO 2538 C, gate branch `verify-in-test`), 23 November 2026:**
  - `checker_gate.py` writes `evidence/checker-summary.json` whether or not it fails. Its fields:
    - `schema_version` 1, `fail_on` `High`, and `category_fail_on`, which holds `Accessibility: Medium`;
    - `counts` by severity: `Critical`, `High`, `Medium`, `Low`, `Informational`;
    - `failing`, a list of rule, severity, category, file and line;
    - `failed`, and `notes`.
  - The severity is read from Microsoft's real SARIF, where each result has `properties.severity`. The category is the rule's `properties.primaryCategory`. `pac solution check` exits 0 even with Critical results.
  - B1's floor reads only `counts.Medium`. It does not check `schema_version`.
  - C's gate PR follows gate PR 23's merge, rebased on `release`, with the manifest made last.
- **For B2:** `merge_policy.py` reads the floor's `rows`, `auto_merge`, `protected_paths` and `unchecked`, and never auto-merges while `unchecked` is not empty. It reads `trust.yml` through `simple_yaml.py`, and team names from `rulesets/org.json`. Before writing B2, capture one real `copilot -p --output-format json` review output to read its shape.
  - It also reads C's `evidence/verdict.json` (from `parse_verdict.py`, written whatever the verdict). Its fields:
    - `schema_version` 1, and `verdict`: `PASS`, `NEEDS_WORK`, `RESTART` or `NO_VERDICT`. The strictest wins, in that order. `NO_VERDICT` is B.3's "No verdict: a human looks".
    - `sessions`, each with focus, verdict, reasons, `failed_criteria` and unknowns;
    - `missing_focuses`.
  - Anything but `PASS` is not mergeable, and `NO_VERDICT` never auto-merges.
  - C's suite summaries (`scenarios.json`, `holdout-summary.json`, `conversations.json`, each `{schema_version, suite, total, passed, failed: [case ids]}`) are for `verdict_gate.py`, not the floor.
- `CLAUDE.md`'s `factory-gates` row and `docs/plans/schedule.md` are not edited, because Sessions 34, 37, 38 and 40's unmerged branches touch them. When they are edited: `release` is at `70ce7f4` with 355 tests and 12 pending scripts, and slices A and B1 are done.
- Sessions 38 and 40's branches are not merged here. When they are, the log order is 41, 40, 39, 38.

Next steps:
1. Done: Boroon merged gate PR 23.
2. Slice B2 (`merge_danger_combine.py`, `merge_policy.py`), after one real Copilot review output.
3. Slice C (Thu 26 Nov): `checker_gate.py` (writing `checker-summary.json`), `run_workflow.py`, `parse_verdict.py`, `verdict_gate.py`, and the `check_spec.py` job.

## Session 40, 2026-11-23, branch `claude/session-40-2538-a2`

ADO 2538, slice A2 (the export-diff plan and four static lints), on the laptop (desktop app), a day before its Tue 24 Nov date. Started from Session 38 as a side session. Planning branch in its own worktree from `main` at `3bce4e9`. Gate branch `export-plan-and-lints` off `release` at `b25cb2f` (gate PR 21 merged), in its own worktree of the gate clone at `factory-gates/` inside this session's worktree (the edit hook allows writes only there); the shared gate clone was not switched. Numbered 40 because Session 39's three branches are the newest.

**Gate PR 22** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/22, commit `6123c13`): **merged by Boroon on 23 November 2026**; `release` is at `973a421`, with the same tree as the tested commit, so the manifest holds. Slice A of 2538 is done.

Done:
- **`lcp/plan_from_export.py`, the export-diff plan** (plan 5.7, B.1, B.2). Reads `src/` on disk and `src/` in the base commit with `git ls-tree` and `git cat-file --batch` (no checkout, no filters), and writes `export-plan.json`. One finding per change, each with a rule name for slice B's floor: tables, columns (type, shorter length, stricter required level, narrower range, column security), choice values, forms and views (fields or columns only added, or anything else), roles and privileges (added, removed, widened, narrowed), relationships, flows (logic or settings), connection references, environment variables, the solution and its missing dependencies, and every other file by path. `additive_only` for B.1's small-addition row. Never writes a value. Ignores Microsoft's version stamp, the solution version and empty placeholder elements.
- **Four lints,** each `--root pr`: `check_root_components.py` (a custom component whose publisher prefix is not the solution's has leaked in; one solution under `src/`), `lint_no_prototype.py` (any solution in the PR, unpacked or zipped, with the prefix `proto`), `lint_static_results.py` (flow mocks, on or off), `lint_logic_apps.py` (expressions over 8,192 characters, Power Automate's limit checked on Microsoft Learn; secrets or a Dataverse environment URL in a flow; never prints what it found).
- All five follow `check_manifest.py`'s rules: standard library only, symbolic links and DOCTYPEs refused, `FAIL [kind] path: message`.
- **Tests: 90 new, 296 in all, passing** (Python 3.15 locally; `self-test` runs 3.11). On two real exports of the scratch solution `FactorySpike`: the existing fixture (spike 0.14 part 4, cut down) and a new one, `tests/fixtures/export-base/` (spike 0.19's reset commit, whole, from an old scratchpad; no client data). The real pair shows exactly what changed between them, and nothing for the moved version stamp or the new empty placeholders. Spike 0.14 part 4b's small addition (a column on a form and in a view) comes out additive only. The four lints also pass on spike 0.14 part 4's full export.
- **Proved by breaking a copy 56 ways** (26 in the plan, 30 in the lints). Two survived the first run (a removed or changed form cell beside an added one), so three tests were added; then all 56 failed a test.
- `pending-scripts.txt` is down to 14 lines; `scripts.sha256` made last, adding only the five scripts against `release`; `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean. Gate README: a section "The export-diff plan and four lints" with the rule table, choices and tests, and findings 13 and 14.

Found:
- **Gate finding 13:** between spike 0.19's export and spike 0.14 part 4's, `Other/Customizations.xml` gained three empty elements (`<WebResources />`, `<AppModuleSiteMaps />`, `<AppModules />`) when the solution first held those kinds. A plan comparing the file would report a change in every such PR; the plan ignores empty placeholders.
- **Gate finding 14:** Appendix B.2 has no row for much of what an export shows (narrower range, column security, a relationship removed or its cascade changed, a global choice removed, a connection reference or environment variable changed or removed, a form or view removed). The README proposes a floor for each; settle in slice B with `danger-rules.yml` (task 2517), and edit B.2 at Boroon's word.

Made by this session without asking (say if any is wrong; gate README, "The export-diff plan and four lints"):
- The rule names and the proposed floors for rules with no plan row.
- **"Unsafe substrings" in `lint_logic_apps.py`:** the uploaded plan never says what they are. Chosen: a signed URL (`sig=`), a bearer token, a JSON web token, a private key, a storage or Service Bus key, a literal value in a secret-named field, and a Dataverse environment URL.
- A move from `none` to `recommended` counts as a stricter required level (conservative).
- What counts as only adding to a form or view: cells (and fetch attributes) gained, nothing removed, changed, moved or reordered, and the rest the same.
- `check_root_components.py` reads "the wrong root solution" as a publisher-prefix leak; it fails closed on another publisher's table or column, Microsoft's included (an allowed list later, by PR), and cannot check the spec's target solution until projects have settings.
- A static result turned off still fails.
- An unknown required level or privilege depth counts as the worse finding, with `"unknown": true`.

ADO: 2538 stays in **Building** (B and C follow); its body holds this session's result and time line.

Time and tokens (session `c377ce18`, measured before the last commit): active time 0 h 44 min (gaps over 10 minutes not counted), from 23 Nov 21:44 to 23 Nov 22:28 (UTC+11). Tokens: 165,426 output; 22,785,416 processed in all, of which 22,252,762 were cache reads. From 1 local transcript.

Files changed: here, `docs/progress.md` only. In `GetAI-IP/factory-gates` (gate PR 22): five scripts in `lcp/` (new), five test files (new), `tests/fixtures/export-base/` (new, 23 files), `README.md`, `pending-scripts.txt`, `scripts.sha256`.

Open items:
- **Done: gate PR 22 merged by Boroon on 23 November 2026** (`release` at `973a421`). `self-test` had passed on the runner (Python 3.11, which the laptop does not have; run 40559901); `lcp-gate` was red at `map lane`, as on every gate PR (README step 10).
- **Slice B (Wed 25 Nov):** `danger-rules.yml` maps the plan's rule names to floors (the README table); confirm the proposed floors and the unsafe-text list with Boroon. `merge_danger_floor.py` reads `export-plan.json` as written here (`schema_version` 1).
- Not seen in a real export yet, so handled from Microsoft's format only: global choices, lookup or many-to-many relationships, field security profiles, an environment variable value file, classic workflows, Copilot Studio agent flows. Northwind's export (2541) is the first chance.
- `CLAUDE.md`'s `factory-gates` row and `docs/plans/schedule.md` not edited (Sessions 34, 37 and 38's unmerged branches touch them): `release` now holds 296 tests and 14 pending scripts, and slice A of 2538 (gate PRs 21 and 22) is done.
- Done: the gate worktree at `factory-gates/` inside this session's worktree removed after the merge, with its local branch.

Next steps:
1. Slice B of 2538 (Wed 25 Nov), from `release` at `973a421` or newer, manifest made last; settle the proposed floors and the unsafe-text list with Boroon there.
2. Then C (Thu 26 Nov).

## Session 39, 2026-11-23, branch `claude/session-39-3026-teams-story`

A laptop session, in its own worktree (`.claude/worktrees/session-39-3026`, from `main` at `1f848be`), because Sessions 34 to 38 share the folder. Boroon pasted a side chat about the three CODEOWNERS teams and asked for a story; then he chose new names, and the session did the rename. The `factory-gates` work ran in its own worktree too (`.claude/worktrees/gate-3026-team-names`), apart from Session 38's `static-file-checks`.

**Pull request 50** (https://github.com/boroonmahanta/overnight-ai-factory/pull/50), opened at Boroon's word on 23 November 2026, into `main`. **Merged by Boroon on 23 November 2026 (`b6c5b76`)**, and gate PR 20 the same evening (`release` at `3c23ca5`). Then Boroon made the teams in the portal, and **3026 moved to Done** at his word. These record commits are on branch `claude/session-39-3026-done`, in **pull request 51** (https://github.com/boroonmahanta/overnight-ai-factory/pull/51), opened at Boroon's word the same day. Boroon merges.

**Checked after the merges** (`gh api`, 23 November 2026): `release` at `3c23ca5` passes `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check`, with 172 tests OK. The teams: `ai-factory-platform-admins` (ID 71036), `ai-factory-acceptance-owners` (71041) and `ai-factory-merge-reviewers` (71046) in `AI-Business-Solutions`, and `ai-factory-platform-admins` (71051) in `GetAI-IP`, the only team on `factory-gates`, with Write (`push`). All Visible (`closed`), no parent; the only member is `boroon-mahanta` (a User), no machine account. No identity provider group is linked: members are kept by hand for now, Entra groups later when more people join (Boroon's comment on 3026).

Done:
- **ADO 3026, "Name and create the three CODEOWNERS teams on getai.ghe.com"** (User Story, now Building, under Feature 2519, a predecessor of 2521, related to 2520; Tue 24 to Wed 25 Nov; tags `factory-build`, `stage-1`). Work size S, written in the body (this project has no `Custom.WorkSize` field). Its body holds the steps, the names table and what is left.
- **Checked against `factory-gates`** (`release` at `65031e4`): the old names were `platform-team`, `acceptance-owners` and `factory-reviewers`, written `@AI-Business-Solutions/<team>` in `templates/CODEOWNERS`. **None of the teams exists yet**, by any name, in `AI-Business-Solutions` or `GetAI-IP` (listed with `gh api`, 23 November 2026).
- **Gate PR 20** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/20, branch `ai-factory-team-names`, open): the rename in `templates/CODEOWNERS`, `rulesets/org.json`, `lcp/make_rulesets.py` (`BYPASS_TEAMS`), `lcp/apply_rulesets.py`, `README.md` (step 1 of "Applying to the real organisation" now says to make each team Visible and keep machine accounts out), one comment in `lcp-gate.yml`, the two ruleset tests, and `scripts.sha256` (four lines). The generated rulesets do not change: they hold team IDs, not names. 172 tests OK; `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean; `self-test` green (run 40546006). `lcp-gate`'s `map lane` fails, as on every gate PR (19 and 16 too), because `factory-gates` is not a project repo.
- **The plan and documents:** every `@acceptance-owners` and `@factory-reviewers` in plan 2, 5.1, 5.3, 5.7, 5.8, 5.10, 6.2 and Appendix A; 5.7's bypass line now names `@ai-factory-platform-admins`; a 14.4 row. Also `docs/plans/stage-1-day-gate-plan.md`, `docs/plans/stage-1-gate-build-plan.md`, the staged Spec Kit spec template and checklist, the spec check's two fixture checklists (98 tests OK), `CLAUDE.md` (the plan row and the `factory-gates` row) and the schedule.

Decisions:
- **The team names (Boroon, 23 November 2026):** `ai-factory-platform-admins` (was `platform-team`), `ai-factory-acceptance-owners` (was `acceptance-owners`), `ai-factory-merge-reviewers` (was `factory-reviewers`). One set per org, by role, shared by low-code and pro-code. In the plan as a 14.4 row.

Found (in 3026's body):
- No team IDs need copying by hand: `apply_rulesets.py resolve` reads them from the org into `rulesets/org.json` (2521).
- `factory-gates` has no CODEOWNERS file of its own, so its `release` ruleset alone cannot require the platform admins' approval (README move step 6). For 2520.

Not changed, on purpose: the one-pager (`docs/one-pager/GET-AI-Factory-Ways-of-Working.html` still says `@factory-reviewers`; it is already out of date and is also a published artifact), `docs/plans/factory-gates-move-step-8.patch` (a record), the log above, and "the platform team" where the plan means people rather than the team (5.4, 15.1).

Files changed: `docs/sources/plan-v3.1.md`, `docs/plans/stage-1-day-gate-plan.md`, `docs/plans/stage-1-gate-build-plan.md`, `docs/plans/schedule.md`, `staging/factory-manifestos/spec-kit/presets/getai/templates/spec-template.md`, `staging/factory-manifestos/spec-kit/presets/getai/templates/getai-checklist.md`, `staging/factory-gates/tests/fixtures/specs/project/specs/90101-order-follow-up/checklists/getai.md`, `staging/factory-gates/tests/fixtures/specs/project/specs/90102-open-orders-export/checklists/getai.md`, `CLAUDE.md`, `docs/progress.md`. In `factory-gates`: the nine files of gate PR 20.

Open items:
- **Gate PR 20 and 2538's gate work both change hashed files.** Whichever merges second must make `scripts.sha256` again first.
- Session 37's schedule redraft (branch `claude/session-37-stage-1-this-week`, not merged when this was written) rewrites the same table; whichever merges second needs the 3026 row carried over. Its dates already put the teams on Wed 25 Nov.

Time and tokens (in 3026's body; session `c61993de`, measured before the last commit, the side chat not counted): active time 0 h 39 min (gaps over 10 minutes not counted), from 23 Nov 20:32 to 23 Nov 21:26 (UTC+11). Tokens: 91,625 output; 29,359,346 processed in all, of which 28,998,315 were cache reads. From 1 local transcript.

Next steps:
1. Done: both merged, the teams made, 3026 Done (23 November 2026).
2. **Done the same evening: second approvers named** (Boroon, 23 November 2026). Each of the four teams now has a second person besides Boroon, all User accounts: in `AI-Business-Solutions` one person in the platform admins and acceptance owners, and a different person in the merge reviewers, so the scenario writer is not the reviewer; in `GetAI-IP` a third person in the platform admins. Names and accounts are in ADO 2520 and 2521 only (public repo). For 2520, all of whose stopgaps are in `GetAI-IP`: give `ai-factory-platform-admins` there Write on `factory-manifestos` first (no team is on it, and an approval without Write does not count); the `GetAI-IP` approver uses an admin account for now, and a normal one is better (least privilege); the `AI-Business-Solutions` approver is not in `GetAI-IP`, so cannot approve gate PRs unless added. **Later the same evening:** Boroon added that approver to `GetAI-IP` and its platform admins, so that team has two people besides him; and the team got Write on `factory-manifestos` (his portal change did not save, so the session added it with `gh api`, PUT on the team's repo access, `permission=push`, at his word). Checked: both second people have Write on `factory-gates` and `factory-manifestos`. ADO 2520's comments hold the names. This record is **pull request 52** (https://github.com/boroonmahanta/overnight-ai-factory/pull/52), branch `claude/session-39-approver-access`, opened at Boroon's word the same day. Boroon merges.
3. 2538's gate PR (`static-file-checks`) must make `scripts.sha256` again on top of `3c23ca5` before it merges.

## Session 38, 2026-11-23, branch `claude/session-38-2538-gate-scripts`

ADO 2538, the remaining Stage 1 gate scripts: started on Mon 23 Nov, a day before its date. On the laptop (desktop app). Planning branch in its own worktree from `main` at `1f848be` (pull request 49). Gate branch `static-file-checks` in a separate worktree of the gate clone, off `release` at `65031e4`, so neither shared checkout was switched. Numbered 38 because Sessions 34 to 37 ran the same day on branches not yet merged here. Session renamed "33. Stage 1 - Build - Remaining gate scripts", at Boroon's word, after "32. Stage 1 - Add CODEOWNERS teams and second approvers in GHE" (Session 39).

**Gate PR 21** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/21, commit `9f46d30` after its rebase) **merged by Boroon on 23 November 2026 (`b25cb2f`)**. Slice A2 ran in its own session (Session 40, started from this one's card) as **gate PR 22**, **merged by Boroon the same evening (`973a421`)**. Checked here on `release` at `973a421`: 296 tests OK; `manifest.py verify`, the hash check and `make_rulesets.py check` clean; 14 scripts left on `pending-scripts.txt` (B's four, C's four, the six left out). Slice A is done; B and C remain. ADO 2538's body records both merges.

Done:
- **Split 2538 into three gate pull requests,** each merged before the next makes `scripts.sha256` again (Session 37's warning). **Agreed by Boroon on 23 November 2026** ("Agree the split"), with the list to wait:
  - **A, the `static` file checks:** A1 `check_manifest.py` (this session, gate PR 21); A2 `plan_from_export.py` with the small offline lints `check_root_components.py`, `lint_no_prototype.py`, `lint_static_results.py` and `lint_logic_apps.py`.
  - **B, Merge Danger:** `danger-rules.yml` (task 2517), `merge_danger_floor.py`, `verifier_plan.py`, `merge_danger_combine.py`, `merge_policy.py`.
  - **C, `verify-in-test` and the spec job:** `checker_gate.py` (solution checker SARIF), `run_workflow.py`, `parse_verdict.py`, `verdict_gate.py`, and the `check_spec.py` job (item 8).
  - **Proposed to wait, outside 2538:** `lint_canvas_yaml.py` and `lint_accessible_labels.py` (canvas apps stay out of the night; Northwind may need them later); `trace_criteria.py` (waits on DG7's scenario conventions, 2546); `check_inventory.py` (the inventory design is still Boroon's to decide, assessment section 10 item 15); `run_holdout.py` (no `factory-holdout` yet); `cs-runner/run.mjs` (Copilot Studio evaluation, spike 0.12 in January).
- **`lcp/check_manifest.py`, the manifest check** (plan 5.6, Stage 1 exit test "a component with missing files fails the manifest check"). It reads the whole export tree in the XML layout and the zip pack made from it, and fails on:
  - a path of a kind it does not know;
  - a half-there component (a table folder with no `Entity.xml`, a flow `.json` with no `.data.xml`, and so on);
  - a root component with no files;
  - any difference between tree and zip, kind by kind, both ways.
  Missing dependencies are a note. It refuses symbolic links and XML with a DOCTYPE. 34 tests, 206 in all, passing; proved by breaking a copy 17 ways. `manifest.py verify` and `make_rulesets.py check` are clean, and `scripts.sha256` is current in the PR.
- **The fixture is real:** `tests/fixtures/export/` is cut down from spike 0.14 part 4's export of the scratch solution `FactorySpike`, found in an old session's scratchpad on the laptop, and packed with the laptop's `pac` 2.15.1 (installed by the VS Code Power Platform extension). No client data.
- **Found: XML pack drops components silently** (gate README finding 12; plan 5.6 said untested). Offline, with `pac` 2.15.1, on copies of the real export with one thing removed each:
  - a missing `Entity.xml`, flow `.data.xml`, role, environment variable folder, web resource `.data.xml`, app, site map, form, view, or `Other/Relationships.xml` each packed with exit 0 and no warning;
  - the component was left out of the zip, while `solution.xml` still listed every root component;
  - only a missing flow `.json` or web resource content file made pack fail.
  The check catches every case where something in the tree still declares the component. A form, view or environment variable folder gone without trace is the export-diff plan's job (a removal against the base commit).
- **Confirmed: gate finding 11.** `pac solution pack --packagetype Managed` on that unmanaged export stops with "Solution package type did not match requested type". So as written, `build` fails on every PR at the managed pack.

Decisions:
- **Boroon, 23 November 2026: finding 11's route is "export both", tried in spike 0.10 (2459, Wed 25 Nov).** The driver exports the lane solution unmanaged and managed, and unpacks both into `src/` with `--packagetype Both`. The gate then packs both kinds offline from that tree, and Test imports the managed zip. If it fails, the fallback is for the gate to import the unmanaged zip into Test, at his word. Either way the plan is edited after the spike, at his word (5.6, 5.7, Appendix A `build`). 2459's body now holds the steps and what to record: both packs offline on pac 2.4.1 and 2.15.1, the extra files `Both` writes, a byte-identical second export, and the export time.
- Boroon, 23 November 2026: the split above. 2538 is done when A, B and C are merged. The six scripts to wait stay on `pending-scripts.txt` and are not part of 2538; each is written when what it waits on exists (DG7 for `trace_criteria.py`, the inventory decision for `check_inventory.py`, `factory-holdout` for `run_holdout.py`, spike 0.12 for `cs-runner/run.mjs`, a need for canvas apps at night or in human PRs for the two canvas lints).

Made by this session without asking (say if any is wrong; gate README, "The manifest check"):
- The check fails closed on any folder, file or root component type it does not know (for example `CanvasApps/`, `OptionSets/`, charts under `Visualizations/`), so each new kind comes in by a reviewed PR with a real export that shows it.
- Missing dependencies are a note for any solution, not only Microsoft's.
- A missing `RibbonDiff.xml` passes (pack writes an empty ribbon; not known whether every export has one per table).
- Type 380 (environment variable) is in the known root types without a real export showing it.
- Gate PR 21 holds only the manifest check, so it can be reviewed and merged before A2 builds on it.

ADO: 2538 moved to **Building**; its body holds this session's result, the proposed split and the time line. Its Finish Date was already Thu 26 Nov (changed by another session the same evening, matching Session 37's schedule); dates not touched here.

Files changed: here, `docs/progress.md` only. In `GetAI-IP/factory-gates` (gate PR 21): `lcp/check_manifest.py` (new), `tests/test_check_manifest.py` (new), `tests/fixtures/export/` (new, 26 files), `README.md`, `pending-scripts.txt` (19 lines), `scripts.sha256`.

Open items:
- **Finding 11: decided, "export both", to try in spike 0.10** (Decisions above). After 0.10: if `Both` adds files, teach them to `check_manifest.py` (and A2's export-diff plan) by a reviewed gate PR before the exit test. The ways out, as first listed:
  - the driver exports managed as well and unpacks with `--packagetype Both`;
  - the gate imports the unmanaged zip into Test;
  - a trusted step imports unmanaged into a build environment and exports managed (needs credentials).
  Recommended: try the first in spike 0.10 (2459, Wed 25 Nov), because it keeps Test's import the same kind as UAT and Prod. The manifest check would then learn the `_managed` files `Both` writes.
- **Plan 5.6 says XML pack dropping a component is untested.** It is now seen (finding 12). Edit 5.6 and risk 11 at Boroon's word.
- **Run the manifest check on Northwind's export** once it is in `factory-test` (2541), before 2539: it will likely show kinds the check does not know yet (canvas apps, global choices, charts), which fail closed until added.
- **`docs/plans/schedule.md` not edited** (Session 37's unmerged branch redrafts the same rows): when it merges, mark 2538 started on Mon 23 Nov with gate PR 21. `CLAUDE.md`'s `factory-gates` row also lags (tests 206 once PR 21 merges); Session 34's unmerged branch edits the same row.
- **Done: gate PR 21 rebased onto `release` at `3c23ca5`** (after gate PR 20, Session 39's team rename), now commit `9f46d30`. The README conflict kept PR 20's team names and this PR's counts. `scripts.sha256` made again: against `release` it adds only `lcp/check_manifest.py`. 206 tests OK; `manifest.py verify`, `sha256sum --check --strict` and `make_rulesets.py check` clean. If `release` moves again before the merge, do the same again.

What Sessions 37 and 39, which finished during this session, change for 2538 (checked at Boroon's request):
- **Session 39, gate PR 20 (merged, `release` at `3c23ca5`):** it changed hashed files, so PR 21's manifest was stale: fixed above. Every later 2538 pull request must likewise start from the newest `release` and make the manifest last.
- **Session 39, the teams and second approvers:** the three teams now exist as `ai-factory-platform-admins`, `ai-factory-acceptance-owners` and `ai-factory-merge-reviewers`, with a second person in each. For B: `merge_policy.py` and the danger rules must read team names from `rulesets/org.json`, never hard-code the old ones. Once 2520 sets `release-protection` to 1 approval with approval of the most recent push, each gate pull request also needs the `GetAI-IP` second approver, and every push after an approval needs approving again. Session 37's schedule puts 2520 on Fri 27 Nov, after 2538 ends on Thu 26 Nov, so A2, B and C should merge under today's stopgap. If 2520 comes earlier, the approver is on 2538's critical path.
- **Session 37, ADO dates moved** (at Boroon's word): 2538 is Tue 24 to Thu 26 Nov. With three pull requests each merged before the next: A2 Tue, B Wed, C Thu, with a Boroon merge between each.
- **Session 37's schedule, the move (2739, DG8) is Thu 26 Nov on laptop C,** the same day as C. C's `check_spec.py` job needs `spec/check_spec.py` in `factory-gates`, which arrives with the move, and both change hashed files. So either the move merges first and C follows, or C adds the job with `spec/check_spec.py` on `pending-scripts.txt` and the move deletes that line. Settle on Thu 26 Nov.
- **Session 37's schedule branch is still not merged into `main`.** This branch does not touch `docs/plans/schedule.md`, so it adds no conflict there.
- Session 39 also changed the team names in the staged spec check's fixture checklists; no effect on C beyond that.

Next steps:
1. Boroon: review gate PR 21; decide finding 11's route (the split is agreed).
2. Tue 24 Nov (laptop A): A2, `plan_from_export.py` and the four small lints. Notes for it, from the real export: columns are `attribute` elements in `Entities/<table>/Entity.xml` with `Type`, `RequiredLevel` (`none`, `recommended`, `required`, `systemrequired`), `MaxLength` and `MinValue`/`MaxValue`; choice values are `option`, `state` and `status` elements under each column's `optionset`; role privileges are `RolePrivilege name level` with depths `Basic` < `Local` < `Deep` < `Global`; connection references sit in `Other/Customizations.xml`. The plan's JSON is the floor's input (B.2), so write it with B's rule names in mind.

## Session 37, 2026-11-23, branch `claude/session-37-stage-1-this-week`

A laptop session that started as the daily progress-dashboard sync, in its own worktree. No pull request (not asked).

Done:
- The progress dashboard synced three times on 23 November 2026; the last showed 141 stories, 14 of 36 scheduled done (2509 and 2544 now Done in ADO), 64 sessions. Old snapshot files kept.
- **`docs/plans/schedule.md` redrafted to finish Stage 1 by Fri 27 Nov** (Boroon, 23 November 2026: "I want to move faster than the plan"). Every story the exit test 2539 needs moves into Tue 24 to Fri 27 Nov, over up to three laptop sessions at once (A gate scripts and rulesets, B the tenant, C other getai.ghe.com work) and the documents track; Sat 28 and Sun 29 Nov are buffer. 2538 shrinks to three days, 2459 to one, 2548 to three batches (25 to 27 Nov). Stage 0 spikes 2539 does not need (2738, 2432, 2465, 2455) move to Mon 30 Nov to Thu 3 Dec; 2427 stays Mon 7 Dec. January (Stage 2) not moved.

Decisions:
- Boroon: aim to finish Stage 1 this week.
- Boroon: Stage 0 spikes run before the first build that needs each one, not all in days 1 to 14 (plan 11.1, 14.4).

Files changed: `docs/plans/schedule.md`, `docs/progress.md`, `docs/sources/plan-v3.1.md` (11.1, 14.4), `CLAUDE.md`.

Open items:
- **Done: ADO dates moved** at Boroon's word ("Yes, update ADO", 23 November 2026): Start and Finish Dates of the 18 moved stories, read back and checked; the dashboard synced after. Predecessor links not changed. This session's time and tokens are not yet in any story body.
- **The second approver and the three CODEOWNERS teams are now due Wed 25 Nov** (was Fri 4 Dec). Without them 2520, 2529, 2521 and 2539 cannot run this week.
- **Engineers' session exports:** chase them Tue 24 Nov; the mining cut-off (D5) is now Thu 26 Nov.
- **Session 34's branch (`claude/session-34-2509-copilot-pin`) is not merged into `main`** and may also edit `schedule.md` and `progress.md`; expect a merge conflict in both.
- **Done: the plan now says when Stage 0 spikes run** (Boroon, 23 November 2026, "yes, do it"). Plan 11.1: Stage 0 is not one block in days 1 to 14; each spike passes before the first build that depends on it, listed by stage (Stage 1's exit test: 0.6, 0.10, 0.11 still to run; Stage 2: 0.13, 0.15, 0.20, and 0.12 before `lcp-verify agent`; Stage 3: 0.1, 0.4, 0.7, 0.16; Stage 5: 0.5; Stage 6: 0.8). Spike 0.20 now runs before stage 2, not in stage 1. A 14.4 row; `CLAUDE.md`'s line map and Stage 0 row updated.

- **Done: all 14 open Stage 1 stories put in order this week** (Boroon, 23 November 2026, "reorder the stories … move all proposed stories to the right sequence"). New in `schedule.md`: a day-by-day table, "This week, in order", per session A, B, C and documents. 3019 dated Tue 24 Nov (before 2548), 2740 (A1's first pass) Wed 25 Nov (before 2739), 2738 (spike 0.20) Fri 27 Nov (from Mon 30 Nov, as it is in the Stage 1 epic). On Thu, 2739 goes first so 2538's spec-check job follows it. ADO: those three stories' dates, and predecessor links 3019 before 2548 and 2740 before 2739, read back from the write's reply.

Next steps: Tue 24 Nov, in this order: 2538 day 1 (laptop A); 2541 (laptop B); 3019, then 2537 (laptop C); the 2546 draft (documents). The full week is in `docs/plans/schedule.md`, "This week, in order".

## Session 36, 2026-11-23, branch `claude/nifty-thompson-22d47f`

ADO 2544, part 2: day-gate session DG5, the spec check script. On the laptop (desktop app), in its own worktree, started by Session 35 as a side session. The branch starts from Session 35's branch tip `5fa167c`. Pull request 47 (Session 35, DG4) was merged by Boroon on 23 November 2026 (`7476871`) during this session, and `main`'s content equals `5fa167c`, so this branch's pull request targets `main` and shows only Session 36's commits.

**Pull request 48** (https://github.com/boroonmahanta/overnight-ai-factory/pull/48), opened at Boroon's word on 23 November 2026, into `main`; mergeable, no CI checks on this repo. **Merged by Boroon on 23 November 2026 (`f612980`)**, at 09:16 UTC. At his word the same day, **ADO 2544 moved to Done**, and its Finish Date moved from Wed 25 Nov to today, Mon 23 Nov (in ADO and `docs/plans/schedule.md`). These record commits are in **pull request 49** (https://github.com/boroonmahanta/overnight-ai-factory/pull/49), opened at his word the same day. Boroon merges.

Done:
- **`staging/factory-gates/spec/check_spec.py --spec <spec.md> --profile lcp|pcp [--repo <root>]`.** Standard library only, run with `python3 -I`, exit 0 or 1 (usage errors are 1 too). It reads the DG4 spec format and fails on, by rule name: `header` (the YAML header and its lane, profile, ambition and work size), `ado-id` (digits, and the folder `<ado_id>-<name>`), `design` (the design and prototype fields), `marker`, `checklist`, `nfr`, `assumption`, `criteria` (the `AC-<n>` IDs and the Acceptance Scenario Map), `lcp-field` (all 17 Low-Code Fields), `scenario` (with `--repo`, each map ID resolves to a file under `tests/`) and `spec` (no such file). It warns on `design-leak` (plan 6.6). Each line of output says `FAIL [rule] path:line: message`, with what to do.
- **98 tests** in `staging/factory-gates/tests/test_check_spec.py`, all passing with `python3 -B -m unittest discover -s staging/factory-gates/tests`, on Python 3.9, 3.14 and 3.15. Fixtures in `staging/factory-gates/tests/fixtures/specs/`: `project/`, a project repo with a good low-code spec (90101, order follow-up date) and a good pro-code spec (90102, open orders export), ticked checklists and stand-in scenario files; and `exit-clause/`, the two stage 1 exit fixtures (`open-marker.md`, `no-scenarios.md`), each the good spec with one change, both failing. Every other failing case is made in the test from the good spec by one change, and the test checks it fails on that rule alone. The design-leak cases warn and pass.
- **The extension's copy** at `staging/factory-manifestos/spec-kit/extensions/getai-spec-check/scripts/check_spec.py`, byte-identical; a test compares the hashes, and another checks the script's list of Low-Code Fields against the template's headings.
- **Tested on real Spec Kit 1.4.3** (PyPI `specify-cli==1.4.3` in a scratch venv): `specify extension add --dev` copies the script to `.specify/extensions/getai-spec-check/scripts/`, the hook's path, byte for byte; the hook's own steps passed the good spec; a spec and checklists composed by Spec Kit's resolver from the bare templates failed on every rule.
- **The 2538 item (factory-gates follow-ups, item 8) still holds;** it now also gives the vendored path, the command, and that the job takes `--profile` from the project manifest, not the spec.
- Docs: the spec-kit README (a section on the spec check), `staging/README.md`, the day-gate plan (DG5 done, and the exit-clause row), the schedule, `CLAUDE.md`'s staging row.

Made by this session without asking (say if any is wrong):
- Checks beyond the brief, each a small step from a rule in it or the plan: `profile: lcp` needs `lane: B` (plan 6.3); lane A needs at least 20 criteria (plan 6.6, "the criteria floor" in 6.1); a scenario with no `AC-<n>`, an ID defined twice, and a map row for an undefined ID fail; `checklists/getai.md` (and `lcp.md` for lcp) must exist and hold items, so deleting a checklist does not pass; a design document with no exact version, or a Teams link as the document, fails (plan 6.4).
- `ambition` takes `low` or `high` only, the two values the plan and V2.1 name. Say if `medium` should pass.
- Markers fail even inside HTML comments; everything else ignores comments, so the templates' guidance comments can stay in a spec.
- The Low-Code Fields and the map are exempt from the design-leak warning, like Constraints, because plan 6.3 asks for schema names there.
- A scenario ID resolves to a file named the ID plus its extensions, or to a path under `tests/`. DG7 sets the scenario conventions and may change this.
- The script also runs on Python 3.9 (Apple's `python3`), through one `__future__` import; the extension still declares 3.10 or later.

Files changed: `staging/factory-gates/` (new: `spec/check_spec.py`, `tests/test_check_spec.py`, `tests/fixtures/specs/`, 17 files), `staging/factory-manifestos/spec-kit/extensions/getai-spec-check/scripts/check_spec.py` (new), `staging/factory-manifestos/spec-kit/README.md`, `staging/README.md`, `docs/plans/stage-1-day-gate-plan.md`, `docs/plans/schedule.md`, `CLAUDE.md`, `docs/progress.md`.

Open items:
- **Done: ADO 2544 is Done** (Boroon, 23 November 2026, after pull request 48 merged). Its body holds DG5's result and this session's time and tokens.
- **For DG8:** move `spec/`, `tests/test_check_spec.py` and `tests/fixtures/specs/` into `factory-gates`, regenerate `scripts.sha256` (delete `.DS_Store` first), and add a README row. After the move, the test class `StagedCopyTests` skips, because the extension and the template are in `factory-manifestos`; the gate's CI job (2538) then checks the vendored copy's hash. The extension's copy moves with `factory-manifestos`; keep it byte-identical by copying from `factory-gates` in the same pair of pull requests.
- Not tested: the hook run by an agent inside `/speckit-implement` (the steps were run by hand), and the CI job (2538).

Time and tokens (in 2544's body; session `4d3d63dd`, measured before the last commit): active time 0 h 30 min (gaps over 10 minutes not counted), from 23 Nov 19:39 to 23 Nov 20:09 (UTC+11). Tokens: 121,041 output; 11,203,298 processed in all, of which 10,769,001 were cache reads. From 1 local transcript.

Next steps:
1. Done: pull request 48 merged and 2544 Done (Boroon, 23 November 2026).
2. Tue 24 Nov: 2538, the remaining gate scripts, with the `check_spec.py` job (item 8 above).
3. Thu 26 Nov: 2548's first mining batch.

## Session 35, 2026-11-23, branch `claude/session-35-2544-spec-kit`

ADO 2544, part 1: day-gate session DG4, the Spec Kit pin and the two presets, on its start date. On the laptop (desktop app), in its own worktree, from `main` at pull request 46's merge (`0e2dab1`). Numbered 35 because Session 34 (2509) ran the same day. Session renamed "31. Stage 1 - Build - Pin Spec Kit and the presets", at Boroon's word.

**Pull request 47 merged by Boroon on 23 November 2026 (`7476871`)**, at 08:37 UTC; `main` then equalled this branch's tip `5fa167c`. Recorded by Session 36.

Done:
- **Read the Spec Kit release notes 1.3.0 to 1.4.3.** 1.3.3 (9 November) is the last 1.3; 1.4.0 to 1.4.3 (10 to 19 November) marked nothing as breaking. 1.4.3 adds `replace-section` for presets (#5462); 1.4.2 stamps each generated skill with its source and version (#5456). PyPI's `specify-cli` versions match the tags, published from each tag by Spec Kit's own `publish-pypi.yml` (no provenance attestations).
- **Pinned 1.4.3** (commit `980b3d0`), at Boroon's word. Installed in the scratchpad from the commit, read in full every template and command we override, the lean preset, and the preset, extension and bundle API docs.
- **Built `staging/factory-manifestos/spec-kit/`:** the `getai` preset (a YAML header with ADO ID, lane, profile, ambition, work size, SharePoint design identity and exact version, prototype; an Acceptance Scenario Map with `AC-<n>` IDs; Non-Functional Requirements; Constraints; the GET AI rules wrapped around `specify` and the grilling rules around `clarify`; the GET AI constitution; a reviewer-owned GET AI checklist), the `getai-lcp` preset (the 6.3 fields appended; the delivery vault's design and handoff sections in place of the plan template's source tree; low-code rules around `specify`; a low-code checklist), the `getai-spec-check` extension (the `before_implement` hook, `optional: false`; its command runs `check_spec.py`, which DG5 adds), the `getai-lcp` bundle, and a README with the pin, how to install, the test, the findings and the prototype guide. Each override is one composition step over Spec Kit's own file; no Spec Kit file is copied.
- **DG4's test passes:** in a fresh scratch project, `specify init --integration copilot`, then `specify preset add --dev` for both presets and `extension add` for the three extensions, gives a spec template with the header, every core section, the three GET AI sections and all 17 low-code fields; a plan template with the ten low-code sections; the specify and clarify skills headed by our rules; and the hook registered as mandatory. `specify bundle validate --offline` passes the bundle (warnings only for the three catalog parts).
- **Findings** (in the spec-kit README and DG4's entry in the day-gate plan): the lean preset is left out of the bundle, since its `implement` skips hooks and the checklist gate; a bundle cannot install presets or extensions from local folders, so DG8 makes a private `getai` catalog on GHE (a new DG8 step 5); Spec Kit's shell resolver needs PyYAML on the system `python3`; the three-marker cap is in the core `specify` command; `update-agent-context` is now an opt-in extension that `init` does not install; `init` no longer installs the `git` extension.
- `docs/component-register.md`: a Spec Kit row, the first kit row for A1.

Decisions (Boroon, 23 November 2026, asked in this session):
- **Every spec carries an ADO ID; no Spec Kit numbering** (asked mid-session: "don't fall back to Spec Kit's own numbering, force creation of an ADO ID if one doesn't exist"). The GET AI specify rules now take the ID from the input, else find the story in ADO, else create a User Story in the engagement's project once the owner agrees the project and title; with no ID they stop. The folder is always `specs/<ado-id>-<short-name>`. A new GET AI checklist item, CHK017, checks the ID matches across header, folder and day branch. Retested: the composed specify skill carries the rule.
- **Pin Spec Kit 1.4.3**, not the newest 1.3.x (D2 as written), with the small plan edit that needs. **The plan is edited:** 6.1 and 11.2 say 1.4.3; a 14.4 row "The Spec Kit pin". The plan grew by one line (2,797 to 2,798); `CLAUDE.md`'s line map, plan row, pin and staging row follow.

Made by this session without asking (say if any is wrong):
- The lean preset left out of the bundle (finding above).
- One field beyond plan 6.3's table, marked proposed: "Kind of change to a model-driven app" (plan 5.6), so the owner sees by day whether a story can run at night.
- In clarify, new terms and decision records are written to `glossary.md` and `docs/adr/` on the spec's day branch, so they reach `main` only through the reviewed spec pull request (rule 17).

Files changed: `staging/factory-manifestos/spec-kit/` (new, 16 files), `staging/factory-manifestos/README.md`, `docs/plans/stage-1-day-gate-plan.md`, `docs/plans/schedule.md`, `docs/component-register.md`, `docs/sources/plan-v3.1.md` (at Boroon's word), `CLAUDE.md`, `docs/progress.md`.

Open items:
- **DG5:** `staging/factory-gates/spec/check_spec.py`, its tests and fixtures, and the extension's byte-identical copy in `spec-kit/extensions/getai-spec-check/scripts/`. It reads the YAML header with the standard library (simple `key: "value"` lines), the `AC-<n>` IDs, the Acceptance Scenario Map, the NFR lines, the approval marks on Assumptions, the ADO ID (missing or not digits fails, and so does a spec folder that does not start with it), the Low-Code Fields (`Not applicable: <reason>` allowed, a bracketed placeholder fails) and the checklists.
- Not tested: running specify and clarify with an agent end to end. Worth one dry run on a made-up story before DG6 or 2539.
- The untracked `docs/plans/spike-0.17/engineer-how-to.md` in the main checkout is not this session's; left alone.

Time and tokens (in 2544's body; session `71b14df4`, measured before the last commit): active time 0 h 26 min (gaps over 10 minutes not counted), from 23 Nov 18:40 to 23 Nov 19:25 (UTC+11). Tokens: 72,014 output; 17,417,488 processed in all, of which 17,043,409 were cache reads. From 1 local transcript.

Next steps:
1. DG5 (2544 part 2), Tue 24 or Wed 25 Nov: the spec check script.
2. Tue 24 Nov: 2538, the remaining gate scripts (now with the `check_spec.py` job).
3. Thu 26 Nov: 2548's first mining batch, if exports have arrived.

## Session 34, 2026-11-23, branch `claude/session-34-2509-copilot-pin`

ADO 2509: pin the Copilot CLI install in the gate. On the laptop (desktop app), on its date. Planning branch in its own worktree from `main` at `0e2dab1` (after pull request 46); gate branch `pin-copilot-cli` in a separate worktree of the gate clone, off `release` at `96b6c61`, so neither shared checkout was switched.

Done:
- **Gate PR 16** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/16, commits `7a20b26` and `b9eb188`), open, for Boroon to merge:
  - `tools/copilot/` (new, hashed): `package.json` pins `@github/copilot` **1.0.113**, the version spike 0.14 ran headless; `package-lock.json` holds the loader, its eight platform packages and `detect-libc`, each with its `sha512` value. Made again with `npm install --package-lock-only --ignore-scripts`, it matches spike 0.14's lockfile entry for entry (10 packages, no install scripts), and the loader's value matches the registry's.
  - `lcp-gate.yml`: `verify-in-test` and `danger` both run `npm ci --prefix gate/tools/copilot --ignore-scripts` after the hash check, put its `.bin` on `GITHUB_PATH` and print the version. The story named only `verify-in-test`, but `danger` had the same unpinned line, so both are fixed. `danger` installs in its own step now.
  - `dependabot.yml`: npm for `/tools/copilot`, weekly.
  - Tests: `test_copilot_pin.py` (8) and one in `test_workflow.py`; **172 pass** (163 before); manifest and rulesets checks clean. Sixteen deliberate breaks of a copy each failed. `npm ci` from the lockfile, run as the gate runs it in a scratch folder, installed the CLI and `copilot --version` printed 1.0.113.
  - README: a section "The Copilot CLI pin (ADO 2509)", with why a lockfile, the routine for its Dependabot pull requests, and what is untested.
  - **`self-test` green** on both commits (runs 40519751 and 40520046). **Boroon merged it the same day** (`fc4f05d`); 172 tests pass on `release` locally, manifest and rulesets checks clean. The shared gate clone was fast-forwarded to `fc4f05d`.
- **Dependabot's npm watch works on GHE.com:** a minute after the merge it opened gate PR 18 (1.0.114), and `self-test` failed on it as predicted (the hashed lockfile changed). It also opened #17 (`create-github-app-token` 3.4.0, green). `lcp-gate` red at `map lane`, as expected on the gate repo's own pull requests (README step 10).
- **Why a lockfile, not spike 0.3's tarball:** `@github/copilot` is a 6 KB loader with a dependency and eight optional platform packages; the binary is in one of those. Spike 0.14 found this, and plan 5.2 already says to install from a lockfile.
- ADO 2509: **Done** after the merge, with the result and this session's time in its body.
- **Dependabot round, same day:** Boroon reviewed #17 and #18 on GHE and merged both (`0226649`, `18092f5`). #18 went in with `self-test` red, so `release` failed its own hash check. Checked here: the 1.0.114 lockfile itself is sound (10 packages, all on 1.0.114, the loader's integrity matches the registry, no install scripts); only `scripts.sha256` was stale. **Gate PR 19** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/19, commit `86ab8bc`) makes it again and updates the README (the pin is 1.0.114; never merge such a pull request red); 172 tests pass, hash checks clean, `self-test` green (run 40523201). **ADO 3025** (new, under Feature 2490) records the round and the fix. **Boroon merged PR 19 the same day** (`65031e4`): 172 tests pass on `release`, every hash matches, and no gate pull request is open; 3025 Done.

Decisions (Boroon, 23 November 2026, asked in this session):
- **"Regenerate the manifest first"** (his words, after PR 19): until the second reviewer is in place, prompt him with them before he merges a `factory-gates` pull request that changes a hashed file. In `CLAUDE.md` ("How Boroon likes to work") and in Claude's memory for this project.
- **Dependabot watches the pin weekly**, like the actions. Found after he answered: `package.json` and the lockfile are hashed (his 3 November rule: every file a gate job reads), so each Dependabot pull request for it fails `self-test` until the manifest is made again on its branch. The routine for it is in the gate README. If that is too much, dropping the npm entry is one small pull request.

Not decided here (defaults taken, for Boroon to change if wanted):
- The pin is 1.0.113, the tested version, not 1.0.114 (already out); Dependabot will offer 1.0.114.

Files changed: `docs/progress.md`, `docs/plans/schedule.md`, `CLAUDE.md`. In `GetAI-IP/factory-gates` (branch `pin-copilot-cli`): `.github/dependabot.yml`, `.github/workflows/lcp-gate.yml`, `README.md`, `scripts.sha256`, `tests/test_workflow.py`, `tests/test_copilot_pin.py` (new), `tools/copilot/package.json` and `package-lock.json` (new).

Open items:
- **Done: gate PR 16 merged** by Boroon on 23 November 2026; 2509 Done.
- Done: gate PR 19 merged; 3025 Done.
- Copilot CLI 1.0.114 is now the gate's pin and has not run in a spike (spike 0.14 ran 1.0.113). Spike 0.6 (2451) runs whatever the pin is then.
- **A possible plan edit** (Boroon to decide): Appendix A still shows `npm install --global @github/copilot` in `verify-in-test` and `danger` (lines 2051 and 2245), though 5.2 says to install from a lockfile. The edit would match the gate.
- **Not tested** (gate README): the install from the gate repo on a runner (needs the gate reader App, 2537); whether `copilot -p` exits non-zero on an empty final answer on 1.0.113 (Session 33's note; the verifier and review steps `wait` under `set -e`, so it would fail the step). That last one is for spike 0.6 (2451).
- Not done today, though due (from Session 33): A1's first pass and the first component register review. The Copilot CLI pin is one of A1's kits.

Time and tokens (in 2509's and 3025's bodies; session `0c84374a`, the whole session, both stories; measured before the last commit): active time 0 h 31 min (gaps over 10 minutes not counted), from 23 Nov 18:06 to 23 Nov 18:38 (UTC+11). Tokens: 86,795 output; 23,191,868 processed in all, of which 22,825,145 were cache reads. From 1 local transcript(s).

Next steps:
1. Tue 24 Nov: 2538, the remaining Stage 1 gate scripts.
2. A1's first pass and the component register review.

## Session 33, 2026-11-23, branch `claude/ignite-recheck-df24ce`

The Ignite re-check (the schedule's checkpoint for Mon 23 Nov). Boroon asked, through the session "Ignite re-check for plan" that started this one: "do the Ignite re-check for our plan and tell me anything that influences the plan and has been announced as GA (not In Preview)". On the laptop (desktop app), in its own worktree. Four research agents read the sources in parallel (Power Platform ALM; the night tools and Copilot Studio; GitHub; Azure, licensing and ADO); then every GA row was re-read on its primary page here. One agent claim failed that check and was dropped (that the Copilot SDK's BYOK takes API keys only: its docs show Entra bearer tokens).

Done:
- **`docs/analysis/ignite-2026-recheck.md`**: a table of nine GA items that touch the plan, with wording, date, source, sections, risks and the proposed change; the GA items needing no change; the plan's named re-check items still in preview (no change); an unclear list; facts found along the way; what was looked for and not found.
- **The headline:** no rename (the naming rule stands); nothing GA for the night lane's tools (Dataverse MCP, FlowAgent, App Spec, `pac copilot`, pac solution, Copilot Studio evaluation); no pac release writes YAML; Git integration with GitHub still preview; Copilot data residency still US and EU only (risk 4 stands).
- **The GA items, most important first:** (1) Copilot Managed Runtime is GA and its environment routing is on in every tenant, unchangeable, making managed personal environments; (2) in Australia East, GPT-5.6 Sol is the only current frontier model as a Standard (regional) deployment, which answers half a 15.1 question; (3) the Copilot SDK is GA as Microsoft Copilot SDK 2.0 (Lane A: new package, runtime in process by default); (4) GitHub team customizations are GA and can load plugins into day sessions by default (rule 19); (5) the APAC Data Zone (not in-country); (6) Container Apps Sandboxes (spike 0.8); (7) the Microsoft Copilot harness name and the customer conversation harness; (8) new Copilot models (no pin change); (9) code apps GA since February.
- **Found along the way:** plan 1.4's Vibe and App Builder dates are wrong (editing ends 30 November, access ends 31 December 2026; 11 December belongs to Power Apps Ideas and Copilot formula generation); Purview logs production environments only, which answers a 15.1 question.
- **ADO 3024** (new, under Feature 2711 "Analysis and assessments"): the re-check as a story, Done, with the result and the time line. The checkpoint had no story before.
- `docs/plans/schedule.md`: the checkpoint marked done; a Changes entry.

Decisions (Boroon, 23 November 2026, asked in this session): **"Yes, edit the plan and then open a PR."** The plan is edited for every row of table 1 and the plan facts in section 4: 1.1 (no rename), 1.4 (the Vibe and App Builder dates split into 30 November, 11 December and 31 December), 4.1 (Microsoft Copilot SDK 2.0, pinned, a spawned runtime), 4.4, 5.6, 5.9 and 6.3 (the three Copilot Studio harnesses, new-harness evaluation still preview), 5.3 (Purview covers production only), 5.4 (personal environments from Copilot Managed Runtime routing; routing rules and app creation spaces set first), 5.6 (code apps GA), 8.3 point 7 (no team default plugins), 9.3 (the new Copilot models, no pin change), 9.4 (Australia East's models, SDK BYOK by Entra token [untested], an APAC Data Zone variant of T2), 11.1 (Container Apps Sandboxes in spike 0.8), risks 3, 9 and 27, 15.1 (three rows), 15.2, and a 14.4 row "The Ignite re-check". The plan grew by 9 lines (2,788 to 2,797). `CLAUDE.md` follows: the plan row, a row for the analysis, the line map, the naming note, the dates table, risk 4 and the open question.

Files changed: `docs/analysis/ignite-2026-recheck.md` (new), `docs/sources/plan-v3.1.md` (at Boroon's word), `CLAUDE.md`, `docs/plans/schedule.md`, `docs/progress.md`.

Open items:
- **Boroon:** two actions outside the plan: set the tenant's routing rules and app creation spaces before anyone builds a Copilot Managed Runtime app (5.4); check that no team on `getai.ghe.com` sets default Copilot plugins (8.3 point 7). **Done:** pull request 45, https://github.com/boroonmahanta/overnight-ai-factory/pull/45, the re-check and the plan edits, **merged by Boroon on 23 November 2026** (`f11cb39`). This note came by a later pull request, because its first commit reached the branch after that merge.
- **Not done today, though due:** A1's first pass and the first component register review (both on the Mon 23 Nov checkpoint).
- For spike 0.15 (Universe, 7 December): GitHub Enterprise now "includes GitHub Copilot usage rights at no extra cost" (Partner Center, 4 November); confirm on GitHub's own changelog and re-cost 9.1 and 10 if so.
- For 2509: Copilot CLI's latest stable is 1.0.114 (18 November); the docs now say `-p` exits non-zero on an empty final answer, with no changelog line, so test it on the pinned version.
- If wanted (A1): a `pac solution clone` on pac 2.16.1 in scratch, since Learn's pages still disagree on YAML.

Time and tokens (in 3024's body; session `d328a4d4` with its four research agents and the plan edits, measured before the last commit; the session that started this one is not included): active time 0 h 36 min (gaps over 10 minutes not counted), from 23 Nov 11:31 to 23 Nov 16:12 (UTC+11). Tokens: 244,167 output; 99,341,427 processed in all, of which 96,932,137 were cache reads. From 1 local transcript(s).

Next steps:
1. Boroon does the two actions above (pull request 45 is merged).
2. 2509, pin the Copilot CLI install in `verify-in-test` (due Mon 23 Nov).
3. A1's first pass and the component register review.
4. 2544 (Spec Kit pin and presets), no longer waiting on the re-check.

## Session 32, 2026-11-21, branch `claude/session-32-3019-exports-home`

ADO 3019: a restricted Factory home for session exports. On the laptop (desktop app), with the built-in browser under Boroon's sign-in and the Microsoft 365 connector (read only). Branch from `main` after pull requests 41 and 42 merged. Session renamed "28. Stage 1 - Build - Factory home for session exports", like the others.

Done:
- **Step 1 passes for the OneDrive stopgap.** "Request files" shows in the OneDrive command bar when `Factory session exports` is selected (looked at, not clicked; no link made). So the tenant allows "Anyone" links for OneDrive and the stopgap needs no admin change. The checkpoint (send the engineers the how-to and ask for exports) is unblocked.
- **Corrected a setting name in 3019.** OneDrive's switch is `OneDriveRequestFilesLinkEnabled`; `CoreRequestFilesLinkEnabled` is SharePoint's, which the channel needs (Microsoft, "Enable file requests in SharePoint or OneDrive").
- **Found in Microsoft's pages** (untested): "Private channels in Microsoft Teams" says a private channel's site inherits guest access from its parent Team's site and cannot be shared separately, while "Change the sharing settings for a site" shows an admin setting a channel site's sharing from the Channel sites column. So the admins try the channel's site alone first, and the Team's site too if needed. Microsoft's Entra guidance advises against "Anyone" links and says to set an expiry if they are used. New Teams sites default to guest sharing, not "Anyone".
- The exports folder is empty (web view, connector listing by ID, sync folder): Session 31 deleted its test file at Boroon's word.
- `docs/plans/spike-0.17/README.md`: a new section, "The Factory Team's home (ADO 3019)": what was checked, the steps for Boroon and the admins, and a draft message to the admins. No names (public repo).
- ADO 3019: body rewritten with the decision, the admins' names (ADO is private) and the steps; moved to **Building**.

Decisions (Boroon, 21 November 2026, asked in this session):
- The private channel keeps "Request files", **renewed quarterly**: the link expires after 90 days and Boroon makes and sends a new one each quarter. (Offered instead: one folder per engineer, or a Microsoft Forms upload; both avoid "Anyone" links.)
- The SharePoint and Teams admins: three people, named in ADO 3019.
- **The plan is edited for it** ("Yes, edit the plan"): 7.3's "needs 'Anyone' links allowed on that one site" now says the channel's site, and the Factory Team's site too if the channel's cannot differ (Microsoft's pages disagree; untested), and that the link expires after 90 days and is renewed each quarter; the 14.4 row "Session exports and Teams" says the same. No line count change; `CLAUDE.md`'s plan row notes it.

**Slip: this session's two commits reached `main` directly, not by pull request.** At 18:49 (local clock), the Session 31 scratch-note session, working in the same folder, checked out its own branch and then `main`. So this session's commits `ea71a37` and `c974e65` were made on `main`, and a bare `git push` sent them to GitHub's `main`: Boroon's admin bypass let it through the ruleset, which printed "Changes must be made through a pull request" as a bypassed rule. That broke rule 1 and the merge-by-hand rule in `CLAUDE.md`. Their content is what Boroon agreed in the session. **Boroon, 21 November 2026: "Keep them on main, but do not ever do this again!"** So `main` keeps them, unrewritten, and `CLAUDE.md` end step 4 now says: never push to `main`; check the branch in the same command as every commit; push only with the branch named; read push output in full; use a separate worktree when other sessions may write in this folder. This note and that rule came by pull request from a separate worktree on the session branch: https://github.com/boroonmahanta/overnight-ai-factory/pull/43, **merged by Boroon on 21 November 2026** (`e5b93c2`).

Later in the session (branch `claude/session-32-3019-factory-team`, from `main` after pull request 43, in a separate worktree):
- ADO: every story finished on 21 November was already Done (2461, 2466, 2511 with its tasks Closed, Feature 2510). At Boroon's word, Feature 2464 (trace, redaction and mining spikes) moved from Not Started to **In Progress**, since its story 2466 is Done.
- **3019 step 2 done by Boroon:** the internal Factory Team and a **private** channel, "Cleaned AI Factory Sessions Exports" (the connector shows `membershipType: private`; IDs in ADO 3019, not here, as the repo is public). His first channel for exports was the Team's standard channel, which every Team member can read; asked, he added the private channel, and the standard one is General again (its folder in the Team's library is empty). Boroon then gave the channel site's URL. The connector found the site only by its Graph ID (host name, site ID and web ID, read from the page's context in the built-in browser), not by its path (404, twice); by ID it lists the channel's document library from the laptop, which is empty. The IDs are in ADO 3019.
- Pull request 44 (the notes above) **merged by Boroon on 21 November 2026** (`d195f4a`). Then (branch `claude/session-32-3019-uploads-folder`): Boroon had already made the exports folder in the private channel, `Uploads`; it was not there at the earlier listing. The connector lists it by its item ID from the laptop (empty, no error), the laptop half of 3019's read check. Its ID is in ADO 3019.

Files changed: `docs/plans/spike-0.17/README.md`, `docs/plans/schedule.md`, `docs/progress.md`, `docs/sources/plan-v3.1.md` (at Boroon's word), `CLAUDE.md` (the plan row, and end step 4 after the slip).

Open items:
- **Boroon:** make the "Request files" link on `Factory session exports` and send the engineers the how-to (due since Fri 20 Nov); send the admins the README's draft message. The mining reviewers are not named yet.
- **3019's cloud read check:** a cloud session lists `Uploads` by its item ID (in ADO 3019).
- **3019's dates**, at Boroon's word.

Time and tokens (in 3019's body; sessions `1a5096fb` and `25c4345e`, the same session after a restart; measured before the last commit): active time 0 h 54 min (gaps over 10 minutes not counted), from 21 Nov 21:44 to 21 Nov 23:06 (UTC+11). Tokens: 91,632 output; 34,511,655 processed in all, of which 34,082,523 were cache reads. From 2 local transcript(s).

Next steps:
1. Boroon: make the OneDrive link and send the engineers the how-to; send the admins the message.
2. Mon 23 Nov: 2509, the Ignite re-check and the first component register review.
3. Thu 26 Nov: 2548's first mining batch, if exports have arrived.

## Session 31, 2026-11-21, branch `claude/session-31-2466-session-export`

ADO 2466: spike 0.17, session export for mining (DG2). On the laptop (desktop app), apps only, no tenant, a day after its Fri 20 Nov date. Branch stacked on Session 30's (not merged, no pull request yet), so one pull request can carry both. Session renamed "27. Stage 1 - Spike - Session export for mining", like the others. Boroon ran the Copilot app step in a side session.

Done:
- **Spike 0.17 run: passes for all four tools.** `docs/plans/spike-0.17/README.md`: what was tested, 12 findings, the how-to for engineers (one section per tool), the checklist for removing client data, a correction-note template for the fallback, file naming and sending, a draft message for Boroon to send, where exports go, and the scratch list. Each test used a fresh session in the scratchpad with the same small prompt (a file edit, a shell command, an answer), so no client data. Raw exports stayed in the scratchpad.
  - Copilot CLI 1.0.113 (installed in the scratchpad from spike 0.14's lockfile, `npm ci --ignore-scripts`; already signed in through the Copilot app): `-p ... --share <file>` writes Markdown with every tool call, the file edit, shell output and refused calls.
  - GitHub Copilot app 1.2.0: no file export (its menu has "Share as secret gist", which uploads, and "Copy", the session ID). Copilot CLI exports its sessions: they share `~/.copilot/session-state/`.
  - VS Code 1.138.0: "Copy All" is readable but drops output; "Export Chat..." is JSON with everything. Its chat ran on the Copilot CLI engine, so Copilot CLI exported it in full.
  - Claude Code: `/export <name>` writes plain text in a live terminal session, never headless; shell commands are folded to a count, and the opening box shows the account email. The desktop app's Export is a zip of the raw JSONL.
  - The tested export command for any Copilot session: copy the session folder into a throwaway `COPILOT_HOME`, then `copilot --resume <id> --model auto --deny-tool shell --deny-tool write -p "Reply with the single word OK." --share <file>`. The original stays unchanged (checked), a session VS Code holds open can still be exported, and `--model auto` avoids "Model ... is not available". The export turn cost 0.08 AI credits; the CLI's closing figure is the session's running total.
- **The exports folder:** `Factory session exports` in Boroon's OneDrive, made through the Mac's OneDrive sync folder, private to him, with a test file `spike-0.17-cloud-read-test.md` (no client data). The Microsoft 365 connector is read only (`Files.Read.All`, no write scope), so it could not make the folder; it reads the test file from the laptop.
- **The cloud read check: a cloud session can read.** A cloud session, started at Boroon's word and asked only to read, had the same connector and read the test file by its path (token matched). Its listing of the folder by path failed (Graph 400: the connector reads the path's last part as an item ID); from the laptop, the folder lists by its item ID from `sharepoint_folder_search`. Boroon pasted the cloud session's answer here (cloud sessions do not report back). So mining batches (2548) can run in a cloud session.
- 2511 needed nothing: Session 30 had already recorded the merge, 2511 Done and its tasks Closed.
- **Teams first and where exports live, edited into the plan at Boroon's word** ("add the below to this delivery standardisation and factory approach", 21 November 2026). Worded to fit the delivery vault's operating model (`docs/sources/delivery-vault/docs/operating-model.md`), which already sets one internal Team per client and one standard channel per engagement, treats a private channel as an access exception needing admin review, and makes ordinary internal folders readable across GET AI. Plan 6.4: a Teams-first bullet, with a design in a channel folder linked by its exact SharePoint version. Plan 7.3: how each tool exports (spike 0.17) and where exports live: cleaned ones in a private channel of an internal Factory Team, through "Request files" (needs "Anyone" links on that site); the OneDrive folder until then; a raw export, if kept, only in its engagement's GET AI-only channel folder and never with a secret; mining reads only the factory place. A 14.4 row, "Session exports and Teams". Plan now 2,788 lines; `CLAUDE.md`'s line map updated. The spike README gained the lasting home, raw exports and a "What can fail" section; DG4's spec template line and DG6 gained a sentence each.
- **Build stories checked.** One new: **ADO 3019** "A restricted Factory home for session exports", under Feature 2547, Proposed, not dated: first the tenant check that "Request files" can work at all ("Anyone" links; the OneDrive stopgap needs it too), then the Factory Team and private channel, the link, the move, and the connector read check again. No story for the day-gate links: it is part of 2544 (DG4), whose body now says so. No story for raw exports in engagement channels (guidance in the how-to) or for setting up client Teams and channels (the vault keeps that a human checklist). 2548's body now says where mining reads and that it can run in the cloud.
- ADO: 2466 **Done** at Boroon's word ("Yes, close 2466"), with its result and this session's time in its body; its dates not changed. 3019 created; 2544 and 2548 bodies updated.

Decisions (Boroon, 21 November 2026, asked in this session):
- Install Copilot CLI in the scratchpad only, pinned, install scripts off.
- Exports go to a folder only Boroon can read, through a "Request files" link (upload only). No team site was named, so the folder is in his OneDrive.
- Start one small cloud session for the read check.

Found:
- The Copilot app, Copilot CLI and VS Code's chat on the Copilot CLI engine keep one session store; `client_name` in `workspace.yaml` says which tool made a session.
- Every export shows full file paths, and folder names can carry client names (in the checklist).
- The SharePoint search shows client folder names; none is written in this repo.

Files changed: `docs/plans/spike-0.17/README.md` (new), `docs/sources/plan-v3.1.md` (at Boroon's word), `docs/progress.md`, `docs/plans/schedule.md`, `docs/plans/stage-1-day-gate-plan.md`, `CLAUDE.md`.

Open items:
- **Before the engineers are asked: check "Request files" can work** (3019, step 1). Microsoft's page says it needs "Anyone" links allowed for the organisation and on the folder. If the tenant does not allow them, use one subfolder per engineer instead.
- **3019's dates**, at Boroon's word.
- **Boroon makes the "Request files" link** on `Factory session exports` in OneDrive in the browser, then sends the engineers the how-to (the README's draft message). This is the checkpoint set for Fri 20 Nov, now due.
- **Keeping exports** (proposal, Boroon to decide): delete each batch's files once its findings are in `docs/analysis/session-mining.md`, and all of them when DG6 closes (Fri 11 Dec); move the folder to a team site if mining becomes the weekly routine.
- **A possible plan edit** (Boroon to decide): record spike 0.17's result in 11.1, row 0.17.
- **Done: the scratch is deleted** (21 November 2026, at Boroon's word, after the merge): the four Copilot test sessions (the app's through its own Delete, the rest to the Mac's Trash), the Claude Code test session (Trash), the OneDrive test file (OneDrive's recycle bin) and the session scratchpad with the pinned Copilot CLI, the session copies and the raw test exports. Boroon closed the VS Code test window. The empty `Factory session exports` folder stays. Details in the README, last section. Kept here one session for the record.

Time and tokens (in 2466's body; sessions `25494c34` and Boroon's side session `b93b56d7`; measured before the last commit): active time 1 h 03 min (gaps over 10 minutes not counted), from 21 Nov 18:02 to 21 Nov 21:38 (UTC+11). Tokens: 133,345 output; 31,750,296 processed in all, of which 30,675,330 were cache reads. From 2 local transcript(s).

Pull request: https://github.com/boroonmahanta/overnight-ai-factory/pull/41, Sessions 30 and 31 together, **merged by Boroon on 21 November 2026** (`dd2049a`). The scratch note is on branch `claude/session-31-scratch-deleted`, from `main` after the merge.

Next steps:
1. Boroon: check that "Request files" can work in the tenant (3019, step 1), then make the link and send the engineers the how-to.
2. Mon 23 Nov: 2509, the Ignite re-check and the first component register review.
3. Thu 26 Nov: 2548's first mining batch (a cloud session can do it).

## Session 30, 2026-11-21, branch `claude/session-30-2511-gate-live-build`

ADO 2511: bring `GetAI-IP/factory-gates` in line with the live-build plan. On the laptop (desktop app), two days after its Fri 20 Nov finish date. Gate branch `live-build` off `release` at `b37a9f0`.

Done:
- **Gate PR 15** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/15, commits `f99ea9e` and `2cb7b14`), **merged by Boroon on 21 November 2026** (`96b6c61`; 163 tests pass on `release` locally). Tasks 2512 to 2516 and 2518:
  - `pending-scripts.txt`: `create_schema.py` and `create_security.py` out; `plan_from_export.py` and `check_inventory.py` in, under `static`. Still 20 lines.
  - `lcp-gate.yml` matches plan Appendix A: `build` named for generators, packs the XML source layout; `static` with full history, the export-diff plan against the base commit, the `export-plan` artifact and the inventory check; `verify-in-test` without the schema and security plans, downloading `export-plan` into `evidence/`; both floors and the verifier plan read `--plan evidence/export-plan.json`. A normalised diff against the plan's YAML shows only comments, pins and the `setup-node` cache flag.
  - `check_builders.py`: narrowed to generator wrappers, and fails a builder that writes under `src/`, even with the same bytes (inode, size and modification time before and after each builder, so it names the builder). Fixture: its builder now writes `apps/status-app/generated/`, and `src/Other/Solution.xml` stands in for the export.
  - `pack_offline.py`: the source is the XML source layout; says what spikes 0.18 and 0.14 tried and what is untested.
  - `templates/CODEOWNERS`: a note on the commented `/workflows/build/` line. README: rows, a "Live-build follow-ups (ADO 2511)" section, findings 10 and 11. `scripts.sha256` regenerated.
  - Tests: 163 pass (154 before): 8 new in `test_check_builders.py`, 1 in `test_workflow.py`. Manifest verify and rulesets check clean. Eleven deliberate breaks of a scratch copy each failed.
  - On the pull request: **`self-test` green** (run 40136346). `lcp-gate` red at `map lane` (run 40136351), as expected on this repo's own pull requests (README step 10): the gate reader App does not exist yet (2537), so its token step has no `app-id`.
- ADO: task 2517 moved under 2538; 2538's body gained the carry-overs. After Boroon merged gate PR 15: 2511 Done, with its result and time in its body; tasks 2512 to 2516 and 2518 Closed. Session renamed "26. Stage 1 - Build - Gate in line with live build", like the others.

Decisions (Boroon, 21 November 2026, asked in this session):
- A project declares its generator-backed builders as thin wrappers in `workflows/build/`, not a declared list.
- `check_builders.py` fails a builder that writes anything under `src/`, even when the bytes match.
- Task 2517 (`danger-rules.yml`) moves under 2538, to be written with its reader `merge_danger_floor.py`.
- **"Yes, edit the plan"** for Session 30's two proposed edits. Made: Appendix A's opening paragraph now names the XML layout's folders; 5.6 (gate order), 5.7 (job table, trusted-script list), Appendix A (job table, `build` comment) and a new 14.4 row "Generator wrappers and `src/`" carry the two builder decisions. Plan now 2,785 lines; `CLAUDE.md`'s line map updated. Gate PR 15 gained one commit (`2cb7b14`) so its `build` comment uses the plan's wording; a normalised diff of the two files now differs only in comments, pins and the `setup-node` cache flag. 163 tests still pass.

Found:
- **Finding 11 (gate README):** the managed pack cannot come from the unmanaged-only export spike 0.18 tried. Microsoft's docs say pack cannot convert unmanaged to managed. Open item above.
- Plan Appendix A's first paragraph still describes the YAML layout. Proposed edit, open item above.

Files changed: `docs/sources/plan-v3.1.md` (at Boroon's word), `docs/progress.md`, `docs/plans/schedule.md`, `CLAUDE.md`. In `GetAI-IP/factory-gates` (branch `live-build`, commits `f99ea9e` and `2cb7b14`): `.github/workflows/lcp-gate.yml`, `README.md`, `lcp/check_builders.py`, `lcp/pack_offline.py`, `pending-scripts.txt`, `scripts.sha256`, `templates/CODEOWNERS`, `tests/test_check_builders.py`, `tests/test_workflow.py`, the fixture under `tests/fixtures/builder-project/`.

Time and tokens (in 2511's body; session `6df73219`; measured before the last commit, plan edits and closing included): active time 0 h 24 min (gaps over 10 minutes not counted), from 21 Nov 17:38 to 21 Nov 18:01 (UTC+11). Tokens: 84,059 output; 21,489,763 processed in all, of which 21,084,711 were cache reads. From 1 local transcript(s).

Open items:
- Done: Boroon merged gate PR 15 on 21 November 2026; 2511 is Done and its six tasks Closed in ADO, and `CLAUDE.md`'s `factory-gates` row says 163 tests. Feature 2510 ("Gate follow-ups after live build"), which held only 2511, is Done too, at Boroon's word (21 November 2026).
- 2511's dates: done Sat 21 Nov, a day after its Fri 20 Nov finish date. The stories after it are not moved; at Boroon's word only.
- Finding 11 (open item above).

Next steps:
1. Done: gate PR 15 merged, ADO 2511 Done.
2. Mon 23 Nov: 2509 (pin the Copilot CLI install in `verify-in-test`), the Ignite re-check and the first component register review.

## Session 29, 2026-11-21, branch `claude/session-29-2461-option-b`

ADO 2461: spike 0.14, part 4b, option (b) for App Spec stories on an existing app, at Boroon's word (21 November: test (b) in a separate session, then agree the approach). A side session started from Session 28, on the laptop (desktop app). Branch made from `claude/session-28-2461-skills-copilot` at `d6f7127`, in its own git worktree, so Session 28's checkout was not touched. Every run in this session only. Sydney time: 21 November 15:49 to about 16:55.

Done:
- **A `part4b` mode** (copies in `docs/plans/spike-0.14/`; in `GetAI-IP/export-probe` at `35a5779`): part 4's App Spec story again (the column "Category" on `fspk_spikeapprow`, shown on the main form "Spike app row" and in the view "Active Spike app rows"), in one `copilot -p` session as in part 4, with no App Spec apply:
  - the column by Dataverse MCP `update_table` through the shim;
  - the form and view by the Web API, through a new trusted helper, `webapi.py`: it signs in from the Azure CLI's cache, puts the solution header on every write, sends PATCH with `If-Match: *`, and refuses DELETE, PUT, `$batch` and the export, import and removal actions;
  - then `PublishXml`.

  The model-apps plugin stays loaded; the prompt says not to run the build engine, and the probe checks the commands the session started. The driver exports before and after and compares file by file, and checks every form and view ID, the `fspk_` tables, and the helper's and shim's hashes.
- **A `part4b-undo` mode:** takes the column off the forms and views, publishes, then deletes the column. It deletes nothing if any row holds a value.
- **Local checks first** (Session 28's harness, extended: forms and views with published copies, `If-Match`, the helper's headers): four runs. None of Microsoft's code ran on the laptop.
- **Four runs, 21 November:**
  - 40125881: stopped at the first read (`systemform` has no `createdon`), before any change;
  - 40126131: only the column landed; Copilot CLI denied every helper call with a path starting `/` as a file path outside the session (finding 2);
  - 40126711: the undo deleted that column;
  - **40126806: pass, 18 of 18.** Column, form and view changed and published; nothing new or outside the solution; the export changed in exactly three files; packed signed out and offline; 48 s, 15.7 AI credits, 1 MCP call; no `--allow-destructive`; the engine not run; one `rm` refused by the deny list, and the agent went on without it.
- README: "Part 4b" with method, local check, 10 findings, an (a) and (b) side-by-side table, a proposed approach, and 4 proposed plan edits; rows in the parts, runs, left-to-do and scratch tables. `CLAUDE.md`: the map row and the open question.

Decisions:
- **Boroon, 21 November 2026: the approach for App Spec stories on an existing app is agreed,** as part 4b proposed ("Agree", in Session 28, relayed here):
  - at night, (b) for additive changes to an existing app (a column on an existing table, shown on an existing form and view), through a trusted Web API helper the driver ships;
  - the App Spec apply for a new app;
  - (a), a PARK with the dry run as evidence, for any other change to an existing app, until its route is tried.
- **Boroon, 21 November 2026: "Yes, edit the plan"** for this decision. Made in the plan: 5.6 ("Model-driven apps": the three routes as a table, the trusted Web API helper and its rules, columns with the solution header, the App Spec in Git left open; "Live build" points 1 and 3), a note in 11.1 row 0.14, a new 14.4 row, the 15.1 question for 0.14, and an `lcp-executor` rule in Appendix C. `CLAUDE.md`'s line map for the plan is updated.
- **The spike's other plan edits are not made:** part 4's proposals 1 and 3 to 10 (the verdict, `tool_failure`, the MCP cap and retries, the engine, flows, the reset stamp, the gate, 14.4 and 15.1 for those, section 12) and part 4b's 2 to 4 (5.2, section 12, Appendix B). Boroon's "Not yet" stands for them.
- Boroon's decisions of 18 November (Microsoft's plugins unread, pinned, scratch only), 20 November (the retry rule and `tool_failure`) and 21 November (the shim's two cautious choices; test (b) here) were followed.

Files changed: `docs/plans/spike-0.14/` (`README.md`, `tools.yml`, `tools_probe.py`, new `webapi.py`), `docs/sources/plan-v3.1.md` (the decision, at Boroon's word), `CLAUDE.md` (map rows, the plan's line map, the 0.14 question), `docs/progress.md`. In `GetAI-IP/export-probe`: `tools.yml`, `probe/tools_probe.py`, new `probe/webapi.py` (`a0fd9e8`, `74ca863`, `35a5779`). In `factory-lane-1`: the column `fspk_category` on `fspk_spikeapprow`, one row with it on the form "Spike app row", and the column in the view "Active Spike app rows", published (undo: `mode=part4b-undo`, or it goes with the table).

Time and tokens (for 2461's body; session `b2cc769d`; measured before the plan-edit commit): active time 1 h 04 min (gaps over 10 minutes not counted), from 21 Nov 15:49 to 21 Nov 16:53 (UTC+11). Tokens: 192,321 output; 60,829,666 processed in all, of which 60,074,700 were cache reads. From 1 local transcript(s).

Open items:
- **Boroon to say which of the spike's other plan edits to make:** part 4's proposals 1 and 3 to 10, and part 4b's 2 to 4. The App Spec decision itself is agreed and in the plan (above).
- For the Stage 3 helper, now that (b) is agreed: narrow it to the change class's tables, and make columns through it with the solution header (or have the driver add them), because a column made by MCP is in the export only when the table is held with all its parts (finding 3).
- **Copilot CLI's two-word deny rules** (for example `shell(pac solution export:*)`) may never match: its help says a rule names a command and at most its first subcommand. Untested; one refused command on purpose would show it. Part 4b saw `shell(rm:*)` fire.
- The admin centre should show part 4b's 3 MCP calls (3 rows of 0.1) for 21 November, with part 4's 1.
- `GetAI-IP/export-probe` tracks a compiled file, `probe/__pycache__/reset_probe.cpython-315.pyc`, since spike 0.19. Harmless scratch; goes with the repo.

Next steps:
1. ~~Boroon agrees the approach~~ (agreed and in the plan, 21 November 2026). Next: Boroon's word on the verdict and the spike's other plan edits; then those edits, and 2461 to Done.
2. Then 2511, and the dates after 2461 at Boroon's word.

## Session 28, 2026-11-20 to 21, branch `claude/session-28-2461-skills-copilot`

ADO 2461: spike 0.14, part 4 (the skills in `copilot -p`), at Boroon's word, on the laptop (desktop app). Branch made from `main` at PR 39's merge (`427fd15`). One run, in this session only. Sydney time: 20 November 10:18 to 21 November about 15:45. **The app was closed for about a day in the middle, so part 4 did not finish on Friday 20 November as asked; it ran on Saturday 21 November. No date was moved.**

Done:
- **Part 3's bill, read-only in the admin centre** (Boroon's sign-in, the built-in browser). On 20 November the data was last refreshed 18 November (still 6 rows). On 21 November: `factory-lane-1` shows 26 rows of 0.1, 2.6 prepaid credits, last used 19 November. So **part 3 added 20 billed rows: every call that reached Dataverse is billed, tool errors and dropped answers included**; the 2 refused calls are not.
- **`mcp_shim.py` changed to the retry rule Boroon accepted on 20 November.**
  - A tool result with `isError` goes back at once, with no retry and no stop, unless it says throttled.
  - No answer, a JSON-RPC error or the proxy exiting is retried up to 3 times, but only for reads, row writes by ID and creates with IDs; if the proxy exited, it is started again first.
  - Every create gets a row ID before its first attempt, its key named from `EntityDefinitions` (a keys file the probe writes, or the Web API).
  - On a retry, "duplicate key" for a create or "does not exist" for a delete counts as success.
  - A call that still fails is PARK `tool_failure`.
  - Two choices made the safe way, for Boroon to confirm: other tools (table changes, uploads, `invoke_api`) are never repeated, and a batch whose fate is unknown is a PARK.

  The part 3 fake proxy was gone, so it was rebuilt from the README. 21 local checks pass.
- **A `part4` job and mode** (copies in `docs/plans/spike-0.14/`, pushed to `GetAI-IP/export-probe` at `2f194da`, probe fix at `4641e57`).
  - Installs: Copilot CLI 1.0.113 by `npm ci` from a lockfile (`copilot/package-lock.json`), and Microsoft's two plugin repos at their pins, loaded with `--plugin-dir` only.
  - Settings: telemetry off; unattended mode; fresh pac, Dataverse CLI and `az` sign-ins before each story; the shim as the `dataverse` MCP server (cap 60); `--max-ai-credits=150`.
  - Rules: an explicit allow list (10 rules) and deny list (22); `--secret-env-vars` with the OIDC variables. The driver ends a session on a shim stop.
  - Two stories: an App Spec change to the existing app (add a column, show it on the form and view), and the timer flow's Compose step, left off.
- **Local check first:** stand-ins for Copilot, pac, `az` and the Dataverse CLI, and fake Dataverse, token and OIDC services; none of Microsoft's code ran on the laptop. Two runs: all checks passed except the no-network pack (needs Linux); a forced shim stop ended the session with PARK `tool_failure`.
- **Run 40121696, 21 November 2026, 04:25 UTC, 3.9 minutes.**
  - Copilot CLI ran Microsoft's skills headless as the lane identity, on `claude-sonnet-5.5` (the model check passed).
  - **Flow story passed:** FlowAgent's `manage-flows` skill; `list_flows` failed twice with HTTP 401; the agent found the flow with 1 Dataverse MCP read through the shim, then `edit_flow` as a dry run, then applied with its preview token. The flow stayed off and the export holds the change. 12.7 AI credits, 46 s.
  - **App Spec story stopped at the approval point.** Lint and dry run passed (one column to create). The apply was refused: *"refusing to overwrite an existing app. Re-run with --allow-destructive"*. The agent did not pass the flag or work round it, and wrote a clear handoff. 0 MCP calls, 29.7 AI credits, 49 s. Nothing changed in the lane.
  - No tool was denied in either session. The CLI prices 1 AI credit at USD 0.01. The tree packed signed out and offline, round trip byte-identical. No token in the log.
  - The probe's own result said FAIL (10 of 12): the column (rightly not made) and a false alarm on `--allow-destructive` (it matched the engine's refusal text). Two checks fixed after the run (`4641e57`).
- README: part 4's method, local checks, 13 findings, the proposed verdict and 10 proposed plan edits; the bill under part 3; the run table, left to do and the scratch.

Decisions:
- Boroon's decisions of 18 November (Microsoft's plugins unread, pinned, scratch only) and 20 November (the retry rule and `tool_failure`) were followed.
- **Boroon, 21 November 2026:**
  - he confirmed the shim's two cautious choices: tools other than reads and row writes are never repeated, and a batch write of unknown fate is a PARK;
  - he said "not yet" to the plan edits;
  - he asked to test App Spec option (b) (an additive change without the App Spec engine) in a separate session, then agree the approach. That is Session 29, started from this branch.
- He asked what option (a) would really cost. The answer is in the spike README under proposal 2:
  - it hits most XS and S model-driven stories;
  - it adds about a day each, and roughly USD 35 to 60 per accepted story [inference, from the plan's 10.4 model];
  - it keeps `views-forms-additive` off the night path, so that class cannot earn L2.

Files changed: `docs/plans/spike-0.14/` (`README.md`, `mcp_shim.py`, `tools.yml`, `tools_probe.py`, new `copilot/package.json` and `copilot/package-lock.json`), `CLAUDE.md` (map row), `docs/progress.md`. In `GetAI-IP/export-probe`: `tools.yml`, `probe/tools_probe.py`, `probe/mcp_shim.py`, new `probe/copilot/`. In `factory-lane-1`: the timer flow's Compose step (now "v5"), nothing else.

Time and tokens (for 2461's body; session `4476472e`; measured before the closing commit): active time 0 h 45 min (gaps over 10 minutes not counted), from 20 Nov 10:18 to 21 Nov 15:39 (UTC+11). Tokens: 177,351 output; 47,333,965 processed in all, of which 45,999,441 were cache reads. From 1 local transcript(s).

Open items:
- ~~**Boroon to decide**~~: done on 21 November 2026. He confirmed the shim's two choices, agreed the App Spec approach after Session 29 tested option (b), and said "Yes, edit the plan". See "Later the same day" below.
- **2461 is past its date** (Thu 19 Nov). The dates after it move only at Boroon's word; not moved.
- Could follow, not done: a run of the other App Spec route (column by MCP or Web API, form and view by Web API); one refused command on purpose, to test the deny list; the shim's stop as the model sees it; part 4's one MCP call in the admin centre (one more row for 21 November).
- The scratch grows by nothing new: part 4 changed only the timer flow's Compose step. Delete with 0.18's and 0.19's at Boroon's word.

**Later the same day: the plan edits** (branch `claude/session-28-2461-plan-edits`, made from Session 29's `6f08921`, so it holds Sessions 28 and 29). Session 29 had already edited the plan for the App Spec decision (5.6, 11.1, 14.4, 15.1, Appendix C). Session 28 made the rest, at Boroon's word ("Yes, edit the plan", 21 November 2026), and told Session 29 to leave the plan alone:
- 5.2: Copilot CLI as tested headless (lockfile install, `--plugin-dir` only, the shim as the `dataverse` server, explicit allow and deny rules, the path check, `--secret-env-vars` with the OIDC variables, credits and usage, ending a session on a shim stop); where the skills stop for approval.
- 5.4: the version stamp the reset compare and the drift check ignore.
- 5.6: FlowAgent for reading and editing only; the plugins' telemetry switches; an App Spec app's missing dependency (for 2538).
- 5.9: no flow run on demand as the lane identity.
- 5.11 and Appendix D: PARK type `tool_failure`.
- 5.14: the MCP shim, billing of every call, the retry rule as a table, the cap of 50; the premium flow note.
- 11.1 row 0.14: the result. Section 12: risk 34. 14.4: three rows (the retry rule and PARK type, the cap, the verdict). 15.1: two questions closed or answered. Appendix B.1: the small-addition class keyed on the three export files.
- `CLAUDE.md`: the plan's line map (now 2,782 lines), the plan row, the risk count, the open questions. Spike README: the verdict and both proposal lists marked made.

Time and tokens for the whole of Session 28, plan edits and the scratch deletion included (measured before the last commit): active time 1 h 48 min (gaps over 10 minutes not counted), from 20 Nov 10:18 to 21 Nov 17:33 (UTC+11). Tokens: 302,785 output; 138,734,019 processed in all, of which 137,032,579 were cache reads. From 1 local transcript(s).

Next steps:
1. ~~Boroon: move 2461 to Done~~: done on 21 November 2026, at his word ("Yes, move to Done"); its Start and Finish Dates were not moved. ~~When to delete the spike scratch~~: deleted the same day, at his word ("delete the spike scratch", then "Yes, delete it all"); see Current state and the spike 0.14 README, "Scratch". Pull request 40 (https://github.com/boroonmahanta/overnight-ai-factory/pull/40), opened at Boroon's word on 21 November 2026 from `claude/session-28-2461-plan-edits`, carries Sessions 28 and 29, the plan edits and the deletion record. Boroon merges. One pull request from `claude/session-28-2461-plan-edits` would carry Sessions 28 and 29 and the plan edits.
2. Then 2511, and the dates after 2461 at Boroon's word.

## Session 27, 2026-11-19 to 20, branch `claude/session-27-2461-mcp-shim`

ADO 2461: spike 0.14, part 3 (the MCP count-and-retry shim), at Boroon's word, on the laptop (desktop app). Branch made from `main` at PR 38's merge (`7af97fc`). One run, in this session only. Sydney time: 19 November 17:49 to 20 November about 02:30.

Done:
- **`mcp_shim.py`** (new; copy in `docs/plans/spike-0.14/`, pushed to `GetAI-IP/export-probe` at `e598595` as `probe/mcp_shim.py`): a stdio shim between an MCP client and `dataverse mcp`. It passes messages through, counts each `tools/call` and each attempt sent (retries count against the cap), refuses past the cap with a clear error (PARK `budget`), retries a failed call up to three times, stops after the first stop, and logs every call, answer and error as JSON lines with the proxy's stderr. A probe for the Stage 3 driver, not a gate script.
- **A `part3` mode in `tools.yml` and `tools_probe.py`:** the Dataverse CLI 1.0.88 from spike 0.3's pinned tarball and hash, its own `dataverse auth create --githubFederated`, telemetry off; no pac, no Microsoft plugins. Three sessions of a scripted client against `FactorySpike`'s table `fspk_spikeitem`: reads, one create, a bad query, a create on a missing table, a cap of 2, and two creates whose first answer the shim drops (one plain, one with its own row ID; the second was not in the brief, 0.4 credit more). Every row named `spike-0.14 part3 (...)` and deleted by the Web API in the same run.
- **Local check before the run:** a fake `dataverse mcp`, fake Web API, token service and OIDC endpoint; none of Microsoft's code ran on the laptop. The probe's 10 checks and 18 checks of the shim alone (timeouts and late answers, a dying proxy, calls at once against the cap, a server request, redaction, a cap of 0) passed. It caught two bugs, fixed before the run.
- **Run 39749076, 19 November 2026, 09:56 UTC (20:56 Sydney), 1 minute: pass, 10 of 10.**
  - the shim works in front of the real proxy; the counts matched the log; the cap of 2 held and the call past it was refused before it was sent;
  - every failure came back as a tool result with `isError` and a correlation ID, never a JSON-RPC error; the proxy's stderr held no cause (only its cache warning, once per call);
  - a bad query gave "An unexpected error occurred" four times; a missing table gave "Could not find an entity" four times: retrying them wasted 6 calls;
  - **a create whose answer was dropped, retried, wrote twice**; a create carrying its own row ID, retried, got "Cannot insert duplicate key" and wrote once;
  - 20 calls reached Dataverse (6 succeeded, 12 tool errors, 2 dropped successes), 2 refused; so 19 November should show 20 billed rows (2.0 credits), or 8 if only successes bill;
  - the tool list grew since spike 0.3: 16 tools (`invoke_api` new), and `create_record` takes a batch of up to 25;
  - 4 rows made, 4 deleted, none left; no token-shaped string in the log or artifact.
- README updated: part 3's method, local check, 12 findings, proposals for the driver spec, the run, left to do.

Decisions (Boroon, 20 November 2026, after reading the result: "Yes, accept both"):
- **The retry rule:** retry only no answer, proxy errors and throttling, up to three times; retry writes only by row ID, and the shim adds a row ID to every create; a tool result with `isError` (the agent's own mistake) goes back to the agent, with no retry and no PARK.
- **The PARK type `tool_failure`** for a call that still fails after its retries; `budget` stays for the cap.
- Both go into the plan (5.11, 5.14, Appendix D's `Custom.ParkType`) with the spike's other plan edits, at his word. Not edited yet.

Files changed: `docs/plans/spike-0.14/` (`README.md`, `tools.yml`, `tools_probe.py`, new `mcp_shim.py`), `CLAUDE.md` (map row), `docs/progress.md`. In `GetAI-IP/export-probe`: `.github/workflows/tools.yml`, `probe/tools_probe.py`, new `probe/mcp_shim.py`. In `factory-lane-1`: nothing left (4 rows made and deleted).

Time and tokens (for 2461's body; session `9a732068`; measured before the closing commit): active time 0 h 23 min (gaps over 10 minutes not counted), from 19 Nov 17:49 to 20 Nov 02:17 (UTC+11). Tokens: 116,159 output; 13,693,605 processed in all, of which 12,323,891 were cache reads. From 1 local transcript(s).

Open items:
- **2461 is past its date** (Thu 19 Nov in `docs/plans/schedule.md`): part 4 is left. The dates after it move only at Boroon's word; not moved here.
- Check part 3's bill in the admin centre from Fri 20 Nov: 20 or 8 billed rows for 19 November (spike README, part 3 finding 10).
- The accepted retry rule and `tool_failure` PARK type go into plan 5.11, 5.14 and Appendix D with the spike's other plan edits. Until then the plan says the old rule.
- The shim does not yet follow the accepted rule: as run, it retries every failure. Change it at the start of part 4.

Next steps:
0. Pull request 39 (https://github.com/boroonmahanta/overnight-ai-factory/pull/39), opened at Boroon's word on 20 November 2026. Boroon merges.
1. Boroon decides on the dates after 2461.
2. Spike 0.14 part 4 on the laptop (README, "Left to do"): first the shim to the accepted rule, checked locally; then the shim in Copilot CLI's MCP config. Then the exit test verdict and plan edits at Boroon's word. Then 2511.
3. Fri 20 Nov: DG2 (2466), then ask the engineers for their exports.

## Session 26, 2026-11-18 to 19, branch `claude/session-26-2461-app-spec-flowagent`

ADO 2461: spike 0.14, part 2 (the App Spec apply and FlowAgent as the lane identity), at Boroon's word, on the laptop (desktop app). Branch made from `main` at PR 37's merge (`e16329a`). One run, in this session only.

Done:
- **Read, read-only, at the pin** (`power-platform-skills` `05b634d`): the model-apps build engine's command line, sign-in, phases, unattended rules and telemetry switches; its teardown script; FlowAgent's MCP server (tool list, sign-in, the Power Platform API path and when it falls back to the classic flow service, its run routes, its telemetry switches).
- **A `part2` mode in `tools.yml` and `tools_probe.py`** (copies in `docs/plans/spike-0.14/`, pushed to `GetAI-IP/export-probe` at `c7fac82`): the plugins fetched at the full commit ID; telemetry off three ways; Node 22; `az login --service-principal --federated-token` with the job's OIDC token (the same federated credential as pac); the App Spec's lint, dry run and apply; a small stdio MCP client for FlowAgent, on both paths; then export, compare and pack offline. Logs are filtered for token-shaped strings, and a scan step deletes any output file that still holds one before the upload.
- **Local check before the run:** a scratch harness with a fake Dataverse, token service, OIDC endpoint and `az`, a stand-in `pac` (real pack and unpack, never `auth`), and stand-ins for the engine, the lint and FlowAgent's server. None of Microsoft's code ran on the laptop. All checks passed. The plugin fetch step ran for real (git only).
- **Run 39563486, 19 November 2026, 3.6 minutes:**
  - the App Spec apply works as the lane identity for a tiny spec (one new table, a form, a view, an app): unattended, never `--allow-destructive`, apply 109 seconds, verify 13 of 13;
  - all it made landed in `FactorySpike` and the export, and the tree packs again signed out and offline, round trip byte-identical;
  - the export now has a `<MissingDependencies>` block: the app's two settings need definitions from Microsoft's `msdyn_AppFrameworkInfraExtensions`;
  - FlowAgent reads and edits flows as the lane identity (`get_flow`, `get_flow_context`, `update_flow` through Dataverse, `get_run_history`), but `list_flows`, `publish_flow`, `disable_flow` and `run_flow` are refused with HTTP 401 (`x-ms-client-scope` header missing), on both paths;
  - the GitHub OIDC token lasts 5 minutes, and `az` uses it for every new token.
- README updated: the part 2 method, 13 findings, the run, the scratch, what is left.
- ADO: 2461's body has this session's result and time; it stays Building.

Decisions: none new. Boroon's decision of 18 November (Microsoft's plugins run unread for this spike only, pinned, telemetry off, scratch only) was followed: the plugins ran only in `GetAI-IP/export-probe` against `FactorySpike`.

Files changed: `docs/plans/spike-0.14/` (`README.md`, `tools.yml`, `tools_probe.py`), `CLAUDE.md` (map row), `docs/progress.md`. In `GetAI-IP/export-probe`: `tools.yml` and `probe/tools_probe.py`. In `factory-lane-1`, inside `FactorySpike`: the App Spec's table, app, site map, two app settings and icon web resource; the timer flow's Compose step changed by FlowAgent (it stayed off).

Time and tokens (for 2461's body; session `c3cca54e`; measured before the closing commit): active time 0 h 43 min (gaps over 10 minutes not counted), from 18 Nov 23:08 to 19 Nov 10:34 (UTC+11). Tokens: 121,551 output; 25,181,176 processed in all, of which 23,974,793 were cache reads. From 1 local transcript(s).

Open items:
- Parts 3 and 4 of spike 0.14 (the MCP count-and-retry shim; the skills in `copilot -p`), in the spike README under "Left to do". 2461 is due Thu 19 Nov in `docs/plans/schedule.md`; if parts 3 and 4 do not fit today, the dates after it move at Boroon's word.
- **The driver must keep `az` signed in** (part 2 finding 9): the OIDC token lasts 5 minutes and `az`'s tokens an hour. For part 4 and the Stage 3 driver spec.
- **The gate must take an App Spec app's missing dependency** on Microsoft's `msdyn_AppFrameworkInfraExtensions` (part 2 finding 3): the import into Test, the manifest check and the danger rules. For 2538.
- **No route tried starts a flow run on demand as an app identity** (part 1 finding 3, part 2 finding 6). `lcp-verify flow` (plan 5.9) needs another way to see a run. For the plan edit at the end of the spike, at Boroon's word.
- The scratch grows: the App Spec's table, app, site map and icon. An undo mode by the Web API is not written yet; never use Microsoft's `teardown-model-app.js` on it, because its last step deletes the `FactorySpike` solution.

Next steps:
1. Pull request 38 (https://github.com/boroonmahanta/overnight-ai-factory/pull/38), opened at Boroon's word on 19 November 2026. Boroon merges.
2. Spike 0.14 parts 3 and 4 on the laptop (README, "Left to do"), then the exit test verdict and plan edits at Boroon's word. Then 2511.
3. Fri 20 Nov: DG2 (2466), then ask the engineers for their exports.

## Session 25, 2026-11-18, branch `claude/session-25-2461-lane-tools`

ADO 2461: spike 0.14, skills and lane tools headless as the lane identity, started at Boroon's word ("start ADO story 2461"), two days after its Mon 16 to Tue 17 Nov slot. A laptop session (desktop app). Branch made from `main` at PR 36's merge (`c4c0d17`); the folder was on Session 23's branch with two uncommitted edits from the 13 November daily sync (DG2, ADO 2466, brought forward to Mon 16 Nov, at Boroon's word), carried over by stash and kept on this branch. The stash was dropped once this branch was pushed.

Done:
- **Read, read-only:** both of Microsoft's plugin repos at today's heads (`power-platform-skills` `05b634d`, `Dataverse-skills` `79ec1e2`), for how they sign in and where they stop for a person; Microsoft's docs on service principal flows, their licences and the `flowrun` table; GitHub's docs on Copilot CLI in Actions and on GHE.com.
- **Found before any run:** the model-apps plugin and FlowAgent both get every token from `az account get-access-token`, so an `az login` as the lane identity should serve them; FlowAgent's connection tools sign in as a user only. `/app-builder` has an unattended mode (`POWER_PLATFORM_SKILLS_NONINTERACTIVE=1`) that treats the dry run as the approval and never grants `--allow-destructive`; `dv-solution` has none. **A premium flow owned by a service principal needs a licence** (a Process licence, a flow group, or a licensed co-owner), and the Dataverse connector is premium.
- **Run 39346986: Copilot CLI works on a getai.ghe.com runner** with the job's own `GITHUB_TOKEN` (`copilot-requests: write`, `GH_HOST=getai.ghe.com`, CLI 1.0.113): `ready`, exit 0, 2.5 seconds. No seats, no secret. The model and the billing are spike 0.6's to find.
- **Run 39347126: part 1 passes for a flow with no connector.** As `getai-fl1-exec`, the Web API made a schedule flow in `FactorySpike`, updated it, turned it on (it ran at once, `Succeeded`), turned it off; the export held it with the update, and it packed again signed out and with no network, round trip byte-identical. The classic flow service accepted the lane identity's app-only token to read runs. Spike 0.18's Dataverse flow (empty connection reference, premium connector) **turned on** through the Web API, could not be started (HTTP 401, a missing `x-ms-client-scope` header) and was turned off again.
- **Microsoft's server update shows in the export:** `9.2.26101.184` became `9.2.26102.148` in `Other/Solution.xml` and `Other/Customizations.xml` between 10 and 18 November. 0.18 finding 9 expected it; the reset's byte proof and the drift check must ignore those three attributes.
- New: `docs/plans/spike-0.14/` (`README.md`, and copies of `tools.yml`, `copilot-check.yml`, `tools_probe.py`, pushed to `GetAI-IP/export-probe` at `a2e0d57`). Local check before the run: the probe ran end to end against a fake Dataverse with the laptop's real pac (2.15.1, a release past 2.14.1).
- ADO: 2461 to Building (the process has no "In Progress"), with this session's result and time in its body.

Decisions (Boroon, 18 November 2026):
- Run Microsoft's plugins unread for this spike only: pinned, telemetry off, scratch repo and `FactorySpike` only. The full read (rule 19) comes before adoption.
- Try one Copilot call before waiting for spike 0.6.
- Make a flow with no connector, and also try the Dataverse flow.

Files changed: `docs/plans/spike-0.14/` (new), `docs/plans/schedule.md`, `docs/plans/stage-1-day-gate-plan.md` (the DG2 move, from 13 November), `CLAUDE.md` (map row), `docs/progress.md`. In `GetAI-IP/export-probe`: the three files above. In `factory-lane-1`: the flow "Factory spike timer flow" (off, in `FactorySpike`); "Factory spike flow" turned on and off.

Time and tokens (for 2461's body; session `463d72cd`; measured before the closing commit): active time 0 h 40 min (gaps over 10 minutes not counted), from 18 Nov 10:58 to 18 Nov 17:32 (UTC+11). Tokens: 77,897 output; 19,806,510 processed in all, of which 18,987,371 were cache reads. From 1 local transcript(s).

Open items:
- Parts 2 to 4 of spike 0.14 (the App Spec apply and FlowAgent as the lane identity; the MCP shim; the skills in `copilot -p`), listed in the spike README under "Left to do".
- A lane flow that uses Dataverse needs a licence to run as the lane identity (plan 5.9, 5.14). Not in the plan yet; for the plan edit at the end of the spike, at Boroon's word.
- The scratch grows by one flow; delete it with `tools.yml` `flow-undo` before 0.18's teardown.
- 2466 (DG2) is still Proposed in ADO: it was moved to Mon 16 Nov and did not run. Now set to Fri 20 Nov (below).

**Dates moved (Boroon, 18 November 2026: "Thu 19, shift a day"),** here in `docs/plans/schedule.md` and in ADO: 2461 Wed 18 to Thu 19 Nov; 2511 Thu 19 to Fri 20 Nov; 2466 (DG2) Fri 20 Nov, so the checkpoint with the engineers stays Fri 20 Nov; 2509 Mon 23 Nov; 2538 Tue 24 to Mon 30 Nov; 2537 Tue 1 Dec; 2451 (spike 0.6) Wed 2 Dec only, one day not two, because run 39346986 already did part of it (2451's body says what is left). Nothing from Thu 3 Dec on moves; the Stage 1 exit test stays Fri 18 Dec. The documents track does not move. If 2451 needs its second day after all, everything from Thu 3 Dec moves a day and the exit test lands on Mon 21 Dec, in the buffer.

Next steps:
0. Pull request 37 (https://github.com/boroonmahanta/overnight-ai-factory/pull/37), opened at Boroon's word on 18 November 2026. Boroon merges.
1. Thu 19 Nov, laptop: spike 0.14, parts 2 to 4 (README, "Left to do"). Then 2511, Thu 19 to Fri 20 Nov.
2. Fri 20 Nov: DG2 (2466), then ask the engineers for their exports.

## Session 24, 2026-11-13, branch `claude/session-24-2505-dependabot`

ADO 2505: review and merge the Dependabot pull requests in `GetAI-IP/factory-gates`, on its target date. A laptop session (desktop app). Sessions 22 and 23 were working in the same laptop folder at the same time, and Session 23 switched its branch to `claude/session-23-2545-standards-seed` during this session. So this branch was made from `main` at PR 34's merge (`6e16839`) in a separate worktree, and the shared folder's branch was not touched.

Done:
- **#10 and #11 no longer existed.** On Monday 9 November Dependabot closed them ("Superseded by #14", "by #13") and opened #14 (`setup-dotnet` 5.4.0 to 6.1.0) and #13 (`upload-sarif` 3.39.1 to 4.39.3), both on `85ad2b5`. #9 (`setup-python` 5.6.0 to 7.1.0) was still on `d0e19ed`, before gate PR 12.
- **Release notes read** for every major crossed, and each action's `action.yml` compared between the old and new pins:
  - `setup-python`: v6 moves to Node 24; v7 only changes internals (ESM) and drops `pip-install`, which we do not use; 7.1.0 adds opt-in `mirror` inputs. Python 3.11 is still served.
  - `setup-dotnet`: v6.0.0 only changes internals (ESM); 6.1.0 adds `check-latest` (default true, the old behaviour) and `skip-lts-prepass` (default false), and a fallback install folder when the default is not writable.
  - `upload-sarif`: v4 runs on Node 24; 4.39.2 and 4.39.3 change nothing for `upload-sarif`. CodeQL Action v3 is deprecated in December 2026, so this move was needed anyway.
- **Every pin checked with `git ls-remote`** on github.com: each new commit is its tag's (`codeql-action` v4.39.3 is an annotated tag; its peeled commit is the pin), and each old pin matched its old tag.
- **A trial merge of all three onto `release`**, in a throwaway worktree: clean in any order, 154 tests `OK`, manifest verify and rulesets check clean, no old pin left.
- **At Boroon's word, `@dependabot rebase` on #9**, because its `self-test` run predated gate PR 12. Dependabot rebased it onto `85ad2b5` (`c27a240`, the same seven pin lines), and `self-test` passed (run 38469336). #13 and #14 had `self-test` green on `85ad2b5` (runs 37450731 and 37450751). `lcp-gate` red at `map lane` on all three, as expected: the gate reader App does not exist, so the token step fails.
- **Boroon merged #9, #13 and #14** at 08:01 to 08:02 UTC (merge commits `60aee3b`, `90890cc`, `b37a9f0`). Dependabot's branches went on their own. On the laptop afterwards: Finder files cleared, `release` at `b37a9f0`, 154 tests `OK`, manifest and rulesets clean, no old pin left, every `uses:` comment the version alone. No new Dependabot pull request is open.
- **ADO:** 2505 Done, renamed "Review and merge Dependabot PRs #9, #13 and #14 (were #9, #10 and #11)", with the result and this session's time and tokens in its body. Tasks 2506 to 2508 Closed with their results; 2507 and 2508 renamed for #14 and #13.

Findings:
- Dependabot closes its own superseded pull requests when a newer version comes out, so an ADO item named by pull request number can go stale within a week. Name the action and check the live list.
- Only `setup-python` 7.1.0 has run for real on a GHE.com runner (in `self-test`). `setup-dotnet` and `upload-sarif` are used only by gate jobs that are skipped until `map lane` gets its token, as in the first round.
- A merge shows as "unstable" while `lcp-gate` is red, because no status check is required on `release`. It does not block the merge.
- Three sessions in one laptop folder: a branch switch by one moves the others' working tree. Nothing was lost here (the folder was clean), but a session that commits should check its branch first, and use its own worktree when another session is active.

Decisions (Boroon, 13 November 2026): post `@dependabot rebase` on #9 before merging.

Nothing in the tenant was changed.

Files changed: `docs/progress.md`, `docs/plans/schedule.md`. In `GetAI-IP/factory-gates`, by Dependabot's pull requests #9, #13 and #14: `.github/workflows/lcp-gate.yml` and `.github/workflows/self-test.yml`, pin lines only.

Time and tokens (for 2505's body; session `39691d10`; the review, the rebase, the checks and the ADO updates; measured before the closing commit): active time 0 h 19 min (gaps over 10 minutes not counted), from 13 Nov 16:33 to 13 Nov 19:05 (UTC+11). Tokens: 31,067 output; 8,017,868 processed in all, of which 7,654,403 were cache reads. From 1 local transcript(s).

Open items:
- When the gate reader App is made, `client-id` instead of `app-id` (Open items).

Next steps:
1. Pull request 36 (https://github.com/boroonmahanta/overnight-ai-factory/pull/36), opened at Boroon's word. Session 23's pull request 35 merged first, so `main` was merged into this branch: this entry sits above Session 23's, and the schedule keeps both notes. Boroon merges.
2. Mon 16 to Tue 17 Nov, laptop: spike 0.14 (2461).

## Session 23, 2026-11-13, branch `claude/session-23-2545-standards-seed`

ADO 2545, part 2: day-gate session DG3, the coding standards seed, a week before its Fri 20 Nov slot, at Boroon's word ("Start DG3"). A laptop session (desktop app), started from `main` at PR 34's merge (`6e16839`).

Done:
- **Read the older ADO vault, read only** (`getai` / `GETAI-PowerPlatform` / `vault`, `main` at `5f26ede`), through the Azure DevOps connector: the standards index, all seven standards files, the design (SDD) template, the work workflow (for the per-story build brief), the "suggest patterns and skills" workflow and the week workflow. Nothing there was changed.
- **Found: the vault holds 50 standards, not 46.** The six `GS` domains hold 46 (34 rule, 12 judgement), as the plan says. A seventh file, the client-token standards `TOK-001` to `TOK-004` (3 rule, 1 judgement), is the vault's own decision with no `GS` document behind it. **Boroon chose to keep them:** 50 in all, 37 rule and 13 judgement.
- **Created `GetAI-IP/factory-manifestos`** on `getai.ghe.com` (repo ID 5389656): private, default branch `main`, a starter README. Protected the way `factory-gates` is, at Boroon's word: repo ruleset `main-protection` (ID 52231) on `refs/heads/main`, pull request required with 0 approvals, no deletion, no force push, no bypass list. Read back after creation. The org ruleset `protect-main` covers only three named repos and needs 1 approval plus a code owner, so Boroon could not have merged alone.
- **Opened pull request 1 there** (https://getai.ghe.com/GetAI-IP/factory-manifestos/pull/1, branch `2545-lcp-standards`, commit `dcceec6`): `practices/lcp/coding-standards.md`. Every standard keeps its ID, class and meaning. The changes:
  - anonymised: no client, person, programme or engagement names, synthetic examples, engagement counts dropped;
  - the vault's records mapped to the factory's (decision records in `docs/adr/`, the spec and plan for the SDD, flow patterns by name);
  - Australian English, no em-dashes.
  
  Checked before the push: 50 IDs, 37 rule and 13 judgement; a search for every client, programme, person and domain code word in the vault files found none; no em-dashes. **Boroon merged it on 13 November 2026 at 19:02** (merge commit `fd2e268`); the file on `main` matches the pushed file byte for byte. ADO: 2545 Done, Finish Date Fri 13 Nov.
- Updated: `staging/README.md` and `staging/factory-manifestos/README.md` (where the standards are; the starter README is replaced at DG8), `docs/plans/stage-1-day-gate-plan.md` (the repo exists; DG3's run), `docs/plans/schedule.md` (2545's row and a change entry), `CLAUDE.md` (where the standards live, and the count).
- **Not done in DG3:** step 5, sending the engineers the DG2 how-to, waits for DG2 (Wed 18 Nov), so the checkpoint stays on Fri 20 Nov. The eight flow patterns in step 1 were not read in full, only listed: child-flow secret retrieval, composite-key parameter binding, empty-array expressions, environment variable defensive expressions, identifier versus label fields, shared-state orchestration, try/catch and swallowed failures, and plug-in package build and deploy. Read them when `lcp-flow-patterns` is built.

Notes for DG4 and DG6 (DG3 step 4), anonymised:

- **The design (SDD) template's sections**, for the `getai-lcp` plan template (DG4). Guidance: write it so someone who was not in the requirement conversation could build from it; delete a section that truly does not apply rather than leave it empty.
  1. Requirement: one plain paragraph, what was asked and by whom, pointing at the source (or "verbal", with who and when).
  2. Scope: a table of components, each new or existing, with notes. Check the inventory first: never propose a new table, flow or screen without confirming nothing already does it.
  3. Design: the technical shape. For a flow: the trigger, the action sequence in prose or steps, error handling, what it calls and what calls it. For a canvas app: screens, controls, data sources, the change in behaviour. Name every new component now against the coding standards (flow name and number, control names, table and column names, choice values), so naming is a design decision, not a review finding.
  4. Environment variables and connection references needed: schema name, purpose, default value (non-secret only). `ALM-002` and `ALM-007` tie in here: a new child-flow call needs its `-URI` variable, with a value per environment and no default.
  5. Data model changes (deleted if none).
  6. Open questions, split into "we can answer" and "ask the client". The client's answers are pasted back before the design is ready to build.
  7. Decisions this depends on: links only. A fork found while writing is recorded as a decision, not buried in prose.
  8. Risks: links only.
  9. Test plan and acceptance criteria: specific inputs and outcomes, and edge cases (empty input, a duplicate, the case that prompted the requirement).
  10. Build handoff: target environment (DEV unless stated), solutions touched, one or two sentences for the build session. Kept current; the last thing written before handoff.
  11. Status checklist: design complete with no open client questions; reviewed against the standards; ready for build; built (a deployment record); source pulled back.
- **The per-story build brief** (the work workflow's Provision stage), for `handoff/` (DG4):
  - one brief per story, named by the work item ID; never overwritten, never a bare `brief.md`;
  - the whole approved design copied in, with a snapshot time;
  - only the build constraints and the tool and source handoff this story needs;
  - the explicit ADO organisation, project name and ID, team, area, work item URL and source mapping, so the build cannot fall back to a central project;
  - build permissions widened only when needed, never narrowed;
  - no operating manual, skills or standards copied into the build context;
  - the brief's path, snapshot and handoff commented on the work item.

  The Build stage adds: check flow states after each import and record what was and was not checked; never use a flow update that strips a connection's authentication details (assessment section 6, question 4); comment progress and blockers on the work item.
- **The retro workflow's rules**, for mining (DG6). In the vault, "retro" and "suggest patterns and skills" are one workflow, tagged retrospective. The week workflow is timesheets, not a retro.
  - Run only when a person asks; never automatic.
  - The window starts at the last run marker; the first run covers all history.
  - Per active project, Git history in the window is the baseline. Read the worklogs, decisions, risks, reviews and changed designs. Only projects with activity.
  - Changes to standards, patterns, workflows and skills are reviewed once, apart from the projects.
  - Every statement rests on a commit, file or worklog. No story is inferred from missing records.
  - Check existing patterns first. Propose a pattern only for a reusable technique, with its problem, technique and where it does not apply.
  - Propose a skill only after the work was done by hand at least three times and no existing stage covers it; otherwise propose a change to that stage. A first occurrence is an early flag only.
  - Check the backlogs for duplicates; add a dated repeat under an existing candidate.
  - Never write a pattern or make a skill from the review; proposals go to the backlogs.
  - The run marker goes last: the window, the projects reviewed, the proposal counts.
  - Never expose client data, guess at a person's judgement, edit another person's records, treat an inactive project as if work happened, or treat a plug-in's capability as a new skill without saying so.

  This fits DG6: the three-repeat bar is its step 3, and "proposals only, nothing auto-created" matches "a PR or a recorded no action".

Decisions (Boroon, 13 November 2026):
- Run DG3 now, not on Fri 20 Nov.
- Protect `factory-manifestos` like `factory-gates`: its own ruleset, 0 approvals until a second approver.
- Keep the vault's four client-token standards: 50 standards, not 46.
- Edit the plan for it ("Yes, edit the plan").

**The plan is edited** (at Boroon's word, later the same day): 5.10's low-code seed now says 50 (37 rule, 13 judgement) and names `GetAI-IP/factory-manifestos`, `practices/lcp/coding-standards.md`; 5.12's table row says 50; 14.4 has a new row, "The low-code standards seed". The plan is one line longer, so `CLAUDE.md`'s line map is updated from section 14 on. DG3's "done when" in the day-gate plan and 2545's row in the schedule say 50 too. The 14.4 rows of 7 November (assessment item 8, D1) still say 46: they record what was decided then.

Files changed: `staging/README.md`, `staging/factory-manifestos/README.md`, `docs/plans/stage-1-day-gate-plan.md`, `docs/plans/schedule.md`, `docs/sources/plan-v3.1.md`, `CLAUDE.md`, `docs/progress.md`. On GHE: the new repo, its ruleset and pull request 1.

Time and tokens (for 2545's body; session `8f7174db`, measured before the closing commit): active time 0 h 13 min (gaps over 10 minutes not counted), from 13 Nov 16:34 to 13 Nov 16:47 (UTC+11). Tokens: 50,755 output; 7,115,525 processed in all, of which 6,870,749 were cache reads. From 1 local transcript.

Open items:
- Ask the Get AI Engineer to review the standards (assessment section 6, question 2). Their review does not block the merge. Boroon to ask.
- `main-protection` in `factory-manifestos` is a second-approver stopgap, like `release-protection`. 2520 must raise it to 1 approval too.

Next steps:
1. Done: `factory-manifestos` pull request 1 merged; 2545 Done in ADO. This branch needs a pull request here, when Boroon asks.
2. Mon 16 to Tue 17 Nov, laptop: spike 0.14 (2461).
3. Wed 18 Nov: DG2 (2466); Fri 20 Nov: the DG3 checkpoint, sending the engineers the how-to.

## Session 22, 2026-11-13, branch `claude/session-22-2433-mcp-billing`

ADO 2433: check Dataverse MCP billing for `factory-lane-1`, on its target date. A laptop session (desktop app), started from `main` at PR 32's merge (`7ecb357`). Numbered 22 because two branches already use 21 (`session-21-2549-skills-policy` and `session-21-progress-dashboard`).

Done:
- **Read Microsoft's docs** on Dataverse MCP billing: every tool except `search_data` bills at the "text and generative AI tools (basic)" rate, 1 Copilot Credit per 10 responses; the pay-as-you-go meter is USD 0.01 per credit.
- **Checked the Power Platform admin centre**, read-only, in the built-in browser under Boroon's existing sign-in: Licensing, Copilot Studio, Environments, `factory-lane-1`. It shows 0.6 prepaid Copilot Credits, last updated 6 November, as six rows of "Dataverse MCP Server", 0.1 billed each. That matches spike 0.3 run 3's six tool calls. No allocation, no pay-as-you-go, "Draw from tenant" on. The tenant has no pay-as-you-go billing plan and does hold prepaid capacity.
- **So the calls were metered,** from the tenant's shared prepaid pool. "No Copilot Credit source" in the spike record was wrong. One MCP call is USD 0.001 at list.
- `docs/plans/spike-0.3/README.md`: finding 13 corrected and a new section, "Billing check", with what the portal shows and seven points on what it means. Tenant totals, other environments and people are left out (public repo).
- ADO 2433 moved to Done, with the result and this session's time and tokens in its body.
- `docs/plans/schedule.md`: 2433 done Fri 13 Nov. `CLAUDE.md`: the open question on Dataverse MCP now gives the billing answer.

- **The plan is edited for the result** (three lines, at Boroon's word, 13 November 2026): 5.6's table row for `/api/mcp`, "Other meters" in 5.14, and the 15.1 row on Dataverse MCP. Each now gives the rate and the check.

- **The cap decision and the ledger are edited into the plan** (at Boroon's word, later the same day):
  - 5.14 states the cap; 5.11 makes both stops a PARK, an exception to "stops that are not a PARK"; 5.6's row and 15.1 point to it; 14.4 has a new row.
  - 10.2: `fact_run` gains `mcp_calls`; Dataverse MCP leaves `fact_fixed_cost` and is costed per run as `lcp_meter`, checked monthly against the admin centre's report.
  - 10.5 (not 10.4, as first said): MCP leaves the fixed lines and is priced per call.
  - The plan is one line longer (the 14.4 row), so the line map in `CLAUDE.md` is updated from section 14 on.
- **ADO:** 2433's body has the decision and the plan edit. 2461 (spike 0.14) gains three items: count MCP calls per session to set the cap, try a way for the driver to count and retry, and find which MCP errors are safe to retry.

Decisions (Boroon, 13 November 2026):
- Edit the plan's billing lines.
- **The lane's MCP cap:** leave "Draw from tenant" on; the driver stops the session after a set number of MCP calls, the number set from spike 0.14; a failed call is retried three times; either stop is a PARK.
- Cost Dataverse MCP per run in the ledger, not as a fixed monthly line.

Nothing in the tenant was changed.

Files changed: `docs/plans/spike-0.3/README.md`, `docs/sources/plan-v3.1.md`, `docs/plans/schedule.md`, `CLAUDE.md`, `docs/progress.md`.

Time and tokens (for 2433's body; session `2a17603a`; the check, the plan edits, pull request 33 and the ADO updates; measured before the closing commit): active time 0 h 24 min (gaps over 10 minutes not counted), from 13 Nov 16:05 to 13 Nov 16:29 (UTC+11). Tokens: 54,482 output; 13,527,017 processed in all, of which 13,187,821 were cache reads. From 1 local transcript(s). In 2433's body, replacing an early 4-minute reading.

Pull request 33 (https://github.com/boroonmahanta/overnight-ai-factory/pull/33), the first three commits, was merged into `main` by Boroon on 13 November 2026 at 16:29 (merge commit `968201d`). The later commits on this branch (this log fix, the refreshed time and tokens) are not in it.

Open items:
- What spike 0.14 and the driver spec must settle for the MCP cap (Open items).
- 2549's ADO updates, left by Session 21: found already made by another laptop session the same day (Open items).

Next steps:
1. Done: PR 33 merged. The branch's later commits need a second pull request, when Boroon asks.
2. Fri 13 Nov, laptop: 2505 (Dependabot PRs #9 to #11).
3. Mon 16 to Tue 17 Nov, laptop: spike 0.14 (2461). It now also counts MCP calls per story, to set the cap, and checks which MCP errors are safe to retry.

## Session 21, 2026-11-11, branch `claude/session-21-2549-skills-policy`

ADO 2549: the third-party skills policy (plan 8.3) applied to every vendored skill, a day before its Thu 12 to Fri 13 Nov slot. **A cloud session** (documents track). Started from `main` at PR 31's merge (`8e81f24`); `main` was already current.

Done:
- **Listed every third-party skill:** 56 on the shelf (Addy 10, Tan 35, Pocock 9, Benny 2) and the 44 live skills built from them. All 44 come from those three sources.
- **Looked up:**
  - each source cloned at its pin, and every shelf file compared with the upstream file by git blob hash: all byte-identical;
  - every licence read from upstream: all MIT;
  - upstream heads: Addy and Pocock are still at our pins; `cursor/plugins` is at `63912a9`, with no change under `pstack/` since the pin;
  - no plugin install, settings file or network call in any copied script, so nothing auto-updates or reports telemetry.
- **Found and fixed, as facts:**
  - `bro` is Lauren Tan's `bro`, adopted unchanged on 1 November, before the policy, with no shelf copy, pin or licence on record. Now on the shelf at `skills/tan/bro/`, with rows in `skills/README.md`.
  - `doubt-driven-development` points twice at Addy's `references/orchestration-patterns.md`, which was never copied or read. Now copied to `skills/references/` and read in full (18 KB; no scripts, no network, nothing aimed at a reviewer).
  - `skills/README.md` said batch 2 was not yet reviewed; it was merged with PR #4 on 2 November. Corrected. It and the batch 2 notes also said every adopted principle had a GET AI note; six had none. Corrected, after the fix below.
- **At Boroon's word:**
  - the register file `docs/component-register.md`, one row per source at a pin;
  - each source's `LICENSE` copied unchanged to `skills/addy/`, `skills/pocock/`, `skills/tan/` and `skills/benny/`;
  - a source line in the 10 live skills that had none: `constraint-driven-development`, `doubt-driven-development` (also naming its broken link), `source-driven-development`, `bro`, and the principles `build-the-lever`, `encode-lessons-in-structure`, `experience-first`, `fix-root-causes`, `redesign-from-first-principles`, `test-behavior-not-implementation`. Checked: each differs from its shelf original only by that line.
- **The result:** `docs/analysis/skills-policy-check.md`. It has the method, the gaps common to all, one table (skill, source, commit, licence, read in full and where, status, gaps, fix), and notes on points 5 and 6. Only gap left: `poteto-mode` (shelf only) is not read in full.
- `docs/plans/schedule.md`: 2549 done Wed 11 Nov; nothing moves.
- `CLAUDE.md`: rows for the two new files; the `skills/` and `.claude/skills/` rows.

Decisions (Boroon, 11 November 2026):
- The register is a new file here, `docs/component-register.md`, one row per third-party source at a pin. A1 (ADO 2740) adds the kits to it.
- Licence text goes on the shelf, one file per source. None goes in a live skill folder.
- Add a source line to the 10 live skills that lacked one (rule 17: it reaches `main` when Boroon merges this branch).

Files changed: `docs/component-register.md`, `docs/analysis/skills-policy-check.md`, `skills/addy/LICENSE`, `skills/pocock/LICENSE`, `skills/tan/LICENSE`, `skills/benny/LICENSE`, `skills/tan/bro/SKILL.md`, `skills/references/orchestration-patterns.md` (all new); `skills/README.md`; `docs/analysis/skills-reading-notes-batch2.md`; 10 live skills' `SKILL.md` in `.claude/skills/` (named above); `docs/plans/schedule.md`; `CLAUDE.md`; `docs/progress.md`.

Time and tokens (for 2549's body; session `e9ddef2d`, measured before the closing commit): active time 0 h 12 min (gaps over 10 minutes not counted), from 11 Nov 18:28 to 11 Nov 18:40 (UTC+11). Tokens: 59,713 output; 10,495,702 processed in all, of which 10,163,310 were cache reads. From 1 local transcript. This cloud container kept its own transcript, so `tools/session_usage.py` ran here (with `--root ~/.claude/projects/-home-user-overnight-ai-factory`). The transcript goes when the container is reclaimed, so this line is the record. No other story was worked.

**ADO is not updated:** a cloud session cannot reach it. The next laptop session makes the updates (Open items).

Open items:
- The ADO updates for 2549 (Open items).
- The first register review, Monday 23 November (Open items).
- `poteto-mode` not read in full (Open items).

Next steps:
1. Boroon: review this branch, which changes 10 live skills (rule 17). A pull request when he asks.
2. Thu 12 and Fri 13 Nov are now free on the documents track. Fri 13 Nov, laptop: 2433 and 2505, and the ADO updates for 2549.
3. Mon 16 to Tue 17 Nov, laptop: spike 0.14 (2461), reusing 0.18's and 0.19's scratch.

## Session 20, 2026-11-09 to 11, branch `claude/session-20-2463-reset-fidelity`

Spike 0.19 (ADO 2463), on its target date. **A local session on Boroon's laptop**, in the desktop app. Started from `main` at PR 30's merge (`1176ce4`); local `main` was fast-forwarded first. Finder's `.DS_Store` files were deleted before any local check. The app was quit overnight and the session resumed on 10 November; the plan edits followed on 11 November.

Done:
- **Looked up first:**
  - `solutioncomponent` has `createdby`;
  - a component made without a solution context goes only into the Default Solution;
  - `pac solution import` has `--force-overwrite` and `--publish-changes`;
  - in 0.18's export, `Other/Solution.xml` left out two root components.
- **The probe**, in the scratch repo `GetAI-IP/export-probe` next to 0.18's: `reset.yml`, `reset_probe.py` (a probe-only stand-in for `reset_environment.py`, not a gate script), `lane/fl1.json` (a stand-in lane manifest) and `.gitattributes`. Modes: baseline, plant, reset, unplant (not run). Local checks first, against 0.18's export and a fake lane, repeated after each change.
- **Five runs**, every one in this session:
  - 37428706, baseline: the finder built on `solutioncomponent.createdby` was blind (finding 3);
  - 37558056, baseline: the rebuilt finder, which met a recycle-bin row;
  - 37558641, baseline: clean. Its export became the reset commit `0c6e2d5`, and it was byte for byte the same as 0.18's;
  - 37559106, plant;
  - 37559661, reset: **pass**.
- **Read-only checks under Boroon's sign-in**, to find out why run 1 saw nothing:
  - the Default Solution's rows are by SYSTEM;
  - the platform adds Default-only rows on its own;
  - the lane holds 14 unmanaged custom columns of Microsoft's own;
  - `solutioncomponentdefinitions` maps 220 component types to their tables;
  - the `entity` and `attribute` tables keep no maker.
- **Result** (`docs/plans/spike-0.19/README.md`, 12 findings):
  - the export after the reset equalled the reset commit byte for byte, all 23 files;
  - the import alone undid the flow change but left all three leftovers;
  - step 4 found and deleted them;
  - the environment variable value stayed out of the solution.
- `docs/plans/spike-0.19/`: `README.md`, and copies of `reset.yml`, `reset_probe.py` and `lane-fl1.json` as run (scratch repo at `0c6e2d5`).
- Tidy-up: spike 0.18's compiled `__pycache__/export_probe.cpython-315.pyc` was committed to `main` by mistake; removed, and a `.gitignore` now ignores `__pycache__/`.
- ADO: 2463 Done, with the result and the time and tokens in its body.
- `docs/plans/schedule.md`: 2463 done Tue 10 Nov; nothing moves.
- **Plan edits** (`docs/sources/plan-v3.1.md`, now 2,722 lines), at Boroon's word (11 November 2026):
  - 5.4: bootstrap step 7 (the bootstrap list); reset step 3 (values outside the solution); step 4 (how leftovers are found, the brakes, and the rule that a table or column outside the solution stops the lane for a person); step 5 (byte equality, a clean second pass, the result);
  - 5.6: the manifest check reads the whole XML tree; the lane drift check runs the reset's finder;
  - 11.1 row 0.19 (run and passed), 12 risk 17 (lowered), 14.4 (a new row "Reset and leftover removal") and 15.1 (the reset question settled; the 0.14 question on its own row).
- ADO **2843** "Human check when the reset finds a table or column outside the lane solution": a User Story under 2575, predecessor 2577, related to 2463, Proposed, tagged `factory-build`, `lcp`, `stage-3`, `session-20`.
- `docs/plans/spike-0.19/README.md`: its plan section now says what was edited, and Boroon's rule.
- `CLAUDE.md`: a row for `docs/plans/spike-0.19/`, the 0.18 row's scratch note, the open questions, the plan row and the line map (the plan grew 12 lines).

Decisions (Boroon):
- Plant two leftovers inside the solution, a flow and a column, in the same run (9 November 2026).
- Keep 0.18's and 0.19's scratch for spike 0.14, then delete it together (10 November 2026).
- Edit the plan for spike 0.19 (11 November 2026).
- A table or column found outside the lane solution, not on the bootstrap list, stops the lane for a person to check, rather than being deleted; add an ADO story for the check (11 November 2026). It is 2843.

Files changed: `docs/plans/spike-0.19/README.md`, `reset.yml`, `reset_probe.py` and `lane-fl1.json` (all new); `.gitignore` (new); `docs/plans/spike-0.18/__pycache__/export_probe.cpython-315.pyc` (deleted); `docs/sources/plan-v3.1.md`; `docs/plans/schedule.md`; `CLAUDE.md`; `docs/progress.md`.

Time and tokens (in 2463's body; session `47db9c0a`, measured before the closing commit): active time 1 h 20 min (gaps over 10 minutes not counted), from 09 Nov 09:28 to 11 Nov 18:23 (UTC+11). Tokens: 172,927 output; 37,832,978 processed in all, of which 35,726,883 were cache reads. From 1 local transcript. It covers the spike, the plan edits and making 2843; no other story was worked.

Open items:
- ADO 2843, the human check (Open items).
- The scratch, kept for 0.14 (Open items).
- Not tested in 0.19:
  - step 1 (test data);
  - a resume from a branch head;
  - a connection reference bound to a connection;
  - the refusal paths and a metadata stray on the real lane;
  - forms and canvas apps;
  - an environment variable value already in the solution;
  - running with 0.10.

Next steps:
1. Boroon: review this branch. A pull request when he asks.
2. Wed 11 and Thu 12 Nov are free on the laptop track. Thu 12 to Fri 13 Nov, documents: 2549 (cloud). Fri 13 Nov, laptop: 2433 and 2505.
3. Mon 16 to Tue 17 Nov, laptop: spike 0.14 (2461), reusing the scratch; then delete 0.18's and 0.19's scratch at Boroon's word.

## Session 19, 2026-11-08, branch `claude/session-19-2462-yaml-export`

Spike 0.18 (ADO 2462), two days early, plus the ADO updates the two cloud sessions left and the transcript retention setting. **A local session on Boroon's laptop**, in the desktop app. Started from `main` at PR 29's merge (`22ae1b6`); local `main` was behind and was fast-forwarded first. Finder's `.DS_Store` files were deleted before any local check.

Done:
- **ADO** (`getai-overnight-ai-factory`), Session 17's list with its item 2 replaced by Session 18's:
  - 2543 Done, dated Sat 7 Nov, predecessor link from 2462 removed, body added.
  - 2545 in progress ("Building", the process's in-progress state), Start Sat 7 Nov, Finish Fri 20 Nov, body added.
  - Bodies added to 2466 (DG2), 2544 (DG4 and DG5; title now "Pin Spec Kit 1.3.x; GET AI and getai-lcp presets v0"), 2546 (DG7 and DG9, D4, D6), 2548 (DG6, D5), 2538 (the `check_spec.py` job) and 2539 (Northwind, D6).
  - 2546 gained predecessors 2541 and 2538.
  - New **2739** "Move the staged day-gate files to GetAI-IP (DG8)", under Feature 2542, Fri 4 Dec, predecessors 2544 and 2546, successor 2539. New **2740** "A1: keep pinned kits current", under 2542, Proposed, no dates. Both tagged `factory-build`, `stage-1`, `session-17`.
  - 2549 to Thu 12 to Fri 13 Nov (Session 18).
  - The schedule-order query (User Stories with a Start Date, by start then finish): all 34 come back with the same dates as `docs/plans/schedule.md`. The only order differences are same-day ties and the two done stories that sort first.
- **Transcript retention:** `"cleanupPeriodDays": 365` in `~/.claude/settings.json` (Boroon chose 365 days; the other options were 3650 and 120). Desktop-app sessions were already kept at any age (Open items).
- **Spike 0.18, `docs/plans/spike-0.18/`** (new: `README.md`, `probe.yml`, `export_probe.py`):
  - Looked up first: Microsoft's pages disagree on which commands write YAML; the gate's pac pin (2.4.1) is ten releases behind the latest (2.14.1, 21 October 2026); pac 2.14.1's packager reads YAML but has no code that writes it.
  - Scratch repo `GetAI-IP/export-probe` (private, repo 5352096) with one workflow and one standard-library script, modelled on spike 0.3. Modes: claims, setup (the test solution made through the Web API as the lane identity, at Boroon's choice "By code"), probe (a matrix over pac 2.14.1 and 2.4.1), envvar-repro, teardown (not run).
  - Local checks first, with a stand-in `pac` around the laptop's real pac: one bug found and fixed before any run.
  - Boroon added the federated credential `export-probe-fl1-exec` in Entra; read back before use.
  - Six runs (37178901, 37180581, 37180771, 37180916, 37181326, 37181366), plus one setup run (37180986) from a side chat. Run 2 failed in the probe's own code (no URL encoding) before any write.
  - **Result:** no headless pac command writes YAML, on either version. The XML layout passes every other check: all five parts present, pack signed out and with no network, unpack of the repack equal to unpack of the export, a second export byte-identical. `clone` is export plus unpack with a project file. pac 2.14.1 and 2.4.1 wrote identical files.
  - **Found on the way:** a Web API update of only `description` on an environment variable definition clears its `defaultvalue` (reproduced as the lane identity; the default is restored). Pack re-serialises `solution.xml` and `customizations.xml`, so compare unpacked trees, never zips.
- **Plan edits** (`docs/sources/plan-v3.1.md`, now 2,710 lines), at Boroon's word ("Yes, edit now"): 5.6 (the XML layout for the low-code lane, the export result, the driver runs export then unpack, the manifest check for XML), 8.1, 11.1 row 0.18, risk 12, 14.4 (a new row), 15.1, Appendix A (the pack step's name), B.1 (the XML folders), C.1 (send the default value with any environment variable update).
- `CLAUDE.md`: the plan row, a row for `docs/plans/spike-0.18/`, the line map, the live build term, risk 12 and the open questions.
- `docs/plans/schedule.md`: 2462 done Sun 8 Nov; 2463 moved to Mon 9 to Tue 10 Nov; the retention checkpoint done; 2739 and 2740 named; a "Changes" line. ADO: 2462 Done and dated Sun 8 Nov; 2463 dated Mon 9 to Tue 10 Nov.

Decisions (Boroon, 8 November 2026):
- Transcript retention 365 days.
- The spike's test solution is made by code, as the lane identity.
- Edit the plan now for spike 0.18: the XML layout in the low-code lane, export then unpack, the environment variable rule.
- Keep the spike's scratch until spike 0.19 is written up.
- Move spike 0.19 forward to Mon 9 to Tue 10 Nov.

Files changed: `docs/plans/spike-0.18/README.md`, `docs/plans/spike-0.18/probe.yml`, `docs/plans/spike-0.18/export_probe.py` (all new), `docs/sources/plan-v3.1.md`, `docs/plans/schedule.md`, `CLAUDE.md`, `docs/progress.md`. Outside the repo: `~/.claude/settings.json` on the laptop.

Time and tokens (in 2462's body; this session `07d7caa1` and the side chat `980641b4`, measured at close): active time 1 h 16 min (gaps over 10 minutes not counted), from 08 Nov 16:26 to 08 Nov 17:54 (UTC+11). Tokens: 158,231 output; 41,984,993 processed in all, of which 41,230,181 were cache reads. From 2 local transcripts. The ADO updates and the retention setting are counted in it; no other story was worked.

Open items:
- `factory-gates` follow-ups for the XML layout (Open items, the `factory-gates` list, item 9).
- The spike's scratch, kept for 0.19 (Open items).
- Not tested in 0.18: managed export, canvas apps, model-driven apps, plug-ins, agents, large solutions, and whether XML pack drops a component silently.

Next steps:
1. Boroon: review this branch. A pull request when he asks.
2. Mon 9 to Tue 10 Nov, laptop, **Session 20**: spike 0.19 (2463), reset fidelity, reusing `GetAI-IP/export-probe` and the `FactorySpike` solution as the baseline. Read plan 5.4 (line 487, the reset and its proof at line 543) and the 0.19 row (line 1437). Then delete the 0.18 and 0.19 scratch at Boroon's word.
3. Thu 12 to Fri 13 Nov, documents: 2549 (cloud). Wed 11 and Thu 12 Nov are free on the laptop track.

## Session 18, 2026-11-07, branch `claude/session-18-2545-templates`

DG1 of the day-gate plan: the templates half of ADO 2545, brought forward from Thursday 12 November. **A cloud session**, started from `main` at PR 27's merge (`aae617e`). It could not reach `getai.ghe.com`, the tenant or Azure DevOps, and did not try. Boroon followed on his phone. The session opened on another of his repos; this one was attached at his word.

Done:
- Read `CLAUDE.md`, this log (current state, open items, Session 17), `docs/plans/schedule.md`, `docs/plans/stage-1-day-gate-plan.md`, plan 6.2, 5.10 (standards pass), 5.12, the protected paths (5.7 and Appendix B.1), the executor and reviewer prompts (Appendix C), and the two format files in `.claude/skills/getai-domain-modeling/`.
- **New `staging/README.md`:** what the folder is, where each part moves on Fri 4 Dec (DG8), and the folder's rules.
- **New `staging/factory-manifestos/README.md`:** what the repo will hold (plan 5.12), what is here and which DG builds the rest, and how a project repo takes the templates: copied in at the same paths by a reviewed daytime PR, into protected paths, with the template notes deleted.
- **New templates in `staging/factory-manifestos/templates/project/`:**
  - `glossary.md`: the skill's format with one example term (Invoice, from the skill's own example). A template note at the top gives the `_Schema_` line for low-code, pro-code and "none yet", and is deleted on copy.
  - `docs/adr/README.md`: the skill's ADR format and the three tests. No `0000` record; records start at `0001`.
  - `coding-standards.md`: the header only. Who reads the file, "rule" items as gate lints that can raise the floor, "judgement" items for the reviewer, protected and changed only by a reviewed daytime PR, kept out of `AGENTS.md`. No entry format: DG3 takes the Get AI Engineer's format as it is.
- **Checked "Done when":**
  - A diff against the skill's files: the glossary body is the skill's block with two of its three example terms left out. The ADR README differs from `adr-format.md` in three places only: the title, with a one-line intro added; the "create the folder lazily" line, replaced by "no example record" and the protected-path line; and the heading "When to write an ADR" (was "When to offer an ADR").
  - A search of `staging/` found no client, person or engagement names.
- `docs/plans/schedule.md`: DG1 done on Sat 7 Nov; 2545 now starts Sat 7 Nov and still finishes Fri 20 Nov; a "Changes" line.
- `docs/plans/stage-1-day-gate-plan.md`: DG1's date and a done line.
- `CLAUDE.md`: the day-gate plan row's dates, and a row for `staging/`.
- This log: Session 17's next steps now name the Monday laptop session as Session 19.

Decisions:
- None asked. One choice taken from the sources, for Boroon to change in review if he wants: **when a project copies each template.** `glossary.md` when the first term is resolved and `docs/adr/README.md` with the first record (the skill creates both lazily); `coding-standards.md` at project set-up, because the reviewer reads it on every PR (plan 5.10).

Files changed: `staging/README.md`, `staging/factory-manifestos/README.md`, `staging/factory-manifestos/templates/project/glossary.md`, `staging/factory-manifestos/templates/project/docs/adr/README.md`, `staging/factory-manifestos/templates/project/coding-standards.md` (all new), `docs/plans/schedule.md`, `docs/plans/stage-1-day-gate-plan.md`, `CLAUDE.md`, `docs/progress.md`.

Time and tokens: **not recorded.** This was a cloud session, which has no local transcript for `tools/session_usage.py`.

**ADO updates for the next laptop session** (project `getai-overnight-ai-factory`; this session could not reach ADO). Do Session 17's list first, with its item 2 replaced by item 1 here:
1. **2545:**
   - Start Date to Sat 7 Nov 2026 (Session 17's list said Thu 12 Nov). Finish Date stays Fri 20 Nov.
   - State to the process's in-progress state. Done after DG3.
   - Add to its body: "DG1 (templates) done 7 November 2026 in Session 18, a cloud session, brought forward from 12 November. Output: `staging/README.md`, `staging/factory-manifestos/README.md` and `staging/factory-manifestos/templates/project/` (`glossary.md`, `docs/adr/README.md`, the `coding-standards.md` header). Branch `claude/session-18-2545-templates`. Time and tokens: not recorded; cloud session, no local transcript. DG3 (the standards seed, laptop, Fri 20 Nov) finishes the story."
2. Then re-run the schedule-order query (Session 17's item 11) and check it matches `docs/plans/schedule.md`.

Open items:
- **Thu 12 Nov's documents slot was free.** Boroon moved 2549 (third-party skills policy) into it, later in this session: see below.
- **The skill's glossary example breaks its own rule.** In `glossary-format.md`, the term "Customer" has no `_Schema_` line, though the rules say one per term. Not changed here (rule 17). The template does not use that term.
- **"Change both in the same PR" stops working after DG8.** The skill stays in this repo on github.com; the templates move to `GetAI-IP/factory-manifestos` on GHE. DG8 should decide how to keep them in step, for example paired PRs that link each other.

Next steps:
1. Boroon: review this branch. A pull request when he asks.
2. Monday 9 November, laptop, **Session 19**: the ADO updates from Sessions 17 and 18, and raise `cleanupPeriodDays`, at Boroon's word. Then spike 0.18 (2462), then 0.19 (2463), on `claude/session-19-2462-yaml-export`.
3. Next on the documents track: 2549 on Thu 12 and Fri 13 Nov (moved, see below), a cloud session. Then DG3 on the laptop on Fri 20 Nov.

Later (same session, at Boroon's word: "make sure we have these two gotchas recorded"): the skill's missing `_Schema_` line and the split of the two format copies after 4 December are now in Open items at the top of this file. The second is also step 5 and the "done when" of DG8 in `docs/plans/stage-1-day-gate-plan.md`, and both staging READMEs say the "same PR" rule holds only until the move.

Later again (same session, at Boroon's word: "add the Customer fix to this branch"): `.claude/skills/getai-domain-modeling/glossary-format.md` now gives the example term "Customer" the line `_Schema_: none yet`. That closes the first gotcha. The template needed no change.

Then Boroon merged PR 28 (https://github.com/boroonmahanta/overnight-ai-factory/pull/28, merge commit `a5f70e3`), which holds everything above. The branch was restarted from `main` at that merge for the change below.

Later still (same session, at Boroon's word: "move 2549 to Thursday 12 November"):
- `docs/plans/schedule.md`: 2549 now runs Thu 12 to Fri 13 Nov, from Thu 19 to Fri 20 Nov, still two days. It needs nothing first and nothing waits on it. A "Changes" line.
- **One more ADO update for the next laptop session:** 2549, Start Date Thu 12 Nov 2026 and Finish Date Fri 13 Nov 2026 (were Thu 19 and Fri 20 Nov). It has no predecessor or successor links to change. Then the schedule-order query (Session 17's item 11) should still match `docs/plans/schedule.md`.

## Session 17, 2026-11-07, branch `claude/session-17-2543-day-gate-plan`

The rest of Stage 1's day gate planned (ADO 2543, brought forward from 12 November). **A cloud session**, started from `main` at PR 26's merge (`889d7f9`). It could not reach `getai.ghe.com`, the tenant or Azure DevOps, and did not try. Boroon answered on his phone, one decision at a time.

Done:
- Read `CLAUDE.md`, this log (current state, open items, Sessions 15 and 16), `docs/plans/schedule.md`, `docs/plans/stage-1-gate-build-plan.md` (the model for the new plan), plan 5.8, 6.1 to 6.4, 6.6, 6.7, 7.3, 8.2, 8.3 and the 11.1 and 11.2 rows, the assessment's verdicts, timeline and questions, and the delivery vault's standards, operating rules and three templates. Also the live skills `getai-domain-modeling` (its glossary and ADR formats become the templates).
- Looked up facts (sources in the new plan's "Facts checked"):
  - Spec Kit is at 1.3.2 (6 November); 1.2.6 (2 November) is the last 1.2. Presets, extensions, bundles and hooks as documented.
  - Hooks are declared by extensions, not presets.
  - Microsoft's Playwright toolkit is source to reference locally, not an npm package. Its samples test the Northwind Traders solution, and Microsoft advises one worker on a shared environment.
  - Claude Code's `/export` writes plain text, and transcripts are deleted after 30 days by default.
  - Not checked: VS Code and GitHub Copilot chat export. Their docs hosts did not resolve from this session, so spike 0.17 checks them by hand.
- **New `docs/plans/stage-1-day-gate-plan.md`:** nine build sessions in order, DG1 to DG9, each with what to read, the steps and "done when":
  - DG1 Thu 12 Nov, cloud: templates (2545).
  - DG2 Wed 18 Nov, laptop apps: spike 0.17, the export how-to and a restricted SharePoint folder (2466).
  - DG3 Fri 20 Nov, laptop: the 46 standards, anonymised, into a new private `GetAI-IP/factory-manifestos`, and the older vault's retro and design templates read (2545).
  - DG4 and DG5, 23 to 25 Nov, cloud: Spec Kit pin, the two presets, the hook extension, the bundle and the spec check script (2544).
  - DG6, 26 Nov to 11 Dec, four batches: mining (2548).
  - DG7, 30 Nov to 2 Dec, cloud: scenario conventions, the schema and the Playwright kit draft (2546).
  - DG8 Fri 4 Dec, laptop: move `staging/` to GHE.
  - DG9, 14 to 15 Dec, laptop: test the kit in `factory-test` (2546).
  - Also: the exit-test mapping, risks, and what is left for 2538.
- **Plan edits** (`docs/sources/plan-v3.1.md`, now 2,707 lines), at Boroon's word ("Yes, edit now"):
  - 6.1: the Spec Kit pin and the hook's home;
  - 5.8: the server logic row;
  - 5.12: where `factory-manifestos` lives;
  - 11.2: the stage 1 build cell;
  - 14.4: a new row for D1 to D6.
- **`docs/plans/schedule.md`:**
  - 2543 marked done;
  - 2545 split (12 Nov and 20 Nov), so it finishes on 20 Nov, not 17 Nov;
  - 2466 moved to the laptop track;
  - 2544 now pins 1.3.x;
  - 2546 needs 2541 and 2538 too;
  - a new move story on 4 Dec;
  - checkpoints on 9 Nov (transcript retention), 23 Nov (A1's first pass) and 4 Dec (D5 cut-off);
  - a "Changes" section.
- `CLAUDE.md`: where the day-gate files live (D1), the plan row, a row for the new file, the line map (Session 17) and the Spec Kit pin.

Decisions (Boroon, 7 November 2026):
- **D1.** The day-gate files are drafted in `staging/` here and moved to `GetAI-IP` on Fri 4 Dec: presets, templates and conventions to `factory-manifestos`, the spec check and Playwright kit to `factory-gates`. The 46 standards go only to GHE. Accepted: the staged presets stay in this public repo's history.
- **D2.** Pin the newest 1.3.x of Spec Kit, not 1.2.x. Plus action **A1**: keep Spec Kit and the other pinned kits current (shape proposed, not built).
- **D3.** The spec check script is built in 2544 with the presets; its gate job joins the 2538 list (Open items, item 8).
- **D4.** Locked Web API tests are YAML in the workflow scenario schema, read by the trusted runner.
- **D5.** Mining: engineers' sessions first; if fewer than 20 by Fri 4 Dec, Boroon's own top up, at most 10 of the 20.
- **D6.** Microsoft's Northwind Traders sample solution is the test target for the kit and the Stage 1 exit PR.
- Edit the main plan now for D1 to D6 (done, above).

Files changed: `docs/plans/stage-1-day-gate-plan.md` (new), `docs/plans/schedule.md`, `docs/sources/plan-v3.1.md`, `CLAUDE.md`, `docs/progress.md`. `staging/` is not created yet (DG1).

Time and tokens: **not recorded.** This was a cloud session, which has no local transcript for `tools/session_usage.py`.

**ADO updates for the next laptop session** (project `getai-overnight-ai-factory`; this session could not reach ADO):
1. **2543:**
   - State to Done.
   - Start Date and Finish Date to Sat 7 Nov 2026 (were 12 and 13 Nov).
   - Remove its predecessor link from 2462: it no longer waits on spike 0.18.
   - Add to its body: "Done 7 November 2026 in Session 17, a cloud session. Output: `docs/plans/stage-1-day-gate-plan.md`, nine build sessions DG1 to DG9, Boroon's decisions D1 to D6 and action A1. Also updated: `docs/plans/schedule.md`, `docs/sources/plan-v3.1.md` (6.1, 5.8, 5.12, 11.2, 14.4), `CLAUDE.md`. Branch `claude/session-17-2543-day-gate-plan`. Time and tokens: not recorded; cloud session, no local transcript."
2. **2545:** Start Thu 12 Nov, Finish Fri 20 Nov. Body: DG1 (templates, cloud) and DG3 (standards seed, laptop).
3. **2466:** body: DG2; a laptop step (VS Code and the other apps), no tenant. Dates unchanged.
4. **2544:** title "Pin Spec Kit 1.3.x; GET AI and `getai-lcp` presets v0" (was 1.2.x). Body: DG4 and DG5, including the spec check script (D3). Dates unchanged.
5. **2546:**
   - Add predecessor links from 2541 and 2538.
   - Body: DG7 and DG9, on Northwind (D6), API tests as YAML (D4).
   - Dates unchanged.
6. **2548:** body: DG6, the four batches and D5's cut-off. Dates unchanged.
7. **2538:** body: add the `check_spec.py` gate job (Open items, `factory-gates` follow-ups, item 8).
8. **2539:** body: on the Northwind sample solution (D6).
9. **New User Story** "Move the staged day-gate files to GetAI-IP (DG8)":
   - parent: the Feature that holds 2544;
   - Start and Finish Fri 4 Dec;
   - tags `factory-build`, `stage-1`, `session-17`;
   - predecessors 2544 and 2546; successor 2539.
10. **New User Story** "A1: keep pinned kits current":
    - same Feature, Proposed, no dates;
    - tags `factory-build`, `stage-1`, `session-17`;
    - body: the A1 shape from the new plan.
11. Re-run the schedule-order query and check it matches `docs/plans/schedule.md`.

Open items:
- A1 and the transcript retention setting (Open items, top of this file).
- DG2 is the first real check of VS Code and Copilot chat export.
- The project code for the Northwind pilot (for `getai-<proj>-test` and `gate/projects/<proj>/`) is set in 2541.
- The Get AI Engineer's review of the standards seed is asked for in DG3 but does not block it.

Next steps:
1. Boroon: review this branch. A pull request when he asks.
2. Monday 9 November, laptop, **Session 19** (renumbered in Session 18, a cloud session on 7 November that took the number 18): spike 0.18 (2462), then 0.19 (2463), on `claude/session-19-2462-yaml-export`. First make the ADO updates above, and raise `cleanupPeriodDays`, at Boroon's word.
3. Done early: DG1 (2545 templates) ran on 7 November in Session 18, not on Thursday 12 November.

## Session 16, 2026-11-07, branch `claude/session-16-time-tokens`

Time and tokens per story, on every engine, written into the plan. A local session on Boroon's laptop, in the desktop app. Started from `main` at PR 24's merge (`a11c913`).

Done:
- Boroon pasted a note (from another chat) proposing three additions: a rule that every engagement records time and tokens per story; moving `tools/session_usage.py` into the gate repo as a shared tool that writes ledger rows; and a baseline view by size and lane.
- Checked the note against the plan (10.1, 7.2, 11.2 stage 2, Appendix D) and the V2.1 ledger schema. Its gaps are real. Found four more: day spec time was not recorded in ADO (Human Minutes held review and PARK only, while the model counts 30 of 50 human minutes as day spec work); no work size on the story; no story key for day sessions; agent time is not human time. Correction to what I said in chat: the V2.1 `fact_human_time` table already has activities for spec work; only `scenarios` and `park` were missing.
- Checked Claude Code's telemetry in its docs (a helper agent read the monitoring and settings pages, in part): native OpenTelemetry with token use by type and model, a cost estimate, active time split into user and CLI time, an event per API request, custom keys in `OTEL_RESOURCE_ATTRIBUTES`, managed settings for every user, prompts redacted by default. Silent on the VS Code extension and the desktop app. Not checked: the macOS path of the managed settings file.
- Advised against point 2: a laptop tool reads files the engineer controls, so its numbers are self-reported wherever the copy lives, and ledger rows from laptops would mean ledger keys on every laptop. Proposed Claude Code's own OpenTelemetry instead, with the script as the fallback writing a ledger-shaped file for a trusted loader. Boroon said "Yes, as proposed".
- Edited `docs/sources/plan-v3.1.md` (now 2,706 lines):
  - **Rule 13:** every story's time and tokens recorded, by day and night, on every engine.
  - **10.1:** new paragraph "Time and tokens per story, on every engine, from day one": engines with OpenTelemetry send it (Copilot; Claude Code, cited, `[snippet]`); the transcript tool as the fallback, out of the gate repo, with a `fact_usage`-shaped output at Stage 2 and `measure_source = transcript`; the story key from day branches; agent time versus human time.
  - **10.2:** `fact_run` gains engine `copilot-vscode`, `active_user_min` and `active_agent_min`; `fact_usage.measure_source` gains `transcript`; a new `fact_human_time` row (activities `scenarios` and `park`); `fact_outcome.work_size`.
  - **10.3:** the baseline page: per accepted story, by size and profile, at P50 and P80 with the count; under 10 stories is too few to price from (assumed). **10.5:** the pricing rule takes its P80 from that page.
  - **6.4:** day branches carry the ADO ID, for example `<ado-id>-<slug>`.
  - **11.1:** spike 0.20 (run in stage 1). **11.2:** stage 2 build and exit test, stage 4 matrix.
  - **5.11 field list and Appendix D.1:** AI Tokens, Agent Minutes, Human Minutes as the total of Spec, Review and PARK Minutes, and Work Size.
  - **14.4:** a decision row. **15.1:** an open question for spike 0.20.
- Updated `CLAUDE.md` (plan row, tshirt-sizing row, tool row, line map, rule 13, work sizes, stage 0 row, open questions) and `docs/analysis/tshirt-sizing.md` (the field is decided).
- **ADO** (`getai-overnight-ai-factory`): created Feature **2737** "Time and tokens per story, every engine" under the Stage 1 epic (2467), and User Story **2738** "Spike 0.20: Record time and tokens on each story, every engine" under it, Proposed, tagged `factory-build`, `spike`, `stage-1`, `session-16`, related to 2666.
- **Time and tokens** (in story 2738's body, refreshed at close, including the schedule work): active 0 h 41 min, from 11:56 to 12:56 AEDT; 96,087 output tokens; 17,286,969 processed in all, 16,695,128 of them cache reads; one local transcript.

Decisions:
- **Time and tokens per story on every engine** (Boroon, 7 November 2026), as in plan 10.1 and 14.4. The transcript tool stays a fallback and out of the gate repo.
- **`Custom.WorkSize` is added to Appendix D**, which settles that open sizing decision.
- Spike 0.20 sits in the plan's spike table (stage 0 runs alongside stage 1) and in ADO under the Stage 1 epic, as Boroon named it.

Files changed: `docs/sources/plan-v3.1.md`, `CLAUDE.md`, `docs/analysis/tshirt-sizing.md`, `docs/progress.md`, and later the new `docs/plans/schedule.md`. `tools/session_usage.py` is unchanged.

Open items:
- Spike 0.20 is not run (Open items, top of this file).
- The transcript tool's ledger output is a Stage 2 change; not written.
- The "Agile build v1" process does not have the new D.1 fields yet, like the rest of D.1 (a Stage 2 job, after checking which projects use the process).
- The one-pager and the Ways-of-Working page do not mention this. Refresh them only if they are shared again.

Next steps:
1. Done: Boroon merged PR 25 (the plan edits, https://github.com/boroonmahanta/overnight-ai-factory/pull/25) at 12:29 AEDT on 7 November 2026. The schedule commit was pushed after that merge, so it goes in a second pull request.
2. Follow `docs/plans/schedule.md`. Session 17, Monday 9 November: ADO 2462 (spike 0.18), then 2463 (spike 0.19), as a local session on the laptop, on a branch that carries the ADO ID (`claude/session-17-2462-yaml-export`).
3. Spike 0.20 is dated 3 December, after spike 0.6.

Later (7 November 2026, same branch, at Boroon's word in this chat):
- Opened PR 25 into `main` (ready for review). The repo runs no CI on it. Boroon merged it at 12:29 AEDT, with the plan edits only.
- Wrote the message to start Session 17 on ADO 2462 and 2463 (in the chat; the schedule holds the same order).
- Set out the logical order of the 35 open stage 0 and stage 1 stories. Boroon asked for it to be recorded with a date against each, from Monday 9 November 2026.
- **New `docs/plans/schedule.md`:**
  - every open stage 0 and stage 1 story, dated from 9 November, on two tracks: laptop and documents;
  - the Stage 1 exit test (2539) on Friday 18 December;
  - 21 December to 8 January left as buffer and holidays;
  - stage 2 starting Monday 11 January with spike 0.13 (2448), then spikes 0.4 and 0.12 after the Ignite re-check;
  - three checkpoints that are not ADO stories (engineers' session exports by 20 November, the Ignite re-check on 23 November, a second approver and the three CODEOWNERS teams by 4 December);
  - 2450 and 2454 left undated (stages 5 and 6).
- **ADO:**
  - Start Date and Finish Date set on 33 User Stories (09:00 to 17:00 Sydney time);
  - 32 predecessor links added for the real dependencies, as in the schedule's "Needs first" column;
  - checked by a query: all 33 come back in schedule order.
- `CLAUDE.md`: start step 2 points at the schedule, and the repo table has a row for it.

## Session 15, 2026-11-07, branch `claude/session-15-live-build`

The plan rewritten for live build in lane B (low-code). A local session on Boroon's laptop. Started from `main` at PR 23's merge (`1fcac59`), after checking that PR 23 (Session 14) is merged.

Done:
- Read `CLAUDE.md`, the Session 14 entry, assessment sections 3, 3.5 and 7, and the plan parts the change touches. Checked Microsoft Learn for the YAML export doubt: the format reference, the Git integration FAQ and the `pac solution` reference, all cited in plan 5.6.
- Proposed the edits as a list (assessment section 7 items 1 to 7, 11 and 13, plus the lines elsewhere that would contradict the decision). Boroon said "Yes, as proposed", which took my picks on two choices: (A) the plan check diffs the PR's export against its base commit, in `static`, not against Test; (B) fix the contradicting lines now.
- Two of Boroon's forked sessions asked, by message, for two additions, and they were folded in under his yes: a clear definition of "driver" (item 13), and the low-code versus pro-code meanings of "builder" and "driver" (item 14). One claim in the second was corrected against plan 4.2: Lane B's code profile has no trusted driver. The orchestrator dispatches the task, an `agentStop` hook runs the fast checks, and the cloud agent opens its own PR.
- Edited `docs/sources/plan-v3.1.md` in place (now 2,659 lines):
  - **Bottom line and 2.1:** live build in a clause each; rule 5's note.
  - **5.1:** execution and lane-close rows, the flow text, and the new "Driver (low-code lane)" paragraph with Lane A's driver and the code profile.
  - **5.2:** the cloud agent example.
  - **5.4:** the reset gains leftover removal and a proof (export equals the reset commit, else Offline). A story resuming after a PARK or a NEEDS_WORK round resets to its own branch.
  - **5.5:** the per-story row and the gate row.
  - **5.6:**
    - The headless YAML export doubt, with the XML fallback.
    - "Builders and the drift gate" becomes "Live build, export as the record": the driver's export procedure and inventories; builders only for generators; code parts work the pro-code way; builders are low-code only.
    - A new lane drift check: a second export equals the PR head, and no component sits outside the solution.
    - The FlowAgent row and the plugin notes.
  - **5.7:** the `build`, `static` and `verify-in-test` rows. The trusted scripts drop `create_schema.py --plan`, `create_security.py --plan` and `sync_solutions.py`, and add `export_lane.py`, `plan_from_export.py` and a standards lint. The builder-protection paragraph is rewritten.
  - **5.10:** the floor inputs, the spec pass and the never-auto-merge line.
  - **5.11:** a PARK or a safe stop exports the lane first, or the next reset would wipe the work.
  - **5.12:** skills `lcp-live-build` (replaces `builder-pattern`) and `lcp-flow-patterns`, the new rules, and a context cap.
  - **Other sections:** 5.15, 6.3, 6.7, 7.3, 7.4 and 8.2 in wording.
  - **11.1:** spike 0.14 widened; new 0.18 (headless YAML export) and 0.19 (reset fidelity).
  - **11.2:** stages 1 and 3 and the stage 3 drift exit test.
  - **12:** new risk 12 (the YAML export doubt). Old 12 to 32 are now 13 to 33. Old 16 (now 17) is reworded for live build.
  - **14.4:** a new row for the decision, including "nothing changes for pro-code".
  - **15.1:** a new open question for the three spikes.
  - **Appendix A:**
    - The layout note and the job table.
    - In `build`, the step name and comments.
    - In `static`, the export-diff step and artifact.
    - In `verify-in-test`, the Test plan step is gone and the export plan is downloaded.
    - The pre-floor, verifier plan and floor read `export-plan.json`.
    - The YAML still parses (checked with PyYAML in a scratch venv).
  - **Appendices B and C:**
    - B.1 has four low-code rows remapped, plus a note that pro-code rules come at Stage 5.
    - The B.2 heading, B.4, and the B.6 rule names `export-additive` and `export-flow-logic`.
    - C.1 `lcp-executor`: live build, inventories first, flow patterns, no export commands, the loop, commits, the context cap.
    - C.3 reviewer point 1 (the export against `state.md`), and the C.4 layout.
  - **Appendix D:** the D.2 Finding states.
- **Beyond the approved list, small and needed for consistency:**
  - the 5.4 resume rule and the 5.11 export-before-park, without which live build loses parked work;
  - the 15.1 open question;
  - the bottom-line clause;
  - the 6.3 preset line;
  - the B.6 `flow-definition-logic` rename;
  - C.1 saying the agent commits only its own files.
- Kept as history: section 1's V3.1 change list, the 14.1 "builder protection" row, and the older 14.4 Build 3 row.
- Updated `CLAUDE.md`:
  - the plan row, the assessment row and the factory-gates row;
  - the line map (Session 15 line numbers; Appendix A now ahead of `factory-gates`);
  - the plan in brief, plus "builder" changed to "worker" or "executor" where it meant the agent;
  - Terms: Live build, Builder (low-code only), Driver (low-code lane), Driver (Lane A), Pro-code;
  - 33 risks, 19 spikes, and one open question.
- Read-only: the local clone of `GetAI-IP/factory-gates` (`85ad2b5`), to list the follow-ups accurately. Nothing changed there, on `getai.ghe.com`, in Azure DevOps or in the tenant.

Decisions:
- **Live build in lane B (low-code)** (Boroon, 7 November 2026). Agents build live in the lane. A trusted driver step, not the agent, exports and unpacks the solution, and that export is the PR's source. Builders stay only where Microsoft ships a generator: App Spec, `pac copilot`, code apps, PCF and plug-in source.
- The plan check diffs the export against the PR's base commit, in `static` (choice A, Boroon's yes to the proposal).
- "Driver" and "builder" are defined as above; pro-code is unchanged (Boroon's forked sessions, under his yes).

Files changed: `docs/sources/plan-v3.1.md`, `CLAUDE.md`, `docs/progress.md`. The vault copy and the assessment are unchanged.

Open items:
- The factory-gates follow-ups (Open items, top of this file). A laptop gate slice for later.
- Spikes 0.18, 0.19 and the widened 0.14 must pass before Stage 3. If 0.18 fails, the plan's fallback is XML for flows and tables, with canvas apps kept out of the night.
- (Since decided the same day, except item 15; see "Later" below.) Assessment section 7 items 8, 9, 10, 12, 14 and 15 are still proposals (standards seed, `getai-lcp` preset additions, one ADO project per engagement, mining set, "start my day", inventories as a blast-radius input; the last is partly done: the reviewer now reads the inventories).
- The one-pager and the Ways-of-Working page do not mention live build. Refresh them only if they are to be shared again.

Next steps:
1. Boroon: review this branch; a planning pull request when he asks.
2. A spike session in `factory-lane-1`: 0.18 and 0.19 together, then the widened 0.14 (flow by the Web API as `getai-fl1-exec`).
3. The factory-gates slice, on the laptop.

Later (7 November 2026, same branch, each at Boroon's word in this chat):
- **Precedence rule** (sent by a forked session, then agreed here): our plan wins on design. The Get AI Engineer's material is the default source for anything the plan does not settle: use it as it is or with the least change, and do not write our own. Where they clash, ours applies. Anything from the older ADO vault comes over anonymised, by a reviewed PR. Recorded in plan 14.4 and `CLAUDE.md`.
- **Item 10, ADO projects, all lanes:**
  - one ADO project per engagement, on "Agile build v1", and the vault's engagement projects can take it;
  - ADO is GET AI's and holds Kanban boards only;
  - code repos sit on GET AI's GitHub Enterprise, with pipelines and tests on GitHub Actions;
  - a project manifest `gate/projects/<proj>/project.json`;
  - one internal project for the factory's own build.
  Made in plan 6.4, Appendix D, the 5.1 work-queue row and 14.4.
- **Item 8** (low-code): `coding-standards.md` starts from the Get AI Engineer's 46 standards. "Rule" items become lints that can raise the floor; "judgement" items go to the reviewer. Plan 5.10 and 5.12.
- **Item 9** (low-code): five additions to the `getai-lcp` preset in plan 6.3: the values table, names at design time, reference components, the inventory check, and open questions split by who answers.
- **Item 12:** moved out of the current stages into a new last stage, **stage 9, "Learning from past engagements"**, with a mining agent of its own for every engagement type (plan 11.2, 7.3; heading now "Stages 1 to 9").
- **Item 14** (low-code): the delivery vault's "start my day", extended with the least change, is the reviewer's morning entry point (plan 2.1).
- **Item 15:** assessed for low-code and pro-code as a decision matrix in `docs/analysis/delivery-vault-assessment.md` section 10. Not in the plan yet; three decisions are waiting on Boroon. Section 7 of the assessment now has a status note.
- **ADO, read only, through Boroon's Azure CLI sign-in:**
  - No factory project exists in the `getai` organisation yet.
  - **"Agile build v1" exists**, inherited from Agile. Its types are Epic, Feature, User Story, Task, Bug, Risk, Issue and a few custom ones. It has **no Spike type**.
  - **Its User Story states do not match plan D.2.** Live: Proposed, Analysis, Awaiting business, Ready to build, Building, Testing, UAT Ready, In UAT, PROD Ready, In PVT, Blocked, Done. D.2 also has Queued, Awaiting review, Needs rework and Integrated, and has no Analysis, In PVT or Blocked.
  - Other projects may already use this process, so changing it is a Stage 2 job, to check first.
  - The organisation's project list names clients, so it is not copied here.
- **Item 15 decided** (Boroon):
  1. shared use raises the floor to at least 3 in both profiles (plan 5.10, B.1);
  2. pro-code inventories are made by the gate and never committed (plan 11.2 stage 5);
  3. a lint fails any inventory holding a value. Boroon said "agreed, but with reasons"; I read that as a lint whose failure gives its reasons (the entry, why values are barred, the fix), written in plan 5.6. Boroon confirmed this reading the same day.
  Low-code inventories are regenerated by the gate, which fails on a difference (`check_inventory.py` in Appendix A `static`). The B.6 verifier test now uses the inventory's used-by links. 14.4 has a row.
- **The internal ADO project `getai-overnight-ai-factory` is created** (Boroon named it). It is private, on "Agile build v1", through Boroon's Azure CLI sign-in, with Repos, Pipelines, Test Plans and Artifacts turned off, so it holds boards only.
- **The backlog is loaded:**
  - 312 work items: 11 Epics (stages 0 to 9, plus "Planning, research and skills"), 38 Features, 134 User Stories and 129 Tasks.
  - Past work is Done or Closed; future stages, spikes and open items are Proposed or New.
  - All are tagged `factory-build` and `seeded-2026-11-07`; spikes are User Stories tagged `spike`.
  - Drafted by a helper from this log and plan section 11, checked here, then created by a script that makes each item in its starting state and then moves it.
- **Time and tokens per story** (Boroon asked):
  - `tools/session_usage.py` totals them from the local transcripts, with forks and subagents included and duplicates removed. Active time leaves out gaps over 10 minutes.
  - Every story of Sessions 10 to 15 and the Ways-of-Working page has its session's totals in its body.
  - Sessions 1 to 9 ran in Claude's cloud, so their stories say "not recorded".
  - `CLAUDE.md` now has an end-of-session step to do this every time.
  - Session 15's numbers were refreshed at close on its four stories (ADO 2666, 2668, 2674, 2724): active 1 h 21 min, from 09:54 to 11:50 AEDT; 291,012 output tokens; 44,432,129 processed in all, 43,226,145 of them cache reads; from this session and its three forks.
- **ADO check after the load:** all 312 items (IDs 2425 to 2736) match the draft on type, state, title and parent. 26 Stories are Done and 108 Proposed; 78 Tasks are Closed and 51 New.

## Session 14, 2026-11-06, branch `claude/session-14-vault-assessment`

A fresh assessment of the Get AI Engineer's material and the 5 November call, for lane B (low-code). A local session on Boroon's laptop. Started from `main` at PR 22's merge (`63f83f2`), after checking that the Session 13 close-out (PR 22) is on `main`.

Done:
- Read `CLAUDE.md`, this log, the vault copy in full (`docs/sources/delivery-vault/`, 19 files), the call transcript (pasted in the chat, not stored here), plan sections 2, 5, 6, 7.3 and 11 and Appendices C and D, `docs/analysis/tshirt-sizing.md`, and the spike 0.2 and 0.3 READMEs.
- Read-only on `getai.ghe.com`: the vault has moved to `51fdde5` (two commits after our copy, 4 to 6 November: offline HTML onboarding guides, Mac notes, channel naming; nothing on building). No other repo of the Get AI Engineer's. The handbook holds no low-code standards.
- At Boroon's request in the chat, read-only in Azure DevOps: the Get AI Engineer's older Power Platform vault, `getai` organisation, project `GETAI-PowerPlatform`, repo `vault` (`main` at `5f26ede`), and the folder layout of its per-client source repos. It holds the Power Platform material the call described and the GHE vault lacks. Its folder names name clients, so nothing from it is copied here.
- Read Microsoft's `power-platform-skills` (commit `3ffa5b8`) and Microsoft Learn on source control with solution files, the YAML format, `pac solution` and cloud flows by code.
- Wrote `docs/analysis/delivery-vault-assessment.md`, verdict table first: 37 pieces judged (combine, replace, keep ours, gap), an inventory, a recommendation on how agents build, day versus night, dates by scenario, questions for the Get AI Engineer, 15 proposed plan edits, and where it differs from Session 13. The comparison with `delivery-vault-fast-track.md` was written after the draft, as asked.

Findings, in short:
1. **The older ADO vault has what we lack:** 46 Power Platform standards with stable IDs, each marked "rule" (34, for the gate's lints and floor) or "judgement" (12, for the reviewer); 8 flow patterns; an export and unpack procedure with inventories; a design template; full records of the past engagement. Verdict: the standards replace our unwritten `coding-standards.md` seed; the export procedure replaces the plan's thin export step (keeping our YAML format).
2. **How agents build:** recommend building live in the lane through supported tools, with the driver (not the agent) exporting the solution as the PR's source; builders only where Microsoft ships a generator. Microsoft's own source control page does not support editing extracted files. This would drop the per-component builders and their plan checks from the gate's unwritten scripts.
3. **Microsoft's pages disagree** on whether `pac solution unpack`, `clone` and `sync` write the YAML format. A spike is needed before Stage 3.
4. **Microsoft's Power Automate plugin signs in as a user** (`az login` plus MSAL); the canvas plugin needs an open Studio tab. Neither is a safe night assumption. Solution flows can be written through the Dataverse Web API, which Microsoft documents.
5. **New gap:** an unmanaged import does not remove components, so under live build a lane reset must prove the lane equals `integration`.
6. **Dates (estimates):** about one week earlier than the Session 13 baseline. One person: L0 trial week of 30 November, L1 from about 18 January 2027. With a second engineer and the Get AI Engineer's time: L0 about 23 to 27 November, Stage 3 exit about mid-December. The Get AI Engineer's time makes a live-engagement trial possible; it does not much speed the build.

Decisions: none. Everything in the assessment is a proposal.

Files changed: `docs/analysis/delivery-vault-assessment.md` (new), `docs/progress.md`, `CLAUDE.md` (map rows). The plan and the vault copy are unchanged. Nothing changed on `getai.ghe.com`, in Azure DevOps or in the tenant.

Open items:
- **How agents build: Boroon to decide** (assessment section 3). It changes plan 5.4, 5.6, 5.7, B.1 and C.1.
- Which of the 15 proposed plan edits to make (assessment section 7).
- The questions and asks for the Get AI Engineer (assessment section 6), including whether the ADO vault is retired and who owns the standards.
- The vault copy here is at `19877b8`; the source is at `51fdde5` (onboarding guides only). Refresh only if a later session needs them.
- The ADO vault stays in Azure DevOps. It names clients and holds engagement records, so any part the factory takes comes over anonymised, by a reviewed PR (rule 17).

Next steps:
1. Boroon: decide the build method, then which plan edits to make.
2. Boroon: send the Get AI Engineer the section 6 questions and asks.
3. Next spike session: either spike 0.6 (Copilot CLI on GHE.com), or a combined lane spike in `factory-lane-1`: headless YAML export, reset fidelity, and one flow created through the Web API as `getai-fl1-exec` (assessment section 3.4).

Later (7 November 2026, same branch, at Boroon's word):
- Added assessment section 3.5: live build against builders, side by side, 18 factors with green and red markers. Score: live build 10, builders 5, ties 3. Each builder win has a fix under live build, listed below the table.
- Renamed "the author" to "the Get AI Engineer" in the assessment, this entry and its map row, and changed his/him to they/them there. Session 13's file and older entries still say "the vault's author", as written.
4. A planning pull request for this branch, when Boroon asks.

## Session 13, 2026-11-05 to 06, branch `claude/session-13-spike-0-3`

Spike 0.3, Dataverse MCP with an app-only token. A local session on Boroon's laptop. Started from `main` at PR 19's merge (`e9e2741`); PR 19 (the Session 12 close-out) was checked as merged first. The ways-of-working one-pager (next entry) was a side task on the same branch; PR 20 took this branch to `main` up to that commit (`419b101`).

**Result: pass on both paths.** Exit test met (run 36819036, 6 November 2026): a read and a create succeeded headless through the Dataverse CLI's local proxy and through the remote `/api/mcp` endpoint, as `getai-fl1-exec` signed in by GitHub OIDC, no secret. Versions: `@microsoft/dataverse` **1.0.88** (tarball `sha512-QxxPjz7C...I49xWzw==`, the registry's value), pac **2.4.1** on .NET `10.0.x`, Node `lts/*` (v26.13.0). What broke along the way, all fixed in the session: run 2 was refused on both paths until the app was on the allowed list (by design); the first credential save lost the `r` of `repo:`; the allowed-client unique name needed a publisher prefix.

Done:
- Read the Dataverse MCP docs (local proxy, remote endpoint, allowed clients, CLI reference, tools, FAQ, preview tools) and the npm package `@microsoft/dataverse` 1.0.88 in full except its native binaries: no dependencies, no install scripts, a 1 KB launcher that starts a bundled binary, updates only on an explicit `install`.
- Read-only checks in the tenant (Boroon's `az` sign-in): the Dataverse API publishes `user_impersonation` and `mcp.tools`, both delegated, and no app roles; the Dataverse CLI app has no service principal (never consented); `getai-fl1-exec` had no credentials, only Graph `User.Read`.
- Wrote `docs/plans/spike-0.3/probe.yml` (one job, `workflow_dispatch` from `main` only, `id-token: write` and `contents: read`, no secrets; three actions pinned to the gate's commit SHAs, checked with `git ls-remote`; pac 2.4.1 on .NET `10.0.x`; the Dataverse CLI from a tarball checked against the registry's `sha512`, installed offline with scripts off), `mcp_probe.py` (standard library MCP client for stdio and streamable HTTP; never prints a token; clean-up deletes only `spike-0.3 probe` rows this app created) and `README.md` (portal steps, run order, results, findings). 48 local checks against fakes passed; the harness stayed in the scratchpad.
- At Boroon's word: created private `GetAI-IP/mcp-probe` (repo 5331556) and pushed `4ab9682`, then `237ac5b` (the telemetry opt-out). Run 1 (36506161, claims only) passed. Boroon added the federated credential `mcp-probe-fl1-exec` (the first save had `epo:` for `repo:`; a read-back caught it and he fixed it), checked the GA MCP toggle is on, and left the Preview toggle alone. Run 2 (36783926, reads only, `getai-fl1-exec` not yet allowed): both paths refused with 403 by the allowed-clients check. Boroon then added `getai-fl1-exec` to the allowed MCP clients (unique name `new_getaifl1exec`, after `getaifl1exec` was refused for lacking a publisher prefix); read back as enabled, with the right app ID, at 01:10:58 UTC on 6 November.

- Run 3 (36819036, `write=true`, started 03:22 UTC): both paths passed initialize, `tools/list` (15 tools), `read_query` (`SELECT TOP 1 name FROM organization` gave `factory-lane-1`), `create_record` (`account`, `spike-0.3 probe (local)` and `(remote)`) and a read-back. The clean-up step found both rows by name and by `getai-fl1-exec`'s application user as creator, deleted them (HTTP 204) and found none left. Checked again read-only under Boroon's sign-in: no `spike-0.3` row, `account` empty. No token-shaped string in any of the three logs.
- **Clean-up, at Boroon's word:** deleted `GetAI-IP/mcp-probe` after a last look (three files, `main` only, environment `fl1-exec`, no secrets, three runs); it returns 404. Deleted the federated credential `mcp-probe-fl1-exec` with `az ad app federated-credential delete`; `getai-fl1-exec` again has no federated credentials, secrets or certificates. **Kept** the allowed MCP client entry `new_getaifl1exec` for Stage 3 (Boroon's choice).

Findings: the 13 in `docs/plans/spike-0.3/README.md`, "Findings". In short:
1. `/api/mcp` accepts an app-only token with no `roles` or `scp`; tool calls work once the app is on the allowed list. Before that: 403 naming the app, not 401.
2. The allowed list is checked by the token's app ID. The lane's own app needs the entry; the Dataverse CLI app, its consent and its entry are not needed.
3. The local proxy forwards the job's token and shows upstream errors to the client only as `-32603 An error occurred`; keep its stderr in the night's trace.
4. The Dataverse CLI does not see pac's profiles (federated, Linux); `dataverse auth create --githubFederated` works first time.
5. Its token cache is unencrypted on Linux; remove the profile at job end.
6. `dataverse mcp --validate` advises the wrong app for an app sign-in.
7. It sends usage data unless `DATAVERSE_TELEMETRY_OPT_OUT=1`.
8. An allowed MCP client is a solution component (`allowedmcpclient`); its unique name needs a publisher prefix; it can ship in a solution or come from `dataverse mcp allow`.
9. The package pins properly: no dependencies, no install scripts; tarball plus `sha512` plus offline install works; `npx` skips the hash check.
10. Read a federated credential back before the first run.
11. MCP writes are attributed to the lane's application user.
12. The tool list differs from Microsoft's page (no `search_data`, no `invoke_api`, an undocumented `create_skill_resource`); `create_record` takes `item` as an object.
13. Billing unclear: nothing refused without a Copilot Credit source; metering unchecked.

Decisions (Boroon, 6 November 2026): use the GA MCP toggle and leave Preview off; the allowed-clients entry stays for Stage 3; the scratch repo and credential are deleted.

Plan edits, proposed and then **made at Boroon's word** ("Make the edits"), the same session. 9 lines changed in `docs/sources/plan-v3.1.md`, none added (still 2,604 lines), so every line number in `CLAUDE.md` still holds:
- Line 509 (bootstrap step 5): name the lane's execute app as the allowed MCP client; the GA toggle only; the entry's unique name needs a publisher prefix and can ship in a solution or come from `dataverse mcp allow`.
- Line 594 (remote `/api/mcp`): app-only token accepted, no `roles` or `scp` needed, allowed list checked by the token's app ID (spike 0.3); usable from a runner job as the lane's execute identity; still not on the cloud agent.
- Line 595 (local proxy): "Profiles compatible with pac" becomes "own profiles; does not see pac's; `auth create --githubFederated` works on GHE.com"; "After the stage 0 app-only spike passes" becomes "passed 6 November 2026; preview package; pin 1.0.88 by hash; `DATAVERSE_TELEMETRY_OPT_OUT=1`; keep its stderr; remove the profile at job end".
- Line 601 (night default): MCP is cleared for night use as the execute identity; writes stay on pac and trusted Web API scripts until Stage 3 decides; MCP writes are recorded against the lane's application user; drift check unchanged. The line says the fact-lookup question is open. **Still Boroon's call:** whether MCP becomes the night default for fact lookups (lines 846 and 954 already allow it).
- Line 614 (click-ops table, "Enabling features per environment"): the MCP client entry can be code; the feature toggle stays a bootstrap step.
- Line 900 (other meters): spike 0.3's MCP reads and creates were not refused with no Copilot Credit source; metering unchecked.
- Line 1379 (row 0.3): passed 6 November 2026, Session 13, both paths.
- Line 1427 (risk 14): add "Dataverse CLI pinned by tarball hash" to the answer.
- Line 1546 (open question): answered yes, both paths, spike 0.3.

Files changed: `docs/plans/spike-0.3/README.md`, `probe.yml`, `mcp_probe.py` (new), `docs/sources/plan-v3.1.md` (9 lines), `docs/progress.md`, `CLAUDE.md`. On `getai.ghe.com`: `GetAI-IP/mcp-probe` created and deleted. In the tenant (Boroon in the portals): the credential `mcp-probe-fl1-exec` added and deleted; the allowed MCP client `new_getaifl1exec` added and kept. In `factory-lane-1`: two test rows created and deleted. Nothing in `GetAI-IP/factory-gates` changed. Dependabot #9 to #11 untouched. `protect-main`, `release-protection`, the gate's rulesets and the four other orgs untouched. No secrets, no client data. Not recorded in this public repo: the tenant ID, the app ID, and the Dataverse org, user and row IDs (they were in the private run logs, now deleted with the repo).

Open items: the billing check and the kept MCP entry (both in Open items above); whether MCP becomes the night default for fact lookups; the gate's unpinned Copilot CLI install (Open items).

Next steps:
1. Done: the plan edits, at Boroon's word. Still open: whether MCP becomes the night default for fact lookups (Boroon).
2. Boroon: check Copilot Credit use for `factory-lane-1` in the Power Platform admin centre.
3. A planning pull request for this branch, when Boroon asks.
4. The next stage 0 spike in plan 11.1.

Later the same day (close-out, branch `claude/session-13-close-out`, from `main` at PR 21's merge, `47ead67`):
- **Boroon merged planning PR 21** (https://github.com/boroonmahanta/overnight-ai-factory/pull/21) at 06:02 UTC: runs 2 and 3, the findings, the clean-up record and the nine plan edits.
- **Where the build stands, 6 November 2026.** Stage 0 (17 spikes) and Stage 1 (safety net) run side by side over days 1 to 14; no start day is set formally (about day 6 if counted from the plan's date, 1 November). Stage 0: 0.2 and 0.3 passed, 0.9 closed, 0.1 half done (the credit ruling is accepted; the Mode A and Mode B billing profiles, the test cost centre and the invoice check are not recorded anywhere in this log, and the invoice check takes one to three weeks, so it is the long pole); 13 not started. Stage 1: the gate repo, workflow, rulesets (as files), CODEOWNERS template, hash manifest and 154 tests are built; the gate has never run as a gate, 20 of its scripts are unwritten, the rulesets are not applied (move step 12), `factory-test` and its identity and test user do not exist, and the Spec Kit presets, glossary and ADR templates, Playwright kit v0 and session mining are not started (they need their own planning session). Stages 2 to 8 are not started, though `factory-lane-1` and `getai-fl1-exec` (Stage 3 objects) exist from the spikes.
- **Proposed next session:** spike 0.6, Copilot CLI on GHE.com (the night shift's engine, and an open question in `CLAUDE.md`). If the vault's author has sent the Power Platform pieces by then, combine it with spike 0.14 as in `docs/analysis/delivery-vault-fast-track.md`, step 2. Alternatives: confirm or start spike 0.1's billing half (it is the long pole), or the Stage 1 planning session for presets, templates, the Playwright kit and mining.

- **Delivery vault read, fast-track analysis written** (at Boroon's word, after his 5 November call with the vault's author, a lane 1 low-code engineer). Read `AI-Business-Solutions/delivery-vault` on `getai.ghe.com` read-only (commit `19877b8`, 19 files); copied it verbatim to `docs/sources/delivery-vault/` (every file matches the source's blob hash; scanned: no client names, staff names, emails or secrets; `PROVENANCE.md` added). Wrote `docs/analysis/delivery-vault-fast-track.md`, with client names left out because this repo is public. Findings: the vault is a stack-neutral day-time kit (four skills, operating rules, templates) that fits the day gate and L0; the Power Platform pieces described on the call (naming standards, solution export and unpack, build self-tests, use of Microsoft's skills) are not in it yet. Proposed: ask the author for those; run spikes 0.6 and 0.14 together in `factory-lane-1`; pilot on the author's current engagement, limited to work with no client connections, if it is T1; start session mining with that team now. Boroon: client-tenant lanes are a later stage. The plan is not changed.

Files changed (close-out): `docs/progress.md`, `CLAUDE.md` (two map rows), `docs/analysis/delivery-vault-fast-track.md` (new), `docs/sources/delivery-vault/` (new, 19 files plus `PROVENANCE.md`).

## Ways-of-working one-pager, 2026-11-05, branch `claude/session-13-spike-0-3`

A side task in the Session 13 folder, separate from spike 0.3. Spike 0.3 still needs its own entry.

Done:
- Wrote a one-pager for GET AI low-code and pro-code FDE squads on how the factory works, for technical and non-technical readers. Built on the GET AI design system ("GET AI Diagrams" artifact: tokens, `bundle.css`, logo, three icons).
- Sections: where we are; in one minute; a story's path through ADO plus the Factory Eligible checklist; a day and a night (a 06:00 to 06:00 timeline, then five phases, each with "You" and "Under the hood"); which lane (low-code and pro-code side by side); size the work (XS to XL, the six questions); Merge Danger and the trust ladder (a 0 to 10 floor scale with examples, L0 marked "We are here"); who does what; your rhythm; 13 of the 19 rules and a glossary; stages and key dates.
- Boroon's layout changes (version 3): Day gate is phase 1 and Triage phase 2; the Night card head is solid electric blue like the night shift bar, and the Morning head solid turquoise like the review bars; Lane A sits above Lane B, code in the pro-code panel; "A story's path" comes before "A day and a night".
- Sources: plan V3.1 sections 2, 4, 5.5, 5.10, 5.11, 6.4 to 6.7, 7.3, `docs/analysis/tshirt-sizing.md`, and this log.
- Published as a private artifact, https://claude.ai/artifact/Ufn9wxxTA29eCRCLWHn9sg (version 3; version 2 lined up the five phase cards by section). Checked in headless Firefox at desktop and phone width.

Decisions:
- Left out the skills per size (still proposals) and most cost figures (kept one line: human minutes are about 80% of a story's cost, model).
- Left out the old one-pager's "client work runs at cash", since credits for client work were accepted on 2 November 2026.
- Boroon asked what PARK stands for. It is not an acronym: it is the word "park", written in capitals because the agent prints `PARK: <instruction>` as its last line. The page does not say this yet.

Files changed: `docs/one-pager/GET-AI-Factory-Ways-of-Working.html` (new), `CLAUDE.md` (the `docs/one-pager/` row), `docs/progress.md`.

Open items:
- The artifact is private. Boroon shares it with the team from the page's Share menu.
- The older `GET-AI-Overnight-Factory-one-pager.html` still says client work runs at cash. Update or retire it.
- The page's "Where we are" box and status section are true at 5 November 2026. Refresh them as stages pass.

Next steps:
1. Share the artifact with the squads.
2. Optional: add "PARK is the word park, not an acronym" to the page's glossary.

## Session 12, 2026-11-04, branch `claude/session-12-spike-0-2`

Spike 0.2, GHE.com OIDC with pac. A local session on Boroon's laptop. Started from `main` at PR 17's merge (`129c285`).

**Result: pass.** Exit test met: `pac org who` returned the application user in both cases, a job started by hand and the same job inside a ruleset workflow with a `job_workflow_ref` subject.

Done:
- Session 11's log was not on `main`. At Boroon's word, opened planning PR 17 for `claude/session-11-dependabot`; he merged it; this branch was made from the new `main`.
- Read-only checks on `getai.ghe.com`: `GetAI-IP` allows all actions, SHA pinning is not forced, the default token is read-only. The enterprise policy could not be read (the token lacks `admin:enterprise`). No org OIDC subject template exists. `protect-main` covers three named repos only. The discovery document at `https://token.actions.getai.ghe.com/.well-known/openid-configuration` has that issuer and lists `job_workflow_ref` and `issuer_scope`.
- pac goes in with `dotnet tool install`, so `microsoft/powerplatform-actions` is not needed (and the policy would allow it). Pinned to 2.4.1, the gate's pin. The only action is `actions/setup-dotnet` v5.4.0, pinned to `26b0ec14…`, checked against the tag with `git ls-remote`.
- Wrote `docs/plans/spike-0.2/probe.yml` (hand start or `workflow_call`; prints chosen claims, never the token; pac only when an app ID is given; inputs checked as GUIDs and a `crm6` URL) and `required.yml` (the ruleset caller, `pull_request` only, calls `probe.yml@main`). Neither checks anything out. Local checks: YAML shape, one pinned action, the claims step against a fake token server (audience sent; token, signature and request token never printed; unlisted claims not printed), the input checks with good and bad values.
- At Boroon's word, on `getai.ghe.com`: created private `GetAI-IP/oidc-probe` (repo 5328416) and pushed `f7de924` (`probe.yml`, README) and `ac9b369` (`required.yml`, with the real IDs; the planning copy has placeholders); created private `GetAI-IP/oidc-probe-target` (repo 5328491) with a README; set `oidc-probe`'s Actions access to the org; set an OIDC subject template on `oidc-probe-target` only (`use_default: false`; `repo`, `context`, `job_workflow_ref`); created the org ruleset `oidc-probe-required` (id 50511: default branch of `oidc-probe-target` only, by repo ID; rule `workflows`, `required.yml` at `refs/heads/main` from `oidc-probe`; active; no bypass); pushed branch `probe-pr` and opened PR 1 in `oidc-probe-target`; re-ran its job. The first run in each repo created environment `fl1-exec` there (no protection rules).
- Boroon, in the portals: Entra app `getai-fl1-exec` (single tenant, no API permissions, no secret, no certificate) with two federated credentials; environment `factory-lane-1` (Sandbox, Managed, Australia, Dataverse, AUD); its application user with System Administrator. The steps are in `docs/plans/spike-0.2/README.md`.

Case 1, started by hand (claims run 36381961, then pac run 36384161):
- `iss`: `https://token.actions.getai.ghe.com`. `aud`: `api://AzureADTokenExchange`.
- `sub`: `repo:GetAI-IP@801576/oidc-probe@5328416:environment:fl1-exec`. The immutable form with owner and repo IDs, because the repo was made after 15 July 2026.
- `job_workflow_ref`: `GetAI-IP/oidc-probe/.github/workflows/probe.yml@refs/heads/main`.
- pac 2.4.1 (`.NET 10.0.14`): `'<app id>' authenticated successfully`, `Connected to... factory-lane-1`; `pac org who`: `Connected as <app id>`, with the application user's User ID.

Case 2, inside the ruleset workflow (run 36385301 on PR 1; event `pull_request`, `ref` `refs/pull/1/merge`):
- `sub`: `repo:GetAI-IP@801576/oidc-probe-target@5328491:environment:fl1-exec:job_workflow_ref:GetAI-IP/oidc-probe/.github/workflows/probe.yml@refs/heads/main`.
- `job_workflow_ref` names the central `probe.yml`, not the caller `required.yml`. So check (c) is true within one org.
- `workflow_ref`: `GetAI-IP_tqa7h098/oidc-probe/.github/workflows/required.yml@refs/heads/main`, with the enterprise suffix.
- Attempt 1 failed as expected (no credential yet): `AADSTS700213: No matching federated identity record found for presented assertion subject '...'`. Attempt 2, seconds after Boroon saved the second credential, failed the same way, though the saved subject, issuer and audience matched the presented ones byte for byte (read with `az ad app federated-credential list`, read-only). Attempt 3, about four minutes later, passed: `pac org who` returned the same application user (same User ID as case 1).
- No token-shaped string (`eyJ`) in any log of either case.

Findings:
1. On GHE.com a new repo's subject is the immutable form, `repo:<org>@<org-id>/<repo>@<repo-id>:...`, and the IDs stay in a customised subject too. The repo-level subject API now also returns `use_immutable_subject` and `sub_claim_prefix`.
2. A wrong subject does not fail silently in practice: through pac, Entra's `AADSTS700213` names the subject it was shown. Reading the subject from a first run is still the right order.
3. A new federated credential took a few minutes to start working. Wait about five minutes after saving one before the first run.
4. App-only sign-in to Dataverse needed no API permission on the app registration.
5. `gh run view` cannot show a ruleset run: it looks for the workflow in the target repo and gets 404. Read it with `gh api repos/<target>/actions/runs/<id>/jobs` and `.../actions/jobs/<id>/logs` (`--allow-escape-sequences`, then strip colour codes).
6. pac 2.4.1 is built for .NET 10 only; the gate sets up .NET 8 (Open items).
7. The `workflow_ref` claim carries the `_tqa7h098` suffix; `sub` and `job_workflow_ref` do not (Open items, five orgs).

Not tested: a caller in another org calling a `GetAI-IP` reusable workflow (check (c) across orgs); an environment with protection rules; `merge_group`; the gate's own `lcp-gate.yml`; self-hosted runners.

Plan edits, proposed and then **made at Boroon's word** ("make the proposed plan edits now"), the same session. 11 lines changed in `docs/sources/plan-v3.1.md`, none added, so every line number in `CLAUDE.md` still holds:
- Lines 256 and 445 ("No source confirms it on GHE.com", "Nobody has confirmed `--githubFederated` on GHE.com"): confirmed by spike 0.2, 4 November 2026.
- Line 469 (subject): give the immutable form as the default for new repos, with the example from case 1.
- Line 470: replace "[inference; untested for ruleset workflows]" with "tested in spike 0.2 within one org, through a reusable workflow called by a ruleset workflow; across orgs untested". Also `getai/factory-gates` to `GetAI-IP/factory-gates`. Added while editing: the subject names the project repo, so the Test identity needs one credential per project repo plus one for triage; and the `workflow_ref` suffix.
- Line 471: add that pac shows `AADSTS700213` with the presented subject, and that a new credential takes minutes to work.
- Line 473: drop "[inference]" on `ACTIONS_ID_TOKEN_REQUEST_URL`; add that pac 2.4.1 needs .NET 10. Added while editing: the app registration needs no API permission.
- Line 469 also says that a rename or re-creation breaks the credential, since the name and the IDs are both in the subject.
- Line 1378 (row 0.2): mark passed, 4 November 2026, Session 12.
- Line 1420 (risk 7): lower it. The fallback stays for code apps (`pa app push` needs a secret) and self-hosted runners.
- Line 1543 (open question): answered yes, within one org.
- Appendix A lines 1757 and 1883: `dotnet-version: 10.0.x`.

Files changed: `docs/plans/spike-0.2/README.md`, `probe.yml`, `required.yml` (new), `docs/sources/plan-v3.1.md` (11 lines), `docs/progress.md`, `CLAUDE.md`. On `getai.ghe.com`: the two scratch repos, their settings and the ruleset above. Nothing in `GetAI-IP/factory-gates` changed. Dependabot #9 to #11 untouched. `protect-main`, `release-protection` and the four other orgs untouched. No secrets, no client data. The tenant ID and app ID are not recorded in this public repo.

Open items: only check (c) across orgs (with the callers build). The clean-up, gate PR 12 and plan row 0.9 are done (close-out, below).

Next steps:
1. Done: the plan edits, at Boroon's word.
2. Done: the scratch clean-up (below).
3. Done: gate PR 12, merged by Boroon (below).
4. Spike 0.3 (does Dataverse MCP accept an app-only token?) can reuse `getai-fl1-exec` and `factory-lane-1`.

Later the same day (close-out, branch `claude/session-12-close-out`, from `main` at PR 18's merge, `d151ef1`):
- **Boroon merged planning PR 18.** At his word ("shall we close what is still open now?", then each item ticked):
- **Scratch deleted** on `getai.ghe.com`, each looked at first: the org ruleset `oidc-probe-required` (id 50511), then `GetAI-IP/oidc-probe-target` (with its PR 1 and environment) and `GetAI-IP/oidc-probe`. Both repos now return 404. `protect-main` is the only org ruleset left.
- **Both scratch credentials deleted** from `getai-fl1-exec` with `az ad app federated-credential delete`, under Boroon's sign-in. The app now has none.
- **Leftover branch deleted:** `point-workflow-at-getai-ip` in `GetAI-IP/factory-gates`, after checking its tip (`96a7bc1`) is in `release` (PR 6, merged 3 November 2026). Left: `release` and the three Dependabot branches.
- **Gate PR 12** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/12), branch `dotnet-10` from `release` at `d0e19ed`, one commit `fa2e92b`: `dotnet-version: 10.0.x` in `build` and `verify-in-test`; new test `test_setup_dotnet_matches_the_pac_pin` (maps pac 2.4.1 to `10.0.x`, only those two jobs set up .NET, a new pac pin fails until its framework is checked); README at 154 tests with the new check. Locally, after clearing Finder files: 154 tests `OK`, manifest and rulesets silent, no hashed file changed. The test failed on five broken copies (either job on `8.0.x`, pac 2.14.1, the version line removed, a third `setup-dotnet` in `static`) and passed on the unchanged copy. A local trial merge with Dependabot #10, discarded: clean, 154 tests `OK`. On the PR, `self-test` passed (run 36419851) and `lcp-gate` is red at `map lane` as expected (no gate reader App). Dependabot #9 to #11 untouched.
- **Boroon merged gate PR 12 at 12:37 UTC** (merge commit `85ad2b5`). On the laptop: Finder files cleared, `release` at `85ad2b5`, **154 tests `OK`**, manifest and rulesets silent, both jobs on `10.0.x`. The `dotnet-10` branch went on its own on `getai.ghe.com`; the local copy is deleted. Planning PR 19 holds this close-out.
- **Plan row 0.9 marked closed** (one line in 11.1, line 1385). Spike 0.9 closed in Session 10. No lines added, so `CLAUDE.md` line numbers hold.

Files changed (close-out): `docs/sources/plan-v3.1.md` (line 1385), `docs/progress.md`, `CLAUDE.md`. In `GetAI-IP/factory-gates`: branch `dotnet-10` (`.github/workflows/lcp-gate.yml`, `tests/test_workflow.py`, `README.md`).

## Session 11, 2026-11-04, branch `claude/session-11-dependabot`

The five Dependabot pull requests in `GetAI-IP/factory-gates`. A local side session on Boroon's laptop, started by the Session 10 session. Started from `main` at PR 15's merge (`985f454`). Another session was using the laptop folder on `claude/session-10-repo-home`, so this branch was made in a separate worktree and the shared folder's branch was not switched.

Done:
- PR 15 (Session 10 planning) checked: merged into `main` on 4 November 2026.
- Gate clone, before any change: Finder files cleared (none found), `release` at `0b05d84`, up to date. 151 tests `OK`, `manifest.py verify` and `make_rulesets.py check` silent.
- Read the release notes for every major version crossed, and each README's breaking-change section. Checked each against how `lcp-gate.yml` (and `self-test.yml` for checkout) uses the action. Every job runs on `ubuntu-latest`.
- Checked every pin with `git ls-remote` on github.com: each new commit ID is the tag's commit (`azure/login` v3.1.0 is an annotated tag; it resolves to the pinned commit), and each old pin matched too.
- At Boroon's word: `@dependabot rebase` on #2, #3 and #4. Dependabot rebased all three onto `0b05d84`. **The #4 rebase also moved the checkout pin in `self-test.yml`**, so no `recreate` was needed (the Session 10 inference held).
- At Boroon's word, pushed one commit to each of two Dependabot branches, after running the checks on the branch merged into `release`:
  - #1, `0310952`: the comment now says `# v3.1.0`. Dependabot had moved the commit but left `# v2.3.1`, because the comment had a note after the version. The note ("for Key Vault ... and Blob") moved to its own line above, so the `uses:` line ends with the version.
  - #5, `c97ee08`: the four `download-artifact` pins move from v4.3.0 to v8.0.2 (`9000827ccba6bdab643e8b6fd33ac0654aef8333`, checked against the tag), so the `map` to `build` hand-off moves in one merge.
- `self-test` green on all five current heads (runs 36280921, 36280741, 36280751, 36280761, 36281156; 151 tests `OK` each). `lcp-gate` red on all five as expected: `map lane` stops at the token step because the gate reader App does not exist.
- All five merged in a row into a local copy of `release`: no conflicts, 151 tests `OK`, manifest and rulesets clean, no old pin left, every `uses:` comment ends with its version. So the order does not matter.
- Scratch worktrees removed. The gate clone is back on `release`, clean. Nothing merged, closed or set on `getai.ghe.com`. Rulesets untouched.

Verdicts (all five: merge; Boroon merges, one at a time):
- **#1 `azure/login` 2.3.1 to 3.1.0: merge.** v3.0.0 only moved Node 20 to 24. v3.0.2 hardened the PowerShell path (we use the CLI path). v3.1.0 adds opt-in inputs only. The gate passes `client-id`, `tenant-id`, `allow-no-subscriptions`, all unchanged.
- **#2 `actions/create-github-app-token` 2.2.2 to 3.3.0: merge.** v3.0.0: Node 24, and behind a proxy it now needs `NODE_USE_ENV_PROXY=1` (hosted runners have no proxy). v3.1.0 deprecates `app-id` for `client-id`; `app-id` still works with a warning. `owner`, `repositories`, `private-key` and the `token` output are unchanged.
- **#3 `actions/setup-node` 4.4.0 to 7.1.0: merge, plus a follow-up.** v5 Node 24 and automatic npm caching; v6 limits it to npm and removes `always-auth`; v7 is ESM and drops the dummy `NODE_AUTH_TOKEN`. None touches us: no `cache`, `registry-url` or `always-auth`, and the auto cache reads only `$GITHUB_WORKSPACE/package.json` (read in the v7.1.0 source), which the gate does not have (checkouts go to `pr/` and `gate/`).
- **#4 `actions/checkout` 5.1.0 to 7.0.1: merge.** v6 keeps persisted credentials in a separate file (we always set `persist-credentials: false`). v7 refuses fork code only on `pull_request_target` and `workflow_run` (the gate uses `pull_request` and `merge_group`). Our v5.1.0 pin already had the July 2026 backport. Its `self-test` run used v7.0.1 for real on the GHE.com runner.
- **#5 `actions/upload-artifact` 4.6.2 to 7.0.2, with `download-artifact` to 8.0.2: merge.** Upload v5 and v6 are Node 24; v7 adds opt-in unzipped uploads (`archive: false`) and ESM. Download v5 changed paths only for `artifact-ids` (we use `name`); v8 skips unzipping non-zip files and **fails on a digest mismatch by default**, which suits the hand-off of hash-checked scripts. The gate's inputs (`name`, `path`, `if-no-files-found`, `retention-days`) are unchanged, and the `test_workflow.py` hand-off tests pass.

Findings:
- `self-test` checks that pins are well formed and the tests pass. It does not run the five actions as the gate does. Two small real signals: #4's `self-test` ran checkout v7.0.1, and #2's `map lane` ran `create-github-app-token` v3.3.0 up to its new error ("The 'client-id' (or deprecated 'app-id') input must be set"). The rest run for real only once `lcp-gate` can run, after the gate reader App exists.
- Dependabot updates the version comment only when the comment is the version alone (seen on #1; the exact rule is my inference). The pin test allows text after the version, so a stale comment passes.
- No test makes one action use one pin across both workflows. Had #4 missed `self-test.yml`, `self-test` would still have passed.
- Four of the five were still based on the original split (`f91750e`), before PR 6 and PR 7. Only #4 had been rebased once. GitHub showed all five as mergeable.
- After a human push, Dependabot no longer rebases #1 or #5. Neither conflicts with the others.

Follow-ups found (1 to 3 done in gate PR 8, below):
1. In `lcp-gate.yml`, `package-manager-cache: false` on both `setup-node` steps. The README advises it for jobs with secrets (`verify-in-test` has OIDC and Key Vault). It cannot fire today; this keeps it off if a `package.json` ever lands at the workspace root.
2. Tighten the pin tests: a `uses:` comment must be `# vX.Y.Z` and nothing else, and one action has one pin across all workflows.
3. A Dependabot `groups:` entry for `upload-artifact` and `download-artifact`, so they arrive as one pull request.
4. Not done: when the gate reader and holdout reader Apps are made, `client-id` instead of `app-id`. If `verify-in-test` moves to a self-hosted runner: runner v2.327.1 or later.
- Dependabot's next wave, now its five slots are free: likely `setup-python` v5.6.0, `setup-dotnet` v5.4.0, `codeql-action` v3.39.1. Same routine.

Later the same day:
- **Boroon merged #1 to #5** between 01:51 and 01:52 UTC, in number order (merge commits `d6c9bff`, `9edd7fd`, `734cfed`, `cd2fbef`, `ad92400`). Dependabot's branches went on their own.
- On the laptop after the merges: Finder files cleared, `release` at `ad92400`. 151 tests `OK`, manifest and rulesets clean, no old pin left, every `uses:` comment ends with its version. No new Dependabot pull request yet.
- At his word ("Yes, after merges", then "Push and open PR"): **gate PR 8** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/8), branch `pin-upkeep`, one commit `32221a4`, follow-ups 1 to 3:
  - `lcp-gate.yml`: `package-manager-cache: false` on both `setup-node` steps.
  - `tests/test_workflow.py`: the comment rule now ends at the version; new test `test_setup_node_never_caches` (only in `verify-in-test` and `danger`, flag `false`, no `cache`).
  - `tests/test_self_test_workflow.py`: the same comment rule; new test `test_each_action_has_one_pin_and_one_version_across_all_workflows`, keyed by owner and repo.
  - `.github/dependabot.yml`: group `artifact-pair` for the two artifact actions, and a note to keep the comment to the version alone. Untested: whether GHE.com's Dependabot honours the group.
  - `README.md`: 153 tests, the new checks, how they were proved.
  - Broke a copy 12 ways (text after a version in either workflow, no comment, the cache flag dropped from either job or set true, `cache: npm`, a third `setup-node`, the self-test checkout on the old pin, one gate checkout left behind, one `download-artifact` left behind, one commit with two version comments). Each failed; the unchanged copy passed.
  - 153 tests `OK`, manifest and rulesets clean, locally and in a fresh clone. No hashed file changed.
  - CI on PR 8: **`self-test` passed** (run 36304241, on `32221a4`, 153 tests `OK`). `lcp-gate` red as expected (`map lane`, run 36304246). The app bound PR 8 and watches its checks. Auto-fix is off; it would only chase the expected `lcp-gate` failure.
- The planning branch merged `main` (PR 16, "where things live") with no conflicts. The planning repo is public (PR 16); this entry adds no secrets, only names, commit and run IDs of the kind already here.
- **Boroon merged gate PR 8 at 03:09 UTC** (merge commit `d0e19ed`; its tree equals PR 8's head tree). On the laptop: Finder files cleared, `release` at `d0e19ed`, **153 tests `OK`**, manifest and rulesets clean. The `pin-upkeep` branch went on its own on `getai.ghe.com`; the local copy is deleted. No pull request is open in the gate repo.

Files changed: `docs/progress.md`, `CLAUDE.md`. In `GetAI-IP/factory-gates`: commits `0310952` (#1) and `c97ee08` (#5) on Dependabot branches, `.github/workflows/lcp-gate.yml` only; PR 8 (`.github/workflows/lcp-gate.yml`, `.github/dependabot.yml`, `README.md`, two test files). No hashed file changed.

Open items: follow-up 4 waits for the reader Apps. The leftover branch `point-workflow-at-getai-ip`. PR 8 and the five Dependabot pull requests are merged.

Next steps:
1. Done: Boroon merged gate PR 8 on 4 November 2026; `release` passes 153 tests.
2. The next Dependabot wave, one at a time, same routine. If `upload-artifact` and `download-artifact` arrive apart despite the group, note it.
3. Checks (a), (c), (d) on `getai.ghe.com`, then the callers build (next slice 6).
4. Step 12, the rulesets, once the three teams exist and the approval stopgaps are undone. `apply --yes` only when Boroon says so.

## Session 10, 2026-11-04, branch `claude/session-10-gate-upkeep`

Gate repo upkeep and the self-test workflow (next slice 2). A local Claude Code session on Boroon's laptop, so it could reach `getai.ghe.com`. Started from `main` at PR 14's merge (`8cbeabe`).

Done in this repo:
- The laptop folder `/Users/Local VS Code/10-overnight-ai-factory` held plain files, not a git clone. I made it one in place (`git init`, fetch `origin`, branch from `main`). Nothing was overwritten. `.git/info/exclude` keeps the laptop-only items out of git: `/factory-gates/` (the gate clone), `/Research/`, `/Research.zip`, `/plan.md`, `.DS_Store`, `/.claude/settings.local.json`.
- Current state: PR 14 merged on 4 November 2026.

Done in `GetAI-IP/factory-gates`:
- Before any change, on `release` after `git pull`, Python 3.15.0 in `~/.venvs/factory-gates`: 141 tests `OK`, `manifest.py verify` and `make_rulesets.py check` silent.
- **PR 7** (https://getai.ghe.com/GetAI-IP/factory-gates/pull/7), branch `self-test-workflow`, two commits, head `9f22f8b`. Pushed and opened at Boroon's word. **Merged by Boroon on 4 November 2026 at 11:36** (merge commit `0b05d84`).
  - `.github/workflows/self-test.yml` (new). On every pull request to `release` it installs the test requirements by hash, then runs the unit tests, `manifest.py verify` and `make_rulesets.py check`. `permissions: {}` at the top and `contents: read` on the job. No secrets, tokens, OIDC or environment, and checkout drops its credentials. The same commit pins as `lcp-gate.yml` (checkout v5.1.0, setup-python v5.6.0) and the same Python, 3.11. The check reports as `self-test`.
  - `tests/test_self_test_workflow.py` (new, 10 tests): the trigger, the permissions, no credentials, the README commands in order, no way to skip a check, Python equal to the gate's, and every action in every workflow pinned to a full commit ID with its version beside it. Broke a copy 28 ways; each was caught. 151 tests in all.
  - README: the move marked done (steps 1 to 11, 3 November 2026; step 12 still to do). Step 9 says Python 3.10 or later, a virtual environment outside the clone, and to delete Finder's `.DS_Store` files first. Step 6 records the 0 approvals, step 10 records option B, next slices 1 and 2 are done, and a new section lists what the new tests check.
  - `.github/dependabot.yml`: the comment now says Dependabot runs on GHE.com and covers both workflows.
  - No hashed file changed, so `scripts.sha256` is unchanged.
- Checked locally before the push, and again in a fresh clone of the branch: 151 tests `OK`, manifest and rulesets clean.
- CI on PR 7: **`self-test` passed** (run 36242716, CPython 3.11.17, 151 tests `OK`, manifest and rulesets steps green). `lcp-gate` red as expected (run 36242711): `map lane` fails with `appId option is required`, and the other five jobs skipped.
- After the merge: the merge commit's tree equals PR 7's head tree (`bb39aad`). The laptop clone is on `release` at `0b05d84`. Finder files cleared first, then 151 tests `OK`, manifest and rulesets clean. Dependabot ran on `release` after the merge (run 36261386) and left #1 to #5 as they were, so none has a `self-test` run yet.
- Boroon deleted the `self-test-workflow` branch, on the laptop and on `getai.ghe.com`, and turned on "Automatically delete head branches" in the repo's settings. Merged branches, Dependabot's included, now go on their own.
- Dependabot #1 to #5 and the rulesets untouched. `apply_rulesets.py` not run.

Decisions (Boroon, 4 November 2026):
- **Finder files.** He browses the laptop folders in Finder. So before every local check, and whenever the local folders are used, delete the `.DS_Store` files in the gate clone first (command in `CLAUDE.md` and in the gate README step 9). Do not teach `manifest.py` to skip them: it is a hashed gate script, and an unknown file is rightly "unlisted".
- **`self-test` as a required status check on `release-protection`: not now.** Offered once `self-test` was green. It stays a visible check, not a required one. **Turn it on when someone other than Boroon starts working on the factory** (he said so later the same day, after asking what each choice means).
- **Spike 0.9, the environment audit: closed.** Boroon ran it in the admin centre: four unmanaged developer environments, all personal, none client facing, none a factory lane; the rest are managed. Not critical to the factory. He has told the four owners, who handle their own before 15 December 2026 (suspended then, deleted 15 January 2027). The factory tracks them no further. The plan's pass test (none in use by 15 December) is set aside for these four, because no lane or client work uses them.
- **Where things live.** The planning repo stays on github.com for good; only the workflows and the automation Apps go on `getai.ghe.com` (Current state). Decided after PR 15 merged, when he asked why the planning pull request was not on GHE. Recorded on branch `claude/session-10-repo-home`.

Findings:
- Finder wrote `.DS_Store` files into the clone mid-session. The next local run failed `manifest.py verify` and 2 tests (`test_committed_manifest_matches_the_scripts`, `test_committed_manifest_passes_sha256sum`) as "unlisted: .DS_Store". Not a real failure. CI runners have no Finder files.
- Python 3.10 reached end of life in October 2026. The scripts need 3.10 or later; both workflows run 3.11. If `PY_VERSION` in `lcp-gate.yml` moves, `self-test.yml` must move with it: a test fails if they differ.
- Dependabot's five pull requests were opened before `self-test.yml` existed, so they have no `self-test` run. Each needs a new push to get one, for example a `@dependabot rebase` comment. Check that #4 then also moves the checkout pin in `self-test.yml`; if not, `@dependabot recreate`. My inference, untested.

Files changed: `CLAUDE.md`, `docs/progress.md`. In `GetAI-IP/factory-gates`, by PR 7: `.github/workflows/self-test.yml` (new), `tests/test_self_test_workflow.py` (new), `README.md`, `.github/dependabot.yml`.

Open items: PR 7 and PR 15 merged. The Dependabot pull requests, the required-check choice and the public planning repo (Open items above). Spike 0.9 closed.

Next steps:
1. Done: Boroon merged PR 15 (https://github.com/boroonmahanta/overnight-ai-factory/pull/15), this session's planning pull request, and gate PR 7, both on 4 November 2026.
2. Boroon decides whether to make this planning repo private (Open items).
3. The Dependabot pull requests, one at a time: a new push to get a `self-test` run, read the release notes, merge. `upload-artifact` together with `download-artifact`.
4. Checks (a), (c), (d) on `getai.ghe.com`, then the callers build (next slice 6).
5. Step 12, the rulesets, once the three teams exist and the approval stopgaps are undone. `apply --yes` only when Boroon says so.

## Session 9, 2026-11-03, branch `claude/wonderful-lamport-vbdypu`

The move of `factory-gates/` to GHE.com, from `main` (PR 13, Build 3, merged 3 November 2026). The 141 tests passed before any change. Boroon expected a laptop session. This one ran in a cloud container that cannot reach `getai.ghe.com` (the host is not allowed, there is no login for it, SSO cannot run there). So I did the steps that need no GHE.com, prepared the rest, and checked each of his laptop steps from the output he pasted.

Done in this session (cloud):
- Current state: PR 13 merged on 3 November 2026.
- Steps 1, 3 and 4 rehearsed in a fresh clone of `main`: `git subtree split` gave 13 commits, head `f91750ec6a4d9982cb2d55b117ddbdf6003f2d90`, tree `2651ffba434dcd658540a4a261cf47b51db0e024`, equal to `main:factory-gates`. A plain clone of the split passed the 141 tests, `manifest.py verify` and `make_rulesets.py check`.
- Step 8 made and tested as `docs/plans/factory-gates-move-step-8.patch` (kept as the record). `GATE_REPO`, all six token `owner:` fields (each reads only `factory-gates` or `factory-holdout`), the holdout checkout and the header comment name `GetAI-IP`; the `GATE_REPO` test assertion matches; the README is no longer a "staging copy", names the central org and the four orgs, and adds next slice 6 (callers). No hashed file changed. Checked with `git am` on a fresh clone of the split: 141 tests, manifest and rulesets clean, tree `1e7ece8621aafa27a22798d61c5b997c2340560b`. (A first version for `AI-Business-Solutions` was replaced when `GetAI-IP` became the central org.)
- Step 11: deleted `factory-gates/` from this repo (33 files). `CLAUDE.md`, `docs/plans/stage-1-gate-build-plan.md` and this file point at the new repo.
- Nothing was pushed to `getai.ghe.com` from here.

Done by Boroon, 3 November 2026 (`getai.ghe.com` and his Mac, git 2.56.0, Python 3.15.0):
- Step 2: created `GetAI-IP/factory-gates`, private and empty.
- Steps 3 to 5: same split head and tree IDs as the rehearsal. The push created `release`, the default branch.
- Step 6: repository ruleset `release-protection` on `release`: pull request required, force push and deletion blocked, empty bypass list, 0 required approvals (decision below).
- Step 7: Actions Access set to "Accessible from repositories in the 'GetAI' enterprise". Actions permissions: enterprise actions plus GitHub's own and `azure/login@*`, full-SHA pins required (all nine actions in the workflow already are).
- Step 8: applied the patch, opened and merged the new repo's first pull request, after excluding `factory-gates` from the org ruleset `protect-main` (decision below).
- Step 9: fresh clone `~/factory-gates-check`, venv `~/.venvs/factory-gates`: tree `1e7ece86…` as expected, 141 tests `OK`, manifest and rulesets check silent.
- Step 10: option B (below).

Decisions (Boroon, 3 November 2026):
- **Central org `GetAI-IP`** holds the gate and the held-out tests (`GetAI-IP/factory-holdout`, not yet created). Four orgs will use the gate: `AI-Business-Solutions`, `AI-Managed-Services`, `Cloud-AI-Platforms`, `GetAI-Knowledge`, all in the enterprise `GetAI`. Replaces `AI-Business-Solutions` as the gate's home. The callers design is in Open items.
- **The cloud route is closed.** Git providers needs a Claude Team or Enterprise plan; he is on an individual plan. Gate work runs from his laptop.
- **No github.com stand-in.** Proposed, chosen, then dropped before anything was made: a personal account cannot do any of stage 1's org-level work, and it would add a second host and set of identities.
- **0 approvals on `release-protection`, and `factory-gates` excluded from `protect-main`, until a second approver exists.** `protect-main` is a `GetAI-IP` org ruleset on each repo's default branch (1 approval, by someone other than the last pusher). It blocked step 8, because no one can approve their own pull request. Undo both before step 12 (Open items).
- **Step 10: B.** Accept the red `lcp-gate` run on the gate repo's own pull requests. It ends when the callers build makes the central workflow call-only, and the self-test workflow (next slice 2) gives the real signal.
- One gate repo serves many teams and both profiles (`profile:lcp` now, `profile:pcp` with its own `pcp-gate.yml` at stage 5).

Findings:
- **Dependabot runs on `getai.ghe.com`** (open since Build 1). Within 15 minutes of the push it opened five major-bump pull requests: `azure/login` 2.3.1 to 3.1.0 (#1), `actions/create-github-app-token` 2.2.2 to 3.3.0 (#2), `actions/setup-node` 4.4.0 to 7.1.0 (#3), `actions/checkout` 5.1.0 to 7.0.1 (#4), `actions/upload-artifact` 4.6.2 to 7.0.2 (#5). Five is its default limit; `download-artifact`, `setup-python`, `setup-dotnet` and `codeql-action` will follow. Advice: merge none and close none (closing makes it skip that version) until the self-test workflow exists; then one at a time after reading the release notes, with `upload-artifact` and `download-artifact` together (the `map` to `build` hand-off uses both). Maybe group those two and set the limit in `dependabot.yml`.
- A private repo's workflows can be shared with the whole enterprise, but only to private repos. The callers must be private.
- The red `lcp-gate` run fails at the first token step, `appId option is required`: `vars.GATE_READER_APP_ID` is not set because the gate reader App does not exist yet. Expected. The same log shows the Actions permissions let GitHub's actions run, and the token step asks for `GetAI-IP/factory-gates`.
- "Require approval of the most recent reviewable push", which I advised for step 6, also needs a second person, even at 0 approvals. My mistake; left unticked until there is a second approver.
- The scripts need Python 3.10 or later (`Path | None`); macOS's built-in `python3` is 3.9. Homebrew's Python needs a virtual environment, and it must sit outside the clone: `manifest.py` calls every unknown file under the root "unlisted" (correct, an unknown file is an unreviewed file), so a `.venv` inside failed 2 tests on the first try. The new repo's README says neither yet.
- The test output shows "401 Bad credentials" and "created ruleset … id 901": that is `test_apply_rulesets.py`'s fake GitHub. Nothing is sent.
- The Claude Code page for GitHub Enterprise Server (read 3 November 2026) says nothing about `*.ghe.com`. A token route for the cloud (allowed domain plus a stored token) is undocumented and untested.
- Local Claude Code on the laptop needs nothing special for GHE.com; it uses the laptop's git and `gh`. The laptop already holds a login for `getai.ghe.com` (the push did not prompt).
- **Boroon's working copy** of the gate (chosen 3 November 2026): a git clone of `GetAI-IP/factory-gates` at `/Users/Local VS Code/10-overnight-ai-factory/factory-gates` (a clone, not copied files, so it stays linked to the real repo). Virtual environment at `~/.venvs/factory-gates`, outside the clone. Cloned and checked the same day: tree `1e7ece86…`, on `release`. The day's temporary folders (`~/factory-move`, `~/factory-gates`, `~/factory-gates-check`, `~/step-8.patch`) are deleted.

Files changed: `CLAUDE.md`, `docs/progress.md`, `docs/plans/stage-1-gate-build-plan.md`, `docs/plans/factory-gates-move-step-8.patch` (new), `factory-gates/` (deleted).

Open items: in the Open items section above (laptop-only gate work, the callers checks (a), (c), (d), the approver stopgaps, the Dependabot pull requests, the README follow-ups). Spike 0.9 before 15 November 2026, unchanged.

Next steps:
1. Boroon reviews and merges PR 14 (https://github.com/boroonmahanta/overnight-ai-factory/pull/14), opened at his request on 3 November 2026. Merging it removes `factory-gates/` from `main`.
2. In `GetAI-IP/factory-gates`, by pull request there, from his laptop: the README step 9 fixes and the `dependabot.yml` comment, then next slice 2, the self-test workflow.
3. Checks (a), (c), (d) on `getai.ghe.com`, then the callers build (next slice 6).
4. Step 12, the rulesets, once the three teams exist and the approval stopgaps are undone. `apply --yes` only when Boroon says so.

## Session 8, 2026-11-03, branch `claude/elegant-wozniak-316hdv`

Build 3 of `docs/plans/stage-1-gate-build-plan.md`, started from `main` (PR 12, Build 2, merged 3 November 2026). The 112 tests passed before any change.

Done:
- `lcp/check_builders.py`: runs every `workflows/build/*.py` in name order from the project root (`python -B`, 600 second timeout each, all run even after one fails), then fails on any drift from the starting commit: a changed, deleted or staged tracked file, or a new file git does not ignore. Prints the builder's traceback, the files and the first lines of the diff. Exit 1 on failure, 2 for usage.
- `lcp/pack_offline.py`: `solution` runs the plan's two `pac solution pack` calls (unmanaged, then managed) and fails on `pac` missing, `pac` failing, a zero exit with no zip or a broken zip, or no source; it deletes old zips first. `agents` runs `pac copilot pack` in each `agents/<name>/`. The plan's flags, unchanged. `pac` was not installed; the call stays `[untested]`.
- `tests/fixtures/builder-project/`: one builder, its input and its committed output.
- The workflow's `build` job now checks the PR out at `pr/` and runs the two scripts; no inline `git diff` or `pac`. `map` uploads the two scripts, after its hash check, as a one-day artifact `gate-build-scripts`, which `build` downloads. `build` still holds no credentials: the Build 1 test passes unchanged.
- Tests: `test_check_builders.py` (13), `test_pack_offline.py` (13, with a fake `pac` on `PATH`), two new tests in `test_workflow.py` and the hash-order test taught about the artifact. 140 in all, `OK` (141 after the fix below). The two cases the plan named fail as expected: a hand-edited output, a builder that crashes. Broke a copy eleven ways; each failed (list in the README).
- `scripts.sha256` regenerated (eight scripts now). The manifest tests failed until then, as they should. `pending-scripts.txt` did not list either script, so nothing was removed (still 20).
- actionlint 1.7.12: still only the three known warnings, none in `map` or `build`.
- `factory-gates/README.md`: Build 3 section, test list, findings 5 to 9, and **"Moving to GHE.com"**, twelve steps for the move. Not moved.
- **Rehearsed the move** on a scratch clone: `git subtree split` gave 11 commits, starting with slice 1 and Build 1's plain copy of Appendix A; the split tree ID equals the folder's (step 4); a plain clone of the split passes all tests, the manifest and the rulesets check (step 9).
- **Bug found in that rehearsal, fixed:** in a git worktree `.git` is a file, and `manifest.py` hashed it. A manifest made in a worktree would list `.git`, and `sha256sum --check` would then fail in every gate job. Claude Code on a laptop often works in worktrees. `.git` is now never hashed; one new test (failed before the fix). `scripts.sha256` regenerated. 141 tests, `OK`.

Choices of mine (the first two confirmed by Boroon later the same day, see below):
- **How `build` gets a gate script.** The build plan did not say. `build` cannot check out the private gate repo without the reader token, which it must not hold (rule 5). Chosen: `map` hands the two checked scripts over as an artifact. The alternative is an inline copy in the YAML, which brings back two copies of the logic (the D1 trade-off).
- **The drift check is stricter than the plan.** `git diff --exit-code` misses a generated file that was never committed, which pack would then ship unreviewed. A test shows the plan's command passing in that case.
- No `pac` version check in the wrapper; the install step pins it.

Findings (README, Findings 5 to 9): the gap above; the uncommitted-output gap; the plan's bash loop fails a project with no builders (no `nullglob`); the plan never collects `pac copilot pack` output; the worktree bug above.

Files changed: `factory-gates/lcp/check_builders.py` (new), `factory-gates/lcp/pack_offline.py` (new), `factory-gates/tests/fixtures/builder-project/` (new, three files), `factory-gates/tests/test_check_builders.py` (new), `factory-gates/tests/test_pack_offline.py` (new), `factory-gates/tests/test_workflow.py`, `factory-gates/tests/test_manifest.py`, `factory-gates/lcp/manifest.py`, `factory-gates/.github/workflows/lcp-gate.yml`, `factory-gates/scripts.sha256`, `factory-gates/README.md`, `docs/plans/stage-1-gate-build-plan.md`, `CLAUDE.md`, `docs/progress.md`.

Open items:
- Whether `pac solution pack` takes these flags for the YAML source format, and what `pac copilot pack` writes: stage 0 spike.
- At the move: `lcp-gate.yml` will also run on `factory-gates`' own pull requests and fail there (README move step 10).
- Still open: the check context name on GHE.com, actionlint warnings in the untested jobs, Dependabot on GHE.com, spike 0.9 before 15 November 2026.

Second request (same day, same branch). Decisions by Boroon, 3 November 2026:
- **`build` gets its two scripts from `map` as an artifact.** Confirmed.
- **Keep the stricter drift check** (a new uncommitted file fails too). Confirmed.
- **Edit the plan to match the `build` and `map` YAML.** Done: Appendix A `map` and `build` jobs copied from `factory-gates` by script, with the commit pins read back as tags; both job tables; the gate order in 5.6; the trusted-script list in 5.7; the YAML header rule; a new row in decision log 14.4. A parse of both files shows all six jobs and the top level match. `CLAUDE.md`'s line-number map updated (the plan is now 2,604 lines).
- Open the pull request (he said "pull"; read as open the pull request). Opened. He merges it by hand.

Files changed in the second request: `docs/sources/plan-v3.1.md`, `factory-gates/README.md`, `docs/plans/stage-1-gate-build-plan.md`, `CLAUDE.md`, `docs/progress.md`.

Next steps:
1. Boroon reviews and merges the Build 3 pull request.
2. Move `factory-gates/` to `AI-Business-Solutions/factory-gates`, from his laptop: the twelve steps in `factory-gates/README.md`, "Moving to GHE.com".
3. Then the rulesets, from his laptop, once the three teams exist. `apply --yes` only when he says so.
4. A workflow in the gate repo that runs its own tests on every pull request.
5. The separate planning session for the rest of Stage 1 (presets, templates, Playwright kit v0, mining sessions).

## Session 7, 2026-11-03, branch `claude/eager-goldberg-gj0iqg`

Build 2 of `docs/plans/stage-1-gate-build-plan.md`, started from `main` (PR 11, Build 1, merged 3 November 2026). The 47 tests passed before any change.

Done:
- **One source for protected paths.** `check_protected_paths.py` now holds the list as 16 fnmatch globs (`PROTECTED_PATHS`, the ruleset's own form) and builds its regex from them. Same behaviour; the eight existing tests still pass. `glob_to_regex` reads `*` as within one folder and `**` as across folders, anchored at the root.
- `lcp/make_rulesets.py`: `make` writes `rulesets/protected-paths.json` from that list; `check` fails if the JSON is stale or missing, or if `templates/CODEOWNERS` leaves a protected path unowned by `@getai/acceptance-owners` or `@getai/platform-team`. It carries a small CODEOWNERS matcher (GitHub's rules: anchoring, trailing slash, `*` in one folder, `docs/*` not reaching subfolders, last line wins).
- `lcp/audit_bypass.py`: reads ruleset JSON; fails on any bypass actor that is not a team (Integration, which is what Copilot is; DeployKey; every RepositoryRole, the write role named; OrganizationAdmin; unknown). `main-gate` must have an empty list. Exit 1 with one line per problem, 2 for usage.
- `rulesets/`: `main-gate.json`, `integration-gate.json`, `factory-required-workflows.json` by hand, `protected-paths.json` generated. All four are organisation rulesets with the `factory = enabled` property condition. Settings as plan 5.7 part 3; `factory-required-workflows` is in `evaluate` mode (plan 11.2, stage 1 starts in Evaluate).
- `templates/CODEOWNERS`: tests and specs to acceptance owners; harness, scripts and deploy to the platform team; glossary, ADRs and coding standards to either; no `*` catch-all; the L2 floor-3 paths as comments for stage 7.
- Tests: `test_make_rulesets.py` (24) and `test_audit_bypass.py` (13). 84 in all, `OK`. The three seeded bad files from the plan's done-when fail as expected (stale ruleset, Copilot in a bypass list, protected path missing from CODEOWNERS), plus a wrong-team owner, a team in `main-gate`, every role, a deploy key, broken JSON. Also broke the real files on purpose and restored them: a new path in the list fails both checks; a hand edit to the generated JSON fails as stale.
- `scripts.sha256` regenerated: five scripts, four rulesets, the CODEOWNERS template. The manifest test failed until then, as the plan said it would.
- Nothing applied. Applying needs the real org on GHE.com.

Second request ("I have the real org, do the rest"), same day, same branch:
- **All four rulesets are now generated** from `rulesets/org.json` (host, org, gate repo, team IDs, App IDs, enforcement mode) plus the protected path list. The hand-written three were regenerated byte for byte first, so nothing changed in them. Filling an ID is now a data change in one file.
- **`lcp/apply_rulesets.py`** (standard library, token from `GH_TOKEN`): `resolve` looks up team, repo and App IDs and rewrites `org.json`; `plan` is a dry run; `apply --yes` creates or updates the `factory` custom property and the four rulesets by name, never deletes; `audit` is the online half of the nightly bypass audit (live rulesets through `audit_bypass`, only the two allowed teams, no bot or machine member). `plan` and `apply` refuse any ruleset still holding a `0` ID. Tested only against a fake GitHub in `tests/test_apply_rulesets.py` (27 tests). 111 tests in all, `OK`.
- The README has the seven steps to apply once the org details are in `org.json`. Boroon said he will give the real org. Nothing has been sent anywhere.
- Open: `integration-gate` pins the `lane/drift` check to an App that does not exist yet, so `plan` will report it blocked until that App exists or Boroon decides to pin the check without one. **Decided (Boroon, 3 November 2026): `lane/drift` is left out of `integration-gate` for stage 1, back at stage 3.** `make_rulesets.py` adds it again once `apps.lane-drift` in `org.json` is a real ID. A test proves that. 112 tests.
- **Plan gap found 3 November 2026:** `lane/drift` is a required check on every PR into `integration`, human or agent, and the bypass list is empty. The plan says only the lane-close job posts it, for agent branches. A human PR into `integration` would have no tick and could never merge. Fix at stage 3, one of: the drift App posts a passing `lane/drift` on any branch that is not `agent/*` ("not a lane branch"), or the gate's `map` job posts it for lane `none`. Not in the plan yet. Does not affect `main`, this repo or `factory-gates`.
- **The real org (Boroon, 3 November 2026): `https://getai.ghe.com/AI-Business-Solutions`.** Host `getai.ghe.com`, org `AI-Business-Solutions`, now in `rulesets/org.json` and the CODEOWNERS handles (`@AI-Business-Solutions/<team>`). Rulesets regenerated, manifest regenerated, tests read the org from `org.json`. The plan's name `getai/factory-gates` becomes `AI-Business-Solutions/factory-gates` on that host; the plan text is not edited yet.
- Boroon is building the factory in his personal github.com repo and will move it to the GHE.com org when complete. That is fine for the planning repo. Two limits: rulesets are org settings, not repo content, so they are applied to `AI-Business-Solutions` by the tool, never forked; and a required workflow must live in a repo in the same org, so `factory-gates` must be pushed as a new repo there (GHE.com cannot fork from github.com; push `factory-gates/` as its own repo).
- **This container cannot reach `api.getai.ghe.com`** (the environment's network policy denied it). So `resolve`, `plan` and `apply` run from Boroon's machine, or the environment's network access is widened to that host.

Decisions by Boroon, 3 November 2026:
- **`lane/drift` out of `integration-gate` for stage 1**, back at stage 3 together with a passing tick for human PRs into `integration`.
- Confirmed in chat: every merge stays human until trust matures. The ticks sit in front of the human approval, never instead of it. Only rung L2, per class, drops the approval on `integration`, never on `main`.
- **Split the repos.** The planning repo (documents, plans, skills) stays on github.com, where these cloud sessions work. `factory-gates` moves to `AI-Business-Solutions/factory-gates` on `getai.ghe.com` after Build 3, pushed as a new repo with the folder root as the repo root and a protected `release` branch. The staged copy here is then deleted, so there is one copy. From then on gate code changes happen in the org repo, by reviewed PR, with Claude Code on his laptop. The rulesets are applied from his laptop once the three teams exist.
- Also agreed: allow `getai.ghe.com` and `api.getai.ghe.com` in the cloud environment's network access, so a cloud session can run `plan` and `audit` against the org with a token held as an environment secret.

Choices of mine, all listed in `factory-gates/README.md` under "Rulesets and CODEOWNERS" for him to confirm or change:
- All four rulesets at organisation level with the `factory = enabled` condition, not one copy per repo.
- Placeholder IDs are `0` in `org.json` (three team IDs, the gate repo ID; the `lane/drift` App ID stays `0` until stage 3, which keeps that check out). `plan` and `apply` refuse a ruleset with a `0`, so nothing half-filled reaches the API. `15368` is the GitHub Actions App ID on github.com; `resolve` replaces it with the host's own.
- `integration-gate` leaves force pushes allowed (V2.1's evening reset of `integration` without a bypass entry). Confirm the reset is still wanted.
- No `*` line in CODEOWNERS, so code owner review bites only on protected paths and will not block L2 auto-merge later.
- Team handles carry the org prefix, now `@AI-Business-Solutions/<team>`, because CODEOWNERS needs it. The check reads the org from `org.json`.
- The audit fails every repository role, not only write: the plan allows only the two teams.

Files changed: `factory-gates/lcp/check_protected_paths.py`, `factory-gates/lcp/make_rulesets.py` (new), `factory-gates/lcp/audit_bypass.py` (new), `factory-gates/lcp/apply_rulesets.py` (new), `factory-gates/rulesets/` (`org.json` and four generated rulesets, all new), `factory-gates/templates/CODEOWNERS` (new), `factory-gates/tests/test_make_rulesets.py` (new), `factory-gates/tests/test_audit_bypass.py` (new), `factory-gates/tests/test_apply_rulesets.py` (new), `factory-gates/scripts.sha256`, `factory-gates/README.md`, `docs/plans/stage-1-gate-build-plan.md`, `CLAUDE.md`, `docs/progress.md`.

Open items:
- The check context a required workflow reports on GHE.com (`lcp-gate` assumed). Confirm in stage 1.
- GitHub's fnmatch may read `*` more loosely than the script. If so the ruleset blocks a little more, never less. Check when the push ruleset is first applied.
- The online half of the bypass audit is written (`apply_rulesets.py audit`) but has only run against a fake GitHub. Checking team members against an identity register is not built; it lists members and fails on bots only.
- Still open from Session 6: actionlint warnings in the untested jobs; Dependabot on GHE.com; spike 0.9 before 15 November 2026.

Next steps:
1. Boroon reviews and merges Build 2 (pull request opened at his request, 3 November 2026).
2. Build 3, from `main`: the offline `build` job checks (`check_builders.py`, a fixture project, the `pac` pack wrapper). Regenerate the manifest.
3. Then move `factory-gates/` to `AI-Business-Solutions/factory-gates` on GHE.com (decision above), create the three teams, run `resolve` and `plan` from Boroon's laptop, and only `apply --yes` when he says so. The seven steps are in the README.
4. A separate planning session for the rest of Stage 1 (presets, templates, Playwright kit v0, mining sessions).
5. Boroon: create the three teams in `AI-Business-Solutions`, and allow `getai.ghe.com` and `api.getai.ghe.com` in the cloud environment's network access.
6. Stage 3: put `lane/drift` back with a passing tick for human PRs, and edit the plan to close that gap.

## Session 6, 2026-11-03, branch `claude/brave-davinci-0d5ssc`

Build 1 of `docs/plans/stage-1-gate-build-plan.md`, started from `main` (PR 10 merged). D1 to D3 settled before the session.

Done:
- Copied plan Appendix A verbatim to `factory-gates/.github/workflows/lcp-gate.yml` as its own commit (`806c3b2`), so later diffs show every change.
- **Layout fix:** moved the scripts from `factory-gates/gate/lcp/` to `factory-gates/lcp/`. The workflow checks the gate repo out at `gate/` and calls `gate/lcp/<name>.py`, and plan C.5 names `factory-gates/lcp/verify/`. With the old layout every call would have resolved to `gate/gate/lcp/`. `manifest.py` now scans `lcp/`.
- `map` and `locks` now get the read-only gate token, check out the gate repo, verify `scripts.sha256`, then run `lane_map.py` and `check_protected_paths.py` (D1). `locks` checks out the PR at `pr/` like the other jobs and passes the lane to the script, which already lets lane `none` through (tested), so the step-level `if` was dropped.
- Hash check: kept `sha256sum --check --strict scripts.sha256` in every job. New tests prove `manifest.py` and `sha256sum` agree on changed and missing files. Only `manifest.py` catches an unlisted file; the committed-manifest test covers that before release.
- `verify-in-test` and `danger` left as written, each with a header comment naming the stage 0 spikes they wait for.
- `pending-scripts.txt` (D2): the 20 scripts the workflow calls that do not exist. `requirements-test.txt` (D3): PyYAML 6.0.3 with 48 hashes (source archive plus every CPython 3.11 to 3.14 wheel) from PyPI. pip accepted it with `--require-hashes`, and the source archive hash was checked by hand.
- `tests/test_workflow.py`: 15 tests, covering every check in the build plan plus no trigger filters, secrets only in token steps, `persist-credentials: false` everywhere. Five agreement tests in `test_manifest.py`. 43 tests at this point (47 by the end of the session, see below).
- Proved the tests by breaking a copy 10 ways (including removing `--no-renames` and putting back the plan's original `locks` job). Each failed as it should.
- **Plan fix (approved 3 November 2026):** Appendix A `locks` job replaced with the factory-gates version. Consistency edits: both credential tables, "Four jobs hold" the gate key, the 5.7 trusted-script list, and a row in decision log 14.4. The plan's `locks` job is now identical to the one in factory-gates.

Decisions in the first request: none new from Boroon. Three choices of mine were put to him afterwards and all approved in the second request (below): the layout move (forced by the plan's own paths); dropping the `if` on the `locks` step; keeping `sha256sum` rather than calling `manifest.py` in the workflow.

Files changed, whole session: `factory-gates/` (`.github/workflows/lcp-gate.yml` new, `.github/dependabot.yml` new, `lcp/` moved from `gate/lcp/`, `lcp/manifest.py` rewritten, `scripts.sha256`, `pending-scripts.txt` new, `requirements-test.txt` new, `tests/test_workflow.py` new, `tests/test_manifest.py`, other tests' import paths, `README.md`), `docs/sources/plan-v3.1.md`, `docs/plans/stage-1-gate-build-plan.md`, `CLAUDE.md`, `docs/progress.md`.

On the branch, in order: `806c3b2` (Appendix A copied verbatim), `2ecaa3c` (layout move), `9980c9d` (`map` and `locks` wired, workflow tests), `eb1ce7a` (plan `locks` fix), `b1cd152` (log), `440d3f1` (commit pins, Dependabot), `8860c2a` (manifest scope), `c88fe31` (plan `map` fix, decision rows). All pushed. No pull request opened. Boroon merges by hand.

Then (Session 6, second request), decisions by Boroon, 3 November 2026, all done on this branch:
- **Keep `locks` running on every PR** with the human-PR exemption inside the script (one tested place, not two).
- **Keep `sha256sum` as the hash check** in the workflow. A job only runs files the workflow names, and all are listed. The committed-manifest test catches an unlisted file before `release`.
- **Pin every action to a full commit ID.** Nine actions. Each ID is what its major tag pointed to on 3 November 2026 (`git ls-remote`), with the matching release as a comment: checkout v5.1.0, setup-python v5.6.0, setup-dotnet v5.4.0, upload-artifact v4.6.2, create-github-app-token v2.2.2, download-artifact v4.3.0, setup-node v4.4.0, azure/login v2.3.1, codeql-action v3.39.1. `.github/dependabot.yml` added (weekly, Mondays, Sydney time) so pin updates arrive as reviewed PRs. The expected-failure test is now a normal test and also checks the version comment is on the same line. The plan's YAML keeps the tags for readability and says so in its header.
- **The plan's `map` job now matches factory-gates** (gate token, hash check, `lane_map.py`). Both credential tables, "Five jobs hold" the gate key, and the 14.4 row updated.
- **The hash manifest now covers every file a gate job reads**, not only `lcp/`: prompts, rubrics, `.github/agents/`, rules, `projects/`, the Playwright lockfile, and whatever is added later. Not hashed: `tests/`, docs, test-only files, the manifest itself, and `.github/` apart from `agents/`. `manifest.py` rewritten around an `is_hashed` rule; four scope tests added; plan 5.7 and the Appendix A header say so; a 14.4 row records it. Today the manifest still lists only the three scripts, because nothing else exists yet.
- 47 tests, `OK`. actionlint still shows only the three known warnings. Checked the plan's six jobs against factory-gates with the pins mapped back to tags: all six match.

Also answered in chat: a pro-code gate would most likely sit beside `lcp/` as `pcp/` with its own `pcp-gate.yml` in the same repo (V2.1 used one `factory-gates` repo for both lanes). Not decided. Three things to settle then: shared scripts between the two gates, the manifest covering both, and the custom-property value that routes code repos to `pcp-gate.yml`. Noted in the README.

Open items:
- **Finding: actionlint 1.7.12 flags `queue: max` and `copilot-requests: write` (twice)**, all in the untested jobs. Left as written. Check in spike 0.6 and stage 1.
- Dependabot on GHE.com for this org: untested. If it is not available, the pins go stale until someone re-runs the lookup by hand.
- Spike 0.9, the environment audit, is still due before 15 November 2026.

Next steps:
1. Boroon reviews and merges Build 1 (pull request when he asks for one).
2. Build 2, from `main`: rulesets and CODEOWNERS as files, `make_rulesets.py`, `audit_bypass.py`. Regenerate the manifest after adding `rulesets/` and `templates/`.
3. Build 3: the offline `build` job checks.

## Session 5, 2026-11-03, branch `claude/nice-brahmagupta-5641pb`

Planning only. No build work, by Boroon's choice, to save context.

Done:
- Fast-forwarded this branch onto `claude/wizardly-planck-8i7543`, so it now holds slice 1 (`86e257a`, `7ea4ad0`, `183216d`). Re-ran the 23 tests: all pass.
- Wrote `docs/plans/stage-1-gate-build-plan.md`: three build sessions (workflow file and plan fix; rulesets and CODEOWNERS; offline `build` job checks), with what to read, steps, tests and done tests for each.

Decisions (Boroon, 3 November 2026):
- Pull slice 1 into this branch: yes.
- Fix the rename gap in the plan's Appendix A `locks` job too, not only in `factory-gates/`: yes. Done in Build 1, not yet.
- Build in separate sessions, one per slice. This session is planning only.

Files changed: `docs/plans/stage-1-gate-build-plan.md` (new), `docs/progress.md`, `CLAUDE.md`.

Open items:
- **Three decisions before Build 1, all decided 3 November 2026** (detail in the plan): D1, `map` and `locks` get the read-only gate token; D2, a pending-scripts list checked by a test; D3, PyYAML pinned for tests only.
- Finding to raise in Build 1: the plan pins actions to tags such as `@v5`, not commit SHAs.
- Slice 1 and this plan go to `main` by the Session 5 pull request, opened 3 November 2026 at Boroon's request.
- The rest of Stage 1 (Spec Kit presets, glossary and ADR templates, Playwright kit, session mining) needs its own planning session.
- Spike 0.9, the environment audit, is still due before 15 November 2026.

Later in Session 5, Boroon decided: D1, option A (`map` and `locks` get the read-only gate App token); D2, the pending-scripts list. D3, PyYAML pinned with a hash, for tests only.

Next steps:
1. Boroon merges the Session 5 pull request (slice 1 plus this plan) into `main`.
2. Build 1, from `main`.

## Session 4, 2026-11-02, branch `claude/wizardly-planck-8i7543`

Build started (Boroon, 2 November 2026: "get on with the actual build"). **Stage 1 slice 1 is `factory-gates/`**, staged in this repo until the `getai/factory-gates` repo exists. Three trusted gate scripts with 23 unit tests, all passing locally with Python 3.13 and no packages:
- `lane_map.py`: branch `agent/<lane>/<ado-id>-<attempt>` to lane and story; unknown lane fails (replaces the inline bash in the `map` job).
- `check_protected_paths.py`: fails an agent PR that touches a protected path. Tested against real git repos.
- `manifest.py` and `scripts.sha256`: hash manifest for the trusted scripts; a test fails if the committed manifest is stale.
- **Finding:** Appendix A's inline `locks` check (`git diff --name-only BASE...HEAD`) misses renames, because git lists only the new path. Moving a locked scenario out of `tests/acceptance/` would pass. The script uses `--no-renames` and a test proves the difference. The plan's YAML is not yet changed. The push ruleset is the first lock, so this is a gap in the second lock only.
- Not tested: anything on GHE.com or a Power Platform tenant. Next slices are listed in `factory-gates/README.md`: wire the scripts into the workflow YAML, rulesets and CODEOWNERS as files, the offline `build` job, then the tenant-dependent jobs after the stage 0 spikes.
- Files changed: `factory-gates/` (new), `CLAUDE.md`, `docs/progress.md`.

After PR 9 merged (decision by Boroon, 2 November 2026): **credit funding for client builds is accepted and settled.** Not to be raised again. Recorded in `CLAUDE.md` (biggest risk 1, open questions) and in the plan (section 9.1, spike 0.1 row, risk 1 row, section 15.1, new decision log section 14.4). Files changed: `docs/sources/plan-v3.1.md`, `CLAUDE.md`, `docs/progress.md`.

Done:
- Boroon gave the three-batch skills plan from the chat "Planning the skills to use": batch 1 `lcp` (13 skills, needed before Stage 2, day 15), batch 2 `pcp` (16, before Stage 5, day 46), batch 3 Lane A (8, before Stage 6, day 60). Another session read all 36 and wrote `docs/analysis/skill-batches-review.md`. That file is only on branch `claude/sharp-wright-1muptp` (commit `c3a1c72`), not on `main`. Its verdicts are proposals, and its reads were done by agents, not line by line.
- Checked the 36 skills against this repo: 19 live (4 unchanged, the rest adapted, including `show-me-your-work` as `getai-decision-log`), 1 on the shelf (`principle-migrate-callers-then-delete-legacy-apis`), 16 untouched. This corrects the 18 / 2 / 16 count I gave in chat. Batch 3 is entirely untouched. `idea-refine` was already dropped from batch 3 and folded into the Story Planner.
- Read `show-me-your-work` and `pause-safely` in full (rule 19), from the pinned commit `ae5650f`.

Decisions (Boroon, 2 November 2026):
- **`show-me-your-work`: keep as `getai-decision-log`.** It was already adapted and merged (I wrongly called it shelved in chat). Needs a test, not a rewrite. Gaps: the transcript audit assumes a transcript in the evidence bundle, which the plan does not yet say; nothing checks that the log reached Blob.
- **`pause-safely`: drop.** A 12-line playbook inside `poteto-mode`, not a skill. PARK, `park.json` and the handoff files cover it. Its one useful idea (a `wip:` checkpoint on a non-PARK stop) went into the plan.
- **Plan edit:** section 5.11 has a new paragraph, "Stops that are not a PARK". On a timeout, exhausted cap or killed replica, the driver commits a `wip:` commit, pushes with no PR, logs `INCONCLUSIVE` and leaves the handoff files. Marked `[untested]`.

Then (Session 4, second request), decisions by Boroon:
- **`diagnosing-bugs` read in full and shelved.** Copied unchanged to `skills/pocock/diagnosing-bugs/` (pinned `4ae2317`). Not adopted. **Revisit for the BAU Managed Services mode.** Proposal: rewrite as `pcp-diagnose`, with interactive steps turned into PARKs, model invocation off, the builder's regression test labelled its own check, and lowercase `glossary.md`. Open question for then: may a night agent run all six phases, or only reproduce and minimise (as `pcp-triage` does)?
- Notes for all three reads (`show-me-your-work`, `pause-safely`, `diagnosing-bugs`) are in the new `docs/analysis/skills-reading-notes-skill-batches.md`. `skills/README.md` and `CLAUDE.md` updated.

Then (Session 4, third request), decisions by Boroon:
- **`code-simplification` read in full and shelved.** Copied unchanged to `skills/addy/code-simplification/` (pinned `301b02b`). Not adopted. Reason: plan 5.12 says refactoring belongs to review, not the build loop, so a builder skill that simplifies is the wrong tool. Its three signal tables are worth lifting into the standards reviewer rubric. A refactor-only night story (`pcp-simplify`) is possible later. This differs from the other session's review ("rewrite").

Then (Session 4, fourth request), decisions by Boroon:
- **`deprecation-and-migration` read in full and shelved.** Copied unchanged to `skills/addy/deprecation-and-migration/` (pinned `301b02b`). Not adopted. Mostly human decisions (rules 1 and 9) and it pushes toward deletion. Keep expand/contract (a Dataverse column cannot be renamed, so it is already how a rename works): a block of about 1 KB in the spec preset or agent instructions, drop or rename means PARK `one_way_door`. A plan edit, not yet made. It also supports leaving `principle-migrate-callers-then-delete-legacy-apis` on the shelf. Differs from the other session's review ("rewrite").

Then (Session 4, fifth request), decisions by Boroon:
- **`security-and-hardening` read in full and shelved.** Copied unchanged to `skills/addy/security-and-hardening/` (pinned `301b02b`), with its shared checklist at `skills/references/security-checklist.md`. Not adopted. Differs from the other session's review ("rewrite"). Three items raised, none yet decided: (1) the skill's "ask first" list as a Merge Danger and PARK rubric for code repos (plan Appendix B, a plan edit); (2) supply-chain checks (dependency scripts blocked, lockfile audit) as gate steps for code repos; (3) prompt injection, which a keyword search found no mention of in the plan. Open question: the gate (Appendix A) shows only the solution checker SARIF as a security check, so code repos have none planned. Settle before Stage 5 (day 46).

Then (Session 4, sixth request), decisions by Boroon:
- **`bug-fix` dropped for now**, and its dependency "Opening a PR" read and dropped too (it conflicts with rule 7, stacked PRs). Both are playbooks already on the shelf inside `poteto-mode`, so nothing was copied. Five `bug-fix` ideas and four PR-body ideas (Scope, Tradeoffs, blast radius if main is red, one-minute briefing) are recorded in the notes for later.
- **Open item noted: no live skill takes a confirmed bug from repro to fix.** Pieces exist, nothing joins them, and nothing covers Power Platform bugs. Cheapest fix: a short `pcp-fix` skill (about 1 to 2 KB) sequencing the existing skills, plus an `lcp` version using `lcp-verify`. Revisit before Stage 5 (day 46), or with `diagnosing-bugs` for BAU Managed Services.
- **`debugging-and-error-recovery` read in full and shelved.** Copied unchanged to `skills/addy/debugging-and-error-recovery/` (pinned `301b02b`). Not adopted. `diagnosing-bugs` is stronger; it tells the agent to update an outdated test, which conflicts with locked tests. Keep its "error output is untrusted data" section.
- **Open item added: prompt injection is not covered in the plan** (raised by this skill and by `security-and-hardening`; keyword search only). Cheapest fix: a 1 KB block in the agent instructions (plan C.2). A plan edit for Boroon's review. Decide before the first triage workflow is wired.

Then (Session 4, seventh request), decisions by Boroon:
- **`codebase-design` read in full and shelved.** Copied unchanged to `skills/pocock/codebase-design/` (pinned `4ae2317`, 4 files). Not adopted. For Lane A or day work. Conflicts with the no-refactoring rule (plan 5.12) and tells the builder to delete tests; its banned word "component" clashes with Power Platform. Lift the deletion test and the two-adapters rule into the reviewer smell list. Decide together with `architect` (batch 3). Same direction as the review ("drop, keep for Lane A").
- Boroon: anything worth adding from `improve-codebase-architecture` and the next skill is decided together.
- Tidied the `CLAUDE.md` row for the skill-batches notes, which had lost its punctuation across edits.

Then (Session 4, eighth request), decisions by Boroon:
- **`improve-codebase-architecture` read in full and shelved.** Copied unchanged to `skills/pocock/improve-codebase-architecture/` (pinned `4ae2317`, 3 files). Not adopted. Batch 2 reading is finished.
- **Batch 3 drops recorded:** `ci-cd-and-automation`, `shipping-and-launch` and `arena`, on the other session's tags. We have not read them in full. Reconsider only after a full read.
- **Roll-up of 8 possible additions** written at the end of the notes file, for a joint decision with Boroon (nothing made yet).
- Reading the remaining four batch 3 skills next: `frontend-ui-engineering`, `api-and-interface-design`, `observability-and-instrumentation`, `architect`.

Then (Session 4, ninth request), decisions by Boroon:
- **Batch 3 read and shelved:** `frontend-ui-engineering`, `api-and-interface-design`, `observability-and-instrumentation` (Addy, pinned `301b02b`) and `architect` (Tan, pinned `ae5650f`), copied unchanged, with the two Addy checklists in `skills/references/`. None adopted. **Revisit in Stage 6** (Lane A, from day 60).
- **Decision: Lane A's architecture sketch gets a day approval** (the architect's Phase C checkpoint on by default, at least for Lane A and size L). The plan currently has Lane A's generator write `plan.md` and `tasks.md` at night with no human step, so this needs a plan edit (sections 4 and 5), not yet made. Rule 9 is the reason (the review wrongly cited rule 10).
- **All reading for the three batches is finished** except the three dropped batch 3 skills. Roll-up of 14 possible additions is at the end of `docs/analysis/skills-reading-notes-skill-batches.md`, for a joint decision.

Then (Session 4, tenth request): Boroon asked to update the pull request and merge it, then stopped that and asked for this log update instead. Nothing was merged or rebased by me.
- **State found:** `origin/main` shows "Merge pull request #8" at `b5fcd69`, and `main` has moved since this branch was cut. That merge brought in only the first commit of this session (`1614acb`: the `show-me-your-work` and `pause-safely` verdicts and the plan 5.11 paragraph). I read this from the git log. I did not get to read PR 8 itself.
- **So the later commits on `claude/wizardly-planck-8i7543` were not on `main`; PR 9 now carries them:** the `diagnosing-bugs`, `code-simplification`, `deprecation-and-migration`, `security-and-hardening`, `debugging-and-error-recovery`, `codebase-design`, `improve-codebase-architecture` and batch 3 shelf copies, their notes, the `bug-fix` drop, the roll-up of 14 additions, and the day-approval decision for the Lane A sketch (latest commit `8e48acf`). About 29 files and 4,000 added lines against `main`.
- **Done:** rebased the 10 later commits onto the current `main` (no conflicts; `main` already held the first commit, so nothing was lost) and pushed to the same branch with a lease. Opened PR 9 (https://github.com/boroonmahanta/overnight-ai-factory/pull/9). Not merged by me. Boroon merges it by hand.

Files changed: `docs/sources/plan-v3.1.md` (one paragraph in 5.11), `docs/progress.md`, `docs/analysis/skills-reading-notes-skill-batches.md` (new), `skills/pocock/diagnosing-bugs/` (new, 3 files), `skills/README.md`, `CLAUDE.md`. Also `skills/addy/code-simplification/` (new, 1 file) `skills/addy/deprecation-and-migration/` (new, 1 file), `skills/addy/security-and-hardening/` (new, 2 files) and `skills/references/security-checklist.md` (new).

Open items:
- The review file is not on `main`. Where it differs from what is live: it says drop `wizard` (we have `getai-wizard`), drop `principle-model-the-domain` (adopted), and rewrite the four skills adopted unchanged. Boroon decides each. Not changed.
- All 36 skills in the three-batch plan are now read (or, for `ci-cd-and-automation`, `shipping-and-launch` and `arena`, dropped on the other session's tags without our own full read). Nothing new is adopted. Decide the 14 roll-up additions together, then make the plan edits (rule 17).
- **No bug-fix workflow** (see the sixth request above). Decide before Stage 5.
- Add to the Stage 3 driver spec: the non-PARK stop checkpoint, and where the transcript lives for the decision-log audit.
- Not started: spike 0.9 (environment audit, before 15 November 2026).

Next steps:
1. Boroon merges PR 9. Then branch the next session from `main`.
2. Spike 0.9: audit for unmanaged developer environments before 15 November 2026 (hard date).
3. Decide the 14 roll-up additions with Boroon (end of `docs/analysis/skills-reading-notes-skill-batches.md`), starting with items 1 and 2 (prompt injection, code-repo security checks), then make the plan edits for his review (rule 17). Includes the day approval of the Lane A sketch.
4. Boroon rules on where the other session's review differs from what is live. The review file (`docs/analysis/skill-batches-review.md`) is still only on branch `claude/sharp-wright-1muptp`.
5. Reading is finished. Revisit the shelved Lane A skills at Stage 6 and `diagnosing-bugs` for BAU Managed Services.

## Session 3, 2026-11-02, branch `claude/exciting-babbage-4u2zp4`

Boroon answered the five open items from Session 2.

Done:
- **AutoTask and PRTG reports:** the export route is their APIs or an MCP server. Not built, not tested. Written into `pcp-triage` ("Where reports come from" and step 1 of "Running it by hand") and plan section 4.5. Manual run by day is still the only mode in use. Reports hold personal data, so the scrub-first rule still applies to anything an API or MCP server returns.
- **`Custom.TriageSource`:** added AutoTask and PRTG to the picklist (plan Appendix D). Plan 4.5 inputs table has a new row.
- **Real `main` branch:** created on GitHub from the default branch tip (`696aa3c`, the merge of PR 2). The default branch setting is still `claude/jolly-albattani-818i8e`. Changing the default is a GitHub setting I cannot make. Boroon: Settings, Branches, switch default to `main`. Rule 1 says only humans merge to `main`, so add a branch protection rule while there.
- **Batch 2 skills read in full:** `unslop`, 24 `principle-*`, `grilling`, `domain-modeling`. Copied unchanged to `skills/tan/` and `skills/pocock/` at the same pinned commits. Notes in `docs/analysis/skills-reading-notes-batch2.md`. None adopted.
- **Verification skills fixed:** `create-verification-skill` and `maintain-verification-skill` now write to `.claude/skills/lcp-verify/` (or `pcp-verify`) with name `lcp-verify`. A dated note at the top of each records the change. The shelf copies stay as the originals. Rule 17: these edits need Boroon's review by PR.
- `poteto-mode` was not copied or read in full, as Boroon asked. Only its file list and the first 40 lines of `SKILL.md` were looked at, to give a basis for the discussion.

Findings that need a decision:
- `domain-modeling` writes `GLOSSARY.md`, in capitals, with no implementation details. The plan wants lowercase `glossary.md` with Dataverse schema names, and the protected-paths pattern in Appendix A matches lowercase only. Adopting unchanged would leave the glossary unprotected.
- `grilling` (pinned) asks a round of questions at a time. Plan 6.2 says one question at a time. The plan's wording came from the older v1.1 video.
- `principle-never-block-on-the-human` and `principle-outcome-oriented-execution` conflict with rules 9 and 7. `principle-migrate-callers-then-delete-legacy-apis` assumes no external users.

Files changed:
- New: `docs/analysis/skills-reading-notes-batch2.md`, `skills/tan/unslop/`, `skills/tan/principle-*/` (24), `skills/pocock/grilling/`, `skills/pocock/domain-modeling/`
- Edited: `.claude/skills/create-verification-skill/SKILL.md`, `.claude/skills/maintain-verification-skill/SKILL.md`, `.claude/skills/pcp-triage/SKILL.md`, `docs/sources/plan-v3.1.md` (Appendix D picklist and a 4.5 row), `skills/README.md`, `CLAUDE.md`, `docs/progress.md`
- GitHub: new branch `main`

Open items:
- Discuss `poteto-mode` (questions are at the end of the batch 2 notes).
- Which batch 2 skills to adopt. My proposal is in the notes. Decide rounds against one at a time for `grilling`, and the glossary naming.
- Switch the GitHub default branch to `main` and protect it.
- Review of the two edited verification skills (rule 17).
- AutoTask and PRTG API or MCP integration: who builds it, with what read-only credential, and whether an MCP server for either exists. Not checked.

Next steps:
1. Talk through `poteto-mode`. Then read it in full if wanted.
2. Adopt or adapt batch 2 by Boroon's picks.
3. Write the first `lcp-verify` with `create-verification-skill` (stage 2).

Then (Session 3, second request), decisions by Boroon:
- **Glossary files lowercase.** `getai-domain-modeling` written in `.claude/skills/`: `glossary.md`, `glossary-map.md`, `docs/adr/`, a Schema line per term (Dataverse names or code symbols), day only.
- **Grilling in tranches of five at most.** `getai-grilling` written: most blocking first, the rest held. Plan 6.2 bullet changed from "one question at a time" to this. `ask-me` status line updated.
- **Three principles stay on the shelf** (`never-block-on-the-human`, `outcome-oriented-execution`, `migrate-callers-then-delete-legacy-apis`). Revisit when an issue calls for them. The cases to watch are in the batch 2 notes.
- **`poteto-mode` read.** Copied to `skills/tan/poteto-mode/`. Verdict in `docs/analysis/skills-reading-notes-batch2.md`: a Cursor plugin, not harness agnostic. It has a Claude Code adapter but nothing for GitHub Copilot or VS Code. Several playbooks break rules 1, 2, 6, 9 and 12. Proposal: do not adopt, lift a few small ideas. I did not read the `watch-pr` TypeScript (about 3,800 lines) line by line, only searched it.
- Both new skills are untested and need Boroon's review by PR (rule 17).

Open items added: plan line 703 says the executor's `lcp-verify` copy lives in `.github/skills/lcp-verify/`, while the verification skills now write to `.claude/skills/lcp-verify/` as Boroon asked. Copilot reads both (plan line 858), but the plan should pick one. Not changed. Unslop and the remaining principles: adoption not yet decided. Whether to lift the poteto ideas into `ask-me`.

Then (Session 3, third request), decisions by Boroon:
- **One skills folder: `.claude/skills/`.** Plan edited in five places (section 5.9 line about the two copies, the 8.x table row, C.5 heading, C.7 heading, and the two protected-paths lists, which now put skills under `.claude/**`). Plan 8 now says skills live in `.claude/skills/` only. The gate's trusted copy of `lcp-verify` stays in `factory-gates`. Copilot reading `.claude/skills` rests on the plan's cited GitHub docs and is untested by us. Check it in spike 0.6.
- **Four poteto habits lifted into `ask-me`:** open with the goal, label claims, classify a question before asking, fix/dismiss/ask on review comments. Not lifted: the 22 playbooks and the performance mantras. `ask-me` also now says the verification skills write to `.claude/skills/lcp-verify/`.
- Rule 17: `ask-me` change needs Boroon's review by PR.

Then (Session 3, fourth request), decisions by Boroon:
- **Adopted into `.claude/skills/`:** `unslop` and 21 `principle-*` skills (list in `skills/README.md`). Names unchanged so their links hold. A dated GET AI note sits at the top of each, and `unslop` has a new rule 34 (Australian English). `principle-guard-the-context-window` is adopted because Boroon likes it, with a note tying it to the 200K session limit.
- `ask-me` has a new "Principles to reach for" section. The three conflicting principles are listed there as shelved.
- Known gap: `principle-explain-the-number` links to `benchmark-checklist`, which we do not have. `principle-type-system-discipline` names `typescript-best-practices`, also not adopted. Notes in both skills.
- Batch 2 is finished except for review (rule 17) and testing. Nothing adopted has been run.

Then (Session 3, merges and `main`), done at Boroon's request:
- PR 3 (https://github.com/boroonmahanta/overnight-ai-factory/pull/3) merged the batch 2 work into the old default branch `claude/jolly-albattani-818i8e` (merge commit `9c8b91a`). Rule 17 review met for the batch.
- PR 4 (https://github.com/boroonmahanta/overnight-ai-factory/pull/4) merged that branch into `main` (merge commit `79eb828`), at Boroon's direction (rule 1: a human decides every merge to `main`).
- **`main` is now the GitHub default branch** (Boroon switched it). A ruleset `protect-main` guards it: pull request required, no force pushes, no deletions, all merge methods allowed, Boroon on the bypass list. `claude/jolly-albattani-818i8e` is retired and can be deleted once Boroon is happy.
- From now on, session branches start from `main`, and merge into `main` by pull request with Boroon's go.
- This closes the open items "real `main` branch" and "switch the default and protect it".

Then (Session 3, merge rule), decision by Boroon: **he merges every pull request into `main` by hand, to stay compliant with rule 1.** I open the pull request and stop. Noted in `CLAUDE.md`. PR 6 (log of the merges and `main` as default) was merged by him.

## Session 2, 2026-11-02, branch `claude/hopeful-mccarthy-znxbf8`

Done:
- Started step 1 of `docs/analysis/tshirt-sizing.md` section 4 (read the shortlist in full). Boroon said to use a top-level `skills/` folder that does not auto-load.
- Cloned the three public repos to scratch space, found the 16 skills in the first batch, and copied them unchanged into `skills/addy/` (3), `skills/tan/` (7), `skills/pocock/` (4) and `skills/benny/` (2). 49 files.
- Read every file of all 16 in full, including the four scripts.
- Wrote `skills/README.md` (sources, pinned commits, MIT licences) and `docs/analysis/skills-reading-notes.md` (safety read, assumptions we lack, one line each, findings).

Decisions:
- None approved by Boroon yet. "Read in full" is done. "Adopt" is not.
- Proposed only: nothing found that blocks adoption. Most skills need adapting (Cursor tools, Slack, Linear, Notion). `create-verification-skill` and `maintain-verification-skill` look like the template for `lcp-verify`. The Benny pair is the best built example of the outer loop.

Files changed:
- New: `skills/` (49 copied files plus `skills/README.md`), `docs/analysis/skills-reading-notes.md`
- Edited: `CLAUDE.md` (two rows added to the map), `docs/progress.md`

Open items:
- Which of the 16 to adopt, adapt or leave on the shelf (Boroon).
- Several of the 16 lean on skills we have not read: `unslop`, the `principle-*` skills, `poteto-mode`, `grilling`, `domain-modeling`. Decide if they are next.
- The Benny skills need a control adapter and a configured triage identity before they could run. Not buildable until `lcp-verify` and the ITSM tool are known.

Also done (later in Session 2): Boroon asked to adapt `ask-matt` into "ask-me". Written as `.claude/skills/ask-me/SKILL.md` (live, only runs when invoked). It routes by T-shirt size, day or night, and tags each skill live, shelf or planned. Credits Matt Pocock and the pinned commit. Not yet reviewed by Boroon. Tan, Pocock and Addy skills it names are still shelf, so it tells the user to adopt first or do the step by hand. Update its tags when a skill is adopted or an `lcp-*` skill is written.

Then (Session 2, third request): Boroon said "adopt the first five skills and adapt the rest". Read "first five" as the first five in the reading notes table. Done:
- Adopted unchanged into `.claude/skills/`: `constraint-driven-development`, `doubt-driven-development`, `source-driven-development`, `create-verification-skill`, `maintain-verification-skill`.
- Adapted into `.claude/skills/`: `lcp-blast-radius`, `getai-decision-log`, `getai-correct`, `lcp-how`, `lcp-why`, `getai-intake` (from Pocock `triage`), `getai-wizard`, `getai-questionnaire`, `lcp-triage` (the two Benny skills merged, to match the `lcp-triage` agent in plan 4.5). `ask-me` was already adapted from `ask-matt`.
- `ask-me` tags updated. `skills/README.md` records what became of each skill. Shelf copies kept as pinned originals.
- Decisions made by me, for Boroon to confirm: `lcp-triage` has no fixing and no PR, because the plan has a human decide and rule 3 needs scenarios from someone else. Pocock `triage` became `getai-intake`, the human day step. Adopted skills were left unchanged as asked, so the two verification skills still write to `.cursor/skills/`.
- Nothing adapted has been run. The adopted five were read in full before adoption (rule 19) and pinned.

Open items added: review the nine `lcp-*` skills (rule 17 says reviewed daytime PR). The adopted constraint skill's examples are JavaScript, not Power Platform. `lcp-triage` needs the triage workflow, `lcp-verify` and a Test credential before it can run. Only `create-verification-skill` can build `lcp-verify`.

Then (Session 2, fourth request), decisions by Boroon:
- **Keep the fix and PR step out of `lcp-triage` for now.** It may move in later when trust is built (trust ladder, evidence first, only into `integration`).
- **The skills were reviewed by Boroon and merged** to the default branch `claude/jolly-albattani-818i8e` (there is no `main` yet) by PR 1 (https://github.com/boroonmahanta/overnight-ai-factory/pull/1). This clears the rule 17 review for the nine `lcp-*` skills and `ask-me` as written. They are still untested.
- Boroon asked whether the `lcp-*` skills could be reused under a different prefix. Answer and open question are below in Open items.

Open items added: naming of the reusable skills. Rule 18 and the naming table use `lcp` only for the Power Platform profile. A generic skill (decision log, questionnaire, correct, wizard, intake) is not Power Platform specific. Options were put to Boroon in chat. Not decided.

Then (Session 2, fifth request), decisions by Boroon:
- **Naming.** `pcp` means pro-code platform. Skills that work for any profile are `getai-*`. Skills tied to Power Platform stay `lcp-*`. Code-profile versions will be `pcp-*`. Boroon recalled agreeing `pcp` earlier, but no record of it exists in the repo or in this session, so it is recorded here as agreed now.
- **Renamed** (folder, frontmatter name and all references): `lcp-decision-log`, `lcp-questionnaire`, `lcp-correct`, `lcp-wizard`, `lcp-intake` became `getai-decision-log`, `getai-questionnaire`, `getai-correct`, `getai-wizard`, `getai-intake`. Still `lcp-*`: `lcp-blast-radius`, `lcp-how`, `lcp-why`, `lcp-triage`.
- **Not done:** no `pcp-*` skills written yet. Plan Appendix D has `Custom.LaneProfile` as code or lcp. Adopting `pcp` there is a plan edit, not made.

Then (Session 2, sixth request), decisions by Boroon:
- **Wrote the four pro-code skills:** `pcp-blast-radius`, `pcp-how`, `pcp-why`, `pcp-triage`. Same methods as the `lcp-*` versions, pointed at code repos (dependency and contract breakage, entry points and tests, git and runtime history, repo sandbox repro). `pcp-triage` has no fix or PR step, same as `lcp-triage`. Untested.
- **Plan edit:** `Custom.LaneProfile` picklist is now `pro-code, lcp` (Appendix D) and the ledger `fact_run.profile` is `pro-code, lcp` (section 10.1). Was `code, lcp`. Edited in `docs/sources/plan-v3.1.md`. The naming table in `CLAUDE.md` is updated.
- `ask-me` and `skills/README.md` updated to name the three prefixes.

Open items added: the plan has no triage workflow for code repos. `pcp-triage` is a proposal until Boroon decides the trigger, the runner and the credential. The `pcp-*` skills and the rename are not yet reviewed by Boroon (rule 17). Other plan text that says "code profile" in prose is unchanged. Only the field values changed.

Then (Session 2, seventh request), decisions by Boroon:
- **Code-repo reports come from** AutoTask tickets, PRTG alerts, ADO service hooks, service desk webhooks and manual runs by day. **Start with the manual run by day.** Nothing is automated until manual runs show what is worth it.
- `pcp-triage` now has a "Where reports come from" table and a "Running it by hand" section. The person strips names, emails, phone numbers and record IDs first, because the Function the plan relies on for this does not exist yet. PRTG alerts will often be reroutes (infrastructure, not code).
- Partly answers the open question on ITSM tools: AutoTask and PRTG are named for code repos. The Power Platform clients are still unknown. `CLAUDE.md` updated.

Open items added: how to export from AutoTask and PRTG for a manual run (nobody has said). Whether the plan's `triage-inbox` and `Custom.TriageSource` picklist (service desk, Teams, alert, ADO) should add AutoTask and PRTG as sources. Not changed.

Then (Session 2, eighth request), decisions by Boroon:
- **Reviewed and approved for merge:** the `getai-*` rename, the four `pcp-*` skills, the `Custom.LaneProfile` change to `pro-code`, and the manual-run change to `pcp-triage`. Merged into the default branch `claude/jolly-albattani-818i8e` by a second pull request. Rule 17 is met for every skill in `.claude/skills/`.
- All skills are reviewed but **none has been run**. Reviewed is not the same as tested.

Files changed this session, in total: `skills/` (shelf, 49 copied files plus README), `.claude/skills/` (5 adopted unchanged, `ask-me`, 5 `getai-*`, 4 `lcp-*`, 4 `pcp-*`), `docs/analysis/skills-reading-notes.md`, `docs/sources/plan-v3.1.md` (two lines, pro-code), `CLAUDE.md`, `docs/progress.md`.

Open items still waiting on Boroon: how to export reports from AutoTask and PRTG; whether `Custom.TriageSource` adds AutoTask and PRTG; a real `main` branch (the repo has none, the default is `claude/jolly-albattani-818i8e`); the next skills to read (`unslop`, `principle-*`, `poteto-mode`, `grilling`, `domain-modeling`); fixing the two verification skills so they write to `.claude/skills/` and `lcp-verify`.

Next steps:
1. Boroon reads `docs/analysis/skills-reading-notes.md` and picks adopt, adapt or shelf for each of the 16.
2. Write the GET AI router skill by size (tshirt-sizing step 3), then the first `lcp-*` skills.
3. Update the "Not yet approved" lines in `docs/analysis/tshirt-sizing.md` once Boroon decides.

## Session 1, 2026-11-01, branch `claude/jolly-albattani-818i8e`

Done:
- Added the `/bro` skill at `.claude/skills/bro/SKILL.md`. It is copied unchanged from `cursor/plugins`, `pstack/skills/bro`. It restates the last message in plain language. It only runs when invoked.
- Read and digested, in full: the V3.1 plan, the Spec Kit Part 2 transcript, the Anthropic workshop transcript and Boroon's original Word plan.
- Fixed GitHub push access. The Claude GitHub App was not installed on the repo. Boroon installed it on the one repo. Push now works.
- Built this context structure so work can span many short sessions: `CLAUDE.md` (map), this log, and full sources in `docs/sources/`.
- Boroon re-uploaded five research files. Three were byte-identical to files already saved (Spec Kit transcript, Anthropic workshop transcript, Word plan) and were skipped. The other two, the Tan and Pocock podcast and the Pocock v1.3 transcript, were read in full and saved verbatim.
- Boroon then uploaded two earlier reports, "Grill the Spec, Lock the Tests" and V2.1. Both were read in full and saved verbatim. The main plan supersedes them. They are kept for detail the plan condenses.
- Boroon then uploaded "plan_V3.1_latest" and "plan_V3". The V3.1 file was byte-identical to the copy already saved, so it was skipped. V3 is new. V3.1 is an in-place edit of V3, so a line comparison showed everything unique to V3 is older wording that V3.1 replaced. V3 was saved as a superseded snapshot.
- Boroon then uploaded the Pocock v1.1 transcript, a second copy of the Pocock v1.3 transcript and the Tan podcast (both byte-identical to saved files, skipped), and five research notes. The v1.1 transcript and the notes were saved verbatim under `docs/sources/` and `docs/sources/research-notes/`.
- Boroon added two skills-review transcripts: a review of the pstack skills and a video comparing the packs of Addy Osmani, Matt Pocock and Lauren Tan. Both saved verbatim. Boroon then asked for a comparison. The three repos were cloned into scratch space (not kept) and every skill was listed from them. Two analysis files were written in `docs/analysis/`: `skills-comparison.md` and `tshirt-sizing.md`. Verdicts rest mostly on descriptions and routing documents, not full skill bodies.
- Boroon finally uploaded the full research folder as a zip. Of 43 files, 22 were already in the repo and were skipped, plus two extra copies of the original plan (`uploaded_plan_pandoc.md`, `uploaded_plan_yaml.txt`) whose text matches the version already saved. The new files were added: reports V1 and V2, the runtime and costs note, eight GitHub and Azure notes, five Power Platform notes (including the V3.1 changes brief and the review of the uploaded plan), five workshop slide images, and the engineer one-pager.

Decisions:
- Sessions stay under about 200K tokens. The context file is a short map. Full sources are read on demand by line range.
- Skills live in the repo under `.claude/skills/`, not in a user-level folder.
- **T-shirt sizes approved by Boroon on 1 November 2026:** XS, S, M, L and XL, with the rule that the size is the largest answer across reversibility, blast radius, clarity, verifiability, effort and residency. Summary in `CLAUDE.md`, detail in `docs/analysis/tshirt-sizing.md`. Not yet approved: the skills named for each size, the work-size ADO field, the router skill, and adding the sizes to the plan itself.

Files changed:
- `.claude/skills/bro/SKILL.md`, `CLAUDE.md`, `docs/progress.md`
- `docs/sources/plan-v3.1.md`, `uploaded-plan-software-factory.md` and `.docx`, `transcript-anthropic-agents-run-for-hours.md`, `transcript-spec-kit-part-2.md`, `transcript-tan-pocock-podcast.md`, `transcript-pocock-skills-v1.3.md`, `report-grill-the-spec-lock-the-tests.md`, `report-v2.1-two-lanes-one-gate.md`, `plan-v3.md`, `transcript-pocock-skills-v1.1.md`, `report-v1-fund-nights-on-credits.md`, `report-v2-two-lanes-one-gate.md`, `research-notes/` (19 files in three folders), `workshop-slides/` (five images)
- `docs/one-pager/` (the engineer one-pager as HTML and Markdown)
- `docs/analysis/skills-comparison.md`, `docs/analysis/tshirt-sizing.md`, `docs/sources/transcript-pstack-skills-review.md`, `docs/sources/transcript-skills-comparison-addy-pocock-tan.md`

Open items: see above.

Next steps:
1. Boroon adds more context in the next session. Record it here and in `CLAUDE.md` if it changes a decision.
2. Read the shortlist of skills in full, starting with the first batch in `docs/analysis/tshirt-sizing.md` step 2, once Boroon approves it.
3. Decide the work-size ADO field and the router skill, then add the sizes to the plan if Boroon agrees.
4. Decide the first real build task. The plan's stage 0 and stage 1 are the starting point.
