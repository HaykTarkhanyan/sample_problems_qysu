# Codex review of the script (version 1), 2026-12-22

An independent review of `PLAN.md`, the narration and `check_numbers.py` as of commit `a4d553a`: 19 findings. The report
below is as written; its beat names, W numbers and views are those of version 1. Version 2 of `PLAN.md` applies all of them.
Its Armenian sentences were not taken over; version 2 says the same things in its own words.

| finding | in version 2 |
|---------|--------------|
| F1 rule for the view without proof | Proof in two steps in `any` (look along the plane of d1 and d2, n is perpendicular to the line of sight), resting on the new beat `general`; the two forbidden directions are shown before the camera moves; "without perspective" in the voice and on the takeaway card (W17) |
| F2 `shadow`: the segment turned while its shadow stayed | Segment and shadow do not move; the horizontal leg is drawn; ABOVE only from `gap` on |
| F3 the view of the question gave the answer away | New view phi 55, theta 63 instead of the proposed 67, 103: seen lengths 2,05; 2,14; 2,05 (there 1,33; 1,36; 1,33), lines 12 degrees apart, no option nearer than 25 degrees to a right angle, and no crossing of the lines in the picture; checked |
| F4 `skew`: why only the factor 2 | New beat `parallel`: the first coordinates force 2, the third ones refute it |
| F5 the general minimum was assumed | New beat `general`: the part in the plane of d1 and d2 is cancelled by sliding, the part along n never changes, so a shortest segment always exists; `formula` names both factors, then numerator and denominator |
| F6 `lift` did not say why it stops | New beat `stop`: the sum of the changes of x and y is zero only at z = -4; then t and r from the heights |
| F7 `triangle`: no real second step | Second triangle A, K, C with A fixed, seen face-on |
| F8 `system` jumped to the solution | After `stop`, three sentences; X, Y, the vector XY and both products on the screen |
| F9 task: direction and scaled normal without a reason | "One direction of view"; the third coordinates 1 and 2 lead to 2u - v; the vector product is five times the short vector m, and only its direction matters; the camera path of the question stays away from all solutions, checked |
| F10 45 degrees and 3/√2 without a reason | New beat `gap`: segment 1 is parallel to the y axis, on the shadows x and y grow equally; two equal legs, s² + s² = 3² |
| F11 `slide` went through the floor | Overshoot only to t = -14/5 (z = -4,6; length 2,24); the small graph is gone; "about" before both numbers |
| F12 parameters not assigned to the lines | t is said with A and the blue line, r with C and the orange one; the vector form first |
| F13 option 2 changed after it was labelled | Segment 2 stays; the other one is faint, without number and angle, and fades |
| F14 the determinant seemed to change from 6 to 0 | No numbers in `zero`; two generic lines, their directions fixed, the common plane first, then the point |
| F15 "one point became two"; the question came late | "Two different points, one behind the other"; the question about the shortest segment ends the hook; `promise` is gone |
| F16 cards | Shorter rows, formula on a line of its own; both prompts and both lines stay on the end card; W23 at its phrase |
| F17 credit | Mikaelian: exercise, part and page (W18). **Second book: author and title still missing, marked gap in W25** |
| F18 the rings are not in the clips | Rings after the clips: 9:36 of clips + 12 s = 9:48; checked, limit 10 min |
| F19 "their lengths are different" | "can be different" |

---

**F1 · critical · `any`, `takeaway` — The general viewing rule is asserted without proof.** The turntable shows one example. It never explains why both projected directions are parallel or why their separation equals the original distance. The takeaway also drops the orthographic condition. W14’s «հարթության ուղղությամբ» can be read as a direction toward the plane, and the exclusion appears after the turn starts.

**Fix.** Show the two direction arrows from a common origin. Show their plane edge-on, then light up the common perpendicular as a separate step. Put the two excluded sightlines in the inset before the turn. Keep «Ուղղահայաց պրոյեկցիա» visible on the takeaway.

- **English:** “Project at right angles onto the screen. Look along the plane of the two direction vectors, in a direction parallel to neither. The plane is edge-on, so the two direction vectors project onto the same line. The shortest segment is perpendicular to the viewing direction. Its projection keeps its length and is perpendicular to both projected lines.”
- **Armenian:** «Պատկերը ստանանք էկրանի վրա ուղղահայաց պրոյեկցիայով։ Նայենք երկու ուղղորդ վեկտորների հարթության մեջ ընկած մի ուղղությամբ, որը զուգահեռ չէ դրանցից ոչ մեկին։ Հարթությունը պրոյեկցվում է ուղղի վրա, և երկու ուղղորդ վեկտորների պրոյեկցիաներն այդ նույն ուղղի վրա են։ Ամենակարճ հատվածն ուղղահայաց է դիտման ուղղությանը։ Դրա պրոյեկցիան պահպանում է երկարությունը և ուղղահայաց է երկու պրոյեկցված ուղիղներին էլ»։

