# Codex review of the elimination script, version 1, 2026-12-22

`gpt-6.2-sol`, effort xhigh, read-only, on version 1 of `PLAN.md` and the narration (commit `7373bbb`). The coordinating
session checked the findings and decided what to apply; version 2 of the script holds the result. The Armenian sentences in the
report are Codex's and were not used; the ones in the narration are our own. The report below is as written, only one absolute
path was made relative.

## What was done with each finding

| finding | beats | done in version 2 |
|---------|-------|-------------------|
| F1 | `hook`, `planes` | applied: "each of these equations", "the first and the third plane meet in a line". Declined for the takeaway and its card (every condition spoken would be unlistenable; "if they are parallel there is no turn" is already there) |
| F2 | `slip_ask`, `slip_why` | applied: the question is whether the solutions are still exactly the same; (2, 3) stays lit, (0, 3) is marked as an extra solution; the rule is that the row whose multiple is added stays unchanged in that step |
| F3 | `planes` | applied: the hinge is the line of planes 1 and 3; "in this system the second plane cuts that line at one point"; plane 2 appears with its row at its name |
| F4 | `zero` | first half applied: "if we look at this equation alone"; sample points are hollow squares, the glowing dot is only the solution. Second half declined (long rule for the card), 0 = 1 and 0 = 0 have their own line there |
| F5 | `stays` | applied: y = z, call it a, x = 1 - a from the first equation, before the point runs along the line |
| F6 | `turn_ask`, `why_same` | applied: left side to left side, right side to right side; any point of the new system; the one reverse turn starts at "subtract" |
| F7 | `hook` | applied: "watch the common point ... it always stays in the same place" over the four turns, about 9,6 s at the planning rate for 8,8 s of turning; no second label on the point |
| F8 | `turn_answer`, `zero` | applied: c only to 0,3, a parallel shift would leave the point, the coefficient c - 1; the question now says "when c starts to grow from zero" to match |
| F9 | `task_answer` | applied: "this new second equation" is added to the first; each result appears at its words. The spoken check became a silent one on screen |
| F10 | `parallel` | applied: both multipliers are named, one operation at a time, equal left sides before 1 and 0 |
| F11 | `run_away`, `stays` | applied, also as notes for the build: c at most 0,99 and never rounded up, then a click to 1; the row writes its 0; one patch with two name tags |
| F12 | `turn1` to `turn4` | applied: coefficients named, turns start at the subtraction (or addition) and end at the disappearance, ghost replay cut, the reason for the same hinge kept |
| F13 | `read_off` | applied: both replays cut, one way back shown beside the last row |
| F14 | `scale_swap` | applied: "a number other than zero" first, zero as its own sentence; `20y = 60` cut; colour goes with the equation, R1 and R2 stay with the places |
| F15 | `two_lines`, `task_ask`, `closing` | applied: every line, plane, guide and the origin appear at their own words |
| F16 | length, credit | applied: 10:53 with the thinking time at 700 characters a minute, no "at most"; the Armenian title of the book is our translation and waits for V. Mikaelian |
| F17 | `check_numbers.py` | applied: the claim in `PLAN.md` is narrower, formulas are looked up per beat, sums are computed, the `task_ask` label is fixed; new: enough words over the big moves, total length under 11 min |

## The report

1. **F1 · critical · `hook`, `planes`, `takeaway`**  
   “Each equation is a plane” and “Two planes meet in a line” sound like general rules. The video itself later shows parallel planes, coincident planes, and rows that describe no plane. The takeaway also leaves “the line turns” and “the plane [turns]” unqualified. Mikaelian distinguishes these cases on pp. 52–53.
   
   **Fix.** In `hook`, say “Each of these three equations describes a plane.” / «Այս երեք հավասարումներից յուրաքանչյուրը հարթություն է նկարագրում»։ In `planes`, say “The first and third planes meet in a line.” / «Առաջին և երրորդ հարթությունները հատվում են ուղղով»։ In the takeaway, qualify the rule in both the voice and the card. “When two lines meet at one point, the turn is about that point. When two planes meet along a line, the turn is about that line. Distinct parallel ones can slide. Coincident ones stay in place as long as the new equation still describes a line or plane.” / «Երբ երկու ուղիղ հատվում են մեկ կետում, պտույտն այդ կետի շուրջն է։ Երբ երկու հարթություն հատվում են ուղղով, պտույտն այդ ուղղի շուրջն է։ Զուգահեռ և չհամընկնող ուղիղները կամ հարթությունները կարող են սահել։ Համընկնողները մնում են տեղում, քանի դեռ նոր հավասարումը ուղիղ կամ հարթություն է նկարագրում»։

