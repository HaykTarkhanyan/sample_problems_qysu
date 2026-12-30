"""Checks every number of the video "1, 2, 4, 8, 16, ..." (V3, Moser's circle problem) by counting, not by the formula alone.

Run from the repo root: python standalone_videos/circle_31/check_numbers.py        (~5 s)
"""
import ast
import logging
import re
import sys
from itertools import combinations
from math import comb
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[2]
(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(message)s", handlers=[
    logging.StreamHandler(sys.stdout), logging.FileHandler(ROOT / "logs" / "circle_31_check.log", mode="w", encoding="utf-8")])
log = logging.getLogger()
FAILED = []


def check(name, ok):
    log.info(f"{'ok  ' if ok else 'FAIL'} {name}")
    if not ok:
        FAILED.append(name)


def f(n):
    return 1 + comb(n, 2) + comb(n, 4)


def cut(polys, a, b):
    """Every convex polygon the line ab passes through becomes two."""
    out, d = [], b - a
    for p in polys:
        s = d[0] * (p[:, 1] - a[1]) - d[1] * (p[:, 0] - a[0])
        s[np.abs(s) < 1e-9] = 0
        if s.max() <= 0 or s.min() >= 0:
            out.append(p)
            continue
        for sign in (1, -1):
            keep = []
            for i in range(len(p)):
                j = (i + 1) % len(p)
                if s[i] * sign >= 0:
                    keep.append(p[i])
                if s[i] * s[j] < 0:
                    keep.append(p[i] + (p[j] - p[i]) * s[i] / (s[i] - s[j]))
            out.append(np.array(keep))
    return out


def area(p):
    x, y = p[:, 0], p[:, 1]
    return abs(x @ np.roll(y, -1) - y @ np.roll(x, -1)) / 2


def pieces(angles):
    """The pieces of the disc, by really cutting it: the disc is a polygon that has the points among its corners."""
    t = np.unique(np.concatenate([np.asarray(angles) % 360, np.linspace(0, 360, 720, endpoint=False)]))
    disc = np.column_stack([np.cos(np.deg2rad(t)), np.sin(np.deg2rad(t))])
    pts = [np.array([np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a))]) for a in angles]
    polys = [disc]
    for a, b in combinations(pts, 2):
        polys = cut(polys, a, b)
    return [p for p in polys if area(p) > 1e-9]


def crossings(angles):
    """Crossings inside, by solving every pair of lines."""
    pts = [np.array([np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a))]) for a in angles]
    found = []
    for (a, b), (c, d) in combinations(list(combinations(range(len(pts)), 2)), 2):
        if len({a, b, c, d}) < 4:
            continue
        m = np.column_stack([pts[b] - pts[a], pts[c] - pts[d]])
        if abs(np.linalg.det(m)) < 1e-12:
            continue
        s, t = np.linalg.solve(m, pts[c] - pts[a])
        if 1e-9 < s < 1 - 1e-9 and 1e-9 < t < 1 - 1e-9:
            found.append(pts[a] + s * (pts[b] - pts[a]))
    return found


rng = np.random.default_rng(509)


def spread_points(n, gap=3.0):
    """Random points at least `gap` degrees apart. The disc is cut as a 720-sided polygon, so two points 0.05 degrees apart (it
    happened with this seed) lose the sliver between them: 14 pieces counted instead of 16, a limit of the measuring, not of the rule."""
    while True:
        ang = np.sort(rng.uniform(0, 360, n))
        if n == 1 or np.diff(np.append(ang, ang[0] + 360)).min() >= gap:
            return ang


check("the first numbers are 1, 2, 4, 8, 16, 31, 57", [f(n) for n in range(1, 8)] == [1, 2, 4, 8, 16, 31, 57])
for n in range(1, 9):
    for _ in range(3):
        ang = spread_points(n)
        got, x = len(pieces(ang)), len(crossings(ang))
        if got != f(n) or x != comb(n, 4):
            check(f"{n} random points: cut {got}, formula {f(n)}; crossings {x}, C(n,4) = {comb(n, 4)}", False)
            break
    else:
        check(f"{n} points, 3 random pictures really cut: {f(n)} pieces, {comb(n, 2)} lines, {comb(n, 4)} crossings", True)
