# Codex review of the script, version 1 (2026-12-24)

14 findings; the decisions are the coordinator's. Beat names are those of both versions, line numbers were not given.

| finding | severity | what was done in version 2 |
|---|---|---|
| F1 | critical | accepted: `largest` uses an irregular sequence, not the example, and no counter; x_n ≤ y_n < c + ε for n > N(ε), then y_n ≥ c > c - ε gives k ≥ n with x_k > c - ε, then the open band with infinitely many terms for every ε, the criterion in words beside theorem 3.2, and the level (c + d)/2 for a larger d |
| F2 | critical | accepted: ∀ε > 0 ∃N(ε) ∀n > N(ε), first ε, then N moves; n > N ≥ 1/ε. Shown with ε = 1/4 and 1/7, because 1/10 would give the answer of the next stop away |
| F3 | critical | accepted: the curtain covers x_3 while y_4 appears; the wrong first answer stands under the table, the plot does not go back |
| F4 | major | accepted in sense, own wording: which number do the upper terms approach when the number of the term grows |
| F5 | major | accepted: the hook only says "it seems"; growing indices in voice and picture; two different partial limits first, then the limit is crossed out; the reason why there is no third one stands in the bottom line |
| F6 | major | accepted: z_{n+1} ≥ z_n in `rise_answer` (voice and screen), y_n ≥ z_n ≥ z_1 in `limit`, the reflection inf{x_n, ...} = -sup{-x_n, ...} near the end of `largest` |
| F7 | major | accepted: both directions as one line each, the second one also in the voice, with theorem 3.1 |
| F8 | major | changed: the stop stays and decides something new. Two students, "nothing above 1 from some number on" and "nothing above 1,1 from some number on"; the answer leads to the sentence with ε |
| F9 | major | accepted: 'n is even' stands beside n < 10 before the dots come |
| F10 | major | changed: no sets to choose from; the student finds all partial limits, then the upper and the lower one, then whether the floor touches a term. Both facts for the floor are said and shown. The sine formula is gone |
| F11 | major | accepted: one question, "bounded" in voice and picture, the invitation to comment when it is said |
| F12 | major | changed: one odd and one even removal slowly with numbers, then an even run without numbers, then at least 1,5 s of stillness |
| F13 | major | accepted: "in our first example"; 0 < y_n - 1 ≤ 1/n and the same for the floor stand at the picture |
| F14 | major | accepted: both spoken explanations of wrong answers are gone, the crosses stay; the room went to F1, F5 and F7, so the total is 8:56 |

## The review

**F1 · Critical · `largest`**  
The proof jumps from infinitely many terms above \(c-\varepsilon\) to \(c\) being a partial limit. The viewer never sees why infinitely many of those terms also lie *strictly* below \(c+\varepsilon\). Relabelling the example’s strip with \(c\) and retaining its counter also makes the counts 4 and 9 look general. **Fix:** Drop the counter here. Show \(x_n\le y_n<c+\varepsilon\) for \(n>N(\varepsilon)\). At the lower line, show that \(y_n>c-\varepsilon\) gives some \(k\ge n\) with \(x_k>c-\varepsilon\). Then light the open band to show that it contains infinitely many terms for every \(\varepsilon>0\). Put the criterion itself on screen alongside “Theorem 3.2.” At the midpoint for \(d>c\), make explicit that a subsequence tending to \(d\) would eventually stay above that midpoint. [Musoyan, PDF pp. 50–52] (Musoyan, part 1)

**F2 · Critical · `slip_answer`**  
The storyboard raises the line by \(\varepsilon\) and clears the red dots while leaving the old \(N\) in place. A fixed \(N\) can fail for smaller \(\varepsilon\), even if the first counterexample lies off-screen. **Fix:** Write \(\forall\varepsilon>0\;\exists N(\varepsilon)\;\forall n>N(\varepsilon): x_n<1+\varepsilon\). Move \(N\) only after choosing \(\varepsilon\), and justify the move with \(n>N\ge 1/\varepsilon\). Use the specific cutoff \(N=10\) after `count_ask`, since \(x_{10}=1{,}1\) fails the strict inequality.

**F3 · Critical · `ceiling_answer`**  
The direction for \(y_4\) says “no movement,” leaving the curtain at the \(y_3\) position. The next direction rewinds the curtain without restoring the ceiling. If the ceiling stays at \(5/4\), it sits below the newly uncovered \(x_2=3/2\). **Fix:** Cover \(x_3\) as \(y_4\) appears and keep only the ceiling still. Show the \(-2\) mistake in the table with a cross, without rewinding the plot.

