# Brief: the most likely report is one you will never see

Source: Ashot Harutyunyan, deck `L-11`, slides 3-20 (AEP, typical set, compression); the patients are his example on slide
20. The picture with the curve and the touching line is ours. The bound on the number of sequences is his too (deck
`ChannelCapacity-L-13-end`, slides 11-12).

**The student can, after the video:** say why the most likely single sequence is not what one sees; explain "how many times
how rare" and read it off one picture; say what a typical sequence is; explain why n(H + ε) bits are enough and why fewer
than nH are not.

**Needs from before:** independent events, the binomial coefficient, logarithm to base 2. Entropy is explained again.

## Data (exact)

Each patient is positive with probability p = 0,1, independently. A report is a word of n letters. All checked with exact
fractions.

- **n = 10:**

  | positives | one such report | how many | together |
  |---|---|---|---|
  | 0 | 0,3487 | 1 | 0,3487 |
  | 1 | 0,0387 | 10 | 0,3874 |
  | 2 | 0,0043 | 45 | 0,1937 |
  | 3 | 0,0005 | 120 | 0,0574 |

  One more positive makes a report 9 times less likely (0,9 / 0,1), at every n. So "all negative" is always the most likely
  single report.
- **"All negative" at larger n:** 0,9^100 ≈ 2,7·10^-5; 0,9^1000 ≈ 1,7·10^-46 = 2^-152.
- **The two bells,** over the share of positives k/n: *how many reports* (C(n,k)/2^n, centre 0,5) and *what comes* (binomial
  with p = 0,1, centre 0,1). Standard deviations of the share: n = 10: 0,158 and 0,095; n = 100: 0,05 and 0,03; n = 1000:
  0,016 and 0,009. Their common area: 0,125 (n = 10), 0,010 (n = 30), 0,000002 (n = 100).
- **Surprise in bits, log2(1/p):** a positive 3,32, a negative 0,152. Average: 0,1·3,32 + 0,9·0,152 = 0,469 = H.
- **One picture, "bits per patient" over the share q:**
  - curve (how many): h(q) = -q·log2 q - (1 - q)·log2(1 - q); C(n,k) ≤ 2^(n·h(k/n));
  - line (how rare one of them is): s(q) = 0,152 + 3,17·q; one report with share q has probability exactly 2^(-n·s(q));
  - the line touches the curve at q = 0,1, height 0,469 (same height, same slope log2 9), and is above it everywhere else;
  - so all reports with share q together have probability at most 2^(-n·(s - h)). Gaps: q = 0: 0,152; 0,05: 0,024; 0,2:
    0,064; 0,3: 0,222; 0,5: 0,737. For n = 1000 and q = 0,2: at most 2^-64.
- **Typical for n = 1000, ε = 0,1** (average surprise between 0,369 and 0,569): 69 to 131 positives. Probability 0,99906.
  Their number is 2^555,7: 556 bits for the number of the report, plus 1 bit for the flag = 557. They are a share 2^-444 of
  all 2^1000 reports. Average length 557,4 bits.
- **Too few names:** 2^400 names used in the best way (most likely reports first) are used up at 81 positives and cover
  probability 0,019.
- **n = 10, ε = 0,1:** only the reports with exactly one positive are typical, probability 0,387. For 10 patients the trick does
  not work yet; say so.
- **Final task:** p = 1/2: the line is flat at height 1, touches the curve at its top; every report is typical; 1000
  patients need 1000 bits.
- **Closing question:** p = 0,01: how many bits per patient for a very long report? (h(0,01) = 0,081; never shown or said)

## Story

1. **Hook.** Ten patients, each positive with probability 0,1. Which report is the most likely? "All negative", 35 %. Now a
   thousand patients: still the most likely single report, but its probability is 10^-46: nobody will ever see it. What
   comes instead?
2. **One report against one kind of report** (n = 10, the table as growing columns): each step to the right makes one
   report 9 times rarer, but there are more of them. "How many times how rare."
3. **Question with three options,** n = 1000: what will tomorrow's report look like? a) all negative, because it is the most
   likely one; b) about 100 positives; c) about 500, because most of the possible reports look like that. Hold for the
   thinking time.
