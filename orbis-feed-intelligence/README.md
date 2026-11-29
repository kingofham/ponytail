# ORBIS Feed Intelligence (OFI)

Instagram carousel research and editorial intelligence skill for ORBIS Society.
Entry point: `SKILL.md`.

## Files

- `SKILL.md`: workflow, commands, platform rules.
- `references/analysis.md`: post JSON schema, scoring questions, anchors, hook types.
- `references/outputs.md`: report, idea, and content-brief templates.
- `scripts/ofi.py`: persistent JSON store (Python 3 stdlib only).
- `examples/`: sample report and sample brief from the test session.

## Install

- claude.ai: zip the `orbis-feed-intelligence` folder and upload it under
  Settings > Capabilities > Skills.
- Claude Code: copy the folder to `~/.claude/skills/orbis-feed-intelligence/`
  (personal) or `.claude/skills/orbis-feed-intelligence/` in a project.

## Dependencies

- Required: Python 3.8+ (no packages).
- Feed and account research: a browser session where you are logged in to
  Instagram, reachable by Claude. This is Claude in Chrome (the extension) or
  the Claude desktop app's built-in browser. Without it, the skill works from
  URLs, screenshots, PDFs, or pasted text.
- PDF input: `pdftoppm` / `pdftotext` (poppler-utils).
- Account discovery: the WebSearch tool.

## Storage

Folder `$OFI_DATA` (default `./orbis-data`):

| File | Content |
|---|---|
| `sampled_posts.json` | Posts keyed by id (`ig:<shortcode>` or a content hash), with every observation. |
| `account_database.json` | Accounts with publisher type, categories, post ids, first and last seen. |
| `hook_library.json` | Hook types with examples, post and account counts, evidence level. |
| `editorial_patterns.json` | Opening, transition, storytelling, closing, visual, and weakness patterns with evidence. |
| `research_history.json` | Sessions: method, new, repeat, and skipped posts. |
| `orbis_content_opportunities.json` | Ideas, deduplicated by headline. |

Records are only added or appended. Writes are atomic. On claude.ai the files
do not persist between chats: download the zipped folder at the end of a
session and upload it at the start of the next one.

## Tests (2026-11-29, cloud container)

| Test | Result |
|---|---|
| 1 Environment | Instagram blocked: the proxy returned 403 for `www.instagram.com`, and WebFetch returned `ENOTFOUND`. There was no logged-in browser. WebSearch, vision, `pdftoppm`, and Python work. |
| 2 Carousel identification | `ofi.py selftest` passes. `/p/` with 2+ slides is a carousel. `/reel/`, video, and single image are rejected. Real feed detection (DOM/visual cues) was not tested: no feed access. |
| 3 Slide reading | Passes on a 3-slide test PDF: split with `pdftoppm`, and every slide's text read exactly. Not tested on real Instagram slides. |
| 4 Slide-by-slide analysis | Test carousel scored 4.4. Each score has a reason and the weak slide is named. See `examples/sample-report.md`. |
| 5 Duplicates | Passes. URL variants (`?img_index=`, `/user/p/`) map to one id. A repeat counts as "already known", not new. A sampled record upgrades to deep. |
| 6 Reporting | `stats` returns real counts, source ids, and target status. Targets were not met in the test session, and the report says so. |
| 7 Brief | `examples/sample-brief.md` was checked against the template: every field is filled, ORBIS is defined, and no prior context is needed. It was not run in a fresh chat. |
