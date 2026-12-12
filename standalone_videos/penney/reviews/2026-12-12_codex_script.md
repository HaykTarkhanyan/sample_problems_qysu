**F1 | high | [PLAN.md:56](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:56), `casino_fair`**

Evidence: “The game always ends soon, so the argument holds.” There is no upper bound on the waiting time: starting with any number of tails has positive probability. Moreover, adding fair bets until a random stopping time needs justification.

Fix: Replace the caution with: “Stopping at a random time needs care: here each fresh pair of flips has a one-quarter chance of being heads, heads, and the total stake per flip is bounded, so the stopping theorem applies; Li gives the proof.” Show  
\(P(\text{wait}>2m)\le(3/4)^m\), and “total stake per flip: at most 3 drams.” Before adding the bets, say: “Whatever happened so far, each next bet still has average net gain zero.”

**F2 | high | [PLAN.md:66](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:66), `final_answer`**

Evidence: “So choose heads, tails or tails, heads, and the game is fair.” This contradicts the preceding example: HT beats TT with probability \(3/4\). These first picks guarantee at least half, not exactly half against every reply.

Fix: “Choose heads, tails or tails, heads, and no reply can make you the underdog. Against the best reply, each player has one half.” Replace the unconditional `1/2` beside both cards with “at least 1/2,” then show `1/2` specifically beside the optimal replies.

**F3 | high | [PLAN.md:61](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:61), `teams_solve`**

Evidence: “This balance works for any two patterns of any length.” Arbitrary unequal lengths introduce containment and simultaneous completion. For example, H and TH both first complete on the same flip whenever the sequence begins with tails, an event of probability \(1/2\). The two exclusive winning cases used here no longer describe that game.

Fix: “This balance works for any two different patterns of the same length, using independent fair flips.” Apply the same restriction to “any two patterns” in `conway`. The fixed-length formulation is explicit in [Felix’s treatment of Conway’s formula](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r35/pdf/).

**F4 | medium | [PLAN.md:57](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:57), `casino_ht`, `teams_solve`, `recipe`**

Evidence: The hook promises a method that “computes every game of this kind,” but the explanation ends with examples and “Conway’s recipe = this balance.” It never states the general procedure for obtaining the four payouts. The earlier promise “later we will see why” the reply avoids self-overlap is also never explicitly revisited.

Fix: Add this narration before the general claim: “For each possible ending, compare its final flips with the beginning of each team’s target. One matching flip contributes two drams, two contribute four, three contribute eight, and so on. Add every matching contribution, then balance the teams’ average payouts.” Animate the suffix-prefix matches. Add: “The opposite flip in our reply prevents self-overlap, so its own payout stays at eight.” Call the resulting calculation *equivalent to* Conway’s method.

**F5 | medium | [PLAN.md:63](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:63), `slip_why`**

Evidence: “Yet the slower one wins the race nine times out of fourteen: its last three flips are the other’s first three.” The overlap supplies intuition, but does not derive \(9/14\). This is the first opportunity to demonstrate the promised general method, and the plan instead asserts the result.

Fix: Show the payout table:

| Ending | THTH team | HTHH team |
|---|---:|---:|
| THTH | \(16+4=20\) | \(8+2=10\) |
| HTHH | \(0\) | \(16+2=18\) |

Then show \(10p=18(1-p)\), hence \(p=18/28=9/14\). Narrate: “When the slower pattern wins, its team leads by ten. When the faster pattern wins, its team leads by eighteen. Balancing gives eighteen out of twenty-eight, or nine out of fourteen.”

**F6 | medium | [PLAN.md:50](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:50), `wait_answer`, `wait_hh`**

Evidence: “Half of the flips are heads, so on average that takes two flips” skips the independence-based waiting-time argument. Then “a try costs three flips” states an average as a fixed cost. A try can take two flips, as in HH, three, as in THH, or longer.

Fix: For the first heads, say: “We spend one flip. Half the time we finish; half the time we start again. So the average wait is one plus half itself: two flips.” Show \(w=1+w/2=2\). For HH, replace the calculation with: “A try takes three flips on average. Half the tries restart the same problem, so the average wait is three plus half itself: six.” Label every relevant `2`, `3`, and `6` as an average.

**F7 | medium | [PLAN.md:43](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:43), `reply_answer`**

Evidence: “A half against a quarter: two to one for me.” The remaining quarter restarts the game, but the narration never explains why those restarts preserve the eventual ratio.

Fix: Add: “In the remaining quarter we start again with exactly the same chances.” Show  
\(p=\tfrac12+\tfrac14p\), followed by \(p=\tfrac23\). Narrate the final arithmetic: “Three quarters of my winning chance equals one half, so my chance is two thirds.” Label the return arrow “wait for the next heads,” because its destination currently depicts an already-observed H.

**F8 | high | [PLAN.md:64](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:64), `takeaway`; also lines 83–87**

Evidence: “Every pattern appears equally often,” “No pattern is the best,” and “in a fair casino the average number of flips equals the average payout” drop essential conditions. Different lengths have different frequencies; the two-flip game has unbeatable picks; the payout identity depends on this particular one-dram entry scheme and stopping rule.

