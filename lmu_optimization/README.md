# LMU "Optimization in Machine Learning" (WS 2024/25): English worked-solution videos

Narrated Manim videos for exercises of the LMU course (exercise sheets and official solutions are the owner's local
course files, not in this repo). DECISIONS #36 explains the setup. All scenes, narration and tools live in
`animations/`; this file only maps exercises to videos.

| sheet, exercise | what the video shows | scene (in `animations/scenes/`) | narration | length |
|---|---|---|---|---|
| 1.1 gradient | smoothness; equal steps that gain differently; directional derivative as a limit; the gradient's shadow on a turning unit vector (a cosine); steepest ascent / descent from cos = 1 and cos = -1, with their conditions; zero-change directions; a point moving on the level curve, its velocity as a limit of small steps, the chain rule (velocity perpendicular to the gradient); f = 2.5 + 2.5 s^2 along the tangent. Exercise and part in the top right corner; a close-up of the first quadrant for (b)-(d) (DECISIONS #44) | `optim_gradient_narrated.py` / `OptimGradientNarrated` | `narration/optim_gradient.en.json` | ~6:15 |
| 5.1 (a-e) golden ratio, Brent | SVM score / margin / hinge; parameter space; convex slices (a); slack elimination (b); golden search, why 0.618, the official run and why its stop test certifies nothing, a repaired run side by side (c); parabola through 3 points (d); the sheet's simplified Brent step by step, model vs actual at the corners, R's `optimize()` side by side (e) | `optim_golden_brent_narrated.py` / `OptimGoldenBrentNarrated` | `narration/optim_golden_brent.en.json` | ~7 min |
| 5.1 (f-g) coordinate-wise search | the official run with the probes of each search, the orthogonal zig-zag, why it froze, a repaired run, exact line searches in a zoomed inset, non-smooth caution (sheet 12.2), the minimiser's decision boundary | `optim_coordinate_narrated.py` / `OptimCoordinateNarrated` | `narration/optim_coordinate.en.json` | ~3.5 min |

YouTube (video 1, 2026-12-09): title, description and chapters in `animations/youtube/optim_gradient.txt` (upload the
text after the `---` line); thumbnail drawn by `animations/scenes/optim_gradient_thumb.py` (`OptimGradientThumb`, a
1280x720 still), saved as `animations/media/youtube/thumb_optim_gradient.jpg`; the 1080p video was rendered on the GCP
trial VM (`animations/cloud/gce_render.sh`, split into 6 chunks, 5.7 min).

Data and checks:

- `animations/tools/non_essential/optim_sheet5_data.R` writes the sheet's exact data (`animations/data/optim_sheet5_svm.csv`,
  R `set.seed(123)`) and the evaluation trace of R's `optimize()` (`animations/data/optim_sheet5_optimize_trace.csv`).
- `animations/tools/non_essential/optim_check.py` checks the Python port of the official R code against the 10 numbers
  printed in the solution and prints every number the videos use (exact minimisers, repaired runs).
