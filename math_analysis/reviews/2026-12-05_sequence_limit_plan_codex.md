1. **Major — §8, W2: “some plotted term after every K is outside.”** This is an impossible claim about a finite plot: choose \(K\) larger than its final index. The alternative success message also needs protection against an empty suffix when the last plotted term fails. Neither situation establishes anything about the infinite tail required by Musoyan’s definition (printed p. 29).

   **Fix:** Define the displayed endpoint \(L\) and last violating index \(j\). If \(j<L\), say: “Among the displayed terms, every term with \(j<n\le L\) satisfies the inequality.” Otherwise say: “The last displayed term still violates the inequality.” Make no claim beyond \(L\), explain that the first included index \(K\) corresponds to \(N=K-1\), and replace the hardcoded “first 200 terms” disclaimer with the actual \(L\).

2. **Major — §8, W1: exact ε parsing does not specify exact classification.** Representing ε exactly is insufficient if dot colours or checks use floating point values from `term()`. For \(x_n=n/(n+1)\), \(a=1\), \(n=9\), the exact error is \(1/10\), so the point is outside the open band for ε = 0.1. JavaScript computes `Math.abs(9/10 - 1)` as `0.09999999999999998`, incorrectly placing it inside.

   Exponential comparisons have the same risk. For ε = `0.5120000000000001`, \(N=2\) works because \((4/5)^3=0.512<\varepsilon\). JavaScript’s `0.8**3` equals the rounded numeric ε, incorrectly failing the strict comparison.

   **Fix:** Specify one exact `inside(seq, eps, n)` predicate shared by colouring, `works`, and boundary correction in `smallestN`. Preserve the input string and use integer arithmetic; for ε \(=p/d\), compare \(d4^n<p5^n\) for the geometric sequence. Add these cases to the checks.

3. **Major — §§8–9.1 and P6: the domain of N is unresolved.** The attached definition requires a natural \(N\), but the plan never settles whether zero is allowed. The attached pages do not explicitly resolve that convention. Meanwhile, `floor(1/eps)` returns zero for ε = 2, and P6’s \(N=[5/\varepsilon]\) returns zero for ε = 10. Input validation, smallest-value answers, and proof formulas can consequently disagree.

   **Fix:** Explicitly choose \(N\in\{1,2,\ldots\}\), reject fractional/negative inputs, and state supported numeric ranges. Then use:
   \[
   N_{\min}(1/n)=\max(1,\lfloor1/\varepsilon\rfloor),\qquad
   N_{\min}(n/(n+1))=\max(1,\lfloor1/\varepsilon\rfloor-1).
   \]
   Replace P6’s choice with \(N=\max(1,\lfloor5/\varepsilon\rfloor)\). If zero is intended instead, specify it consistently throughout.

4. **Major — §§8–9.1: the infinite-target widget mixes two threshold conventions, and the book citation is wrong.** W2 uses “M” and draws either \(y=M\) or \(y=-M\), while P4 quantifies over arbitrary real \(M\), with a separate equivalent positive-\(M\) version. The input’s permitted sign and the displayed inequality are unspecified.

   Also, signed infinite limits are defined in **2.1.1**, printed p. 32 (PDF p. 33). Section **2.1.4**, printed p. 35, defines an infinitely large sequence by \(|x_n|\to\infty\). These differ: \((-1)^n n\) is infinitely large but tends to neither signed infinity.

   **Fix:** Replace the TODO with the book’s explicit forms:
   \[
   \forall E\in\mathbb R\;\exists N\in\mathbb N\;\forall n>N:
   \quad x_n>E\quad(+\infty),\qquad x_n<E\quad(-\infty).
   \]
   Have W2 draw \(y=E\) for both targets, shading the appropriate side. Correct the subsection reference and label the 2.1.4 lecture as further material on infinitely large sequences.

