# Orchestrator Function: the Azure side (ADO 2552)

Record of the infra side session, 10 December 2026 (finished: deployed and proved), for `docs/plans/orchestrator-2552/infra-notes.md` (the parent copies it in and commits it; a hook stops side sessions writing in the parent's worktree). IDs (managed identity, app, credential and resource IDs) are in a comment on ADO 2552, not here. The code is in `GetAI-IP/factory-control` on getai.ghe.com, under `infra/`.

## Where

Subscription "GET AI - BP C - AI Managed Services Operations" (the Operations subscription), resource group `rg-getai-factory-aue`, Australia East. Kept at Boroon's word on 10 December 2026, when asked whether to choose another.

## What was there before

- The group held two resources: `kv-getai-factory-aue` and `stgetaifactoryaue`.
- The vault uses Azure RBAC (`enableRbacAuthorization: true`), public network access on, soft delete on, no purge protection. Its only secret was the certificate-backed `factory-test-nwt`, which `secret list` hides (it is managed). The Test identity's grant is Key Vault Secrets User on that one secret, so the orchestrator's grant follows the same pattern.
- The subscription holds one unrelated workload in another group (a managed identity and a Log Analytics workspace); not touched.
- `getai-factory-orchestrator`: no owners, no secrets, no certificates, no federated credentials. Boroon's Cloud Application Administrator role lets him manage its credentials.

## Step 1: providers (done)

Microsoft.ManagedIdentity and Microsoft.OperationalInsights were already Registered. Registered by code, then read back as Registered:

```bash
az provider register -n Microsoft.Web --wait
az provider register -n Microsoft.Insights --wait
```

## Checks before writing the Bicep

- Flex Consumption is offered in Australia East (`az functionapp list-flexconsumption-locations`), with Python 3.10 to 3.15; 3.12's end of life there is 31 October 2028. Instance sizes 512, 2048 and 4096 MB; the lowest maximum instance count is 1.
- Every name is free: `func-getai-factory-orchestrator-aue` (`checknameavailability`), `stgetaifactoryorchaue` (21 characters, `az storage account check-name`), and no identity, workspace, Application Insights, plan or site of those names in the subscription.
- Microsoft Learn, read for the design: Flex Consumption with a user-assigned identity for host storage and the deployment container, shared keys off; Key Vault references with `keyVaultReferenceIdentity`; the host's least privilege for `AzureWebJobsStorage` is Storage Blob Data Owner, plus Storage Table Data Contributor for its diagnostic events (no queue role is needed with HTTP triggers only); Monitoring Metrics Publisher for Entra ingestion to Application Insights; the Flex deprecations (no `FUNCTIONS_WORKER_RUNTIME`, `WEBSITE_RUN_FROM_PACKAGE` and the like). Microsoft's quickstart `function-app-flex-managed-identities` was the starting shape.

## Step 4: the webhook secret (done)

`orchestrator-github-webhook-secret` in `kv-getai-factory-aue`: 32 random bytes as 64 lowercase hex characters, no newline, generated and written in one pipe, never printed or saved:

```bash
openssl rand -hex 32 | tr -d '\n' | az keyvault secret set --vault-name kv-getai-factory-aue --name orchestrator-github-webhook-secret --file /dev/stdin --encoding utf-8 --content-type 'text/plain; hex, 32 random bytes' --query '{name:name, enabled:attributes.enabled, contentType:contentType}' -o json
```

Read back by length and form only, in one command, never echoed: length 64, hex only. The name was not in use or soft-deleted first. The code uses the string as GitHub does, `secret.encode("utf-8")`, so the value must be exactly GitHub's string.

## Step 2: the Bicep (`infra/main.bicep`)

| Resource | Name | Settings |
|---|---|---|
| User-assigned managed identity | `id-getai-factory-orchestrator-aue` | The app's only identity |
| Flex Consumption plan | `asp-getai-factory-orchestrator-aue` | FC1, Linux |
| Function app | `func-getai-factory-orchestrator-aue` | Python 3.12; 512 MB instances, at most 10, none always ready; HTTPS only, TLS 1.2; SCM and FTP basic-auth publishing off; `keyVaultReferenceIdentity` the identity |
| Storage account | `stgetaifactoryorchaue` | Standard LRS, shared keys off, no public blobs, TLS 1.2, OAuth by default; container `app-package` for the deployment package, reached by the identity |
| Log Analytics | `log-getai-factory-aue` | PerGB2018, 30 days, a daily cap of 0.1 GB |
| Application Insights | `appi-getai-factory-orchestrator-aue` | Workspace-based, local auth off |

Grants to the identity: Storage Blob Data Owner and Storage Table Data Contributor on its storage account; Monitoring Metrics Publisher on Application Insights; Key Vault Secrets User on the one secret.

App settings: `ADO_ORG_URL=https://dev.azure.com/getai`, `AZURE_TENANT_ID`, `ORCHESTRATOR_CLIENT_ID` (looked up by `deploy.sh` from the app's name), `UAMI_CLIENT_ID`, `PROJECTS_FILE=projects.json`, `GITHUB_WEBHOOK_SECRET=@Microsoft.KeyVault(VaultName=kv-getai-factory-aue;SecretName=orchestrator-github-webhook-secret)`, and `AzureWebJobsStorage__accountName`, `__credential`, `__clientId`, `APPLICATIONINSIGHTS_CONNECTION_STRING` and `APPLICATIONINSIGHTS_AUTHENTICATION_STRING`.

Checks: `az bicep build` and `az bicep lint` clean (Bicep 0.46.1). `az deployment group what-if` against the group: creates only (the six resources, the container, the five role assignments, the app settings and the two basic-auth policies), and the existing vault and evidence storage shown as Ignore, so unchanged.

## Step 5: `deploy.sh` and `federated_credential.sh`

`infra/deploy.sh`, no arguments:
1. Refuses unless the `factory-control` clone is clean (tracked and untracked) and `HEAD` equals `origin/main`.
2. Clones `GetAI-IP/factory-gates` fresh, `--depth 1 --branch release`, into a temporary folder; `tools/build_projects.py --gates <clone> --out projects.json` (the code session's tool refuses unless the clone's `HEAD` is its `origin/release`, and reads the commit itself, not the working tree). A shallow clone passes that check: tried on 10 December 2026, `HEAD` and `origin/release` equal.
3. Packs `function_app.py`, `host.json`, `requirements.txt` and `orchestrator/` from `git archive HEAD`, with `projects.json` beside them.
4. Checks the secret exists by `secret list`, which never returns values. Looks up the orchestrator's client ID by name (exactly one app).
5. `az deployment group create` (incremental, deployment named after the commit), then `az functionapp deployment source config-zip --build-remote true`.
6. Reads back the `GITHUB_WEBHOOK_SECRET` reference's status until `Resolved` (the API returns status, never the value), the functions, and the webhook URL.
It never reads or prints the secret, and has no `set -x`.

`infra/federated_credential.sh`: run once after the first deploy, when the identity exists. Adds `func-orchestrator-uami` to `getai-factory-orchestrator` by `az rest` to Graph: issuer `https://login.microsoftonline.com/<tenant>/v2.0`, subject the identity's principal (object) ID, audience `api://AzureADTokenExchange`. Idempotent: nothing when it matches, and refuses (changing nothing) when a credential of that name differs. A separate script rather than part of `deploy.sh`, so a deploy needs only Azure rights, not Entra ones; and it runs after the deploy, because its subject is the identity's principal ID (the brief's step 3 came before the deploy).

Branch `claude/2552-infra` in `GetAI-IP/factory-control`, one commit, `infra/` only (`README.md`, `deploy.sh`, `federated_credential.sh`, `main.bicep`): `factory-control` PR 2, opened after the code session's PR 1 so that one kept number 1. Before the merges it was checked against PR 1's branch: `orchestrator/settings.py` reads exactly the six names `main.bicep` sets; a relative `PROJECTS_FILE` is read from the folder of `function_app.py`, where `deploy.sh` puts `projects.json`; `function_app.py` imports only `azure.functions` and the `orchestrator` package, which imports only the standard library and `azure.identity`, both in `requirements.txt`. Boroon merged both on 10 December 2026: PR 1 at 04:45:20Z (merge `15f1f78`), PR 2 at 04:48:19Z (merge `a7f6783`).

## Step 6: deploy, the federated credential, and the proofs (done, 10 December 2026)

**Deploy.** `infra/deploy.sh` from a clone of `factory-control` that was clean and at `origin/main` (`a7f6783`), with `projects.json` built from `factory-gates` release `747cb42` (1 project, 1 repo); 16 files in the package.
- First run: the Bicep deployed (`Succeeded`), then the code upload failed with HTTP 400 from the deployment endpoint, wrapping a 403 from the Function's storage ("not authorized to perform this operation using this permission"). The identity's Storage Blob Data Owner grant had been made about a minute before, at 04:49:42Z; data-plane roles can take minutes to apply.
- Second run, five minutes later, the same script unchanged: the Bicep again `Succeeded` with nothing to change, and the zip deploy returned 202, synced triggers and passed its health check. Read back: the `GITHUB_WEBHOOK_SECRET` reference `Resolved`; one function, `github`; the webhook URL, the Function App's `/api/github` endpoint (its address is on the Function App in Azure, not here).

**Federated credential.** `infra/federated_credential.sh`, after the first deploy: "func-orchestrator-uami: created and read back". Read back from Graph: one federated credential on `getai-factory-orchestrator`, issuer `https://login.microsoftonline.com/<tenant>/v2.0`, audience `api://AzureADTokenExchange`, subject equal to the identity's principal ID; still no secrets and no certificates on the app. A second run: "already in place, unchanged".

**Proofs**, at 05:00Z, `POST /api/github` with `X-GitHub-Event: ping` and a GitHub-shaped ping body. The secret was read into a variable in the same command and passed to the signer through its environment only, never echoed, saved or put on a command line.

| Delivery | Result | Response body |
|---|---|---|
| Signed with the secret | HTTP 200 | `pong: signed in to Azure DevOps as getai-factory-orchestrator` |
| No signature | HTTP 401 | `bad signature` |
| Signed with a wrong key | HTTP 401 | `bad signature` |

**Application Insights** (queried in the workspace by the Log Analytics API, about 4 minutes after):
- `AppRequests`: `github` 200 (3.2 s, a cold start and the ADO sign-in), 401 (86 ms), 401 (148 ms).
- `AppTraces`, on the same operation IDs: "ping <delivery>: signed in to Azure DevOps as getai-factory-orchestrator" (Information), and twice "refused a delivery with a missing or bad signature (delivery <id>)" (Warning), each naming its delivery ID.

So the Function signs in to ADO as `getai-factory-orchestrator` with no secret or certificate (managed identity, then the federated credential), and ADO's display name for it is `getai-factory-orchestrator`. No webhook was added to any repo (slice 3).

**IDs** are in ADO 2552's comment 11905239 (10 December 2026, 05:05Z): the identity (resource, principal and client IDs), the plan, app, storage, workspace (and its customer ID) and Application Insights (and its App ID), the orchestrator app's client and object IDs, the federated credential's ID, the four role assignments, the secret's ID (no value) and the ARM deployment.

## Cost notes

- Flex Consumption on demand bills only while a function runs, after a monthly free grant. Even with no grant, a delivery on a 512 MB instance bills at least 0.5 GB-s (the minimum billed time is 1 second), so 1,000 deliveries a month is about 500 GB-s, about USD 0.01 at Microsoft's example rate of USD 0.000026 per GB-s, plus USD 0.40 per million executions. No always-ready instances (billed even when idle).
- Storage: one small LRS account holding the deployment package. Cents.
- Logs: the workspace's daily cap of 0.1 GB bounds ingestion at about 3 GB a month.

## Findings

1. Two of the four providers were already registered.
2. The vault's certificate secret is hidden from `az keyvault secret list` unless `--include-managed`.
3. A storage account name in the pattern fits: `stgetaifactoryorchaue`, 21 characters.
4. Python 3.10's support on Flex ended 31 October 2026; 3.12 runs to 31 October 2028. The code pins `azure-functions` 1.x, as 2.x needs Python 3.13 (code session).
5. A hook stops a side session writing in the parent's worktree, so this record is in the shared notes folder.
6. The first deploy of a new identity can fail at the code upload with a 403, because the storage role was made a minute earlier; rerunning `deploy.sh` a few minutes later passes. Later deploys are not affected.
7. Application Insights marks the 401 requests `Success = True` (only 5xx counts as failed), so an alert on refused deliveries must filter on `ResultCode == "401"`, not on `Success`.
8. A cold start with the ADO sign-in took 3.2 s, well inside GitHub's 10-second delivery timeout; a refusal took under 0.2 s.
9. In zsh, `$R:file` reads `:f` as a modifier; write `${R}:file` in `git show` commands.

## Session 71.4: a retry for the first-deploy 403 (10 December 2026)

For finding 6. Pull request: `GetAI-IP/factory-control` PR 4, https://getai.ghe.com/GetAI-IP/factory-control/pull/4, branch `claude/2552-deploy-retry` (one commit), open into `main` for Boroon to merge, `self-test` green. It touches only `infra/deploy.sh` and `infra/README.md`.

- **The change.** A new function, `deploy_zip`, runs the same `config-zip` command, shows az's output as it comes (through `tee`) and keeps it in a log in the script's temporary folder (deleted on exit). If the upload fails and the log has both `BlobUploadFailedException` and `403`, it prints one line per retry ("code upload: try N of 7 got a 403 from the Function's storage (its storage role is still applying); trying again in 60 s") and tries again: up to 6 more tries, 60 seconds apart, so about 6 minutes. Any other failure stops at once, after az's output, as "not retried, as it is not the first-deploy 403". When the tries run out it stops with the cause (the Storage Blob Data Owner role still applying) and "Rerun infra/deploy.sh in a few minutes." `DEPLOY_ZIP_RETRY_WAIT` (default 60, whole numbers only) shortens the wait for the test. Everything else in the script is unchanged; no secret read, no `set -x`, no bash 4 features. The README says the code step retries the first-deploy 403, and why.
- **The test**, offline with no Azure calls, under macOS's `/bin/bash` 3.2.57: `bash -n` clean; a harness took `die` and `deploy_zip` from the committed script by `sed`, put a stub `az` first on `PATH` (printing the real first-deploy error text and counting calls) and set the wait to 0. Retry then pass: exit 0 after 3 calls. Give up at the limit: exit 1 after 7 calls, with the rerun message. Another error: exit 1 after 1 call, no retry. The stub and harness are not committed (`tests/` holds only Python tests).
- **Merged and redeployed.** Boroon merged PR 4 at 05:13:21Z (merge `6c17688`), then said to redeploy. `main` then also held PR 3 (the code session's review fixes, merge `0a7e6c9`), so this deploy shipped that code too; `main.bicep` unchanged since the first deploy. `infra/deploy.sh` from a fresh clone, clean and at `origin/main` `6c17688`, with `projects.json` from `factory-gates` release `747cb42` (1 project, 1 repo), 16 files: the Bicep `Succeeded`; the zip deploy returned 202 on the first try (no retry, as the role applied long ago), synced triggers and passed its health check; read back, the `GITHUB_WEBHOOK_SECRET` reference `Resolved`, one function, `github`. Exit 0. Then an unsigned ping to `/api/github`: HTTP 401, `bad signature`, in 0.28 s. No signed ping this time (that needs the secret read).

## Redeploy of PR 3's code, and the proofs again (10 December 2026)

The parent asked the infra session for the same thing at the same moment, after PR 3 (merge `0a7e6c9`) and PR 4 (merge `6c17688`) were merged.
- **Two runs of `deploy.sh` overlapped.** 71.4's started its Bicep step at 05:15:27Z under the deployment name `orchestrator-6c17688d20e7`. The infra session's run reached the same step 12 s later and was refused with `DeploymentActive`, as ARM allows one active deployment per name. It changed nothing.
- **What was checked.** The activity log showed both as the Azure CLI on this laptop. The infra session waited for the active deployment to finish (`Succeeded`, 32 s) and found 71.4's transcript. It then ran `deploy.sh` once more from its own clone, clean and at `origin/main` `6c17688`.
- **The result.** The Bicep step `Succeeded`, and the zip deploy returned 202 on the first try (no retry needed). The `GITHUB_WEBHOOK_SECRET` reference read back `Resolved`, with one function, `github`. Both runs shipped the same commit, so the end state is the same.
- **Proofs**, at 05:22Z, with the same script as in step 6 (the secret read into a variable and passed to the signer by environment only):

| Delivery | Result | Response body |
|---|---|---|
| Signed with the secret | HTTP 200 | `pong: signed in to Azure DevOps as getai-factory-orchestrator` |
| No signature | HTTP 401 | `bad signature` |
| Signed with a wrong key | HTTP 401 | `bad signature` |

- **Application Insights.** `AppRequests` shows `github` 200 (2.5 s), 401 (72 ms) and 401 (136 ms). `AppTraces`, on the same operation IDs, shows "ping <delivery>: signed in to Azure DevOps as getai-factory-orchestrator", then "refused a delivery with a missing or bad signature (delivery <id>)" twice. So PR 3's code signs in to ADO and refuses bad signatures, as PR 1's did.

Finding 10: `deploy.sh` names its ARM deployment after the commit. Two runs of the same commit at once collide, and the second stops at the Bicep step with `DeploymentActive`, before any change. A rerun once the first finishes passes. This is harmless, but only one session or person should deploy at a time.

## Open items

- ~~`deploy.sh` has no retry for finding 6.~~ Retry in PR 4 (Session 71.4), merged and deployed on 10 December 2026.
- Not done, as out of scope: inbound access restrictions to GitHub's webhook IP ranges for getai.ghe.com (the endpoint is public, with the HMAC check as its only gate); diagnostic settings on the vault; an alert on refused or failed deliveries.
