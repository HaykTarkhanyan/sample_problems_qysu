# Two manim renders at once on the laptop are slower than one, though each uses ~1.5 cores

**Symptom.** `tools/split_render.py` rendered FunctionLimitNarrated (4:43, 1080p30) in 2 parallel chunks: 844 s in
total, against 589 s for a plain `render_check.py` render of the same scene earlier the same night.

**Measured.**

| part | plain render | as a chunk, next to the other chunk |
|---|---|---|
| animations 0-75 | 426 s | 697 s |
| animations 76-131 | 144 s | 440 s (includes ~60 s of start-up and skipping) |

A single render's process, sampled with `Get-Process` over 20 s in steady state: 1.5 cores (121 s of CPU in about
135 s of wall clock since start). x264 encodes in a thread of its own; manim's Cairo drawing is single-threaded.

**Disproven.** "A manim render uses one core, so K chunks take 1/K of the time": on this 4-core i7-1165G7 two renders
need only about 3 of the 8 threads, yet each ran 1.6-2.6x slower.

**Likely cause, not measured.** The laptop's power limit (15-28 W) drops the clock when two renders run, so the total
throughput hardly grows. Clock speed under load was not logged.

**Also seen.** The work estimate per animation (frames of moving animations) was far off: the eps-delta game beats
redraw much more per frame. Chunks now default to 3 per process, so a process that finishes early takes the next.
Copying `media/Tex` and `media/texts` (about 5000 small files, 28 MB) took about 40 s on Windows.

**Correctness held.** All 8497 frames bit-identical to the plain render (`ffmpeg -f framemd5`), the same .srt, audio a
constant 21 ms later at start, middle and end (AAC's 1024-sample encoder delay at 48 kHz).

**Consequence.** Do not split on the laptop. Test it on a VM before relying on it (DECISIONS #35).
