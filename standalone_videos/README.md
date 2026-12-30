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

## Who does what for a new video (owner, 2026-12-12; step 2 changed on 2026-12-30)

1. **Claude plans:** picks the content and the story, checks the facts and every number (a check script in the folder).
2. **Claude writes the script** (`<folder>/PLAN.md`): what is said, and what happens on screen at each line, each tied to a phrase of
   the narration. Until 30 December a Fable agent did this step; the owner: "Now opus 5.6 is out and its good", the rule is stale
   (DECISIONS #55).
3. **Codex reviews the script** (unbiased brief: the files, the owner's rules and sources, never Claude's findings).
4. **Claude implements:** layout, helpers, the Armenian narration (style guide), the scene, drafts, voice, render.

## Shorts (9:16)

Base `animations/scenes/_short.py` (frame, layout numbers, burned-in captions, small sounds), render formats `--quality v` (1080x1920 at
60 fps) and `d` (draft). The first one, the revolver with two bullets, moved to
`ughegh_amprop/03_shorts/revolver/` on 2026-12-30: too simple for umath (DECISIONS #56). One idea per short, the question on the screen from the first frame, under 90 seconds,
a second case as an open question for the comments.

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
| V3 | `circle_31/` | points on a circle, 31 pieces: script reviewed, silent draft 7:25 on 2026-12-30; see the planner |
| V1 | `prisoners_100/` | 6 drafts after two owner review rounds (40 notes) and the layout check (6 overlaps); 1080p30 render on a GCP VM on 2026-12-12; see the planner for the current stage |