regular = pieces([0, 60, 120, 180, 240, 300])
check(f"regular hexagon: {len(regular)} pieces (three lines through the centre, one piece lost)", len(regular) == 30)
hexagon = crossings([0, 60, 120, 180, 240, 300])
spots = {tuple(np.round(p, 6) + 0.0) for p in hexagon}
check(f"regular hexagon: {len(hexagon)} pairs of lines cross in {len(spots)} different places", (len(hexagon), len(spots)) == (15, 13))
scene = (ROOT / "animations/scenes/_circle.py").read_text(encoding="utf-8")
SIX, SIX_B, REGULAR = (np.array(ast.literal_eval(re.search(rf"^{k} = (\[.*?\])", scene, re.M).group(1))) for k in ("SIX", "SIX_B", "REGULAR"))
for n in range(1, 7):
    x = crossings(SIX[:n])
    check(f"the video's first {n} points: {f(n)} pieces, {len(x)} crossings, all in different places",
          len(pieces(SIX[:n])) == f(n) and len({tuple(np.round(p, 4) + 0.0) for p in x}) == len(x) == comb(n, 4))
for name, a, b, steps in (("SIX to SIX_B", SIX, SIX_B, np.linspace(0, 1, 21)), ("SIX_B to regular", SIX_B, REGULAR, np.linspace(0, 0.95, 20))):
    turn = (b - a + 180) % 360 - 180
    check(f"the glide {name}: always 31 pieces", all(len(pieces(a + s * turn)) == 31 for s in steps))
check("the glide ends in a regular hexagon: 30 pieces", len(pieces(REGULAR)) == 30)
check("one point: 5 lines of 15 and 10 crossings of 15 use it", comb(5, 1) + comb(5, 2) == 5 + 10 == 15 and comb(5, 3) + comb(5, 4) == 10 + 5 == 15)
check("4 points: 1 + 6 + 1 = 8", 1 + comb(4, 2) + comb(4, 4) == 8)
check("6 points: 6 * 5 / 2 = 15 lines, 15 crossings, 1 + 15 + 15 = 31", comb(6, 2) == 6 * 5 // 2 == 15 and comb(6, 4) == 15 and f(6) == 31)
check("choosing 4 of 6 is leaving out 2 of 6", comb(6, 4) == comb(6, 2))
check("first five numbers of row n - 1 of Pascal's triangle add up to the pieces, n = 1..200",
      all(sum(comb(n - 1, k) for k in range(5)) == f(n) for n in range(1, 201)))
check("Pascal: C(n,2) = C(n-1,1) + C(n-1,2) and C(n,4) = C(n-1,3) + C(n-1,4), n = 1..200",
      all(comb(n, 2) == comb(n - 1, 1) + comb(n - 1, 2) and comb(n, 4) == comb(n - 1, 3) + comb(n - 1, 4) for n in range(2, 201)))
check("row 5 is 1 5 10 10 5 1: 32 without the last 1 is 31", [comb(5, k) for k in range(6)] == [1, 5, 10, 10, 5, 1])
check("row 6 is 1 6 15 20 15 6 1: 64 - 6 - 1 = 57", [comb(6, k) for k in range(7)] == [1, 6, 15, 20, 15, 6, 1] and 64 - 7 == f(7))
check("row 9 is 1 9 36 84 126 126 84 36 9 1: the first five are half of 512, 256 pieces with 10 points",
      [comb(9, k) for k in range(5)] == [1, 9, 36, 84, 126] and 1 + 9 + 36 + 84 + 126 == 256 == f(10) and 2 ** 9 == 512)
pow2 = [n for n in range(1, 1_000_001) if (v := 1 + n * (n - 1) // 2 + n * (n - 1) * (n - 2) * (n - 3) // 24) & (v - 1) == 0]
check(f"powers of two up to a million points: n = {pow2}", pow2 == [1, 2, 3, 4, 5, 10])
check("pizza, straight cuts: 1 + n + C(n,2) = 2, 4, 7, 11, 16", [1 + n + comb(n, 2) for n in range(1, 6)] == [2, 4, 7, 11, 16])
log.info(f"\n{'ALL PASSED' if not FAILED else f'{len(FAILED)} FAILED: {FAILED}'}")
sys.exit(bool(FAILED))
