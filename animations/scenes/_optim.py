"""Shared helpers for the English optimization videos (LMU "Optimization in Machine Learning", WS 2024/25):
house palette and text helpers, plus the sheet 5 objective and the three searches of its official solution
(golden ratio, simplified Brent, coordinate-wise golden ratio), ported line by line from the R code so the numbers
in the video match the sheet. Checked against the sheet's printed results by tools/non_essential/optim_check.py.
"""
import sys
from pathlib import Path

import numpy as np
from contourpy import contour_generator

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import RIGHT, ManimColor, MathTex, Text, VGroup, VMobject, interpolate_color  # noqa: E402

from _template import BG, BLUE, FONT, INK, MUTED, ORANGE, RED, HouseScene, fit  # noqa: E402,F401  (re-exported)

DATA = Path(__file__).resolve().parents[1] / "data"
# extra colours for this series (owner, 2026-12-05: "use more colors when it helps"); light enough for BG
GREEN = "#5fd38d"      # class +1, repaired runs, the unit vector v
PURPLE = "#b48cff"     # class -1, tangent / zero-change directions, exact line searches
TEAL = "#4cc9d6"       # low end of the level-curve ramp, small test steps, R's optimize()
PINK = "#ff8fc7"       # high end of the level-curve ramp


def level_color(t):
    """Colour of a level curve at relative height t in [0, 1]: teal (low f) to pink (high f)."""
    return interpolate_color(ManimColor(TEAL), ManimColor(PINK), float(np.clip(t, 0, 1)))
TEXT_SIZE = 26
TEX_SIZE = 36


def label(text, size=TEXT_SIZE, color=INK):
    return Text(text, font=FONT, font_size=size, color=color)


def tex(s, size=TEX_SIZE, color=INK):
    return MathTex(s, font_size=size, color=color)


def row(*parts, buff=0.18):
    """Words and formulas in one line: str -> Text, anything else is kept (a MathTex)."""
    mobs = [label(p) if isinstance(p, str) else p for p in parts]
    return VGroup(*mobs).arrange(RIGHT, buff=buff)


def num(v, digits=2):
    """English decimal point (these videos follow the LMU sheets, not the Armenian site's comma)."""
    return f"{v:.{digits}f}"


def polyline(ax, pts, color=MUTED, width=2.0):
    """A curve through data points (x, y) of the axes, drawn with straight pieces (dense points look smooth)."""
    return VMobject(color=color, stroke_width=width).set_points_as_corners([ax.c2p(x, y) for x, y in pts])


def contour_lines(ax, f, x_range, y_range, levels, n=241, color=MUTED, width=1.6, ramp=False):
    """Level curves of f(X, Y) (a vectorised function of two grids) on the axes: {level: VGroup of curves}.
    contourpy cuts the curves at the edge of the grid, so they stay inside the plotted window. With ramp=True
    each level gets its colour from level_color (lowest level teal, highest pink) instead of `color`."""
    xs, ys = np.linspace(*x_range, n), np.linspace(*y_range, n)
    gx, gy = np.meshgrid(xs, ys)
    gen = contour_generator(x=gx, y=gy, z=f(gx, gy), line_type="Separate")
    out = {}
    for j, lev in enumerate(levels):
        col = level_color(j / max(1, len(levels) - 1)) if ramp else color
        out[lev] = VGroup(*[polyline(ax, line, col, width) for line in gen.lines(lev) if len(line) > 1])
    return out


# ---------- sheet 5: linear SVM without intercept, lambda = 1, data from the sheet's set.seed(123) ----------

def svm_data():
    d = np.loadtxt(DATA / "optim_sheet5_svm.csv", delimiter=",", skiprows=1)
    return d[:, :2], d[:, 2]


X5, Y5 = svm_data()
PHI = (np.sqrt(5) - 1) / 2          # 0.618..., the solution's phi


def svm_f(theta):
    """f(theta) = theta^T theta + sum_i max(1 - y_i x_i^T theta, 0) (the sheet's non-geometric primal)."""
    theta = np.asarray(theta, dtype=float)
    return float(theta @ theta + np.maximum(1 - Y5 * (X5 @ theta), 0).sum())


def svm_f_grid(t1, t2):
    """f on a grid (broadcasting t1, t2 arrays of the same shape)."""
    t1, t2 = np.asarray(t1, float), np.asarray(t2, float)
    margins = 1 - Y5[:, None] * (X5[:, :1] * t1.ravel()[None] + X5[:, 1:] * t2.ravel()[None])
    return (t1.ravel() ** 2 + t2.ravel() ** 2 + np.maximum(margins, 0).sum(axis=0)).reshape(t1.shape)


