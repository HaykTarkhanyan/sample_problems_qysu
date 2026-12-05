1. **Major — The formula widget gives a false strict-inequality verdict.**  
   [ma-sequence-limit.js:216](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/js/ma-sequence-limit.js:216), also line 402.

   Enter `n/(n+1)`, target `1`, ε `0,1`. The widget says every displayed term from \(n=9\) onward is inside. But
   \[
   |x_9-1|=\left|\frac9{10}-1\right|=\frac1{10},
   \]
   so \(n=9\) is **outside** the open band. JavaScript instead calculates `0.09999999999999998 < 0.1`. This contradicts W1’s treatment of the same boundary.

   **Fix:** retain decimal token strings and evaluate rational arithmetic ASTs as BigInt fractions. For \(x=u/v\), target \(r/s\), and ε \(p/d\), with positive denominators, both scanning and colouring must use:
   ```js
   abs(u * s - r * v) * d < p * v * s
   ```
   For approximate transcendental calculations near a boundary, report an unresolved classification rather than asserting that the term is inside.

2. **Major — An allowed game setting has no accepted correct answer.**  
   [ma-sequence-limit.js:23](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/js/ma-sequence-limit.js:23), lines 27 and 287.

   W1 accepts ε `0,000001` for \((1+(-1)^n)/n\), but caps \(N\) at \(1{,}000{,}000\). The smallest working value is \(2{,}000{,}000\): at that even index,
   \[
   x_{2{,}000{,}000}=10^{-6},
   \]
   which is outside; every later even term is smaller. Entering the necessary \(N\) produces an input error.

   **Fix:** raise the limit to at least `2e6` consistently in `N_MSG`, `parseN`, and the `+` handler. Add a browser test that selects this sequence and ε, enters `2000000`, and obtains a successful verdict.

3. **Major — Several model answers violate the required \(N\ge1\) convention.**  
   [sequence-limit.html:460](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/math-analysis/sequence-limit.html:460); also lines 211, 241, 353, 393, 447, 537 and 601.

   Examples:

   - P4 gives \(N(E)=[\sqrt{1-E}]\) for every \(E<1\). At \(E=\tfrac12\), this returns \(0\).
   - S7 gives \(N(E)=[E^2]\) for negative \(E\). At \(E=-\tfrac12\), this also returns \(0\), and no choice is supplied for \(E\ge0\).
   - The unrestricted formula \(N(\varepsilon)=[1/\varepsilon]\) returns \(0\) when ε exceeds 1.

   These bounds establish the inequalities, but they are not valid choices under the page’s explicit natural-number convention.

   **Fix:** replace each proposed \(N=[F]\) by \(N=\max\{1,[F]\}\); replace the general smallest-\(N\) formula in S5b by \(\max\{1,2[1/\varepsilon]\}\). Complete S7 with
   \[
   N(E)=
   \begin{cases}
   \max\{1,[E^2]\},&E<0,\\
   1,&E\ge0.
   \end{cases}
   \]
   The test at [sequence_limit_check.mjs:76](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/math_analysis/checks/sequence_limit_check.mjs:76) currently inserts the missing `Math.max(1, …)` itself, silently testing a corrected formula rather than the printed answer.

4. **Major — Valid geometric-sequence inputs cause extremely expensive synchronous drawing.**  
   [ma-sequence-limit.js:45](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/js/ma-sequence-limit.js:45), called from line 326.

   With \(N=1{,}000{,}000\), drawing computes million-digit-scale BigInt powers separately for all 61 displayed terms. Those 61 comparisons took approximately **22.3 seconds in Node** on this machine. The browser executes the same work synchronously on its main thread.

   **Fix:** short-circuit indices beyond the last failing term before exponentiation:
   ```js
   case "geom": {
     if (n > smallestN("geom", p, d)) return true;
     return d * 4n ** N < p * 5n ** N;
   }
   ```
   This preserves exact boundary handling while avoiding enormous powers. Cache the cutoff per draw if desired.