2. **F2 · critical · `slip_ask`, `slip_why`**  
   “The answer is gone” suggests that \((2,3)\) stops being a solution. It still satisfies both copies of \(2y=6\). The step adds solutions. “The slip is that we changed both equations at the same time” also gives the wrong criterion. For example, the simultaneous outputs \(A=R_1+2R_2\), \(B=R_1+R_2\) allow recovery by \(R_2=A-B\), \(R_1=2B-A\). The script notes this distinction below the table, but the spoken explanation omits it.
   
   **Fix.** In the question, say “Have we kept exactly the same solutions? Where is the slip?” / «Արդյո՞ք պահպանվել են ճիշտ նույն լուծումները։ Որտե՞ղ է սխալը»։ In the reveal, say “The old point still works, but now every point on this line works. Both new rows give us the same sum, so we cannot recover the two old rows from them. To do these additions as elementary steps, keep the source row unchanged at each step.” / «Հին կետը դեռ լուծում է, բայց հիմա այս ուղղի բոլոր կետերն էլ լուծումներ են։ Երկու նոր տողերում էլ նույն գումարն է, ուստի դրանցից հին երկու տողերը չենք կարող վերականգնել։ Այս գումարումները տարրական քայլերով անելիս ամեն քայլում անփոփոխ ենք թողնում այն տողը, որի բազմապատիկը գումարում ենք»։ Keep \((2,3)\) lit while the solution line lights up. Then mark \((0,3)\) as an added solution.

3. **F3 · critical · `planes`**  
   “The line belongs to only two planes” and «ուղիղն ընդհանուր է միայն երկու հարթության համար» imply that three planes cannot share a line. Mikaelian gives exactly that configuration on p. 52, Case 3. The shot also introduces plane 2 at “only two planes” and calls it “the third plane” without identifying its row.
   
   **Fix.** Say “Planes one and three give us the hinge. In this system, plane two cuts that line at one point. That point is on all three planes.” / «Առաջին և երրորդ հարթությունների ընդհանուր ուղիղը պտտման առանցքն է։ Այս համակարգում երկրորդ հարթությունն այդ ուղիղը հատում է մեկ կետում։ Այդ կետը երեք հարթությունների վրա էլ գտնվում է»։ Bring in the orange plane with \(R_2\) at «երկրորդ հարթությունն» and light the point at «մեկ կետում»։

4. **F4 · critical · `zero`, `takeaway`**  
   “There is no \(x\) here, so \(x\) can be any number” can be heard as a claim about the system, whose only solution has \(x=2\). The standalone “a letter disappeared” rule also covers \(0=1\) and \(0=0\) as written, although neither gives a line or plane.
   
   **Fix.** In `zero`, say “In the second equation alone, \(x\) can be any number while \(y\) stays three.” / «Միայն երկրորդ հավասարումը դիտելիս իքսը կարող է լինել ցանկացած թիվ, իսկ իգրեկը մնում է երեք»։ Give the sliding sample point a different marker from the system solution. On both cards and in the voice use “If the equation still describes a line or plane, it extends in the direction of the missing variable’s axis.” / «Եթե հավասարումը դեռ ուղիղ կամ հարթություն է նկարագրում, այդ ուղիղը կամ հարթությունը տարածվում է բացակայող տառի առանցքի ուղղությամբ»։

