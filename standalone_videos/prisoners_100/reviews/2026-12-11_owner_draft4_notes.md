# Owner's notes on draft 4 (2026-12-11, PrisonersNarrated_v4.mp4, 16:13)

Verbatim:

> around 00:14 it says miayn 50 a ev petq e gtni so this arkgh word dropped a bit around 00:25 say azat kardzakven not
> just azat en;
>
> dont say 0 amboxj e heto 30 zro say zro amboxj zro zro zro ev aydpes x(change for correct num) hat 0 79 tokos e
>
> instaed of mi qani manaramas say vorosh manramasner
>
> around 01 36 no need to explain ahain that 0.000000 just say that this is basically impossible
>
> 05:58 instead of mek cikli vra say nuyn cikli vra
>
> around 08 03 say that p will e thig 100 ! / 60 devided by 100! again so its clear why we get 1/60
>
> 08 0 7 the yloe box overlaps with the red cross
>
> around 09 25 say for for boxes we have 4! = 24
>
> 09 50 say hamakargcov arel enq simulacian instaed of hamakargicy xaxacel e also the plot on the right is eirg y axis
> ends at 0.6
>
> 10:16 - u sue that authors though prob will go to 0?
>
> 12 40 - add y axis
>
> 13 25 after the claims have a small pause

## Checklist

| ID | note | what was done |
|----|------|---------------|
| D1 | 00:14 «արկղ» swallowed in «միայն հիսուն արկղ և պետք է գտնի» || The sentence now ends on the word: «... պետք է գտնի իր համարը՝ բացելով միայն հիսուն արկղ։» (re-voiced); the walker and «?» come first, the 50 boxes flicker on «բացելով միայն հիսուն արկղ» |
| D2 | 00:25 «ազատ կարձակվեն», not «ազատ են» || «բոլորն ազատ կարձակվեն» in the voice and on the label |
| D3 | the probability read as «զրո ամբողջ զրո զրո զրո և այդպես X հատ զրո, ... յոթանասունինը տոկոս» || «զրո ամբողջ, զրո, զրո, զրո, և այդպես քսանութ հատ զրո, հետո յոթանասունինը տոկոս է». Because it is said in percent, the count is 28, not 30: 2^-100 = 7.89e-31 = 7.89e-29 %. The red number on screen is now 0.(28 zeros)79...% |
| D4 | «Որոշ մանրամասներ», not «Մի քանի մանրամաս» || «Որոշ մանրամասներ։» |
| D5 | 01:36 no second explanation of 0.000...; just "practically impossible" || The second explanation is gone: «... մեկ երկրորդի հարյուրերորդ աստիճանը։ Սա գործնականում անհնար է։», on screen «≈0 գործնականում անհնար» under (1/2)^100 |
| D6 | 05:58 «նույն ցիկլի վրա», not «մեկ ցիկլի վրա» || «Նույն ցիկլի վրա գտնվողները ...» |
| D7 | 08:03 say P = (100!/60) / 100! so 1/60 is clear || «Հավանականությունը կլինի հարյուր ֆակտորիալ բաժանած վաթսուն, բաժանած բոլոր դասավորությունների քանակին՝ հարյուր ֆակտորիալին, այսինքն՝ մեկ վաթսուներորդ»; on screen P = (100!/60)/100! = 1/60, and the earlier P = (100!/100)/100! box in the corner flashes when the division is said |
| D8 | 08:07 a yellow box overlaps the red cross || The crossed 'second 60-loop' ring moved up (to (0.9, -0.55)); the P box below no longer touches it |
| D9 | 09:25 say 4! = 24 for four boxes || «չորս ֆակտորիալ, այսինքն՝ քսանչորս եղանակով», with 4! = 24 next to the heading |
| D10 | 09:50 «համակարգչով արել ենք սիմուլյացիա»; the plot on the right is weird, its y axis ends at 0.6 || «Համակարգչով արել ենք սիմուլյացիա՝ տասը հազար խաղ ...»; the y axis now runs 0 to 1 (ticks 0, 0.5, 1) with the title «հաղթանակների բաժինը», x title «խաղերի քանակը» |
| D11 | 10:16 are we sure the authors thought the chance goes to 0? || Checked: Wikipedia (History) says 'Initially, Gál and Miltersen assumed that the winning probability quickly tends to zero with increasing number of players', until their colleague Sven Skyum pointed them to the cycle strategy. The old line suggested they doubted the cycle strategy itself; now: «... սկզբում ենթադրել էին, որ բանտարկյալների քանակն աճելիս հաղթելու հավանականությունն արագ ձգտում է զրոյի, մինչև որ գործընկերը նրանց ցույց տվեց ցիկլերի ռազմավարությունը» |
| D12 | 12:40 add a y axis || Both histograms have a y axis in % of the 10 000 games (4 %, 8 % for guessing; 10 %, 20 %, 30 % for loops) |
| D13 | 13:25 a small pause after the claims || The beat is split in four: claim 1, a 3 s thinking ring, why; claim 2 (now ending «Որտե՞ղ է սխալը։»), a 3 s ring, why; then 1.5 s before «Ամփոփենք» |

## Found later by the layout check (2026-12-12), not by the owner

The first run of `tools/non_essential/layout_check.py` (DECISIONS #46) on draft 5 found 6 real overlaps that no draft
review had caught. They were fixed in the scene without being asked; the owner then chose to keep them and verify
them on a draft (draft 6):

| ID | time | problem | fix |
|----|------|---------|-----|
| L1 | 0:24 | the coins above the heads covered the numbers of the row above (90 numbers) | coins on the heads, radius 0.07 |
| L2 | 0:34 | the red 0.(28 zeros)79...% touched the third ring of boxes | moved 1.1 to the right |
| L3 | 2:24 | prisoner 1's and 2's arrows ended on the box numbers | arrows from the head to the bottom of the box |
| L4 | 10:23 | "width 1, height 1/k" lay across the y axis and started at the frame edge | left-aligned on its bar, pointer straight down |
| L5 | 14:48 | slip 8 sat on a ring arrow | slips outside the ring, away from its centre |
| L6 | 15:29 | "100 prisoners, 50 tries" ran into a circle | the two circles moved down by 0.45 |
