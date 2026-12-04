# Codex review of lean_riemann/PLAN.md v1 (2026-12-04)

gpt-6.1-sol, reasoning xhigh, web search on; prompt: files, owner requirements and sources only. Every finding was verified and applied (see PLAN.md, last section). Report as returned, with local links made relative:

1. **high — [lean_riemann/PLAN.md:1](../lean_riemann/PLAN.md): The premise overstates the absence of human understanding.** Lines 22 and 86 repeat this as an absolute.
   
   **Evidence:** [Rubinstein’s page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) already provides “two expository papers,” dated 22 and 27 November. They explain substantial reductions while explicitly leaving central arguments dependent on the formal development.
   
   **Exact fix:** Replace the title with **“How a proof can be checked before people fully understand it.”** Replace “nobody can explain it yet” and “not yet known: why it is true” with **“Human-readable study guides and partial explanations exist; a complete, independently understood exposition remains work in progress.”**

2. **high — [lean_riemann/PLAN.md:80](../lean_riemann/PLAN.md): “The kernel is the only part you must trust” is false.**
   
   **Evidence:** The [Lean reference](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) separates proof acceptance from the intended meaning of the statement, axiom dependencies, and protection against malicious code. Independent implementations also share mathematical foundations and execution infrastructure.
   
   **Exact fix:** Replace with **“The kernel checks the formal derivation. Confidence also requires checking what the statement means and which axioms it uses. Separately implemented checkers reduce dependence on bugs in one implementation.”** Explain axioms as accepted starting rules, and label the card **“Standard foundations only; no assumed RH or unfinished lemmas.”**

