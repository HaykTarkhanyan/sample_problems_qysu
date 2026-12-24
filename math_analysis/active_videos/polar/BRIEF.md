# Brief A20: a fan instead of columns (area in polar coordinates)

Musoyan 6.1.5, PDF pages 175-177 (formula 1.8, Archimedes' spiral, the lemniscate). Key `ma_polar`. The book has still figures of a sector, the spiral and the lemniscate;
the sums from below and above are only written down.

**The student can, after the video:** say why it is ½r² and not r; find an area swept by a turning ray; choose the right angles, so that nothing is counted twice or where there is no
curve.

## Data (exact)

- **Spiral** r = θ/(2π), one turn, 0 ≤ θ ≤ 2π: it ends at distance 1. Area π/3, exactly a third of the unit disc (Archimedes).
- **Sector:** radius r, angle Δθ: ½r²Δθ. For r = 3 and Δθ = π/3: 3π/2.
- **Sums, n equal angles:** inner ½Σr²Δθ with the smallest r, outer with the largest. n = 4: 14/64·π ≈ 0,687 and 30/64·π ≈ 1,473; the difference is π/n. These are the sums of x² on [0; 1]
  (14/64 and 30/64 in `ma_darboux`), times π. So the area is π·∫x²dx = π/3.
- **Formula:** P = ½∫r(θ)²dθ, r continuous and not negative.
- **Slip:** a friend sums the lengths of the rays: P = ∫r dθ. He tests it on a circle of radius 2: 2·2π = 4π, right! For radius 1 it gives 2π instead of π, for radius 3 6π instead of 9π.
- **Why r²:** twice as long a ray sweeps four times the area; a column twice as high has only twice the area.
- **Final task:** the lemniscate r² = cos 2θ (the "infinity" sign). The curve exists only where cos 2θ ≥ 0: from -π/4 to π/4 and opposite. One loop ½, both together 1: exactly the unit
  square, no π. The integral over the whole turn would give 0.
- **Closing question:** the flowers r = |cos 2θ| and r = |cos 3θ| in the unit disc. Which one covers more of it? (both half of the disc: ½∫cos² = π/2; never shown or said)

## Story

1. **Hook.** A radar ray turns once, and its end runs outward at a steady speed: a spiral. Which part of the disc has it swept?
2. **Stop 1, predict:** a half, a third, a quarter?
3. Columns do not fit here; the ray sweeps thin sectors. **Stop 2, compute:** the area of a sector with r = 3 and angle π/3.
4. A fan of 4 sectors inside and outside, then more (high point 1). The difference is one full sector with angle 2π/n. The numbers 14/64 and 30/64 are old friends: the parabola.
5. The sectors of the spiral unroll into the columns under x² (high point 2). So a third.
6. P = ½∫r²dθ. **Stop 3, find the slip:** the friend's ∫r dθ, tested on the circle of radius 2. One right example proves nothing; try radius 1.
7. Why r²: the ray twice as long.
8. **Stop 4, final task:** the area of the lemniscate. For which angles is there a curve at all?
9. Takeaway card, closing question.

## Traps

- r ≥ 0 in this course. For r² = cos 2θ no r exists where cos 2θ < 0.
- The outer sector of one part has the radius at its end only because r grows; in general the largest value on the part.
- Radians: ½r²Δθ is false in degrees. Say "in radians" once.
- "Unroll": a sector and a column have the same area up to the factor π, not the same shape. Do not morph a sector into a column as if it kept its shape; show equal areas.
- In the closing question both flowers have |cos|, so that r ≥ 0; the number of petals (4 and 6) misleads on purpose.

## Picture

High point: the turning ray that leaves a fan of sectors, inner BLUE, outer ORANGE, the difference RED; the same angle axis below as an ordinary axis with the columns of ½r². The ray is INK and glows at
its end. Everything flat (2D).