5. **F5 · major · `stays`**  
   The voice jumps from “they meet in a line” to \((1-a,a,a)\). A moving dot and two sample coordinates do not explain where the formula comes from or why it covers **every** solution. Mikaelian works through the substitution on p. 55 and explicitly raises completeness on p. 56.
   
   **Fix.** Say “The second equation gives \(y=z\). Call their common value \(a\). In the first equation this gives \(x-a+2a=1\), so \(x=1-a\). Every solution has this form, and every real choice of \(a\) satisfies both equations.” / «Երկրորդ հավասարումից ստանում ենք, որ իգրեկը հավասար է զետին։ Նրանց ընդհանուր արժեքը նշանակենք ա-ով։ Առաջին հավասարման մեջ ստանում ենք՝ իքս հանած ա գումարած երկու ա հավասար է մեկի, ուստի իքսը մեկ հանած ա է։ Յուրաքանչյուր լուծում այս տեսքն ունի, և ա-ի ցանկացած իրական արժեքի դեպքում երկու հավասարումներն էլ բավարարվում են»։ Build the equations beside the line before starting the coordinate sweep.

6. **F6 · major · `turn_ask`, `turn_answer`, `why_same`**  
   The central proof goes from two true numerical equalities to “every solution” in both directions. A beginner has to infer what it means to add *equations* and why undoing the row keeps a new solution valid. The reverse picture starts turning at “can be undone,” before the voice names the unchanged row or the subtraction.
   
   **Fix.** When introducing the addition, say “We add the left sides together and the right sides together.” / «Ձախ մասերը գումարում ենք իրար, աջ մասերը՝ իրար»։ Show \((-x+y)+c(x+y)=1+5c\) before collecting coefficients. In `why_same`, say “Take any point that satisfies the new system. It satisfies the unchanged first equation. Subtract the same multiple of that true equality from the new second equation, and the old second equation is true at that point too.” / «Վերցնենք նոր համակարգին բավարարող ցանկացած կետ։ Այն բավարարում է անփոփոխ առաջին հավասարմանը։ Նոր երկրորդ հավասարումից հանենք այդ ճիշտ հավասարության նույն բազմապատիկը։ Այդ կետում ճիշտ է նաև հին երկրորդ հավասարումը»։ At “subtract,” show \(R_{2,\mathrm{new}}-cR_1=R_{2,\mathrm{old}}\) and run the single reverse turn.

7. **F7 · major · `hook`**  
   Four turns at about 2 seconds each require about 8 seconds. The Armenian text allows about **5.5 seconds** from «Հերթով պտտենք դրանք» to «իքսը երեք է» at the plan’s 700 characters per minute. As scheduled, either the turns overrun the answer or the display races through them. The coordinate labels then appear again on the same point.
   
   **Fix.** Put the fixed-point observation over the turns, before the answer. “Let us turn them one by one. Watch the common point. Throughout all four turns it stays in place. Now we can read the answer. \(x\) is three, \(y\) is minus one, \(z\) is two.” / «Հերթով պտտենք հարթությունները։ Հետևեք ընդհանուր կետին։ Բոլոր չորս պտույտների ընթացքում այն մնում է տեղում։ Հիմա կարդանք պատասխանը։ Իքսը երեք է, իգրեկը՝ մինուս մեկ, զետը՝ երկու»։ Pulse the point at «Հետևեք ընդհանուր կետին» and reveal each coordinate as spoken. The gap is estimated from text position. The voiced clip would settle the final timing.

8. **F8 · major · `turn_answer`, `zero`**  
   Showing \(c=1\) in `turn_answer` exposes the horizontal endpoint before the student learns how to choose \(c\). The answer beat crosses out option a without explaining why a parallel shift fails, while `zero` jumps from “we choose \(c\)” straight to \(c=1\).
   
   **Fix.** In `turn_answer`, sweep only as far as \(c=0.3\), keeping the common point on the line. Say “A parallel shift would move the line off that point. Here the line changes direction and still passes through it.” / «Զուգահեռ տեղաշարժի դեպքում ուղիղն այլևս չէր անցնի այդ կետով։ Այստեղ ուղիղը փոխում է ուղղությունը և շարունակում է անցնել այդ կետով»։ In `zero`, say “The coefficient of \(x\) is \(c\) minus one. To make it zero, choose \(c=1\).” / «Իքսի գործակիցը ցե հանած մեկ է։ Որպեսզի այն զրո դառնա, ցեն ընտրում ենք մեկ»։ Highlight \(c-1\), show \(c-1=0\), and first reach the horizontal endpoint there.