**F2 · critical · `shadow` — The proposed motion breaks the connection to the lines.** Step 2 says the segment levels out while its floor shadow stays fixed. Each line projects one-to-one onto its floor shadow. Fixing both projected endpoints therefore fixes both spatial endpoints. The voice also says «Նորից նայենք վերևից» about ten seconds before the planned rise.

**Fix.** Keep the original connector and its shadow fixed. Draw a right triangle with the connector as hypotenuse and a horizontal leg equal in length to the shadow. Switch to ABOVE when the voice calls for it.

- **English:** “From the side, look at a connector and its floor shadow. The shadow has the length of this horizontal leg, so it is at most as long as the connector. Now look from above. The shadow joins the two parallel projections.”
- **Armenian:** «Կողքից նայենք ուղիղները միացնող հատվածին ու հատակին դրա ստվերին։ Ստվերի երկարությունը հավասար է այս հորիզոնական էջի երկարությանը, ուստի ստվերը հատվածից երկար չէ։ Հիմա նայենք վերևից։ Ստվերը միացնում է երկու զուգահեռ պրոյեկցիաները»։

**F3 · critical · `ask` — EQUAL gives away option 3.** At \(\phi=80^\circ,\theta=-135^\circ\), the viewing direction has \(x=y\), so it lies in the direction plane used later to show the true gap. The projected lines are parallel. Option 3 makes a visible \(90^\circ\) angle with both, while options 1 and 2 make angles of about \(80.1^\circ\) and \(82.5^\circ\). `python -I -B linear_algebra/skew_lines/check_numbers.py` reported zero failures because its quiz check compares projected lengths alone.

**Fix.** Use the orthographic view \(\phi=67^\circ,\theta=103^\circ\). The projected lengths are approximately \(1.327,\ 1.356,\ 1.326\), the projected lines meet at an angle of \(11.85^\circ\), and option 3 makes angles of \(20.2^\circ\) and \(32.1^\circ\) with them. Show option 2’s true perpendicularity with its card label or a separate \(\perp\) badge. Check label separation in the built frame.

**F4 · critical · `skew` — The nonparallel argument skips the step that makes doubling decisive.** Both scripts test \(2d_1\) against \(d_2\) without explaining why 2 is the only possible multiplier. A student could carry away the rule that one failed multiplier disproves proportionality.

**Fix.** Highlight the first coordinates before the third coordinates.

- **English:** “The first coordinates, one and two, force the multiplier to be two. Twice the blue vector has third coordinate four. The orange vector has third coordinate six.”
- **Armenian:** «Առաջին կոորդինատները՝ մեկը և երկուսը, ցույց են տալիս, որ հնարավոր բազմապատկիչը միայն երկուսն է։ Կապույտ վեկտորի կրկնապատիկի երրորդ կոորդինատը չորս է, իսկ նարնջագույն վեկտորինը՝ վեց»։

**F5 · major · `formula` — The formula assumes the general minimum exists.** “The shortest segment itself has the direction of \(n\)” uses the necessary condition proved in `triangle`. The `lift` beat proves attainment for Mikaelian’s example only. The narration also says “the scalar product” without naming its two operands, while the projection picture starts about five seconds before the explanation about added multiples.

**Fix.** Teach the attainment step before `any`. Show \(w=w_{\parallel}+w_{\perp}\), with \(w_{\parallel}=a d_1+b d_2\). As \(t\) increases by \(a\) and \(r\) decreases by \(b\), cancel the in-plane arrows and keep the normal arrow fixed. Build the quotient as its operands are named.

- **English:** “Sliding the endpoints lets us cancel the part of the connector in the plane of the two direction vectors. The part along \(n\) stays fixed. Its length is the distance. Take the absolute value of the dot product of the connector with \(n\), and divide by the length of \(n\).”
- **Armenian:** «Սահեցնելով ծայրերը՝ կարող ենք զրոյացնել միացնող վեկտորի՝ երկու ուղղորդ վեկտորների հարթության մեջ ընկած բաղադրիչը։ Էնի ուղղությամբ բաղադրիչը չի փոխվում։ Դրա երկարությունն էլ ուղիղների հեռավորությունն է։ Միացնող վեկտորի և էնի սկալյար արտադրյալի մոդուլը բաժանենք էնի երկարության վրա»։

