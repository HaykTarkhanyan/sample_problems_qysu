# Sequence-limit page on the site: plan

Status: revised 2026-12-05 after a Codex review (24 findings, all verified and applied; section 14). Waiting for the
owner. Nothing is built yet.

## 1. Why

A professor wrote to the owner about the narrated videos (verbatim):

> Ողջույն, Հայկ ջան։ Կեցցե՛ս, լավ բան ես անում, շատ գովելի է։ Մի խնդիր եմ տեսնում - մաթեմատիկան անելով, խնդիր
> լուծելով պիտի սովորեն. միայն նայելով արդյունք չի լինի։ Դա ինչպե՞ս է կարելի փոխանցել ուսանողներին։ Առաջին հերթին
> գուցե արժի խնդիրներ տալ վիդեոների մեջ, ասել, որ այս կերպ վիզուալիզացրեք, փորձեք այդ կերպ ապացուցել։ Հետո՝ խիստ
> մաթեմատիկորեն։ Հետո՝ փորձեք սահմանել, օրինակ. x_n -> -\infty, ու դա էլ պատկերեք։ Հետո՝ բերեք հաջորդականության
> օրինակ, որ 5-ի է ձգտում։ Եվ այլն։ Կարճ ասած՝ action պիտի լինի, առանց դրա շատ արդյունք կարող է չլինի։
> 3blue1brown-ի վիդեոները շատ ընտիր են, բայց, իմ կարծիքով, արդեն մաթեմ իմացողների, հասկացողների համար։

In short: students learn by solving, not by watching. Give tasks: visualise it this way, try to prove it that way,
then rigorously; define x_n -> -inf yourself and draw it; give a sequence that tends to 5. There must be action.

## 2. Owner decisions so far (2026-12-05)

- The tasks go on a **site page**, not into the video: "creating a page in our webpage for math analysis and there having
  a page for the sequence limit where we will embed the video but also have texts interactive staff and problem for
  them to solve".
- **Layout A (Q19): clips through the page.** Each section opens with a 1-2 minute part of the uploaded video, then a
  task or prediction, then a short text and the check ("watch, try, check").
- **Only the sequence-limit page for now** ("pls do only for the limit of sequence one for now"). The section gets a
  landing page and a hub card only because the page needs a home.

## 3. Goals, non-goals, anti-goals

Goals
- A student who works through the page has done things with the definition: picked N for a given eps, negated the
  definition one quantifier at a time, built sequences with a given limit and justified them, written the definition
  of x_n -> -inf and drawn it, proved limits rigorously.
- Every section follows watch -> try -> check. The video does the explaining; the page makes the student act.
- Numeric answers are checked by the page; written answers (definitions, proofs) get a model answer plus a checklist.

Non-goals
- No other topics (function limit, properties of limits, ...) in this round.
- No new voice. One re-render and re-upload of the video for the stale formula (Q20, section 12); nothing else in the video changes.
- No Python cells (Pyodide).

Anti-goals (a failure even if it works)
- A page that repeats the video in text, so the student reads instead of doing.
- Tasks whose answers are visible before the attempt: in the clip just before, in a widget's example input, or in
  plain text under the task.
- A checker that rejects a correct N because it is not the one from a formula (N is not unique; 9.1).
- A plot, or the widget, presented as a proof or as a check that a construction is right.

## 4. Audience and sources

