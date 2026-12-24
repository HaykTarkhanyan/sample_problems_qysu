# Codex review of the script "in which direction is the climb steepest?", version 1, 2026-12-24

Told not to edit files; on version 1 of `PLAN.md` and the narration (commit `7b21025`). The coordinating session decided what to apply;
version 2 of the script holds the result. The Armenian wording in the report is Codex's and was not copied. The report below is as written, only citation
tags are dropped and paths made relative.

## What was done with each finding

| finding | beats | done in version 2 |
|---------|-------|-------------------|
| F1 | `hook`, `slopes`, `plane`, `zero_ask` | applied: the question is about this very point; slope = limit of climb / step; the real step lies on the BLUE ground, the straight climb on the tangent plane, the direction arrow of length 1 on the map |
| F2 | `largest_ask`, `turn` | applied: φ is the angle between two vectors, the turn of the arrow from the gradient is θ |
| F3 | `theorem` | applied: "if the function is differentiable at the point, the formula is right"; partial derivatives alone "are not enough" |
| F4 | `theorem`, `map` | applied: "the slope is zero in all directions, and no direction stands out", the curved top with its level tangent plane; "at every point except the top"; instead of the instruction about second derivatives a short pointer to the saddle video (coordinator) |
| F5 | `plane`, `formula` | applied: "in the direction of the x axis, then of the y axis", changes in height with their signs; legs a, b, then tv₁, tv₂ |
| F6 | `compute_answer`, `gradient` | applied: the options a and b are crossed out after stop 2, c stays open and is ticked when the gradient lands between the two (coordinator) |
| F7 | `formula`, `theorem`, `slip_answer` | applied: the limit as a definition, t → 0 from both sides; ε(t) after dividing by t; "for t > 0 already" at the quotient of the claim |
| F8 | `zero_ask`, `turn`, `level`, `takeaway` | applied: w for a vector of any length; the level line as a path γ in one line; "the tangent of the (smooth) level line" |
| F9 | `slip_ask` | applied: "let us check my friend's claim", heading without the word slip |
| F10 | `largest_ask` | applied: the product of the lengths is reduced to abs(g)·cos φ before the question, only this line stays bright; "without rounding" |
| F11 | `map`, `closing` | applied: nothing moves along a gradient any more; the arrows at other points stand still; the rule of the way is on the closing card |
| F12 | `task_ask`, `task_answer` | applied: the length of the gradient is asked, exact value; the slope towards the top is gone |
| F13 | `map` | applied: the aside is cut |
| F14 | `compute_answer`, `gradient` | applied: w stands on the map when it is named; "the largest slope is the length of the gradient" |
| F15 | `gradient`, `level`, `slip_answer` | applied: swing and second microscope are cut, the camera has 3,0 s of voice for its 2,3 s; 8:45 at 710 characters a minute, nine minutes are reached at 688 |

## The report

**F1 · critical · `hook`, `slopes`, `plane`, `zero_ask`**  
The voice asks about one step, and the picture gives a one-unit step east a rise of 2 and north a rise of 4. On the actual hill those rises are 1 and 2. Even a unit step in the zero-slope direction loses \(1,2\) units of height. Ask about the steepest direction at the walker’s point. Draw the actual short step \(tv\) on the blue surface and the linear rise on the tangent plane. Label the slope as the limit of rise divided by step length. Keep the unit direction arrow visually distinct from the shrinking step. [Plan, slopes through formula](math_analysis/active_videos/gradient/PLAN.md)

**F2 · critical · `largest_ask`, `turn`**  
\(\varphi\) is introduced as the angle between two vectors, then takes values of \(270^\circ\) and \(360^\circ\). The ordinary angle between the vectors is at most \(180^\circ\). Keep \(\varphi\) for Musoyan’s formula. Label the graph axis \(\theta\), the counterclockwise turn from the gradient, and write \(D_vf=\sqrt{20}\cos\theta\) during the sweep.

**F3 · critical · `slip_answer`, `theorem`**  
Both languages say the function *must* be differentiable for the formula to hold. The counterexample shows that partial derivatives alone give no guarantee. It does not show that differentiability is necessary. State the implication directly. «Եթե ֆունկցիան կետում դիֆերենցելի է, բանաձևը ճիշտ է»։

**F4 · critical · `theorem`, `map`**  
The voice says there is no steepest direction when the gradient is zero. Every unit direction attains the same maximum slope, zero. Say «Բոլոր ուղղություններով թեքությունը զրո է։ Առանձնացող ուղղություն չկա»։ Keep the curved summit visible with its horizontal tangent plane, cut the instruction about second derivatives, and qualify the round-hill claim with “away from the summit.”

