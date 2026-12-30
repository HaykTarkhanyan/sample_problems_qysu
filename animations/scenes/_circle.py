"""Points on a circle, all lines between them, the pieces and the crossings (helpers of circle_31_narrated.py; plan:
standalone_videos/circle_31/PLAN.md).

`pieces()` really cuts the disc, so every number on the screen is counted from the picture and never typed in. `Chords` is the
picture itself: ring, tinted pieces, lines, crossings, points, numbers in the pieces; `glide()` moves the points and rebuilds it.
"""
from itertools import combinations

import numpy as np
from manim import Circle, Dot, Line, VGroup, VMobject

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, tex  # noqa: F401

# Six points whose smallest piece is as large as possible (inradius 0.053 of the radius; searched with seed 509). The first five are
# used alone in the small cases, in this order, so that each new point lands in a free part of the circle.
SIX = [113.2, 306.8, 235.0, 0.6, 181.6, 59.7]
SIX_B = [128.8, 296.1, 243.5, -15.6, 200.3, 80.1]        # another ordinary position, for the glide in `doubt`: no piece vanishes on the way
REGULAR = [120.0, 300.0, 240.0, 0.0, 180.0, 60.0]          # three lines through the centre
TINTS = (0.13, 0.24, 0.35, 0.46)


def unit(a):
    return np.array([np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a))])


def _cut(polys, a, b):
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


def pieces(angles, pairs=None):
    """The pieces of the unit disc after cutting along the given pairs of points (default: all pairs)."""
    t = np.unique(np.concatenate([np.asarray(angles, dtype=float) % 360, np.linspace(0, 360, 180, endpoint=False)]))
    polys = [np.column_stack([np.cos(np.deg2rad(t)), np.sin(np.deg2rad(t))])]
    for i, j in (combinations(range(len(angles)), 2) if pairs is None else pairs):
        polys = _cut(polys, unit(angles[i]), unit(angles[j]))
    return [p for p in polys if area(p) > 1e-7]


def heart(p):
    """The centre and radius of the largest circle inside a convex piece: the place for its number."""
    q = np.roll(p, -1, 0)
    d = q - p
    length = np.hypot(*d.T)
    k = length > 1e-9
    p0, d, length = p[k], d[k], length[k]
    n = np.column_stack([-d[:, 1], d[:, 0]]) / length[:, None]
    c = p.mean(0)
    if ((c - p0) * n).sum() < 0:
        n = -n
    r, step = ((c - p0) * n).sum(1).min(), 0.1
    while step > 5e-4:
        for a in np.arange(0, 2 * np.pi, np.pi / 4):
            c2 = c + step * np.array([np.cos(a), np.sin(a)])
            r2 = ((c2 - p0) * n).sum(1).min()
            if r2 > r:
                c, r = c2, r2
                break
        else:
            step /= 2
    return c, r


def cross(angles, ab, cd):
    """The crossing of two lines inside the disc, or None."""
    a, b, c, d = (unit(angles[i]) for i in (*ab, *cd))
    if len({*ab, *cd}) < 4:
        return None
    m = np.column_stack([b - a, c - d])
    if abs(np.linalg.det(m)) < 1e-9:
        return None
    s, t = np.linalg.solve(m, c - a)
    return a + s * (b - a) if 0 < s < 1 and 0 < t < 1 else None


def tints(polys):
    """A tint number for every piece, two pieces with a common side never the same."""
    sides = []
    for p in polys:
        q = np.roll(p, -1, 0)
        sides.append([(p[i], q[i]) for i in range(len(p)) if np.hypot(*(q[i] - p[i])) > 0.02])

    def touch(i, j):
        for a, b in sides[i]:
            u = (b - a) / np.hypot(*(b - a))
            n = np.array([-u[1], u[0]])
            for c, d in sides[j]:
                if abs((c - a) @ n) < 1e-6 and abs((d - a) @ n) < 1e-6:
                    lo, hi = sorted(((c - a) @ u, (d - a) @ u))
                    if min(hi, (b - a) @ u) - max(lo, 0) > 0.01:
                        return True
        return False

    out = []
    for i in range(len(polys)):
        used = {out[j] for j in range(i) if touch(i, j)}
        out.append(next(k for k in range(len(TINTS) + 4) if k not in used) % len(TINTS))
    return out


