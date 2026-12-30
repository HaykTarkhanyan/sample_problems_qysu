# «Երկու փամփուշտ»: the revolver with two bullets side by side (short, vertical)

Script, version 2 (2026-12-30, after the review `reviews/2026-12-30_codex_script.md`). What is said is `animations/narration/revolver.hy.json` (same keys); this file says what happens on the
screen at which words. Numbers: `check_numbers.py`. Source of the idea: a reel by daddy.quant ("puzzle 1", 21 December 2026).

**Decided by the owner (30 December 2026):** a short, 9:16; umath; dark house style; one idea explained (the click is information), the second
case is left as a question for the comments; the script is written by Claude (Opus 5.6); the words թմբուկ, բնիկ, փամփուշտ, ձգան, չխկոց and the
title «Երկու փամփուշտ». Length proposed: about 80 seconds, under 90.

## The problem

Six chambers, two bullets in neighbouring ones. The drum is spun, the trigger pulled: click, empty. Every pull turns the drum by one chamber.
The trigger will be pulled exactly once more. Spin again first, or leave it?

- Spin again: 2 of 6 chambers are loaded, 1/3.
- Leave it: the click says that one of the four empty chambers was at the hammer, each with probability 1/4. Number them 1 to 4 in the order
  in which they come. After 1, 2 and 3 comes an empty one, after 4 a bullet: 1/4. The same in the other direction of turning.
- For the comments (never answered in the video): two bullets in random chambers, same click: leave it 2/5, spin 1/3, so spin.

## Rules for the picture

- 1080x1920, 60 fps. Everything on the centre line; the picture between x 140 and 940, y 170 to 1180; captions from y 1270; nothing at x > 950
  below y 900 and nothing below y 1500 (the app's buttons and title). Numbers from `ughegh_amprop/03_shorts/manim/layout.py`.
- Burned-in captions carry every spoken word, the word being spoken is bright. The video must work without sound.
- **The drum is covered whenever the state is unknown**, already before it slows down. Otherwise one could follow the bullets to the next chamber.
- A look back is not a new event: «Սկզբից» stands on the screen during `setup`, and in `click` the old «Չխկ» comes back without a sound.
- Only the drum and a small hammer sign. No gun, no person, nobody aimed at.
- Colours: ORANGE = bullet and danger, BLUE = empty chamber, INK = drum, hammer, words, MUTED = covers and guides. RED is not used.
- Sound: one short click when the hammer falls, quiet ticks when the drum turns.

## Beats

| key | on the screen (words in « » are the cue) |
|-----|------------------------------------------|
| before the voice, 1.6 s | First frame: the open drum with the two bullets glowing, big on top «Պտտե՞լ, թե՞ թողնել». It starts to turn, the covers close while it is fast, it runs out, the hammer falls at 1.4 s, click, «Չխկ» pops up |
| `hook` | The chamber at the hammer opens: empty, BLUE. «ևս մեկ անգամ» the hammer lifts again, the next chamber gets a «?». «Նորից պտտե՞լ» a round arrow, «թողնել» a full stop sign; both become the two cards at the bottom |
| `setup` | «Սկզբից». The drum turns back, the covers open, it is empty. «վեց բնիկ» the six chambers light up one after the other. «Երկուսում փամփուշտ» two bullets slide into neighbouring chambers. «կողք կողքի» a short arc ties them together. «Թմբուկը պտտեցին» covers, spin. «չխկոց» the hammer falls, click, the chamber opens: empty. «շրջվում է» the drum turns by one chamber, the next one has the «?» |
| `ask` | Two cards: «Պտտել» and «Թողնել», under each «վտանգը՝ ?». «Մտածեք» the thinking ring, 4 s without voice |
| `spin` | «թողնել» the card «Թողնել» lights up BLUE. «Եթե նորից պտտեն» covered spin, then the covers open, the drum turns slowly. «վեց հավասարահավանական» all six are ringed. «երկուսը լիքն» the two bullets glow, 2/6 = 1/3 on top. «մեկ երրորդ» 1/3 stands in the card «Պտտել» |
| `click` | «չխկոցը» the hammer lies, the old «Չխկ» comes back at an empty chamber. «այդ բնիկը դատարկ» the two bullets go dim: they were not at the hammer. «Համարակալենք» the empty chambers get 1 to 4, one after the other. «Չխկոցը կարող էր» the drum becomes four small drums, each with another number at the hammer. «դրանցից ցանկացածում» on top «Չորս հավասարահավանական դեպք» |
| `steps` | One drum per sentence, the others stand still: «Մեկից հետո» 1 to 2, «Երկուսից հետո» 2 to 3, «երեքից հետո» 3 to 4, each gets a BLUE frame; «Միայն չորսից» 4 to the bullet, ORANGE frame. «Չորս դեպքից մեկը» the three BLUE frames fade, the ORANGE one gets thick. «մեկ քառորդ» 1/4 stands in the card «Թողնել» |
| `idea` | The four drums run back into one. «կողք կողքի» a BLUE arc over the four empty chambers. «նորից դատարկն» a dot runs along the arc 1, 2, 3, 4. Under it 1/4 < 1/3 |
| `yours` | The numbers in the cards turn back to «?». «երկու փամփուշտը» the bullets come out of the drum, the covers close. «պատահական բնիկներում» they vanish into the covered, turning drum. «նորից դատարկ» click, the chamber opens: empty, the next one has the «?». «Պտտե՞լ», «թե՞ թողնել» the cards pulse in turn. «Պատասխանը գրեք» on top «Պատասխանը գրեք մեկնաբանություններում»; hold 1.3 s |

## Words on the screen

«Պտտե՞լ, թե՞ թողնել», «Չխկ», «Սկզբից», «Պտտել», «Թողնել», «վտանգը՝», «Չորս հավասարահավանական դեպք», «Պատահական բնիկներում», «Պատասխանը գրեք մեկնաբանություններում», the
captions (the narration, word for word).
