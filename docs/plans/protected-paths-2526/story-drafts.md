# Story drafts from 2526 (for Boroon to review; not in ADO)

Drafted in Session 76, 2 December 2026, at Boroon's request: "draft stories for me to review, but don't create them in ADO or build them". Each would be a User Story in `getai-overnight-ai-factory`. The epic, size, dates and tags are proposals.

## 1. Night agents never push with a person's sign-in or a bypass identity

- **Epic:** Stage 3 (night shift). **Before:** the first night run. **Size:** M. **Tags:** `factory-build`, `security`.
- **Why:** the push ruleset lets the two bypass teams through, and Boroon's sign-in is in both. Any agent that pushes with his sign-in (a laptop `gh` login, a token in a runner secret, a credential helper) can change every protected path. `locks` would not catch it on a human-named branch (story 2). The same holds for any member of either team.
- **What:**
  - Every night push uses an identity that is in no bypass list: the driver's GitHub App installation token, or the job's own token. Never a person's token, a PAT or an OAuth token.
  - The night job holds no secret that belongs to a person. A test on `lcp-gate.yml` and the night workflow fails on any secret that is not on an allowed list.
  - `apply_rulesets.py audit` also checks that no App or machine identity used at night is in a bypass team (it already fails on bots inside a bypass team).
  - Rule insights for each night's pushes are checked in the morning: any `bypass` result by a night identity is an incident.
- **Design for a day session without bypass** (proposal):
  - AI sessions by day (Claude Code, Copilot CLI, VS Code) push through a git credential helper. It returns a short-lived installation token of a per-org GitHub App, `ai-factory-day-session`, with Contents and Pull requests write, and no Workflows permission. It is in no bypass list, so a day AI session is blocked on protected paths like a night agent. Lacking Workflows, it also cannot write `.github/workflows/` at all.
  - Commits keep the engineer as author, so the work stays theirs, but GitHub records the App as the pusher in rule insights.
  - A person's own sign-in stays for what only a person does: merging, approving, and a deliberate bypass push of a protected path by hand.
  - The App's key stays on the laptop (as for the token Apps, ADO 2537). The helper mints a token for one repo at a time, valid for an hour.
  - Not chosen: a second GitHub account per bypass member. On GHE.com each account comes from the identity provider, which needs the identity admins.
- **Done when:** a test push of a protected path, from the night identity and from a day AI session, is blocked and shows as `fail` (not `bypass`) in rule insights; the secret check and the audit pass on the night workflow; the day helper is documented for engineers.

## 2. `locks` checks who made the change, not just the branch name

- **Epic:** Stage 3. **Before:** the first night run. **Size:** M. **Tags:** `factory-build`, `security`, `gate`.
- **Why:** `locks` skips a pull request unless `map` reads an agent branch name (`agent/<lane>/<story>-<n>`). An agent that pushes to a branch with another name, or a person's branch that carries an agent's commits, is not checked. The push rule is then the only lock, and it lets bypass identities through (story 1).
- **What:**
  - `locks` decides "agent-made" from identities, not the name: the pull request's author, each new commit's committer, and the pusher from rule insights. Any factory identity (the driver's App, the day-session App, the lane identities) makes it an agent change.
  - It fails closed: an identity it cannot place counts as an agent.
  - Factory identities may create only `agent/...` branches. A creation rule needs checking on GHE.com, since a ruleset cannot target a single App.
  - A human pull request with no agent commits still skips `locks`, as now.
- **Done when:** tests with real git repos cover an agent App on a human-named branch (fails), a person on an agent branch (checked), mixed commits (fails), and an unknown identity (fails). The `locks` job's check name is unchanged.

## 3. Before relying on the gate to block merges: the check name, and enforcement while building alone

- **Epic:** Stage 1 follow-up, or Stage 3. **Before:** either branch ruleset or `factory-required-workflows` is made active. **Size:** M. **Tags:** `factory-build`, `gate`. Takes over task 2525 (now under 2539).
- **Why:** both branch rulesets pin a check called `lcp-gate`, but the first gate run (1 December 2026) reported `lcp-gate / <job name>`, so the pinned check would never appear and every merge would wait forever. Separately, Boroon is building alone ("no second approvals for now"), and GitHub does not let an author approve their own pull request. So the rulesets as written cannot be turned on yet.
- **What:**
  - **Check name:** add one last gate job that needs all the others and passes only if they did, with a fixed name. Pin `lcp-gate / <that job>` in both branch rulesets. Read the real name from a run before pinning, and keep `integration_id` 106.
  - **Enforcement while building alone (proposal, not to be turned on now):** the gate check required, 0 approvals and no code owner review, so a failing gate blocks the merge and a passing one does not wait for a second person. Rule 1 (a human merges) is kept by the merge itself. `merge_policy.py` would need a "building alone" mode that records the author's own merge as the human step, in the evidence, in place of a merge reviewer's approval.
  - Keep the full rules (approvals, code owner review) in `org.json` behind one switch, for when 2520 resumes.
  - **Not done in this story:** turning any of it on, or asking for a second person's approval.
- **Done when:** the pinned name is read from a real run and tested in `test_make_rulesets.py`; the building-alone mode is built and tested behind its switch, off; Boroon decides when to switch it on.
