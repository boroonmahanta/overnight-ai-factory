# Spike 0.13: Azure DevOps and GHE.com

Plan section 11.1, row 0.13 (ADO 2448, parent 2434). Session 82 (app title "69. Stage 0 - Spike - ADO and GHE.com (2448)"), from Tuesday 8 December 2026, on the laptop. Dated Wednesday 9 to Thursday 10 December (the holiday plan). The first Stage 2 story. 2552 (the orchestrator Function, Tuesday 15 to Thursday 17 December) depends on it.

**Status: planned, not run.** Nothing is made yet. The scratch list below waits on Boroon's word.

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

Proposed names. Nothing here is made until Boroon says so.

| Thing | Where | Made by | After the spike |
|---|---|---|---|
| Entra app `getai-factory-orchestrator` and its service principal | GET AI tenant | `az`, as Boroon | **Kept** for 2552, the orchestrator (like `getai-fl1-exec` after spike 0.2) |
| Its entry in Azure DevOps: Stakeholder, Contributors in `getai-overnight-ai-factory` | `getai` organisation | the Service Principal Entitlements API, as Boroon | **Kept** for 2552. Basic only if Stakeholder fails a step |
| Repo `AI-Business-Solutions/boards-probe` (private, scratch), with `probe.yml`, `probe/boards_probe.py`, an `integration` branch and four repository variables | `getai.ghe.com` | `gh` and `git`, as Boroon | Deleted. No `factory` property, so no org ruleset and no gate run applies to it |
| GitHub environment `orch-probe` | that repo | the first run | Deleted with the repo |
| Federated credential `boards-probe-orch` on the app, subject `repo:AI-Business-Solutions@703381/boards-probe@<repo-id>:environment:orch-probe` | the app | `az`, as Boroon | Deleted |
| The GitHub connection to `AI-Business-Solutions`, with `boards-probe` only, and the Azure Boards app on that repo only | the project, and the GHE.com org | **Boroon, in the portal** | Boroon's choice at the end: keep it for Northwind's holiday PRs (swap `boards-probe` for `ai-factory-nwt`), or remove it |
| Scratch User Stories A, B, C ("Spike 0.13 scratch ...") | `getai-overnight-ai-factory` | the identity | Set to Removed by the identity (the dashboard skips Removed stories), then deleted at Boroon's word |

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

## Results

Not run yet.

## Clean-up

Not started.