For the numerical reading, “six divided by two root two” leaves the end of the denominator unclear by ear. Use “The numerator is six, and the denominator is twice the square root of two” / «Համարիչը վեց է, իսկ հայտարարը՝ երկուսի քառակուսի արմատի կրկնապատիկը»։

**F6 · major · `lift` — The animation finds \(z=-4\), but the script leaves the student to trust where it stops.** “At the height minus four it is perpendicular” also leaves «այն» pointing to either the segment or its shadow. The two checks are the proof that the lower bound is attained.

**Fix.** Keep the lowering motion. At equal endpoint coordinate \(z\), show \(\Delta x=(5-z)/6\) and \(\Delta y=\Delta x-3\), measured from blue to orange. The top-view direction is \((1,1)\), so the perpendicularity check is \(\Delta x+\Delta y=-(z+4)/3=0\). Stop there. Use the two height equations to show \(t=-5/2\) and \(r=0\) before labeling \(M\) and \(C\).

- **English:** “The shadow is perpendicular when the changes in \(x\) and \(y\) add to zero. That happens at \(z=-4\). The two endpoints have the same \(z\)-coordinate, so the connector and its perpendicular shadow have the same length.”
- **Armenian:** «Ստվերն ուղղահայաց է զուգահեռներին, երբ իքսի և իգրեկի փոփոխությունների գումարը զրո է։ Դա տեղի է ունենում, երբ զետը մինուս չորս է։ Երկու ծայրերի զետ կոորդինատները հավասար են, ուստի հատվածն ու նրա ուղղահայաց ստվերը նույն երկարությունն ունեն»։

**F7 · major · `triangle` — Reusing \(MC\) cannot illustrate the second shortening.** Once \(C\) is fixed and \(A\) slides to \(M\), \(C\) is already the foot from \(M\) to the orange line. Repeating the drop on that connector gives a degenerate triangle.

**Fix.** Return to \(CA\), fix \(A\), and slide \(C\) along the orange line to \(K=(20/11,9/11,16/11)\), the foot from option 2. Show triangle \(ACK\) face-on as its own step.

- **English:** “Now fix \(A\). On the orange line, slide the other endpoint to the foot of the perpendicular from \(A\). The same right-triangle argument makes the connector shorter.”
- **Armenian:** «Հիմա անշարժ պահենք ա կետը։ Մյուս ծայրը նարնջագույն ուղղով սահեցնենք մինչև ա կետից իջեցված ուղղահայացի հիմքը։ Նույն ձևով տեսնում ենք, որ հատվածը կարճանում է»։

**F8 · major · `system` — The textbook method jumps from unnamed points to a solved system.** \(X\) and \(Y\) appear for the first time inside two dot products. “Solving them” follows about 3.4 seconds after “two equations,” leaving no time to connect the geometry to the coordinates. Mikaelian shows the displacement on p. 435 and the dot products on p. 436.

**Fix.** Place this beat after `lift` as a second way to find the same segment. Label \(X\) on blue and \(Y\) on orange. Show \(\overrightarrow{XY}=(2r-t-1,\,2r-t-4,\,6r-2t-5)\), then one dot product at a time. Divide the second equation by 4 and show three times that equation minus twice the first, giving \(r=0\). Substitute to get \(t=-5/2\).

- **English:** “Let \(X\) be on the blue line and \(Y\) on the orange line. Subtract the coordinates of \(X\) from those of \(Y\). The two dot products of this vector with the direction vectors must be zero. Eliminate \(t\) to get \(r=0\). The first equation then gives \(t=-5/2\).”
- **Armenian:** «Կապույտ ուղղի կետը նշանակենք իքս, իսկ նարնջագույնինը՝ իգրեկ։ Իգրեկի կոորդինատներից հանենք իքսի կոորդինատները։ Ստացված վեկտորի սկալյար արտադրյալը ուղղորդ վեկտորներից յուրաքանչյուրի հետ պետք է զրո լինի։ Բացառելով տեն՝ ստանում ենք, որ էռը զրո է։ Առաջին հավասարումից էլ ստանում ենք, որ տեն մինուս երկուսուկես է»։

**F9 · major · `task_ask`, `task_answer` — The viewing direction and the scaled normal both arrive without a reason.** The task asks for “which direction,” although many work. Avoiding \((2,-3,0)\) during the prompt still permits the camera to reveal the gap along another direction in the same plane. The solution then displays \(n=(-3,-2,6)\) after defining \(n\) as the cross product. For problem 91 the cross product is \(5(-3,-2,6)\).