5. **Major — §8, W2: the parser’s mathematical semantics and numerical limits are unspecified.** Listing tokens does not determine the meanings of `-2^2`, `2^3^2`, `2^-3`, or `1/2n`. “Bad inputs” also needs to include evaluation failures, not just syntax errors.

   P9 exposes a concrete numerical problem: ordinary JavaScript evaluates `1024/(2**1024)` as zero because the denominator overflows. The actual term is approximately \(5.696189\times10^{-306}\), which is still representable. W2 permits 2000 terms, so this affects an exercise explicitly assigned to it.

   **Fix:** Specify precedence, associativity, function-call syntax, radians, and complete-input consumption. Require `-2^2 = -4`, `2^3^2 = 512`, and `2^-3 = 1/8`; reject ambiguous division followed by implicit multiplication. Distinguish undefined real values from numerical overflow/underflow, clear stale results on errors, and never silently turn failed evaluation into successful band membership. Add P9’s overflow case to the evaluation tests.

6. **Major — §8, W1: searching even indices is unbounded work despite an available closed form.** With ε = \(10^{-8}\), the last violating even index is \(200\,000\,000\). A linear search can require \(100\,000\,000\) iterations on the browser’s main thread. The unspecified plot cap does not cap this computation.

   **Computation:** At \(n=2k\), the term is \(1/k\). It violates the strict band exactly when \(k\le1/\varepsilon\). Hence:
   \[
   N_{\min}=\max(1,\,2\lfloor1/\varepsilon\rfloor)
   \]
   under the positive-\(N\) convention.

   **Fix:** Use this exact formula. Bound brute-force test cases explicitly; use exact boundary checks for inputs whose relevant indices exceed the brute-force horizon.

7. **Major — §9.3, P3: “checked in W2” suggests a capability W2 does not have.** W2 cannot verify that a constructed sequence has the requested limit. For example, \(5+n/10^6\) lies inside the ε = 0.01 band around 5 for all first 2000 terms, yet tends to \(+\infty\).

   **Fix:** Replace “checked in W2” with “explored in W2; justified by a written ε–N argument.” Require that justification for P3’s constructions. Add a self-check asking whether the preceding finite observation proves convergence, with the displayed sequence as a counterexample. This directly tests the distinction that the disclaimer currently only states.

8. **Major — §§8–9.3: W2’s example formulas give away P3 and P4.** The suggested inputs `5 + 1/n` and `5 - (-1)^n/n` already solve both construction requests in P3. `-sqrt(n)` already supplies P4’s requested example. W2 appears in S7, before those exercises; hiding their solutions will not hide these answers.

   **Fix:** Initially show syntax examples unrelated to the requested constructions, such as `2n` and `abs(n-3)`, and use an already taught sequence as the initial plot. Reveal the target-5 and negative-infinity examples only with the relevant model answers.

9. **Major — §6, S8: the question omits convergence and follows a clip that states its answer.** Positivity alone does not imply that a limit exists: \(x_n=2+(-1)^n\) is always positive and has no limit. Therefore the proposed replacement conclusion “no: ≥ 0” needs a convergence hypothesis. Musoyan includes \(x_n\to a\) in property 2, printed p. 33.

   Moreover, narration beat `strict` explicitly says that \(1/n\) is positive but its limit is zero, immediately before this “predict” question. See [sequence_limit.hy.json:19](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/animations/narration/sequence_limit.hy.json:19).

   **Fix:** Replace the prediction with a fresh construction task: “Construct two sequences whose terms are all greater than 3: one tending to 3, another tending to 4. Justify both limits.” State the subsequent theorem with the assumption \(x_n\to a\in\mathbb R\).

10. **Major — §§6 and 9.3: the answer-reveal contract is incomplete.** Only S9 explicitly receives `.solution` markup. S1–S8 also have model answers and task-specific proofs, but “then the page shows” does not say which parts remain hidden. `data-try-default` does not hide arbitrary text or `details.deep`; CSS hides `.solution` elements specifically.

    The promised “answer only” button additionally requires a **direct-child** `.box.answer`, not merely a `.solution`. See [site.js:183](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/site.js:183) and [site.css:471](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/site.css:471).

    **Fix:** Specify the markup for every task, including introductory tasks: statement and controls outside `.solution`, folded hint before it, task-specific model answer and proof inside it, and a direct-child `.box.answer` wherever two-step reveal is promised.