5. **Major — Three “try” stages have already disclosed their answers.**  
   [sequence-limit.html:74](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/math-analysis/sequence-limit.html:74), lines 181, 285 and 311.

   - The introduction explicitly says the first thousand terms do not affect the limit; S4 then asks precisely that.
   - Before Task 6(b), the `ex4` narration explains that repeated multiplication by \(0.8\) makes the modulus arbitrarily small. The requested verbal explanation repeats that answer.
   - Before Task 7, `no_limit` demonstrates \((-1)^n\) with \(a=1\), ε \(=\tfrac12\), and arbitrarily late outside terms. The subsequent task asks students to prove that this same sequence does not tend to 1.

   These are harmful violations of the anti-goal, including where the section timetable itself permits them.

   **Exact fixes:**

   - Delete the introductory sentence beginning `Ուստի առաջին հազար (կամ միլիոն)…`; retain the general neighbourhood statement.
   - Replace Task 6(b) with:  
     `Արդյո՞ք անդամների մոդուլների նվազելն արդեն բավական է զրոյի ձգտելու համար։ Բերեք հակաօրինակ։`  
     Its model answer should use \(1+1/n\), whose moduli decrease but whose limit is 1.
   - Replace Task 7’s sequence by \((-1)^n+1/n\), still asking whether it tends to 1. Replace its model proof with:
     `Վերցնենք $\varepsilon=1$։ Ցանկացած $N$-ի համար $n=2N+1>N$ է և կենտ, ուստի $|x_n-1|=2-\frac1{2N+1}\ge1$։`
     Update the answer box and the sentence comparing this task with the video accordingly.

6. **Minor — P8’s hint supplies its counterexample.**  
   [sequence-limit.html:514](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/math-analysis/sequence-limit.html:514).

   `Հակադարձի համար փորձեք $(-1)^n$-ը` names exactly the counterexample subsequently presented as the answer. The reveal contract explicitly requires hints not to give the answer.

   **Fix:** replace that sentence with:  
   `Հակադարձի համար մտածեք՝ կարո՞ղ են հարևան անդամների տատանումները միմյանց չեզոքացնել։`

7. **Minor — The first prediction teaches a false implication.**  
   [sequence-limit.html:98](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/math-analysis/sequence-limit.html:98).

   It says “infinitely many” would be correct if the terms did not approach zero. Failure to converge to zero does not imply infinitely many terms outside this particular band: \(x_n=0.05\) never approaches zero and has **no** terms outside \((-0.1,0.1)\).

   **Fix:** replace the final clause with:  
   `Իսկ «անվերջ քանակով» պատասխանը սխալ է, քանի որ $n\gt10$ դեպքում բոլոր անդամները շերտում են։`

8. **Minor — W1 retains a success verdict while its inputs are being changed.**  
   [ma-sequence-limit.js:282](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/js/ma-sequence-limit.js:282).

   After successfully checking \(N=10\), ε `0,1`, type `0,01` without leaving the field. The old success message remains visible. This violates the explicit rule that changing any input clears previous feedback.

   **Fix:** handle `input`, rather than only `change`, for both fields:
   ```js
   epsIn.addEventListener("input", readEps);
   nIn.addEventListener("input", readN);
   ```

9. **Minor — The plot labels become unreadable at supported input extremes.**  
   [ma-sequence-limit.js:313](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/js/ma-sequence-limit.js:313), also line 314.

   With ε `0,000001` and zoom enabled, all three vertical labels read `0` for a zero target, or `1` for target 1. At \(N=1{,}000{,}000\), the horizontal labels overlap: their measured widths reach 52.5 units while neighbouring ticks are only 39 units apart.

   **Fix:** use symbolic band labels, avoiding rounded endpoint values:
   ```js
   const yt = [
     { v: s.a - e, label: s.a === 0 ? "−ε" : "1−ε" },
     { v: s.a,     label: String(s.a) },
     { v: s.a + e, label: s.a === 0 ? "ε" : "1+ε" }
   ];
   ```
   In windowed views, label horizontal ticks by `t.v - N` and change the axis label to `n−N`; retain the absolute range caption.

10. **Minor — Two formulas overflow at 360 px, and the dedicated check misses them.**  
    [sequence-limit.html:151](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/math-analysis/sequence-limit.html:151), also line 519; [sequence_limit_browser.mjs:55](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/math_analysis/checks/sequence_limit_browser.mjs:55).

    At 360 px, the definition occupies 291 px in a 273 px column. P8’s displayed proof occupies 328 px in a 300 px column. This occurs in both themes. The browser test checks overall page width while solutions are hidden; internal formula scrolling does not increase page width.

    **Fix:** split both displays using `gathered`. For the definition:
    ```tex
    \begin{gathered}
    \forall\varepsilon\gt0\ \exists N\in\N\\
    \forall n\gt N:\quad |x_n-a|\lt\varepsilon
    \end{gathered}
    ```
    In P8, put the left-hand absolute value on the first row and the upper bound on the second. After the reveal assertions, open all solutions and assert that every `.katex-display` has `scrollWidth <= clientWidth + 1`.

