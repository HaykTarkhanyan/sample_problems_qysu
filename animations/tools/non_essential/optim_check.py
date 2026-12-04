"""Check the Python port of the sheet 5 searches (scenes/_optim.py) against the results printed in the sheet's
official solution, compute the exact references and the repaired runs the videos compare with, and print every
number the videos use. Raises on any mismatch.

Run from animations/ (about 3 s):
    uv run python tools/non_essential/optim_check.py
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, str(Path(__file__).resolve().parents[1].parent / "scenes"))

from _optim import (X5, Y5, brent, coordinate_exact, coordinate_golden, golden_lecture, golden_ratio,  # noqa: E402
                    golden_width, line_min, optimize_trace, svm_f)

ft1 = lambda t: svm_f([t, 2.0])  # noqa: E731

xg, fg, tg = golden_ratio(ft1)
xb, fb, tb = brent(ft1)
path = coordinate_golden()

expected = [("golden ratio x", xg, -2.45898), ("golden ratio f", fg, 29.91294),
            ("brent x", xb, -2.409456), ("brent f", fb, 29.903281),
            ("CD round 1 t1", path[1][0], -1.583592), ("CD round 1 f", path[1][2], 37.878640),
            ("CD round 2 t2", path[2][1], 1.583592), ("CD round 2 f", path[2][2], 32.490253),
            ("CD round 3 t1", path[3][0], -2.124612), ("CD final f", path[-1][2], 29.742862)]
for name, got, want in expected:
    ok = abs(got - want) < 5e-6
    print(f"{'ok ' if ok else 'BAD'} {name}: {got:.6f} (sheet {want})")
    if not ok:
        raise SystemExit(f"mismatch in {name}")

# exact references: the slice is piecewise quadratic (line_min enumerates its pieces); the 2D minimum by exact
# coordinate descent, confirmed by the slack-variable quadratic program
ts, fs = line_min([0.0, 2.0], 0, -3.0, 3.0)
ref = coordinate_exact(200)[-1]
n = len(Y5)
qp = minimize(lambda z: z[0] ** 2 + z[1] ** 2 + z[2:].sum(),
              np.concatenate([[-2.0, 1.6], np.maximum(1 - Y5 * (X5 @ np.array([-2.0, 1.6])), 0)]),
              constraints=[{"type": "ineq", "fun": lambda z: z[2:] - (1 - Y5 * (X5 @ z[:2]))},
                           {"type": "ineq", "fun": lambda z: z[2:]}], method="SLSQP",
              options={"ftol": 1e-14, "maxiter": 1000})
if np.hypot(qp.x[0] - ref[0], qp.x[1] - ref[1]) > 1e-6:
    raise SystemExit(f"exact CD {ref[:2]} and QP {qp.x[:2]} disagree")
print(f"\nslice minimiser on [-3, 3]: {ts:.9f}, f = {fs:.9f}")
print(f"2D minimiser: ({ref[0]:.9f}, {ref[1]:.9f}), f = {ref[2]:.9f} (exact CD = QP)")
print(f"errors: golden {abs(xg - ts):.6f}, brent {abs(xb - ts):.6f}")

print(f"\nofficial golden ratio: {len(tg)} steps, {2 * len(tg)} calls")
for k, s in enumerate(tg):
    print(f"  {k + 1}: [{s['lx']:.4f}, {s['rx']:.4f}] c1={s['c1']:.4f} f1={s['f1']:.4f} c2={s['c2']:.4f} "
          f"f2={s['f2']:.4f} keep {s['keep']} -> best {s['xbest']:.4f}, bracket width {s['new_rx'] - s['new_lx']:.4f}")
xl, fl, tl, el = golden_lecture(ft1)
print(f"repaired golden, lecture rule |x_best - x_new| < 0.01 (used in the videos): {len(tl)} steps, {el} "
      f"evaluations, x = {xl:.6f}, f = {fl:.6f}, error {abs(xl - ts):.6f}, final bracket "
      f"[{tl[-1]['new_lx']:.4f}, {tl[-1]['new_rx']:.4f}]")
xw, fw, tw, ew = golden_width(ft1)
print(f"for reference, stop at bracket width < 0.01: {len(tw)} steps, {ew} evaluations, x = {xw:.6f}, "
      f"error {abs(xw - ts):.6f}")

print(f"\nofficial simplified Brent: {len(tb)} iterations")
for k, s in enumerate(tb):
    extra = ""
    if s["kind"] == "parabola":
        a, b, c = s["abc"]
        v = s["vertex"]
        extra = f" vertex={v:.6f} model={a * v * v + b * v + c:.6f} actual={ft1(v):.6f} a={a:.4f}"
    print(f"  {k + 1}: {s['kind']} [{s['lx']:.4f}, {s['rx']:.4f}]{extra} -> best {s['xbest']:.6f} f={s['fbest']:.6f}")
ot = optimize_trace()
xo = ot[np.argmin(ot[:, 1]), 0]
print(f"R optimize(): {len(ot)} calls, {len(np.unique(ot[:, 0]))} distinct points, x = {xo:.6f}, "
      f"error {abs(xo - ts):.6f}")

print("\nofficial coordinate-wise golden ratio:")
for k, p in enumerate(path):
    print(f"  {k}: ({p[0]:.6f}, {p[1]:.6f}) f={p[2]:.6f}")
pw = coordinate_golden(search=lambda g: golden_lecture(g)[0])
print("coordinate-wise repaired golden (lecture rule), 10 searches:")
for k, p in enumerate(pw):
    print(f"  {k}: ({p[0]:.6f}, {p[1]:.6f}) f={p[2]:.6f}")
pe = coordinate_exact(30)
print("exact coordinate descent:")
for k in (1, 2, 3, 4, 10, 20, 25, 30):
    p = pe[k]
    print(f"  {k}: ({p[0]:.6f}, {p[1]:.6f}) f={p[2]:.6f} dist {np.hypot(p[0] - ref[0], p[1] - ref[1]):.6f}")
lens = [np.hypot(pe[i + 1][0] - pe[i][0], pe[i + 1][1] - pe[i][1]) for i in range(12)]
print("  move lengths:", " ".join(f"{v:.4f}" for v in lens))
m = Y5 * (X5 @ np.array(ref[:2]))
# two points lie exactly on the margin (in floating point one is 0.9999999999999979): compare with a tolerance
on = np.isclose(m, 1.0, rtol=0, atol=1e-9)
print(f"\nat the 2D minimiser: {int((m < 1 - 1e-9).sum())} points with margin < 1, {int(on.sum())} on the margin, "
      f"{int((m > 1 + 1e-9).sum())} above, {int((m < 0).sum())} misclassified")