9. **F9 · major · `task_answer`**  
   “We add this to the first one” and «Սա գումարում ենք առաջինին» can refer to the number two or to the equation \(y=2\). The picture skips the addition and starts turning line 1 at “\(x\) is three.” It also first shows \(3y=6\) at “\(y\) is two,” after \(3y=6\) has been spoken.
   
   **Fix.** Show \(3y=6\) at «Մնում է երեք իգրեկ» and \(y=2\) at «իգրեկը երկու է»։ Then say “Add the new second equation, \(y=2\), to the first. The \(y\) terms cancel, and on the right we get one plus two. So \(x=3\).” / «Առաջին հավասարմանը գումարում ենք նոր երկրորդ հավասարումը՝ իգրեկը հավասար է երկուսի։ Իգրեկով անդամները կրճատվում են, իսկ աջ մասում ստանում ենք մեկ գումարած երկու։ Ուրեմն իքսը երեք է»։ Show \(R_1+R_2\) at the addition and land on \(x=3\) at the result.

10. **F10 · major · `parallel`**  
    Two separate row operations in two boxes are packed into about **4.5 seconds** between «հեռացնում ենք իքսը» and «մնում է մեկ» at the planning rate. The voice never names the two multipliers. It draws attention to the different constants before explaining that the new left sides are identical, which is exactly what the comparison depends on.
    
    **Fix.** Start with both starting systems visible, and frame 4 and 3 when each is spoken. Give the two moves their own clauses. “In each system, subtract twice the first equation from the second, then three times the first from the third. Both resulting left sides are \(3y-3z\).” / «Յուրաքանչյուր համակարգում երկրորդից հանում ենք առաջինի կրկնապատիկը, ապա երրորդից՝ առաջինի եռապատիկը։ Ստացված երկու հավասարումների ձախ մասերում էլ երեք իգրեկ հանած երեք զետ է»։ Show one operation at a time in both boxes, then highlight the matching left sides before comparing 1 and 0.

11. **F11 · major · `run_away`, `stays`**  
    Reusing the hero’s `FadingRow` here would give a blank left side when every variable term disappears. Its two-decimal operation readout can also round a value below \(1\) to `1,00` while a plane still exists. These are risks in reuse, since these beats have no scene yet. [Hero row and operation display](../../../animations/scenes/elimination_hero.py) (line 153)
    
    **Fix.** Keep the displayed sweep at \(c\leq0.99\), then snap to exact \(c=1\) on the spoken cue. Render an explicit left-hand `0` from the row data. On the left, keep the plane outside the box before the snap, then show `0 = 1`. On the right, use one plane patch with both row tags, then remove the \(R_3\) tag on `0 = 0` and leave \(R_2\) visible.

12. **F12 · major · `turn1`, `turn2`, `turn3`, `turn4`**  
    The worked 3D sequence gives the operations but largely skips how to choose them. In `turn1`, opposite signs alone do not imply cancellation. In `turn2` and `turn3`, the cues for the disappearing terms start the turns, even though the voice has already described the turns. In `turn4`, keep the same-hinge explanation and supply the missing role of the first plane, which stayed fixed during turn 3.
    
    **Fix.** Before `turn1`, say “In the first row the coefficients of \(y\) and \(z\) are both one. In the third they are both minus one.” / «Առաջին տողում իգրեկի և զետի գործակիցները մեկ են, իսկ երրորդում երկուսն էլ մինուս մեկ են»։ In `turn2` and `turn3`, show \(2-2\cdot1=0\) and \(1-1=0\) under the named terms. Start each turn at the subtraction cue and finish it at the disappearance cue. For `turn4`, say “The first plane stayed fixed, and the second still contains their common line. That is the hinge again.” / «Առաջին հարթությունը մնաց տեղում, իսկ երկրորդը դեռ պարունակում է դրանց ընդհանուր ուղիղը։ Հիմա էլ պտույտը նույն ուղղի շուրջն է»։ Hold the lit hinge through the transition and cut the ghost replay.