4. **n grows from 10 to 1000.** Two bells, how many and what comes, get narrower and move apart; the column of "all
   negative" melts away. Three different places on one axis: the most likely one (0), what comes (0,1), the most numerous
   (0,5). Answer b, and what is wrong in a and c.
5. **Surprise.** A negative result surprises by 0,152 bits, a positive one by 3,32. Go through a simulated report (seed
   509) and watch the average surprise per patient settle at 0,469: the law of large numbers. That average is the entropy.
   So a report that comes has a probability of about 2^(-0,469·n). "All negative" has only 0,152 per patient: too
   unsurprising to be typical.
6. **How many?** C(n,k) ≤ 2^(n·h(k/n)). Proof in one line: imagine patients who are positive with probability q = k/n; each
   of these reports then has probability 2^(-n·h(q)), and all of them together at most 1.
7. **The main picture.** The curve says how many, the line how rare each one is. They touch at one point, q = 0,1. Everywhere
   else a gap, and n multiplies the gap: there are only n + 1 kinds of reports, and each kind outside a strip around 0,1 has
   at most 2^(-n·gap). As n grows, only the strip is left, and it gets narrower.
8. **Typical** = the average surprise is within ε of H. For 1000 patients and ε = 0,1: 69 to 131 positives, 99,9 %.
9. **Compression.** Number only the typical reports: 556 bits, plus a first bit that says "typical". The rest: first bit
   "other", then the report as it is. The first bit tells how long the rest is, so it can be read back. 557,4 bits on average
   instead of 1000; with a smaller ε and a larger n as close to 0,469 per patient as we like.
10. **Not fewer.** With 400 bits there are 2^400 names. Each typical report is so rare that all these names together cover
    only 2 % of the probability, even in the best way. The entropy is the limit from both sides.
11. **Takeaway card.**
12. **Final task** (p = 1/2), solved: where does the line touch now, and how much can we save?
13. **Closing question** (not answered).

If it gets too long: shorten 10 to one sentence with the number, then drop the simulated report of 5.

## Traps (say or show it right)

- "Almost equally likely" holds in the exponent, per patient. The probabilities of two typical reports can differ by a huge
  factor: 2^-371 at 69 positives, 2^-567 at 131. Never say "typical reports have the same probability" without "per patient" or
  "about 0,469 bits each".
- "Never" means 10^-46; say once that it is possible but nobody will live to see it.
- The number of reports with 100 positives is 2^464, not 2^469; the curve is an upper bound. The dots (1/n)·log2 C(n,k)
  lie below it and rise to it as n grows; for n = 10 the distance is clearly visible.
- 2^469 names for 1000 patients cover only 0,58 of the probability; do not claim that 469 bits are enough for n = 1000. H is
  the limit for long reports.
- Both bells are drawn with the same peak height. Say on screen that the heights are scaled, or a viewer compares them.

## Colours

ORANGE: how many (the entropy curve, the bell of the numbers). BLUE: how rare one report is (surprise, the line). INK with a
glow: what comes (the bell of the probability, the touching point, the strip). RED: the report "all negative", from the hook
to the end. MUTED: axes, ticks, ghosts.

## Test shot (20-30 s, silent, 1080p60)

One axis, the share of positives from 0 to 1. For n = 10 the two bells overlap and RED "all negative" stands high at 0. n runs
to 1000: the bells narrow and part, the red column sinks to nothing. Then, on the same axis, the bells give way to the curve
and the line above it: they touch at 0,1; the gap fills; n runs again and the lit part shrinks to a bright point. Below it the
probability bell stands exactly under the touching point. At most three short Armenian captions.

## Picture notes

- n runs smoothly but columns exist only at k/n: either redraw the columns for a set of n values with cross-fades, or draw
  the outline of the exact binomial through its points. No normal approximation: compute from the exact formula with
  logarithms (`math.lgamma`).
- Use a logarithmic clock for n, or the first half of the run is invisible.
- The gap between line and curve near 0,1 is thin (0,007 at 0,13). The touching must be readable: thin lines, a zoom, or both.
- Units on the vertical axis of the main picture: "bits per patient", from 0 to about 1,8; the line leaves the picture on the
  right, that is fine.
