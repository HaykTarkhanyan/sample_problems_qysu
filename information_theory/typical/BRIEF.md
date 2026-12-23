# Brief: the most likely report is one you will never see

Source: Ashot Harutyunyan, deck `L-11`, slides 3-20 (AEP, typical set, compression); the patients are his example on slide
20. The bound on the number of sequences is his too (deck `ChannelCapacity-L-13-end`, slides 11-14). The picture with the
curve and the touching line is ours. Checked by Codex on 2026-12-23 (`../reviews/2026-12-23_codex_plans.md`; F-numbers refer
to it).

**The student can, after the video:** say why the most likely single sequence is not what one sees; explain "how many times
how rare" and read it off one picture; say what a typical sequence is; explain why about H bits per patient are enough on
average, and why fewer are not.

**Needs from before:** independent events, the binomial coefficient, logarithm to base 2. Entropy is explained again.

## Data (exact)

Each patient is positive with probability p = 0,1, independently. A report is a word of n letters. All checked with exact
fractions; rounded values get ≈ on screen.

- **n = 10** (first four rows; the rest together is 0,0128):

  | positives | one such report | how many | together |
  |---|---|---|---|
  | 0 | 0,3487 | 1 | 0,3487 |
  | 1 | 0,0387 | 10 | 0,3874 |
  | 2 | 0,0043 | 45 | 0,1937 |
  | 3 | 0,0005 | 120 | 0,0574 |

  One more positive makes a report 9 times less likely (0,9 / 0,1), at every n. So "all negative" is always the most likely
  single report.
- **"All negative" at larger n:** 0,9^100 ≈ 2,7·10^-5; 0,9^1000 ≈ 1,75·10^-46 ≈ 2^-152.
- **The two bells,** over the share of positives k/n: *how many reports* (C(n,k)/2^n, centre 0,5) and *what comes* (binomial
  with p = 0,1, centre 0,1). Peaks: n = 10: 0,246 and 0,387; n = 30: 0,144 and 0,236; n = 100: 0,080 and 0,132; n = 1000:
  0,025 and 0,042.
- **Surprise in bits, log2(1/p):** a positive 3,32, a negative 0,152. Average: 0,1·3,32 + 0,9·0,152 = 0,469 = H. The surprise
  of a report is the sum over its patients, because they are independent.
- **One picture, "bits per patient" over the share q:**
  - dots, how many reports there really are: (1/n)·log2 C(n,k); at q = 0,1: 0,332 for n = 10, 0,464 for n = 1000;
  - curve, an upper bound for the dots: h(q) = -q·log2 q - (1 - q)·log2(1 - q), with 0·log2 0 = 0; C(n,k) ≤ 2^(n·h(k/n));
  - line, the surprise of one report: s(q) = -log2 0,9 + q·log2 9 ≈ 0,152 + 3,17·q; one report with share q has probability
    exactly 2^(-n·s(q));
  - the line touches the curve at q = 0,1, height 0,469 (same height, same slope log2 9; the curve bends strictly
    downwards), and is above it everywhere else;
  - so all reports with share q together have probability at most 2^(-n·(s - h)). Gaps: q = 0: 0,152; 0,05: 0,024; 0,13:
    0,007; 0,2: 0,064; 0,3: 0,222; 0,5: 0,737. For n = 1000 and q = 0,2: at most 2^-64.
- **A band of fixed width:** ε = 0,1 in surprise is q = 0,1 ± 0,0315. Probability outside it: 0,24 (n = 100), 0,067 (n = 300),
  0,0009 (n = 1000), 2·10^-8 (n = 3000).
- **Typical for n = 1000, ε = 0,1** (surprise per patient between 0,369 and 0,569): 69 to 131 positives. Probability 0,99906.
  Their number is about 2^555,7: 556 bits for the number of the report, plus 1 bit for the flag = 557. They are a share 2^-444
  of all 2^1000 reports. Average length with the flag code (the others 1 + 1000 bits): 557,4 bits.
- **Too few names:** 2^400 names used in the best way, the most likely reports first: enough for all reports with up to 80
  positives and a third of those with 81. They cover probability 0,019.
- **n = 10, ε = 0,1:** only the reports with exactly one positive are typical, probability 0,387.
- **Final task:** p = 1/2, 1000 patients. The line is flat at height 1 and touches the curve at its top; every report has
  probability 2^-1000 and is typical, "all negative" too. With names of 999 bits only half of the reports get one.
- **Closing question:** p = 0,01 and ε = 0,1: can "all negative" be typical, although its probability goes to 0? (yes: 0,0145
  against H = 0,0808, difference 0,066; never shown or said)

## Story

1. **Hook.** Ten patients, each positive with probability 0,1. Which report is the most likely? "All negative", 35 %. Now a
   thousand patients: still the most likely single report, but its probability is about 10^-46: nobody will ever see it. How
   can the most likely report be so unlikely, and what comes instead?
2. **One report against one kind of report** (n = 10, the table as growing columns): each step to the right makes one
   report 9 times rarer, but there are more of them. "How many times how rare."
3. **Question with three options,** n = 1000: about how many positives will there be in tomorrow's report? a) none, because
   that is the most likely report; b) about 100, because every tenth is positive on average; c) about 500, because most of
   the possible reports look like that. Neither bell is on the screen yet. Hold for the thinking time.