def golden_ratio(f, lx=-3.0, rx=3.0, abs_error=0.01):
    """The solution's gr(): returns (xbest, fbest, trace); trace[k] = the bracket and the two inner points
    evaluated in iteration k, and which one won."""
    trace = []
    xbest_old, xbest = np.inf, None
    dist = rx - lx
    cx = [lx + (1 - PHI) * dist, rx - (1 - PHI) * dist]
    while True:
        fc1, fc2 = f(cx[0]), f(cx[1])
        step = {"lx": lx, "rx": rx, "c1": cx[0], "c2": cx[1], "f1": fc1, "f2": fc2}
        if fc1 < fc2:
            fbest, xbest, rx = fc1, cx[0], cx[1]
            cx[1] = cx[1] - (cx[0] - lx)
            step["keep"] = "left"
        else:
            fbest, xbest, lx = fc2, cx[1], cx[0]
            cx[0] = cx[0] + (rx - cx[1])
            step["keep"] = "right"
        cx = sorted(cx)
        step.update(xbest=xbest, fbest=fbest, new_lx=lx, new_rx=rx)
        trace.append(step)
        if abs(xbest_old - xbest) < abs_error:
            return xbest, fbest, trace
        xbest_old = xbest


def brent(f, lx=-3.0, rx=3.0, abs_error=0.01):
    """The solution's simplified brent(): a golden ratio step while there is no valid inner point, else the vertex
    of the parabola through (lx, cx, rx), used only if it lies inside (lx, rx). Returns (xbest, fbest, trace)."""
    trace = []
    xbest_old, cx = np.inf, np.inf
    while True:
        if cx <= lx or cx >= rx:
            dist = rx - lx
            c1, c2 = lx + (1 - PHI) * dist, rx - (1 - PHI) * dist
            f1, f2 = f(c1), f(c2)
            step = {"kind": "golden", "lx": lx, "rx": rx, "c1": c1, "c2": c2, "f1": f1, "f2": f2}
            if f1 < f2:
                fbest, cx, rx = f1, c1, c2
            else:
                fbest, cx, lx = f2, c2, c1
            xbest = cx
        else:
            xs = np.array([lx, rx, cx])
            fxs = np.array([f(x) for x in xs])
            a, b, c = np.linalg.solve(np.column_stack([xs ** 2, xs, np.ones(3)]), fxs)
            cx_new = -b / (2 * a)
            step = {"kind": "parabola", "lx": lx, "rx": rx, "cx": cx, "abc": (a, b, c), "vertex": cx_new,
                    "fx": tuple(fxs)}
            if lx < cx_new < rx:
                c1, c2 = sorted([cx, cx_new])
                f1, f2 = f(c1), f(c2)
                step.update(c1=c1, c2=c2, f1=f1, f2=f2)
                if f1 < f2:
                    fbest, cx, rx = f1, c1, c2
                else:
                    fbest, cx, lx = f2, c2, c1
                xbest = cx
            else:
                step["rejected"] = True
        step.update(xbest=xbest, fbest=fbest, new_lx=lx, new_rx=rx)
        trace.append(step)
        if abs(xbest - xbest_old) < abs_error:
            return xbest, fbest, trace
        xbest_old = xbest


def golden_width(f, lx=-3.0, rx=3.0, width=0.01):
    """Repaired golden ratio search for the video's comparison: the same probes and comparisons as golden_ratio,
    but the kept probe's value is stored (one new evaluation per step) and the search stops when the bracket is
    narrower than `width`, so the minimiser of a unimodal f and the returned point are both inside it (error <
    width). Returns (xbest, fbest, trace, evaluations)."""
    trace = []
    d = rx - lx
    c1, c2 = lx + (1 - PHI) * d, rx - (1 - PHI) * d
    f1, f2 = f(c1), f(c2)
    evals = 2
    while True:
        step = {"lx": lx, "rx": rx, "c1": c1, "c2": c2, "f1": f1, "f2": f2}
        if f1 < f2:
            rx, c2, f2 = c2, c1, f1
            step["keep"] = "left"
            best, fbest = c2, f2
            if rx - lx < width:
                trace.append({**step, "new_lx": lx, "new_rx": rx, "xbest": best, "fbest": fbest})
                return best, fbest, trace, evals
            c1 = lx + (1 - PHI) * (rx - lx)
            f1 = f(c1)
        else:
            lx, c1, f1 = c1, c2, f2
            step["keep"] = "right"
            best, fbest = c1, f1
            if rx - lx < width:
                trace.append({**step, "new_lx": lx, "new_rx": rx, "xbest": best, "fbest": fbest})
                return best, fbest, trace, evals
            c2 = rx - (1 - PHI) * (rx - lx)
            f2 = f(c2)
        evals += 1
        step.update(new_lx=lx, new_rx=rx, xbest=best, fbest=fbest)
        trace.append(step)