- First-year YSU students of Mathematical analysis 1, working from V. Musoyan, *Մաթեմատիկական անալիզ*, part 1
  (2018), section 2.1 (printed pp. 29-40 = PDF pp. 30-41). The finite limit and **the signed infinite limits** are
  both in 2.1.1 (the infinite ones on printed p. 32); 2.1.4 defines an *infinitely large* sequence, |x_n| -> inf,
  which is a different notion ((-1)^n n is infinitely large but tends to neither +inf nor -inf). The book has no
  exercise sections, so all exercises are ours (as on the probability pages, DECISIONS #12). The book is not online,
  so the page cites it in plain text (no link).
- The course's problem book (owner, Q21): Գ. Գ. Գևորգյան, Լ. Հ. Գալստյան, Ա. Կ. Թասլաքյան, Գ. Վ. Միքայելյան,
  Կ. Ա. Նավասարդյան, *Մաթեմատիկական անալիզի խնդրագիրք*, առաջին մաս, 4th revised edition, YSU press, 2014 (local copy
  `math_analysis/books/gevorgyan_et_al_khndragirq_1.pdf`, gitignored; PDF page = printed page + 1). Chapter 2,
  «Թվային հաջորդականություններ», printed pp. 30-52; the theory summary on printed pp. 30-31 writes the definition
  with **n >= n_0** (n_0 natural) and the infinite limits with E > 0 (x_n > E, x_n < -E). Our own exercises do not
  copy its problems; it is cited by number only (DECISIONS #12), see 9.4.
- umath viewers who arrive from the link in the video's description.
- The video's narration: `animations/narration/sequence_limit.hy.json` (19 beats). Its chapters (= beat starts):
  `animations/youtube/sequence_limit.txt`.
- Full lectures on umath (Karen Keryan; from `opus_4_8_musoyan_qrs/video_links.json`): 2.1.1
  `https://youtu.be/Ao7id8AkAnA?t=767`, 2.1.2 `https://youtu.be/Ao7id8AkAnA?t=3411`, 2.1.7
  `https://youtu.be/_ZQXNsWRSOw?t=2378`; further material on infinitely large sequences (2.1.4)
  `https://youtu.be/tRgEJi9612k?t=4056`.

## 5. Files

| path | what |
|---|---|
| `site/math-analysis/index.html` | landing page of the new section «Մաթեմատիկական անալիզ 1», one card (this page) |
| `site/math-analysis/sequence-limit.html` | the page |
| `site/assets/js/ma-sequence-limit.js` | its widgets (one IIFE, `window.QYSU` helpers, pure functions on `window.MASEQ`) |
| `site/assets/js/ytclip.js` | the clip player (section 7); shared so later pages reuse it |
| `site/assets/site.js` | `courseFromPath()` learns `"math-analysis"`, so the search button appears |
| `site/assets/site.css` | `.brand .lim` icon, `.ytclip` (poster, play button, focus style, responsive frame with min-height 200 px) |
| `site/assets/search/math-analysis.js` | generated by `node tools/build_search_index.mjs` (run locally too, not only in CI) |
| `site/assets/video/posters/seq-*.jpg` | one poster per clip, cut from our 1080p render with ffmpeg (~720 px wide, ~30-60 KB each) |
| `site/index.html` | a new hub card «Մաթեմատիկական անալիզ 1» (the «Իրական անալիզ» card stays; `site/analysis/` is that course) |
| `tools/build_search_index.mjs` | add `"math-analysis"` to `COURSES` |
| `math_analysis/checks/sequence_limit_check.mjs` | every number on the page and every widget function against brute force or exact arithmetic (node, < 5 s) |
| `math_analysis/checks/sequence_limit_browser.mjs` | page-specific browser test with `playwright-core` from `tools/node_modules` (section 10) |
| `math_analysis/reviews/` | Codex reports (this plan, later the built page) |
| `math_analysis/README.md`, `CONVENTIONS.md`, `DECISIONS.md` | a "Mathematical analysis pages" section in CONVENTIONS; a DECISIONS entry (the section; YouTube clips instead of repo mp4s for long narrated videos, which DECISIONS #17 anticipated: "files growing past a few MB ... host them elsewhere"; the site placement #30 left open) |

Course icon: a blue rounded square with white dots closing in on an orange line, a convergent sequence (`span.lim`,
styled in `site.css` like the other icons), favicon to match. (Built so instead of the first idea, a white «lim»,
which is unreadable at 18 px.)

## 6. Page structure

Body: `<body data-try-default data-two-step>`, the probability pattern (DECISIONS #13): three key ideas at the top,
predict blocks, folded hints, solutions hidden in try-mode, a closing `#exam` section. Scripts: `site.js`, `prob.js`
(predict blocks, `#deep-btn`), `ytclip.js`, `ma-sequence-limit.js`. Proofs go in `details.deep`.

**Reveal contract, for every task on the page (S1-S9, not only the exercises):** the statement and any input or
widget stay outside `.solution`; a folded hint (`details.extra.hint`) may stand between them and the solution; the
model answer and its proof go inside `.solution`, with the short answer as a **direct child** `.box.answer` wherever
«Միայն պատասխանը» should appear (`site.js` only offers that button for `:scope > .box.answer`). Predictions use the
existing `.predict` markup. Text after a task that would give its answer away goes inside that task's `.solution`.

Top of the page: kicker «Մաթեմատիկական անալիզ 1 · Մուսոյան 2.1», h1 «Հաջորդականության սահմանը», one line on how to use
the page («Դիտեք հատվածը, փորձեք ինքներդ, հետո ստուգեք»), a link to the whole video on YouTube, the three key ideas:
1. the limit is a game: eps first, then an N that may depend on eps;
2. outside any neighbourhood of the limit there are only finitely many terms;
3. "the terms get closer and closer to a" is not the definition (1/n gets closer to -1 at every step, too).

Clip times are the chapter starts in seconds. S1-S8 end at the start of the closing beat, 553 s; S10 plays the
closing segment, 553-578 s.

| # | section | clip (s) | the student does | then the page shows (inside the task's `.solution` where it answers the task) |
|---|---|---|---|---|
| S1 | «Ի՞նչ է նշանակում «ձգտում է»» | 0-42 | predict: how many terms of 1/n lie outside the band (-0,1; 0,1)? (10: n = 1..10, since 1/10 = 0,1 is not < 0,1) | the sequence as a function of n, the dot plot |
| S2 | «Խաղ՝ էպսիլոն և N» | 42-123 | W1 (1/n); task: an N for eps = 0,01 (any N >= 100) | why the order matters; N may depend on eps |
| S3 | «Սահմանումը» | 123-170 | scaffolded: (1) mark the three quantifiers ∀eps ∃N ∀n>N in the definition; (2) negate one step at a time («ցանկացած» <-> «գոյություն ունի», the inequality last) | definition box (A84 wording), N = N(eps), the full negation |
| S4 | «Շրջակայքեր» | 170-215 | predict: does changing the first 1000 terms change the limit? (no) | the neighbourhood form, finitely many outside |
| S5a | «Օրինակ 1՝ 1/n» | 215-268 | task: is N = 150 good for eps = 0,01? is N = 50? (yes; no: e.g. n = 60) | the proof; the video takes [1/eps] + 1, and [1/eps] also works |
| S5b | «Օրինակ 2» | 268-311 | W1 ((1 + (-1)^n)/n): the smallest N for eps = 0,4 (4; the video's sufficient N > 2/eps gives 5) | odd/even split; the smallest N is 2[1/eps] |
| S5c | «Օրինակ 3՝ n/(n+1)» | 311-367 | W1 (n/(n+1)); task: an N for eps = 0,001 (any N >= 999) | the proof with |x_n - 1| = 1/(n+1) |
| S5d | «Օրինակ 4՝ (-0,8)^n» | 367-412 | three stages (the professor's): see it in W1, say in words why, then prove: an N for eps = 0,01 (any N >= 20) | the log step |
| S6 | «Սահմանը գոյություն չունի՝ (-1)^n» | 412-445 | task: show that (-1)^n does not tend to 1, with the negation from S3 | eps = 1 and odd n; the video's argument that no a works is left for P5 |
| S7 | «Անվերջ սահման» | 445-489 | task: write the definition of x_n -> -inf (the video gave only +inf) and draw it in W2 | the book's form (9.1), the picture, a checklist |
| S8 | «Միակություն և անհավասարություններ» | 489-553 | task: two sequences whose terms are all greater than 3, one tending to 3 and one to 4, each limit justified | e.g. 3 + 1/n and 4 + 1/n (4 - 1/n fails: it equals 3 at n = 1); the theorem with the hypothesis x_n -> a; uniqueness proof in `details.deep` |
| S9 | «Խնդիրներ» | - | P1-P9 (9.3), easy -> hard | hints folded, solutions hidden in try-mode |
| S10 | «Ինքնաստուգում» (`#exam`) | 553-578 | self-check questions with folded answers | summary table, typical mistakes, links to the lectures, the book in plain text |

## 7. The clip player (`ytclip.js`)

- Markup: `<div class="ytclip" data-id="tubzaepMGuE" data-start="42" data-end="123" data-poster="../assets/video/posters/seq-s2.jpg">`
  with a caption «Տեսանյութ՝ 00:42-02:03». Before a click it shows only the local poster and a play button (a real
  `<button>`, keyboard-focusable): **no request to YouTube on page load**.
- On click it inserts an iframe
  `https://www.youtube-nocookie.com/embed/<id>?start=<s>&end=<e>&autoplay=1&rel=0&playsinline=1`
  (`allow="autoplay; encrypted-media; picture-in-picture"`, `allowfullscreen`, an Armenian `title`). The frame is
  16:9 but at least 200 px high (YouTube requires a 200 x 200 px viewport; 16:9 at 316 px would be 178 px); the video
  letterboxes.
- One clip plays at a time: starting one turns the others back into posters.
- A plain link under every clip, always visible («Բացել YouTube-ում»), to `https://youtu.be/<id>?t=<s>`, for phones,
  blocked embeds and `file://` copies (YouTube needs an HTTP Referer; without it the embed can fail with error 153).
- The text and widgets work offline; the clips need a connection.
- Posters: frames from `animations/media/videos/sequence_limit_narrated/1080p30/SequenceLimitNarrated.mp4` at each
  clip's start + 2 s (`ffmpeg -ss T -i ... -frames:v 1 -vf scale=720:-1 -q:v 5`).

## 8. Widgets

At most two kinds (CONVENTIONS: a widget earns its place only when doing something teaches the idea). Each use on the
page is its **own instance** with a unique id (`w1-s2`, `w1-s5b`, `w1-s5c`, `w1-s5d`, `w2-s7`, `w2-p3`, `w2-p9`),
initialised from data attributes (`data-seq`, `data-eps`, `data-target`); changing any input clears the previous
feedback.

### W1 «Էպսիլոն և N» (S2, S5b, S5c, S5d)

- Sequences: 1/n, (1 + (-1)^n)/n, n/(n+1), (-0,8)^n (the video's four examples; targets 0, 0, 1, 0). Each instance
  starts on its section's sequence; the student can switch.
- eps: chips 0,3 / 0,1 / 0,05 / 0,01 and a field; accepted range 0 < eps < 1 with at most 6 decimals, decimal comma
  or dot; anything else gets an Armenian message and no verdict.
- N: a natural number >= 1 (field and -/+ buttons); fractional, zero or negative input is rejected with a message.
- Plot: the band a +- eps, a vertical line at N; terms with n > N green inside the band, red outside; n <= N grey
  («դրանք մեզ չեն հետաքրքրում»). Window: n = 1..max(40, N + 40) while that is at most 300 terms; beyond that, a
  labelled window n = N - 20 .. N + 40 with the omitted start marked «...». A vertical zoom button for small eps.
- «Ստուգել» says whether N works **for all n > N** (not only the plotted ones), and only after an attempt shows the
  smallest N that works.
- **Exact arithmetic everywhere.** eps is kept as the typed decimal string and turned into a fraction p/d (integers,
  `BigInt`). One predicate `inside(seq, p, d, n)` decides band membership and is used by the colouring, by `works`
  and by the tests: 1/n: d < p n; (1 + (-1)^n)/n: odd n always inside, even n: 2d < p n; n/(n+1) (distance
  1/(n+1)): d < p (n+1); (-0,8)^n: d 4^n < p 5^n. No floating point in any comparison (JavaScript gives
  |9/10 - 1| = 0.09999999999999998 < 0,1, which would wrongly colour n = 9 green for eps = 0,1).
- Smallest N, closed forms (N >= 1): 1/n: max(1, [1/eps]); (1 + (-1)^n)/n: max(1, 2[1/eps]) (the even terms 2/n =
  1/k at n = 2k fail exactly when k <= 1/eps); n/(n+1): max(1, [1/eps] - 1); (-0,8)^n: the smallest N >= 1 with
  d 4^(N+1) < p 5^(N+1) (a loop of at most ~70 steps for eps >= 10^-6). [1/eps] is computed as the integer d div p.
- Pure functions on `window.MASEQ` for the node check: `parseEps`, `inside`, `works`, `smallestN`. The check compares
  `smallestN` and `works` with brute force (n up to 10^5) for a grid of eps values, and with the closed forms at
  boundary cases (eps = 1/k exactly, eps = 0,512 and 0,512001 for (-0,8)^n, eps = 10^-6).

### W2 «Ձեր հաջորդականությունը» (S7, P3, P9)

- The student types a formula in n, a target (a number, `+inf` or `-inf`) and eps for a finite target or E for an
  infinite one (the book's letter: x_n > E for +inf, x_n < E for -inf; the line y = E is drawn and the correct side
  shaded).
- Initial state: a sequence the page has already treated (1/n, target 0, eps 0,1). Syntax examples under the field are
  unrelated to any task: `2n`, `abs(n-3)`, `(n+1)/(2n)`. The examples that answer P3 and P4 appear only in their
  model answers.
- Plot: terms n = 1..L, L = 200 by default, up to 1000 (a field). With j = the last displayed index whose term is
  outside the band (or on the wrong side of E), the message is:
  - j < L: «Ցուցադրված անդամներից n = j+1-ից մինչև n = L բոլորը շերտում են» (if N were j, these would satisfy the
    condition);
  - j = L: «Վերջին ցուցադրված անդամը դեռ շերտից դուրս է»;
  - plus always: «Սա ապացույց չէ. մենք տեսնում ենք միայն առաջին L անդամը» with the actual L (wording via the style
    guide).
- **Parser** (our own, no `eval`, complete input consumed or an error): numbers with decimal comma or dot; the
  variable `n`; `+ - * / ^` and parentheses; functions `sqrt abs sin cos ln exp` written with parentheses
  (`sqrt(n)`), radians; constants `pi`, `e`. Precedence: `^` highest and right-associative (`2^3^2 = 512`), unary
  minus below `^` (`-2^2 = -4`), and `^` accepts a signed exponent (`2^-3 = 1/8`); then `* /` left to right, then
  `+ -`. Implicit multiplication only for a number directly before `n`, a function or `(` (`5n`, `2(n+1)`,
  `3sqrt(n)`); `1/2n` is rejected with «Գրեք 1/(2n) կամ n/2».
- Evaluation: doubles, but any non-finite intermediate or final value (NaN, ±Infinity: `sqrt(-1)`, `ln(0)`, overflow)
  makes that term «չհաշվարկվող»: the plot stops before it, the message says from which n, and such a term never
  counts as inside the band. Old results are cleared on any error.
- The node check runs a table of formulas against hand-computed values (the precedence cases above, `n/2^n` at n = 50
  and n = 1000, `(5n+1)/n`), a table of syntax errors and a table of evaluation failures.

## 9. Content rules

### 9.1 Conventions (as in the video and the book)

- Finite limit: for every eps > 0 there is a natural number N (N = 1, 2, ...) such that |x_n - a| < eps for all
  n > N. Strict n > N and strict < eps, as the video and the book say (printed p. 29). **N is not unique**: any larger
  N also works, and the page says so where the video's formula is not the smallest (example 1: the video takes
  [1/eps] + 1 = 11 for eps = 0,1, the smallest is 10; example 3: the video takes [1/eps] = 10, the smallest is 9).
  Answer fields accept every N that works.
- Infinite limits, the book's form (printed p. 32): x_n -> +inf if for every number E there is a natural N(E) such
  that n > N(E) => x_n > E; x_n -> -inf likewise with x_n < E. The video said "for every number, however large", so
  the page notes once that E may be any real number and that taking only large E gives the same notion.
- Convergent = has a finite limit, divergent otherwise (the book, printed p. 32).
- The problem book writes n >= n_0 instead of n > N: the same definition with n_0 = N + 1. The page says this once in
  9.4, so a student moving between the page and the problem book is not confused.
- Notation: $x_n$, $\{x_n\}$, $\lim_{n\to\infty} x_n = a$, $x_n \to a$, $N(\varepsilon)$, $N(E)$; $[\cdot]$ for the
  integer part.

### 9.2 Armenian

- Through the `armenian-style-guide` skill and its lint (0 errors). Quantifiers: «ցանկացած» / «գոյություն ունի»
  (A84); existence of a limit: «սահմանը գոյություն ունի / չունի» (A83). Terms as in the video and the book:
  «շրջակայք», «զուգամետ», «տարամետ», «սահմանային անցում», «անվերջ մեծ» (only for |x_n| -> inf). «մեծ էն» is
  speech; the page writes $N$.

### 9.3 Exercises (S9), easy -> hard

| id | type | task | answer |
|---|---|---|---|
| P1 | find N | x_n = 2/n^2, eps = 0,01 | any N >= 14 (n^2 > 200 <=> n >= 15) |
| P2 | find N | x_n = (2n+1)/(n+3), a = 2, eps = 0,1 | |x_n - 2| = 5/(n+3) < 0,1 <=> n > 47: any N >= 47 |
| P3 | construct (professor) | a sequence that tends to 5; one whose terms are all different from 5 and lie alternately above and below 5; prove each limit with eps-N | e.g. 5 + 1/n; 5 + (-1)^n/n; for both |x_n - 5| = 1/n. Explored in W2, justified in writing |
| P4 | prove an infinite limit | prove by the definition that 1 - n^2 -> -inf; the smallest N for E = -99 (built so: the first version repeated S7's task 8, which already asks for the definition of -inf and its picture) | E >= 1: any N; E < 1: N(E) = [sqrt(1 - E)]; E = -99: n^2 > 100, N = 10 |
| P5 | negate + prove | prove that x_n = (-1)^n n/(n+1) tends to no real number a ((-1)^n itself is problem 243 of the problem book) | eps = 1/2: for a >= 0 take an odd n > N (x_n = -n/(n+1) <= -1/2, so |x_n - a| >= 1/2); for a < 0 an even n > N (x_n >= 2/3, so |x_n - a| > 1/2) |
| P6 | prove | prove (2n+1)/(n+3) -> 2 by the definition | N = [5/eps] + 1 (then n > 5/eps > 5/eps - 3) |
| P7 | true / false, with a reason | (a) an N that works for eps = 0,1 works for eps = 0,01; (b) an N that works for eps = 0,01 works for eps = 0,1; (c) changing finitely many terms keeps the limit; (d) x_n > 0 for all n and x_n -> a => a > 0; (e) if infinitely many terms lie in every neighbourhood of a, then x_n -> a; (f) if W2 shows all 1000 terms of a sequence inside the band 5 +- 0,01, the sequence tends to 5 | (a) false (1/n: N = 10); (b) true; (c) true; (d) false (1/n); (e) false ((-1)^n, a = 1); (f) false (5 + n/10^6 tends to +inf) |
| P8 | prove | x_n -> a => (x_n + x_{n+1})/2 -> a; is the converse true? | for n > N both |x_n - a| and |x_{n+1} - a| are < eps, so the mean is within eps; converse false ((-1)^n: the means are 0) |
| P9 | three stages (professor) | x_n = (2n + cos n)/n: see the plot in W2, explain in words why it tends to 2, then prove | |x_n - 2| = |cos n|/n <= 1/n, N = [1/eps] |

Every exercise follows the reveal contract (section 6): statement in `.box.problem`, a folded hint that does not give
the answer, the solution in `.solution` with a direct-child `.box.answer`. P1 and P2 have a number field checked by
the page (any valid N accepted, exact arithmetic as in W1).

### 9.4 «Խնդրագրքի խնդիրներ» (after S9)

Problem numbers only, grouped, each group with one line on which section of the page it practises, and one line that
the problem book writes n >= n_0 (= n > N with n_0 = N + 1):
- by the definition (S2-S5): 218-222 (218ա is the video's example 3, 221բ its example 4), then 223-226;
- the set of n for a given eps (S2, S4): 227;
- finitely many terms do not matter (S4): 228, 230;
- |x_n| and inequalities (S8): 231, 232, 233;
- divergence (S6): 243-245;
- infinite limits and infinitely large sequences (S7): 240 (4 sqrt(n) - n, to -inf), 247, and 236-239 for |x_n| -> inf;
- three stages, picture -> words -> proof (S5d, P9): 249.

### 9.5 The `#exam` section

- Summary table: the eps-N form, the neighbourhood form, +inf, -inf, infinitely large (2.1.4, |x_n| -> inf),
  convergent / divergent.
- Typical mistakes: choosing N before eps; thinking N must be the smallest; "terms get closer to a" taken as the
  definition; "infinitely many terms in the band" instead of "all terms after N"; strict inequalities kept in the
  limit; a plot of the first terms taken as proof. On N and eps the page says: «Սահմանումը թույլ է տալիս, որ N-ը
  կախված լինի էպսիլոնից. չի պահանջվում, որ մեկ N-ը աշխատի բոլոր էպսիլոնների համար» (wording via the style guide),
  and that N **may** grow as eps shrinks (one N works for every eps exactly when all terms after it equal a).
- Self-check questions with folded answers; links to the umath lectures (section 4); the book cited in plain text:
  Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1, §2.1, էջ 29-40.

## 10. Checks before the owner sees it

Paths are listed one by one (the checkers do not expand globs).

1. `node math_analysis/checks/sequence_limit_check.mjs`: every number on the page (the smallest N values, the answers
   in 9.3, the predict answers, the clip times against `animations/youtube/sequence_limit.txt`) and the W1 / W2 pure
   functions (exact boundary cases, brute force, parser tables).
2. `node --check` on `ma-sequence-limit.js`, `ytclip.js` and `site.js`; `node tools/build_search_index.mjs`;
   `node tools/check_site.mjs site/math-analysis/index.html site/math-analysis/sequence-limit.html site/index.html`
   0 errors, and the whole site (`node tools/check_site.mjs`) because `site.js` and `site.css` change;
   `node tools/browser_check.mjs` on the same three pages, then on all pages.
3. `node math_analysis/checks/sequence_limit_browser.mjs` (page-specific, headless Chrome over a local HTTP server):
   zero requests to any host other than the local server before interaction (successful ones count too, which the
   generic check does not see); every poster path loads; solutions hidden in try-mode and both reveal buttons work
   where promised; W1 gives the right verdict for a correct N, a wrong N and a larger valid N, and rejects 0 and 2,5;
   W2 shows an error for `1/2n` and `sqrt(-1)` and clears old results; clicking a second clip removes the first
   iframe; each iframe's `src` carries the right `start`, `end` and `playsinline=1`.
4. Armenian lint 0 errors on the page and the script.
5. A look in a real browser through `python -m http.server` (not `file://`) at 1280 px, 390 px and 360 px, both
   themes; **every** clip played once at its start and checked to stop at its end, the player's controls usable at
   360 px.
6. One independent math review of the built page (Codex), report in `math_analysis/reviews/`.
7. Then the owner reviews it locally. **Nothing is pushed under `site/` before the owner's OK**: a push deploys the
   site, and the page makes the Unlisted video reachable from there (the owner's Q15 on going public).

## 11. Build order

1. Section scaffolding: `site/math-analysis/index.html`, hub card, icon CSS, `site.js` course, search-index course,
   CONVENTIONS section.
2. `ytclip.js` + its CSS + posters; one test clip on a blank copy of the page; the browser test's clip part.
3. Page text S1-S8 with clips, predicts and tasks, following the reveal contract.
4. W1 and W2 with their pure functions; the node check.
5. S9 exercises, S10 `#exam`.
6. All checks (section 10), Codex review of the page, verified findings applied.
7. Owner review; push only after the OK; DECISIONS entry and session log.

## 12. Owner's answers and open questions

- **Q20, decided: fix and re-upload.** The convergent/divergent summary (beat `convergent`, around 08:06, inside S7's
  clip) listed $\sqrt[n]{5}\to1$, example 3 before round 2, while the narration says «Մեր օրինակներից առաջին չորսը
  զուգամետ են» and example 3 is now n/(n+1) -> 1. Fixed in `animations/scenes/sequence_limit_narrated.py` (commit
  51b40a7), re-rendered on the VM (407 s, 17315 frames as before), uploaded to umath as **`tubzaepMGuE`** (Unlisted;
  title and description identical to the old upload, 19 chapters parsed at the same seconds), first in the playlist;
  the old `krFDLeP9nrA` is out of the playlist. **The page uses `tubzaepMGuE`**; the clip times stay (duration
  577.167 s and all 19 subtitle timings identical to the old render).
- **Q21, decided: the course's problem book** is Gevorgyan et al., part 1 (section 4); its numbers go in 9.4.
- **Q22, decided: «Մաթեմատիկական անալիզ 1»** for the hub card, the landing page and the kicker.
- Open: should the page go to the professor for feedback before it is linked from the video's description?

## 13. Risks

- The page depends on the video id and its timing: a re-upload or a re-cut video means new clip times. They live only
  in the `data-start` / `data-end` attributes, and the node check compares them with
  `animations/youtube/sequence_limit.txt`.
- YouTube's `end` parameter stops playback, but the student can scrub past it; fine.
- An Unlisted video embedded on a public page is reachable by anyone who opens the page.

## 14. Review history

- 2026-12-05: Codex (gpt-6.1-sol, xhigh) reviewed the first draft with the narration, the book pages and the site
  code: 24 findings (13 major, 11 minor), report in `math_analysis/reviews/2026-12-05_sequence_limit_plan_codex.md`.
  All were checked against the sources (the book's infinite limits on printed p. 32; `site.js` reveal and search
  code; `site.css`; the scene's `convergent` beat; style guide A83) and all were applied: exact arithmetic and a
  shared predicate in W1, N >= 1, the closed form 2[1/eps], W2's messages, parser grammar and evaluation failures,
  examples that no longer give away P3/P4, the S8 task replaced (the clip just before states its answer), the reveal
  contract, search wiring, a page-specific browser test, the 200 px player height and `playsinline`, S3 scaffolded,
  P5 changed, P7(f) added, the N-for-all-eps wording, the W1 window rule, widget instances, explicit check paths, CSS
  in the file list, the HTTP review, a plain book citation, the S6 heading, the clip-boundary sentence. The video bug
  it found is Q20.
- 2026-12-05: Codex (gpt-6.1-sol, xhigh) reviewed the **built page** (page, scripts, CSS, checks) against this plan, the
  narration, the book and the problem book: 16 findings (5 major, 11 minor), report in
  `math_analysis/reviews/2026-12-05_sequence_limit_page_codex.md`. All verified and applied: W2's band test is exact
  (BigInt fractions for rational formulas; floating point only for sqrt, sin, ..., where a term within 1e-9 of the edge
  is reported as undecided); the N limit is 2 000 000 (the alternating example at eps = 10^-6 needs it); (-0,8)^n no
  longer builds million-digit powers for a huge N; model answers give N >= 1 (S3 now says the formulas are for
  0 < eps < 1, S7 checks E <= -1, P4 splits at E = 0); three answers given away before the task were removed (the intro
  sentence about the first thousand terms; task 6 (b) now asks whether decreasing moduli are enough; task 7 is now
  (-1)^n + 1/n, since the clip had just shown (-1)^n); P8's hint no longer names the counterexample; the first
  prediction's explanation no longer claims a false implication; W1 clears its verdict while typing, labels the band
  by letter and shows three ticks around a large N; non-finite numbers and undrawable ranges are refused; `1/-2n` is
  refused like `1/2n`; "from n on" became "at n" for a term that cannot be computed; chips carry aria-pressed and the
  plots an accessible name; two display formulas split for 360 px; the checks compare the exact clip list and use a
  relative tolerance, and the browser test checks every display formula with all solutions open. Checks after the
  fixes: node 326 of 326, browser 45 of 45, site check and lint clean.
