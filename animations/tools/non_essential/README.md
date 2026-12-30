# animations/tools/non_essential

Maintained and reusable, but not needed to build the videos. Run everything from `animations/` with `uv run python`.

| file | what it does and when you would use it again |
|---|---|
| `check_anchors.py` | Checks a narrated scene against its narration file: every `self.beat("key")` exists, every beat is played, every `until_phrase("...")` occurs verbatim in its beat. A phrase whose first place lies inside another word is a problem too; one that stands twice or lies before the anchor above it gets a warning (since 2026-12-24). Run it after writing or editing a narration or scene, before paying for voice or a render (a missing phrase raises mid-render). |
| `layout_check.py` | Runs a `HouseScene` with every animation skipped (no render, no voice) and with the overlap checks of `scenes/_template.py` switched on: two texts overlapping, a line through a text, a line entering a frame around a text, plus content off the frame. Lists each finding with its time and beat; with `--video` it adds sheets with the frame of every finding (both boxes outlined) and the last frame of every beat. Run it before the first render of a video and after every round of changes (AUTHORING.md, "Layout"). Added 2026-12-12 after the 100 prisoners drafts, where 10 of the owner's 40 notes were layout. |
| `with_lock.py` | Runs one heavy command at a time on this PC, also across git worktrees and Claude agents: waits for its turn on a lock file, runs the command, passes its exit code on. Every local render of an agent goes through it (`linear_algebra/README.md`). Added 2026-12-22, when two agents built two videos at once on 16 GB of RAM. |
| `still_stretches.py` | Lists where the picture of a rendered video stands still for 6 s or more while the voice goes on, with the beat; beats with a thinking pause are left out. Run it on every full draft (on the render bench, about 45 s). Added 2026-12-24: 21 drafts had between 13 and 172 s; the three highest got one more round. |
| `cue_check.py` | With the real voice: does every picture come with its words (0.3 s before)? Runs any narrated scene without pictures and takes the word times from the pauses of the clips; also beats that run over their clip. Run it before the first voiced render. Added 2026-12-24 from the two checks of the linear algebra videos. |
| `short_review.py` | Review page for one video (upright shorts; `--wide` for 16:9): the video in full quality, the script beside it with clickable times, a line for general comments, open questions. For every draft; about a second. Added 2026-12-30. |
| `sentence_srt.py` | Subtitles with one entry per sentence (at most 90 characters) for a voiced video: beat starts from the render's `.srt`, sentence times from the pauses of the clips. A long sentence without a comma, «և», «որ» or «կամ» stops it: name the cut with `--cut "words"`. Moved here from `linear_algebra/skew_lines/` on 2026-12-24. |
| `transcribe_check.py` | Asks Gemini (gemini-3.8-flash, ~$0.001 a clip, rows in `animations/gemini_ledger.csv`) to transcribe the TTS clips and lists, per beat, script words not heard and heard words not in the script. Catches gross glitches; it normalises small mispronunciations and Gemini's safety filter blocks some clips (prisoners, guards), so a listen is still needed for those. Added 2026-12-11 after the owner heard «պարվեն» for «սպառվեն» in the 100 prisoners draft; ported from ughegh_amprop. |
| `codex_video_prompt.py` | Prepares one Codex session that writes a narrated video: brief + topic into a prompt file, the book pages rendered at 140 dpi, and the exact `codex exec` command. `--list` shows which topics already have a scene. Use it to continue the series with Codex. |
| `codex_video_brief.md` | The brief every Codex video session gets: what to study, the two files to write, the owner's twelve review rules (from three review rounds of `FunctionLimitNarrated`), narration rules, manim gotchas, what to report. Edit it when the owner adds a rule, so every later session gets it. |
| `codex_video_topics.toml` | The topics in book order, one `[[topic]]` each (key, scene class, PDF pages, the topic text). Add the next topic at the end. |
| `make_yt_thumbnail.py` | A 1280x720 YouTube thumbnail for a narrated video: series, topic and subtitle on the video's background at the top, a strip of the plot from one frame below (`--crop`), Mardoto font as on umath. Use it for every new upload to the «Մաթեմատիկական անալիզ՝ անիմացիաներով» playlist (DECISIONS #37); about 1 s. |
| `draft_narration.py` | Builds `media/narration_draft/<key>/` from a narration JSON: the real clip where the beat's text is unchanged, a silent clip of estimated length (measured characters per second) elsewhere. Render with `NARRATION_DRAFT=1` to check a scene's layout before or between voice runs (keys out of quota, text still changing). Well under a second. |
| `caption_draft.py` | Adds the narration as captions in a band under a silent draft (sentences timed by their length inside each beat of the .srt), so the owner can review wording and pacing before any voice run. Re-run for every silent draft that goes to the owner. |
| `optim_sheet5_data.R` | Writes the exact data of LMU optimization sheet 5 (R `set.seed(123)`, which numpy cannot reproduce) to `data/optim_sheet5_svm.csv` and the evaluation trace of R's `optimize()` to `data/optim_sheet5_optimize_trace.csv`; prints the official golden-ratio result. Rerun only if the data or the `optimize()` comparison change (`Rscript`, about 1 s). |
| `optim_check.py` | Checks the Python port of sheet 5's official R code (`scenes/_optim.py`) against the 10 numbers printed in the solution, and prints every number the optimization videos use: exact minimisers (piecewise-quadratic line search, confirmed by a QP), repaired runs, exact coordinate descent. Rerun after any change to `_optim.py` (about 3 s). |

## History

- 2026-12-04: `make_yt_thumbnail.py` added for the first two uploads to umath (DECISIONS #37).

- 2026-12-05: `draft_narration.py` added when both voice keys ran out mid-revision (DECISIONS #39; it also serves the
  silent-draft plan of #38).

- 2026-12-04: `optim_sheet5_data.R` and `optim_check.py` added for the English LMU optimization videos (DECISIONS #36).
- 2026-12-12: `caption_draft.py` added for the Penney's game draft (the owner reviews before the voice is paid for).

- 2026-11-28: moved here from the session scratchpad, where they were written while 11 videos (2.2.4 to 4.1.7)
  were written by Codex. The scratchpad versions had absolute paths; these use paths relative to the repo and
  `~/.claude/skills/...` for the style guide. `codex_video_topics.toml` holds the exact topic texts those 11
  sessions got. Owner's rule: anything potentially reusable goes into the repo so it is not lost.