**Fix.** Ask for “one viewing direction” / «դիտման մի ուղղություն». During the question keep the sightline \(e\) in a region where \(e\cdot(-3,-2,6)\ne0\). In the answer highlight the \(z\)-entries 1 and 2, then show \(u\times v=5m\) and use \(m=(-3,-2,6)\) consistently in the quotient.

- **English:** “Let’s choose a horizontal viewing direction. Doubling the first vector and subtracting the second cancels the \(z\)-coordinate. For the distance, the cross product is five times the vector minus three, minus two, six. We can use that shorter normal because scaling affects the numerator and denominator by the same factor.”
- **Armenian:** «Ընտրենք դիտման հորիզոնական ուղղություն։ Առաջին վեկտորի կրկնապատիկից հանելով երկրորդը՝ ստանում ենք զրո զետ կոորդինատ։ Հեռավորությունը հաշվելու համար վերցնենք վեկտորական արտադրյալը։ Այն մինուս երեք, մինուս երկու, վեց վեկտորի հնգապատիկն է։ Կարող ենք օգտագործել այդ ավելի կարճ վեկտորը, քանի որ համարիչն ու հայտարարը փոխվում են նույն գործակցով»։

**F10 · major · `shadow` — The \(45^\circ\) and \(3/\sqrt2\) appear as facts to accept.** Students see that the first segment is length 3, but the script gives no reason for the angle or the division by \(\sqrt2\).

**Fix.** Highlight the first segment’s \(y\)-direction and a unit run and rise on either shadow line. Then draw the perpendicular leg, followed by the second leg and the two equal-leg marks.

- **English:** “The first connector points along \(y\). The parallel projections have direction one, one, so the angle is forty-five degrees. The two legs are equal, and the hypotenuse is three. Each leg is three divided by the square root of two.”
- **Armenian:** «Առաջին հատվածն ունի իգրեկի առանցքի ուղղությունը։ Զուգահեռ պրոյեկցիաների ուղղորդ վեկտորի կոորդինատները մեկ ու մեկ են, ուստի անկյունը քառասունհինգ աստիճան է։ Երկու էջերը հավասար են, իսկ ներքնաձիգը երեք է։ Յուրաքանչյուր էջի երկարությունը գտնելու համար երեքը բաժանենք երկուսի քառակուսի արմատին»։

**F11 · major · `slide` — The overshoot takes the endpoint through the floor.** At the planned \(t=-4\), the moving point is \((-3,-1,-7)\). The test shot’s floor is \(z=-4.7\). The beat also calls \(2.12\) the minimum without repeating the approximation, and introduces a graph whose axes the voice never names.

**Fix.** If the build keeps that floor, overshoot to \(t=-14/5\), where \(z=-4.6\) and the length has risen to about \(2.24\). Remove the mini graph and let the segment and its readout carry the comparison. Say “down to about two point one two” / «փոքրանում է մինչև մոտ երկու ամբողջ տասներկու հարյուրերորդ»։

**F12 · major · `data` — The voice names the parameters without assigning them to the lines.** At «Պարամետրերը նշանակենք», two full coordinate triples appear together. The next beat immediately substitutes \(t=2\) and \(r=3/2\).

**Fix.** Reveal the blue row first, then the orange row. Initially show the formulas in vector form with the point and direction highlighted, then expand the coordinates.

- **English:** “On the blue line, start at \(A\) and add \(t\) times the blue direction vector. On the orange line, start at \(C\) and add \(r\) times the orange direction vector.”
- **Armenian:** «Կապույտ ուղղի վրա ա կետին գումարում ենք կապույտ ուղղորդ վեկտորի տե պատիկը։ Նարնջագույն ուղղի վրա ցե կետին գումարում ենք նարնջագույն ուղղորդ վեկտորի էռ պատիկը»։

**F13 · major · `answer` — Option 2 changes shape after its length and right angle have been labeled.** Step 4 moves the blue endpoint away from \(A\). The resulting segment is no longer \(AK\), and its label \(2{,}37\) and right-angle marker describe the original segment.

**Fix.** Keep the numbered \(AK\), its length and its marker fixed. At «նաև այլ կետից», draw a faint, unnumbered connector from a nearby blue point to \(K\), with no length label or right-angle marker. Fade the extra connector before introducing the three true-length bars.

