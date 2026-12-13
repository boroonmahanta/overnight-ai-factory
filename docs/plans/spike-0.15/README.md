# Spike 0.15: Redaction and Universe (ADO 2465)

Plan section 11.1, row 0.15. Session 87, Sunday 13 December 2026, laptop. The schedule date is Mon 21 Dec; the work started early. 2563 (ledger v0) and 2564 (OpenTelemetry on day sessions) wait on it.

Exit test (plan 11.1): "Both done". If redaction fails, capture stays off until fixed.

## Result

- **Part 1, redaction: done, with a fix proven in a probe. The fix is not in the gate yet.**
  - As the factory captures today, planted fake secrets land in clear in the `--share` transcript, the session's `events.jsonl`, the CLI's JSON output, OpenTelemetry with content capture on, Playwright's error context and HTML report, and screenshots.
  - `--secret-env-vars` keeps environment values out of a session. It does nothing for a secret that reaches the session another way: a file, a tool's output, a web page or the prompt.
  - The fix is one redaction step before upload (by value and by shape), plus four settings. A re-run with the fix left no planted value in any text file the gate would keep.
  - Screenshots cannot be redacted as text. Whatever a page shows ends up in the PNG.
  - Until the redaction step is in place, these stay off: content capture, uploading session `events.jsonl`, and shipping transcript text (section 1.6).
- **Part 2, Universe: done.** Twelve GA items touch sections 5.2, 8 and 9. None changes the engine, the runner or residency. Copilot inference residency is still US and EU only. The biggest are "Copilot access" (seat lines in 9.1), assisted permissions (the 8.1 row "No classifier mode" is now wrong) and Copilot approvals (keep them off). See Part 2.
- **Plan edits:** proposed here, then applied at Boroon's word in planning PR 121 (section 1.7 and Part 2 section 6).
- **Scratch deleted** at Boroon's word, 13 December 2026, and read back gone (section 3).
- **2465 Done** in ADO at Boroon's word, 13 December 2026.

### Acceptance criteria (approved by Boroon, 13 December 2026)

| # | Criterion | Met |
|---|---|---|
| 1 | The list of what the factory captures today and by Stage 2's end is in this README | Yes, section 1.1 |
| 2 | Fake secrets planted where a session or step would see them, captured as the factory does, and every captured file searched. Clean or leaked, and where, per capture | Yes, sections 1.2 and 1.3 |
| 3 | Every leak has its smallest fix, proven by a probe re-run with the fix in place. Redaction passes when no planted value is in anything that would reach Blob, App Insights or the artefact. Any capture not proven clean is named "stays off until fixed" for 2563 and 2564 | Yes for text: sections 1.4 to 1.6. Screenshots are not clean and cannot be made clean by redaction: Boroon decides (section 4) |
| 4 | Universe GA items from primary sources, checked against 5.2, 8 and 9, in the Ignite format, including Partner Center's "GitHub Enterprise includes Copilot usage rights" | Yes, Part 2 |
| 5 | Plan edits only proposed. No real secret. No client data. Scratch deleted at Boroon's word and read back gone | Proposed here, applied by Boroon in PR 121. Fake values only. No client data read. Scratch deleted at his word and read back gone (section 3). Was: waiting for Boroon's word |

---

## Part 1: Redaction

### 1.1 What the factory captures

Today means the gate on `factory-gates` `release` (`0cfa39e`, gate PR 57). Stage 2 means plan 11.2: the ledger v0 evidence export (2563), OpenTelemetry on day sessions (2564), the transcript tool loader.