**F5 · critical · `plane`, `formula`**  
“Any step” cannot be decomposed into two positive steps east and north. The script later uses a negative north component itself. Say “along the \(x\)-axis, then along the \(y\)-axis,” and show signed displacements. Label the legs of the actual step \(tv_1,tv_2\) and call \(2tv_1,4tv_2\) signed height changes.

**F6 · critical · `predict_ask`, `compute_answer`, `gradient`**  
Beating north and north-east rules out those two rays. It does not prove the maximizer lies between them. The script checks c at about 2:45, roughly 1:42 after stop 1 resumes, before it has proved the claim. This is the stop closest to decorative. Immediately after the pause, carry the choice forward on the card as a comparison to test. In `compute_answer`, cross out a and b and leave c open. Check c in `gradient` when the maximizing arrow lands inside the arc.

**F7 · major · `formula`, `slip_answer`, `theorem`**  
Musoyan defines the derivative as a **two-sided limit, when it exists**. `formula` shows the quotient, removes its last term, and names the result without ever displaying that definition. Put \(\displaystyle D_vf(P)=\lim_{t\to0}\frac{f(P+tv)-f(P)}t\) on screen at “This is called.” Use \(t\) for the signed parameter and \(|t|\) for step length. In `theorem`, show the quotient after dividing by \(t\ne0\), then send \(\varepsilon(t)\) to zero. In `slip_answer`, the right-hand divergence already rules out a finite derivative. Label it as that test.

**F8 · major · `zero_ask`, `turn`, `level`, `takeaway`**  
The zero-slope stop asks for a nonunit vector using notation just reserved for unit vectors. Then the contour argument jumps from walking on a curved path to taking a derivative along a straight tangent. Use \(w\ne0\) in the stop and ask for \(g\cdot w=0\). At the tangent reveal, show \(0=(f\circ\gamma)'(0)=\nabla f(P_0)\cdot\gamma'(0)\) for the displayed level curve. On the takeaway, say “tangent to the level curve where it is smooth.”

**F9 · major · `slip_ask`**  
“Now find the slip” and the matching heading give away the answer to “Is my friend right?” before the seven-second pause. Replace both openings with «Ստուգենք պնդումը»։ Keep \(h(x,x)=?\) with \(x\ne0\) visible through the pause and reveal the verdict with the calculation.

**F10 · major · `largest_ask`**  
The seven-second stop follows a new three-part scalar-product identity, a new angle sketch, and a five-row table. The prompt leaves it unclear whether an exact value or a decimal is expected. During the pause, isolate \(\lVert(2,4)\rVert\cos\varphi\) and ask for the exact maximum. Reveal \(\sqrt{20}\) with the equality case. An audio-timed read-through with a first-semester student would settle whether seven seconds is enough.

**F11 · major · `map`, `closing`**  
“A few steps later” accompanies a dot moving along the first fixed gradient, so the motion can be read as the beginning of the continuously updated route asked about at the end. Use two stationary sample points with their own arrows. The Armenian closing-card copy also omits the rule that determines the curve. Put «Յուրաքանչյուր կետում՝ գրադիենտի ուղղությամբ» on the last frame, and keep “straight” in the earlier claims about an arrow missing the summit.

**F12 · major · `task_ask`, `task_answer`**  
The brief requires the final task to ask **how steep**, but the student is only asked for a direction and whether it points straight to the summit. Put a blank \(\|\nabla f(P_1)\|=?\) beside the two questions and accept the exact value. In the reveal, cut the extra calculation of the slope toward the summit. Comparing \((4,4)\) with \((2,1)\) answers that part.

**F13 · minor · `map`**  
“Where the lines are denser, the gradient is longer” presents a local approximation as an exact rule for visible contours. Either cut the aside or qualify it for nearby contours with equal height increments, measuring their spacing in the normal direction.

**F14 · minor · `compute_answer`, `gradient`**  
The voice names «Մեկ, մեկ» before the vector appears, and «դրա երկարությունն» follows «ուղղությունը» while the picture highlights the slope arrow. Show \((1,1)\) as soon as it is spoken. Say «Գրադիենտի երկարությունն ամենամեծ թեքությունն է» and highlight the map vector at “length,” then the slope readout.

**F15 · minor · `gradient`, `level`, `slip_answer`**  
The checker’s 8:44 estimate leaves about 16 seconds of slack. Below roughly 687 characters per minute, the current timing exceeds nine minutes. The `level` camera move also gets 2,3 seconds in an estimated 2,4-second phrase window. Cut the swing to north and back in `gradient`, which repeats the later full turn. Cut the second microscope zoom in `slip_answer` after the shrinking step and fixed gap have made the argument. Keep the pauses and verify the camera cue against the recorded Armenian.
