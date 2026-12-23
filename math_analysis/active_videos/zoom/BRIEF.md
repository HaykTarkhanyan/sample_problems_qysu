# Brief A6: what a microscope shows (derivative and differential)

Musoyan 4.1.1, 4.1.3, 4.1.6, 4.2.1, PDF pages 94, 97, 100-104. Key `ma_zoom`. Quarry: `scenes/derivative_narrated.py`, `scenes/derivative_geometry_narrated.py`,
`scenes/differential_narrated.py` (texts without tasks). The book has one figure, the secant turning into the tangent (page 100).

**The student can, after the video:** read a derivative off an enlarged picture; say which graphs become straight and which never do; use the tangent for a quick value and say
how large the error is.

## Data (exact)

- **x² at 1:** secant slopes 2 + h: 3; 2,1; 2,01. Distance from the tangent: h². In a window of half width h this is the share h of the half width: 1;
  0,1; 0,01: the bend disappears.
- **Read the slope:** the window x from 2,99 to 3,01, x² from 8,9401 to 9,0601: 0,12/0,02 = 6.
- **|x| at 0:** the same corner at every zoom, slopes -1 and 1. **x|x| at 0:** flat, derivative 0, although it is glued from two pieces.
- **√x at 0:** under the microscope it stands up: slope 1/√h grows without bound.
- **Quick value:** √4,04 ≈ 2 + 0,04/4 = 2,01; true 2,00998; the error 0,000025.
- **Final task:** without a calculator 1,02³ with the tangent of x³ at 1: 1,06; true 1,061208; the error is about 0,0012.
- **Closing question:** x²·sin(1/x), 0 at 0, swings infinitely often near 0. Is there a derivative at 0? (yes, 0; never shown or said)

## Story

1. **Hook.** The Earth is round, but a football pitch is flat. Put a graph under a microscope.
2. x² at 1, zoom 1, 10, 100: it becomes a straight line. Which line? The one with slope 2.
3. **Stop 1, predict:** three graphs at 0: |x|, x|x|, √x. Which one becomes a straight line that is not vertical? (x|x|; most say none, or √x)
4. **Stop 2, compute:** the picture under the microscope with its numbers (2,99 to 3,01; 8,9401 to 9,0601): the slope.
5. The definition from the picture: the slope of the secant as the window shrinks; 2 + h.
6. What is left when the line is taken away: h², small even compared with h. This is differentiability: increment = slope · h + something that is small compared with h.
7. **Stop 3, find the slip:** "every graph without a gap becomes straight if we enlarge it enough." The corner stays. So continuous does not mean differentiable; the other
   way round it holds.
8. The tangent as a calculator: √4,04.
9. **Stop 4, final task:** 1,02³, and is the answer too small or too large?
10. Takeaway card, closing question.

## Traps

- The zoom is the same in both directions; otherwise slopes change. Show the scale in every window.
- The window gets narrower, the graph does not move: the point stays in the middle.
- "Small compared with h" is a limit, not a size.
- A vertical tangent: no finite derivative.

## Picture

High point: one continuous zoom from 1 to 1000 with a live scale; the tangent under the curve appears only when they can no longer be told apart. Curve BLUE,
tangent ORANGE, the difference RED. Lines keep their width on the screen during the zoom; curves are computed for the window, not enlarged as pictures.
