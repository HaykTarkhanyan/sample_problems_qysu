# Codex review of the script, version 1 (gpt-6.1-sol, high effort, 2026-12-30)

What was done with each finding (version 2 of the script):

| # | done |
|---|------|
| 1 | Taken: the condition is said in `rules`, before the count, "inside the circle"; not the extra sentence that defines "line" |
| 2 | Taken in a visual form: new beat `meaning`, 15 = 5 + 10 with and without one chosen point, on the circle itself |
| 3 | Taken: "the pieces stay in place" |
| 4 | Taken, shorter: new beat `line_2` (parts of the line, every crossing counted once) |
| 5 | Taken, shorter: four different ends; different fours give different crossings |
| 6 | The scene already kept all 15 lines; now also written in the plan |
| 7 | Taken: ones at the edges; every number goes down twice, left and right |
| 8 | Taken in the plan (rows counted from 0); in the video every row carries its number of points, zeros are not mentioned |
| 9 | Taken: `check_numbers.py` reads the video's own points and both glides |
| 10 | Taken: "the sum of the first five numbers" |
| 11 | Taken: the first five were powers of two, the sixth was not |

---

1. **High — `PLAN.md`, problem statement; `circle_31.hy.json`, `rules`, `doubt`: the restriction on three lines is literally impossible and arrives too late.**  
   “No three lines through one point” also excludes the boundary points, where five lines meet in the six-point picture. The narration introduces the restriction only after viewers have counted. Their original problem therefore permits both 30 and 31.

   **Exact fix:** replace `rules` with:
   > «Վերցնենք շրջան։ Եզրին դնենք մի քանի տարբեր կետ և յուրաքանչյուր երկու կետ միացնենք ուղիղ հատվածով։ Այս հատվածներն այսուհետ կանվանենք գծեր։ Կետերն ընտրենք այնպես, որ շրջանի ներսում նույն կետով երեք գիծ չանցնի։ Գծերը շրջանը բաժանում են մասերի։ Քանի՞ մաս է ստացվում։»

   In PLAN, write “no three segments meet at one point **inside the circle**.” In `doubt`, replace the renewed agreement with:
   > «Մեր պայմանով այդպիսի դասավորությունները չենք դիտարկում։»

2. **High — `circle_31.hy.json` and `PLAN.md`, `formula` → `fold` → `secret`: the general Pascal argument is asserted, not proved.**  
   Nothing establishes that Pascal’s entries count selections. Then `fold` demonstrates one numerical identity, and `secret` jumps to “Սա ճիշտ է ցանկացած քանակի համար”. Testing the identity through 200 in `check_numbers.py` does not supply the missing explanation to viewers.

   **Exact fix:** add three successive screens before `secret`: the selection meaning of a row, the split according to whether one distinguished point is selected, and the resulting five adjacent entries. Use:
   > «Պասկալի եռանկյան տողերը կարելի է կարդալ նաև այսպես. քանի ձևով կարող ենք կետերից ընտրել զրո կետ, մեկ կետ, երկու կետ և այդպես շարունակ։ Առանձնացնենք կետերից մեկը։ Եթե այն ընտրում ենք, մնացածներից պետք է մեկով պակաս կետ ընտրենք։ Եթե չենք ընտրում, մնացածներից ընտրում ենք ամբողջ պահանջված քանակը։ Այս երկու դեպքերը միասին տալիս են վերևի երկու հարևան թվերի գումարը։»

   Then:
   > «Երկու կետ ընտրելու ձևերի քանակը վերևի տողում մեկ և երկու կետ ընտրելու ձևերի քանակների գումարն է։ Չորս կետի դեպքում նույն կերպ ստանում ենք երեք և չորս կետ ընտրելու ձևերի քանակների գումարը։ Սկզբի մեկի հետ միասին ստացվում է վերևի տողի առաջին հինգ թվերի գումարը։»

   Show the general identity alongside this explanation, rather than relying on the two examples \(15=5+10\).

