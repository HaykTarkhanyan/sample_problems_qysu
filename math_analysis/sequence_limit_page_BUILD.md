# Sequence-limit page: build plan

> Executed inline by Claude (owner, 2026-12-05: "Start building the webpage pls ... ill review later"). Steps use
> checkboxes.

**Goal:** `site/math-analysis/sequence-limit.html` as designed, plus the section's landing page and hub card.

**Spec:** `math_analysis/sequence_limit_page_PLAN.md` (approved design). Every rule there applies; this file only
fixes names, files and order.

## Global constraints (from the spec)

- Nothing under `site/` is pushed before the owner's review. The site files stay **uncommitted** in the working tree
  until then (a local commit would go out with the next push from any session on `main`); non-site files (checks,
  plans, docs) are committed and pushed as usual.
- Exact arithmetic in every band comparison (BigInt fractions); N natural, N >= 1; eps in (0; 1), at most 6 decimals.
- No request to YouTube before a click; iframe min-height 200 px, `playsinline=1`, `youtube-nocookie.com`.
- Armenian via the style guide; lint 0 errors on the page and the scripts; A83 / A84 wording.
- Video `tubzaepMGuE`; clip times 0-42, 42-123, 123-170, 170-215, 215-268, 268-311, 311-367, 367-412, 412-445,
  445-489, 489-553, 553-578.

## Review focus (inputs no task's happy path covers)

1. eps typed with a dot, a comma, spaces, `1e-3`, `0`, `1`, `-0,1`, 7 decimals: a clear message, no verdict.
2. N typed as `0`, `2,5`, `-3`, empty, `1e9`: rejected or capped with a message, the plot still drawn.
3. W2 formulas that overflow or are undefined part-way (`2^n` at n > 1023, `ln(n-3)`, `sqrt(5-n)`): plot stops,
   says from which n, never counts those terms as inside.
4. Two clips started one after the other; keyboard-only use of the play buttons.
5. Phone width 360 px: widgets, plots and the iframe fit; no horizontal page scroll.

Each is a case in `math_analysis/checks/sequence_limit_check.mjs` (1-3) or `sequence_limit_browser.mjs` (4-5).

## Files and interfaces

| file | produces |
|---|---|
| `site/assets/js/ma-sequence-limit.js` | `window.MASEQ = { SEQS, parseEps, parseN, inside, works, smallestN, parseFormula, evalFormula, scanBand }`; widgets W1 (`.widget[data-w="eps-n"]`) and W2 (`.widget[data-w="formula"]`), N-answer fields (`[data-answer-n]`) |
| `site/assets/js/ytclip.js` | `.ytclip` players; `window.YTCLIP = { embedUrl(id, start, end) }` |
| `site/assets/site.css` | `.brand .lim`, `.ytclip*`, `.ans-n` styles |
| `site/assets/site.js` | `courseFromPath()` knows `math-analysis` |
| `site/math-analysis/index.html`, `site/math-analysis/sequence-limit.html`, `site/index.html` | pages, hub card |
| `site/assets/video/posters/seq-s1.jpg` ... `seq-s10.jpg` | clip posters |
| `tools/build_search_index.mjs`, `site/assets/search/math-analysis.js` | search |
| `math_analysis/checks/sequence_limit_check.mjs`, `sequence_limit_browser.mjs` | checks |

Signatures (all pure, no DOM):
- `parseEps(str) -> {p: bigint, d: bigint} | {error: string}`
- `parseN(str) -> {n: number} | {error: string}` (integer 1..10^6)
- `inside(seq, p, d, n) -> boolean`, `works(seq, p, d, N) -> boolean`, `smallestN(seq, p, d) -> number`;
  `seq` in `"inv" | "alt" | "ratio" | "geom"` (1/n, (1+(-1)^n)/n, n/(n+1), (-0,8)^n), `SEQS[seq] = {tex, a, term(n)}`
- `parseFormula(str) -> {ast} | {error, pos}`; `evalFormula(ast, n) -> number` (NaN for any non-finite step)
- `scanBand(values, target, eps) -> {lastOut: j | 0, stopAt: k | null}` for W2 messages

## Tasks

- [ ] **1. Pure functions + node check (TDD).** Write `sequence_limit_check.mjs` first: smallestN brute force
  (n <= 10^5) for eps grid {0,3 0,25 0,1 0,05 0,04 0,01 0,005 0,001} on all four sequences; closed-form values
  (inv 0,1 -> 10, alt 0,4 -> 4, ratio 0,001 -> 999, geom 0,01 -> 20, geom 0,512 -> 3, geom 0,512001 -> 2); boundary
  `inside("ratio", 1n, 10n, 9) === false`; parseEps / parseN tables (review focus 1-2); parser precedence
  (`-2^2=-4`, `2^3^2=512`, `2^-3=0,125`, `5n` at 3 = 15, `1/2n` error, `(5n+1)/n` at 4 = 5,25, `n/2^n` at 1000
  finite); evaluation failures (`sqrt(-1)`, `ln(0)`, `2^n` at 1100 -> NaN); scanBand messages; every number on the
  page listed in one table (smallest N answers of S2, S5a-d, P1, P2). Then implement until it passes.
- [ ] **2. Clip player + CSS + posters.** `ytclip.js`, CSS, ten posters with ffmpeg from the 1080p render at
  start + 2 s (`-vf scale=720:-1 -q:v 5`).
- [ ] **3. Section scaffolding.** Landing page, hub card, `site.js` course, search course, brand icon (a convergent
  sequence: dots closing in on an orange line; the plan's «lim» text is unreadable at 18 px).
- [ ] **4. The page.** Sections S1-S10 per spec section 6, reveal contract, P1-P9, 9.4 problem-book list, `#exam`.
- [ ] **5. Widgets in the page.** W1 instances `w1-s2`, `w1-s5b`, `w1-s5c`, `w1-s5d`; W2 `w2-s7`, `w2-p3`, `w2-p9`;
  N fields for S2, S5c, S5d, P1, P2.
- [ ] **6. Checks.** node check, `node --check` x3, `check_site.mjs` (3 pages, then all), `build_search_index.mjs`,
  `browser_check.mjs`, `sequence_limit_browser.mjs`, lint, a look at 1280 / 390 / 360 px both themes.
- [ ] **7. Codex review of the built page**, verified findings applied; CONVENTIONS section, README, DECISIONS entry,
  session log. Non-site files committed and pushed; site files left uncommitted; the owner reviews, then commit and
  push the site files (that push deploys).