11. **Minor — Numeric inputs can pass validation as Infinity and produce invalid SVG coordinates.**  
    [ma-sequence-limit.js:226](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/js/ma-sequence-limit.js:226), lines 233 and 385.

    A 310-digit integer target is accepted as numeric although `Number(...)` returns `Infinity`. The browser then produces SVG containing `NaN` and `Infinity`. The same input as ε produces an “all inside” message. Separately, finite terms such as `10^308*(-1)^n` make `hi - lo` overflow.

    **Fix:** make `parseReal` reject non-finite conversions:
    ```js
    const v = Number(s.replace(",", "."));
    return Number.isFinite(v) ? v : null;
    ```
    Make numeric target parsing use this validated conversion. Before plotting, validate the span and padded bounds with `Number.isFinite`; on failure, clear the plot and abort `run()` with:  
    `Արժեքների տիրույթը չափազանց մեծ է նկարի համար։`

12. **Minor — The signed-denominator parser bypasses the ambiguity rejection.**  
    [ma-sequence-limit.js:132](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/js/ma-sequence-limit.js:132).

    `1/2n` is rejected, but `1/-2n` is accepted and interpreted as \(1/(-2n)\). Unary minus discards the `implicit` marker that the division check relies on.

    **Fix:** preserve the marker through unary negation:
    ```js
    return t.t === "-"
      ? { t: "neg", a, implicit: !!a.implicit }
      : a;
    ```
    Add rejection tests for `1/-2n` and `1/-2(n+1)`, while continuing to accept `1/(-2n)`.

13. **Minor — The evaluation-error sentence incorrectly extends one failure to later terms.**  
    [ma-sequence-limit.js:378](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/js/ma-sequence-limit.js:378).

    For `1/(n-2)`, only \(n=2\) is undefined; \(n=3\) equals 1. Nevertheless, the Armenian message says the term cannot be calculated “starting from” that index.

    **Fix:** replace:
    ```text
    n = ${sc.stopAt} համարից սկսած անդամը
    ```
    with:
    ```text
    n = ${sc.stopAt} համարով անդամը
    ```
    Replace `նկարը կանգնում է այնտեղ` with `նկարը կանգնում է դրանից առաջ`. Update the browser assertion at line 103 from `համարից` to `համարով`.

14. **Minor — Widget selection states and plots lack accessible equivalents.**  
    [ma-sequence-limit.js:270](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/js/ma-sequence-limit.js:270), lines 279, 314 and 392.

    All sequence and ε chips report `aria-pressed=null`; their selected state exists only through colour. Both plot types have `role="img"` without an accessible name, unlike the named SVGs in `ra1.js`.

    **Fix:** initialise and update `aria-pressed` wherever `.on` is assigned. After creating each plot, set `pl.svg`’s `aria-label` to identify the formula, displayed index range, and band or threshold. Group each widget’s controls under its heading using `role="group"` and `aria-labelledby`.

15. **Minor — Some numerical and clip checks do not establish what their descriptions claim.**  
    [sequence_limit_check.mjs:107](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/math_analysis/checks/sequence_limit_check.mjs:107), also lines 136–142.

    The comparison tolerance accepts zero as the supposedly hand-checked value of \(n/2^n\) at \(n=50\):
    \[
    50/2^{50}\approx4.44\times10^{-14}<10^{-12}.
    \]
    Also, replacing every clip with `0–42` would still pass the clip checks: they verify count and membership in the chapter-start set, not the required ordered intervals.

    **Fix:** use a genuinely relative comparison:
    ```js
    const close = (a, b) => Number.isFinite(a) &&
      (a === b || Math.abs(a - b) <= 1e-12 * Math.abs(b));
    ```
    Additionally compare `clips` with:
    ```js
    [
      [0,42], [42,123], [123,170], [170,215],
      [215,268], [268,311], [311,367], [367,412],
      [412,445], [445,489], [489,553], [553,578]
    ]
    ```

16. **Minor — The generated search index is stale.**  
    [math-analysis.js:3](C:/Users/hayk_/OneDrive/Desktop/misc/sample_problems_qysu/site/assets/search/math-analysis.js:3).

    `node tools/build_search_index.mjs --check` exits with status 1 for this file. Its S2 text still says `Վերևում կարող եք ընտրել…`, whereas the page says `Կոճակներով կարող եք ընտրել…`.

    **Fix:** regenerate with `node tools/build_search_index.mjs` after applying the page corrections.

Overall verdict: **not ready to publish**. Incorrect boundary classifications, an unwinnable game setting, invalid model choices of \(N\), and premature answer reveals need correction. I made no repository edits.