Fix: Replace the four card rows with:

1. “Independent fair flips, equal-length patterns: equal long-run frequency, possibly different average first waits.”
2. “Three-flip reply: opposite of your second flip, then your first two. Winning chance at least \(2/3\).”
3. “Among three-flip patterns, none is unbeatable.”
4. “In this one-dram-per-flip pattern casino: average flips = average payout measured in drams.”

Match the narration to these restrictions.

**F9 | medium | [PLAN.md:37](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:37), `promise`**

Evidence: “This was not luck.” The advantage is structural, but sixteen wins is still a random sample. Even an even race produces exactly sixteen wins in twenty with probability  
\(\binom{20}{16}/2^{20}\approx0.00462055\). With the actual \(3/4\) chance, that probability is approximately \(0.18968545\).

Fix: “Sixteen wins is one random sample. But my advantage is real: in each game, my winning chance is three quarters.”

**F10 | low | [PLAN.md:39](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:39), `windows`**

Evidence: “a dashed line at 12 500, one eighth of the windows.” There are \(100000-2=99998\) windows, so one eighth is \(12499.75\), not exactly \(12500\).

Fix: Draw the line at \(12499.75\), label it “expected count ≈ 12 500,” and replace the animation description with “approximately one eighth of the windows.” The checker’s line 345 currently checks only the total number of windows, despite its more detailed check name.

**F11 | high | [check_plan_numbers.py:325](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/check_plan_numbers.py:325), all numbered beats**

Evidence: The script claims to “Check every number in … PLAN.md,” but `script_numbers()` compares calculations with constants duplicated inside the Python file. It does not read the plan’s numerical claims. `plan_text()` reads narration lengths and anchors, not mathematical values.

I changed only a temporary copy: `12 321` became `12 322`, and `6.04 and 3.98` became `9.99 and 9.99`. The unchanged checker still returned **78 checks, 0 failures**.

Fix: Make each numerical assertion compare with a value extracted from the relevant plan beat or a structured facts table inside the plan. Fail if an expected claim is missing. Add an exact check of the HT simulation total, `39840`, and its displayed rounded mean. Until that is implemented, change the docstring to “Checks reference calculations; does not validate numerical transcription in PLAN.md.”

**F12 | medium | [check_plan_numbers.py:458](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/check_plan_numbers.py:458), whole-plan budget**

Evidence: “no budget table yet, per-beat length checks skipped.” The budget table is explicitly required, but the checker accepts its absence. Line 505 also substitutes `6000–9800` for the brief’s `7000–9500`, allowing the current 9770 characters to pass without an approved revised limit. Line 492 omits the three-second `slip_claim` ring.

Fix: Require `<!-- budget:penney -->` and its table; fail when absent. Check the stated `7000–9500` range unless the owner approves another. Include all pauses explicitly:
\[
9770(60/700)+18+3+32(0.35)+3=872.63\text{ seconds}.
\]
The current formula gives \(869.63\) seconds.

**F13 | medium | [PLAN.md:36](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:36), `hook`, `promise`**

Evidence: At the plan’s own speaking rate, “I win sixteen” starts at 31.54 seconds. “Stay to see why” arrives around 48.09 seconds including the first beat pad. The required shock and promise therefore miss the first thirty seconds.

Fix: Replace the opening narration with:

“You choose first: heads, heads, tails. I choose tails, heads, heads. We flip a fair coin, checking the last three after every flip. The first pattern wins a hundred drams. Each triple has chance one eighth, yet I win sixteen of these twenty games. I will show why, and how to beat any first pick.”

This is 296 characters, approximately 25.37 seconds. Retie the opening animation anchors to it.

**F14 | medium | [PLAN.md:42](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:42), `reply_ask`; earlier `promise`**

Evidence: The promise already shows HTH answered by HHT. It also explicitly guarantees a reply winning at least two thirds, ruling out option c, “no reply wins more than half.” The quiz tests recall of a revealed answer rather than prediction. Its “best” wording also asks about all seven replies before that comparison has been established.

Fix: Keep the reply cards face down during the promise. Change the question to “Which of these two replies wins more often?” Use options “THT,” “HHT,” and “the same chance.” After the tree and symmetry demonstrations, explicitly conclude: “The opposite gives one half; heads, heads, tails gives two thirds. The two replies are not equally good.”

**F15 | high | [PLAN.md:31](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:31), all visual beats**

Evidence: The plan moves directly from “Colours” to “Beats.” It omits the required layout section, title placement, font sizes, and layout risks. Descriptions such as “small MUTED line,” “upper right,” and “lower half” provide no way to verify the dense casino, chart, and predict screens against the frame or minimum sizes.