3. **High — `circle_31.hy.json` and `PLAN.md`, `yours`: the closing question permits a different maximum.**  
   Straight cuts alone do not prohibit moving or stacking pieces between cuts. Under that interpretation, five cuts can produce 32 pieces. The checker assumes five lines through one stationary pizza, which is a narrower problem.

   **Exact fix:** replace the cutting instructions and question with:
   > «Կլոր պիցցան կտրում եք հինգ անգամ, ամեն անգամ՝ ուղիղ գծով, պարտադիր չէ՝ կենտրոնով։ Կտորները տեղից չեք շարժում և իրար վրա չեք դնում։ Ամենաշատը քանի՞ կտոր կստացվի։»

   Keep the illustrated pizza stationary and add the same restriction on screen. This clarifies the problem without revealing its answer.

4. **Medium — `circle_31.hy.json` and `PLAN.md`, `line`, `rule`: examples replace two necessary parts of the counting argument.**  
   Showing one and two crossings does not explain why an arbitrary new line contributes “one plus crossings”. The script also never says why summing these contributions counts each crossing once.

   **Exact fix:** after the two-crossing example, add:
   > «Նոր գծի վրա հատումները տարբեր կետերում են։ Դրանք գիծը բաժանում են հատվածների՝ հատումների քանակից մեկով ավելի։ Յուրաքանչյուր հատված իր անցած մասը բաժանում է երկուսի։ Նույն մասին երկրորդ անգամ չենք վերադառնում, քանի որ դրա համար պետք կլիներ արդեն գծված որևէ գիծ երկրորդ անգամ հատել։ Ամեն հատում հաշվում ենք միայն այն պահին, երբ գծում ենք հատվող երկու գծերից երկրորդը։»

   Animate the new line progressively, numbering its consecutive segments and the newly created pieces. End by retaining one blue contribution per line and one orange contribution per interior crossing.

5. **Medium — `circle_31.hy.json` and `PLAN.md`, `cross_answer`: the correspondence between crossings and four-point selections is incomplete.**  
   “Երկու գիծն ունի չորս ծայր” does not establish four **different** boundary points: two drawn lines can share an endpoint. More importantly, “each four gives one crossing” does not establish that different fours give different crossings. That is precisely where the no-three-lines assumption is needed.

   **Exact fix:** replace the explanation with:
   > «Չորս տարբեր կետ։ Շրջանի ներսում հատվող երկու գիծ ընդհանուր ծայր չունի։ Եվ հակառակը. եզրի ցանկացած չորս կետ կազմում է քառանկյուն, որի անկյունագծերը ներսում հատվում են մեկ կետում։ Տարբեր քառյակների հատման կետերն էլ տարբեր են. հակառակ դեպքում նույն ներքին կետով առնվազն երեք գիծ կանցներ, իսկ դա բացառել ենք։ Ուրեմն հատումներն այնքան են, քանի ձևով կարելի է վեց կետից ընտրել չորսը։»

   Show the quadrilateral perimeter faintly, its two diagonals prominently, and hold each example long enough to identify all four endpoints.

6. **Medium — `PLAN.md`, `lines` → `cross_ask`: the picture needed for the question is not specified.**  
   `rule` ends with four points. `lines` specifies six points and five lines from one point, but never explicitly restores all fifteen lines. Those five lines have no interior crossing to ring when `cross_ask` says “Նայեք այս հատմանը”.

   **Exact fix:** at the end of `lines`, explicitly draw all fifteen segments. Remove the endpoint-counting highlights, retain “15 գիծ”, and only then ring one existing interior crossing for `cross_ask`.

