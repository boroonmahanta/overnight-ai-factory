# Spike 0.13: Azure DevOps and GHE.com

Plan section 11.1, row 0.13 (ADO 2448, parent 2434). Session 82 (app title "69. Stage 0 - Spike - ADO and GHE.com (2448)"), from Tuesday 8 December 2026, on the laptop. Dated Wednesday 9 to Thursday 10 December (the holiday plan). The first Stage 2 story. 2552 (the orchestrator Function, Tuesday 15 to Thursday 17 December) depends on it.

**Status: passed, 9 December 2026. ADO 2448 is Done** (Boroon, 9 December 2026: "mark 2448 Done"). All three parts ran that morning. The identity made, moved, commented on and linked stories by the REST API as Stakeholder, and `AB#` links came from GHE.com. **The clash is real:** `Fixes AB#<id>` merged into `main` moved a story from Proposed straight to Done, by the Azure Boards app. The fallback works too: the identity wrote a GitHub Pull Request link in the app's own form. **Edited into the plan and cleaned up the same day, at Boroon's word** ("update docs with these findings and progress.md file too and then clean up"). Boroon's words on 9 December: "make the app, its ADO entry, the test repo and the credential, and run Part 1"; then he made the connection, and said "You merge them" for Part 2's three scratch PRs.

**Exit test (plan 11.1):** the orchestrator service principal changes states and writes links on the Azure DevOps REST API, and Azure Boards `AB#` links work from GHE.com. **If the `AB#` links fail:** the orchestrator Function writes the links itself. Plan 6.4: every engagement PR carries `AB#<id>`, and only the orchestrator service principal moves states.

## What we know before running (desk checks, 8 December 2026)

Read only, as Boroon, from the laptop, and from Microsoft Learn.

