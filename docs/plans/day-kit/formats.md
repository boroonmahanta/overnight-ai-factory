# Day kit: the three formats

DK1 of the day kit (ADO 4432, Epic 4431 "Day kit: plugins and delivery MCP"). **Decided by Boroon on 15 December 2026; the folder set changed to his numbered layout on 16 December 2026.** The later day kit stories build on these three formats. Change them only by a reviewed pull request (rule 17), and change the stories that use them in the same pull request.

| Format | Used by |
|---|---|
| 1. The time and tokens line | DK6 (`tools/usage_line.py`, which prints it from the Copilot and Claude Code session files; `usage-script.md`), DK7 (`tools/record_story_usage.py`, which writes it to the story and sets AI Tokens and Agent Minutes; `record-story-usage.md`), DK12 (the vault plugin's usage step), DK13a and DK16 (the how-to and training) |
| 2. The transcript naming rule | DK10 (`transcript_name` and its skill hook), DK12 (transcripts in the vault plugin) |
| 3. The folder set | DK4 (`GetAI-IP/delivery-setup`), DK11 (the setup workflow and `setup_engagement`) |

Sources: plan 10.1 and Appendix D (time and tokens per story, the ADO fields), plan 7.3 and spike 0.17 (session exports and where they live), plan 6.4 and the delivery vault's operating model (one Team per client, one channel per engagement, the channel's folder in SharePoint).

## 1. The time and tokens line

One line per session, added to the ADO story's body (the Description) after each session, on any engine. Fields are split by ` | `.

```text
Time and tokens | <date> | <engine> | session <id8> | model <model> (<how chosen>) | active <h> h <mm> min | output <n> | processed <n> | cache reads <n> | AI credits <n or none> | source <source> | started <date or open> | done <date or open>
```

`tools/usage_line.py` prints it (DK6, 17 December 2026; `usage-script.md`). An example from its Copilot CLI test session, a model chosen by Auto:

```text
Time and tokens | 2026-12-17 | copilot-cli | session af7d6b79 | model mai-code-2-flash (auto) | active 0 h 00 min | output 29 | processed 37,127 | cache reads 19,456 | AI credits 0.20 | source session-files | started open | done open
```

Lines written before DK6, like the two below, have no `(<how chosen>)`. They stay as they are.

Examples, from the DK1 session itself. First, a measure taken while the formats were being chosen, before 4432 left New:

```text
Time and tokens | 2026-12-15 | claude-code | session d27e6229 | model claude-opus-5-5 | active 0 h 03 min | output 14,758 | processed 3,375,595 | cache reads 3,151,963 | AI credits none | source transcript | started open | done open
```

Then the line in 4432's body, written when 4432 moved to Done the same day:

```text
Time and tokens | 2026-12-15 | claude-code | session d27e6229 | model claude-opus-5-5 | active 0 h 12 min | output 33,690 | processed 6,183,706 | cache reads 5,906,405 | AI credits none | source transcript | started 2026-12-15 | done 2026-12-15
```

| Field | What goes in it |
|---|---|
| `Time and tokens` | The fixed start of every line, so a script finds it |
| date | The day you measure it, as `yyyy-mm-dd` |
| engine | `claude-code` (terminal, desktop app or VS Code extension), `copilot-cli`, `copilot-app`, `vscode` (Copilot Chat in VS Code), `cursor`, `codex`. Any other engine: its name in lower case, words joined by hyphens, added to this list by pull request |
| `session` | The first 8 characters of the session ID. The transcript's file name carries the same 8 characters (format 2), so the two join. Sessions of one engine added into one line (forks, side sessions): their IDs joined by `+`, oldest first |
| `model` | The model that wrote most of the session's output. For Copilot's Auto, the model Auto chose, not `auto`. Then, in brackets, how it was chosen (DK6, Boroon, 17 December 2026): `(auto)` when Copilot's Auto picked it, `(manual)` when the person or their settings named it, `(auto and manual)` when its calls were both, `(unknown)` when the files do not say. Claude Code has no Auto, so it is always `(manual)` |
| `active` | Active time, with gaps over 10 minutes not counted. Feeds Agent Minutes (plan Appendix D) |
| `output` | Output tokens |
| `processed` | Every token the model read or wrote, cache reads and writes included. Feeds AI Tokens (plan Appendix D). For Copilot, its input count plus output: Copilot's input count already holds the cache reads and writes (DK6) |
| `cache reads` | The part of `processed` that was cache reads |
| `AI credits` | The engine's own credit count where it gives one (Copilot), to two decimals; `none` otherwise (Claude Code) |
| `source` | Where the numbers came from: `transcript`, `session-files` or `telemetry` |
| `started` | The day the story moved to Building; `open` if it has not reached Building yet |
| `done` | The day the story moved to Done; `open` on every line written before then |

