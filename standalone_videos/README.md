# standalone_videos/

Narrated videos on interesting problems with full solutions, not tied to a course exercise (the owner, 2026-12-11:
"a few on some interesting topics or some interesting problems with solutions", the Josephus problem as the model).
Same pipeline as the discrete series (`animations/`, DECISIONS #42).

## The idea lists

| file | what it is |
|------|------------|
| `IDEAS.md` (+ `IDEAS.html` with comments) | the merged list: 54 ideas, IDs V1-V54, top picks, every number checked. Use these IDs |
| `CODEX_IDEAS.md` | Codex's raw brainstorm (30 ideas, gpt-6-astra, web search), kept as written |
| `codex_prompt.md` | the brief Codex got |

## Planner (what is next, and where each video stands)

`python standalone_videos/tracker.py` (from the repo root) opens http://127.0.0.1:8791: a board of every idea and
video by stage (idea, planned, script, voiced, draft, final, live) and a release order. Borrowed from ughegh_amprop's
shorts tracker (owner, 2026-12-12). The stages are read from the files on every load, so they cannot drift; only the
plan (priority, target week, next step, notes, release order, ideas added on the page as N1, N2, ...) is stored, in
`plan_board.json`, which the page edits and git versions. Ideas, categories, hooks and the ranking come from
`IDEAS.md`, so edit ideas there.

A video joins the board when its folder has a `video.json`:

```json
{"id": "V1", "narration": "prisoners", "scene": "prisoners_narrated.py:PrisonersNarrated", "published": {}}
```

`narration` is the key of `animations/narration/<key>.hy.json` and `animations/media/narration/<key>/`; `scene` is the
file and class under `animations/scenes/`; after the upload, `published` gets `{"youtube": {"url": "...", "at":
"2026-12-20"}}`. Owner review notes in `<folder>/reviews/*_owner_*notes*.md` show as "N open notes" (checklist rows
with nothing in the last column). `media/` is gitignored, so voiced, draft and final reflect this PC's files.

## Videos

| ID | folder | status |
|----|--------|--------|
| V1 | `prisoners_100/` | 6 drafts after two owner review rounds (40 notes) and the layout check (6 overlaps); 1080p30 render on a GCP VM on 2026-12-12; see the planner for the current stage |
