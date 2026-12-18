# DK7: `record_story_usage`

DK7 of the day kit (ADO 4438, Epic 4431). Built on Thursday 17 December 2026, three working days before its Tue 22 Dec date, on Boroon's go-ahead with his nine acceptance criteria (on 4438). The tool is `tools/record_story_usage.py`; its tests are `tools/tests/test_record_story_usage.py`.

## What it does

It runs `tools/usage_line.py --json` for a session (DK6, `usage-script.md`), then makes **one write** to the ADO story:

- **The line** (format 1, `formats.md`) goes at the end of the story's body (Description), as `<div>line</div>`. The text already there is kept exactly as it was, so no line is ever edited or removed.
- **AI Tokens and Agent Minutes**, where the work item type has them (Factory Builds User Story, Bug and Task, since 16 December 2026), are set to **the story's totals**: the `processed` tokens and active minutes of the body's lines added up, each session counted once, by its last line. On a story with one session that is the session's own `processed` and `active_min`. On any other type (an Epic, or a project still on "Agile build v1") it writes the line only and says so.

```bash
cd "/Users/Local VS Code/10-overnight-ai-factory"
python3 -I tools/record_story_usage.py --story 4438 --session bc0a39c8 --started 2026-12-17 --done open
```

- `--session` (one or more ID prefixes) or `--latest`, and `--engine`, `--cwd`, `--date`, `--started`, `--done`, `--idle-cap`, `--copilot-home`, `--claude-root`, are passed on to `usage_line.py` as they are.
- `--dry-run` prints the line and what would be written, and writes nothing. It still reads the story.
- `--again`: a new line for a session that went on after its line was written (below).
- `--org`: the ADO organisation, `https://dev.azure.com/getai` by default.

## The rules it keeps

| Rule | How |
|---|---|
| Runs as the engineer (the CEO's pilot terms, 16 December 2026) | Every call is `az rest --resource <Azure DevOps>` with the engineer's own `az login`. No PAT, no app identity. The script never sees a token |
| Never overwrites a story changed in the meantime | One JSON Patch per run, its first operation `test /rev` at the revision it read. If anyone changed the story since, ADO refuses the whole patch, nothing changes, and the tool says to run it again |
| One line per session | It refuses a session already in the body, including one inside a joined line (`a+b`) |
| A session that went on | Only with `--again`: the new line covers the whole session so far, keeps every session of the earlier line, and its `processed` must be larger than the last line's. Otherwise it refuses (format 1's rule, `formats.md`) |
| Shared sessions | Not handled yet: `--shared` is refused, and a shared line already in a body is left out of the totals, with a note |
| Only HTML bodies | A Markdown body (ADO's newer option) is refused |
| ADO's integer limit | AI Tokens is an Integer field (2,147,483,647 at most). Past that, the line is written and the fields are left alone, with a note |

A refusal, a conflict or an `az` failure writes nothing and exits 1. Lines in a body it cannot read are left out of the totals, with a note.

## For DK9

The whole write is one function, `record_usage(story_id, usage, ado, again=False, dry_run=False)`: `usage` is `usage_line.py --json`'s output, `ado` any object with `get_item`, `type_fields` and `patch_item` (`AzAdo` here, an MCP server's own client in DK9). It returns what it wrote, or raises `Refused`, `Conflict` or `AdoError`, and then nothing was written. `plan_write` is the same logic with no reads or writes.

## Tests

`python3 -B -m unittest discover -s tools/tests`: 33 tests for DK7, with DK6's 23 (56 in all), on Python 3.9.6 and 3.15.0. No live ADO:

- the sessions are DK6's fixtures, run through the real `usage_line.py`;
- the stories are `tools/tests/fixtures/record_story_usage/work-items.json`, in the HTML shapes real day kit bodies use (`<div>` as on 4437, `<br>` as on 4436, `<p>` as on 4432, plain text as a new story), with made-up IDs and numbers, held by a fake that applies a patch as ADO does (the `/rev` test first);
- the `az` layer with `subprocess.run` replaced, so no command runs.

They cover the line added with the body unchanged, the totals (a session counted once by its last line, a heading that starts like a line), the type without the fields, every refusal, `--again`, the `/rev` conflict, the dry run, the command's output and exit codes, and the `az` commands it builds.

## Live run

On scratch story 4507 (a User Story in `getai-overnight-ai-factory`, tagged `day-kit` and `scratch`), as Boroon, 17 December 2026: see the progress entry and the comment on 4438. 4507 was then Removed.

## Not done

- Shared sessions (above): which story counts one is still to settle.
- AI Credits (`Custom.AiCredits`) is not written; Copilot lines carry credits, Claude Code lines do not.
- `started` and `done` are given by the engineer. The story's ActivatedDate is not used, because Factory Builds' Queued is an In Progress state before Building.
- Run on macOS only; on Windows `az` is `az.cmd`, found through the PATH [untested].
