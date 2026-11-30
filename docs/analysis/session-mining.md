# Session mining: findings

ADO 2548, DG6 of `docs/plans/stage-1-day-gate-plan.md` (plan 7.3 and the stage 1 exit test in 11.2). Started 30 November 2026. This repo is public, so findings are anonymised: each session has a code such as `S01`, and nothing here links a code to a session, its owner, a client or an engagement. No session text is quoted.

**Status: 9 of 20 sessions reviewed, from extracts.** For each session, the review read the human's messages and the end of the reply before each one, not the whole session: 450 characters of each reply for S01 and S02, 900 for S03 to S07, and up to 900 for S08 and S09. Whether that counts as "mined" for the exit test is for Boroon to decide.

## Repeated corrections

| Code | What was corrected | Seen in | Action |
|---|---|---|---|
| E | The agent acts when it was only asked a question | S03 (twice); S01 possibly | Rule "A question is not a go-ahead" |
| F | The agent pushes to a branch after its pull request has merged | S02, S04 | Rule "Check the pull request before every push" |
| G | Session names and nesting | S02, S07 and S09 (nesting corrected once in all); asked for up front in S06 and S08, so not corrections there | Rule "Session names" |
| H | The manual steps an agent gives are incomplete | S03, S05, S06 | Rule "Manual steps are complete" |

All four rules are in `CLAUDE.md`, under "How Boroon likes to work": https://github.com/boroonmahanta/overnight-ai-factory/pull/78, merged by Boroon on 30 November 2026.

E is confirmed in one session only (twice). S01's cause is unclear.

## Other findings

| Code | Seen in | What it was | Action |
|---|---|---|---|
| A | S01 | A possible correction, cause unclear | No action: the cause is unclear |
| B | S01 | Missing information, not a correction | No action: plan 6.4 and 7.3 already cover it |
| C | S02 | Extra work | Counted under F |
| D | S02 | A clear correction | Counted under G |
| I | S09 | A clear correction on session names. S08 asked for the name up front | Counted under G; the rule is unchanged |
| J | S08 | Missing information, seen once: pull requests named without their repo or link | No action: seen once; watch for it |
| K | S08 | A possible correction, seen once: a failing check that was expected was not explained clearly enough. It may be similar to A | No action: seen once; watch for it |
| L | S09 | A decision to split the work into two sessions, not a correction | No action: not a correction |

Other points in S03 to S05 were listed as no new action or unclear. Boroon has not commented on those separately.

## Mix

The mix is recorded here as counts only, not by code, once all 20 are reviewed.
