# Owner's notes on draft 2 (2026-12-11, 480p, 15:25)

Verbatim, as sent (the owner: "pls store my message so you can cross refernce once your done with changes"; "dont ask
me questions ill be away"):

> in the beggining say prob is 0.0000000000 and so on 27 zeros
> in the hook u didnt state the problem properly you just say if they guess, but whats the problem actually also maybe
> have a bit nicer animation in very beggining so people get hooked
> maybe show the prisners with numbers and make them a bit bigger
>
> also the contrast around 00:55 of 1 on yellow isnt very good
> also at 00:45 there is audi glitch it doesnt proplery say ka txtik
>
> 01 08 the text overalps with firsst row of prisoners
>
> around 01:15 say prob is 50/100 so 1/2
>
> informatikayi masnaget not informatikos
>
> instead of kangnecreq tesanyuty say dadar tveq ev mtaceq
>
> around 02:30 the arrows cross peoples heads
>
> not partum en but partvum en
>
> around 02:58 the red text on right overalps with 0
>
> 03:12 us sayed parven pordzery but should be sparven pordzery
>
> 03:20 1. text say Ձեր with uppercase pls
>
> 04:53 aniation is overloaved and has overlaps and perhaps explain a little bit better
>
> 05:30 2 overalps with the arrow in the middle
>
> ar 07:00 when you say arajin arkgh chuni instead say arajin arkgi gaxapar chuni, dirqy karevor che
>
> pls around 07 30 write zogordutun also as C_100^60 not only like (100 60)
>
> 07:35 the red circles is under the boxes
>
> i dont get what is bing done aroun 08:57 the 4 box check
>
> around 0958 write te integram as 1/x dx not dx/xa
>
> around 10:17 say logaitm 2 instead of logarithm erkusic, its more natural in armenian that way
>
> around 11:55 when you say grete erbeq not erbeq
>
> around 13:45 say aranch vochmi ban aselu instead of aranc mi bari
>
> around 14:52 there is audio glitch
>
> 15:11 mi harc tany mtacelu hamar, patasxany greq meknabanutunnerum and say isk inch klini yete
>
> pls store my message so you can cross refernce once your done with changes
>
> dont ask me questions ill be away

Sent a little later, while the changes were being made:

> also its haryur bantarklayneri xndiry not bantarkyali

## Checklist (status filled in after the changes)

| ID | note | what was done |
|----|------|---------------|
| N1 | the probability as 0.000... with the zeros, at the start || Hook now says «զրո ամբողջ է, հետո՝ երեսուն զրո» and shows 0.(30 zeros)79... in red. Not 27: (1/2)^100 = 7.9e-31 has 30 zeros after the point; 27 came from the old on-screen bound 10^-27. `random` repeats it with «Ահա որտեղից են գալիս այդ երեսուն զրոները». |
| N2 | the hook must state the problem; a nicer opening animation || Hook states the whole problem (numbered prisoners, 100 boxes with a prisoner's number each, 50 openings, find your own number, all or nothing) before the probability. New opening: the numbered prisoners march in row by row, boxes drop in, four boxes pop out and their slips shuffle, prisoner 1 opens 50, a '?' over them, all prisoners turn blue (all free), one turns red and all go red (nobody), coins spin, the red zeros slam in, the boxes fly into their loops, 31%. |
| N3 | prisoners with numbers, bigger || All 100 prisoners are numbered figures, 0.37 tall in a 10 x 10 block (were 0.26 without numbers). |
| N4 | 00:55 contrast of "1" on yellow || Prisoner numbers are bold and fill the body (height 0.34 of the figure, was 0.24); the walking prisoner is bigger (0.85). |
| N5 | 00:45 audio glitch, «կա թղթիկ» || The sentence with «կա թղթիկ» is gone (the rules beat was rewritten into the details only) and the beat re-voiced. |
| N6 | 01:08 text overlaps the first row of prisoners || Prisoner block moved down (top at y 1.1) and the rules' lines are above it (y 2.5, 2.05, 1.6), one line fewer. |
| N7 | 01:15 say 50/100 = 1/2 || «հիսուն հարյուրերորդ, այսինքն՝ մեկ երկրորդ»; on screen 50/100 = 1/2. |
| N8 | «ինֆորմատիկայի մասնագետ», not «ինֆորմատիկոս» || «ինֆորմատիկայի երկու մասնագետներից մեկը»; style guide A97. |
| N9 | «դադար տվեք և մտածեք», not «կանգնեցրեք տեսանյութը» || Narration and all three cards say «Դադար տվեք և մտածեք»; the promise ends with it on screen; style guide A98. The discrete videos still use the old wording (DEFERRED_TODO). |
| N10 | 02:30 arrows cross the prisoners' heads || Prisoners under the 8-box row moved down to y -2.15, below the lowest left-going arc (-1.35). |
| N11 | «պարտվում են», not «պարտում են» || The text always had «պարտվում»; the voice dropped the «վ». The beats with it (two, groups, fair_answer, together) were voiced again. The transcription check cannot confirm pronunciation details (it normalises), so this needs a listen: see the report. |
| N12 | 02:58 red text on the right overlaps the 0 || Results column ('առանձին', 'միասին', 'երբեք միասին') has its own place from x 4.6; the rows end before x 4.2. |
| N13 | 03:12 «սպառվեն փորձերը» was said «պարվեն» || Kept «սպառվեն փորձերը» and voiced the beat again (new take). Same caveat as N11: needs a listen. |
| N14 | 03:20 on-screen «Ձեր» with a capital || On-screen «Ձեր» capitalised (strategy rule, the return card, the slip line, the takeaway); style guide A103. |
| N15 | 04:53 overloaded, overlaps; explain better || Rebuilt: after the 8 arrows and the in/out point, only prisoner 3's chain stays, laid out on one line (3 -> 8 -> 6 -> 1 -> 5); the other boxes move aside; the '?' after box 5; dashed candidate arrows back to 8, 6, 1 each crossed because those boxes already have their one incoming arrow (shown in blue); box 4's self-hook for the 'own number' case; the arrow back to 3 closes the loop. Narration explains each step (re-voiced). |
| N16 | 05:30 the "2" overlaps the arrow || The '2' tag moved above the 2-loop's arrow. |
| N17 | 07:00 «առաջին արկղի գաղափար չունի, դիրքը կարևոր չէ» || «Բայց ցիկլն առաջին արկղի գաղափար չունի, դիրքը կարևոր չէ։»; style guide A100. |
| N18 | 07:30 write the combination also as C_100^60 || The count shows C_100^60 and a note C_100^60 = binom(100,60) = 100!/(60! 40!). |
| N19 | 07:35 the red circles are under the boxes || The other forty boxes move to their pile at the same time as the sixty form the ring, so the ring never sits under boxes; the ring is drawn on top; the 'second ring that does not fit' is drawn beside the pile. |
| N20 | 08:57 the 4-box check is not clear || The beat now builds one arrangement first (four boxes, their slips, arrows, boxes shrinking to dots: 'this is what a small picture is'), then shows all 24, then says which are blue (everyone finds their number in 2 tries) and red (someone fails), then the formula. Narration rewritten and re-voiced. |
| N21 | 09:58 integral as 1/x dx, not dx/x || Integrals written as ∫ 1/x dx (both in `forever` and `floor`). |
| N22 | 10:17 «լոգարիթմ երկու», not «երկուսի լոգարիթմ» || «բնական լոգարիթմ երկու է», «նույնն է՝ լոգարիթմ երկու», «մեծ է, քան մեկ հանած լոգարիթմ երկու» (forever, floor, takeaway); style guide A99. |
| N23 | 11:55 «գրեթե երբեք», not «երբեք» || «իսկ բոլոր հարյուրը գրեթե երբեք չեն գտնում». |
| N24 | 13:45 «առանց ոչ մի բան ասելու», not «առանց մի բառի» || «և դուրս գալ առանց ոչ մի բան ասելու»; style guide A101. |
| N25 | 14:52 audio glitch || The beat at 14:52 (final_rule) was voiced again. |
| N26 | 15:11 «Մի հարց տանը մտածելու համար, պատասխանը գրեք մեկնաբանություններում», «Իսկ ի՞նչ կլինի, եթե» || «Եվ մի հարց տանը մտածելու համար, պատասխանը գրեք մեկնաբանություններում։ Իսկ ի՞նչ կլինի, եթե ...»; on screen the same two lines; style guide A102. |
| N27 | the title: «Հարյուր բանտարկյալների խնդիրը», not «բանտարկյալի» || Title «Հարյուր բանտարկյալների խնդիրը»; style guide A104. |
