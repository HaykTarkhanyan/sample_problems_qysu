# animations/

Manim Community Edition scenes for the course pages. A finished video is copied into
`site/assets/video/` and embedded with `<video>` (see CONVENTIONS.md, "Numerical analysis pages").

## Setup (once)

- `uv sync --python 3.12` in this folder. Pins: `pyproject.toml` (`manim==0.22.1`) and `uv.lock`.
  Manim 0.22 needs Python >= 3.11; the system Python here is 3.10, so uv brings its own 3.12.
- LaTeX for `MathTex`: TeX Live 2025 plus `dvisvgm`, which TeX Live did not include. Installed on
  2026-11-11 from the frozen 2025 archive:
  `tlmgr.bat --repository https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2025/tlnet-final install dvisvgm`
- Armenian text: `Text(..., font="Arial")` (Arial has Armenian glyphs on Windows). Never put Armenian inside
  `MathTex`.
- ffmpeg is not needed separately (Manim encodes through PyAV).

## Scenes

| scene file | class | what it shows | output | duration | size |
|------------|-------|---------------|--------|----------|------|
| `scenes/spline_smoothness.py` | `SplineSmoothness` | linear spline (S' jumps) -> natural cubic spline (S', S'' continuous, S'' = 0 at the ends) | `site/assets/video/spline-smoothness.mp4` (720p30) | 15 s | 490 KB |
| `scenes/cantor_staircase.py` | `CantorStaircase` | probability lecture 13 (#cantor-set, #cantor-fn): the K_n strip loses the middle third of every segment while F_n (uniform on K_n) turns into a staircase, n = 0..6, then the Cantor function C, length (2/3)^n -> 0, \|F_n - C\| <= 2^-n | `site/assets/video/cantor-staircase.mp4` (720p30) | 23 s | 606 KB |
| `scenes/mass_to_cdf.py` | `MassToCdf` | probability lecture 10 (#jumps): a line sweeps over two piles and a density; F(x) = P(xi < x) jumps at the piles (P(xi = 1) = F(1+0) - F(1), lower value at the jump = left-continuous) and has slope p(x) under the density | `site/assets/video/mass-to-cdf.mp4` (720p30) | 23 s | 820 KB |
| `scenes/coin_frequency.py` | `CoinFrequency` | probability lecture 7: mu_n / n for one coin, 12 tosses one by one, then up to n = 10 000 on a log axis; 19 more sequences and the band p +- eps shrinking 0,1 -> 0,05 -> 0,02 (law of large numbers), seed 509 | `site/assets/video/coin-frequency.mp4` (720p30) | 24 s | 1.27 MB |
| `scenes/monotone_limit.py` ... `scenes/darboux.py` (11 files) | `MonotoneLimit` ... `Darboux` | mathematical analysis, Musoyan part 1: monotone limit, nested intervals, Bolzano-Weierstrass, Cauchy criterion, Bolzano-Cauchy (intermediate value), Weierstrass, uniform continuity / Cantor, Borel lemma, Fermat-Rolle, Lagrange-Cauchy, Darboux; silent long-form, the book's proofs plus counterexamples (DECISIONS #30, list in `math_analysis/README.md`, shared helper `scenes/_analysis.py`) | `media/videos/<scene>/720p30/`, not on the site yet | 2-2.7 min each | see `math_analysis/README.md` |
| `scenes/prob_buffon.py`, `scenes/prob_function_density.py`, `scenes/prob_convolution.py` | `ProbBuffon`, `ProbFunctionDensity`, `ProbConvolution` | probability lectures 4 (#buffon), 12 (#functions), 16 (#sums): Buffon's needle as a point of [0, pi] x [0, d/2]; the density of g(xi) through F and the sand picture; convolution as a sweeping line and sliding windows. Silent long-form like the analysis series, list and reasons in `probability/VIDEOS.md`, helper `scenes/_prob.py` | `media/videos/<scene>/`, not on the site yet | see `probability/VIDEOS.md` | |
| `scenes/cantor_staircase_narrated.py` | `CantorStaircaseNarrated` | the Cantor staircase with Armenian narration (6 beats, Gemini TTS voice Sadaltager) and an `.srt` subtitle file; first narrated prototype, not on a page | `media/videos/cantor_staircase_narrated/720p30/` | 76 s | see below |
| `scenes/function_limit_narrated.py` | `FunctionLimitNarrated` | narrated intro to the limit of a function (DECISIONS #32): the eps-delta game on sin x / x (a delta that fails, one that works, eps shrinking), Cauchy's definition, a jump with no limit, Heine's sequences, sin(1/x), one-sided limits; 12 beats, clips levelled with `tools/level_narration.py`; owner's reviews applied 2026-11-28 (three rounds) and 2026-12-04 (quantifier wording, a vs A, gentle wiggles) | `media/videos/function_limit_narrated/` | 4:43 | |
| `scenes/sequence_limit_narrated.py` | `SequenceLimitNarrated` | narrated long video, limit of a sequence (Musoyan 2.1.1-2.1.2): eps-N game, definition linked to the plot, neighbourhoods, four examples with N (example 3 = n/(n+1) -> 1), (-1)^n, sqrt(n), uniqueness step by step; 19 beats; shared plot helpers (dots, band, N marker; `seq_axes(on_axis=True)` puts the n labels on the axis); owner's review 2026-12-04 applied | `media/videos/sequence_limit_narrated/` | 9:37 | |
| `scenes/limit_arithmetic_narrated.py` | `LimitArithmeticNarrated` | narrated long video, properties of limits (Musoyan 2.1.2-2.1.7): a sum of n terms each -> 0 that tends to 1 as the hook, bounded, infinitesimals, the arithmetic theorem, geometric series, indeterminate forms, inequalities, the squeeze theorem; 16 beats; subclasses SequenceLimitNarrated | `media/videos/limit_arithmetic_narrated/` | ~6:00 | |
| `scenes/optim_gradient_narrated.py`, `scenes/optim_golden_brent_narrated.py`, `scenes/optim_coordinate_narrated.py` | `OptimGradientNarrated`, `OptimGoldenBrentNarrated`, `OptimCoordinateNarrated` | English worked solutions for LMU "Optimization in ML" (DECISIONS #36): sheet 1 ex. 1 (gradient), sheet 5 parts a-e (golden ratio, Brent, each beside a repaired run) and f-g (coordinate-wise search); shared helper `scenes/_optim.py`, data from R (`data/`), map in `lmu_optimization/README.md` | `media/videos/optim_*/` | ~6:15, ~7:15, ~3:45 | |
| `scenes/lattice_paths_narrated.py`, `scenes/stars_bars_narrated.py`, `scenes/bounded_solutions_narrated.py` | `LatticePathsNarrated`, `StarsBarsNarrated`, `BoundedSolutionsNarrated` | discrete math counting series (DECISIONS #42, plan and number check in `discrete/videos/`): practice 6 #8 (a path is a word, cut at the checkpoint and multiply, 2450), practice 6 #9 (stars and bars, the 28 placements swept onto the dot triangle), practice 7 #12 (corners cut from the triangle of solutions, 53 vs 55, inclusion-exclusion, 55); predict cards (`_ask` / `_answer` beats with a thinking ring) and one final task each; shared helper `scenes/_discrete.py`; Armenian narration not voiced yet (silent drafts with `NARRATION_DRAFT=1`) | `media/videos/<scene>/` | ~9.5-11 min each | |
| `scenes/friends_strangers_narrated.py`, `scenes/double_zero_narrated.py` | `FriendsStrangersNarrated`, `DoubleZeroNarrated` | discrete videos 4 and 5 (DECISIONS #43; plan `discrete/videos/PLAN_4_5.md` by a Fable agent, Codex review): 6 people with friend/stranger lines (`PeopleGraph` in `_discrete.py`, solid and dashed versions per line switched by stroke opacity), Dirichlet on P's five lines, the 8 inside colourings, the 32 choices of a sixth person, final task 10 people; strings with no two neighbouring zeros (the tree of good strings, f(n) = f(n-1) + f(n-2), 144, the gaps check, 880 as the opposite question, final task a/b/c words); silent drafts | `media/videos/<scene>/` | ~9.3 and ~8.5 min | |
| `scenes/monotone_e_narrated.py` | `MonotoneENarrated` | narrated long video, monotone sequences and e (Musoyan 2.2.1-2.2.3): compound interest hook, theorem 2.1 with sup and the eps-n_0 proof, 5^n/n!, e via the binomial expansion, the faster series; 18 beats; subclasses SequenceLimitNarrated for its helpers | `media/videos/monotone_e_narrated/` | ~6:00 | |

## Narration (DECISIONS #29)

1. Write the beats in `narration/<scene>.hy.json`: `[{"key": "...", "text": "..."}]`, one or two sentences per step
   of the scene, every symbol spelled out in words (the voice reads text, not formulas). Lint the Armenian.
2. `uv run python tools/tts_gemini.py beats narration/<scene>.hy.json media/narration/<scene>/` synthesizes one
   WAV per beat (voice Sadaltager, `gemini-3.8-flash-tts`), reuses unchanged beats, writes `manifest.json` with the
   durations and appends the cost to `tts_ledger.csv` (about $0.01 per 45 s of speech).
3. `uv run python tools/soften_breaths.py media/narration/<scene>/` turns Gemini's inhales down to near-silence
   (DECISIONS #33), then `uv run python tools/level_narration.py media/narration/<scene>/` brings every clip to
   -17 LUFS (#32). Both work in place, keep the lengths, and skip clips already treated, so rerun both after every
   TTS run.
4. In the scene subclass `NarratedScene` (`scenes/narration.py`), set `NARRATION_DIR`, and wrap each step in
   `self.say("key")` ... `self.finish_beat()`. The MP4 gets an AAC track and manim writes an `.srt` next to it.
   `FunctionLimitNarrated` adds `until_phrase("...")`: a visual waits for the point in the clip where the voice
   reaches that phrase, and a phrase missing from the beat's text raises.
   `uv run python tools/non_essential/check_anchors.py scenes/<scene>.py narration/<scene>.hy.json` finds such a
   phrase (and missing or unplayed beats) before any voice or render is paid for.

5. **Batch voice for whole videos** (DECISIONS #45): `uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY
   batch-submit narration/<scene>.hy.json media/narration/<scene>/`, then `... batch-fetch media/narration/<scene>/
   --wait` (half price, minutes in practice; `--force KEY ...` re-voices beats whose text did not change). The voice
   key has no billing, so the batch needs `--key-name GEMINI_API_KEY`, placed before the subcommand. The 100 prisoners
   video (16:41, 12,363 characters) cost $0.10 for all 28 clips and $0.04-0.08 per later round.
6. **Listen for swallowed words.** Gemini drops letters in long words in the middle of a sentence («պարտվում» came
   out «պարտում», «սպառվեն» «պարվեն», «արկղ» was swallowed in «միայն հիսուն արկղ և պետք է գտնի»). After every
   TTS run: `uv run python tools/non_essential/transcribe_check.py narration/<scene>.hy.json media/narration/<scene>/
   --keys <changed beats>` (~$0.001 a clip) lists script words the transcript lacks. It normalises small slips and
   Gemini's safety filter refuses some clips (prisoners, guards), so name those spots to the owner for a listen.
   Fix by rewording so the word ends its sentence (where the voice slows down), then re-voice with `--force`.

What the owner corrected in the narration of the 100 prisoners video (notes N1-N27 on draft 2, D1-D13 on draft 4,
in `standalone_videos/prisoners_100/reviews/`), as rules for the next videos:
- The hook states the whole problem with its stakes in the first 20-30 seconds, then the surprise; teasers only after.
- Read long numbers the way a person reads them aloud: «զրո ամբողջ, զրո, զրո, զրո, և այդպես քսանութ հատ զրո, հետո
  յոթանասունինը տոկոս է». Count digits in the unit you say: as a percent, 2^-100 has 28 zeros after the point, as a
  probability 30.
- Say the small arithmetic step instead of skipping it: 50/100 = 1/2; "divided by all 100! arrangements" before
  1/60; 4! = 24 before "24 arrangements"; the integral as ∫ 1/x dx.
- Do not explain the same thing twice (the zeros were explained in the hook and again in the next beat).
- A hard step is shown first on one small concrete case (one arrangement of 4 boxes before all 24).
- After a question or a claim the viewer should test ("find the mistake"), give them silence: end the beat there and
  let `ring()` run 3 s before the answer beat (`until_phrase` cannot insert silence inside one clip).
- Claims about history and people: check a source and keep its nuance (the problem's authors guessed "the chance goes
  to 0" before they knew the cycle strategy, not after).
- Wording the owner fixed is recorded in the style guide (OWNER_ANSWERS A97-A109): «Դադար տվեք և մտածեք»,
  «ինֆորմատիկայի մասնագետ», «լոգարիթմ երկու», «գրեթե երբեք», «ազատ կարձակվեն», «Որոշ մանրամասներ», «նույն ցիկլի
  վրա», a capital «Ձեր» on screen.

Videos written by Codex: `tools/non_essential/codex_video_prompt.py <key>` prepares the session (brief, topic, book
pages, the `codex exec` command); the topics are in `tools/non_essential/codex_video_topics.toml`, in book order.

The key is read from `~/OneDrive/Desktop/00_notes/.secrets/api_keys.env` (`GEMINI_API_KEY_VOICE` by default). One key
allows about 90 TTS calls a day (measured 2026-11-28; the first test on 2026-11-24 stopped after about 10, which is no
longer the limit), resetting around 09:00. When it runs out the script stops with a clear error instead of waiting, and
`--key-name GEMINI_API_KEY` uses the second key.

## Render

From this folder (uses one core; measured on 2026-11-24: 15-25 s of 720p30 video took 16-75 s to render, the
earlier figure of about 100 s did not reproduce):

```bash
uv run manim -qm --disable_caching scenes/spline_smoothness.py SplineSmoothness
cp media/videos/spline_smoothness/720p30/SplineSmoothness.mp4 ../site/assets/video/spline-smoothness.mp4
```

**Fast path for a long video (DECISIONS #35):** render it on a GCP VM in parallel chunks with
`tools/split_render.py`: `cloud/gce_render.sh` with metadata `split=6` on an `n2-custom-8-16384` (gcp-compute skill
for the launch). A narrated scene also needs its clips in the bucket as `<out>/narration.tar.gz`
(`tar --force-local -czf narration.tar.gz -C animations media/narration/<scene>`). Measured 2026-12-04: the 9:37
sequence video in 9.5 min door to door (render 301 s) against about 23 min on the laptop, for about $0.05 of trial
credit. Splitting on the laptop itself is slower than one plain render (see the split tool's docstring).

Preview a single frame quickly with `-ql -s` (last frame as PNG, ~20 s). `media/` and `.venv/` are gitignored.
For a moment in the middle, render with `-ql` and pull frames from the MP4 with PyAV (installed with manim):
decode with `av.open(path).decode(video=0)`, take the first frame with `frame.pts * stream.time_base >= t`, and
save it with `frame.to_image().save("f.png")`.

## Gotchas

- `Axes.plot()` smooths the curve, so a piecewise-linear function (S'' of a cubic spline) gets rounded
  corners. Draw it with `plot_line_graph(xs, ys, add_vertex_dots=False)["line_graph"]` instead.
- Colours: the video background is dark (`#1b2430`) in both site themes; use the lighter versions of the
  site's blue / red / orange defined at the top of the scene file.
- `Transform` between two different `MathTex` strings (`n=1` -> `n=2`, `0{,}67` -> `0{,}44`) shows garbled
  half-glyphs mid-way. Cross-fade numbers with `FadeTransform(old, new, stretch=False)` and keep the new object
  (`old = new`): `FadeTransform` puts the target, not the source, into the scene.
- `Integer` / `DecimalNumber` group thousands with a comma by default (`10,000`), which reads as a decimal comma
  on these pages. Pass `group_with_commas=False`.
- An `always_redraw` mobject is rebuilt every frame: set its z-index inside the function that builds it
  (`coin_frequency.py` keeps the eps band behind the paths this way; a call outside the function was not tested).