class Chords(VGroup):
    """The circle picture at `centre` with `radius`. Parts: ring, faces (pieces), lines {(i, j): Line}, dots."""

    def __init__(self, angles, centre=(-3.5, -0.45), radius=2.75, pairs=None, dot=0.085, width=2.6, line_color=BLUE):
        super().__init__()
        self.angles = [float(a) for a in angles]
        self.c, self.r = np.array([centre[0], centre[1], 0.0]), radius
        self.pairs = list(combinations(range(len(angles)), 2)) if pairs is None else list(pairs)
        self.dot_r, self.w, self.line_color = dot, width, line_color
        self.ring = Circle(radius=radius, color=INK, stroke_width=3).move_to(self.c)
        self._build()

    def at(self, xy):
        return self.c + self.r * np.array([xy[0], xy[1], 0.0])

    def pt(self, i):
        return self.at(unit(self.angles[i]))

    def _build(self):
        self.polys = pieces(self.angles, self.pairs)
        self.hearts = [heart(p) for p in self.polys]
        # numbered from the outside in, round the circle; the small piece in the middle comes last
        order = sorted(range(len(self.polys)), key=lambda k: (-round(np.hypot(*self.hearts[k][0]) * 5),
                                                              -np.arctan2(*self.hearts[k][0][::-1])))
        self.polys, self.hearts = [self.polys[k] for k in order], [self.hearts[k] for k in order]
        self.faces = VGroup(*[self.face(k, BLUE, TINTS[t]) for k, t in enumerate(tints(self.polys))])
        self.lines = {(i, j): self.line(i, j) for i, j in self.pairs}
        self.line_group = VGroup(*self.lines.values())
        self.dots = VGroup(*[Dot(self.pt(i), radius=self.dot_r, color=INK) for i in range(len(self.angles))])
        self.dots.set_z_index(4)
        self.line_group.set_z_index(2)
        self.ring.set_z_index(3)

    def face(self, k, color=BLUE, opacity=0.3):
        m = VMobject(stroke_width=0, fill_color=color, fill_opacity=opacity)
        m.set_points_as_corners([self.at(q) for q in [*self.polys[k], self.polys[k][0]]])
        return m

    def line(self, i, j, color=None, width=None):
        return Line(self.pt(i), self.pt(j), color=color or self.line_color, stroke_width=width or self.w)

    def number(self, k, color=INK, size=None):
        c, r = self.hearts[k]
        m = tex(rf"\mathbf{{{k + 1}}}", size or (46 if len(self.polys) <= 8 else 38 if len(self.polys) <= 16 else 32), color)
        room = 1.25 * r * self.r                            # the number's half diagonal stays inside the largest circle
        m.scale(min(1.0, room / (np.hypot(m.width, m.height) / 2 + 0.03)))
        return m.move_to(self.at(c)).set_z_index(5)

    def numbers(self, color=INK):
        return VGroup(*[self.number(k, color) for k in range(len(self.polys))])

    def crossings(self):
        """{((a, b), (c, d)): point} for the drawn lines."""
        out = {}
        for ab, cd in combinations(self.pairs, 2):
            x = cross(self.angles, ab, cd)
            if x is not None:
                out[ab, cd] = self.at(x)
        return out

    def x_dot(self, p, r=0.085, color=ORANGE):
        return Dot(p, radius=r, color=color).set_z_index(5)

    def everything(self, faces=True):
        return VGroup(*([self.faces] if faces else []), self.line_group, self.ring, self.dots)


def side_key(p, angles):
    """Which side of every line a piece lies on: the piece's name while the points glide."""
    c, out = p.mean(0), []
    for i, j in combinations(range(len(angles)), 2):
        a, b = unit(angles[i]), unit(angles[j])
        out.append((b - a)[0] * (c - a)[1] - (b - a)[1] * (c - a)[0] > 0)
    return tuple(out)


class Glide:
    """The picture while its points move from `start` to `end`: every piece keeps its tint, the middle one can be red."""

    def __init__(self, pic, start, end, red_middle=False):
        self.pic, self.red = pic, red_middle
        self.a = np.array(start, dtype=float)
        self.d = (np.array(end, dtype=float) - self.a + 180) % 360 - 180
        first = Chords(SIX, centre=pic.c[:2], radius=pic.r)
        self.tint = {side_key(p, SIX): t for p, t in zip(first.polys, tints(first.polys))}
        self.middle = side_key(first.polys[-1], SIX)

    def angles(self, s):
        return self.a + s * self.d

    def picture(self, s):
        ang = self.angles(s)
        faces = VGroup()
        for p in pieces(ang):
            key = side_key(p, ang)
            red = self.red and key == self.middle
            m = VMobject(stroke_width=0, fill_color=RED if red else BLUE, fill_opacity=0.9 if red else TINTS[self.tint[key]])
            faces.add(m.set_points_as_corners([self.pic.at(q) for q in [*p, p[0]]]))
        pts = [self.pic.at(unit(a)) for a in ang]
        lines = VGroup(*[Line(pts[i], pts[j], color=BLUE, stroke_width=self.pic.w) for i, j in combinations(range(6), 2)])
        dots = VGroup(*[Dot(p, radius=self.pic.dot_r, color=INK) for p in pts])
        return VGroup(faces, lines.set_z_index(2), dots.set_z_index(4))