**F4 · Major · `up_ask`**  
“How high will they be in the far future?” leaves the target undefined in both languages. A student can reasonably read it as asking for an upper bound, in which case \(3/2\) works and \(1\) fails. **Fix:** Ask “Which number do the even-indexed terms approach as their indices grow?” In Armenian, «Ո՞ր թվին են մոտենում զույգ համարներով անդամները, երբ համարները մեծանում են»։ Keep the three choices and reveal the level \(1\) after the pause.

**F5 · Major · `hook`, `partial`**  
Six jumps establish no conclusion about convergence. Later, the caption “each term is in one of the two groups” skips the step that rules out other partial limits. A first-time viewer also never gets the increasing-index condition for a subsequence. **Fix:** Keep the hook as a question. At `partial`, show \(x_{n_k}\) with \(n_1<n_2<\cdots\). Before naming the extrema, add the short argument that every convergent subsequence has infinitely many even or infinitely many odd indices, and that further subsequence retains its limit. Cross out \(\lim x_n\) once the two different partial limits are established.

**F6 · Major · `limit`, `largest`**  
The general floor argument is missing. The prior demonstration proves that the ceiling never rises, while the floor has only risen in one example. Later, `largest` identifies \(\lim y_n\) with the largest partial limit, and the takeaway assumes the corresponding floor identity. **Fix:** At `limit`, show \(z_{n+1}\ge z_n\) and \(m\le z_n\le y_n\le M\). At the end of `largest`, give the one-line reflection \(z_n(x)=-y_n(-x)\) and use it to identify \(\lim z_n\) with the smallest partial limit.

**F7 · Major · `meet`**  
The beat demonstrates a squeeze for one sequence and immediately states an if-and-only-if. The converse appears only in the build notes. **Fix:** Build the two directions on screen. A common ceiling and floor limit \(a\) gives \(x_n\to a\) by the displayed inequality. If \(x_n\to a\), every subsequence tends to \(a\) by Theorem 3.1, so both extrema equal \(a\).

**F8 · Major · `slip_ask`**  
This is the redundant stop. `up_answer` already says every even term is greater than \(1\), and `partial` identifies the infinite even subsequence. The pause asks for a verdict whose counterexample has already been stated. **Fix:** Cut the ring and turn the claim into a brief setup for `slip_answer`. Keep `count_ask` as the next stop, where the student has a new result to compute and use in `largest`.

**F9 · Major · `count_answer`**  
The panel’s \(1/n>1/10,\ n<10\) drops the parity condition. Read on its own, it leads straight to the intended wrong answer of nine. **Fix:** Put \(n\) even beside \(n<10\) before any dots arrive. Keep \(x_{10}=1{,}1\) on the threshold so the student can see why the strict count is four.

**F10 · Major · `task_ask`, `task_answer`**  
The final pause asks for two extrema and floor contact while the screen supplies a sine formula, eight values, and three rules. It never asks for the third partial limit, even though that is what distinguishes the task from the opening example. The answer also says all terms are above \(-1\), which alone does not establish that the floor is exactly \(-1\). **Fix:** Keep the three rules, offer candidate sets of partial limits and a yes/no choice for contact, then read the extrema from the chosen set in `task_answer`. At the floor reveal, show both \(-1+2/n>-1\) and \(-1+2/n\to-1\) along \(n=3,7,11,\ldots\).

**F11 · Major · `closing`**  
The script asks two questions. The Armenian second question drops “bounded,” which the English and the card retain. **Fix:** Keep the opposite-sign pair as the example and remove its separate question. Ask only what relation holds between \(\limsup(a_n+b_n)\) and \(\limsup a_n+\limsup b_n\) for two bounded sequences. Show the invitation to comment when it is spoken at the start.

**F12 · Major · `curtain`**  
Ten changes at \(0.4\) seconds each ask the viewer to follow the disappearing point, the moving boundary, and a new fraction together. The estimated window is 8.3 seconds for an 8.2-second sequence, with almost no timing margin. **Fix:** After the first odd and even removals, show one more of each at a readable pace and hold the resulting frame for at least 1.5 seconds. Cut the remaining rapid removals and their readouts.

**F13 · Major · `limit`**  
“Our example” and «Մեր օրինակում» immediately follow \(1-1/n\), while the values \(1\) and \(-1\) refer to the opening alternating sequence. The finite plot also gives no reason that its staircases approach those exact heights. **Fix:** Say “In our first example” in both versions. At the returning plot, show that each boundary is within \(1/n\) of its labelled level.

**F14 · Major · `ceiling_answer`, `task_answer`, `closing`**  
The 8:53 estimate leaves about six seconds of margin and reaches 9:01 at 700 characters per minute. The actual voice duration is still unknown. **Fix:** Cut the spoken wrong-answer explanations after the four heights in `ceiling_answer` and at the end of `task_answer`. Keep the crosses and the \(x_{11}<-5/7\) comparison on screen. Those cuts save about 15 seconds at the planned rate. Check the total against the actual clips with the full pauses included.