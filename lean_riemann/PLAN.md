# Video: how a proof can be checked before people fully understand it (Lean and the Riemann hypothesis)

Design for a ~10 min narrated Manim video, written 2026-12-04 with Hayk (a session started in `ughegh_amprop`, moved
here because this repo has the Manim pipeline: "that folder is more suitable"). Facts and sources:
`../_knowledge/lean_riemann_facts.md`. Codex reviewed the first version the same day (`CODEX_REVIEW.md`, 25 findings,
all checked against the sources and the code and applied; see the last section). Status: **design, waiting for Hayk's
approval**; nothing built yet.

## Intent

On 20 Nov 2026 Levent Alpöge, who works at Anthropic, released with Claude (Anthropic's model) a proof of the Riemann
hypothesis as 17.4 million lines of Lean and no paper. He wrote that he has not mastered the mathematics around it.
Partial human guides appeared within a week, but no complete, independently understood account exists yet. Still,
the Lean community stated "full confidence" a day after the release. The video answers: **how can anyone be sure?**
The answer is mostly an explanation of Lean, a program that checks a formal proof step by step, and of the other
things people still have to check: what the statement means and which axioms the proof rests on.

Hayk's brief (Q1): ~10 min; quickly what happened, then why RH matters without assuming much maths, why we are sure it
is right and what changes, "but mostly just explain lean".

## Goals, non-goals, anti-goals

- **Goals:** a viewer with school maths understands (1) what RH says and why people cared, (2) what Lean checks and why
  a proof too big to read can still be checked, (3) exactly what is trusted, what is checked by people, and what is
  still open.
- **Non-goals:** the mathematics of the proof itself; teaching Lean programming; the analytic continuation of zeta.
- **Anti-goals:**
  - hype ("AI solved maths", "mathematicians are finished");
  - saying it is peer-reviewed or that the prize was given; the Clay prize has its own process (publication, two years
    after publication, general acceptance);
  - "nobody understands any of it" (partial guides exist);
  - Lean as a truth machine: Lean checks whether this proof establishes this statement; a rejected proof does not show
    the statement is false;
  - "the kernel is the only thing to trust";
  - an advert for Anthropic: Alpöge's employer is said on screen, Claude's part is attributed to the authors, and the
    verdicts come from outside voices (Lean FRO, Buzzard, Sutherland, Tao, Maynard, Radziwill's criticism);
  - "RH breaks encryption" (no source); "primes become regular" (RH bounds the total drift, not the gaps);
  - a formula or a term left unexplained.

## Constraints

- **No paid calls yet** (Hayk, Q3: "dont spend money now"): no TTS, no cloud render. First a silent draft with the
  narration text on screen (see "Draft mode").
- Final voice: TTS only (Q3), Gemini Sadaltager through `tools/tts_gemini.py`, then `soften_breaths.py` and
  `level_narration.py`.
- Manim 0.22.1 in `animations/`, house style `animations/AUTHORING.md` (palette BG / INK / MUTED / BLUE / RED / ORANGE
  only, Arial, layout, `HouseScene`), `NarratedScene`. Colours: BLUE = accepted / checked, RED = rejected, ORANGE =
  open or pending; no green anywhere.
- Renders: serial `-ql` (480p15) previews and a `-qm` (720p30) final on the laptop, or the GCP split render later.
  `render_check.py` has a fixed 1.5 MB budget for 720p (AUTHORING.md is for short page videos): give it a configurable
  size budget for this video and keep the strict layout checks.
- Add `mpmath` to `animations/pyproject.toml` (pinned with `==`, locked with uv) for the zeros and the prime-count
  curves; compute the data once, outside per-frame updaters.
- Armenian everywhere the viewer sees or hears it, through the `armenian-style-guide` skill and its lint, 0 errors.
- **Length:** the voice speaks 12.0 characters a second (measured on the 10 manifests in `animations/media/narration/`:
  11.5-12.5). Budget: **6,800 characters ≈ 9:27 of speech + 24 × 0.35 s beat padding ≈ 9:35, leaving ~25 s for holds**.
  Sections: hook 0:25, what happened 0:55, RH 2:00, Lean 4:00, verification 2:10, close 0:30.
- Every number on screen or in the voice is in the fact sheet with its source; [V] items are checked first or left out.

## Approaches (Q2, Hayk chose A)

- **A. All Manim, on this repo's narrated pipeline (chosen).** Maths and Lean code are Manim's strengths; the pipeline
  already made 4-10 min narrated videos with this voice. Cost: subtitles as an `.srt`, not burned-in captions.
- B. The `ughegh_amprop/03_shorts` Remotion pipeline with Manim clips for the maths: two toolchains, each clip timed
  to the voice by hand.
- C. All Remotion: the maths drawn by hand in SVG; weak for this topic.

## Decided by Hayk

- Q1: ~10 min; what happened (short), why RH matters (no maths assumed), why we are sure, what changes; most time on
  Lean. Q2: all Manim. Q3: TTS for the final; a draft with text on screen or no text first; no spending now.
- Location: this repo (scene in `animations/`, plan and notes in `lean_riemann/`).

## The beats (my proposal)

Key `lean_riemann`, class `LeanRiemannNarrated`. Character budgets are targets.

| # | key | content | visual | chars |
|---|-----|---------|--------|-------|
| | **hook (0:25)** | | | |
| 1 | hook | a proof of RH released as 17 million lines; its author says he has not mastered it; the checkers say "full confidence". How? | code lines racing, a counter to 17,374,215; the FRO quote card | 280 |
| | **what happened (0:55)** | | | |
| 2 | release | Alpöge, who works at Anthropic, the company that makes Claude, with Claude, 6 Oct to 16 Nov; 175,187 files; only Lean, no paper (his "250,000+ pages" joke); by the authors' account Claude did much of the final work | a timeline; a file counter; a page stack that topples | 380 |
| 3 | status | Lean FRO statement the next day; Tao and Maynard; Radziwill: the symbols are valid, but "why?" is not answered; partial human guides already exist; no complete journal account yet; Clay: understanding will be "arduous", the prize has its own process | quote cards; a status list, open items ORANGE | 300 |
| | **why RH matters (2:00)** | | | |
| 4 | primes | primes: the building blocks; they look random | a 1-100 grid, primes lighting up | 220 |
| 5 | counting | how many primes below x? a smooth estimate (named li(x) on screen) follows the count, with drift | the prime staircase against li(x) | 300 |
| 6 | riemann | Riemann's 9-page paper (1859, his only one on number theory): a function takes an input and gives an output; a zero is an input with output 0; here an input has two coordinates, so it is a point; zeta's zeros make the drift | the staircase rebuilt by adding one wave per zero (mpmath) | 330 |
| 7 | line | RH: all the zeros of this kind (the ones at -2, -4, -6 excluded) have first coordinate ½; the dots are inputs, not primes; computers checked trillions; checking is not proving | the strip with ½ marked, zeros on the line, a counter | 320 |
| 8 | stakes | RH puts a strong ceiling on how far the count can drift from li(x) (it does not make the gaps regular); results proved "if RH is true", e.g. Schoenfeld's bound (1976); Millennium Prize | the allowed error envelope around li(x); a Schoenfeld card stamped «եթե» | 270 |
| | **Lean (4:00)** | | | |
| 9 | proof | a proof: a chain of small steps, each following by the rules | a chain of steps | 220 |
| 10 | errors | people miss broken links: Wiles 1993 (gap found through Katz's questions, fixed 1994); Kepler, referees "99% certain" (2003) | a cracked link; a 99% gauge | 350 |
| 11 | lean | Lean: a statement is written as code, so is its proof, and the computer checks every step (de Moura, Microsoft Research, 2013; Lean 4, 2021) | an editor window | 300 |
| 12 | tiny | `2 + 2 = 4` with `rfl`: this proof accepted; with 5: this proof rejected (a failed proof does not show a statement false); `n + 0 = n` for every n, without listing numbers | real code and messages; BLUE / RED labels "this proof accepted / rejected" | 330 |
| 13 | sorry | `example : 2 + 2 = 5 := by sorry` compiles, with only a warning: `sorry` means "trust me"; so compiling is not enough: the final theorem's dependencies are searched for `sorryAx` and any unapproved axiom | the warning, a "compiled" note in MUTED, then the axiom report with `sorryAx` in RED | 300 |
| 14 | tactics | people (or an AI) write big steps; Lean expands them into tiny ones; the kernel checks the tiny ones | one line fanning out into a tree, a funnel into a small box | 330 |
| 15 | kernel | the kernel checks the formal derivation; it is small, so people can inspect it, and separately written checkers guard against a bug in one of them (de Bruijn); what the statement means and which axioms are used are checked as well | a 17M-line tower beside a small box; two more boxes | 300 |
| 16 | mathlib | Mathlib: 297,871 theorems, 772 contributors; the RH statement was there before this proof (file by David Loeffler, 2023); read clause by clause | library shelves; the definition, reformatted (below), clause by clause | 330 |
| 17 | ai | an AI can be confidently wrong; Lean does not care who wrote a step; that is why the proof came as Lean, not prose | a writer producing lines, the kernel passing BLUE and stopping RED | 320 |
| | **why we are sure (2:10)** | | | |
| 18 | four | Buzzard's four questions: does the formal statement say what mathematicians mean? does it compile? does it prove exactly the trusted statement? does it exploit a kernel bug? | a four-row checklist | 260 |
| 19 | meaning | the trick it guards against: redefine "prime" to mean "equal to 2", then "every prime equals 2" is proved; matching names or printed text is not enough; the comparison checks the meanings, against a file that imports only Mathlib | the fake proof; trusted statement + definitions -> comparison <- submitted theorem + definitions | 300 |
| 20 | statement | the human part: ζ has no value at 1, but Mathlib's ζ is defined on all inputs, so it carries a conventional one there, about -0.98; were it 0, a carelessly written statement would be false; hence `s ≠ 1` | the definition with `s ≠ 1` highlighted; ζ(1) on a number line | 330 |
| 21 | checkers | different checkers, by different people, in different languages, all accept; one single-threaded check with default settings took about 48 hours and 82.6 GiB of RAM; only the three standard axioms, no assumed RH, no unfinished lemmas | checker boxes turning BLUE one by one; the card "standard foundations only" | 340 |
| 22 | open | known: this formal statement has a checked formal proof; still open: a complete human account and the "why"; Alpöge expects big simplifications, Maynard calls one part "remarkably simple" | two columns | 330 |
| | **what changes (0:30)** | | | |
| 23 | changes | results whose only remaining assumption was RH, like Schoenfeld's bound, now hold; turning the proof's ideas into new methods takes more work; the proof was already rewritten in two shorter editions (477,124 and 112,827 lines, 25 Nov) | the «եթե» stamp leaving the Schoenfeld card; two bars branching from the original | 250 |
| 24 | close | takeaway: Lean checks whether this formal proof establishes this formal statement; "why is it true?" is still ours | the takeaway card stays | 110 |

Total 6,800 characters.

## Draft mode (silent, free)

So the whole video can be watched before any voice is paid for:

- `animations/tools/draft_manifest.py narration/<key>.hy.json media/narration/<key>/` writes a manifest in the shape of
  `tts_gemini.py`'s, with `"draft": true` at the top, `"seconds" = len(text) / 12.0` and no audio file per beat. It
  refuses to overwrite a manifest that has audio files.
- `NarratedScene`: a beat without a file is allowed only when the manifest says `"draft": true`; in a final manifest a
  missing file stays an error. `say()` still returns at once. In draft mode it builds the beat's caption cues up front
  (sentences split at `։` followed by whitespace, keeping the punctuation and the character offsets; `՞` is part of a
  word; a long sentence is split again at word boundaries), pre-wrapped with measured Arial widths at size 24, at most
  two lines, never below size 22. A time-based updater shows the cue whose offset has been reached during the
  following plays and waits; it is removed when the next beat starts. The strip sits in a band at the bottom that the
  scene's layout never uses (the same band stays free in the final), and `fade_all` keeps it.
- `add_subcaption` stays in both modes, so the `.srt` exists.
- Timing is approximate: `until_phrase` uses the phrase's share of the characters, and `until()` / `finish_beat()` can
  only add waits. Keep each beat's animations inside its estimated length (scale or cap run times); after the TTS run,
  check phrase sync and overruns with `render_check --holds` before the final. Replacing the manifest alone does not
  guarantee sync.

## Lean on screen

- Manim's `Code` with `language="lean4"` (Pygments 2.21.0 here has `Lean4Lexer`, checked 2026-12-04) and a custom
  Pygments style limited to the house palette, background BG (Manim's default theme is `vim`).
- Every snippet and message is real: run each in the Lean web editor (https://live.lean-lang.org, via Playwright) or a
  local Lean and copy the exact error and warning texts: `example : 2 + 2 = 4 := rfl`, the same with 5,
  `example (n : Nat) : n + 0 = n := rfl`, `example : 2 + 2 = 5 := by sorry`, the redefined-prime trick, and the
  `#print axioms` output (propext, Classical.choice, Quot.sound).
- The RH definition, reformatted with whitespace only and revealed one clause at a time, never shrunk below the size
  floor:

  ```lean
  def RiemannHypothesis : Prop :=
    ∀ (s : ℂ)
      (_ : riemannZeta s = 0)
      (_ : ¬∃ n : ℕ, s = -2 * (n + 1))
      (_ : s ≠ 1),
      s.re = 1 / 2
  ```

## Left to the builder

The Armenian wording; beat splits within the budget; helper functions; which colour is which object beyond the
accepted / rejected / open rule; whether the prime staircase uses Riemann's formula for pi(x) or a simpler weighted
version (the voice names only what is drawn); how metaphors look (chains, funnels, towers are pictures, never dressed
up as data).

## Open, not needed yet

- Channel (umath, ughegh_amprop or another): decide at upload; the audience is fixed either way.
- Who writes it: a Claude session, or a Codex session (DECISIONS #34) with a separate explainer brief, not
  `codex_video_brief.md`: that one sets 15-20 beats, 4,000-5,200 characters, course colours (eps, delta) and forbids
  editing shared helpers, while this video needs 24 beats, 6,800 characters and the draft-mode change to
  `narration.py`.
- [V] items in the fact sheet: Schoenfeld's exact statement and range, when Mathlib got the RH definition,
  Platt-Trudgian, the Clay prize year and amount.

## Codex review (2026-12-04): what changed

All 25 findings were checked (web claims by fetching the pages, code claims in the repo) and applied: the softer
premise (Rubinstein's two guides exist); the kernel is not the only trust point; the Artin / weak Goldbach examples
replaced with Schoenfeld's bound; the `sorry` beat shows that incomplete proofs compile; accepted / rejected *proofs*,
not truths; a beat on meaning versus names (the redefined "prime"); what a function, a zero and the strip are; li(x)
named and "orderly primes" dropped; Alpöge's employer on screen; Radziwill's criticism; status and Clay wording;
total-line counts from Sutherland's audit as two branches; 48 hours as one configuration (9 h 8 min with an allocator
setting); ζ(1) from the real `riemannZeta_one` lemma; the draft-mode design (explicit flag, non-blocking cues, `։`
splitting, measured wrapping, honest timing); the reformatted definition; a separate brief; a "what changes" beat;
one length budget; render sizes; no green, a palette code style; `mpmath` to be added.