7. **Medium — `circle_31.hy.json` and `PLAN.md`, `pascal`: the description of Pascal’s triangle is false at its edges.**  
   “Այստեղ յուրաքանչյուր թիվ իրենից վերև գտնվող երկու թվերի գումարն է” includes the top and boundary ones, which do not have two displayed parents. Likewise, “Ամեն թիվ մասնակցում է ներքևի երկու գումարի” does not match the displayed edge construction unless outside zeros are introduced.

   **Exact fix:** replace those sentences with:
   > «Եռանկյան վերևում և ամեն տողի երկու եզրերում մեկ է։ Մնացած յուրաքանչյուր թիվ իրենից անմիջապես վերև գտնվող երկու թվերի գումարն է։ Հաջորդ տողը կազմելիս նախորդ տողի ամեն թիվ օգտագործվում է երկու անգամ՝ մեկ անգամ դեպի ձախ, մեկ անգամ դեպի աջ։ Եզրերի նոր մեկերն էլ ստանում ենք նախորդ եզրերի մեկերից։ Այդ պատճառով տողի գումարը կրկնապատկվում է։»

   Show both outgoing arrows from every entry, including the edges.

8. **Medium — `PLAN.md` and `circle_31.hy.json`, `fold`, `secret`, `seven`: row numbering is ambiguous, and short rows make “first five” undefined.**  
   PLAN initially uses mathematical row numbers 0–5, but later requests frames around “full rows 1 to 5”. Read consistently, that includes row 5, whose full sum is 32. For one to four points, the narrated instruction to sum the “first five numbers” also names entries that are absent.

   **Exact fix:** specify explicitly in PLAN:
   - Mathematical rows 0–4: frame every entry.
   - Mathematical row 5: frame only its first five entries.
   - Mathematical row 6: leave the final 6 and 1 outside the frame.

   Add before the framing:
   > «Զրոյական տողը համապատասխանում է մեկ կետի, առաջինը՝ երկու կետի, և այդպես շարունակ։ Եթե տողում հինգից պակաս թիվ կա, բացակայող թվերը համարում ենք զրո։»

   Keep the point count visible beside every row throughout these beats.

9. **Medium — `check_numbers.py`, `crossings()` and random-picture checks; `PLAN.md`, `small`, `ask`, `doubt`: the checker does not validate the promised picture.**  
   The script checks three random configurations per size, while PLAN prescribes an optimized six-point configuration and a moving path to a regular hexagon. Neither the actual coordinates nor that path are checked. Also, `crossings()` records intersecting **pairs**, not distinct intersection locations: a regular hexagon yields 15 pair records but only 13 distinct interior locations.

   **Exact fix:** specify the actual point coordinates and transition path in PLAN; check those configurations and the retained one-to-five-point subsets. Separately count distinct intersection locations and intersecting pairs. Assert that they agree in every ordinary configuration; at the regular hexagon, explicitly check 15 pairs, 13 locations and 30 regions. The existing random checks cannot substitute for these picture-specific checks.

10. **Low — `circle_31.hy.json`, `fold`: the concluding sentence identifies a sum with a list.**  
    “Մեր գումարը վերևի տողի առաջին հինգ թիվն է” literally says that the sum is five numbers. It also asks a listener to infer all four addition signs.

    **Exact fix:**
    > «Ուրեմն մեր գումարը վերևի տողի առաջին հինգ թվերի գումարն է՝ մեկ գումարած հինգ, գումարած տասը, գումարած տասը, գումարած հինգ։»

    Reveal the addition signs with the spoken additions.

11. **Low — `circle_31.hy.json`, `lesson`: the number of observed repetitions is misstated.**  
    Five initial values supply four successful doublings. “Հինգ անգամ … նույն օրինաչափությունը, և վեցերորդ անգամ այն խախտվեց” blurs values with transitions.

    **Exact fix:**
    > «Առաջին հինգ թվերը երկուսի աստիճաններ էին, բայց վեցերորդը՝ ոչ։ Չորս անգամ քանակը կրկնապատկվեց, իսկ հաջորդ անգամ՝ ոչ։»
