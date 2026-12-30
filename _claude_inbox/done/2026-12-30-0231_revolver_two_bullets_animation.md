**Handled 2026-12-30:** the short is made (1:30, with voice) and has moved to `ughegh_amprop/03_shorts/revolver/`; the last step, `asks.js` on the math site once it is online, is in its `NOTES.md`.

# Animation to make: the revolver with two bullets side by side

From a session in `math_platform` on 2026-12-30 (Aik: "in sample_problems_qysu add it to inbox so i create animation
later").

**Decided by Aik on 2026-12-30:** start now, as a short-form video (vertical, reels and shorts style), not a normal
long one. The length is open: propose one.

## The problem

A revolver has 6 chambers. The opponent puts 2 bullets into chambers right next to each other, spins the drum and pulls
the trigger: click, empty. He will pull it exactly once more and asks: "Shall I spin again, or leave it as it is?"

**Answer: leave it.**

- Spin again: 2 of 6 chambers are loaded, the danger is 2/6 = 1/3.
- Leave it: number the chambers 1 to 6 with the bullets in 1 and 2. The click says the hammer was at 3, 4, 5 or 6, each
  with probability 1/4. The next chamber is 4, 5, 6 or 1. Only 6 -> 1 is loaded, so the danger is 1/4.
- The idea: the click is information. The four empty chambers also sit side by side, so an empty one is usually followed
  by another empty one.
- Checked by counting all cases, for both directions of turning (test "interesting problems" in
  `math_platform/prototypes/tests/toys.test.mjs`).

**Good extra questions:** what if the two bullets are opposite each other, or placed at random? Two bullets at random:
leaving it gives 2/5, spinning gives 1/3, so the advice turns around. Opposite each other: leaving it gives 2/4 = 1/2.

## The reference

https://www.instagram.com/daddy.quant/reel/DhN-1SzSNu6/ (daddy.quant, "puzzle 1", 21 December 2026, English, 2:18,
vertical, looks like Manim; opens without a login). What it shows, from frames looked at on 30 December:

| Time | On the screen |
|---|---|
| 0:00 | the drum from the front, a small triangle marks the hammer |
| 0:09 | two bullets go into neighbouring chambers |
| 0:16 | zoom to the top chamber, the trigger, a click |
| 0:23 to 0:30 | the next chamber gets a "?", an arrow shows the turn; "spin again or leave it" |
| 0:46 | the solution starts: two bullets, six chambers |
| 0:54 to 1:02 | "the click is information"; the chambers are numbered |
| 1:12 | option 1, spin again: 1/3 |
| 1:22 to 1:52 | option 2, don't spin: 1/4 on each empty chamber, then the list 3 -> 4, 4 -> 5, 5 -> 6 empty, 6 -> 1 bullet |
| 2:02 to 2:13 | an arc over the four empty chambers; 1/4 < 1/3 |

## Armenian text already written (on the site, linted)

Title: «Երկու փամփուշտ». Statement and answer: entry `revolver` in `math_platform/prototypes/4-site/asks.js`. Words used:
թմբուկ (drum), բնիկ (chamber), փամփուշտ (bullet), ձգան (trigger), չխկոց (click). Aik has not checked them yet.

A drawn drum that spins and clicks is there too: `'ask-revolver'` in `math_platform/prototypes/4-site/art.js`.

## Where to start here

`animations/AUTHORING.md`; the closest finished puzzle video is `animations/scenes/prisoners_narrated.py`, helpers for
probability are in `animations/scenes/_prob.py`.

**When the video is online:** in `math_platform/prototypes/4-site/asks.js` replace `u` and `by` of `revolver` with `v` (the
YouTube id) and set `from` and `min`; the button then says YouTube by itself.