**F14 · major · `zero` — The picture can make the original determinant change from 6 to 0.** The plan places the numerical determinant beside the generic criterion, then moves the planes together while the voice is still stating the hypothesis. The example’s coordinates and determinant are fixed. The beat also skips why coincidence of the planes gives intersection.

**Fix.** Retire the numerical panel. Introduce a generic configuration with unlabeled points, keep its two nonparallel directions fixed, and translate one line and its plane together. Show the shared plane first and mark the intersection at «հատվում են». Put the two direction rows under \((x_2-x_1,y_2-y_1,z_2-z_1)\) and show the entire determinant equal to zero.

- **English:** “For two nonparallel lines, a zero determinant puts both lines in the same plane. They therefore intersect.”
- **Armenian:** «Եթե ուղիղները զուգահեռ չեն, ապա զրո որոշիչի դեպքում դրանք նույն հարթության մեջ են և հատվում են»։

**F15 · major · `hook`, `promise`, `ask` — The opening describes one point becoming two and postpones the distance question.** “The one point has split into two” and option 1’s «դիմացից մեկ կետ էր» describe a change to the geometry. The Armenian hook already takes about 29 seconds before `promise` asks what the video will find.

**Fix.** Put the shortest-distance question in the hook. Replace the split sentence and the option 1 label. Fold the skew-lines name and title into the end of the hook and cut the separate “Stay to the end” beat. If reusing the test-shot timing, stop before `MEET = 23.6 s`, when it begins drawing the winning segment.

- **English:** “What is the shortest segment that joins these two lines?” Then, on the turn, “The two points lined up from the front. Now we can see them separately.”
- **Armenian:** «Ո՞րն է այս երկու ուղիղները միացնող ամենակարճ հատվածը»։ Then «Դիմացից երկու կետերը համընկնում էին պատկերում։ Հիմա դրանք առանձին են երևում»։
- **Option 1:** «Ծայրերը դիմացից մեկ կետ էին թվում»։

**F16 · major · `takeaway`, `question` — The final cards omit information the viewer needs after the voice ends.** Takeaway row 1 says the apparent crossing «դեռ ընդհանուր կետ չէ», where the voice says the picture alone cannot decide. Row 3 is 79 characters before its formula and live inset, beyond the house guide’s roughly 60-character caption budget even without the inset. At the end, `question` specifies formulas and a comment prompt, but no persistent text for the two things the viewer is being asked to find. W17 also appears before its voice cue.

**Fix.** Use «Երևացող հատումը դեռ չի ապացուցում, որ ուղիղները հատվում են» for row 1. Under the orthographic heading from F1, shorten row 3 to «Զուգահեռ պրոյեկցիաների հեռավորությունը՝ \(d\)» and place the formula on a separate line. On the final card keep both formulas and these two prompts visible: «Գտեք ուղիղների հեռավորությունը» and «Գտեք դիտման մի ուղղություն, որով երևում է այդ հեռավորությունը»։ Bring in W17 at «պատասխանը գրեք մեկնաբանություններում».

**F17 · minor · `data`, `question` — The credit is a placeholder.** The plan gives the source in its introduction, but specifies only “the credit” on the card. Mikaelian’s p. 37 distinguishes the distance exercise from its parametrization and general-form parts. The second source photo establishes p. 45 and problem numbers 87, 91 and 92. Its title page would settle the author and title.

**Fix.** Put «Վ. Միքայելյան, վարժություն E.2.13, մաս 2, էջ 37» beside the main example. For the second source use «Խնդիրներ 87, 91 և 92, էջ 45» with the book’s Armenian bibliographic credit once verified.

**F18 · minor · `ask`, `task_ask` — The duration estimate counts the two rings as if they fit inside the spoken clips.** At 700 characters per minute, 6,199 characters give about 8:51 of clip time. Two separate six-second rings bring the estimate to about **9:03**, before any extra visual holds. `until_phrase()` waits within a clip and cannot insert silence into it.

**Fix.** End each pause-prompt clip, run `finish_beat()`, and then run the six-second ring with the choices or task still visible. Budget 9:03 before extra holds for the current text. The recorded clip lengths will settle the final time.

**F19 · minor · `distance` — “Their lengths are different” can imply pairwise distinct lengths.** With \(C\) fixed, \(t=-1\) and \(t=-4\) give distinct connectors of the same length, \(\sqrt{18}\).

**Fix.** “There are infinitely many such connectors, and their lengths can vary.” / «Այդպիսի հատվածներն անվերջ շատ են, և դրանք կարող են տարբեր երկարություններ ունենալ»։