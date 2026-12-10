# Orchestrator Function: the Azure side (ADO 2552)

Record of the infra side session, 10 December 2026, for `docs/plans/orchestrator-2552/infra-notes.md` (the parent copies it in and commits it; a hook stops side sessions writing in the parent's worktree). IDs (managed identity, app, credential and resource IDs) are in a comment on ADO 2552, not here. The code is in `GetAI-IP/factory-control` on getai.ghe.com, under `infra/`.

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

Branch `claude/2552-infra` in `GetAI-IP/factory-control`, one commit, `infra/` only (`README.md`, `deploy.sh`, `federated_credential.sh`, `main.bicep`).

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

## Open items

- The pull request waits on the code session's PR 1, so that one keeps number 1.
- After both merges: deploy, the federated credential, then the proofs (a signed `ping` gives HTTP 200 and logs the orchestrator's display name; unsigned and wrongly signed give HTTP 401; Application Insights shows both).
- Not done, as out of scope: inbound access restrictions to GitHub's webhook IP ranges for getai.ghe.com (the endpoint is public, with the HMAC check as its only gate); diagnostic settings on the vault.