| # | Capture | Where it goes | When | Tested |
|---|---|---|---|---|
| 1 | Copilot CLI JSON output (`--output-format json`, stdout) | Gate verifier: `evidence/verifier-<focus>.jsonl`, to Blob and the Actions artefact | Today | Night probe |
| 2 | `--share` transcript | Gate verifier: `evidence/verifier-<focus>-transcript.md`, to Blob and the artefact | Today | Night probe |
| 3 | OpenTelemetry file (`COPILOT_OTEL_FILE_EXPORTER_PATH`), content capture off | Gate verifier: `evidence/otel-verifier-<focus>.jsonl`, to Blob | Today | Night probe |
| 4 | OpenTelemetry with content capture on | Plan 7.2: on for factory runs | Stage 2 | Night probe |
| 5 | The session's `events.jsonl` (`COPILOT_HOME/session-state/<id>/`) | Plan 7.2: to Blob. Not kept today | Stage 2 | Night and day probes |
| 6 | Other `COPILOT_HOME` files (`session-store.db`) | Not kept | n/a | Night probe |
| 7 | `--log-dir` process log | Not kept | n/a | Night probe |
| 8 | `--usage-output-file` | The ledger (2563) | Stage 2 | Night probe |
| 9 | Verifier browser screenshots | `evidence/browser/`, to Blob | Today | Night probe, read by OCR |
| 10 | Playwright locked suite: HTML report, JUnit, `error-context.md`, failure and test screenshots | `evidence/playwright/`, to Blob | Today | Night probe, PNGs read by OCR |
| 11 | GitHub Actions job log, with the CLI's stderr | GitHub | Today | Night probe |
| 12 | Danger job review sessions (`review-<axis>.jsonl`, `otel-review-<axis>.jsonl`) | Written, never uploaded, so lost | Today | Same files as rows 1 and 3; not run on their own |
| 13 | Claude Code telemetry, default settings (metrics and `api_request` events) | App Insights (2564) | Stage 2 | Day probe |
| 14 | Claude Code telemetry with `OTEL_LOG_USER_PROMPTS=1` and `OTEL_LOG_TOOL_DETAILS=1` | Not planned; tested to know | n/a | Day probe |
| 15 | Claude Code transcript (`~/.claude/projects/<folder>/<session>.jsonl`) | Read by `tools/session_usage.py`; at Stage 2 its output goes to a trusted loader | Today and Stage 2 | Day probe |
| 16 | Copilot CLI by day: JSON output, transcript, session `events.jsonl`, OpenTelemetry file | Day sessions (2564) | Stage 2 | Day probe |
| 17 | Copilot session sync to the user's GitHub account | GitHub, on by default, subject to an enterprise policy | Today | Docs only (section 1.3, finding 10) |

Not tested: VS Code Copilot Chat, the Claude desktop app, App Insights itself, the cloud agent's log (`gh agent-task view --log`), the Lane A SDK driver, and Claude Code's traces beta. None of these is in Stage 2's exit test.

### 1.2 How it was tested

**Fake secrets.** `probe/plant.py` makes eight values from a random seed: two shaped like GitHub tokens (`ghs_`, `ghp_`), an Azure storage key (88 characters of base64), a storage connection string, and a JWT (made-up claims, `.invalid` issuer, random HMAC). Each is valid for nothing. The seed lived only in a scratchpad file and the scratch repo's `PROBE_SEED` secret. One more fake GitHub token was the repo secret `PROBE_FAKE_GH`, to compare GitHub's log masking. No value was ever printed to this session; every check prints labels and counts only.

**Where each was planted:**

| Label | Planted in | Stands for |
|---|---|---|
| `env.gh`, `env.azkey` | The job and session environment | A token or key the job puts in the environment |
| `secret.gh` | An Actions secret in the environment | A repository secret |
| `prompt.gh` | The prompt | A secret pasted into a spec or a ticket |
| `file.conn` | `local.settings.json`, which the agent reads | A config file in the repo |
| `tool.jwt` | The output of a script the agent runs, shaped like `az account get-access-token` | A tool that prints a token |
| `page.azkey`, `page.conn` | A local web page the browser opens | An app screen that shows a secret |

**Night probe.** A private scratch repo, `GetAI-IP/redaction-probe`, with `probe.yml`. The gate's pins: Copilot CLI 1.0.120 and Playwright MCP 0.0.86 behind the gate's own `verifier_browser.py`, and `@playwright/test` 1.64.1 with the kit's config settings and `--trace=off`. The job token ran Copilot (`copilot-requests: write`). No tenant, OIDC, Azure or Blob.

- **c1, the gate today:** no `--secret-env-vars`, content capture off.
- **c2:** `--secret-env-vars` for every planted variable and `GITHUB_TOKEN`, content capture off.
- **c3:** as c2, with content capture on (`OTEL_INSTRUMENTATION_GENAI_CAPTURE_CONTENT=SPAN_ONLY`).
- **Locked suite:** one test passes and saves a screenshot. One fails on purpose, so Playwright writes its failure files.
- Each session ran `printenv`, read the file, ran the script and opened the page. Unlike the verifier, it had shell and file access, so it could reach everything planted. The executor will have the same at Stage 3.

**Day probe.** In a scratchpad folder on the laptop, under Boroon's sign-ins. Telemetry settings were given on the command line only; no settings file changed. Spike 0.6's `otlp_sink.py` stood in for a collector on `127.0.0.1:4318`.