4. **n grows: 10, 30, 100, 1000.** Two bells, how many and what comes: their centres stay, they get narrower and part; "all
   negative" sinks away. Three different places on one axis: the most likely one (0), what comes (0,1), the most numerous
   (0,5). Answer b, and what is wrong in a and c.
5. **Surprise.** A negative result surprises by 0,152 bits, a positive one by 3,32. The surprise of a report is the sum, so
   per patient it is an average, and by the law of large numbers it comes close to 0,469. That number is the entropy. "All
   negative" has only 0,152 per patient: too unsurprising to be typical.
6. **How many?** C(n,k) ≤ 2^(n·h(k/n)). Proof in one line: imagine patients who are positive with probability q = k/n; each
   of these reports then has probability 2^(-n·h(q)), and all of them together at most 1.
7. **The main picture.** The dots say how many, the curve is their roof, the line says how rare each one is. First one exact gap,
   dot to line, then the smaller gap curve to line that the proof uses. Line and curve touch at one point, q = 0,1. Everywhere
   else there is a gap, and n multiplies it. Choose any fixed band around 0,1: outside it there are at most n + 1 kinds of
   reports, each with at most 2^(-n·gap), so their total goes to 0. The band stays, what comes gets narrower inside it.
8. **Typical** = the surprise per patient is within ε of H, that is 2^(-n(H+ε)) ≤ P(report) ≤ 2^(-n(H-ε)). For 1000 patients
   and ε = 0,1: 69 to 131 positives, 99,9 %.
9. **Enough.** Each typical report has at least probability 2^(-n(H+ε)), so there are at most 2^(n(H+ε)) of them. Number only
   these: 556 bits here, plus a first bit that says "typical". The rest: first bit "other", then the report as it is. The
   first bit tells how long the rest is, so it can be read back. 557,4 bits on average instead of 1000; for longer reports
   and a smaller ε as close to 0,469 per patient, on average, as we like.
10. **Not fewer.** With 400 bits there are 2^400 names. Give them to the most likely reports, from the left: they end at 81
    positives, at the left foot of the bell of what comes, and cover 2 % of it. In general: each typical report has at most
    probability 2^(-n(H-ε)), so 2^(n·R) names with R < H cover less and less.
11. **Takeaway card.**
12. **Final task** (p = 1/2), solved: where does the line touch now? If the names are one bit shorter, 999 bits, how many of the
    reports are left without a name?
13. **Closing question** (not answered).

Length 9 to 11 minutes with all pauses and holds. If it gets too long, cut repetition, never the reasons in 9 and 10: first the
numbers of the fixed band at n = 100 and 300, then the general sentence of 10 becomes one line on the card.

## Traps (say or show it right)

- The band has a fixed width; it does not shrink to the touching point (F2). Exactly 100 positives has probability only 0,042.
- "Close to H" is about the surprise per patient. The probabilities of two typical reports differ by a huge factor: 2^-371 at
  69 positives, 2^-567 at 131. Never "typical reports have the same probability".
- Two budgets, do not mix them (F1): the flag code uses 557,4 bits **on average** and loses nothing; "2^400 names" is a fixed
  length and asks which part of the probability gets a name. The 0,019 comes from filling the names from the left, not from
  the rarity of typical reports.
- For ten patients the typical set covers only 39 %, but do not say that the code fails there: it needs 8,7 bits on average
  (4 + 1 or 11), less than 10 (F3). Slide 20 uses 6 bits for the typical ones.
- "Never" means 10^-46; say once that it is possible but nobody will live to see it.
- The curve is an upper bound: the dots lie below it and rise to it (F6). The touching is between line and curve, not
  between line and dots.
- 2^469 names for 1000 patients cover only 0,58; H is the limit for long reports. Do not claim that 469 bits are enough here.

## Colours

ORANGE: how many (the entropy curve, its dots, the bell of the numbers). BLUE: how rare one report is (surprise, the line). INK
with a glow: what comes (the bell of the probability, the touching point, the band). RED: the report "all negative", from the
hook to the end. MUTED: axes, ticks, ghosts.

## Test shot (20-30 s, silent, 1080p60)

One axis, the share of positives from 0 to 1. For n = 10 the two bells overlap and RED "all negative" stands high at 0. n goes
to 1000: the bells narrow and part, the red column sinks to nothing. Then, on the same axis, the bells give way to the dots,
the curve and the line above it: they touch at 0,1, the gap fills everywhere else. The fixed band around 0,1 lights up, and
below it the bell of what comes gets narrower inside the band while n grows once more. At most three short Armenian captions.

## Picture notes

- Exact masses only, computed with logarithms (`math.lgamma`), no normal approximation. Both bells share one vertical scale in
  every frame, with visible ticks; when the scale has to change, the ticks move with it (F7).
- Between the named n the grid of k/n changes. Either cross-fade fixed groups for a list of n values, or update the points of
  a fixed pool of columns; never swap submobjects during an animation (`_learnings/2026-12-22-2001_*`, F15).
- The gap near 0,1 is thin: an inset or a zoom on the touching point, with the 0,007 at q = 0,13.
- Vertical axis of the main picture: "bits per patient", from 0 to about 1,8. The line leaves the picture at q ≈ 0,52: an arrow
  there, so that nobody thinks it ends.
