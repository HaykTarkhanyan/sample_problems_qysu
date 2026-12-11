# Codex brainstorm: 30 standalone video ideas

Raw report from Codex (gpt-6-astra, reasoning xhigh, live web search), 2026-12-11, kept as written. It got the brief
(`codex_prompt.md`) and the list of videos already made, not Claude's ideas. The merged, checked list is
`IDEAS.md`; its IDs (V1...) are the ones to use. Links below come from Codex's searches and were not opened one by one.

---

I would start with **100 prisoners, de Bruijn sequences, the chessboard coin puzzle, and Conway’s soldiers**. They have the same appeal as Josephus: simple rules, an unexpected mathematical structure, and a solution the viewer can reuse.

I checked `animations/README.md` and excluded its existing topics. The research included the [SoME2 winners](https://www.3blue1brown.com/blog/some2/), [SoME3 selections](https://3blue1brown.substack.com/p/some3-results), and the channel references below. SoME’s successful entries support a useful editorial direction: begin with a concrete object or activity, then introduce the mathematics needed to understand it. I also consulted the [publisher’s Concrete Mathematics sample](https://ptgmedia.pearsoncmg.com/images/9780201558029/samplepages/9780201558029.pdf) and Dartmouth’s [Peter Winkler puzzle collection announcement](https://home.dartmouth.edu/news/2023/10/math-puzzles-public).

The scores below are editorial judgments for your audience, not predictions based on view counts. **Difficulty:** 1 means accessible to almost any first-year student; 5 means demanding even with the stated prerequisites. **Share:** likelihood that the result makes someone want to show a friend. Existing coverage means verified examples, not a definitive ranking of every video online. Related references are explicitly identified.

---

**1. How 100 People Can Share One Piece of Luck**  
*Combinatorics, probability*

**First 20 seconds:** Show 100 numbered boxes and a success counter collapsing toward zero. “Each person may open only half the boxes. Everyone must find their own number. Random guessing almost never works. A coordinated strategy succeeds more than 30% of the time.”

**Precise problem:** A uniformly random permutation of labels 1–100 is hidden in numbered boxes. Each participant may inspect 50 boxes, without communicating or changing anything. Find a strategy with group success probability above 30%, and calculate that probability.

**Solution arc:**

- Participant \(i\) opens box \(i\), then the box whose number was just revealed, continuing this way.
- Turn the permutation into disjoint cycles. Everyone succeeds exactly when every cycle has length at most 50.
- For \(k>50\), the probability of a \(k\)-cycle is \(1/k\), by counting its members, cyclic order, and the remaining permutation.
- These long-cycle events are mutually exclusive. Success is therefore
  \[
  1-\sum_{k=51}^{100}\frac1k\approx31.18\%.
  \]
- The aha: each individual still has a 50% chance. The strategy changes how their successes depend on one another.

**Prerequisites:** Year 1 discrete mathematics and probability.

**Animation:** Boxes unfold into cycles; independent success indicators become entire groups that succeed or fail together.

**Viewer task:** A helper may inspect everything and swap two labels before the game. Can success be guaranteed? **Answer:** Yes. Split the only cycle longer than 50, if one exists, into two cycles of length at most 50.

**Existing coverage:** Veritasium, [The Riddle That Seems Impossible Even If You Know the Answer](https://www.youtube.com/watch?v=iSNsgj1OCLA).

**Fresh angle and critique:** Make dependence, rather than the prison story, the central discovery. **Heavily covered in English.** Proving this strategy globally optimal would exceed the proposed scope.

**Difficulty: 3/5. Share: 5/5.**

---

**2. Every Four-Digit PIN in Just 10,003 Keystrokes**  
*Combinatorics, graph algorithms*

**First 20 seconds:** A fictional keypad keeps checking its last four digits. “Trying all PINs separately takes 40,000 key presses. Can we guarantee trying every PIN with barely 10,000?”

**Precise problem:** A lock checks every consecutive block of four typed decimal digits, including leading zeros. There is no reset or lockout. Find the shortest string containing all 10,000 possible PINs.

**Solution arc:**

- A string of length \(L\) contains only \(L-3\) four-digit windows, so \(L\ge10,003\).
- Start with a manageable binary example. Make three-digit strings into directed edges between their two-digit prefixes and suffixes.
- Every vertex has equal incoming and outgoing degree, and the graph is strongly connected. Explain how joining closed trails produces an Euler circuit.
- Reading its edge labels gives a cyclic de Bruijn sequence containing every code exactly once.
- For decimal four-digit codes, write the 10,000-symbol cycle and repeat its first three digits. The lower bound is attained.

**Prerequisites:** Year 1–2 discrete mathematics; basic graph terminology.

**Animation:** A sliding digit window becomes an edge moving through a graph. Used edges light up.

**Viewer task:** What is the shortest linear string containing every four-bit word? **Answer:** \(2^4+3=19\) bits.

**Existing coverage:** UPV, [De Bruijn Sequences](https://www.youtube.com/watch?v=wMuLbhDRgog).

**Fresh angle and critique:** Present it as designing a shortest exhaustive test sequence for software. **Excellent fit**, provided the keypad’s unusual checking rule is explicit.

**Difficulty: 3/5. Share: 5/5.**

---

**3. Why You Cannot Just Divide by Six**  
*Combinatorics, symmetry*

**First 20 seconds:** Six red-or-blue beads rotate around a ring. “There are 64 arrangements. Rotating a necklace changes nothing. So are there \(64/6\) necklaces?”

**Precise problem:** Count six-bead necklaces using two colors, with rotations identified but reflections considered different.

**Solution arc:**

- Show why orbit sizes differ: a monochromatic necklace has one labeled arrangement; an alternating necklace has two.
- Count pairs consisting of a coloring and a rotation that preserves it.
- Explain why each rotational equivalence class contributes exactly six such pairs. This proves Burnside’s averaging rule.
- The six rotations fix \(64,2,4,8,4,2\) colorings, respectively.
- Their average is \(84/6=14\).

**Prerequisites:** Year 1 counting. Group theory terminology can be introduced afterward.

**Animation:** Necklaces rotate into equivalence classes; bead positions merge into cycles under each rotation.

**Viewer task:** How many two-color necklaces have five beads, again identifying rotations only? **Answer:** \((32+4\cdot2)/5=8\).

**Existing coverage:** DON’T PANIC MATH, [The Secret to Counting Symmetries: Burnside’s Lemma](https://www.youtube.com/watch?v=fu3wZYhuTuY), covers the same method through other coloring problems.

**Fresh angle and critique:** Let viewers discover the failure of “divide by the number of symmetries” before stating the lemma. **Moderate surprise**, with a strong course connection. Adding bracelets or full Pólya enumeration would overcrowd the episode.

**Difficulty: 3/5. Share: 3/5.**

---

**4. Odd Pieces and Different Pieces: Why the Counts Always Match**  
*Combinatorics, generating functions*

**First 20 seconds:** Two machines break 12 into sums. One allows only odd summands; the other forbids repeated summands. “These rules look unrelated. Why do the machines always produce the same number of answers?”

**Precise problem:** Prove that, for every positive integer \(n\), partitions of \(n\) into odd parts are equinumerous with partitions into distinct parts.

**Solution arc:**

- Represent repeated odd parts as stacks of equal blocks.
- Write each multiplicity in binary. Seven copies of 3 become blocks of sizes \(3,6,12\).
- Different resulting parts cannot collide: every positive integer has a unique decomposition into an odd number times a power of two.
- Reverse the process by splitting each distinct part into copies of its odd component.
- Finish with the generating-function identity
  \[
  \prod_{j\ge1}(1+x^j)=\prod_{\substack{j\ge1\\j\text{ odd}}}\frac1{1-x^j},
  \]
  interpreted coefficient by coefficient.

**Prerequisites:** Year 1 discrete mathematics; binary notation. Generating functions are optional enrichment.

**Animation:** Equal blocks merge in pairs, like binary carries.

**Viewer task:** Transform \(3+3+3+1+1+1+1\) into distinct parts. **Answer:** \(6+3+4\).

**Existing coverage:** Wolfram Demonstrations Project, [The Number of Partitions into Odd Parts Equals the Number of Partitions into Distinct Parts](https://www.youtube.com/watch?v=3UFzqTHZ0wQ).

**Fresh angle and critique:** Build the episode around a reversible “partition compressor.” **Less immediately dramatic than a game**, but the animation explains the proof rather than merely decorating it.

**Difficulty: 2/5. Share: 3/5.**

---

**5. Two Equally Likely Coin Patterns, but One Wins Three Times as Often**  
*Probability, finite-state reasoning*

**First 20 seconds:** Two players select HHT and THH. A fair coin starts flipping. “Both patterns have probability \(1/8\). Why should you strongly prefer THH?”

**Precise problem:** Toss a fair coin independently until HHT or THH first appears as a consecutive pattern. Find each player’s winning probability.

**Solution arc:**

- Separate “appears in a particular three-toss window” from “appears first.”
- If the first two tosses are HH, the first subsequent T completes HHT before THH can occur.
- Otherwise, a T appears before the first consecutive HH. That first HH is immediately preceded by T, so THH wins.
- Therefore HHT wins with probability \(1/4\), and THH with \(3/4\).
- Recast this argument as a small state diagram, showing how remembered suffixes replace the entire toss history.

**Prerequisites:** Year 1 probability; no Markov-chain course required.

**Animation:** A moving three-character window, competing pattern trackers, and a small state machine.

**Viewer task:** Replace HHT with HHH, keeping THH as its opponent. Who wins how often? **Answer:** HHH wins only if the first three tosses are HHH, so THH wins with probability \(7/8\).

**Existing coverage:** Numberphile, [Penney’s Game](https://www.youtube.com/watch?v=Sa9jLWKrX0c).

**Fresh angle and critique:** Explain the advantage through overlapping patterns and memory. **The main proof is short**; use prediction rounds and the state-machine interpretation to earn eight minutes.

**Difficulty: 2/5. Share: 5/5.**

---

**6. The Dice That Refuse to Be Ranked**  
*Probability, games*

**First 20 seconds:** Four dice form a circular leaderboard. “Choose your die first. I can then choose one that beats it two-thirds of the time. This works whichever die you choose.”

**Precise problem:** For fair dice
\[
A=(0,0,4,4,4,4),\quad B=(3,3,3,3,3,3),
\]
\[
C=(2,2,2,2,6,6),\quad D=(1,1,1,5,5,5),
\]
prove \(A\) beats \(B\), \(B\) beats \(C\), \(C\) beats \(D\), and \(D\) beats \(A\), each with probability \(2/3\).

**Solution arc:**

- Use a \(6\times6\) outcome grid to establish the first two comparisons.
- For \(C\) versus \(D\), separate C’s 6s from its 2s.
- For \(D\) versus \(A\), separate D’s 5s from its 1s.
- Assemble the four comparisons into a directed cycle.
- Compare expected values with winning probabilities. They answer different questions.

**Prerequisites:** Year 1 probability and expectation.

**Animation:** Dice unfold into face lists; winning cells fill outcome grids; arrows form a cycle.

**Viewer task:** Which wins more often, A or C? **Answer:** A wins with probability \((4/6)(4/6)=4/9\), so C wins with \(5/9\).

**Existing coverage:** Numberphile, [The Most Powerful Dice](https://www.youtube.com/watch?v=zzKGnuvX6IQ).

**Fresh angle and critique:** Turn it into an investigation of what a leaderboard can and cannot summarize. **Very covered in English.** The calculations alone are too slight for ten minutes without viewer participation.

**Difficulty: 1/5. Share: 5/5.**

---

**7. Why a Ten-Minute Bus Service Makes You Wait More Than Five Minutes**  
*Probability, sampling bias*

**First 20 seconds:** Buses alternate between two-minute and eighteen-minute gaps. The timetable says “average interval: ten minutes.” “If you arrive without checking the timetable, is your average wait five minutes?”

**Precise problem:** A service repeats gaps of 2 and 18 minutes. A passenger’s arrival time is uniform over the 20-minute cycle. Calculate the expected wait and generalize to a periodic schedule.

**Solution arc:**

- A random arrival falls in the long gap with probability \(18/20\), not \(1/2\).
- Conditional on landing in a gap of length \(L\), the mean remaining wait is \(L/2\).
- Thus the mean wait is
  \[
  \frac{2^2+18^2}{2(2+18)}=8.2\text{ minutes}.
  \]
- For gaps \(L_1,\ldots,L_m\), derive
  \[
  \mathbb E[W]=\frac{\sum L_i^2}{2\sum L_i}.
  \]
- Express this as \(\mu/2+\sigma^2/(2\mu)\), where the mean and variance refer to equally weighted gaps.

**Prerequisites:** Year 1 probability; variance helps.

**Animation:** Random passenger arrivals land on a timeline, visibly accumulating in longer gaps.

**Viewer task:** Alternate gaps of 5 and 15 minutes. What is the mean wait? **Answer:** \(6.25\) minutes.

**Existing coverage:** Dr Barker, [The Inspection Paradox Explained](https://www.youtube.com/watch?v=mKGmH-9K0xU).

**Fresh angle and critique:** Use a fictional Yerevan commute. **Do not present the numbers as measurements of local transport.** The surprise is relatable, though less spectacular than the puzzle episodes.

**Difficulty: 2/5. Share: 4/5.**

---

**8. Why the Best Time to Stop Looking Is About 37% of the Way Through**  
*Probability, algorithms, calculus*

**First 20 seconds:** Candidates appear one at a time and disappear permanently when rejected. “You must choose the best, but you cannot return to anyone. Why does the number \(1/e\) appear?”

**Precise problem:** There are \(n\) distinctly ranked candidates in uniformly random order. Only relative ranks are visible. Rejection is permanent, and only choosing the overall best counts as success. Find an optimal stopping rule.

**Solution arc:**

- Never accept a candidate who is not the best seen so far.
- Use backward induction: accepting a record at position \(k\) succeeds with probability \(k/n\), while the optimal continuation value decreases as opportunities disappear. This yields a cutoff rule.
- Reject the first \(r\), then accept the next record. Its success probability is
  \[
  P_r=\frac r n\sum_{k=r+1}^{n}\frac1{k-1}.
  \]
- For large \(n\), with \(r/n\approx x\), this approaches \(-x\log x\).
- Differentiate: the maximum occurs at \(x=1/e\), with limiting success probability \(1/e\).

**Prerequisites:** Year 2 probability, elementary calculus, backward induction.

**Animation:** Candidate cards, a rising benchmark, and a cutoff slider linked to a probability graph.

**Viewer task:** For four candidates, how many should you automatically reject? **Answer:** One; success probability \(11/24\).

**Existing coverage:** Numberphile, [Mathematical Way to Choose a Toilet](https://www.youtube.com/watch?v=ZWib5olGbQ0), with an [extended mathematical ending](https://www.youtube.com/watch?v=XIOoCKO-ybQ).

**Fresh angle and critique:** Let viewers operate the rule before deriving it. **Ten-minute proof risk:** explaining why cutoff rules are optimal needs real time. Avoid presenting this idealized model as universal dating or career advice.

**Difficulty: 4/5. Share: 4/5.**

---

**9. You Will Reach Home, but the Average Journey Takes Forever**  
*Probability, analysis*

**First 20 seconds:** A walker starts one step from home and chooses left or right by coin toss. “The probability of eventually reaching home is one. The expected number of steps is infinite. How can both statements be true?”

**Precise problem:** A simple symmetric random walk starts at 1 on the integers. Let \(T\) be its first hitting time of 0. Prove \(\Pr(T<\infty)=1\) but \(\mathbb E[T]=\infty\).

**Solution arc:**

- Temporarily stop the walk at either 0 or a distant barrier \(M\).
- First-step equations give probability \(1-i/M\) of reaching 0 first from \(i\).
- From 1, the probability of eventually reaching home is at least \(1-1/M\) for every \(M\), hence equals one.
- The corresponding expected exit time satisfies
  \[
  u_i=1+\tfrac12u_{i-1}+\tfrac12u_{i+1},\qquad u_0=u_M=0,
  \]
  yielding \(u_i=i(M-i)\).
- The unrestricted journey lasts at least as long as this stopped journey. Thus \(\mathbb E[T]\ge M-1\) for every \(M\).

**Prerequisites:** Year 2 probability; simple recurrences and limits.

**Animation:** Many walkers, a movable barrier, and rare long excursions that keep disrupting sample averages.

**Viewer task:** With barriers at 0 and 10, starting at 3, find the expected exit time. **Answer:** \(3(10-3)=21\) steps.

**Existing coverage:** MIT OpenCourseWare, Tom Leighton’s [Random Walks lecture](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/lecture-25-random-walks/). This is a lecture reference, not a short competing explainer.

**Fresh angle and critique:** Make the moving finite barrier the proof’s central object. **Strong but demanding:** budget 11–12 minutes.

**Difficulty: 4/5. Share: 5/5.**

---

**10. A Family Tree Containing Every Positive Fraction Exactly Once**  
*Number theory, recursion*

**First 20 seconds:** A tree grows from \(1/1\). “Somewhere in this tree is \(355/113\). Somewhere is your favorite positive fraction. None appears twice.”

**Precise problem:** Starting from \(a/b=1/1\), give every node the children
\[
\frac a{a+b},\qquad \frac{a+b}{b}.
\]
Prove that the tree contains every positive reduced rational exactly once.

**Solution arc:**

- The child operations preserve coprimality.
- Any reduced \(a/b<1\) can only have parent \(a/(b-a)\).
- Any reduced \(a/b>1\) can only have parent \((a-b)/b\).
- Running backward strictly decreases \(a+b\), so every fraction eventually reaches \(1/1\).
- The parent is unique at each step, proving both completeness and absence of duplicates.

**Prerequisites:** Year 1 number theory, induction, recursion.

**Animation:** Grow the tree, then pull a chosen fraction backward along its unique ancestry.

**Viewer task:** Find the left/right address of \(5/3\). **Answer:** Right, left, right:
\[
1/1\to2/1\to2/3\to5/3.
\]

**Existing coverage:** Gordon Hamilton, [Dressed Up Fractions and the Calkin Wilf Tree](https://www.youtube.com/watch?v=CvknDvN6TQo). I did not verify a dominant large-channel treatment of this exact construction.

**Fresh angle and critique:** Treat the proof as a reversible algorithm that gives fractions addresses. **Less immediate spectacle**, but exceptionally clean and close to Josephus in spirit.

**Difficulty: 2/5. Share: 4/5.**

---

**11. The Number That Rotates When You Multiply It**  
*Number theory, modular arithmetic*

**First 20 seconds:** Multiply 142857 by 2, 3, 4, 5, and 6. The same six digits keep rotating. “Is this a coincidence, or are we watching long division work?”

**Precise problem:** Explain why the first six positive multiples of 142857 are cyclic rotations of its digits.

**Solution arc:**

- Establish \(1/7=0.\overline{142857}\), so \(142857=(10^6-1)/7\).
- Multiplying a repeating decimal by 10 rotates its repeating block after removing the integer part.
- Track the remainders \(10^j\bmod7\): \(1,3,2,6,4,5\).
- Because these exhaust the nonzero residues, the six fractions \(a/7\) correspond to the six rotations.
- Interpret the cycle length as the multiplicative order of 10 modulo 7.

**Prerequisites:** Year 1 number theory; modular arithmetic.

**Animation:** A six-digit ring rotates alongside a remainder wheel and long-division machine.

**Viewer task:** Does \(1/13\) produce all twelve nonzero numerators by rotating one block? **Answer:** No. Its period is six, so one rotation orbit contains only six numerators.

**Existing coverage:** Numberphile, [Cyclic Numbers](https://www.youtube.com/watch?v=WUlaUalgxqI).

**Fresh angle and critique:** Make the remainder machine explain every digit movement. **The initial trick is familiar and modest**; the modular explanation must carry the episode.

**Difficulty: 2/5. Share: 4/5.**

---

**12. The Numbers That Refuse to Be Consecutive Sums**  
*Number theory, combinatorics*

**First 20 seconds:** Numbers split into staircases: \(15=7+8=4+5+6=1+2+3+4+5\). But 8, 16, and 32 refuse. “Are powers of two the only exceptions?”

**Precise problem:** Characterize positive integers expressible as a sum of at least two consecutive positive integers, and count all representations when a one-term representation is allowed.

**Solution arc:**

- Write
  \[
  n=a+(a+1)+\cdots+(a+k-1),
  \]
  giving \(2n=k(2a+k-1)\).
- The two factors on the right have opposite parity.
- Every odd divisor \(d\) of \(n\) gives the factor pair \(d,2n/d\). Choose the smaller factor as \(k\); the larger determines a positive integer \(a\).
- This is a bijection, so the number of representations equals the number of odd divisors.
- Only powers of two have exactly one odd divisor, corresponding to their trivial one-term representation.

**Prerequisites:** Year 1 algebra and divisibility.

**Animation:** Staircases double and rearrange into rectangles; factor pairs determine their shapes.

**Viewer task:** How many representations does 45 have using at least two terms? **Answer:** Five, since 45 has six odd divisors.

**Existing coverage:** Related visual material appears in Mathologer’s [What’s Hiding Beneath?](https://www.youtube.com/watch?v=XR2u7izwZ04). I did not verify a major video devoted to this exact classification.

**Fresh angle and critique:** Start from experimentally missing numbers, then explain the entire pattern. **Strong eight-minute candidate**, although elementary for third-year students.

**Difficulty: 2/5. Share: 4/5.**

---

**13. A Subtraction Game Secretly Controlled by the Golden Ratio**  
*Number theory, games*

**First 20 seconds:** Two piles contain 8 and 13 stones. “You may subtract a positive multiple of the smaller pile from the larger. Why can a number involving \(\sqrt5\) tell us who wins?”

**Precise problem:** Both piles must remain positive. Players alternate legal subtractions; a player with no legal move loses. Characterize winning positions \((a,b)\), where \(a\le b\).

**Solution arc:**

- Equal piles are terminal losing positions.
- Let \(r=b/a\). If \(1<r<\varphi\), only one subtraction is possible; the new ratio is \(1/(r-1)>\varphi\).
- If \(r>\varphi\), show that a subtraction can leave a ratio below \(\varphi\). For larger quotients, compare leaving the remainder \(s\) with leaving \(s+a\).
- The identity \(\varphi=1+1/\varphi\) supplies exactly the dividing boundary.
- Since the sum of the piles decreases, induction proves that \(1\le r<\varphi\) is losing and \(r>\varphi\) is winning.

**Prerequisites:** Year 1–2 number theory and induction.

**Animation:** Integer positions appear above and below the line \(b=\varphi a\); legal moves cross the boundary.

**Viewer task:** Find a winning move from \((8,13)\). **Answer:** Subtract 8 from 13, leaving \((5,8)\), whose ratio is below \(\varphi\).

**Existing coverage:** matsciencechannel, [Euclid’s Game](https://www.youtube.com/watch?v=99UoAcUCil4). The positive-pile convention used here is documented in [Urban Larsson’s game-theory notes](https://www.ieor.iitb.ac.in/sites/default/files/LectureNotesCombGameIE619_Spring2025_OrganizedSectionsMon31March.pdf).

**Fresh angle and critique:** Discover the boundary from a colored table of small positions. **Rules matter:** allowing a zero pile changes the classification.

**Difficulty: 3/5. Share: 4/5.**

---

**14. The Integral That Becomes Easier When You Square It**  
*Analysis, multivariable calculus*

**First 20 seconds:** Show \(e^{-x^2}\) and ask for its total area. Familiar antiderivative tools fail. “What if the right move is to create a harder-looking two-dimensional problem?”

**Precise problem:** Evaluate
\[
I=\int_{-\infty}^{\infty}e^{-x^2}\,dx.
\]

**Solution arc:**

- Establish convergence and write \(I^2\) as the integral of \(e^{-(x^2+y^2)}\) over the plane.
- Show that equal-height contours are circles.
- In polar coordinates, thin rings contribute \(2\pi r e^{-r^2}\,dr\).
- Integrate to obtain \(I^2=\pi\), and use positivity to get \(I=\sqrt\pi\).
- Explain why squaring helped: it created rotational symmetry.

**Prerequisites:** Year 2 calculus; double integrals and polar coordinates.

**Animation:** Two one-dimensional profiles produce a surface; square grid cells reorganize into concentric rings.

**Viewer task:** Evaluate \(\int_{-\infty}^{\infty}e^{-3x^2}\,dx\). **Answer:** \(\sqrt{\pi/3}\).

**Existing coverage:** 3Blue1Brown, [Why π Is in the Normal Distribution](https://www.youtube.com/watch?v=cy8r7WSuT1I).

**Fresh angle and critique:** Spend time motivating the square through symmetry instead of presenting it as a lucky trick. **Extremely covered**, but still an excellent Armenian-language calculus episode. Do not add a full derivation of the normal distribution.

**Difficulty: 3/5. Share: 4/5.**

---

**15. Rearrange One Infinite Sum to Get Any Answer You Want**  
*Analysis, algorithms*

**First 20 seconds:** Terms of \(1-\frac12+\frac13-\frac14+\cdots\) move into a new order. A target dial changes from 1 to 10 to \(-3\). “Can the same terms, each used once, hit every target?”

**Precise problem:** For any prescribed real \(L\), construct a rearrangement of the alternating harmonic series converging to \(L\).

**Solution arc:**

- The positive terms sum to infinity, and the magnitudes of the negative terms do too.
- Add unused positive terms until the partial sum exceeds \(L\).
- Add unused negative terms until it falls below \(L\), then repeat.
- Every term is eventually used because both lists are consumed in order and the crossings continue.
- Each overshoot is bounded by the last added term, whose magnitude tends to zero. Therefore the whole sequence of partial sums converges to \(L\).

**Prerequisites:** Year 1–2 analysis; convergence of series.

**Animation:** Positive and negative tiles feed a running total that zigzags toward a movable target.

**Viewer task:** Can rearranging \(1-\frac1{2^2}+\frac1{3^2}-\cdots\) change its sum? **Answer:** No. It converges absolutely.

**Existing coverage:** Mathologer, [The Best A − A ≠ 0 Paradox](https://www.youtube.com/watch?v=VO2A6I3Woos).

**Fresh angle and critique:** Present a constructive targeting algorithm, with a visible error bound. **Widely covered.** Avoid suggesting that finite addition is order-dependent or that arbitrary divergent sums acquire ordinary values.

**Difficulty: 3/5. Share: 5/5.**

---

**16. A Shape with Finite Volume and Infinite Surface Area**  
*Analysis, geometry*

**First 20 seconds:** A narrowing horn extends beyond the screen. Its volume counter approaches \(\pi\), while its surface-area counter keeps increasing. “How can one be finite and the other infinite?”

**Precise problem:** Rotate \(y=1/x\), for \(x\ge1\), around the \(x\)-axis. Determine its volume and lateral surface area.

**Solution arc:**

- Slice the horn into disks:
  \[
  V=\pi\int_1^\infty x^{-2}\,dx=\pi.
  \]
- Write the surface integral:
  \[
  S=2\pi\int_1^\infty x^{-1}\sqrt{1+x^{-4}}\,dx.
  \]
- Bound it below by the divergent integral \(2\pi\int_1^\infty dx/x\).
- Explain the different scaling: cross-sectional area involves the radius squared; circumference involves the radius.
- Extend to \(y=x^{-p}\): finite volume requires \(p>1/2\), while finite surface area requires \(p>1\).

**Prerequisites:** Year 2 calculus; improper integrals and surfaces of revolution.

**Animation:** Compare disk stacks with narrow surface strips and their cumulative totals.

**Viewer task:** For \(y=x^{-3/4}\), which quantities are finite? **Answer:** Volume is \(2\pi\); surface area is infinite.

**Existing coverage:** Numberphile, [Gabriel’s Horn Paradox](https://www.youtube.com/watch?v=yZOi9HH5ueU).

**Fresh angle and critique:** Use the exponent slider to expose the two thresholds. **Very overdone in English.** The usual “fill it but cannot paint it” slogan needs care because physical paint has thickness.

**Difficulty: 3/5. Share: 4/5.**

---

**17. The Tiny Positive Area That Proves \(22/7>\pi\)**  
*Calculus, a Putnam classic*

**First 20 seconds:** Put \(22/7\) and \(\pi\) on a number line with decimals hidden. “Can we prove which is larger without calculating their decimal expansions?”

**Precise problem:** Prove
\[
\int_0^1\frac{x^4(1-x)^4}{1+x^2}\,dx=\frac{22}{7}-\pi,
\]
and use it to establish a strict inequality.

**Solution arc:**

- The integrand is positive inside \((0,1)\), so its integral is positive.
- Polynomial division gives
  \[
  x^6-4x^5+5x^4-4x^2+4-\frac4{1+x^2}.
  \]
- Integrate the polynomial and arctangent terms.
- Obtain \(22/7-\pi\), turning a numerical comparison into the positivity of an area.

**Prerequisites:** Year 1 calculus; polynomial division.

**Animation:** A magnified sliver represents the error; algebraic terms accumulate into the two competing constants. **Animation is only moderate**, since the central computation remains symbolic.

**Viewer task:** Use \(x(1-x)\le1/4\) to bound the error. **Answer:** \(0<22/7-\pi<1/256\).

**Existing coverage:** DorFuchs, [Dieses Integral beweist: π ist kleiner als 22/7](https://www.youtube.com/watch?v=Rz40kx8o5AA). The identity was Putnam 1968 A1, as documented in [William Gasarch’s notes](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/pi.pdf).

**Fresh angle and critique:** Reverse-engineer the integrand as an error certificate. **Weaker surprise and weaker visuals** than the leading choices; this is the entry most likely to resemble an exercise walkthrough.

**Difficulty: 2/5. Share: 3/5.**

---

**18. Drill Different Spheres and Get Exactly the Same Volume**  
*Geometry, calculus*

**First 20 seconds:** Drill holes through a small sphere and a much larger sphere, leaving rings of equal height. “Which ring contains more material? The answer is neither.”

**Precise problem:** A cylindrical hole through the center of a sphere leaves a napkin ring of height \(h\). Prove its volume depends only on \(h\), not on the original sphere radius.

**Solution arc:**

- Let the sphere radius be \(R\) and the hole radius be \(a\). Then \(R^2-a^2=(h/2)^2\).
- At height \(z\), the remaining annulus has area
  \[
  \pi(R^2-z^2-a^2)=\pi((h/2)^2-z^2).
  \]
- The original radius has disappeared.
- These cross-sectional areas equal those of a sphere of radius \(h/2\).
- By Cavalieri’s principle, or integration, the volume is \(\pi h^3/6\).

**Prerequisites:** Year 1 geometry and integration.

**Animation:** Increase the original sphere radius while holding ring height fixed; compare synchronized horizontal slices.

**Viewer task:** A ring has height 6. Find its volume. **Answer:** \(36\pi\).

**Existing coverage:** Vsauce, [The Napkin Ring Problem](https://www.youtube.com/watch?v=J51ncHP_BrY).

**Fresh angle and critique:** Let viewers repeatedly change the sphere radius while tracking a single cross-section. **Excellent visual surprise.** The proof is short, so include a meaningful prediction and a second derivation rather than padding.

**Difficulty: 2/5. Share: 5/5.**

---

**19. Measure Area by Counting Dots**  
*Geometry, combinatorics*

**First 20 seconds:** A jagged polygon appears on a square lattice, with no side lengths labeled. “Count the dots inside and on the boundary. That is enough to know its exact area.”

**Precise problem:** For a simple polygon with integer-coordinate vertices and no holes, prove Pick’s formula
\[
A=I+\frac B2-1.
\]

**Solution arc:**

- Verify the formula for axis-aligned lattice rectangles.
- Show that \(I+B/2-1\), like area, is additive when two polygons are joined along an edge. Carefully track shared boundary points.
- Split rectangles into congruent right triangles, establishing the formula for axis-aligned lattice right triangles.
- Obtain any lattice triangle by subtracting suitable right triangles and rectangles from its bounding rectangle.
- Triangulate an arbitrary simple lattice polygon and add the results.

**Prerequisites:** Year 1 geometry and proof by decomposition.

**Animation:** Dots change between boundary and interior status as pieces merge; area tiles rearrange alongside the count.

**Viewer task:** A polygon has 7 interior lattice points and 10 boundary lattice points. Find its area. **Answer:** \(7+5-1=11\).

**Existing coverage:** PBS Infinite Series, [Proving Pick’s Theorem](https://www.rmpbs.org/shows/infinite-series/episodes/proving-picks-theorem-65rw3z).

**Fresh angle and critique:** Make the boundary correction feel inevitable through gluing. **Proof pacing risk:** a convincing proof takes longer than stating the formula. Exclude polygons with holes from this episode.

**Difficulty: 3/5. Share: 4/5.**

---

**20. A Game That Cannot Draw, with a Winning Strategy We Have Not Found**  
*Topology, games, logic*

**First 20 seconds:** Fill a Hex board until it looks hopelessly tangled. “Someone must have won. And before the first move, mathematics already knows which player has a winning strategy.”

**Precise problem:** On an \(n\times n\) rhombus-shaped Hex board, with standard connection goals and no swap rule, prove there are no draws and that the first player has a winning strategy.

**Solution arc:**

- Trace an interface between the two colors, including appropriately colored boundary regions.
- The interface cannot branch or terminate inside the board. Following it proves that a completely filled board contains a connecting path for one player.
- The two players cannot both connect, because their crossings would have to intersect.
- A finite game without draws gives one player a winning strategy.
- Suppose the second player had one. The first player could place an extra stone and then imitate that strategy, exchanging the goal directions through board symmetry. An extra friendly stone cannot hurt, giving a contradiction.

**Prerequisites:** Year 1 discrete mathematics; proof by contradiction.

**Animation:** A boundary-following “walker” proves the connection result; a second board shows the stolen strategy.

**Viewer task:** Does this prove that every opening move wins? **Answer:** No. It proves that some winning strategy exists.

**Existing coverage:** Micmaths, [Hex Game: Tactics and Strategy](https://www.youtube.com/watch?v=lKhAAld3wN4); the strategy-stealing argument is explained in [Bert Enderton’s Hex FAQ](https://www.cs.cmu.edu/~hde/hex/hexfaq/).

**Fresh angle and critique:** Make the difference between existence and construction the payoff. **Essential limitation:** this is a full proof of the stated existence claim, not a practical solution for playing arbitrary Hex positions.

**Difficulty: 3/5. Share: 4/5.**

---

**21. A Six-Light Puzzle That Linear Algebra Solves Completely**  
*Linear algebra, puzzles*

**First 20 seconds:** Clicking one light flips several others. A seemingly sensible sequence makes things worse. “What if every possible solution is hiding inside one matrix?”

**Precise problem:** On a \(2\times3\) board, pressing a cell toggles itself and its orthogonal neighbors. Characterize which initial patterns can be turned off and solve the all-on board.

**Solution arc:**

- Pressing twice cancels, and press order does not matter. Represent presses by a vector over \(\mathbb F_2\).
- Each button supplies one column of a \(6\times6\) matrix \(A\); solving the puzzle means solving \(Ax=b\).
- Row reduction gives rank 4. Thus only \(2^4=16\) of the 64 patterns are reachable from all-off.
- Each reachable pattern has \(2^{6-4}=4\) press patterns.
- For all-on, pressing the top-left and bottom-right cells works.

**Prerequisites:** Year 1–2 linear algebra; introduce arithmetic modulo 2.

**Animation:** Button effects become matrix columns; XOR overlays connect the physical board to row operations.

**Viewer task:** Can a board with only its top-left light on be solved? **Answer:** No. Every move toggles an even number of the four corner lights, so corner parity is invariant.

**Existing coverage:** Nathaniel Johnston, [Solving the Lights Out Puzzle via Linear Algebra](https://www.youtube.com/watch?v=1izbpSk3ays).

**Fresh angle and critique:** Use a small board to expose both solutions and impossibility certificates. **Strong course connection.** A full \(5\times5\) elimination would be visually unreadable and unnecessary.

**Difficulty: 3/5. Share: 4/5.**

---

**22. How to Rank Pages That Recommend One Another**  
*Linear algebra, probability, algorithms*

**First 20 seconds:** Three pages point to one another. “A page is important if important pages link to it. That sounds circular. Can a circular definition determine a unique answer?”

**Precise problem:** For a finite directed graph, form a column-stochastic link matrix \(P\), replacing dangling columns by a uniform distribution. For \(0<\alpha<1\), prove that
\[
x_{t+1}=\alpha Px_t+(1-\alpha)v
\]
converges to a unique probability vector, where \(v\) is uniform.

**Solution arc:**

- Interpret \(Px\) as redistributing visitors along outgoing links.
- Show how pure link-following can oscillate or become trapped.
- Add teleportation with probability \(1-\alpha\).
- Expand the recurrence into a geometric series:
  \[
  x_*=(1-\alpha)\sum_{k\ge0}\alpha^kP^kv.
  \]
- Prove convergence and uniqueness using
  \[
  \|F(x)-F(y)\|_1\le\alpha\|x-y\|_1.
  \]
  The fixed vector is an eigenvector of the resulting stochastic matrix.

**Prerequisites:** Year 2 linear algebra and probability.

**Animation:** Probability mass flows through arrows; trapped clusters dissolve when teleportation is enabled.

**Viewer task:** Two pages satisfy \(A\to B\), \(B\to B\). With \(\alpha=1/2\) and uniform teleportation, find their ranks. **Answer:** \(A=1/4\), \(B=3/4\).

**Existing coverage:** Computerphile, [Page Ranking and Search Engines](https://www.youtube.com/watch?v=v7n7wZhHJj8).

**Fresh angle and critique:** Make teleportation the device that repairs a broken mathematical process. **Less surprising than the puzzle leaders.** Present classical PageRank, not a claim about the full current Google ranking system.

**Difficulty: 4/5. Share: 3/5.**

---

**23. Four Numbers Keep Averaging. Why Do They Spiral Toward Agreement?**  
*Linear algebra, dynamical systems*

**First 20 seconds:** Four towers repeatedly average with their clockwise neighbors. Their heights oscillate before agreeing. “Why does a process using only averages contain a hidden rotation?”

**Precise problem:** For four cyclically indexed real numbers, update simultaneously by
\[
x_i'=\frac{x_i+x_{i+1}}2.
\]
Prove convergence to their initial mean and explain the oscillation.

**Solution arc:**

- The total, and therefore the mean, is invariant.
- Write the update as \(A=(I+S)/2\), where \(S\) cyclically shifts coordinates.
- Decompose the state into a constant component, an alternating component, and a two-dimensional remaining component.
- The constant component stays fixed; the alternating component disappears in one step.
- On the remaining plane, each step rotates by 45 degrees and shrinks by \(1/\sqrt2\). Equivalently, the eigenvalues are \(1,0,(1+i)/2,(1-i)/2\).

**Prerequisites:** Year 2 linear algebra; complex numbers.

**Animation:** Show tower heights and their two-dimensional mode coordinates side by side.

**Viewer task:** If each number merely copies its clockwise neighbor, does preserving the mean still guarantee convergence? **Answer:** No. A nonconstant configuration rotates periodically.

**Existing coverage:** Related foundation: 3Blue1Brown, [Eigenvectors and Eigenvalues](https://www.3blue1brown.com/lessons/eigenvalues/). I did not verify a prominent standalone video on this exact four-number process.

**Fresh angle and critique:** Introduce eigenvalues as explanations of visible behavior. **Fresh presentation opportunity**, but the final agreement is not itself very surprising; the hidden rotation is the real hook.

**Difficulty: 4/5. Share: 3/5.**

---

**24. Can Everyone Be Matched Without Someone Wanting to Cheat?**  
*Algorithms, combinatorics*

**First 20 seconds:** Students and projects form pairs, then two abandon their partners for each other. “Can we always arrange the matches so that no such mutually preferred escape exists?”

**Precise problem:** There are \(n\) students and \(n\) projects, each with a strict ranking of everyone on the other side. Construct a perfect matching with no blocking student-project pair.

**Solution arc:**

- Unmatched students propose to their favorite project not yet tried.
- Each project keeps its favorite proposal so far and rejects the rest.
- No pair is proposed twice, so there are at most \(n^2\) proposals. Show that termination leaves everyone matched.
- If a student prefers some other project to the final assignment, that project already rejected the student.
- Projects only improve their tentative partners, so the alleged blocking pair cannot exist.

**Prerequisites:** Year 1–2 algorithms; invariants and termination arguments.

**Animation:** Preference cards reorder, proposals travel, and tentative matches improve.

**Viewer task:** Let students prefer \(A:X>Y\), \(B:Y>X\), while projects prefer \(X:B>A\), \(Y:A>B\). Is the stable matching unique? **Answer:** No. Both \(AX,BY\) and \(AY,BX\) are stable.

**Existing coverage:** Numberphile, [Stable Marriage Problem](https://www.youtube.com/watch?v=Qcv1IqHWAzg) and [the mathematical continuation](https://www.youtube.com/watch?v=LtTV6rIxhdo).

**Fresh angle and critique:** Use student-project matching and compare which side makes proposals. **Moderate surprise.** Stability is a precise condition; it does not mean everybody gets their favorite choice.

**Difficulty: 2/5. Share: 4/5.**

---

**25. The Rotating Line That Must Visit Every Point**  
*Olympiad geometry, invariants*

**First 20 seconds:** A line rotates, changing its pivot whenever it hits another point. Some starts appear to ignore points forever. “Can we choose a starting position that guarantees every point becomes a pivot, again and again?”

**Precise problem:** Given a finite planar set of at least two points with no three collinear, choose an initial line through exactly one point so that the clockwise windmill process uses every point as pivot infinitely often.

**Solution arc:**

- Choose a generic line direction and order the points by their projections onto its normal.
- Start at a point of middle rank.
- At each pivot change, the old and new pivots exchange adjacent projection ranks. The pivot therefore retains the chosen middle rank.
- After the normal rotates by 180 degrees, a point initially at rank \(r\) has rank \(n+1-r\).
- As ranks change one step at a time, every point must pass through the chosen middle rank during that half-turn, unless it already starts there.
- Repeat over successive half-turns.

**Prerequisites:** Year 1 discrete reasoning and geometry; no calculus.

**Animation:** Run the windmill beside a moving sorted list of projections, with the median slot fixed.

**Viewer task:** Must an arbitrary starting line work? **Answer:** No. With a point inside a triangle, a supporting-line start can keep visiting hull vertices and miss the interior point.

**Existing coverage:** 3Blue1Brown, [The Unexpectedly Hard Windmill Question](https://www.youtube.com/watch?v=M64HUIJFTZM), covering IMO 2011 Problem 2.

**Fresh angle and critique:** Use a median-tracking explanation instead of copying the familiar colored-half-plane presentation. **Demanding visual proof:** likely 11–12 minutes with pauses, and already has an outstanding English treatment.

**Difficulty: 4/5. Share: 4/5.**

---

**26. Multiply Faster by Refusing to Do One Multiplication**  
*Algorithms, recursion*

**First 20 seconds:** Split two long numbers in half. Four smaller multiplications appear, then one disappears. “Saving one multiplication sounds trivial. Repeating that saving changes the exponent of the running time.”

**Precise problem:** Derive Karatsuba multiplication and explain why it multiplies \(n\)-digit integers in \(O(n^{\log_2 3})\) elementary operations.

**Solution arc:**

- Write the numbers as \(aB+b\) and \(cB+d\), with \(B\) a power of the base.
- Their product needs \(ac\), \(bd\), and \(ad+bc\).
- Recover the cross term from
  \[
  ad+bc=(a+b)(c+d)-ac-bd.
  \]
- Apply the same idea recursively, handling carries and additions in linear time.
- The recursion has three half-size branches instead of four, giving the exponent \(\log_2 3\approx1.585\).

**Prerequisites:** Year 1–2 programming and recurrence analysis.

**Animation:** Multiplication rectangles split into blocks; recursion trees grow side by side with operation counters.

**Viewer task:** In the idealized recursion tree, how many quarter-size multiplications remain after two levels? **Answer:** Nine instead of sixteen.

**Existing coverage:** Zach’s Math Zone, [The Karatsuba Multiplication Algorithm](https://www.youtube.com/watch?v=vGA7_leC37s). This is a direct tutorial reference, rather than a verified dominant exposition.

**Fresh angle and critique:** Center the story on how a small local saving compounds recursively. **The hook is less emotional**, but excellent for CS students. Do not claim Karatsuba is the fastest known multiplication algorithm.

**Difficulty: 3/5. Share: 4/5.**

---

**27. Win Nim by Adding Without Carrying**  
*Games, binary arithmetic, invariants*

**First 20 seconds:** Three piles contain 3, 4, and 5 counters. “One move turns this into a position your opponent cannot win against perfect play. Ordinary addition will not find it.”

**Precise problem:** In normal-play Nim, a move removes any positive number of counters from exactly one pile, and taking the last counter wins. Characterize all losing positions.

**Solution arc:**

- Write pile sizes in binary and take their bitwise XOR.
- From XOR zero, every legal move changes the XOR to something nonzero.
- From nonzero XOR \(s\), choose a heap \(h\) containing its highest set bit and replace it by \(h\mathbin{\mathrm{xor}}s\).
- The replacement is smaller and makes the total XOR zero.
- Since every move reduces the total number of counters, induction completes the winning-strategy proof.

**Prerequisites:** Year 1 discrete mathematics; binary notation.

**Animation:** Counters regroup into powers of two; unmatched binary columns reveal the move.

**Viewer task:** Find a winning move from \((7,11,13)\). **Answer:** Their XOR is 1; reducing 7 to 6 makes it zero.

**Existing coverage:** Mathologer, [NIM, or, Always WIN with Math](https://www.youtube.com/watch?v=niMjxNtiuu8).

**Fresh angle and critique:** Let viewers discover binary parity by trying to preserve balanced columns. **Very familiar in programming circles**, but one of the cleanest complete game solutions available. Keep misère Nim for another episode.

**Difficulty: 3/5. Share: 5/5.**

---

**28. Send Six Bits of Information by Flipping One Coin**  
*Information theory, coding, puzzles*

**First 20 seconds:** An arbitrary arrangement of 64 coins covers a chessboard. “Your partner must identify one secret square. You may flip exactly one coin. They never see the original board. Can you always communicate the square?”

**Precise problem:** A chooses one coin to flip after seeing an arbitrary initial board and a target square. B sees only the final board. Construct a pre-agreed strategy that always identifies the target.

**Solution arc:**

- Label the squares with the six-bit numbers 0–63.
- Define the board’s message as the XOR of labels of all heads-up coins.
- Flipping the coin at label \(j\) changes that message from \(s\) to \(s\mathbin{\mathrm{xor}}j\), regardless of the coin’s original face.
- To send target \(t\), flip \(j=s\mathbin{\mathrm{xor}}t\).
- B recomputes the XOR and obtains \(t\). If \(j=0\), flipping square 0 satisfies the exactly-one-flip rule without changing the message.

**Prerequisites:** Year 1 discrete mathematics; binary XOR.

**Animation:** Six translucent board partitions display six parity checks; one flip repairs precisely the required checks.

**Viewer task:** On eight squares labeled 0–7, heads occur at 1, 2, and 6. Which coin sends target 3? **Answer:** Current XOR is 5, so flip \(5\mathbin{\mathrm{xor}}3=6\).

**Existing coverage:** Stand-up Maths, [The Almost Impossible Chessboard Puzzle](https://www.youtube.com/watch?v=as7Gkm7Y7h4); 3Blue1Brown, [The Impossible Chessboard Puzzle](https://www.youtube.com/watch?v=wTJI_WuZSwE).

**Fresh angle and critique:** Make the six parity checks visible throughout. **Heavily covered**, but unusually strong for your audience. The broader classification of allowable board sizes would need additional time.

**Difficulty: 3/5. Share: 5/5.**

---

**29. Why an Army Can Never Reach the Fifth Row**  
*Games, invariants, infinite series*

**First 20 seconds:** Pegs jump over one another toward a finish line. Add hundreds more starting pegs. “More soldiers help, until they do not. No finite army can ever reach this row.”

**Precise problem:** Start with any finite collection of pegs on integer lattice points with \(y\le0\). A move jumps horizontally or vertically over an adjacent peg into an empty point immediately beyond, removing the jumped peg. Prove no peg can reach row \(y=5\).

**Solution arc:**

- Choose a target point on row 5. Give a point at Manhattan distance \(d\) from it weight \(q^d\), where \(q=(\sqrt5-1)/2\).
- Use \(q+q^2=1\): a jump directly toward the target preserves total weight.
- Check that every other permitted jump decreases or preserves total weight.
- Sum the weights of the entire starting half-plane:
  \[
  \sum_{x\in\mathbb Z}\sum_{y\le0}q^{|x|+5-y}
  =\frac{q^5(1+q)}{(1-q)^2}=1.
  \]
- Every finite starting army has weight strictly below 1, but a peg on the target alone has weight 1. Contradiction.

**Prerequisites:** Year 1–2 geometric series, invariants, inequalities.

**Animation:** Pegs carry numerical “budgets”; jumps spend or conserve them; a weight heatmap reveals the golden ratio.

**Viewer task:** For a target on row 4, the whole starting half-plane has weight \(\varphi>1\). Does that prove row 4 is reachable? **Answer:** No. It only means this obstruction no longer rules it out.

**Existing coverage:** Mathologer, [How Did Fibonacci Beat the Solitaire Army?](https://www.youtube.com/watch?v=BMPa0FA65Fk).

**Fresh angle and critique:** Derive the weights backward from the requirement that a forward jump conserve them. **Excellent surprise, but demanding pacing.** The stated episode proves fifth-row impossibility; it does not promise a full classification of optimal armies.

**Difficulty: 4/5. Share: 5/5.**

---

**30. The Sliding Puzzle That No Amount of Trying Can Solve**  
*Permutations, invariants, puzzles*

**First 20 seconds:** Show the solved 15-puzzle, then exchange tiles 14 and 15. “It is only one swap away. Yet legal moves can never solve it.”

**Precise problem:** Starting from the standard solved \(4\times4\) sliding puzzle with 14 and 15 exchanged and the blank unchanged, prove the solved state is unreachable.

**Solution arc:**

- Treat the blank as a sixteenth labeled object.
- Each legal move swaps the blank with one tile, reversing permutation parity.
- Each move also changes the checkerboard color of the blank’s square.
- Therefore permutation parity plus blank color, modulo 2, is invariant.
- Swapping 14 and 15 reverses permutation parity without moving the blank, so the two configurations have different invariant values.

**Prerequisites:** Year 1 discrete mathematics; introduce permutation parity visually.

**Animation:** Tile movements synchronize with two toggling indicators whose combined state never changes.

**Viewer task:** In the \(3\times3\) eight-puzzle, exchange tiles 1 and 2 in the solved position while leaving the blank fixed. Is it solvable? **Answer:** No, by the same invariant.

**Existing coverage:** Mathologer, [The 15 Puzzle: Solving the Unsolvable 19th-Century Rubik’s Square](https://www.youtube.com/watch?v=GXJOVoyZcXQ).

**Fresh angle and critique:** Explain an impossibility certificate before discussing search algorithms. **A heavily covered classic**, but very accessible. The invariant proves this impossibility; proving that it completely characterizes all reachable positions requires more work.

**Difficulty: 2/5. Share: 4/5.**

---

I would make these eight first, in this order:

1. **#1, 100 prisoners:** The largest reversal of intuition, with a compact proof linking permutations, counting, and dependence.
2. **#2, de Bruijn sequences:** A concrete optimization problem with a matching lower bound and construction, plus excellent graph animation.
3. **#28, chessboard coins:** An apparently impossible communication task solved by a short, reusable XOR idea.
4. **#29, Conway’s soldiers:** A memorable impossibility result whose golden-ratio invariant can be visibly discovered.
5. **#18, napkin rings:** Probably the strongest purely visual surprise, with a complete and accessible calculus explanation.
6. **#5, Penney’s game:** Easy to demonstrate to friends, genuinely counterintuitive, and a natural introduction to state-based probability.
7. **#27, Nim:** A complete winning strategy with a short proof, strong audience participation, and a direct binary-arithmetic connection.
8. **#21, Lights Out:** Makes linear algebra feel useful immediately and includes both constructive solutions and impossibility proofs.

My harshest cuts would be **#17 first**, because it risks becoming another integration walkthrough, then **#23 or #22** if the immediate goal is broad sharing rather than course relevance. **#3 and #4** are mathematically excellent but need particularly good storytelling to compete with the games.

The greatest timing risks are **#8, #9, #19, #25, and #29**. They fit the upper end of 8–12 minutes only with a disciplined scope. The most saturated English topics are **#1, #14, #15, #16, #27, #28, and #30**. That is a reason to develop a distinct explanation, not to discard them for an Armenian audience.

I have no unresolved mathematical uncertainty in the versions stated here. The qualifications that must survive scripting are the exact game rules, the distinction between an existence proof and a playable strategy, and the distinction between proving one obstruction and completely classifying a problem.