11. **Major — §§5 and 11: adding a generated course index will not enable search.** `site.js` has its own hardcoded course list, which excludes `math-analysis`. `setupSearch()` returns without creating a search button for an unrecognised course. See [site.js:257](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/site.js:257) and [site.js:289](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/site.js:289).

    **Fix:** Add `site/assets/site.js` to the file list and extend `courseFromPath()`. Also list the generated `site/assets/search/math-analysis.js` and add a local index-build step; CI rebuilding it does not supply the index during local owner review.

12. **Major — §10: the proposed checks do not establish the claimed privacy and interaction behaviour.** `browser_check.mjs` records failed requests and HTTP errors; a successful premature YouTube request passes. It also reveals solutions before measuring them and does not operate these widgets or clip buttons. See [browser_check.mjs:143](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/tools/browser_check.mjs:143), [browser_check.mjs:160](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/tools/browser_check.mjs:160).

    **Fix:** Add a page-specific browser check, listed among the files, that asserts zero external requests before interaction; verifies initial hiding and both reveal buttons; tests correct, incorrect and larger valid N values; checks invalid formula handling; and verifies that activating a second clip removes the first iframe. Validate every poster path and every clip’s requested parameters. Replace “one clip” in the connected playback review with checking every boundary.

13. **Major — §7: an unconditional 16:9 iframe violates YouTube’s minimum height on phones.** At a 316 px content width, its height would be \(316\times9/16=177.75\) px. YouTube requires an embedded viewport of at least 200 × 200 px. The proposed URL also omits `playsinline=1`, whose default currently permits fullscreen playback on iOS. [YouTube player requirements and parameters](https://developers.google.com/youtube/player_parameters).

    **Fix:** Specify a responsive frame with a minimum height of 200 px, allowing the video to letterbox, and add `playsinline=1`. Verify the loaded player at 360 px and 390 px, including its controls.

14. **Minor — §6 S3 and §9.3 P5: the quantifier progression is abrupt, then repetitive.** S3 asks students to negate the complete definition immediately after first meeting it. P5 later repeats both S3’s negation and S6’s fixed-target example, although the distinction between refuting one candidate limit and excluding every candidate deserves practice.

    **Fix:** Scaffold S3 by identifying \(\forall\varepsilon\,\exists N\,\forall n\), then negating one quantifier at a time. Change P5 to “Prove that \((-1)^n\) tends to no real \(a\).” A concrete model uses ε = 1: for \(a\ge0\), choose odd \(n=2N+1\); for \(a<0\), choose even \(n=2N+2\). Both give \(n>N\) and error at least 1.

15. **Minor — §9.4: “one N for all eps” is not invariably a mistake.** For an eventually constant sequence equal to \(a\), one fixed \(N\) works for every positive ε. Conversely, if one fixed \(N\) works for all ε, every term after it equals \(a\): any positive error \(d\) would fail at ε \(=d/2\).

    **Fix:** Replace the wording with: “The definition allows N to depend on ε; it does not require one N to work for every ε. A single N works for every ε exactly when the tail is identically \(a\).” Likewise, say N **may** change when ε shrinks, rather than implying it must always increase.

16. **Minor — §8, W1: the unspecified cap can remove the entire tail being studied.** For any fixed cap \(C\), choosing \(N\ge C\) makes every displayed term grey. The widget then checks a tail it never displays. A note that the plot is capped does not restore the intended visual task.

    **Fix:** Specify the cap and a tail-view rule. For example, when N approaches the cap, display a clearly labelled index window around N, including at least \(N+1,\ldots,N+40\), with any omitted prefix marked. Provide a suitable vertical zoom for small ε.

17. **Minor — §§6 and 8: widget reuse and task presets are undefined.** W1 is “used in S2, S5b, S5d,” while its ratio sequence is needed by S5c. W2 is used in three separated locations. The plan does not choose between repeated instances and links to a shared instance, or specify how sequence, target, ε and feedback reset.

    **Fix:** Define one mechanism: either uniquely identified instances initialised from task attributes, or explicit links/buttons that configure a shared instance. Give every task its preset values and clear previous feedback whenever an input changes. Do not copy one widget ID into several sections.

18. **Minor — §6 S7: the included classification beat contains an unexplained example substitution.** The scene’s `convergent` summary lists \(\sqrt[n]{5}\to1\), although the preceding third example is \(n/(n+1)\to1\). See [sequence_limit_narrated.py:803](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/animations/scenes/sequence_limit_narrated.py:803). This is visible in the local render at 08:06, inside S7’s proposed 445–489 clip. I have not independently verified that frame in the uploaded stream.

    **Fix:** Verify the upload and, if it matches, add a short note explaining that the summary introduces another sequence tending to 1; retain \(n/(n+1)\) as the page’s Example 3. This needs no re-render.

19. **Minor — §10.2: the wildcard commands do not work in the stated Windows environment.** PowerShell passes `site/math-analysis/*.html` literally to Node. Neither checker expands globs: see [check_site.mjs:203](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/tools/check_site.mjs:203) and [browser_check.mjs:180](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/tools/browser_check.mjs:180).

    **Fix:** List both HTML paths explicitly in each command. Include `site/index.html`, which the plan also changes, and run the complete site checks after shared-script or shared-style changes.

20. **Minor — §5: required stylesheet changes are absent from the file list.** Neither `.brand .lim` nor the proposed `.ytclip` component exists in the shared CSS. An empty `span.lim` will not produce the specified icon automatically; current course icons receive explicit styles in [site.css:127](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/site.css:127).

    **Fix:** Add `site/assets/site.css` to the file list, covering the lim icon, poster/play-button layout, responsive iframe sizing and focus styling.

21. **Minor — §§7 and 10: local playback needs an HTTP review procedure.** The repository supports opening pages from a clone, but a `file://` page does not normally supply the HTTP Referer now required by YouTube. Missing Referer information can produce error 153. [YouTube embedding guidance](https://support.google.com/youtube/answer/171780).

    **Fix:** State that connected embed review runs through a local HTTP server. Keep the external fallback link available throughout, and distinguish offline text/widget operation from video playback requiring a connection.

22. **Minor — §§4 and 9.4: the promised book link has no destination.** The book is outside the repository, according to [math_analysis/README.md:9](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/math_analysis/README.md:9). The deployment workflow copies only the discrete-course PDFs, so a guessed local or `site/pdf/` link would fail.

    **Fix:** Supply a verified public destination before specifying a hyperlink. Otherwise use a plain bibliographic citation with §2.1, printed pp. 29–40 / PDF pp. 30–41.

23. **Minor — §6 S6: its Armenian heading conflicts with the cited house style.** «Սահման չունեցող հաջորդականություն» uses the construction A83 explicitly replaces with existence wording. See [OWNER_ANSWERS.md:101](C:/Users/hayk_/.claude/skills/armenian-style-guide/references/OWNER_ANSWERS.md:101).

    **Fix:** Replace the heading with «Սահմանը գոյություն չունի» or an equivalent heading using «գոյություն չունի».

24. **Minor — §6, sentence introducing the clip table: “the last clip ends where the closing beat starts.”** The table instead includes the closing beat as S10, 553–578. The closing beat starts at 09:13 in [sequence_limit.txt:24](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/animations/youtube/sequence_limit.txt:24).

    **Fix:** Replace the sentence with: “S1–S8 end at the start of the closing beat, 553 s; S10 plays the closing segment, 553–578 s.”

The plan should not be implemented unchanged. Its principal unresolved problems are the mathematical contracts of the widgets, reliance on finite plots to check constructions, answer leakage, and missing search/reveal/embed integration. Resolve those specifications and revise the affected tasks before building; the existing smoke tests cannot establish the interaction and privacy guarantees the draft claims.