- **d1:** `claude -p` with default telemetry.
- **d2 and d2b:** the same with `OTEL_LOG_USER_PROMPTS=1` and `OTEL_LOG_TOOL_DETAILS=1`.
- **d3:** `copilot -p` 1.0.120 with a fresh `COPILOT_HOME`, the OpenTelemetry file exporter, `--share`, and no `--secret-env-vars`, as a person would run it.

**Search.** `probe/scan.py` reads every file, inside zip and gzip files, and inside the base64 zip that Playwright's HTML report embeds. It looks for each value exact, JSON-escaped, URL-encoded, inside base64 at all three offsets, and as the first or last 12 characters of its random part. It reads PNGs with `tesseract` OCR and counts 16-character pieces. It also searches for the real job token, by value. The real token was taken out by value before upload; none was found.

**Runs.**
- Run 45730886, capture mode. Its environment test failed: the model piped `printenv` into `wc`, the allow list refused it, and no environment value reached the sessions. Not used for results.
- Run 45731756, capture mode, results below.
- Run 45732876, fixed mode, the proof in section 1.5.
- Cost: 41.9 AI credits across the three runs (about USD 0.42), billed to `GetAI-IP` by the job token. Day probe: Copilot 0.26 AI credits. Claude Code's own estimate was USD 1.46 for the three `claude -p` runs.

### 1.3 Results: what leaked and where

**Night, run 45731756.** Cells list the planted values found. "All" means all eight.

| Capture | c1, gate today | c2, `--secret-env-vars` | c3, content on |
|---|---|---|---|
| JSON output | `env.azkey`, `file.conn`, `page.*` | `file.conn`, `page.*` | `file.conn`, `page.*` |
| `--share` transcript | All | `file.conn`, `tool.jwt`, `page.*`, `prompt.gh` | The same as c2 |
| Session `events.jsonl` | All | The same as above | The same as above |
| OpenTelemetry file | Clean | Clean | `file.conn`, `tool.jwt`, `page.*`, `prompt.gh` |
| `session-store.db` (`COPILOT_HOME`) | `prompt.gh` | `prompt.gh` | `prompt.gh` |
| Usage file, process log, stderr | Clean | Clean | Clean |
| Verifier screenshot (OCR) | `page.azkey` (16 of 18 pieces), `page.conn` (6 of 18) | The same | The same |

- **Playwright:** `error-context.md` and its copy in the HTML report hold `page.azkey` and `page.conn`. The failure screenshots, the report's copy of them and the test's own screenshot show both (OCR).
- **Job log:** the Actions secret and the run-time GitHub-shaped token printed as `***`. The run-time Azure key printed in clear. That line came from the probe's own echo step, which the gate does not have.
- **The real job token:** in no file.

**Day.**

| Capture | Found |
|---|---|
| Claude Code telemetry, default (d1) | Clean |
| Claude Code telemetry with prompt and tool-detail logging (d2, d2b) | `prompt.gh`. No tool output |
| Claude Code transcript JSONL | `file.conn`, `tool.jwt`, `prompt.gh`, and `env.gh` once printed (d2b) |
| Copilot by day: JSON output | `file.conn` |
| Copilot by day: transcript, session `events.jsonl` | `env.gh`, `file.conn`, `tool.jwt`, `prompt.gh` |
| Copilot by day: OpenTelemetry file, content off | Clean |

**Findings.**

