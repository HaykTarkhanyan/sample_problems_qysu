# Brief A21: the walk that always ends on the circle (Euler's formula)

Musoyan 9.8.3, PDF pages 327-328 (eᶻ as a series, e^z·e^t = e^(z+t), Euler's formula, period 2πi). Key `ma_euler`. No figure in the section.

**The student can, after the video:** read e^(iφ) as a point of the unit circle; explain why, from the series; use it to compute powers and to get cos 2φ and sin 2φ; not conclude z = w from
eᶻ = eʷ.

## Data (exact)

- **Definition:** eᶻ = 1 + z + z²/2! + z³/3! + ..., for every complex z (absolutely convergent). For z = iφ the steps have the lengths φᵏ/k!, and every step turns by 90° to the left.
- **φ = 1:** 1; 1 + i; ½ + i; ½ + (5/6)i, distance from 0 ≈ 0,972; end (0,540; 0,841).
- **φ = π:** lengths 1; 3,14; 4,93; 5,17; 4,06; 2,55; 1,34; 0,60; 0,24; ... The farthest corner is 5,04 away from 0, the end is -1.
- **φ = 10:** the walk goes out to a distance of 2056 and still ends on the circle. e¹⁰ = 22026, |e^(10i)| = 1.
- **Why:** horizontal steps 1 - φ²/2! + φ⁴/4! - ... = cos φ, vertical steps φ - φ³/3! + ... = sin φ. So the end is (cos φ; sin φ), on the circle at the angle φ.
- **Multiplying:** e^(iφ)·e^(iψ) = e^(i(φ+ψ)): angles add. The square gives cos 2φ = cos²φ - sin²φ and sin 2φ = 2 sin φ cos φ.
- **Slip:** e^(2πi) = 1 = e⁰, "so 2πi = 0". The function is not one-to-one: it has the period 2πi.
- **Final task:** (1 + i)¹⁰. 1 + i = √2·e^(iπ/4), so (√2)¹⁰ = 32, angle 10·45° = 450° = 90°: 32i. Multiplying out ten brackets is the long way.
- **Closing question:** iⁱ. Is it a real number? (e^(-π/2) ≈ 0,208 for i = e^(iπ/2), and more values with 2πk; never shown or said)

## Story

1. **Hook.** e¹⁰ is more than 22 thousand. What is e^(10i)? What does "i times" in an exponent even mean?
2. eˣ is a sum; a sum can be walked: steps 1, x, x²/2, ... to the right. For x = 1 one gets to 2,718. Now put i in.
3. **Stop 1, predict:** the walk for 10i: does it end very far from 0, near 0, or at a distance of exactly 1?
4. i turns by 90° to the left, so every step turns. **Stop 2, compute:** the first four steps for φ = 1: where are we, and how far from 0?
5. The walk for φ = 1, for φ = π, then φ grows and the end slides along the circle (high point 1). For φ = 10 it runs out to 2056 and comes back (high point 2, with a zoom).
6. Why: horizontal and vertical steps are the old series of cos and sin. e^(iφ) = cos φ + i sin φ. At π: -1.
7. **Stop 3, find the slip:** "e^(2πi) = 1 = e⁰, so 2πi = 0."
8. Multiplying adds angles. **Stop 4, compute:** square cos φ + i sin φ and read off cos 2φ.
9. **Stop 5, final task:** (1 + i)¹⁰.
10. Takeaway card, closing question.

## Traps

- Sorting the terms into real and imaginary ones needs absolute convergence (the book's theorem on double series); one small line, and a glance at `ma_rearrange`, where order does matter.
- φ in radians.
- "Walk" is a picture of partial sums; the corners are not on the circle, only the end is.
- The walk for 10 needs a zoom of about 2000; the circle becomes a point and comes back. Say so.
- e^(iπ) = -1 is not the point of the video, the circle is.

## Picture

High point: φ slides, the whole broken line breathes, and its end runs along the unit circle. Horizontal steps BLUE, vertical steps ORANGE, the end INK with a glow, the circle thin INK. The colours stay for
cos (BLUE) and sin (ORANGE) to the end.
