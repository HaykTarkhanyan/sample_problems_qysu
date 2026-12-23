# Brief A3: a polynomial that hugs the graph (Taylor's formula)

Musoyan 4.6, PDF pages 117-123 (Peano's and Lagrange's remainder, the basic formulas); the example e^(-1/x²) is in 9.5.2, page
304. Key `ma_taylor`. Quarry: `scenes/taylor_formula.py`. The book has no figure here.

**The student can, after the video:** say where the coefficients come from; choose a degree for a given error with Lagrange's
remainder; say that more terms help only where the remainder goes to 0.

## Data (exact)

- **cos near 0:** 1 - x²/2. At x = 0,5: 0,875 against the true 0,8776; the rivals 1 - x² and 1 - x²/4 give 0,75 and 0,9375.
- **Coefficients:** value, slope, curvature, ...: a_k = f⁽ᵏ⁾(0)/k!. The k! comes from differentiating x^k k times.
- **sin, error below 0,1 up to x ≈** 0,85 (degree 1); 1,67 (3); 2,46 (5); 3,24 (7); 4,02 (9); 5,55 (13).
- **e^x at 1:** degree 2: 2,5; degree 5: 2,7167; e ≈ 2,7183.
- **Lagrange's remainder for sin:** |error| ≤ |x|^(n+2)/(n+2)! after the odd degree n. For sin 1 with error below 10^-6: degree 7
  gives the bound 1/9! ≈ 2,8·10^-6, not enough; degree 9 gives 1/11! ≈ 2,5·10^-8. (real errors 2,7·10^-6 and 2,5·10^-8)
- **ln(1 + x):** at x = 0,5 degree 5: 0,4073 against 0,4055. At x = 1,5 the true value is 0,916; degree 5: 1,75; degree 10: -2,40;
  degree 20: -96,83.
- **e^(-1/x²),** 0 at 0: all derivatives at 0 are 0, so every Taylor polynomial is the zero line; at 1 the function is 0,368.
- **Closing question:** 1/(1 + x²) is smooth on the whole line. Beyond which x do its polynomials stop helping, and does the
  graph give any warning? (beyond 1, no; never shown or said)

## Story

1. **Hook.** How does a calculator know sin 1? It can only add and multiply.
2. **Stop 1, predict:** three parabolas at the top of the cosine: 1 - x², 1 - x²/2, 1 - x²/4. Which one hugs it best?
3. Why: same value, same slope, same curvature. One more agreement gives one more term. Where k! comes from, on x³.
4. The general polynomial at 0, then at a point x0 (the picture shifts, the idea stays).
5. **sin:** degrees 1, 3, 5, 7, ... appear one after another; a mark shows up to where the error is below 0,1 and moves to the
   right.
6. **Stop 2, compute:** e^x at 1 with degree 2. Then 5.
7. How good is it? Near the point the error is small compared to the last term (Peano), and Lagrange gives a number.
8. **Stop 3, choose the degree:** sin 1 with error below 10^-6. The hook is answered.
9. **Stop 4, find the slip:** "with more terms it always gets better." ln(1 + x) at 1,5: 1,75, then -2,40, then -96,8. The polynomials turn
   away at 1. Good only where the remainder goes to 0.
10. A quiet surprise: e^(-1/x²), so flat at 0 that its polynomials see nothing.
11. Final task, takeaway card, closing question. Final task: the degree-3 polynomial of sin at 0 is x - x³/6; without computing sin, how far
    may it be from the true value at x = 1/2? (at most (1/2)^5/120 = 1/3840 ≈ 0,00026)

## Traps

- Peano says something only for x → 0; it gives no number. Lagrange needs one derivative more.
- "Error below 0,1 up to x" is measured, not proved; label it ≈.
- The error at sin of odd degree n uses degree n + 1 (the even coefficient is 0), therefore (n + 2)!.
- The series may converge to something else (e^(-1/x²)); do not say "the function equals its series".

## Picture

High point: the polynomials of sin hugging one wave after another. The function BLUE, the current polynomial ORANGE, older ones
MUTED ghosts, the error zone RED. Polynomials are cut at the frame, never squeezed; no clipped flat ends.
