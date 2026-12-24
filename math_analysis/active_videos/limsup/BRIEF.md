# Brief A13: a lid that comes down (upper and lower limit)

Musoyan 2.3.1-2.3.2, PDF pages 49-52 (theorems 3.1-3.3). Key `ma_limsup`. Quarry: `scenes/upper_lower_limits.py` (silent), `scenes/bolzano_weierstrass_narrated.py`. It follows the video on the limit of a
sequence. The book has no figure here.

**The student can, after the video:** read partial limits, the upper and the lower limit off a picture; tell the upper limit from the largest term and from an upper bound; decide with the two
whether the limit exists.

## Data (exact)

- **x_n = (-1)ⁿ(1 + 1/n):** -2; 3/2; -4/3; 5/4; -6/5; 7/6; ... Largest term 3/2, smallest -2. Every even term is above 1, every odd one below -1. Upper limit 1, lower limit -1.
- **The lid,** b_n = largest value from the number n on: 3/2; 3/2; 5/4; 5/4; 7/6; 7/6; 9/8; ... comes down to 1. The floor: -2; -4/3; -4/3; -6/5; -6/5; ... goes up to -1.
- **Meaning with eps:** above 1 + eps only finitely many terms, above 1 - eps infinitely many.
- **Task:** x_n = sin(nπ/2)·(1 - 1/n) + 1/n: 1; 1/2; -1/3; 1/4; 1; 1/6; -5/7; 1/8; ... Partial limits 1, 0, -1; upper 1, lower -1.
- **Limit exists exactly when lid and floor meet:** (-1)ⁿ/n: both 0.
- **Closing question:** x_n = (-1)ⁿ and y_n = -(-1)ⁿ have the upper limit 1 each. What is the upper limit of the sum, and what can be said in general? (0; at most the sum; never shown or said)

## Story

1. **Hook.** A sequence that never settles: it has no limit. Is there really nothing to say about its future?
2. Two crowds of terms: near 1 and near -1. Partial limits: a subsequence that settles.
3. **Stop 1, predict:** the terms near 1 are 3/2, 5/4, 7/6, ... Which number describes their future: a) 3/2, the largest term, b) 1, c) there is none, because all of them are above 1.
4. **The lid:** cover the terms before n, put a lid on the rest. **Stop 2, compute:** the height of the lid for n = 1, 2, 3, 4.
5. The past is wiped away, the lid can only come down. Its limit is the upper limit. The same with the floor.
6. **Stop 3, find the slip:** "the upper limit is 1, so from some number on all terms are at most 1." All even terms are above 1. Right: at most 1 + eps.
7. The upper limit is the largest partial limit (theorem 3.3), and lid and floor meet exactly when the limit exists.
8. **Stop 4, final task:** the sequence with three crowds: partial limits, lid, floor.
9. Takeaway card, closing question.

## Traps

- The lid is the exact upper bound (sup) of the tail, it need not be a term; in the example it is.
- A bounded sequence; if the lid is +∞, say it once on the screen.
- "Largest term" (3/2), "upper bound" (3/2 or more) and "upper limit" (1) are three different things.

## Picture

High point: a curtain that moves to the right and wipes the past out while the lid sinks step by step and the floor rises. Terms BLUE, lid ORANGE, floor ORANGE dashed, terms above the claim RED, the
common value INK.