3. **high — [_knowledge/lean_riemann_facts.md:72](../_knowledge/lean_riemann_facts.md): The conditional-results examples conflate RH with stronger hypotheses.**
   
   **Evidence:** [Fan and Pollack](https://arxiv.org/abs/2505.05601) specify that Hooley’s Artin result assumes GRH for Dedekind zeta functions of cyclotomic–Kummer extensions. The verified release concerns Dirichlet L-functions, a narrower scope. Weak Goldbach already has an [unconditional proof](https://arxiv.org/abs/1312.7748).
   
   **Exact fix:** Delete both examples. Substitute **“RH implies stronger bounds on the error in estimating the number of primes; use Schoenfeld’s prime-counting bound as the concrete example.”** Only remove an «եթե» stamp in beat 8 after identifying the precise hypothesis required by that result.

4. **medium — [lean_riemann/PLAN.md:78](../lean_riemann/PLAN.md): The `sorry` beat does not explain that incomplete proofs can compile successfully.**
   
   **Evidence:** Lean implements `sorry` through `sorryAx`, which [can establish any proposition](https://lean-lang.org/doc/reference/latest/Axioms/). The [validation reference](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) also warns that unfinished imported dependencies can survive an editor check.
   
   **Exact fix:** Show **`example : 2 + 2 = 5 := by sorry`**, its warning, and successful compilation. Say **“Compilation alone is insufficient. We check the final theorem’s complete dependency chain for `sorryAx` and other unapproved axioms.”** Show the trusted axiom report immediately afterward.

5. **medium — [lean_riemann/PLAN.md:77](../lean_riemann/PLAN.md): The arithmetic demonstration risks presenting Lean as a truth-deciding calculator.**
   
   **Evidence:** Rejecting `rfl` rejects that proposed proof; it does not generally establish that a proposition is false. The closing “Lean answers ‘is it true?’” at line 87 reinforces this mistake.
   
   **Exact fix:** Label the outcomes **“This proof accepted”** and **“This proof rejected.”** Add **“Failure to find a proof does not show that a statement is false.”** Follow with **`example (n : Nat) : n + 0 = n := rfl`**, explaining that it covers every natural number without enumerating them. Replace the closing claim with **“Lean checks whether this formal proof establishes this formal statement.”**

6. **medium — [lean_riemann/PLAN.md:83](../lean_riemann/PLAN.md): Two distinct statement checks are reduced to nearly interchangeable checklist labels.**
   
   **Evidence:** [Buzzard’s questions 1 and 3](https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/) distinguish interpreting the trusted mathematical statement from detecting changed meanings inside untrusted imports. The [FRO statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) explicitly describes a separate file importing only Mathlib.
   
   **Exact fix:** Demonstrate a fake “all primes equal two” result after redefining “prime” to mean “equal to two.” Then show **trusted statement + definitions → comparison ← submitted theorem + definitions**. Say **“Matching names or printed text is insufficient; the comparison checks the underlying meanings across the two environments.”**

7. **medium — [lean_riemann/PLAN.md:72](../lean_riemann/PLAN.md): The general audience has not been taught what the plotted zeros represent.**
   
   **Evidence:** Beat 6 introduces a function and its zeros; beat 7 immediately introduces the critical strip and line. Neither defines a function, a zero, or why an input needs two coordinates. This conflicts with the stated audience requiring no mathematics.
   
   **Exact fix:** Before the strip, add **“A function takes an input and returns an output. A zero is an input whose output is zero. Here an input has two coordinates, so we draw it as a point.”** Mark the horizontal coordinate **½**, explain that these dots represent inputs rather than primes, and explicitly exclude the negative-even zeros.

8. **medium — [lean_riemann/PLAN.md:73](../lean_riemann/PLAN.md): “Wiggles are as small as possible” overstates what RH guarantees, and the approximation being compared is unspecified.**
   
   **Evidence:** [Schoenfeld’s result](https://www.ams.org/mcom/1976-30-134/S0025-5718-1976-0457374-X/S0025-5718-1976-0457374-X.pdf) gives an upper bound on the error relative to the logarithmic integral. It does not minimize every fluctuation or make primes evenly spaced.
   
   **Exact fix:** Specify **li(x)** as the smooth estimate in beat 5. Replace the wording with **“RH puts a strong ceiling on how far the total prime count can depart from this estimate. It does not make the gaps between consecutive primes regular.”** Illustrate an allowed error envelope.

9. **medium — [lean_riemann/PLAN.md:25](../lean_riemann/PLAN.md): Naming Claude’s manufacturer does not disclose the author’s commercial affiliation.**
   
   **Evidence:** The fact sheet records Alpöge’s Anthropic employment at line 29, but the release beat omits it. [Sernau’s README](https://github.com/lsernau/grh-lean) also identifies the shortening as work produced with Anthropic colleagues and Claude.
   
   **Exact fix:** Add to beat 2 **“Alpöge works at Anthropic, which makes Claude.”** Attribute accounts of Claude’s creative contribution to the authors. Explain that independently reproducible verification concerns the released proof artifact, not an independent measurement of how much work the model performed.

10. **medium — [lean_riemann/PLAN.md:68](../lean_riemann/PLAN.md): The selected reactions omit the substantive criticism already recorded in the fact sheet.**
    
    **Evidence:** In [Quanta’s original reporting](https://www.quantamagazine.org/updates/transformation/), Radziwiłł questions whether symbolic verification supplies the understanding mathematicians seek. The outline includes several confidence and significance endorsements but no comparable objection.
    
    **Exact fix:** Replace one reaction card with a dated paraphrase: **“Radziwiłł’s objection: establishing correctness does not replace explaining the mathematical ideas.”** Identify this as a criticism of understanding and presentation, rather than a reported failure of the formal checks.

11. **medium — [lean_riemann/PLAN.md:68](../lean_riemann/PLAN.md): “No journal review yet” is stronger than the evidence, and the prize process is unexplained.**
    
    **Evidence:** Fact-sheet line 51 establishes absence of a complete journal-published account, which does not establish absence of any refereeing. [Clay’s statement dated 4 December](https://www.claymath.org/news/millennium-prize-problems-update/) emphasizes human understanding and acceptance. Its [current rules](https://www.claymath.org/millennium-problems/rules/) require qualifying publication, at least two subsequent years, and general acceptance.
    
    **Exact fix:** Use **“Public formal verification is documented; no complete journal-published exposition has been identified as of 4 December. The Clay award follows a separate publication and evaluation process.”** Add the current rules and today’s statement to the fact sheet; do not imply that the waiting period began with the Lean release.

12. **medium — [lean_riemann/PLAN.md:87](../lean_riemann/PLAN.md): The shrinking bars compare inconsistent units and imply a misleading sequence.**
    
    **Evidence:** [Sutherland’s shorter-proof audit](https://math.mit.edu/~drew/shortgrh/) distinguishes total lines **17,374,215 / 477,124 / 112,827** from code-only lines **15,531,759 / 299,902 / 76,149**. The readable and compact versions are two editions of the same release.
    
    **Exact fix:** Branch the original into two bars labelled **“Readable edition: 477,124 total lines”** and **“Compact edition: 112,827 total lines,”** both dated 25 November. Use total lines throughout, update fact-sheet line 55 from this primary audit, and do not treat line count as a measure of comprehension.

13. **medium — [lean_riemann/PLAN.md:85](../lean_riemann/PLAN.md): “Needed 48 hours” presents one configuration’s runtime as a requirement.**
    
    **Evidence:** [Sutherland’s log](https://math.mit.edu/~drew/grh/) also reports **9 h 8 min** for the same binary and export after changing an allocator setting, with the same **82.6 GiB** peak memory.
    
    **Exact fix:** Say **“One single-threaded check with default settings took about 48 hours and peaked at 82.6 GiB.”** Add the faster configuration to fact-sheet line 124, or omit runtime from the narration.

14. **medium — [_knowledge/lean_riemann_facts.md:94](../_knowledge/lean_riemann_facts.md): “Lean gives every function a value everywhere” overgeneralizes the total-function requirement.**
    
    **Evidence:** Functions are total on their declared domains; a domain can exclude a pole. [Loeffler and Stoll](https://arxiv.org/html/2503.00959v2) explain this particular construction and its value at one. Mathlib’s [actual lemma](https://raw.githubusercontent.com/leanprover-community/mathlib4/master/Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean) is `riemannZeta_one`.
    
    **Exact fix:** Replace with **“This Mathlib definition has type ℂ → ℂ, so its construction also assigns a conventional value at the pole. The RH statement excludes that input.”** Replace the remembered lemma and secondary citation with the actual source, and remove their `[V]` status.

15. **medium — [lean_riemann/PLAN.md:99](../lean_riemann/PLAN.md): Timed sentence display lacks a nonblocking design compatible with the narration API.**
    
    **Evidence:** `animations/scenes/narration.py:39` starts a beat and returns immediately; line 57 calls it before subsequent animations. Waiting through caption sentences inside `say()` would consume the beat before those animations begin.
    
    **Exact fix:** Require **“`say()` returns immediately. Draft captions use precomputed cue offsets and a time-based updater during subsequent plays and waits. Preserve the overlay during scene clearing and remove its updater when the beat changes.”** Require an explicit draft flag; missing audio in final mode must remain an error.

16. **medium — [lean_riemann/PLAN.md:100](../lean_riemann/PLAN.md): Splitting on `՞` breaks Armenian words.**
    
    **Evidence:** `animations/narration/sequence_limit.hy.json:2` contains `Ի՞նչ է ճշգրիտ նշանակում…`; the proposed delimiter splits inside `Ի՞նչ`. `animations/AUTHORING.md:73` explicitly places the question mark on the stressed vowel.
    
    **Exact fix:** Split Armenian sentences at **`։` followed by whitespace**, retaining punctuation and original character offsets. Treat `՞` as part of the word. Split oversized captions separately at word boundaries.

17. **medium — [lean_riemann/PLAN.md:101](../lean_riemann/PLAN.md): `fit()` does not implement the promised two-line readable captions.**
    
    **Evidence:** `animations/scenes/_template.py:35` only calls `scale_to_fit_width`; it neither wraps nor enforces a minimum size. The proposed starting size, 22, is already the house minimum.
    
    **Exact fix:** Pre-wrap captions using measured Arial text widths at size 24; divide longer sentences into multiple cues. Enforce at most two lines and a minimum size of 22. Reserve a bottom strip outside the diagram’s layout area instead of covering existing captions or axes.

18. **medium — [lean_riemann/PLAN.md:103](../lean_riemann/PLAN.md): Estimated phrase timing is presented as reliable retiming.**
    
    **Evidence:** `animations/scenes/narration.py:73` uses `i / len(text)` rather than measured speech alignment. `until()` and `finish_beat()` only add waits; they cannot shorten animations that overrun a shorter TTS clip.
    
    **Exact fix:** Replace lines 103–104 with **“Draft timing is approximate. Keep each beat’s animations within its available duration, scaling or capping their durations when necessary. After TTS, verify phrase synchronization and beat overruns; replacing the manifest alone does not guarantee synchronization.”**

19. **medium — [lean_riemann/PLAN.md:81](../lean_riemann/PLAN.md): The verbatim RH definition has no readable code layout specified.**
    
    **Evidence:** Fact-sheet line 89 is one 92-character line. Manim’s installed `code_mobject.py:216` preserves supplied line breaks; the house `fit()` can only shrink the resulting block.
    
    **Exact fix:** Display this whitespace-only reformatting, without shrinking below the text-size floor:

    ```lean
    def RiemannHypothesis : Prop :=
      ∀ (s : ℂ)
        (_ : riemannZeta s = 0)
        (_ : ¬∃ n : ℕ, s = -2 * (n + 1))
        (_ : s ≠ 1),
        s.re = 1 / 2
    ```

    Reveal and explain one clause at a time.

20. **medium — [lean_riemann/PLAN.md:126](../lean_riemann/PLAN.md): The proposed course-brief exclusions leave conflicting instructions.**
    
    **Evidence:** `codex_video_brief.md:11` still specifies 15–20 beats, 4,000–5,200 characters and 6–8 minutes. Line 43 prohibits shared-helper edits, conflicting with the proposed `narration.py` change. Rule 9 still assigns colours to epsilon and delta.
    
    **Exact fix:** Specify a separate explainer brief replacing the course opening, output budget, colour semantics and allowed-file list. Explicitly include the draft helper and narration integration in that later implementation scope.

21. **medium — [lean_riemann/PLAN.md:87](../lean_riemann/PLAN.md): The closing does not answer the requested “what changes” question beyond proof-checking philosophy.**
    
    **Evidence:** Its content is trust, understanding and shrinking code. The owner explicitly requested consequences; [Schoenfeld’s conditional bounds](https://www.ams.org/mcom/1976-30-134/S0025-5718-1976-0457374-X/S0025-5718-1976-0457374-X.pdf) supply a concrete mathematical consequence.
    
    **Exact fix:** Allocate part of the closing to **“The immediate change is mathematical: results whose remaining assumption was this hypothesis become unconditional. Turning the proof’s ideas into new methods or technology requires further work.”** Show one previously introduced conditional result becoming unconditional.

22. **low — [lean_riemann/PLAN.md:89](../lean_riemann/PLAN.md): The duration budgets disagree.**
    
    **Evidence:** The table totals **7,150 characters**. At the specified rate, plus `NarratedScene.PAD = 0.35` for 22 beats, that is approximately **10:04** before additional overruns. The listed section times total **10:50**.
    
    **Exact fix:** Set one provisional budget: **6,800 spoken Armenian characters, approximately 9:27 speech plus 8 seconds of beat padding, leaving about 26 seconds for additional holds.** Replace the section allocations with **0:25 hook, 0:55 release/status, 2:00 RH, 4:00 Lean, 2:10 verification, 0:30 closing**, and rebalance the table accordingly.

23. **low — [lean_riemann/PLAN.md:35](../lean_riemann/PLAN.md): Unqualified adoption of the short-video checks leaves an inappropriate file-size gate.**
    
    **Evidence:** `animations/tools/render_check.py:68` fixes the 720p budget at 1.5 MiB; line 466 adds a warning above it, and line 537 makes warnings fail strict mode.
    
    **Exact fix:** Specify serial **480p15 previews and 720p30 finals** on the laptop, plus a separate long-video size allowance. Add a configurable size-budget argument for this video while retaining strict layout checks.

24. **low — [lean_riemann/PLAN.md:108](../lean_riemann/PLAN.md): The code and success visuals conflict with the mandatory palette.**
    
    **Evidence:** Beat 17 explicitly uses green. `animations/AUTHORING.md:46` forbids other colours; installed Manim `code_mobject.py:177` defaults to the `vim` syntax theme.
    
    **Exact fix:** Use BLUE for accepted results, RED for rejected results and ORANGE for pending checks. Specify a custom Pygments style restricted to the house palette and an explicit BG code background.

25. **low — [lean_riemann/PLAN.md:71](../lean_riemann/PLAN.md): The proposed numerical dependency is absent.**
    
    **Evidence:** A read-only import in the animation environment returned `ModuleNotFoundError: No module named 'mpmath'`. `animations/pyproject.toml:6` declares only Manim and contourpy.
    
    **Exact fix:** Add and lock `mpmath` before implementing that visual. Compute zeros and sampled curve data once, outside per-frame updaters.

Could not check:

- Lean snippet execution or proof-artifact acceptance independently of the published verification logs.
- Rendered readability, actual render memory/time, spoken Armenian delivery or final synchronization.
- Original interview audio and every historical day-level date in the Wiles/Kepler material.
- The exact first introduction date of Mathlib’s RH definition and the edition underlying the “nine-page” Riemann-paper count.