Fix: Add a persistent title at \(y=3.6\), Text 30; Arial labels at least Text 22; formulas at least MathTex 28; and content bounds inside \(x=\pm6.8\), \(y=-3.7\) to \(3.1\). Specify separate bounding regions and clearance for every dense screen, particularly `wait_ask`, `casino_pay`, and `teams_solve`. Explicitly require line wrapping instead of shrinking below the minimum. Resolve Q5 by specifying INK for predict cards, pause signs, rings, and slip headings.

**F16 | medium | [PLAN.md:66](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:66), `final_answer`; also `slip_why`**

Evidence: The final comparison specifies “three rows … my chance as a bar, a dashed line at one half,” but no numerical axis. The waiting-time bars in `slip_why` likewise have endpoint numbers without a stated common scale. This repeats the owner’s missing-axis concern.

Fix: Give the final chart a horizontal probability axis from 0 to 1, ticks \(0,\tfrac12,1\), and label “reply’s winning chance.” Use HH, TH, TT as category labels. Give the waiting-time comparison a common zero baseline and an axis labelled “average flips,” with ticks 0, 10, 20.

**F17 | medium | [PLAN.md:49](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:49), `wait_ask`; also `casino_play`, `teams`**

Evidence:

- Both HH and HT target cards appear at “Take two flips”; HT is not named until approximately 7.29 seconds.
- The third gambler appears at “He bets both,” approximately 10.46 seconds, but is introduced aloud at “a third came in,” approximately 15.09 seconds.
- `teams` plays the entire five-flip game before explaining which pattern each team bets on.

Fix: Reveal HH at “until heads, heads appears” and HT at “the same for heads, tails.” Rewrite the third-flip narration: “Before the next flip, a third gambler joins and bets on heads. The second stakes his two drams on heads too. Heads: the second now holds four, the third two.” In `teams`, name both targets before starting playback, splitting setup and demonstration into separate beats if necessary.

**F18 | medium | [PLAN.md:62](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:62), `slip_claim`, `takeaway`**

Evidence: `slip_claim` clears everything and leaves only its heading until “the shorter average wait,” approximately 5.14 seconds into the beat. `takeaway` similarly leaves only its heading for approximately 3.17 seconds. Both exceed the roughly two-second near-empty-screen limit.

Fix: Keep the previous picture until the claim frame appears at “The claim,” approximately 1.63 seconds. In `takeaway`, retain the previous picture until row 1 starts appearing at “Every pattern,” then clear it.

**F19 | medium | [PLAN.md:65](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:65), `final_ask`, `teaser`**

Evidence: “the takeaway card fades,” and the closing frame instead holds sixteen patterns and a question mark. Rule 10 and the brief explicitly require the takeaway card to remain on the last frame.

Fix: At the end of `teaser`, restore the takeaway card and retain a short separate caption, “Four flips: your best first pick?” Hold that composition for three seconds.

**F20 | medium | [PLAN.md:41](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:41), `race_hh`; also `casino_pay`, `casino_ht`**

Evidence: “the first tails completes your pattern, while mine has not even begun.” At that tails, THH has begun: its first letter has just appeared, which the animation itself emphasizes.

Fix: “The first tails completes your pattern. There was no tails before those heads, so my pattern could not have finished first.”

Also replace “the one who came two flips ago” in the casino beats with “the gambler who joined just before the penultimate flip.” This avoids an arrival-index ambiguity when translated.

**F21 | low | [PLAN.md:46](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/standalone_videos/penney/PLAN.md:46), `table`; also `race_hh`, `wait_hh`**

Evidence: “A computer tried every other reply” leaves exact calculation versus simulation unclear and repeats the owner’s objection to describing the computer as playing the game. The simulation captions also use decimal points, contrary to house notation.

Fix: Say: “We calculated all seven replies exactly. This recipe gives the largest winning chance in every column.” Use captions “Simulation: 10 000 games; 7447 wins” and “Simulation: 10 000 runs each; approximately 6,04 and 3,98 flips.” The underlying means are \(60427/10000=6.0427\) and \(39840/10000=3.984\).

Checks run:

- Read the requested plan, checker, brief, previous plan, both owner-note files, authoring guidance, and narration rules.
- Ran an unchanged temporary copy of the checker: **78 checks, 0 failures**. Ran the temporary numerical-mutation test described in F11.
- Independently solved 308 ordered races and 28 waiting-time problems using exact fractions and a separate state model. Reproduced the seed-509 games, window counts, simulation totals, clump positions, and gambler payouts.
- Independently checked all 285 anchors: no missing, repeated, or out-of-order phrases. Recomputed narration lengths, cue times, and pauses.
- Checked history using [Gardner’s 1974 publisher record](https://www.scientificamerican.com/article/mathematical-games-1974-10/), [Miller’s 2019 paper and Gardner quotation](https://arxiv.org/pdf/1904.09888v2), [Felix’s account of Conway, Li, and Guibas–Odlyzko](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r35/pdf/), and the [1981 publisher record](https://www.sciencedirect.com/science/article/pii/0097316581900054). The original Penney 1969 and Li 1980 texts were not directly inspected.
- No repository files were changed, and no git commands were run. No render was performed; actual rendered overlaps and Armenian TTS timing remain untested.