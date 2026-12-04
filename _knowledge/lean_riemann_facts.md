# Fact sheet: the Lean proof of the Riemann hypothesis (for the video in `lean_riemann/`)

Collected 2026-12-04, two weeks after the release, so some of this can still change. Every number in the video comes
from this sheet; a number not here gets checked and added first.

Tags: **[P]** primary source (the author's note, the checkers' own pages, Mathlib's source); **[S]** secondary
(Wikipedia, news, an unrefereed preprint); **[V]** not yet confirmed, do not use as fact until checked.

## Sources

| tag | source |
|-----|--------|
| note | Alpöge's note, https://alpo.ge/remark.pdf (4 pages; text extracted 2026-12-04) [P] |
| drew | Andrew Sutherland's check log, https://math.mit.edu/~drew/grh/ and its `sandbox-timeline.txt` [P] |
| fro | Lean FRO + Mathlib Initiative statement, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ [P] |
| xena | Xena blog (Kevin Buzzard's blog), "...and the proof is checked in Lean", 2026-11-12, https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/ [P] |
| repo | community repo README, https://github.com/leanprover-community/riemann-hypothesis [P] |
| mathlib | `Mathlib/NumberTheory/LSeries/RiemannZeta.lean` (commit e465da23, lines 181-186) and its docs page [P] |
| stats | https://mathlib.org/mathlib_stats.html (no date on the page; read 2026-12-04) [P] |
| wp-proof | https://en.wikipedia.org/wiki/Alp%C3%B6ge's_proof_of_the_Riemann_hypothesis [S] |
| wp-rh | https://en.wikipedia.org/wiki/Riemann_hypothesis (page protected until 6 Dec 2026 over edit disputes) [S] |
| fukui | arXiv 2611.38553, "The Referee Was Right, and So Was Lean", one author, a forensic psychiatrist, unrefereed [S] |
| shortgrh | Sutherland's audit of the shorter editions, https://math.mit.edu/~drew/shortgrh/ [P] |
| sernau | https://github.com/lsernau/grh-lean (README) [P] |
| rubinstein | https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ [P] |
| clay | Clay statement, 4 Dec 2026, https://www.claymath.org/news/millennium-prize-problems-update/ [P] |
| clay-rules | https://www.claymath.org/millennium-problems/rules/ [P] |
| quanta | Quanta updates page, item "As mathematicians race to verify AI Riemann proof, a human proof emerges", 20 Nov 2026, https://www.quantamagazine.org/updates/transformation/ [S] |
| ls | Loeffler and Stoll, https://arxiv.org/html/2503.00959v2, section 5 "Pitfalls: totalizing functions" [P] |
| leanref | Lean reference, "Validating proofs", https://lean-lang.org/doc/reference/latest/ValidatingProofs/ [P, not yet read by me] |
| schoenfeld | Schoenfeld 1976, Math. Comp. 30, https://www.ams.org/mcom/1976-30-134/S0025-5718-1976-0457374-X/S0025-5718-1976-0457374-X.pdf [P, not yet read by me] |
| wp-misc | Wikipedia: Lean (proof assistant), Kepler conjecture, Wiles's proof of FLT, De Bruijn criterion, On the Number of Primes Less Than a Given Magnitude [S] |

## 1. What happened

- **20 Nov 2026:** Levent Alpöge released a 4-page note and a Lean library [note][drew][fro]. He was born in 1992,
  did his PhD at Princeton (2020, advisor Manjul Bhargava), was a Harvard junior fellow 2021-2025, and joined
  Anthropic in 2024 [wp-proof].
- His words: "I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis." The method also
  gives the Generalized RH (GRH) for Dirichlet L-functions. "Claude and I have also formalized the arguments without
  assumptions." [note]
- On Claude: "this time Claude far outpaced me near the finish line." He guided them to the right setting, "and then
  Claude began to leave me in awe." [note]
- On understanding: "I am presenting the world with a complete argument before having mastered a massive
  neighbourhood around its mathematics." Posting "some massive unreadable travesty of 'slop'" being inappropriate,
  "I decided to only present Lean." Footnote: "I of course amused myself, and hit 250,000+ pages." [note]
- He expects it to get shorter: "My intuition insists it will be massively simplified, likely immediately." [note]
- **Timeline** from his note: first entry 6 Oct 2026, last entry 16 Nov 2026 ("GRH") [note]. About six weeks.
- A dry detail for the video [note, footnote 2]: Claude's prose "book" began Theorem 1 by noting that, the reals being
  totally ordered, if sigma != 1/2 then sigma > 1/2 or sigma < 1/2.
- **Size:** 175,187 files, 17,374,215 lines, of them 15,531,759 code lines (not blank, not comment) [drew]. Released as
  14 archive parts [note].
- **21 Nov 2026:** the Lean FRO and the Mathlib Initiative stated "full confidence that Alpöge's proof of the Riemann
  Hypothesis is correct" [fro].
- **Reactions** [wp-proof]: James Maynard, if correct, "a historic milestone"; later confident it is a proof, and one
  argument he already understands is "remarkably simple". Terence Tao: it "appears to use the full power of modern
  developments on the Langlands program and arithmetic geometry". Clay president Martin Bridson: "an announcement of
  historic significance". Criticism: Andrew Granville and Maksym Radziwill (humans do not understand it) [S, summary
  only, check before quoting].
- **Criticism** [quanta, 20 Nov 2026]: Maksym Radziwill: "If the symbols are right and follow the rules, then the
  symbols are a valid proof." and "The object of mathematics as the rest of science is really the question 'why?' and
  this doesn't answer it at all." A criticism of understanding, not of the formal checks.
- **Human-readable material exists, but is partial** [rubinstein]: two expository papers on Michael Rubinstein's page,
  "The Alpöge-Claude proof of the Riemann hypothesis explained for the Riemann zeta function" (v2, working draft, 22
  Nov 2026) and "An outline of the shortened proof of the Riemann Hypothesis" (v1.5, 27 Nov 2026); both leave central
  steps to the formal proof ("they are not proved there: they rest on the formal proof"). So: "nobody understands it"
  is too strong; say no complete, independently understood account exists yet.
- **Status on 4 Dec 2026:** no complete human-readable account published in a journal [wp-proof] (this is not proof
  that no refereeing is going on). Clay's statement of 4 Dec 2026: "The journey from this announcement to the required
  state of rigorous human understanding will undoubtedly be arduous." [clay]. Clay's rules need all three:
  publication in a Qualifying Outlet, "at least two years must have passed since publication", and "general
  acceptance in the global mathematics community" [clay-rules]. The two years start at publication, not at the Lean
  release. Wikipedia lists RH as "(claimed proof)" [wp-proof][wp-rh].
- **Shorter editions** (one repository, commit 72fead10, published 25 Nov 2026; audit page updated 27 Nov) [shortgrh]:

  | edition | total lines | code lines |
  |---------|-------------|------------|
  | original | 17,374,215 | 15,531,759 |
  | readable | 477,124 | 299,902 |
  | compact | 112,827 | 76,149 |

  Sernau's README: "a shorter version, produced in collaboration with my colleagues at Anthropic, and Claude" [sernau].
  Of the readable edition's code, 177,492 lines are known results Mathlib lacked and 122,410 the new argument
  [wp-proof]. The readable and compact editions are two branches of the same release, not a sequence; line counts do
  not measure understanding.
- **Not for the video:** a competing 940-page draft by A. M. Masullo (reported gaps) [wp-proof, summary only].

## 2. The Riemann hypothesis, plain

- Riemann's paper "Über die Anzahl der Primzahlen unter einer gegebenen Größe" (1859), 9 pages, in the Berlin
  Academy's Monatsberichte; his only paper on number theory [wp-misc].
- The zeta function's "trivial" zeros are at -2, -4, -6, ...; the others lie in the strip 0 < Re s < 1. RH: all the
  non-trivial zeros lie on the line Re s = 1/2 [wp-rh]. First zeros at heights 14.135, 21.022, 25.011 [wp-rh] (the
  scene computes them with mpmath).
- The zeros "control the oscillations of primes around their 'expected' positions" [wp-rh]. RH gives "essentially the
  tightest possible bound" on the error of the prime count's estimate [wp-rh].
- Checked by computer: about 10^13 zeros (Gourdon and Demichel, 2004); 1.2363 x 10^13 zeros up to height 3 x 10^12
  (Platt and Trudgian, 2021) [wp-rh, summary only, V].
- Riemann himself checked a few zeros (unpublished; found by Siegel, 1932) [wp-rh, summary only].
- Millennium Prize Problem (Clay, 2000, $1,000,000) [wp-rh lists it; year and amount V].
- Many results are proved "if RH is true" (conditional). **Do not use** the two examples on [wp-rh]: weak Goldbach
  has an unconditional proof (Helfgott, 2013), and Hooley's Artin result assumes GRH for Dedekind zeta functions, a
  stronger hypothesis than what was released (Codex review, 2026-12-04). Usable example: Schoenfeld's bound on how far
  the prime count can be from li(x), proved in 1976 assuming RH [schoenfeld, V: read the paper for the exact form and
  range]. No count of conditional results found: do not say "a thousand theorems".
- What RH gives is a ceiling on how far the total prime count can drift from li(x); it does not make the gaps between
  consecutive primes regular (Codex review).
- **Encryption myth:** no source found either way yet. RH is a statement about where primes are, not a recipe for
  factoring; say so only after finding a source [V].

## 3. Lean and Mathlib

- Started 2013 by Leonardo de Moura at Microsoft Research; Lean 3 January 2017; Lean 4 2021; the Lean FRO, a
  nonprofit, founded 2023 [wp-misc]. Latest stable release 4.36.0 (16 Nov 2026) [wp-misc]. The proof was built with
  Lean and Mathlib v4.33.1 [drew].
- **Mathlib:** 297,871 theorems, 142,852 definitions, 772 contributors [stats, undated]. May 2025: over 210,000
  theorems and 100,000 definitions [wp-misc].
- **The statement**, verbatim from Mathlib (file copyright 2023 David Loeffler) [mathlib]:

  ```lean
  def RiemannHypothesis : Prop :=
    ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
  ```

  In words: every complex s where zeta is zero, that is not one of -2, -4, -6, ... and is not 1, has real part 1/2.
  When the definition was added: not found yet [V: `git log -S "def RiemannHypothesis"` in a mathlib4 clone].
- **ζ(1):** mathematically undefined (a pole). Mathlib's `riemannZeta` has type ℂ → ℂ, so its construction also
  assigns a conventional value at the pole ("Our construction assigns some values at these points" [mathlib]); the RH
  statement excludes that input. The lemma, in `Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean` (master, read
  2026-12-04): `lemma riemannZeta_one : riemannZeta 1 = (γ - log (4 * π)) / 2`, γ the Euler-Mascheroni constant; the
  same file has `riemannZeta_one_ne_zero`. Loeffler and Stoll: "its actual value is about −0.98" [ls]. (Not "Lean gives
  every function a value everywhere": a function is total on its declared domain.)
- **The s = 1 story** [fukui, secondhand]: Buzzard and Ellenberg noticed an early formulation depended on this value,
  "a value nobody had chosen"; "had it been zero, the stated hypothesis would have been trivially false". Now the
  statement excludes s = 1 explicitly. Sutherland: "The condition s ≠ 1 is there because Mathlib assigns ζ a
  conventional value at its pole." [drew]. Safe to tell as: why the statement says s ≠ 1, and why humans must check
  the statement. Tell the who-noticed-when part only after confirming it.
- **de Bruijn criterion:** proofs are written in a small core language so that small, independently written checkers
  can verify them; the checkers are small enough for people to inspect, so even huge machine-made proofs trace back
  to human-made axioms; named by Henk Barendregt after Nicolaas de Bruijn; Lean can emit such proofs [wp-misc].
- **The checker has had bugs:** a claimed Collatz disproof "relied on a bug in Lean"; "once the bug was fixed the proof
  was found invalid" [wp-misc]. (A reason for several independent checkers.)
- Size of Lean's kernel in lines: not found [V; https://ammkrn.github.io/type_checking_in_lean4/whats_a_kernel.html].

## 4. How the proof was checked

- **Buzzard's four questions** [xena]: 1. Does the Lean statement match the informal statement? 2. Does the code
  compile? 3. Does the code prove the theorem as stated (`lake comparator`: the proved theorem is the trusted
  statement, only standard axioms)? 4. Does the code exploit a bug in Lean's official kernel (`lake comparator
  --paranoid`)? The FRO statement says all four are satisfied [fro].
- **Axioms:** `#print axioms` gives only `propext`, `Classical.choice`, `Quot.sound`, the three standard ones in Lean's
  core [drew][repo].
- **Sutherland's checks** [drew], all accept / zero errors:
  - all 175,187 modules compiled with Lean and Mathlib v4.33.1, finished 20 Nov 16:43 UTC;
  - leanchecker kernel replay of every module;
  - nanoda, an independent kernel written in Rust: 27 min 42 s on 80 threads;
  - con-leche: accepts 1,468,418 declarations, 3 min 15 s on 64 threads; con-ron --compare: all five theorems;
    con-leche and con-ron come with a formal proof, relative to set theory, that they cannot accept a false proof [fro];
  - Lean's default kernel: 48 h 3 min on one thread, peak 82.6 GiB of RAM with default settings; the same check took
    9 h 8 min (same 82.6 GiB peak) with one allocator setting changed (`MIMALLOC_GENERIC_COLLECT=1000000`), which
    "changes nothing about what is checked"; the paranoid kernel: 72 h 20 min, peak 98.8 GiB. So never say "needed 48
    hours";
  - lean4lean: 175,187 of 175,187 modules;
  - comparator: "Your solution is okay!";
  - a separate sandboxed rebuild on a 192-core machine: 7 h 58 min, the export's SHA-256 matching the published one.
- Michael Rubinstein ran the same checks with no errors [fukui].
- The checks were run "out of reach of hypothetical malicious code in the Lean proof sources" (on an inert export)
  [fro].

## 5. History for the "humans miss errors" beat

- **Wiles:** announced 21-23 June 1993 (Cambridge); referee Nick Katz's questions exposed a gap (September 1993);
  fixed 19 September 1994 with Richard Taylor; published May 1995, Annals of Mathematics [wp-misc].
- **Kepler conjecture:** Hales announced the proof in August 1998 (250 pages plus 3 GB of programs and data); in 2003
  the referees (panel head Gábor Fejes Tóth) were "99% certain" but could not check all the computer calculations;
  Flyspeck finished the formal proof on 10 August 2014, published 2017 [wp-misc].
- **Four colour theorem:** 1976 computer-assisted proof; checked in Coq by Gonthier in 2005 [fukui].