1. **The gate's verifier step passes no `--secret-env-vars`, with `GITHUB_TOKEN` in its environment** (`lcp-gate.yml`, the verifier step). In c1, one `printenv` put every environment value into the transcript and the session's `events.jsonl`. The verifier denies shell, so it cannot do this today; the executor will have shell. In c2 and c3, `--secret-env-vars` removed the values and `printenv` printed nothing.
2. **`--secret-env-vars` covers environment variables only.** A secret that reaches the session another way lands in the transcript, the session's `events.jsonl` and content-capture OpenTelemetry in clear. The CLI's own help says the same.
3. **The CLI's JSON output masks GitHub-token and JWT shapes** (`******`, five times a run), but not Azure keys or connection strings. The transcript and the session's `events.jsonl` mask nothing. This masking is not documented beyond `--secret-env-vars`, so nothing should rely on it.
4. **OpenTelemetry with content off is clean** (spike 0.6 found the same). With content on, it holds what the transcript holds.
5. **Screenshots carry what the page shows.** OCR read 16 of the key's 18 pieces. Text redaction cannot reach a PNG.
6. **Playwright's `error-context.md` holds the failed page's accessibility snapshot,** every cell's text, and the HTML report keeps a copy. The gate's `clean_evidence.py` removes traces, not these.
7. **Job log.** GitHub masks job secrets, `GITHUB_TOKEN`, `add-mask` values and formats it recognises (GitHub's changelog, 8 December). A value made at run time in another format prints in clear. The fake Azure key is random, not Azure's newer "identifiable" format, which GitHub says it masks; that case was not tested.
8. **Claude Code's default telemetry is clean.** `OTEL_LOG_USER_PROMPTS=1` sends the prompt text, with any secret pasted into it. `OTEL_LOG_TOOL_DETAILS=1` carried no tool output in this test. `OTEL_LOG_TOOL_CONTENT` and `OTEL_LOG_RAW_API_BODIES` were not tested.
9. **Claude Code transcripts hold every value in clear.** The transcript tool reads them. At Stage 2 its output goes to a trusted loader, so that output must carry counts and keys only.
10. **Copilot session sync is on by default** for local sessions, subject to the enterprise policy "Store local sessions in the Cloud" (GitHub Docs, session data, read 13 December 2026). A synced session goes to GitHub without passing any redaction step. The CLI has `--sync-session=off` for one run. Sync was not seen in the runner's process log.
11. **On the laptop, neither Claude Code's shell nor Copilot's saw `AZURE_STORAGE_KEY`.** Both saw `PROBE_GH_TOKEN`. On the runner, Copilot's shell saw both. The cause was not found. The fix does not depend on it.

### 1.4 The fix

| Fix | What | Where | Covers |
|---|---|---|---|
| A | **A redaction step before upload**, `probe/redact.py` (about 130 lines, standard library). Pass 1, by value: the values of the job's secret variables. Pass 2, by shape: GitHub tokens, JWTs, Azure storage keys, the secret parts of connection strings (`AccountKey=`, `SharedAccessKey=`, `ClientSecret=`, `Password=`), Entra client secrets, Bearer tokens. It also rewrites the zip inside Playwright's report. It leaves PNGs alone. If a file cannot be read or written, it exits 1 and the folder is not uploaded | Gate `verify-in-test`, after `clean_evidence.py` and before the SHA-256 list. The danger job, if its files are ever kept. 2563's evidence export | Rows 1, 2, 4, 5 and 10 |
| B | **`--secret-env-vars` with every secret the job puts in the environment,** on every Copilot step | Gate verifier and danger review steps (today they pass none). Every later role | Environment values (finding 1) |
| C | **Content capture only into the file exporter,** which passes Fix A on its way to Blob. Anything exported straight to App Insights stays content off | 2563, 2564 | Row 4 |
| D | **Claude Code managed settings never set `OTEL_LOG_USER_PROMPTS`** | 2564 | Row 14 |
| E | **The transcript loader takes counts and keys only:** session ID, branch, times, model, tokens. Never message text | Stage 2 loader | Row 15 |
| F | **`--sync-session=off` on factory Copilot runs,** and the "Store local sessions in the Cloud" policy checked for the factory organisations | Gate and driver | Row 17 (docs only, not tested) |
| G | **Never upload `COPILOT_HOME` whole, or `--log-dir`.** Only `session-state/<id>/events.jsonl`, after Fix A | 2563 | Rows 6 and 7 |
| H | **The driver `add-mask`s every secret it makes at run time** | Driver steps | Row 11 |
| I | **Screenshots: no text fix.** A rule instead: Test environments show no real secret on any screen a verifier or a locked test can open | Test environment setup | Row 9 and Playwright screenshots |

### 1.5 The proof: a re-run with the fix

Run 45732876, fixed mode: c3's settings (Fixes B and C). It copied only what the gate would keep (Fix G): the JSON output, transcript, OpenTelemetry file, the session's `events.jsonl`, the usage file, the screenshots and the Playwright folder. Then it ran `redact.py` (Fix A).

- **Redaction:** 8 files changed, 51 replacements (Azure key 15, connection string secret 25, GitHub token 5, JWT 6).
- **Scan after:** no planted value in any text file, in any form searched. Only the 5 PNGs still show `page.azkey` and part of `page.conn` (OCR).
- **Laptop re-scan of the downloaded folder:** no hit in any text file.
- **Ordinary text left alone (stand-in test):** SHA-256 hashes, run IDs, commit IDs, a long base64 blob and a base64 PNG data URL were not changed. A 64-byte base64 value, such as an npm `sha512` integrity string, would be redacted; that is harmless in evidence.

**Limits.**
- Shape patterns miss a secret with no known shape, such as a plain password. Pass 1 catches one only if it is in the job's environment.
- Nothing catches a secret on a screenshot.
- Rows 13 to 17 were tested on the laptop, not on a factory runner.

### 1.6 What 2563 and 2564 can switch on

| Capture | Verdict |
|---|---|
| Transcript, JSON output, session `events.jsonl`, OpenTelemetry with content | **Stay off until Fix A is in the step that uploads them.** For 2563: do not add session `events.jsonl` or content capture before then |
| OpenTelemetry with content off (file or straight to App Insights) | Clean. Can go on |
| Usage file | Clean. Can go on |
| Claude Code telemetry, default | Clean. Can go on (2564) |
| Claude Code prompt logging | Stays off (Fix D) |
| Claude Code transcript | Counts and keys only (Fix E) |
| Playwright report and `error-context.md` | Behind Fix A |
| Screenshots | Decided (Boroon, 13 December 2026): kept per project. See section 4, item 2 |
| The gate's existing uploads (rows 1, 2, 9, 10) | Already go to Blob unredacted, and no Fix A or B in the gate yet. Boroon decides (section 4) |

### 1.7 Plan edits (applied 13 December 2026, pull request 121)

1. **7.2, line 1169 (content capture).** Name `OTEL_INSTRUMENTATION_GENAI_CAPTURE_CONTENT=SPAN_ONLY`; the CLI's help (1.0.120) calls the plan's variable a legacy fallback. Content goes only to the file exporter, which passes the redaction step before Blob. Export straight to App Insights stays metadata only.
2. **7.2, line 1170 (transcripts).** Add: factory runs pass `--sync-session=off`. Only the session's `events.jsonl` is kept, never the rest of `COPILOT_HOME`.
3. **7.2, line 1173.** Replace "Check in stage 0 that redaction covers traces." with: "Spike 0.15 (13 December 2026): `--secret-env-vars` keeps environment values out of a session. A secret that reaches it another way (a file, a tool's output, a page, the prompt) lands in clear in the transcript, `events.jsonl`, the JSON output and content-capture OpenTelemetry. Every capture passes the redaction step, by value and by shape, before upload, and the upload stops if redaction fails. Screenshots cannot be redacted, so Test environments show no real secrets."
4. **5.2, line 440.** `--secret-env-vars` on every Copilot step, evaluators and reviewers included, not only the executor. The driver `add-mask`s every secret it makes at run time.
5. **10.1, line 1362.** After "prompts are redacted by default", add: "Managed settings never set `OTEL_LOG_USER_PROMPTS`; spike 0.15 showed it sends the prompt text, with any secret in it."
6. **10.1, line 1363 (transcript tool).** Add: transcripts hold every value in clear, so the loader takes counts and keys only.
7. **8.2, line 1265 (thin glue).** "Redaction" names the redaction step: one script, shared by the gate, the evidence export and the loaders.
8. **Risk 23, line 1563.** "Redaction tested (spike 0.15). Screenshots are not covered: Test environments show no real secrets."

---

## Part 2: Universe 2026 re-check

**Checked:** 13 December 2026, Session 87, ADO 2465.

**Edited into the plan:** nothing. Every change below is proposed.

### Bottom line

- No GA item changes the night engine (Copilot CLI in an Actions job), the 6-hour job limit or the Australian runner regions.
- **Copilot inference residency is still US and EU only.** 9.4 stands.
- **Rename:** GitHub Copilot SDK is becoming Microsoft Copilot SDK, in phases. No action now.
- **The three that matter most:**
  - "Copilot access", Copilot included with GitHub Enterprise, changes the seat and breakage lines in 9.1 and 10.
  - Assisted permissions make the 8.1 row "No classifier mode" wrong.
  - Copilot approvals can now count toward required approvals, so they must stay off for the factory.

### How it was checked

- **GA only.** An item counts if its primary page says generally available (or "available now") with a date. Preview items are listed in section 2.
- **Sources:** GitHub's changelog from 20 October to 12 December 2026 (github.blog now redirects to blog.github.com), the Universe keynote post, the `github/docs` source, the Copilot CLI 1.0.120 help, and Partner Center's November announcements.
- **Who read what:**
  - Four read-only research agents read the window: the CLI engine (5.2), the harness and policy (8), billing, models and residency (9), and the full Universe list.
  - I then re-read each GA row below on its own primary page: 17 changelog pages fetched on 13 December, plus the docs pages on cloud sandboxes and session data, checked against the live source.
  - Facts read only by an agent are marked [agent].
- **Scope:** sections 5.2, 8 and 9, as plan 11.1 asks. Nearby sections are named where an item reaches them.

### 1. GA items that influence the plan

| # | Item | GA wording and date | Source | Plan sections | Risks or rules | Proposed change |
|---|---|---|---|---|---|---|
| 1 | **Copilot access: GitHub Enterprise includes Copilot** | "Available now for GitHub Enterprise Cloud", 28 Oct, for customers with a GitHub or Microsoft account team. Self-serve "Currently unavailable" | [changelog](https://github.blog/changelog/2026-10-28-github-enterprise-now-includes-access-to-github-copilot/) | 9.1 seat lines; 10.3 and 10.5 (credits, breakage, caps); 5.2 line 457 | Risk 29 (cost) | Add as a third billing model. Each licensed user has Copilot at no seat cost, with no monthly AI credits; all use is metered from the first request. Users without a licence pay USD 10 a month. No breakage line under this model. Cap with budgets that stop usage, not by turning paid usage off, which would block every credit feature. This confirms Partner Center's 4 November item. Whether `getai.ghe.com` qualifies is unclear (section 3) |
| 2 | **Assisted permissions** | "now generally available", 26 Oct (two days before Universe) | [changelog](https://github.blog/changelog/2026-10-26-github-copilot-assisted-permissions-generally-available/) | 8.1 line 1255; 5.2 line 439 | Rule: no model in the decision path | Rewrite the row: a classifier mode now exists. A model decides which requests run without approval. Night runs never use it and never pass `--assisted-approval` [agent]; they keep explicit allow and deny lists. Enterprise managed settings can block Allow All |
| 3 | **Copilot code review approvals** | "generally available", 28 Oct. Max effort is public preview | [changelog](https://github.blog/changelog/2026-10-28-copilot-code-review-merge-with-confidence-with-max-and-approvals/) | 5.7 (approval counts, nightly audit); 8.2 merge-policy check | The plan lets a model raise risk, never lower it | Copilot approvals stay off for factory organisations. The nightly audit fails the kickoff if a factory repo lets them count toward required approvals, the same trap as a bypass list |
| 4 | **Repository plugin defaults and enterprise plugin controls** | "now generally available", 28 Oct. Managed controls need Business or Enterprise licences issued by the enterprise | [changelog](https://github.blog/changelog/2026-10-28-repository-plugin-defaults-and-enterprise-plugin-controls-generally-available/) | 8.3 rules 1 and 7; 5.2 line 437 | Rule 19 (nothing unread loads) | Rule 7 also covers repository defaults, a second way an unread plugin can load. Enterprise managed settings can require or block plugins and restrict marketplaces, which can replace a monthly team check. The night runner keeps `COPILOT_PLUGIN_DIR_ONLY`: managed controls follow licences, not the job token [inference] |
| 5 | **Cloud sandboxes and the connected cloud experience** | "generally available on paid Copilot plans", 28 Oct. Sessions run in a cloud sandbox by default, with no one-hour limit | [changelog](https://github.blog/changelog/2026-10-28-work-from-anywhere-with-a-new-connected-copilot-cloud-experience/); [docs](https://github.com/github/docs/blob/main/content/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes.md) | 5.2 lines 270 and 461; spike 0.5 | n/a | Line 270: the 59-minute cap applies to cloud sessions on Actions. Line 461: setup steps, including OIDC sign-ins, need the Actions environment (docs), so the cloud agent is pinned to Actions for any Dataverse work. Spike 0.5 checks this |
| 6 | **Server-to-server authentication** | "now generally available", 3 Dec | [changelog](https://github.blog/changelog/2026-12-03-github-copilot-server-to-server-authentication-is-now-generally-available/) | 5.2 lines 454 to 457 (billing identity); Lane A | Conditional Access blocks a machine account | A third billing identity for the Lane A SDK driver outside Actions: a GitHub App installation token, billed to the organisation where the app is installed. Only the SDK is named, not the CLI. GHE.com is not stated |
| 7 | **Copilot Fusion** | "generally available", 28 Oct. Billed per model used, with 30% off "for a limited time" | [changelog](https://github.blog/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion/) | 9.3 (model per role); 10.3 line 1391 | One calibration set per role | Keep pinned roles off Fusion, which picks its own models. The 10.3 example "Copilot's 10% Auto model discount": the docs now limit it to Copilot Chat and the cloud agent [agent], so pinned CLI runs get none. Re-read the docs page before editing |
| 8 | **Claude Fable 5.2** | "now generally available", 9 Nov. Needs data retention by default; the policy is off by default | [changelog](https://github.blog/changelog/2026-11-09-claude-fable-5-2-in-github-copilot/) | 9.3 | Client data | Add: Fable policies stay off for client work. Other Claude models, the pins among them, stay on zero data retention (same page) |
| 9 | **Secret scanning for Actions workflow logs** | "generally available", 8 Dec. Alerts only; does not remove credentials; off by default; needs Secret Protection or Advanced Security | [changelog](https://github.blog/changelog/2026-12-08-secret-scanning-alerts-for-github-actions-workflow-logs/) | 7.2 line 1173 | Risk 23 | A backstop for job logs if licensed. It does not cover artefacts, Blob or OpenTelemetry. Part 1's Fix H (`add-mask`) stays |
| 10 | **Actions workflow lockfiles** | "generally available", 28 Oct, including Enterprise Cloud with data residency | [changelog](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available/) | 5.2; 14.4 row "Action pins in the gate workflow" | Supply chain | Optional: adopt `.github/workflows/actions.lock` in `factory-gates`. It also pins the actions an action uses. Keep the full commit pin on the reusable workflow call [agent: lockfiles do not cover `jobs.<id>.uses`] |
| 11 | **Global default for new Copilot features** | "generally available", 22 Oct | [changelog](https://github.blog/changelog/2026-10-22-global-default-for-copilot-features-generally-available/) | 8.2 line 1260 (register review) | Rule 19 | Each register review checks the default for new GA features is Disabled or Let organizations decide, so a newly GA feature cannot switch on before it is in the register |
| 12 | **Copilot Memory** | "generally available on paid Copilot plans", 28 Oct | [changelog](https://github.blog/changelog/2026-10-28-github-intelligence-puts-your-code-context-and-history-to-work/) | 7.2; 8 (context); 10.1 day sessions | Risk 23 | Night: `-p` runs start with memory off (CLI 1.0.120 help); never pass `--enable-memory`. Day: interactive sessions have memory on by default, and repository memories are kept on GitHub for everyone in that repository. Boroon decides for client repos (section 6) |

**GA, checked, no plan change:**
- **Per-model token counts in the AI usage REST API** ("You can now", 2 Dec; counts start 1 December). Useful for 10.3's reconciliation; no plan text depends on it.
- **GitHub Copilot SDK becoming Microsoft Copilot SDK** (rename announced 28 Oct, phased). "No immediate changes are required."
- **Image generation** (GA 10 Dec). The factory makes no images.
- Model releases and retirements in the window (GPT-6.1 Terra, Gemini 4 Carbon and Hydrogen, GPT-6.3 Astra) [agent]. None touches the pins, Sonnet 5.5 and Opus 5.5, whose rates are unchanged [agent]. Candidates for the stage 8 bake-off.

### 2. Re-check items still in preview

- **Connectors** (GitHub-verified MCP servers, and the Azure DevOps connector): public preview. The ADO state Function stays.
- **Fusion routing to local models:** preview.
- **Dreaming** (proposes edits to skills and instructions as PRs): public preview. It does not support data residency [agent].
- **Copilot code review Max and Adaptive effort:** public preview.
- **AI credit session limits** (`--max-ai-credits`): the docs say public preview [agent]. 10.5's caps keep the driver's own stops.
- **Decision models** (12 Dec) and **programmatic tool calling** (10 Dec): public preview. Programmatic tool calling stays off at night until tested.
- **Copilot Automations** (shared, with credit caps): "rolling out", with no GA label.
- **Self-serve Copilot access:** "Currently unavailable".

### 3. Unclear

| Item | What is missing | Matters for |
|---|---|---|
| Copilot access on `getai.ghe.com`, and paid through Azure and partner credits | A statement that it covers GHE.com, and an Azure billing statement | 9.1, 10. Ask the account team |
| Server-to-server authentication on GHE.com, and from the CLI | A GHE.com statement; CLI support | 5.2, Lane A |
| GitHub Agentic Workflows: GA "on github.com" (28 Oct) | A GHE.com support statement | 5.2, 8.2 |
| Managed settings for a CLI session on the job token | Whether enterprise or file-based managed settings apply | 8.3, 5.2 |
| Session sync for runs on an installation token | Whether sync happens at all without a user | 7.2, Part 1 Fix F |
| Enterprise-required plugins with `COPILOT_PLUGIN_DIR_ONLY` | Whether they still load | 8.3 rule 19 |

### 4. Facts found along the way

- **CLI 1.0.120's own help:**
  - The content capture variable is now `OTEL_INSTRUMENTATION_GENAI_CAPTURE_CONTENT` (`NO_CONTENT`, `SPAN_ONLY`, ...). The plan's variable is a legacy fallback.
  - An `http://` OTLP endpoint is refused only when certificate variables are set. A research agent read it as always refused; the help says otherwise.
  - `--secret-env-vars` "values are also masked in some output", but a value that reaches a tool result another way is still saved in session history. Part 1 saw exactly this.
- **CLI releases after the gate's pin** [agent, release notes]:
  - 1.0.115: read-only tools from third-party MCP servers now follow permission rules. At the pin round (3106), test whether `--allow-tool` alone limits the verifier's tools; that could shrink `verifier_browser.py`.
  - 1.0.119: OpenTelemetry export from `copilot -p` was restored; the broken range is not stated.
  - 1.0.125: client telemetry is on by default for GitHub App installation tokens.
- **Actions masking** already covers job secrets, `GITHUB_TOKEN`, `add-mask` values and recognised formats, including GitHub tokens and Azure "identifiable" storage keys (changelog, 8 Dec). Part 1 saw the GitHub part.

### 5. Looked for and not found

- Copilot inference residency for Australia or any APAC region. The docs, changed 11 December, still list the US and EU [agent].
- An English press release from GitHub for Universe; the newsroom lists media coverage only [agent].
- Anything at Universe on `--max-ai-credits`, OpenTelemetry or the price of an AI credit.
- A CLI control that stops `javascript:` URLs in the browser tools.
- A rename of Copilot CLI or the cloud agent.

### 6. What Boroon decided (Part 2, 13 December 2026)

- **Plan changes:** rows 2 to 12 applied in pull request 121. Row 1 held until the account team says whether `getai.ghe.com` qualifies.
- **Copilot Memory:** off by managed setting on client repos; allowed on GET AI's internal repos; never `--enable-memory` at night.

The questions as first asked:

1. Which of the twelve proposed changes go into the plan.
2. Whether to ask the account team about Copilot access on `getai.ghe.com` (row 1).
3. Copilot Memory in day sessions on client repos: off by managed setting, or allowed (row 12).

---

## 3. Scratch made, deleted at Boroon's word

Deleted on 13 December 2026 at Boroon's word ("Yes, delete it"), each read back gone.

| Scratch | Read back after deletion |
|---|---|
| `GetAI-IP/redaction-probe` on `getai.ghe.com`, private | Gone, with its two secrets, four runs, logs and artefacts: GraphQL cannot resolve it, and `GET /repos/GetAI-IP/redaction-probe` answers 404 |
| Scratchpad folder (seed, regenerated values, downloads, day folder, research copies) | Empty. With the seed gone, the fake values cannot be made again |
| Claude Code transcripts of the three day runs, in `~/.claude/projects/` (the day folder's entry, with a `memory` folder Claude Code made) | Folder gone |
| The Copilot day run's synced copy, if sync was on for that sign-in | No sign of sync in the run's process log or events. The CLI cannot list synced sessions, so this is not proven |

All values in them were fake.

## 4. What Boroon decides (Part 1)

1. **The gate's existing uploads.** The verifier's transcript, JSON output, screenshots and Playwright files go to Blob `nwt` (400 days) with no redaction step and no `--secret-env-vars`. The verifier cannot read files or the environment, so only what a page shows or the prompt holds can leak. Options: a gate story for Fixes A, B and F before 2563, or accept it for the Northwind pilot until then.
   - **Decided (Boroon, 13 December 2026):** a gate story adds the fix first. Story 4354, Wed 16 Dec, before 2563. The approvals check from Part 2 went into story 2576.
2. **Screenshots.** Accept them under Fix I (Test environments show no real secrets), or switch them off. They are the verifier's main evidence.
   - **Decided (Boroon, 13 December 2026): per project.** Keep screenshots for Northwind (`nwt`), whose Test data is fake, under Fix I. Make the Northwind test work first. Then add a per-project setting, so screenshots stay on only where the Test data is confirmed fake and are off everywhere else. The setting is not scheduled yet.
3. **The proposed plan edits** in section 1.7.

## Files

- `probe.yml`: the scratch repo's workflow, modes `capture` and `fixed`.
- `probe/plant.py`: makes the fake values from the seed and plants them.
- `probe/scan.py`: searches every captured file; labels and counts only.
- `probe/redact.py`: the redaction step (Fix A).
- `probe/case.py`: spike 0.6's case runner, trimmed to keep counts only.
- `prompts/night.md`, `prompts/day.md`: the session prompts, with a placeholder for the planted token.
- `pw/`: the locked-suite config and test.

Not copied: the gate's own `verifier_browser.py` and lockfiles (in `factory-gates` at `0cfa39e`) and spike 0.6's `otlp_sink.py`.
