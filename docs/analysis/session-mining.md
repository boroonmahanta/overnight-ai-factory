# Session mining: findings

ADO 2548, DG6 of `docs/plans/stage-1-day-gate-plan.md` (plan 7.3 and the stage 1 exit test in 11.2). Reviewed on 30 November 2026. This repo is public, so findings are anonymised: each session has a code such as `S01`, and nothing here links a code to a session, a client or an engagement. All 20 sessions are Boroon's (D5), so the owner is not hidden. No session text is quoted.

**Status: all 20 sessions reviewed, from extracts.** For each session, the review read the human's messages and the end of the reply before each one, not the whole session: 450 characters of each reply for S01 and S02, 900 for S03 to S09, and 500 for S10 to S20. So some causes are unclear. Boroon decided on 30 November 2026 that these reviews count as "mined" for the exit test. By the review's report, he agreed every finding, A to AA (there is no finding S). The review did not cover engineers' client delivery work.

## Repeated, with a rule

The rules are in `CLAUDE.md`, under "How Boroon likes to work". Both pull requests were merged by Boroon on 30 November 2026: [78](https://github.com/boroonmahanta/overnight-ai-factory/pull/78) (four rules) and [79](https://github.com/boroonmahanta/overnight-ai-factory/pull/79) (three more, and changes to G and H).

| Code | What was found | Kind | Seen in | Action |
|---|---|---|---|---|
| E | The agent acts when it was only asked a question | Correction | S03 (twice); S01 possibly (A). S20 supports it but shows no early action (W) | Rule "A question is not a go-ahead" (78) |
| F | The agent pushes to a branch after its pull request has merged | Correction | S02 (C), S04 | Rule "Check the pull request before every push" (78) |
| G | Session names and nesting | Correction | Names: S02 (D), S07, S09 (I), S12 (M). Nesting: S07, S14 (M). Support only, not corrections: S06, S08, S10, S13 | Rule "Session names" (78; 79 adds which number to use) |
| H | The manual steps an agent gives are incomplete | Correction | S03, S05, S06, S10 (N). More missing details: S16, S18, S20 (V) | Rule "Manual steps are complete" (78; 79 adds no placeholders when the value is known and safe to show) |
| O | Answers should be short | Preference, not a correction | S05, S11, S13 | Rule "Short answers" (79) |
| T | The agent gives manual steps where code could do it | Correction | S19, S20 | Rule "Code before click-ops" (79) |
| U | It is unclear where things are | Missing information, not a correction | S08 (J), S16, S17 | Rule "Say where things are" (79) |

E is confirmed in one session only (twice).

## Repeated, no action here

| Code | What was found | Seen in | Reason |
|---|---|---|---|
| Y | The agent asks for what it could work out: a repeated design correction | S19 (within the session); S17 is related | S19 says its project's lessons file has similar rules (the file was not checked). Consider a Copilot Studio standard if it comes up in another project |

## No new action

| Code | Seen in | What it was | Reason |
|---|---|---|---|
| A | S01 | A possible correction | The cause is unclear |
| B | S01 | Missing information, not a correction | Plan 6.4 and 7.3 already cover it |
| K | S08 | A possible correction: an expected failing check was not explained clearly enough | Seen in one session |
| L | S09 | A decision to split the work into two sessions | Not a correction |
| P | S15 | An unclear either/or question | Seen once |
| Q | S11 | A change in how work was coordinated | Not a clear mistake |
| R | S11, S14 | Missing information (S11) and an unclear status (S14, may be similar to K) | Not a repeated correction |
| X | S20 | One clear correction: work in the wrong system | `CLAUDE.md` already says where boards and code go |
| Z | S19 | One possible correction: a fix that didn't hold | Seen once |
| AA | S20 | One clear correction: a wrong pronoun | Seen once |

C, D, I, J, M, N, V and W are counted under the repeated findings above.

## Mix

Counts only, not by code: 20 of Boroon's sessions and 0 of engineers'. 15 are on building the factory and 5 are from one internal project. 18 are Claude Code and 2 are Copilot.