def golden_lecture(f, lx=-3.0, rx=3.0, eps=0.01):
    """Golden ratio search with the lecture's stopping rule (slide "Golden ratio / 9"): stop when
    |x_best - x_new| < eps, i.e. when the two inner points are closer than eps (owner's choice, Q9, 2026-12-04).
    The kept probe's value is stored, so each step evaluates only the new probe. Returns
    (xbest, fbest, trace, evaluations); trace[k] has the bracket after step k and the best point so far."""
    trace = []
    d = rx - lx
    c1, c2 = lx + (1 - PHI) * d, rx - (1 - PHI) * d
    f1, f2 = f(c1), f(c2)
    evals = 2
    while True:
        step = {"lx": lx, "rx": rx, "c1": c1, "c2": c2, "f1": f1, "f2": f2}
        if f1 < f2:
            rx, c2, f2 = c2, c1, f1
            c1 = lx + (1 - PHI) * (rx - lx)
            f1 = f(c1)
            step["keep"] = "left"
        else:
            lx, c1, f1 = c1, c2, f2
            c2 = rx - (1 - PHI) * (rx - lx)
            f2 = f(c2)
            step["keep"] = "right"
        evals += 1
        best, fbest = (c1, f1) if f1 < f2 else (c2, f2)
        step.update(new_lx=lx, new_rx=rx, xbest=best, fbest=fbest, gap=abs(c2 - c1), new_c1=c1, new_c2=c2)
        trace.append(step)
        if abs(c2 - c1) < eps:
            return best, fbest, trace, evals


def optimize_trace():
    """The points R's optimize() evaluated on f(theta_1, 2) over [-3, 3] with tol = 0.01, in order (written by
    tools/non_essential/optim_sheet5_data.R): array of (theta_1, f)."""
    d = np.loadtxt(DATA / "optim_sheet5_optimize_trace.csv", delimiter=",", skiprows=1)
    return d[:, 1:]


def line_min(theta, k, lo=-np.inf, hi=np.inf):
    """Exact minimiser of t -> svm_f(theta with coordinate k set to t) on [lo, hi]. Along one coordinate the
    objective is t^2 + const + sum_i max(0, a_i - b_i t): piecewise quadratic with breakpoints a_i / b_i, so the
    minimiser is a breakpoint, an interval end, or the vertex of the quadratic on one piece."""
    theta = np.asarray(theta, dtype=float)
    j = 1 - k
    a = 1 - Y5 * X5[:, j] * theta[j]
    b = Y5 * X5[:, k]
    nz = b != 0
    cand = list(a[nz] / b[nz]) + [v for v in (lo, hi) if np.isfinite(v)]
    knots = np.sort(np.unique(np.clip(cand, lo, hi)))
    edges = np.concatenate([[lo], knots, [hi]])
    for left, right in zip(edges[:-1], edges[1:]):
        mid = (left + right) / 2 if np.isfinite(left + right) else (right - 1 if np.isfinite(right) else left + 1)
        active = a - b * mid > 0
        vertex = b[active].sum() / 2          # derivative 2t - sum_active b_i = 0
        if left <= vertex <= right:
            cand.append(vertex)
    cand = np.clip(np.array(cand), lo, hi)

    def g(t):
        th = theta.copy()
        th[k] = t
        return svm_f(th)
    vals = [g(t) for t in cand]
    i = int(np.argmin(vals))
    return float(cand[i]), float(vals[i])


def coordinate_exact(searches=30, start=(0.0, 0.0)):
    """Coordinate descent with exact line searches (theta_1 first), as a reference path: the points after each
    search, the start included, with f there."""
    th = np.array(start, dtype=float)
    path = [(th[0], th[1], svm_f(th))]
    for i in range(searches):
        k = i % 2
        th[k], fv = line_min(th, k)
        path.append((th[0], th[1], fv))
    return path


def coordinate_golden(rounds=10, search=None):
    """Part (f): start at (0, 0), alternately minimise over theta_1 and theta_2 with a golden search on [-3, 3]
    (default: the solution's golden_ratio; search=golden_width for the repaired run). Returns the list of points
    after each round (the start included) and f there."""
    search = search or (lambda g: golden_ratio(g)[0])
    t1, t2 = 0.0, 0.0
    path = [(t1, t2, svm_f([t1, t2]))]
    for i in range(rounds):
        if i % 2 == 0:
            t1 = search(lambda t: svm_f([t, t2]))
        else:
            t2 = search(lambda t: svm_f([t1, t]))
        path.append((t1, t2, svm_f([t1, t2])))
    return path
