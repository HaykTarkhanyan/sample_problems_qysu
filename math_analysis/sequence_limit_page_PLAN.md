# Sequence-limit page on the site: plan

Status: draft, 2026-12-05. To be reviewed by Codex, then by the owner. Nothing is built yet.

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
  definition, built sequences with a given limit, written the definition of x_n -> -inf and drawn it, proved one limit
  rigorously.
- Every section follows watch -> try -> check. The video does the explaining; the page makes the student act.
- Numeric answers are checked by the page; written answers (definitions, proofs) get a model answer plus a checklist.

Non-goals
- No other topics (function limit, properties of limits, ...) in this round.
- No new rendering or re-upload of the video. The page uses the Unlisted umath upload `krFDLeP9nrA` (9:38).
- No Python cells (Pyodide); nothing here needs computation the student must code.

Anti-goals (a failure even if it works)
- A page that repeats the video in text, so the student reads instead of doing.
- Tasks whose answers sit right under them in plain view (try-mode must hide them).
- A checker that rejects a correct N because it is not the one from a formula (N is not unique; see 9.1).
- A plot presented as a proof.

## 4. Audience and sources

- First-year YSU students of Mathematical analysis 1, working from V. Musoyan, *Մաթեմատիկական անալիզ*, part 1
  (2018), section 2.1 (PDF pages 30-41; PDF page = printed page + 1). The book's table of contents has no exercise
  sections, so all exercises are ours (as on the probability pages, DECISIONS #12).
- umath viewers who arrive from the link in the video's description.
- The video's narration: `animations/narration/sequence_limit.hy.json` (19 beats). Its chapters (= beat starts):
  `animations/youtube/sequence_limit.txt`.
- Full lectures on umath for the same sections (from the book-links project, `opus_4_8_musoyan_qrs/video_links.json`):
  2.1.1 `https://youtu.be/Ao7id8AkAnA?t=767`, 2.1.2 `https://youtu.be/Ao7id8AkAnA?t=3411`, 2.1.4
  `https://youtu.be/tRgEJi9612k?t=4056`, 2.1.7 `https://youtu.be/_ZQXNsWRSOw?t=2378` (Karen Keryan's lectures).

## 5. Files

| path | what |
|---|---|
| `site/math-analysis/index.html` | landing page of the new section «Մաթեմատիկական անալիզ», one card (this page) |
| `site/math-analysis/sequence-limit.html` | the page |
| `site/assets/js/ma-sequence-limit.js` | its widgets (one IIFE, `window.QYSU` helpers, pure functions on `window.MASEQ`) |
| `site/assets/js/ytclip.js` | the clip player (section 7); shared so later pages reuse it |
| `site/assets/video/posters/seq-*.jpg` | one poster frame per clip, cut from our own 1080p render with ffmpeg (~720 px wide, ~30-60 KB each) |
| `site/index.html` | a new hub card «Մաթեմատիկական անալիզ» (the existing «Իրական անալիզ» card stays; `site/analysis/` is that course) |
| `tools/build_search_index.mjs` | add `"math-analysis"` to `COURSES` |
| `math_analysis/checks/sequence_limit_check.mjs` | every number on the page and every widget function against brute force (node, < 5 s) |
| `math_analysis/reviews/` | Codex reports (this plan, later the built page) |
| `math_analysis/README.md`, `CONVENTIONS.md`, `DECISIONS.md` | a "Mathematical analysis pages" section in CONVENTIONS; a DECISIONS entry (section + YouTube clips instead of repo mp4s for long narrated videos, which DECISIONS #17 anticipated: "files growing past a few MB ... host them elsewhere"; the site placement #30 left open) |

Course icon: a blue rounded square with a white «lim» (`span.lim`), favicon to match; the other courses' icons stay.

## 6. Page structure

Body: `<body data-try-default data-two-step>`, the probability pattern (DECISIONS #13): three key ideas at the top,
predict blocks, folded hints, solutions hidden in try-mode, a closing `#exam` section. Scripts: `site.js`, `prob.js`
(predict blocks, `#deep-btn`, `PROB.plot` if it fits), `ytclip.js`, `ma-sequence-limit.js`. Proofs go in
`details.deep`.

Top of the page: kicker «Մաթեմատիկական անալիզ · Մուսոյան 2.1», h1 «Հաջորդականության սահմանը», one line on how to use
the page («Դիտեք հատվածը, փորձեք ինքներդ, հետո ստուգեք»), a link to the whole video on YouTube, the three key ideas:
1. the limit is a game: eps first, then N(eps);
2. outside any neighbourhood of the limit there are only finitely many terms;
3. "the terms get closer and closer to a" is not the definition (1/n gets closer to -1 at every step, too).

Sections (clip times are the chapter starts in seconds; the last clip ends where the closing beat starts):

| # | section | clip (s) | the student does | then the page shows |
|---|---|---|---|---|
| S1 | «Ի՞նչ է նշանակում «ձգտում է»» | 0-42 | predict: how many terms of 1/n lie outside the band (-0,1; 0,1)? (10: n = 1..10, since 1/10 = 0,1 is not < 0,1) | the sequence as a function of n, the dot plot |
| S2 | «Խաղ՝ էպսիլոն և N» | 42-123 | widget W1 on 1/n; task: an N for eps = 0,01 (any N >= 100) | why the order matters; N depends on eps |
| S3 | «Սահմանումը» | 123-170 | task: write "x_n does not tend to a" with quantifiers, before the model answer | definition box (A84 wording), N = N(eps), the negation |
| S4 | «Շրջակայքեր» | 170-215 | predict: changing the first 1000 terms changes the limit? (no) | the neighbourhood form, finitely many outside |
| S5a | «Օրինակ 1՝ 1/n» | 215-268 | task: is N = 150 good for eps = 0,01? is N = 50? | the proof, N = [1/eps] + 1 as in the video, and that [1/eps] also works |
| S5b | «Օրինակ 2» | 268-311 | W1 on (1 + (-1)^n)/n: find the smallest N for eps = 0,4 (4, smaller than [2/eps] = 5) | odd/even split, N > 2/eps suffices |
| S5c | «Օրինակ 3՝ n/(n+1)» | 311-367 | task: N for eps = 0,001 (any N >= 999) | the proof with |x_n - 1| = 1/(n+1) |
| S5d | «Օրինակ 4՝ (-0,8)^n» | 367-412 | three stages (the professor's): see it in W1, say why in words, then prove: N for eps = 0,01 (any N >= 20) | the log step |
| S6 | «Սահման չունեցող հաջորդականություն» | 412-445 | task: show (-1)^n does not tend to 1 using the negation from S3 | eps = 1 works; then no a works (the video's argument) |
| S7 | «Անվերջ սահման» | 445-489 | task: write the definition of x_n -> -inf and draw it in W2 (target -inf) | model answer, picture, checklist |
| S8 | «Միակություն և անհավասարություններ» | 489-553 | predict: x_n > 0 for all n => lim x_n > 0? (no: >= 0) | uniqueness proof in `details.deep`; strict -> non-strict |
| S9 | «Խնդիրներ» | - | P1-P9 below, easy -> hard | hints folded, solutions hidden in try-mode |
| S10 | «Ինքնաստուգում» (`#exam`) | 553-578 (the summary clip) | self-check questions with folded answers | summary table, typical mistakes, links to the lectures and the book |

## 7. The clip player (`ytclip.js`)

- Markup: `<div class="ytclip" data-id="krFDLeP9nrA" data-start="42" data-end="123" data-poster="../assets/video/posters/seq-s2.jpg">`
  with a caption «Տեսանյութ՝ 00:42-02:03». Before a click it shows only the local poster and a play button: **no request
  to YouTube on page load** (the site works offline, and `tools/browser_check.mjs` fails on failed requests).
- On click it inserts an iframe `https://www.youtube-nocookie.com/embed/<id>?start=<s>&end=<e>&autoplay=1&rel=0`
  (16:9, `allow="autoplay; encrypted-media; picture-in-picture"`, `allowfullscreen`, `title` in Armenian).
- One clip plays at a time (starting one removes the other iframes back to posters).
- A plain link under each clip («Բացել YouTube-ում») to `https://youtu.be/<id>?t=<s>` for phones or blocked embeds.
- Posters: frames from `animations/media/videos/sequence_limit_narrated/1080p30/SequenceLimitNarrated.mp4` at each
  clip's start + 2 s (`ffmpeg -ss T -i ... -frames:v 1 -vf scale=720:-1 -q:v 5`).

## 8. Widgets

At most two (CONVENTIONS: a widget earns its place only when doing something teaches the idea).

### W1 «Էպսիլոն և N» (used in S2, S5b, S5d)

- Pick the sequence: 1/n, (1 + (-1)^n)/n, n/(n+1), (-0,8)^n (the video's four examples; targets 0, 0, 1, 0).
- Pick eps: chips 0,3 / 0,1 / 0,05 / 0,01 and a number field (decimal comma accepted).
- The student sets N (field and -/+ buttons). The plot shows the terms n = 1..M with M = max(40, 2N + 10) (capped,
  with a note when capped), the band a +- eps, a vertical line at N. Terms with n > N are green inside the band, red
  outside; terms with n <= N are grey («դրանք մեզ չեն հետաքրքրում»).
- «Ստուգել» says whether N works **for all n > N** (not only the plotted ones), from an exact rule per sequence
  (below), and only after an attempt shows the smallest N that works.
- Pure functions (exported for the node check): `term(seq, n)`, `smallestN(seq, eps)`, `works(seq, eps, N)`.
  eps is handled as an exact decimal p / 10^k so that 1/eps = 10 does not come out as 9.999...; `smallestN` uses the
  closed forms: 1/n: floor(1/eps); n/(n+1): smallest N with N + 2 > 1/eps; (-0,8)^n: smallest N with 0,8^(N+1) < eps;
  (1 + (-1)^n)/n: search over even n (it is not the closed form [2/eps]: eps = 0,4 gives 4). The node check compares
  each with brute force for many eps (n up to 10^6).

### W2 «Ձեր հաջորդականությունը» (used in S7 and P3, P4)

- The student types a formula in n (e.g. `5 + 1/n`, `(5n+1)/n`, `5 - (-1)^n/n`, `-sqrt(n)`), a target (a number,
  `+inf` or `-inf`) and eps (or M for an infinite target).
- The plot shows the first 200 terms (a field to go to 2000), the band a +- eps (or the line y = M / y = -M and the
  region beyond it), and states: «Սկսած n = K-ից՝ պատկերված բոլոր անդամները շերտում են» or that some plotted term
  after every K is outside. A fixed line under it: «Սա ապացույց չէ. մենք տեսնում ենք միայն առաջին 200 անդամը»
  (wording via the style guide).
- The formula parser is our own, small, no `eval`: numbers (decimal comma or dot), `n`, `+ - * / ^`, parentheses,
  implicit multiplication `5n`, functions `sqrt abs sin cos ln exp`, constants `pi e`. Errors are shown in Armenian
  next to the field. The node check runs a table of formulas against hand-computed values and a table of bad inputs.

## 9. Content rules

### 9.1 Conventions (as in the video and the book)

- Definition: for every eps > 0 there is a natural N such that |x_n - a| < eps for all n > N. Strict n > N, strict
  < eps, as the video says. **N is not unique**: any larger N also works, and the page says so where the video's
  formula is not the smallest (example 1: the video takes [1/eps] + 1 = 11 for eps = 0,1, the smallest is 10;
  example 3: the video takes [1/eps] = 10, the smallest is 9). Answer fields accept every N that works.
- x_n -> +inf: for every M there is N with x_n > M for all n > N (the video's form). The book's exact forms of the
  infinite limits (2.1.4) are checked against the PDF before writing S7.
- Notation: $x_n$, $\{x_n\}$, $\lim_{n\to\infty} x_n = a$, $x_n \to a$; $N(\varepsilon)$; $[\cdot]$ for the integer
  part, as in the video.

### 9.2 Armenian

- Through the `armenian-style-guide` skill and its lint (0 errors). Quantifiers: «ցանկացած» / «գոյություն ունի»
  (A84). Terms as in the video: «շրջակայք», «զուգամետ», «տարամետ», «սահմանային անցում», «անվերջ մեծ»; «մեծ էն»
  is speech, the page writes $N$.

### 9.3 Exercises (S9), easy -> hard

| id | type | task | answer |
|---|---|---|---|
| P1 | find N | x_n = 1/n^2, eps = 0,01 | any N >= 10 (n^2 > 100) |
| P2 | find N | x_n = (2n+1)/(n+3), a = 2, eps = 0,1 | |x_n - 2| = 5/(n+3) < 0,1 <=> n > 47: any N >= 47 |
| P3 | construct (professor) | a sequence that tends to 5; one whose terms are all different from 5 and lie alternately above and below 5 | e.g. 5 + 1/n; 5 + (-1)^n/n (checked in W2) |
| P4 | define + draw (professor) | write the definition of x_n -> -inf; give an example and draw it in W2 | for every M there is N with x_n < M for all n > N (equivalently x_n < -M for M > 0); e.g. -sqrt(n) |
| P5 | negate | write "x_n does not tend to a"; use it for (-1)^n and a = 1 | there is eps > 0 such that for every N some n > N has |x_n - a| >= eps; eps = 1, odd n |
| P6 | prove | prove (2n+1)/(n+3) -> 2 by the definition | N = [5/eps] works (n > 5/eps - 3 suffices) |
| P7 | true / false, with a reason | (a) an N that works for eps = 0,1 works for eps = 0,01; (b) the reverse; (c) changing finitely many terms keeps the limit; (d) x_n > 0 for all n and x_n -> a => a > 0; (e) if infinitely many terms lie in every neighbourhood of a, then x_n -> a | (a) false (1/n: N = 10); (b) true; (c) true; (d) false; (e) false ((-1)^n, a = 1) |
| P8 | prove | x_n -> a => |x_n| -> |a|; is the converse true? | ||x_n| - |a|| <= |x_n - a|; converse false ((-1)^n) |
| P9 | three stages (professor) | x_n = n/2^n: see the plot in W2, explain in words why it tends to 0, then prove | 2^n >= n^2 for n >= 4 gives n/2^n <= 1/n |

Every exercise: statement in `.box.problem`, a folded hint that does not give the answer, the solution in
`.solution` (hidden in try-mode, «Միայն պատասխանը» / «Ցույց տալ լուծումը»). P1, P2 have a number field checked by
the page (any valid N accepted).

### 9.4 The `#exam` section

- Summary table: the eps-N form, the neighbourhood form, +inf, -inf, convergent / divergent.
- Typical mistakes: choosing N before eps or one N for all eps; thinking N must be the smallest; "terms get closer to
  a" taken as the definition; "infinitely many terms in the band" instead of "all terms after N"; strict inequalities
  kept in the limit.
- Self-check questions with folded answers; links: the umath lectures (section 4), the book's section 2.1.

## 10. Checks before the owner sees it

1. `node math_analysis/checks/sequence_limit_check.mjs`: every number on the page (smallest N values, the answers in
   9.3, the predict answers in section 6) and the W1 / W2 pure functions against brute force; the parser tables.
2. `node --check` on the two scripts; `node tools/check_site.mjs site/math-analysis/*.html` 0 errors;
   `node tools/browser_check.mjs site/math-analysis/*.html` ok (no request to YouTube before a click).
3. Armenian lint 0 errors on the page and the script.
4. A look in a real browser at 1280 px and 390 px, both themes; one clip clicked and played with the right start
   and end.
5. One independent math review of the built page (Codex), report in `math_analysis/reviews/`.
6. Then the owner reviews it locally. **Nothing is pushed under `site/` before the owner's OK**: a push deploys the
   site, and the page makes the Unlisted video reachable from there (the owner's Q15 on going public).

## 11. Build order

1. Section scaffolding: `site/math-analysis/index.html`, hub card, icon, search-index course, CONVENTIONS section.
2. `ytclip.js` + posters; one test clip on a blank copy of the page; browser check.
3. Page text S1-S8 with clips, predicts and tasks.
4. W1 and W2 with their pure functions; the node check.
5. S9 exercises, S10 `#exam`.
6. All checks (section 10), Codex review of the page, verified findings applied.
7. Owner review; push only after the OK; DECISIONS entry and session log.

## 12. Open questions for the owner (not blocking the build)

- Does the course use a problem book (Demidovich or another)? If yes, a «Խնդրագրքի խնդիրներ» section with its numbers.
- Hub card name: «Մաթեմատիկական անալիզ» or «Մաթեմատիկական անալիզ 1»?
- Should the page later go to the professor for feedback before it is linked from the video's description?

## 13. Risks

- The page depends on the video id and its timing: a re-upload or a re-cut video means new clip times (they are in
  one place, the `data-start` / `data-end` attributes, and the check compares them with
  `animations/youtube/sequence_limit.txt`).
- YouTube's `end` parameter stops playback, but the student can scrub past it; fine.
- An Unlisted video embedded on a public page is reachable by anyone who opens the page.