13. **F13 · major · `read_off`**  
    The reverse replay alone takes 3 seconds. The Armenian cue «յուրաքանչյուր քայլը կարելի է հետ անել» comes only about **3.3 seconds** before «Հին և նոր համակարգերին» at the planning rate. The forward replay has almost no scheduled time. Four fast turns in each direction also move attention away from the three substitution checks.
    
    **Fix.** Cut both replays. Keep the final intersection and checks visible. At “every step can be undone,” show one inverse beside the last row, \(R_1\leftarrow R_1+R_2\), and keep the equivalence sentence on its own cue. The audio can stay as written.

14. **F14 · major · `scale_swap`**  
    In “except zero: then zero equals zero would be left” and «բացի զրոյից. այդ դեպքում կմնար…», “then” and «այդ դեպքում» can attach to the allowed operation. The fade also needs to show that **the row’s line constraint** disappears. Separately, the plan assigns colors and slots to row numbers, then asks the colored rows to trade places while their lines stay fixed.
    
    **Fix.** Say “Multiplying both sides by a nonzero number keeps the same line. We can divide by that number to undo it. If we multiply by zero, we get zero equals zero, which every point satisfies.” / «Հավասարման երկու կողմերը զրոյից տարբեր թվով բազմապատկելիս ուղիղը մնում է նույնը։ Քայլը հետ անելու համար կարող ենք բաժանել այդ թվով։ Իսկ զրոյով բազմապատկելիս ստանում ենք զրո հավասար է զրոյի, որին բավարարում է ցանկացած կետ»։ Cut the unspoken `20y = 60` excursion. During the swap, keep color attached to each equation and its line, and keep \(R_1\) and \(R_2\) labels attached to the slots.

15. **F15 · major · `two_lines`, `task_ask`, `closing`**  
    In `two_lines`, the orange line appears before “That is a line too,” and both coordinate guides and both checks appear at “\(x\) is two.” `task_ask` puts both equations and lines up at “your turn.” `closing` puts both planes and the origin up with the opening card, before the narration identifies them.
    
    **Fix.** In `two_lines`, draw the orange line at «Սա էլ է ուղիղ», stage the guides at «իքսը երկու է» and «իգրեկը՝ երեք», and complete the checks once both values are present. In `task_ask` and `closing`, open with the axes or box, then introduce each row and its object with its first spoken equation. In `closing`, first mark \(O=(0,0,0)\) at «սկզբնակետով» and hold the unanswered question.

16. **F16 · minor · `PLAN.md` length, `closing` credit**  
    “At most 11” excludes some planned time. At 700 characters per minute, 7,516 characters plus the three specified thinking pauses already total **11:01**, before any additional holds. The closing credit also leaves the title in English under an all-Armenian requirement.
    
    **Fix.** Replace the bound with “10:26–11:01 at 741–700 characters per minute, including the 17 seconds of thinking time. Additional holds depend on the timed cut.” Use «Օրինակները՝ Վ. Միքայելյանի «Գծային հանրահաշիվ՝ տեսություն և ալգորիթմներ» գրքից» as the Armenian credit, subject to Mikaelian’s preferred Armenian title.

17. **F17 · minor · `PLAN.md` verification claim, `check_numbers.py`**  
    “Every number here and in the voice is checked” overstates the test. The checker looks up formula strings in a shared list and checks for ordered anchor substrings. It does not validate spoken numerals in context or prove a formula belongs to the beat where it appears. Its `task_ask` output even lists `−1, −2, 1` as options although that beat presents no options. The normal entry point also opens a log for writing.
    
    **Fix.** Use “The checker verifies the specified arithmetic, looks up formulas in the plan, and checks beat and anchor order.” Change the `task_ask` test label to “The \(x\) coefficient vanishes only at \(c=-2\).” I ran the existing check functions with `python -I -B` and console logging only. They reported **121 checks, 0 failures**. No files were written.