# Slice 3: the webhook, the Azure Boards app and the guard test (ADO 2552)

ADO 2552, Session 85 (app title 72), 11 December 2026. Run from the laptop with the owner's own sign-ins: `gh` on `getai.ghe.com`, and `az` for Azure and ADO. Times are UTC. The IDs are in a comment on ADO 2552, not here, as this repo is public. That covers the webhook, both connections, the app's install, the scratch repo and work items, the repo GUID and the ping's delivery.

**Result: slice 3 passes.**
- The Azure Boards app is installed on `AI-Business-Solutions` for `ai-factory-nwt` only, and the project's one GitHub connection lists that repo.
- The webhook on `ai-factory-nwt` is live, and GitHub's ping got HTTP 200.
- A `Fixes AB#` merge left a guarded scratch story where it was. A control showed the app does still act on `Fixes`.
- A real `create` event on `ai-factory-nwt` moved the story, as the orchestrator.

That meets acceptance criterion 6 and the install and connection parts of criterion 7. The rest of criterion 7 is slice 5: the repo's ID in `project.json`, and the Function writing the link.

## What was made, and where it ended

| Thing | Where | Made by | End |
|---|---|---|---|
| Scratch repo `orchestrator-probe` (private, `main`, one README, no `factory` property, so the gate's rulesets skip it) | `AI-Business-Solutions` | `gh` | **Deleted**, read back 404 |
| The Azure Boards app, for selected repos | `AI-Business-Solutions` | The owner, in the portal | **Kept**, for `ai-factory-nwt` only |
| A GitHub connection holding both repos | The project | The app's setup page | **Kept**, now listing `ai-factory-nwt` only |
| Spike 0.13's old connection (empty, its install gone) | The project | Spike 0.13 | **Removed** by the owner in the portal; read back: one connection left |
| Webhook (`create`, `pull_request`, `check_run`; JSON; SSL verified; active) | `ai-factory-nwt` | `gh`, by code | **Kept**, live |
| Scratch User Story 4348, "Scratch: Boards app guard test (2552)", no tags | The project | REST, as the owner | **Removed** |
| Scratch Task 4349, "Scratch: Boards app control test, unguarded Task (2552)", no tags | The project | REST, as the owner | **Removed** |
| Scratch branch `4348-guard-test` | `ai-factory-nwt` | `gh` | **Deleted**, read back 404 |

## Steps and results

### 1. The app (02:25)

The owner installed the app from its external app page on `getai.ghe.com`. He chose `AI-Business-Solutions`, then **Only select repositories**, with `ai-factory-nwt` and `orchestrator-probe`. GitHub then opened ADO's "Setup your Azure Boards project" page, where he chose organisation `getai` and project `getai-overnight-ai-factory`, then **Continue**. It landed on the project's boards.

Read back on the org, the install is for selected repositories. It has the permissions spike 0.13 found:
- write on actions, checks, contents, issues, pull requests, repository projects and statuses;
- read on deployments and metadata.

Its events are `commit_comment`, `issues`, `issue_comment`, `pull_request`, `push` and `repository`. The owner's `gh` login cannot list an install's repositories (HTTP 403: that call needs a GitHub App user token), so the repos were read on the ADO side.

### 2. The connection

The setup page made a **new** connection holding both repos, named after the org's node ID and the new install. It did not reuse spike 0.13's empty one. So no "Add repositories" step and no `reposBatch` call were needed. The old connection stayed beside it, empty.

### 3. The webhook (02:35)

Made with `gh api` (POST to the repo's hooks), after the owner told the second engineer.
- **The address** came from `az functionapp show`. On Flex Consumption it is in `properties.defaultHostName`; the top-level `defaultHostName` is null. A first try read that one, sent no address, and GitHub refused it (HTTP 422, "url cannot be blank"). Nothing was made; the repo still had 0 hooks.
- **The secret** was read from the vault by `az` inside a Python helper. It went only into the JSON on a pipe to `gh api --input -`. It was never printed, put on a command line or saved.
- **GitHub's ping:** HTTP 200 in 4.7 s. The reply was "pong: signed in to Azure DevOps as getai-factory-orchestrator", and the request carried `X-Hub-Signature-256`.
- **Application Insights:** request `github` 200 in 2.8 s. The traces on the same operation show the managed identity's token, the federated sign-in and "ping <delivery>: signed in to Azure DevOps as getai-factory-orchestrator".

### 4. The guard test (02:38 to 02:42)

- **The setup:** the scratch story was made, then moved from New to Testing as the owner, who is in "Factory State Movers", with a `/rev` test. In `orchestrator-probe`, a pull request from `guard-test` into `main` had the body `Fixes AB#4348`.
- **On opening:** the app added a "GitHub Pull Request" link to the story, about 6 s after the PR opened.
- **The merge (02:39:13):** the app linked the merge commit at 02:39:15 and rewrote the PR body into a link to the work item.
- **No state change.** The story was still in Testing at 02:42:04, about 3 minutes later.
- **No trace:** no comment, review, status or check run from the app on the PR or the commit, and no note on the story. The refusal is silent wherever we could read.

### 5. The control (02:42)

A story that doesn't move does not prove the app tried to move it. So a scratch **Task** got the same kind of pull request; the guard covers only User Stories and Bugs. The app moved the Task from New to Closed about 1.5 s after the merge, as "Azure Boards". So the app does still act on `Fixes AB#` here, and the guard is what held the story.

### 6. The orchestrator moves the story (02:54 to 02:55)

The state map moves a day branch's story to Building only from New, Refining, Ready to build, Needs rework, Integrated or UAT Ready. Testing is not among them. So the owner first moved the story from Testing to Ready to build, an unguarded state, with a `/rev` test.

Then the branch `4348-guard-test` was created on `ai-factory-nwt` from `main`:
- **The delivery:** the `create` delivery got HTTP 200 in 4.2 s.
- **The move:** at 02:55:03 the story went from Ready to build to Building, changed by `getai-factory-orchestrator`.
- **The note:** "Moved to Building: branch 4348-guard-test created by <the pusher's login>. [factory-control]".

The branch was then deleted, and reading it back gave 404.

### 7. Clean-up (03:52 to 04:00, at the owner's word)

1. **The probe out of the connection:** by `reposBatch` with `operationType` `remove`, HTTP 200. Read back, the connection lists `ai-factory-nwt` only.
2. **The probe off the app's install:** done by the owner in the portal. By code, `DELETE /user/installations/{id}/repositories/{id}` refused the `gh` OAuth token (HTTP 403, "You do not have permission to modify this app"); that call takes a classic personal access token. Read back from the org's audit log: `integration_installation.repositories_removed`, naming only `orchestrator-probe`.
3. **The old connection:** removed by the owner in the portal (Project settings, GitHub connections, the row with "(empty)" repositories). A `DELETE` on the connection by REST gives HTTP 404, as there is no public API for it. Read back: one connection.
4. **The repo:** deleted after step 2, read back 404. The app's install was still there afterwards, for selected repositories. In spike 0.13, deleting the only selected repo removed the install.
5. **The scratch items:** both moved to Removed. The Task needed two moves, Closed to Active to Removed, because the Task type in "Factory Builds" allows only Active or New from Closed.

## Findings

1. **The guard stops the Azure Boards app.** `Fixes AB#` merged into `main` left a guarded story where it was, while the same kind of merge closed an unguarded Task. The app still writes its links, and its refused state change leaves no trace.
2. **Tasks are not guarded.** `Fixes AB#<task>` closes a Task. Northwind's open pull request 9 names a Task (2568). The second engineer was told to write `AB#<id>` alone.
3. **The app's setup page makes a new connection.** It does not reuse an empty one, so an old empty connection has to be removed by hand.
4. **The connection's repos API returns URLs only, no repo GUID.** The GUID appears only in the app's links: `vstfs:///GitHub/PullRequest/<repo GUID>%2f<number>` and `vstfs:///GitHub/Commit/<repo GUID>%2f<sha>`. `ai-factory-nwt`'s GUID waits for its first pull request event the app links (slice 5).
5. **On Flex Consumption,** the Function's host name is in `properties.defaultHostName`, not `defaultHostName`.
6. **Cold starts take 4.2 to 4.7 s per delivery as GitHub sees it,** inside its 10-second timeout. The Function itself took 2.8 s.
7. **Two steps need the portal with our sign-ins:** changing the app install's repositories (the `gh` OAuth token is refused), and deleting a connection (no public API).
8. **The Azure SDK's HTTP logging writes request and response headers to `AppTraces` at Information level on every sign-in** (values redacted). It spends the workspace's 0.1 GB daily cap faster than needed.
9. **Northwind's pull requests 6 and 7 merged on 10 December, before the webhook existed.** Their stories, 2566 and 2560, stay in Awaiting review; the state map would have moved them to UAT Ready. No later event will move them.

## What is left for 2552

- **Slice 4:** `integration` up to `main` by a pull request, then a scratch story moved by a real branch, pull request, gate result and merge on `ai-factory-nwt`, each move read back.
- **Slice 5:** a gate PR for `azure_boards_repo_id` in `projects/nwt/project.json`, once the app has linked a Northwind pull request (regenerate the manifest first). Then the Function writes the PR link itself.
- Then 2552's records and Done check, by Thu 17 Dec.
