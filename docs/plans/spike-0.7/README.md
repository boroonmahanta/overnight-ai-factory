# Spike 0.7: nano AIU against billing

Plan section 11.1, row 0.7 (ADO 2432). Session 81, Monday 7 December 2026, laptop, on its date. Old data only: no new run.

**Result: the exit test is met.** For a day of runs, the sum of `nano_aiu` / 1e9 equals GitHub's bill exactly, and no subagent span was counted twice. No subagent ran, and the gate's verifier sessions have no tool that starts one. So the CLI's cost, read from its telemetry, is the billed cost, not an estimate.

## Exit test

| Item | Result |
|---|---|
| A day of runs | 3 December 2026 (UTC), repository `AI-Business-Solutions/ai-factory-nwt`. It had three gate runs. Run 43232961 ran the two verifier sessions (acceptance and exploratory). Runs 43373731 and 43373736 stopped at `locks`, before any AI job. So that day's Copilot use on the repository was those two sessions |
| Sum of `nano_aiu` / 1e9 | **52.006750 credits**: acceptance 17.170220 (26 `chat claude-sonnet-5.5` spans), exploratory 34.836530 (45 spans). Read from `otel-verifier-acceptance.jsonl` and `otel-verifier-exploratory.jsonl` in the run's `evidence` artifact, by `sum_nano_aiu.py` |
| GitHub's billing endpoint | **52.00675 credits**: the one "Copilot AI Credits" row for `ai-factory-nwt` on 3 December, USD 0.5200675, no discount (`GET /organizations/AI-Business-Solutions/settings/billing/usage?year=2026&month=12`) |
| Difference | **0 (0.000%)**, inside the 5% tolerance |
| Subagents | **None counted twice.** Each session has one `invoke_agent lcp-evaluator` span, no `invoke_agent` span under it, and a root `nano_aiu` equal to the sum of its `chat` spans. The verifiers' 20 tools (`view`, `grep`, `glob`, 14 Playwright browser tools, `skill`, `sql`, `task_complete`) include none that starts a subagent. The script sums `chat` spans only, never `invoke_agent` spans, so each model call counts once |

A third count agrees: the CLI's own `totalNanoAiu` in each session's JSON output (`session.usage_checkpoint`), 17,170,220,000 and 34,836,530,000.

## Findings

1. **The bill matches per UTC day, organisation and repository, not per model.** The by-model endpoint (`.../billing/ai_credit/usage?year=2026&month=12&day=3`) covers the whole organisation and ignores `repository=`. On 3 December it shows Claude Sonnet 5.5 at 67.54225 credits, which includes seat users' own use. The repository row names no model. The spans do. So reconcile per (day, organisation, repository), and take the split by model from the spans. Spike 0.6's proposed edit 5 says "and model". That held in `GetAI-IP` only because one repository had all the usage there.
2. **`AI-Business-Solutions`' included seat credits seem to have run out on 2 December** [inference]. Its Copilot credits were fully discounted on 1 December, partly on 2 December, and not at all from 3 December. So gate usage there has been paid usage since then. This answers part of spike 0.6's open item on seat credits.

## Not answered

Whether a subagent's model calls show up as `chat` spans in the parent's telemetry file, and whether the parent's `invoke_agent` `nano_aiu` includes them. No Copilot session we hold has run a subagent. This matters only if an agent is given a tool that starts subagents. A new run would answer it. It would be one parent session that hands one small task to a subagent, in a scratch repository on a GHE.com runner, with the file exporter on. Its cost would be about 5 to 15 AI credits (USD 0.05 to 0.15 at list), based on spike 0.6's tiny sessions (2.6 to 5.4 credits each on a cold cache), plus about 2 Actions minutes and a scratch repository to make and delete.

## How to repeat

```bash
python3 -I docs/plans/spike-0.7/sum_nano_aiu.py otel-verifier-acceptance.jsonl otel-verifier-exploratory.jsonl
```

```bash
GH_HOST=getai.ghe.com gh api '/organizations/AI-Business-Solutions/settings/billing/usage?year=2026&month=12' --jq '.usageItems[] | select(.sku=="Copilot AI Credits" and .repositoryName=="ai-factory-nwt")'
```

The telemetry files come from the run's `evidence` artifact: `GH_HOST=getai.ghe.com gh run download 43232961 -R AI-Business-Solutions/ai-factory-nwt -n evidence`. GitHub keeps it until 3 March 2027. Blob keeps a copy under `nwt/gate/nwt-20261203-none-lcp_evaluator-1/43232961-1/` for 400 days.

## What was made

`sum_nano_aiu.py` (standard library only, reads the files it is given, writes nothing). Nothing on `getai.ghe.com` and nothing in any tenant. The artifact was downloaded to a scratch folder on the laptop, not to this repository. The bill was read with Boroon's own `gh` sign-in, read only.