Rules:
- **Where:** at the end of the story's body, one line per session, oldest first, each on its own line.
- **Numbers:** whole numbers with commas, as in the example.
- **Lines are never edited once written** (Boroon). A line written before the story is Done keeps `done open` for good. Only a line written at or after the move to Done carries the Done date.
- **A session that goes on after its line was written** (DK7, Boroon, 17 December 2026) gets a new line, never an edit. The new line covers the whole session so far, not only the part after the earlier line. It may add sessions joined with `+` (a side chat, say), never drop one. `tools/record_story_usage.py` writes such a line only with `--again`, and only if the session's numbers grew.
- **Totals** (AI Tokens, Agent Minutes, and later the ledger) count each session once, by its last line. Lines written before DK7 that repeat a session (4433, 4436) are read the same way.
- **One session on two stories:** the line goes on both, each ending in `| shared <the other story's ID>`. Totals count the session once, on the story whose ID starts the transcript's file name (format 2). Not yet in `record_story_usage` (DK7): it refuses `--shared`, and leaves a shared line out of a story's totals, with a note, until a story's totals can tell which story counts it.
- No client names, people's names or secrets in the line.

## 2. The transcript naming rule

How a saved AI session transcript is named, so mining and the ledger find it by story.

```text
<ado-id>-<yyyymmdd>-<engine>-<id8>.<ext>
```

Examples:

```text
4432-20261215-claude-code-d27e6229.txt
4432-20261215-copilot-app-f1ad0a3c.md
```

| Part | What goes in it |
|---|---|
| `ado-id` | The story's ADO ID. IDs are unique across the whole `getai` organisation, so no project or client name is needed. `none` when there is no story yet (presales) |
| `yyyymmdd` | The day the session started |
| `engine` | The same value as the time and tokens line (format 1) |
| `id8` | The first 8 characters of the session ID, as in the time and tokens line |
| `ext` | `.md` for a summary and for Copilot's `--share` export, `.txt` for Claude Code's `/export` |

Rules:
- **One session on two stories:** name it by the first story's ID. The line on the other story says `shared` (format 1).
- **The same name for the summary and the cleaned copy.** The folder says which: the session's summary in the engagement's `08. Session Transcripts` folder (format 3), the cleaned copy in the factory's session exports place (plan 7.3, spike 0.17).
- **No raw transcript is kept in the engagement's folders** (Boroon, 16 December 2026): `08. Session Transcripts` holds summaries only.
- **Never a client, engagement or person name** in the file name.
- This replaces the name in spike 0.17's how-to (`<tool>-<yyyymmdd>-<n>`), which had no story in it.

## 3. The folder set

The folders `GetAI-IP/delivery-setup` makes in each new engagement's channel folder: the folder the standard engagement channel uses in the client Team's SharePoint site (plan 6.4, the vault's operating model). Nine numbered folders, in the order Boroon set on 16 December 2026: his own set of six, with the three from the first choice that his set did not already cover.

```text
Document Access              the engagement channel's folder (the vault's naming; a fictitious example)
  00. Project Management
  01. Meetings               meeting notes and curated meeting transcripts
  02. Discovery              background and curated workshop inputs
  03. Design                 the business-facing solution design, approved by exact version
  04. Requirements           requirements documents
  05. Build and Test
  06. Client Deliverables    approved deliverables
  07. Go-Live and Handover
  08. Session Transcripts    summaries of AI session transcripts only, no raw transcripts; named by format 2
```

Rules:
- **Every new engagement gets all nine,** so the delivery MCP's tools and mining always know where to look (Boroon). This bends two of the vault's rules: folders are made "only as useful" (Boroon chose that knowingly on 15 December 2026), and they are "not phases, status fields or mandatory empty scaffolding" (the numbered set follows the work's phases).
- **No duplicates.** The first choice (15 December 2026) had six folders: Discovery is the same as 02, Solution Design is 03. Design, and meeting transcripts go in 01. Meetings, not a folder of their own. Requirements, Client Deliverables and Session Transcripts are added, as 04, 06 and 08.
- **Names exactly as above:** a two-digit number, a full stop, a space, then the name. The channel's folder takes the engagement's name, as the vault says. No GET AI prefix, no invented engagement IDs.
- **Internal folders are readable across GET AI** (the vault's operating model). A transcript that holds a secret is deleted, never kept (plan 7.3). The engagement owner checks consent, use and retention for meeting transcripts before anyone uses them (the vault's operating model).
- **Not part of this set:** the GHE repo's layout (the project templates in `GetAI-IP/factory-manifestos` and the gate's paths) and the local workspace folder `~/GETAI/workspaces/<engagement name>` (the vault's onboarding guide). Both stay as they are.
