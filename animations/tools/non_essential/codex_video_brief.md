You are writing one narrated teaching video for a first-year mathematical analysis course at Yerevan State University. The videos are Manim Community 0.22.1 scenes with Armenian narration (Gemini TTS, one clip per "beat"), built on V. Musoyan's textbook «Մաթեմատիկական անալիզ», part 1. The attached images are the book's pages for your topic (the PDF's text layer is broken; read the images). The repository is the current directory; the animation project is `animations/`.

## Study these first (they define the format and the quality bar)
- `animations/AUTHORING.md` (house style, palette, fonts, layout rules, gotchas) and the "Narration" section of `animations/README.md`.
- `animations/scenes/narration.py`: `NarratedScene` with `beat(key)`, `until(frac)`, `until_phrase(phrase)` (a visual waits for the moment in the clip where the voice reaches that phrase; a phrase missing from the beat text raises), `finish_beat()`.
- Finished narrated videos to imitate (structure, helpers, pacing, how visuals are synced): `animations/scenes/sequence_limit_narrated.py` (the shared helpers: `seq_axes`, `dots` with judged colouring, `band`, `band_labels`, `n_marker`, `n_read`, `glow`, `zigzag`, `fade_all`, the module functions `ctex`, `dec`, `fails`, `smallest_n`), `animations/scenes/monotone_e_narrated.py`, `animations/scenes/limit_arithmetic_narrated.py`, `animations/scenes/bolzano_weierstrass_narrated.py` (all subclass `SequenceLimitNarrated` to reuse its helpers), and `animations/scenes/function_limit_narrated.py` (function-limit helpers: `sinc_axes`, `band`, `window`, `judged`, `gaps`, the eps-delta game, the Cauchy definition built piece by piece and linked to the plot).
- Their narration files in `animations/narration/` (`sequence_limit.hy.json`, `monotone_e.hy.json`, `limit_arithmetic.hy.json`, `bolzano_weierstrass.hy.json`, `function_limit.hy.json`): the tone, sentence length, how symbols are spoken.
- The Armenian style guide: `~/.claude/skills/armenian-style-guide/SKILL.md` (in the user's home folder) and the files it points to, especially `references/OWNER_ANSWERS.md` (A1-A83) and `references/glossary_Apr.csv` (grep every term). Lint: `python ~/.claude/skills/armenian-style-guide/scripts/lint_armenian.py --style <file>`.

## What to create (only these two files)
1. `animations/narration/<key>.hy.json`: a JSON list of beats `{"key": "...", "text": "..."}`, 15-20 beats, about 4000-5200 characters in total (the voice speaks ~700 characters per minute; target video length 6-8 minutes). Each beat is one step of the explanation, 1-4 sentences.
2. `animations/scenes/<key>_narrated.py`: one scene class (name given below) that subclasses `SequenceLimitNarrated` (or `FunctionLimitNarrated` / `NarratedScene` + `HouseScene` if that fits better), sets `NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "<key>"`, and plays every beat with `self.beat("key")` ... `self.finish_beat()`. Module docstring in the style of the examples (what it shows, the run steps, length).

## The owner's rules (from three review rounds of the first narrated video; follow every one)
1. Every picture appears when the voice names it: call `self.until_phrase("...")` with a phrase copied verbatim from that beat's text before showing the element the phrase describes. Pass phrases as string literals directly to `until_phrase(...)` (not via tuples or loops), so they can be checked. Nothing appears long before its explanation, and no beat opens with an empty or near-empty screen for more than ~2 s (show the axes, the formula or the previous picture from the first words).
2. When the voice first says "within eps of a", "delta-distance from 0", "from index N on", show it at that moment: measuring arrows of length eps / delta, the band, the window, the N line with the shaded region n > N.
3. Searches are shown as searches: when eps shrinks, the old N (or delta) first fails visibly (escaping terms or curve pieces turn thick red with a glow, the readout turns red), then the new N (delta) moves until it works.
4. Formal definitions and theorem statements are built piece by piece as the voice reads them, with a frame moving over the active piece and short glosses under whole pieces («ամեն», «գոյություն ունի», «եթե», «ապա»), and each piece lights up its part of the plot (band, window/N line, region, the terms or curve inside).
5. When something has no limit or a statement fails, ask aloud whether any candidate works and show why none does (sweep the candidate, measure widths/distances with arrows).
6. Sequences: name the first terms in order (x_1, x_2, ... or n_1, n_2, ...), make convergence visible (arrows towards the limit, the band).
7. Labels at their true heights (no axis label floating above its point); tick labels never on a curve; the right-hand panel (x ≈ 5.35) must not collide with axis-end labels ("n", band labels, line labels); keep 0.3 units of margin; use `fit()` for wide formulas.
8. Emphasis must be clearly visible: use Circumscribe, Wiggle (often), Indicate on the element the voice is talking about.
9. Colours: eps and bands orange, delta / N / the sequence or function blue, failing parts red (thick, with a glow); only the palette BG, INK, MUTED, BLUE, RED, ORANGE.
10. The closing beat shows a takeaway card in the plot's colours, parts emphasised as they are named; the card stays on the last frame (do not fade after the last step; compare steps by index, not with `is` on bound methods).
11. Wording decided by the owner: "differs by less than eps" = «էպսիլոնից ավելի փոքր չափով» (never «պակաս»), distances «դելտայից փոքր հեռավորության վրա» (A82); the existence of a limit = «գոյություն ունի / գոյություն չունի» (A83; not «սահման չկա», «սահման չունի»); the title is a complete phrase. Theorem and section numbers are read with «կետ»: "theorem 2.3" = «թեորեմ երկու կետ երեք», never «երկու ամբողջ երեք» (that reads a decimal).
12. Mathematics: follow the book's definitions, theorem numbers, proofs and examples; compute every number shown or spoken (run Python in a temporary directory outside the repository) and say in the final message how you checked each.

## Narration rules
- Eastern Armenian, the course's register; the viewer is addressed in the plural («Վերցնենք», «Նայեք»). Symbols are spoken in words: «էպսիլոն», «դելտա», «մեծ էն» (N), «էն զրո» (n_0), «ա կետ», «էն-ի սինուսը»; "n-th" = «էներորդ»; numbers in words where they are read. No Latin letters in the narration text.
- Never use «անընդհատ» to mean "constantly" (it means "continuous" here).
- Run the lint on the extracted narration text (all beats, one per paragraph, in a temp .txt outside the repo) and on the scene file; 0 errors; apply house-style hints in new text.

## Code rules and known gotchas
- Python 3.12 via `uv run` from `animations/`. Check: `uv run python -m py_compile scenes/<key>_narrated.py`.
- Anchor check (must report 0 problems): `uv run python tools/non_essential/check_anchors.py scenes/<key>_narrated.py narration/<key>.hy.json`.
- Armenian text only through `label()` (Arial); never inside MathTex. Decimal commas in formulas (`dec()`, `0{,}5`).
- In manim 0.22.1 `MathTex(..., substrings_to_isolate=...)` does NOT split the formula: colour parts by passing explicit parts (`MathTex(r"\forall", r"\varepsilon", ...)`) or use `ctex()` (never put an isolated `\varepsilon` or `N` inside `\frac{...}` with `ctex`). `set_color_by_tex` does not exist on one part of a MathTex.
- `always_redraw` readouts: quantise the shown value (`step()` / rounding) so a sweep compiles few LaTeX strings. Indicate/Wiggle on an `always_redraw` mobject has no effect: animate a static copy or use Circumscribe.
- Text glyphs: Arial may lack symbols like ✓; use MathTex (`\checkmark`).
- Do not render, do not run TTS or any paid API, do not run git, do not create or edit any other file (no README, DECISIONS, narration.py, other scenes). A render needs the narration manifest that does not exist yet; the owner's assistant will synthesize the voice and render after you finish.

## Final message
List: the file names; the beats (key, one-line content, the anchor phrases); character count; lint results (narration and scene); py_compile and anchor-check results; every number shown or spoken and how you computed it; any wording you are unsure about (as questions); anything you could not do.

## Your video
