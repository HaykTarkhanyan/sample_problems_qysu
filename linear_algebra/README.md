# linear_algebra/

Two narrated Armenian videos for first-semester linear algebra, started 2026-12-22. They are a showcase for
V. Mikaelian of what animation can add to a course; they do not replace his materials, and a good idea of our own stays
even where his book does it differently (owner, 2026-12-22).

| folder | video | source of the numbers |
|--------|-------|-----------------------|
| `skew_lines/` | two lines that never meet: the distance between them | exercise E.2.13 part 2, page 37; problems 91 and 92 of a second problem book |
| `elimination/` | what elimination does to the picture | Examples 5.4, 5.11, 5.12, 5.13 (pages 51-55); our own order of steps |

**Status (23 Dec 2026):** both are final at 1080p60 with voice, unless the owner has notes: two lines 9:43, elimination 10:38.
The files are on this PC only, in the gitignored `animations/media/la_final/` (MP4, one SRT per beat and one per sentence).
On umath since 24 Dec, Unlisted, to be sent to the professor (DECISIONS #54): two lines https://youtu.be/9Z6FOkJRRmY, elimination
https://youtu.be/ASh92YiZMVE; titles and descriptions in animations/youtube/skew_lines.txt and elimination.txt.
Credits: only V. Mikaelian's lectures (name spelled as on his YSU page); the second problem book is not credited (owner's
general rule: no credit lines unless asked).

**Source:** V. Mikaelian, *Linear Algebra, Theory and Algorithms*, edition of 18 February 2025, 460 pages, PDF page =
printed page. The PDF is not in this repo. Its text layer loses minus signs and roots, so check formulas on the page
image (`pdftoppm -f P -l P -r 100 -png`).

Each folder has a `BRIEF.md` (story, data and claims, after the Codex review), the script `PLAN.md`, `check_numbers.py`
(every number on screen or in the voice, exact) and `reviews/`.

## Rules for both videos

- **All in Armenian:** voice, words on screen, subtitles, end card. Formulas and names such as R2, ℓ1, P1 stay.
- **Quality before speed.** 1080p at 60 fps, slow continuous camera moves, no jumps. The picture and its equation change
  together. Review in motion (dense frames around every move), not only the settled frames.
- **Gates, in this order:** hero shot (20-30 s, 1080p60) approved by the owner; script, narration and silent draft
  approved by the owner; only then the paid voice.
- **3D base:** `animations/scenes/_la3d.py` (`Space`, `LiveRow`, `live_number`, `LA3DNarrated`). It is shared: a video's
  own helpers go into its own scene file. A bug or a missing feature in `_la3d.py` is reported, not patched in a branch.
- **Colours:** palette of `animations/AUTHORING.md`. Skew lines: line 1 BLUE, line 2 ORANGE, the segment between them
  INK, RED only for wrong. Elimination: plane or row 1 BLUE, 2 ORANGE, 3 RED for the whole video, so wrong answers there
  get an INK cross, never red.
- **Format of the series:** `standalone_videos/README.md`, the owner's review rules in
  `animations/tools/non_essential/codex_video_brief.md`, layout and pacing in `animations/AUTHORING.md`.

## Building in a worktree

Each video is built on its own branch in its own git worktree, because manim's LaTeX cache breaks when two runs share one
`animations/` folder.

- Python: the main checkout's environment, `<main>/animations/.venv/Scripts/python.exe`; no second environment.
- Every local render, layout check or dry run goes through the lock, one at a time on this PC:
  `python tools/non_essential/with_lock.py <python> tools/render_check.py scenes/<file>.py <Scene>`.
- Local renders are short parts at 480p15. Everything longer, and every 1080p60 render, goes to Google Cloud
  (`animations/cloud/README.md`) with `quality=h`, on a `c2d-highcpu-8` with `split=6`, so both videos fit into the
  16 vCPUs. Run names start with `la_skew_` or `la_elim_`.
- A video's branch changes only its folder here, its scene file and its narration JSON. `DECISIONS.md`, READMEs, the
  planner and the ledgers are updated on `main` when the branch is merged.