1. **Azure DevOps takes Entra service principals.** Each one must be added to the organisation by hand or by the Service Principal Entitlements API, with an access level and project groups; Entra app permissions play no part. It gets a token for the Azure DevOps resource `499b84ac-1321-427f-aa17-267ca6975798`, can't sign in to the web portal and can't make PATs. Without the org entry, calls fail with `TF401444` ([service principals in Azure DevOps](https://learn.microsoft.com/azure/devops/integrate/get-started/authentication/service-principal-managed-identity)).
2. **Stakeholder access may be enough, and is free.** Stakeholders "view, add, and edit work items" and change state, but in a private project they can't add new tag names, only use existing ones ([Stakeholder quick reference](https://learn.microsoft.com/azure/devops/organizations/security/stakeholder-access)). Basic is paid per identity in each organisation. The spike starts with Stakeholder.
3. **The `getai` organisation already holds one service principal,** `GETAI-Project-Setup-ADO` (the Get AI Engineer's project setup, by its name). So the organisation takes them. It is not ours and the spike does not use it.
4. **Azure Boards supports GHE.com.** A Boards project can connect to "GitHub Enterprise Cloud with data residency": in preview from Sprint 248 (2025), then announced for Boards and Pipelines in Sprint 260 ([Sprint 260](https://learn.microsoft.com/azure/devops/release-notes/2025/sprint-260-update#azure-boards)). The main "Connect Azure Boards to GitHub" page still names only GitHub.com and GitHub Enterprise Server.
5. **Nothing is connected yet.** `getai-overnight-ai-factory` has no GitHub connection (the `githubconnections` API returns 0). The Azure Boards app is not installed on `AI-Business-Solutions` or `GetAI-IP`.
6. **There is no API to make the connection.** The connection is made in Project settings, and it installs the Azure Boards app on the GitHub side, which needs an org owner's consent on `getai.ghe.com`. So that one step is Boroon's, in the portal. Everything else here is done by code.
7. **`AB#` links only from a PR's description, a commit message or an issue,** not from a PR title or a comment ([link to GitHub](https://learn.microsoft.com/azure/devops/boards/github/link-to-from-github)). Plan C.7's PR body puts `AB#<id>` in the description, which fits.
8. **`AB#` can also move states, which clashes with plan 6.4.** When a PR merges into the default branch, `Fixes AB#12`, or a state name or state category before `AB#12` (for example `Testing AB#12`), moves the work item (same page; Sprint 255). Agile build v1's User Story has no state in the Resolved category, so `Fixes AB#12` would move a story to its first Completed state, Done. The User Story states are Proposed, Analysis, Awaiting business, Ready to build (all Proposed category), Building, Testing, UAT Ready, In UAT, PROD Ready, In PVT, Blocked (In Progress), Done (Completed) and Removed. Transitions are not applied when a PR merges into another branch, such as `integration`. The spike tests this.
9. **A process rule can stop a transition by group membership** ("Restrict the transition to state", inherited processes; [workflow rules](https://learn.microsoft.com/azure/devops/organizations/settings/work/apply-rules-to-workflow-states#restrict-state-transition-based-on-user-or-group-membership)). It is one way to keep states to the orchestrator. Not tried here; it belongs to 2554 or 2552.

## The plan

Three parts, in one sitting where possible. The probe job runs on `getai.ghe.com` as the orchestrator identity, by GitHub OIDC, no secret: the same path the orchestrator's scheduled Actions will use.

**Part 1. The orchestrator identity on the REST API** (before the connection):

1. `whoami`: Azure DevOps names the identity, and a WIQL query reads the project.
2. `create`: three scratch User Stories, A, B and C, made by the identity.
3. `move`: A goes Proposed, Ready to build, Building, Testing. Each write carries a `test` on the revision, as the orchestrator's will, and a write on a stale revision must be refused.
4. `comment` on A, and `link` a Hyperlink on A (the simplest form of "the Function writes links itself").
5. `connections`: whether the identity can read the project's GitHub connections.

**Part 2. `AB#` from GHE.com** (after Boroon's connection step). PRs in the scratch repo, made from the laptop as Boroon, as a human's would be:

6. A commit and a PR into `main` whose description says `AB#<A>`. Expect GitHub Commit and GitHub Pull Request links on A, made by the Azure Boards app, and after the merge, the merge commit. A's state must not change.
7. A PR into `main` that says `Fixes AB#<B>`, merged. Does B move to Done? (Expected yes, from point 8 above.)
8. A PR into `integration` that says `Fixes AB#<C>`, merged. C's state should not change.

**Part 3. The identity writes the PR link itself:**

9. A PR with no `AB#`, and the identity adds it to C as a "GitHub Pull Request" link, in the same form the app wrote on A (read from A's links). Then `read` A, B and C as the identity.

**Passes when** steps 1 to 4 and 9 work as the identity, and step 6 links from GHE.com. Steps 7 and 8 are findings either way.

## What gets made

Made at Boroon's word on 9 December 2026, except the connection (his portal step) and the scratch stories (Part 1). The app's IDs are in ADO 2448, not here.

| Thing | Where | Made by | State | After the spike |
|---|---|---|---|---|
| Entra app `getai-factory-orchestrator` and its service principal (single tenant, no secret, no certificate, no API permissions) | GET AI tenant | `az ad app create`, `az ad sp create`, as Boroon | Made 9 December, about 01:00 UTC | **Kept** for 2552, the orchestrator (like `getai-fl1-exec` after spike 0.2) |
| Its entry in Azure DevOps: **Stakeholder**, in `[getai-overnight-ai-factory]\Contributors` | `getai` organisation | `POST .../_apis/serviceprincipalentitlements` (7.1-preview.1), as Boroon | Made 9 December; read back: descriptor kind `aadsp`, the one group | **Kept** for 2552. Basic only if Stakeholder fails a step |
| Repo `AI-Business-Solutions/boards-probe` (private, scratch), with `.github/workflows/probe.yml`, `probe/boards_probe.py` (copies here), an `integration` branch and four repository variables (`TENANT_ID`, `ORCH_APP_ID`, `ADO_ORG`, `ADO_PROJECT`) | `getai.ghe.com` | `gh`, as Boroon (files by the contents API) | Made 9 December | Deleted. No `factory` property, so no org ruleset and no gate run applies to it |
| GitHub environment `orch-probe` | that repo | the first run | | Deleted with the repo |
| Federated credential `boards-probe-orch` on the app, subject `repo:AI-Business-Solutions@<org-id>/boards-probe@<repo-id>:environment:orch-probe` | the app | `az ad app federated-credential create`, as Boroon | Made 9 December, 01:07 UTC | Deleted |
| The GitHub connection to `AI-Business-Solutions`, with `boards-probe` only, and the Azure Boards app on that repo only | the project, and the GHE.com org | **Boroon, in the portal** | Made 9 December, about 02:16 UTC (app installed for selected repos; connection read back by the identity: one connection, `boards-probe` only) | The connection is kept, now with no repos; the app's install went with the repo (finding 20). 2552 installs the app for `ai-factory-nwt` and adds it to the connection |
| Scratch User Stories A, B, C ("Spike 0.13 scratch ...") | `getai-overnight-ai-factory` | the identity | Made in Part 1: 3418, 3419, 3420 | Set to Removed by the identity (the dashboard skips Removed stories), then deleted at Boroon's word |
| Scratch PRs 1 to 3 (merged by Claude as Boroon, at his word) and PR 4 (open, not to be merged), with branches `spike-a` to `spike-d` | `boards-probe` | `gh`, as Boroon | Made 9 December | Deleted with the repo |

Cost: Stakeholder is free; a few minutes of Actions; no AI credits.

## Boroon's portal step: connect the project to `AI-Business-Solutions`

Only after Part 1, when the scratch repo exists. Browser, signed in as you on both sites.

1. Open https://dev.azure.com/getai/getai-overnight-ai-factory/_settings/boards-external-integration (Project settings, Boards, GitHub connections).
2. Choose the **GitHub Enterprise Cloud with data residency** option.
3. Enter `https://getai.ghe.com` and continue.
4. Sign in to `getai.ghe.com` as `boroon-mahanta` and authorise Azure Boards.
5. Pick the organisation **`AI-Business-Solutions`**.
6. In "Add GitHub Repositories", **clear every repo, then tick only `boards-probe`**. It preselects every repo you administer, including client ones. Save.
7. On `getai.ghe.com`, at "Approve, Install, & Authorize", choose **Only select repositories**, pick `boards-probe` only, and confirm.
8. Back in Project settings, the connection should list `boards-probe` only. Tell me when it does, or what you see if a screen differs from these steps (they follow Microsoft's pages, which show GitHub.com).

**What actually worked (9 December 2026):** at step 5, `AI-Business-Solutions` was not in the list, though Boroon owns it. The dialog said only orgs with an installation are shown: "you can create a new installation in another account or organization on GitHub". So the app went on first: https://getai.ghe.com/apps/external-app/azure-boards (an external app on GHE.com, owner `microsoft`), **Install**, `AI-Business-Solutions`, **Only select repositories**, `boards-probe`. After that the connection was made with `boards-probe` only. For the next org: install the app first, then connect.

## Results

### Part 1: the identity on the REST API (9 December 2026): passed

Six runs of `probe.yml` in `AI-Business-Solutions/boards-probe`, from `main`, about 01:09 to 01:35 UTC, each signed in by GitHub OIDC as `getai-factory-orchestrator` (the subject claim as above). The first run was about 2 minutes after the credential was made, and its sign-in worked. Azure DevOps answers below are as the probe printed them.

| Step | Run | What happened |
|---|---|---|
| 1 `whoami` | 44660841 | `connectionData` 200: authenticated as `getai-factory-orchestrator`, descriptor kind `aadsp`. The project read back as private, and a WIQL query counted 153 User Stories |
| 2 `create` | 44671781 | Three User Stories made, 200 each: **3418 (A), 3419 (B), 3420 (C)**, "Spike 0.13 scratch A (delete after)" and so on, each at rev 1 in Proposed, `System.CreatedBy` the identity |
| 3 `move` | 44672011 | A went Proposed, Ready to build, Building, Testing, 200 each, at revs 2 to 4, `System.ChangedBy` the identity, reason "Moved out of state ..." each time. The fourth write carried `test /rev = 1` on rev 4 and was **refused: HTTP 412, `TestPatchOperationFailedException`, `VS403351`**, so the orchestrator's revision guard works |
| 4 `comment` | 44675691 | A comment on A, 200, by the identity |
| 4 `link` | 44675876 | A Hyperlink to the repo's `integration` branch on A, 200, read back in A's relations |
| 5 `connections` | 44677631 | `githubconnections` 200 with no connections: the identity can read the project's GitHub connections. (The script now prints the count) |
| read A | 44679716 | A at rev 6 in Testing. All six updates by the identity: four state changes, the comment (rev 5) and the Hyperlink (rev 6) |

**Findings from Part 1:**

10. **Stakeholder is enough for the orchestrator's writes.** Make, move, comment on and link a User Story, as a service principal with Stakeholder access (free) in the project's Contributors. Basic was not needed. Tags were not tried (point 2: a Stakeholder can't add a new tag name in a private project; the orchestrator should use existing tags only).
11. **The service principal entry takes one API call,** `POST https://vsaex.dev.azure.com/getai/_apis/serviceprincipalentitlements?api-version=7.1-preview.1` with the Enterprise app's object ID, `accountLicenseType: stakeholder` and `groupType: projectContributor`. Its reply listed no project groups, but the Graph memberships API showed it in `[getai-overnight-ai-factory]\Contributors`. Its access shows as "pending" until it first signs in. 2552 can make each engagement's entry the same way.
12. **ADO writes the identity's display name as the changer,** "getai-factory-orchestrator", so the board shows who moved a story. Its unique name is `<tenant-id>\<object-id>`.
13. **A new GHE.com credential worked about 2 minutes after it was made.** Spike 0.2 said to wait about 5.

### Part 2: `AB#` from GHE.com (9 December 2026): links work; the clash is real

PRs 1 to 3 in `boards-probe` were opened from the laptop as Boroon at 02:21 UTC, and merged with merge commits at 02:23 UTC (by Claude as Boroon, at his word). Stories read back as Boroon and as the identity (runs 44684361 and 44686211).

| Step | PR | What happened |
|---|---|---|
| 6 | PR 1 into `main`, description `AB#3418`, commit message `... AB#3418` | Before the merge, "Azure Boards" added a **GitHub Commit** link (on the push) and a **GitHub Pull Request** link (on opening), each within about 3 seconds. After the merge it added the merge commit, about 2 seconds later. **3418 stayed in Testing.** Passed |
| 7 | PR 2 into `main`, description `Fixes AB#3419` | PR link on opening. On the merge, **3419 went from Proposed straight to Done**, about 2 seconds later, `ClosedBy` "Azure Boards", reason "Moved out of state Proposed". The merge commit was linked too. The branch's own commit was not, as its message had no `AB#` |
| 8 | PR 3 into `integration`, description `Fixes AB#3420` | PR link on opening. On the merge, **3420 stayed in Proposed**, and the merge commit was linked |

### Part 3: the identity writes the PR link itself (9 December 2026): passed

PR 4 into `main` names no work item (left open, not merged). Run 44685261, as the identity, added to 3420 an `ArtifactLink` with `url` `vstfs:///GitHub/PullRequest/<repo-guid>%2f4` and `name` "GitHub Pull Request", the same form as the app's links on 3418: **200**, read back in 3420's relations. The documented artifact query (`POST .../_apis/wit/artifacturiquery?api-version=7.1`) then returned 3418 for PR 1, 3419 for PR 2, and 3420 for both PR 3 (the app's link) and PR 4 (the identity's). The app wrote nothing on PR 4. Not checked: how the web form's Development section shows PR 4.

### Findings from Parts 2 and 3

14. **`AB#` links work from GHE.com,** for commits (on push), PRs (on opening) and merge commits (on merge), into `main` and into `integration`, within seconds. They are made by "Azure Boards" (a service identity, unique name `Boards\<id>`), not by the person or the orchestrator.
15. **The app installs per org before the connection can see it** (above). It is an external app on GHE.com, owner `microsoft`. It asks for write on code (contents), Actions, checks, issues, pull requests, statuses and repository projects, and read on deployments and metadata. So on an engagement repo it could write code. Install it for selected repos only.
16. **The app rewrites the PR description.** `AB#3418` became `[AB#3418](https://dev.azure.com/getai/<project-id>/_workitems/edit/3418)`. Anything that reads the PR body (plan C.7's template, a check for `AB#`) must accept both forms. It made no comments, checks or statuses on the PRs.
17. **The clash with plan 6.4 is real.** A human's `Fixes AB#<id>` into `main` moves a story to Done at once, from any state, by the app, skipping the board's workflow. Into `integration` it does nothing. Desk point 8 lists the other words that do the same (any state name or state category before `AB#`). So "only the orchestrator moves states" needs a guard, as plan 6.4 assumes it holds. Two ways, both untested: the gate fails a PR whose description puts a state word before `AB#`, or a process rule ("Restrict the transition to state", desk point 9) lets only the orchestrator's group into states such as Done. Whether such a rule also stops the app is not known.
18. **The fallback works, with one catch.** The identity can write a GitHub Pull Request link that ADO treats like the app's own (same form, same artifact query result). But the `<repo-guid>` in the link is internal to the connection: the documented `githubconnections/{id}/repos` API returns only the repo's URL. It can be read from any link the app has already made for that repo. So the orchestrator would keep one GUID per connected repo, read once.
19. **The artifact query finds a PR's stories** without reading the PR body: `artifacturiquery` with `vstfs:///GitHub/PullRequest/<repo-guid>%2f<number>`. It needs the same GUID.

## Verdict: passed

The exit test is met. As `getai-factory-orchestrator`, by GitHub OIDC from a `getai.ghe.com` job with Stakeholder access, the identity changed states (with a revision guard) and wrote links on the REST API. Azure Boards `AB#` links work from GHE.com once the app is installed and the project connected. The fallback (the orchestrator writes the PR link itself) also works.

## Plan edits (made 9 December 2026, at Boroon's word)

Edited into `docs/sources/plan-v3.1.md`:

1. **5.3:** a paragraph on the orchestrator identity: `getai-factory-orchestrator`, Stakeholder in each project's Contributors, added by the Service Principal Entitlements API; OIDC from a GHE.com job tested, the Azure Function's sign-in left to 2552 (findings 10 to 12).
2. **5.11:** the opening paragraph's "[unverified]" and "not researched" replaced with the results; new paragraphs on links (the app, the orchestrator's own link with the repo GUID, the artifact query) and on the app moving states, with the guard still to choose (findings 14 and 16 to 19).
3. **6.4:** `AB#<id>` alone in the PR description; the app installed per org for the project's repos only, and the connection; the orchestrator-only rule needs a guard (findings 15 and 17).
4. **11.1, row 0.13** and **15.1:** passed, 9 December 2026.
5. **14.4:** a row, "ADO and GHE.com".
6. **C.7:** `AB#<id>` alone in the PR body.

## Clean-up (9 December 2026, at Boroon's word)

- **3418, 3419 and 3420 set to Removed by the identity** (runs 44689411, 44718826 and 44720016; from Testing, Done and Proposed). Each move also checked the revision guard again (HTTP 412 on the stale write). Removed stories stay in ADO; the dashboard skips them.
- **The credential `boards-probe-orch` deleted** (the app now has 0 federated credentials).
- **The repo `AI-Business-Solutions/boards-probe` deleted** (read back: 404), with its PRs, branches, environment and variables. The copies here are the only record of the probe.
- **Kept for 2552:** the Entra app `getai-factory-orchestrator` and its ADO entry (Stakeholder, Contributors).

20. **Deleting the only selected repo removed the Azure Boards app's install from the org,** and the project's GitHub connection was left with no repos (read back: one connection, 0 repos; the app no longer in `AI-Business-Solutions`' installations). So before Northwind's PRs carry `AB#` (Fri 18 Dec), the app is installed again on `AI-Business-Solutions` for `ai-factory-nwt` only, and the connection gets that repo, or is removed and made again. Portal steps, as above; for 2552.
