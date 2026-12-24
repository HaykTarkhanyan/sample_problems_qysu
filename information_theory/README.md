# information_theory/

Two narrated Armenian videos on information theory, started 2026-12-23. Same kind of project as `linear_algebra/`: a
showcase of what animation can add to Ashot Harutyunyan's course (YSU, ASDS master's, spring 2026). They do not replace
his lectures, and a good idea of our own stays even where his slides do it differently.

| folder | video | source of the numbers |
|--------|-------|-----------------------|
| `typical/` | the most likely report is one you will never see (typical sequences, entropy, compression) | his example of 10 patients with p = 0,1: deck `L-11`, slide 20; the theory: slides 3-19 |
| `evidence/` | can evidence make a judge less certain? (conditional entropy, mutual information) | his exercise, deck `L-5`, slide 15 ("Compute all possible entropies (how many?)"), and his example on slide 41 |

**Status (24 Dec 2026):** both are voiced and rendered at 1080p60 (owner: "pls voice info theory and use batch requests"): `typical/` 10:23,
`evidence/` 10:41. The files are on this PC only, in the gitignored `animations/media/it_final/` (MP4, one SRT per beat and one per sentence);
page with both: `animations/media/review/2026-12-24_info_theory_voiced.html`. The owner had not watched the full videos before the voice, so
notes may still come; the open wordings are on `animations/media/review/2026-12-24_1_information_theory.html`. `evidence/` is on umath since
24 Dec, Unlisted, after the owner watched it: https://youtu.be/0VQeP4J-KQY (DECISIONS #54, text in `animations/youtube/evidence.txt`).

**Source:** his slides, local only: `C:\Users\hayk_\OneDrive\Desktop\misc\YSU OpenCourseWare\info\slides\Lecture Slides\`
(`InformationTheory-ASDS-2026-L-5-posted.pdf`, 82 pages; `...-L-11-posted.pdf`, 100 pages; `...-ChannelCapacity-L-13-end-posted.pdf`,
78 pages, slides 11-14 for the number of sequences; page = slide number). Their text layer loses most formulas, so look at
the page image (`pdftoppm -f P -l P -r 100 -png`). `evidence/` belongs to his recorded lessons Դաս 2-3, `typical/` to Դաս 5
(the full map is in another repo of the owner: timestamp_generation_agentic, `_knowledge/info_theory/slides_map.md`).

Each folder has a `BRIEF.md` (story, data and claims), later the script `PLAN.md`, `check_numbers.py` (every number on
screen or in the voice) and `reviews/`.

## Rules for both videos

- **All in Armenian:** voice, words on screen, subtitles, end card. Formulas and letters such as H(X), I(X;Y), n, k stay.
- **His notation:** X, Y, H(X), H(X|Y), I(X;Y); logarithms to base 2, the unit is the bit («բիթ»). Decimal comma on screen.
- **His words** (from the titles and chapters of his lessons): էնտրոպիա, անորոշություն, պայմանական էնտրոպիա, փոխադարձ
  ինֆորմացիա, տիպական / ոչ տիպական հաջորդականություն, տվյալների սեղմում, մեծ թվերի օրենք.
- **Quality before speed.** 1080p at 60 fps, slow continuous moves, no jumps. The picture and its number change together.
  Review in motion (dense frames around every move), not only the settled frames.
- **Gates, in this order:** test shot (20-30 s, 1080p60) approved by the owner; script, narration and silent draft approved
  by the owner; only then the paid voice.
- **Words decided by the owner (23 Dec 2026):** "surprise" in bits = «զարմանք» (both videos), the report = «հաշվետվություն»,
  evidence = «վկայություն» (not «ապացույց»), the culprit = «մեղավոր». Still open: the label "what we get", the word for the
  short binary strings, the title of `typical/`.
- **Both videos show the same entropy curve:** ORANGE with a soft glow. The proportions follow each video's own layout, as in
  the two approved test shots (`typical/`: wide and flat, with room for the line above; `evidence/`: tall, so that the gap
  under it can be seen). In `typical/` a line touches it from above; in `evidence/` a segment hangs below it.
- **Colours:** palette of `animations/AUTHORING.md`; one colour is one object for the whole video (see each brief). RED is an
  object in both, so wrong answers get an INK cross, never red.
- **Format of the series:** `standalone_videos/README.md`, the owner's review rules in
  `animations/tools/non_essential/codex_video_brief.md`, layout and pacing in `animations/AUTHORING.md`.
- **Lessons of the last two videos:** cue times come from the pauses in the recording
  (`_learnings/2026-12-22-2000_*`); never swap submobjects during an animation (`_learnings/2026-12-22-2001_*`).

## Building in a worktree

As in `linear_algebra/README.md`, section "Building in a worktree": the main checkout's Python, every local render through
`tools/non_essential/with_lock.py`, long or 1080p60 renders on Google Cloud (`c2d-highcpu-8`, `split=6`, `quality=h`). Run
names start with `it_typ_` or `it_evi_`. A video's branch changes only its folder here, its scene files and its narration
JSON; everything else is updated on `main` when the branch is merged.
