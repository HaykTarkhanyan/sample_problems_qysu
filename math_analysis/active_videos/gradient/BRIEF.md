# Brief A11: the steepest way does not lead to the top (directional derivative and gradient)

Musoyan 8.1.8, PDF pages 234-236. Key `ma_gradient`. 3D on `scenes/_la3d.py`, third of the surface videos after `two_vars/` and beside `saddle/`: same net, same camera. The book has no
figure here.

**The student can, after the video:** compute the slope in a direction; find the direction of steepest climb and the one of slope 0; say why the gradient stands across the level line; say why it
need not point to the top.

## Data (exact)

- **Hill h = 10 - x² - 2y²,** walker at (1, 1), height 7. Gradient (-2, -4).
- Slope in the direction (cos t, sin t): -2·cos t - 4·sin t. Along the axes: -2 (to the east), -4 (to the north).
- **Compute:** direction (-3/5, -4/5): 22/5 = 4,4.
- Straight to the top, direction (-1, -1)/√2: 3√2 ≈ 4,24. Steepest: √20 ≈ 4,47 in the direction (-1, -2)/√5. The two directions differ by 18,4°.
- Slope 0 in the direction (2, -1) and its opposite: along the level line x² + 2y² = 3.
- **When the formula needs care:** xy/(x² + y²), 0 at the origin: both partial derivatives are 0 there, but along y = x the height is 1/2 at once. The formula needs
  differentiability.
- **Final task:** at (2, 1) on the same hill: gradient (-4, -4). In which direction is it steepest, how steep (4√2 ≈ 5,66), and does it lead to the top? (No: the top lies in direction (-2, -1).)
- **Closing question:** the walker always goes the steepest way from (1, 1). On which curve do they walk? (y = x²; never shown or said)

## Story

1. **Hook.** Fog on a hill. The walker sees one step around. Which way to go up fastest? **Stop 1, predict:** the steepest way a) leads straight to the top, b) is one of the two axis directions, c)
   something else. (a is the real mistake)
2. Two slopes are known: east and north, the partial derivatives. What about the directions in between?
3. The tangent plane: under a microscope the hill is a plane, so the slope is a sum: slope east · cos t + slope north · sin t.
4. **Stop 2, compute:** the slope in the direction (-3/5, -4/5).
5. The arrow turns; the slope as a live number and as a curve over the angle: a cosine. Where is it highest? The scalar product: gradient · direction = length · cos of the angle.
6. So the gradient points in the steepest direction, its length is the slope there. 4,47 against 4,24 straight to the top.
7. **Stop 3:** in which direction is the slope 0? (across the gradient) This is the level line. Map from above: gradients stand across the level lines.
8. **Stop 4, find the slip:** "both partial derivatives are 0, so it is flat in every direction": xy/(x² + y²).
9. **Final task,** takeaway card, closing question.

## Traps

- The direction is a vector of length 1.
- The gradient lives in the plane of the map, not on the hill; draw it there and its slope arrow on the hill.
- "Steepest" is about one point; the way of steepest climb changes all the time.

## Picture

High point: the arrow that turns with its shadow on the map, the slope as a bar and as a point on a cosine curve. Hill BLUE net, level lines MUTED, walker INK, gradient ORANGE, slope down RED. Two camera
places: on the hill, and the map from above.
