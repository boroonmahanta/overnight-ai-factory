# DK6: Copilot's token counts and the usage script

DK6 of the day kit (ADO 4437, Epic 4431). Thursday 17 December 2026, two working days before its Mon 21 Dec date. Built on Boroon's go-ahead the same day, with his change that the line says how the model was chosen (Auto or by hand). The script is `tools/usage_line.py`; its tests are in `tools/tests/`.

## Result

- **Copilot CLI and the GitHub Copilot app record tokens, credits and times for every model call** in their session files. The script prints the day kit's time and tokens line (format 1, `formats.md`) from them. Both test sessions were checked by hand against the files and against each tool's own usage summary.
- **VS Code's Copilot Chat** (on the Copilot CLI engine) keeps only an end-of-session summary, so its line can be printed only after the session closes.
- **Claude Code is in the same script.** Its numbers equal `tools/session_usage.py`'s to the token.
- **The line now says how the model was chosen**, `(auto)` or `(manual)`, from fields Copilot writes on each call (below).

## Where Copilot keeps them

The three Copilot tools share one store (spike 0.17): `~/.copilot/session-state/<session id>/`, or `$COPILOT_HOME/session-state/`.

| File | What it holds | Read by the script |
|---|---|---|
| `workspace.yaml` | `id`; `client_name`, the tool that made it (`github/cli` the CLI, `github/autopilot` the app, `vscode-agent-host` VS Code); `cwd`, the folder; `name`, the first prompt; `created_at`, `updated_at` | `id`, `client_name` and `cwd` only. Never `name` |
| `events.jsonl` | One event per line: `type`, `id`, `timestamp` (UTC), `data`. Prompts, answers and tool calls are in it too | Each event's type and time, the model-choice fields, and the numbers below |
| `events.jsonl`, `session.usage_record` | One per model call, written as the call ends: `model` (the model that answered, Auto's pick included), `isAuto`, `inputTokens`, `outputTokens`, `cacheReadTokens`, `cacheWriteTokens`, `reasoningTokens`, `copilotUsage.totalNanoAiu` (the call's credits in billionths), `accounting.sourceSessionId` and `sequence` | Yes: the line's numbers come from these |
| `events.jsonl`, `session.start`, `session.resume`, `session.model_change`, `session.auto_mode_resolved` | The model chosen: `selectedModel`, `newModel` (`auto` or a model's name), Auto's `chosenModel` and its reason | Yes: how the model was chosen, where a call has no `isAuto` |
| `events.jsonl`, `session.shutdown` | The session's totals by model (`modelMetrics`), `totalNanoAiu`, premium requests | Only where a session has no per-call records (VS Code) |
| `~/.copilot/data.db` | The app's own database. Its `sessions` table has totals per app session (input, output, "cached", reasoning, nano-credits) | No. It lumps cache reads and writes together, and other tables in it hold a GitHub token |

What the numbers mean, as found in the files:

1. **Copilot's input count already holds the cache.** `inputTokens` is uncached input plus cache reads plus cache writes: in an older real app session, 450 + 17,771,929 + 672,814 = 18,445,193, its `inputTokens`. So "processed" is input plus output; adding the cache again would count it twice. Spike 0.20 (finding 12) saw the same in Copilot's telemetry.
2. **Reasoning tokens sit inside output.** The output token detail Copilot bills by equals `outputTokens`, and reasoning is always smaller.
3. **Credits are nano-credits divided by 1,000,000,000.** The CLI's summary shows one decimal (0.2), the app's panel two (0.33). The line uses two. The same counter matched the bill to six decimal places on a runner (spike 0.6).
4. **The per-call records add up exactly to the end-of-session totals**, in both test sessions, three older CLI sessions and an older app session (150 calls).
5. **How the model was chosen.** A model picked by hand and one picked by Auto look the same in `model`. The difference is elsewhere:
   - the app (runtime 1.0.106-8) and the CLI up to 1.0.114 write `isAuto: true` or `false` on every call;
   - the CLI 1.0.116 no longer writes `isAuto`; the choice in force at each call comes from the last `session.model_change` (or the start's `selectedModel`): `auto`, or a model's name.
6. **The app closes an idle session by itself after 10 minutes**: a `sessionEnd` hook and a `session.shutdown` 10.0 minutes after the last activity, in the app test and an older app session. Counted as active time, that would add 10 minutes to every app session, so the close is left out.
7. **The app's usage panel's "cached" is cache reads plus writes.** The line's `cache reads` is reads only, so it shows less than the panel (92,533 against the panel's 185.2K in the app test).
8. **The app leaves empty session folders**, `workspace.yaml` only, most days it opens: 19 on this laptop. They hold no counts, and the script refuses them.
9. **An open session can be measured.** The records are written as each call ends, so the day kit's wrap-up step, run inside the session, sees every call so far.

## What is missing, and the fallbacks

- **VS Code:** its sessions on the CLI engine have no per-call records, only the end-of-session totals, so the line works only once the session is closed; the script says so on its error output. How the model was chosen comes from the session's selected model, and is `(unknown)` when not recorded (spike 0.17's test session). Older VS Code sessions, before the CLI engine, are not in this store at all: no counts, and no estimate is made.
- **There is no active-time field.** Active time comes from the event times, with gaps over 10 minutes left out, as in `session_usage.py`.
- **Subagents and forks were not seen** in any session. The script counts every call in a session's file. When sessions added into one line share calls (the same `sourceSessionId` and `sequence`), it counts them once, and it warns when a file holds calls recorded for another session.
- **`--latest` picks whichever session wrote last.** With other sessions running at the same time, it can pick one of them (it picked another Claude Code session in this test). Name the session with `--session`, or use `--latest --cwd <folder>` for Copilot.
- The script was run on macOS only. On Windows the store is `%USERPROFILE%\.copilot\session-state` (spike 0.17), which the script finds through the home folder [untested].

## Checked by hand

| Session | Tool | From the files, by hand | The tool's own summary | The script's line |
|---|---|---|---|---|
| `af7d6b79`, one prompt, 17 Dec | Copilot CLI 1.0.116 | 2 calls on `mai-code-2-flash`; in 18,517 + 18,581 = 37,098; cache reads 1,536 + 17,920 = 19,456; out 24 + 5 = 29; 172,546,000 + 24,780,000 = 197,326,000 nano-credits; 9.8 s; `newModel: auto` at start | "AI Credits 0.2 (9s)", "↑ 37.1k (19.5k cached) • ↓ 29" | `model mai-code-2-flash (auto) \| active 0 h 00 min \| output 29 \| processed 37,127 \| cache reads 19,456 \| AI credits 0.20` |
| `b57bd80f`, the same prompt twice, 17 Dec | GitHub Copilot app 1.2.0 | 2 calls on `gpt-6-luna` (`isAuto: true`, out 29) and 2 on `claude-opus-5.5` picked by hand (`isAuto: false`, out 74); in 34,623 + 34,687 + 57,917 + 58,032 = 185,259; cache reads 34,620 + 57,913 = 92,533; 30,652,436,000 nano-credits; active 03:23:10 to 03:29:30 UTC, closed by the app at 03:39:30 | 185.3K in (185.2K cached), 103 out, 30.7 credits (Boroon's screenshot, read in a side chat) | `model claude-opus-5.5 (manual) \| active 0 h 06 min \| output 103 \| processed 185,362 \| cache reads 92,533 \| AI credits 30.65` |
| `9b66d639`, this session | Claude Code desktop | `tools/session_usage.py --session 9b66d639`: 29 min, 63,205 output, 9,115,079 processed, 8,318,934 cache reads (mid-session) | none | The same four numbers |

Most of the app test's cost was one call: Claude Opus 5.5's first call wrote 57,913 tokens to a cold cache, 29.10 credits (USD 0.29).

## The script

```bash
python3 -I tools/usage_line.py --session af7d6b79 --started 2026-12-17 --done open
```

- **Choosing sessions:** `--session <ID prefix>` for one session; several prefixes add sessions of one engine into one line (`session <id8>+<id8>`, oldest first); `--latest`, with `--engine` and, for Copilot, `--cwd <folder>`.
- **The trailing fields:** `--started` and `--done` take the story's dates (default `open`), `--shared <story ID>` adds format 1's `| shared <ID>`, and `--date` is the day measured (default today, on the laptop's clock).
- **For DK7:** `--json` prints the numbers with the line, so `record_story_usage` can write AI Tokens (`processed`) and Agent Minutes (`active_min`) as well as the body line.
- **What it reads** is in its first lines and in the table above. It parses each JSON line and drops everything but those fields at once. It prints only the line (and short notes on its error output), and writes and sends nothing.
- **One file, standard library only**, so a plugin can carry it. Tested on Python 3.9.6 (macOS's own) and 3.15.0.

**Where it lives (DK5's answer).** The plugin is the vault at a pinned commit, and DK12 adds the usage step to the vault's `delivery-wrap-up` skill by the author's pull request (4436, 4443). So the script's lasting home is that skill's folder in the vault. Until DK12 it lives here, and DK7 runs it from here. At DK12 the author takes it into the vault; from then the vault's copy is the source, and this repo's copy changes only with it.

## Tests

`python3 -B -m unittest discover -s tools/tests`: 23 tests. The fixtures in `tools/tests/fixtures/usage_line/` are the two test sessions above, spike 0.17's VS Code test session (`23fe9fee`, summary only) and spike 0.20's `claude -p` session (`0bb86652`), stripped by `tools/tests/strip_session.py` to an allowed list of fields: event types, times, IDs, model names, the model-choice fields and the counts. The folders they ran in are replaced by `/tmp/dk6-*-test`. One more fixture is made up: an empty app folder. Each fixture gives the same line as the unstripped files.

## Format additions

Made in `formats.md` with this story (format 1):
- the model is followed by how it was chosen: `(auto)`, `(manual)`, `(auto and manual)` or `(unknown)`;
- AI credits to two decimals;
- `+` between session IDs when sessions of one engine are added into one line;
- for Copilot, `processed` is the input count plus output.

## Scratch

| Thing | Where | State |
|---|---|---|
| The CLI test session `af7d6b79` and the app test session `b57bd80f` (both one prompt, no client data) | `~/.copilot/session-state/`; the app also lists `b57bd80f` under the scratch folder `dk6-app-test` | Kept. The fixtures are made, so Boroon can delete them: in the app, right-click the session, then Delete; the CLI one by removing its folder |
| Copies of both, and of `23fe9fee` and `0bb86652`, before stripping | The session's scratchpad | Cleared with the scratchpad |
| Credits spent | Boroon's own Copilot sign-in | 0.20 (CLI) and 30.65 (app) |
