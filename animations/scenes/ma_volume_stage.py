"""Drawing layer of "how many cups of water fill the bowl" (math_analysis/active_videos/volume/PLAN.md, script version 2).

A `Board` holds everything that has a shape: bowl, cup, half ball, cylinder, sections, layers, turning triangles, crossed cylinders.
A picture is a function of the scene's time: numbers that move are `Track`s (`body.level.go(0.4, 2.0)`), opacities are Items
(show(), hide(), to(0.3), now()). A `Place` is a point of the table with a unit; its bodies are given in book coordinates.

Parallel projection. For round bodies on a vertical axis only one number counts, `board.c`: a horizontal circle of radius r is seen as an ellipse
r wide and c r high, heights are drawn sqrt(1 - c²) long. c = 0 is the view from the side, c = 1 the view from above. Convex bodies are drawn as
the convex hull of their projected points, so every outline is exact for any c. The crossed cylinders have their own two angles.

Volumes are in units of pi (radius 1): cup 1/3, bowl 2/3, cylinder 1. Water: one volume decides both levels.

Shapes are bare numbers copied into a fixed pool of manim objects, see _learnings/2026-12-22-2001_swapped-submobjects-leave-ghosts.md; shapes and
strokes as in the other analysis videos (first written for scenes/evidence_stage.py).

Self-check (from animations/, about 3 s, no render): python scenes/ma_volume_stage.py
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import CapStyleType, LineJointType, MathTex, ValueTracker, VMobject  # noqa: E402

from _la3d import (  # noqa: E402,F401  (re-exported for the scene file)
    BG, BLUE, INK, MUTED, ORANGE, RED, Glyphs, Item, Pool, View, _call, _Raw, _rgb, fit, label, number_text, tex,
)
from skew_lines_stage import Film as VoiceFilm, LiveNumber, Track, smooth  # noqa: E402,F401

C0 = float(np.cos(np.radians(72)))                                   # the eye is 18 degrees above the horizon
CUP, BOWL, CYLINDER = 1 / 3, 2 / 3, 1.0                              # volumes in units of pi
NONE = np.zeros((1, 4))
ROUND, BUTT = CapStyleType.ROUND, CapStyleType.BUTT


# ---------------------------------------------------------------- the numbers of the bodies

_D = np.linspace(0, 1, 2001)
_HELD = _D**2 * (3 - _D) / 3                                         # what the bowl holds up to the depth d


def bowl_depth(v):
    """Depth of the water when the bowl holds the volume v (0 to 2/3)."""
    return float(np.interp(v, _HELD, _D))


def cup_level(v):
    """Level (= radius) of the water when the cup holds the volume v (0 to 1/3)."""
    return float(np.clip(3 * v, 0, 1)) ** (1 / 3)


def r_ball(z):
    return float(np.sqrt(max(1 - z * z, 0.0)))


def area(z):
    """Area of both sections at height z, in units of pi."""
    return max(1 - z * z, 0.0)


# ---------------------------------------------------------------- shapes

class Shape:
    """One shape as bare numbers. `soft` shapes may run behind words, the layout check skips them."""
    background_stroke_rgbas, background_stroke_width = NONE, 0

    def __init__(self, points, fill=NONE, stroke=NONE, width=0.0, cap=BUTT, soft=True):
        self.points, self.fill_rgbas, self.stroke_rgbas = points, np.atleast_2d(fill), np.atleast_2d(stroke)
        self.stroke_width, self.cap_style, self.layout_ok = width, cap, soft
        self.joint_type = LineJointType.ROUND

    def family_members_with_points(self):
        return [self]


class Ink(VMobject):
    layout_ok = True


class InkPool(Pool):
    STYLE = Pool.STYLE + ("layout_ok", "cap_style", "joint_type")

    def __init__(self, n):
        super().__init__(0)
        self.reserve(n)

    def reserve(self, n):
        self.add(*[Ink() for _ in range(n - len(self.submobjects))])


_STEPS = np.array([0, 1 / 3, 2 / 3, 1])[:, None]


def path(xy, closed=False):
    """The points of a manim path (cubic pieces) through the screen points xy (n, 2)."""
    xy = np.asarray(xy, float)[:, :2]
    if closed:
        xy = np.concatenate([xy, xy[:1]])
    a, b = xy[:-1, None], xy[1:, None]
    out = np.zeros((4 * (len(xy) - 1), 3))
    out[:, :2] = (a + _STEPS * (b - a)).reshape(-1, 2)
    return out


def rgba(color, alpha):
    return np.array([*(_rgb(color) if isinstance(color, str) else color), min(max(float(alpha), 0.0), 1.0)])


def mix(a, b, k):
    return tuple((1 - k) * np.array(_rgb(a)) + k * np.array(_rgb(b)))


def polygon(xy, color, alpha):
    return Shape(path(xy, closed=True), fill=rgba(color, alpha))


def stroke(xy, color, width, alpha=1.0, cap=ROUND, closed=False):
    return Shape(path(xy, closed), stroke=rgba(color, alpha), width=width, cap=cap)


LINE_GLOW = ((9, .014), (7, .022), (5.4, .030), (4.1, .042), (3.0, .058), (2.1, .085))


def glowing(xy, color, width, alpha=1.0, glow=1.0, closed=False):
    pts = path(xy, closed)
    out = [Shape(pts, stroke=rgba(color, alpha * glow * g), width=width * m, cap=ROUND) for m, g in LINE_GLOW] if glow > 0.01 else []
    return [*out, Shape(pts, stroke=rgba(color, alpha), width=width, cap=ROUND)]


_T = np.linspace(0, 2 * np.pi, 41)
_ROUND = np.column_stack([np.cos(_T), np.sin(_T)])
_BIG = np.column_stack([np.cos(np.linspace(0, 2 * np.pi, 181)), np.sin(np.linspace(0, 2 * np.pi, 181))])      # for circles as large as a body


def dot(c, r, color, alpha):
    return Shape(path(np.asarray(c)[:2] + r * _ROUND), fill=rgba(color, alpha))


def spark(c, color, alpha=1.0, r=0.075):
    return [*[dot(c, r * m, color, alpha * g) for m, g in ((4.2, .035), (3.2, .05), (2.4, .08), (1.7, .13))], dot(c, r, color, alpha)]


def hull(pts):
    """Convex hull of screen points, counter-clockwise."""
    p = np.unique(np.round(np.asarray(pts, float)[:, :2], 7), axis=0)
    if len(p) < 3:
        return p

    def half(rows):
        out = []
        for q in rows:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (q[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (q[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(q)
        return out[:-1]
    rows = p.tolist()
    return np.array(half(rows) + half(rows[::-1]))


def washer(outer, inner):
    """A polygon with a hole: the outer ring, then the inner one backwards."""
    return np.concatenate([outer, outer[:1], inner[:1], inner[::-1], inner[-1:], outer[:1]])


# ---------------------------------------------------------------- the board

TABLE, BACK, SHEET, SECTION, BODY, LINES, TOP = range(7)


class Board:
    def __init__(self, scene, pool=700):
        self.scene, self.items = scene, []
        self.c = Track(scene, C0)
        self.mob = InkPool(pool)
        self.mob.add_updater(lambda m: m.draw(self.shapes()))
        scene.add(self.mob)

    def add(self, build, band=BODY):
        item = Item(self, build)
        item.band = band
        self.items.append(item)
        return item

    def shapes(self):
        out = [[] for _ in range(TOP + 1)]
        for i in self.items:
            a = i.op.get_value()
            if a > 0.004:
                out[i.band] += i.build(a, i.grown.get_value())
        return [s for band in out for s in band]

    # ---- simple things; points are screen points, as callables
    def seg(self, p, q, color=INK, width=4.0, glow=0.0, dashes=0, band=LINES, alpha=1.0):
        gp, gq = _call(p), _call(q)

        def build(a, g):
            u, v = gp()[:2], gq()[:2]
            v = u + g * (v - u)
            if g < 1e-3 or np.hypot(*(v - u)) < 1e-4:
                return []
            if not dashes:
                return glowing(np.array([u, v]), color, width, a * alpha, glow)
            s = np.linspace(0, 1, 2 * dashes)
            return [stroke(np.array([u + s[2 * i] * (v - u), u + s[2 * i + 1] * (v - u)]), color, width, a * alpha, BUTT) for i in range(dashes)]
        return self.add(build, band)

    def line(self, points, color=INK, width=4.0, glow=0.0, band=LINES, alpha=1.0, closed=False):
        """A line through points() (n, 2), drawn from its first point (grow)."""
        def build(a, g):
            X = np.asarray(points())
            if len(X) < 2 or g < 1e-3:
                return []
            if g < 1:
                X = X[:max(2, int(round(g * (len(X) - 1))) + 1)]
            return glowing(X, color, width, a * alpha, glow, closed and g >= 1)
        return self.add(build, band)

    def measure(self, p, q, color=INK, width=3.0, tip=0.15):
        """An arrow with two heads."""
        gp, gq = _call(p), _call(q)

        def build(a, g):
            u, v = gp()[:2], gq()[:2]
            m = (u + v) / 2
            u, v = m + g * (u - m), m + g * (v - m)
            size = np.hypot(*(v - u))
            if size < 0.05:
                return []
            d = (v - u) / size
            n, h = np.array([-d[1], d[0]]), min(tip, 0.4 * size)
            return [stroke(np.array([u + 0.7 * h * d, v - 0.7 * h * d]), color, width, a, BUTT),
                    *[polygon(np.array([e, e + k * h * d + 0.42 * h * n, e + k * h * d - 0.42 * h * n]), color, a) for e, k in ((u, 1), (v, -1))]]
        return self.add(build, LINES)

    def spot(self, p, color=INK, r=0.075, band=TOP):
        gp = _call(p)
        return self.add(lambda a, _: spark(gp(), color, a, r), band)

    def flash(self, points, color=INK, width=5.0, seconds=1.2):
        """A closed or open line lights up once and goes out."""
        t0 = self.scene.renderer.time
        self.scene.moving(t0, t0 + seconds + 0.05)

        def build(a, _):
            x = (self.scene.renderer.time - t0) / seconds
            return glowing(points(), color, width, np.sin(np.pi * x) ** 1.5, 1.3) if 0 < x < 1 else []
        return self.add(build, TOP).now()

    def tag(self, mob, place, shift=(0.0, 0.0), follow=None):
        """Flat words beside a moving screen point; show(), hide(), to(); follow: a tracker whose opacity it shares."""
        get, off = _call(place), shift if callable(shift) else (lambda: shift)
        op = ValueTracker(0.0) if follow is None else follow
        base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in mob.get_family() if len(m.points)]

        def redo(m):
            a = op.get_value()
            if a > 0.003:
                m.move_to([*(np.asarray(get())[:2] + np.asarray(off())), 0.0])
            for part, fill, line in base:
                part.set_fill(opacity=fill * a)
                part.set_stroke(opacity=line * a)
        mob.add_updater(redo)
        mob.op = op
        mob.to = lambda v, **kw: op.animate(**kw).set_value(v)
        mob.show, mob.hide = (lambda **kw: mob.to(1.0, **kw)), (lambda **kw: mob.to(0.0, **kw))
        redo(mob)
        self.scene.add(mob)
        return mob


class Place:
    """A point of the screen with a unit: the middle of the bottom of a body. x, y, u are Tracks."""

    def __init__(self, board, x, y, u):
        self.board = board
        self.x, self.y, self.u = (Track(board.scene, v) for v in (x, y, u))

    def tall(self):
        return float(np.sqrt(max(1 - self.board.c() ** 2, 0.0)))

    def on(self, X):
        """Screen points of points (n, 3)."""
        X, u = np.asarray(X, float), self.u()
        return np.column_stack([self.x() + u * X[:, 0], self.y() + u * (self.board.c() * X[:, 1] + self.tall() * X[:, 2])])

    def at(self, X=0.0, Y=0.0, Z=0.0):
        return self.on([(X, Y, Z)])[0]

    def ell(self, r, z=0.0, a0=0.0, a1=360.0, n=None):
        """The circle of radius r at height z (or the arc from a0 to a1; 0 is right, 90 behind, 270 in front)."""
        t = np.radians(np.linspace(a0, a1, n or max(3, int(abs(a1 - a0) / 4) + 2)))
        return self.on(np.column_stack([r * np.cos(t), r * np.sin(t), np.full(len(t), z)]))

    def slab(self, r, z0, z1):
        """Outline of a cylinder."""
        return np.concatenate([self.ell(r, z1, 0, 180), self.ell(r, z0, 180, 360)])

    def go(self, seconds, delay=0.0, **to):
        for k, v in to.items():
            getattr(self, k).go(v, seconds, delay)


def body(outline, a, fill=0.075, color=INK, width=3.2, line=0.95):
    return [polygon(outline, color, fill * a), stroke(outline, color, width, line * a, closed=True)]


class HalfBall:
    """A half ball with its centre at the origin of the place. turn = 0: open side up (the bowl), 1: turned over, flat side down.
    Items: vessel (the bowl), solid, water; `v`: volume of the water."""

    def __init__(self, board, place):
        self.b, self.p = board, place
        self.turn, self.v = Track(board.scene, 0.0), Track(board.scene, 0.0)
        self.solid = board.add(self._solid)
        self.water = board.add(self._water)
        self.vessel = board.add(self._vessel)

    def shape(self):
        """(outline, flat side as seen, is the flat side seen, which of its points are near)"""
        c, s, a = self.b.c(), self.p.tall(), np.pi * self.turn()
        n = np.array([0.0, -np.sin(a), np.cos(a)])                   # out of the flat side; it turns towards us
        eye, m, ex = np.array([0.0, -s, c]), np.array([0.0, c, s]), np.array([1.0, 0.0, 0.0])
        t = np.linspace(0, 2 * np.pi, 121)[:, None]
        round_ = np.cos(t) * ex + np.sin(t) * m                      # the outline of the full ball
        round_ = round_[round_ @ n <= 1e-9]
        flat = np.cos(t) * ex + np.sin(t) * np.cross(n, ex)
        return hull(np.concatenate([self.p.on(round_), self.p.on(flat)])), self.p.on(flat), n @ eye > 1e-6, flat @ eye > -1e-9

    def _solid(self, a, _):
        out, flat, seen, near = self.shape()
        shapes = body(out, a, 0.10)
        if seen:
            return [*shapes, polygon(flat, INK, 0.10 * a), stroke(flat, INK, 2.8, 0.9 * a)]
        far = np.flatnonzero(~near)
        return [*shapes, stroke(flat[far[0]:far[-1] + 1], INK, 1.8, 0.30 * a)] if len(far) > 1 else shapes

    def _vessel(self, a, _):
        out, flat, _, _ = self.shape()
        return [stroke(out, INK, 5.0, a, closed=True), stroke(flat, INK, 3.4, a)]

    def _water(self, a, _):
        d = bowl_depth(self.v())
        if d < 0.012:
            return []
        z = d - 1.0
        r = r_ball(z)
        t = np.linspace(-1.0, z, 26)
        rest = np.concatenate([self.p.ell(r_ball(q), q, n=41) for q in t[1:]])
        top = self.p.ell(r, z)
        return [polygon(hull(rest), BLUE, 0.42 * a), polygon(top, BLUE, 0.40 * a), stroke(top, BLUE, 2.6, 0.95 * a)]


class Cone:
    """A cone on its tip, radius = height = 1. Items: vessel (the cup), solid, water; `v`: volume of the water, `lift`: how far it is raised."""

    def __init__(self, board, place):
        self.b, self.p = board, place
        self.v, self.lift = Track(board.scene, 0.0), Track(board.scene, 0.0)
        self.solid = board.add(lambda a, _: self._full(a, 0.16, 3.2, 2.8))
        self.water = board.add(self._water)
        self.vessel = board.add(lambda a, _: self._full(a, 0.0, 5.0, 3.4))

    def outline(self, h):
        z = self.lift()
        return hull(np.concatenate([self.p.ell(h, z + h), [self.p.at(0, 0, z)]])), self.p.ell(h, z + h)

    def _full(self, a, fill, w1, w2):
        out, top = self.outline(1.0)
        return [*([polygon(out, INK, fill * a)] if fill else []), stroke(out, INK, w1, a, closed=True), stroke(top, INK, w2, a)]

    def _water(self, a, _):
        h = cup_level(self.v())
        if h < 0.03:
            return []
        out, top = self.outline(h)
        return [polygon(out, BLUE, 0.42 * a), polygon(top, BLUE, 0.40 * a), stroke(top, BLUE, 2.6, 0.95 * a)]

    def tip(self):
        return self.p.at(0, 0, self.lift())


class Cylinder:
    """Radius 1, height 1. Items: solid, hollow (the lines of the cone that was taken out), water; `v`: volume of the water."""

    def __init__(self, board, place):
        self.b, self.p = board, place
        self.v = Track(board.scene, 0.0)
        self.back = board.add(lambda a, _: [stroke(self.p.ell(1, 0, 0, 180), INK, 1.8, 0.30 * a)], BACK)
        self.solid = board.add(lambda a, _: [*body(self.p.slab(1, 0, 1), a), stroke(self.p.ell(1, 1), INK, 2.8, 0.9 * a),
                                             *self._behind(a)])
        self.hollow = board.add(self._hollow)
        self.water = board.add(self._water)

    def _behind(self, a):
        return [stroke(self.p.ell(1, 0, 0, 180), INK, 1.8, 0.28 * a)]

    def _hollow(self, a, _):
        out = hull(np.concatenate([self.p.ell(1, 1), [self.p.at()]]))
        return [polygon(out, BG, 0.45 * a), polygon(out, INK, 0.05 * a), stroke(out, INK, 2.2, 0.55 * a, closed=True)]

    def _water(self, a, _):
        z = self.v()
        if z < 0.006:
            return []
        top = self.p.ell(1, z)
        return [polygon(self.p.slab(1, 0, z), BLUE, 0.42 * a), polygon(top, BLUE, 0.36 * a), stroke(top, BLUE, 2.6, 0.95 * a)]


def stream(board, start, end, flow):
    """A thin stream of water between two moving points while flow() > 0."""
    def build(a, _):
        k = float(np.clip(flow(), 0, 1))
        if k < 0.02:
            return []
        p, q = start(), end()
        return [stroke(np.array([p, q]), BLUE, 12 * k, 0.20 * a * k), stroke(np.array([p, q]), BLUE, 5.5 * k, 0.9 * a * k)]
    return board.add(build, BACK)


class Sheet:
    """The cutting plane: a pale sheet at the height z() of a place, from the screen x of `left` to `right` (Tracks)."""

    def __init__(self, board, place, z, left, right, deep=1.22, lean=0.26):
        self.b, self.p, self.z, self.deep, self.lean = board, place, z, deep, lean
        self.left, self.right = Track(board.scene, left), Track(board.scene, right)
        self.shine = Track(board.scene, 0.0)
        self.item = board.add(self._build, SHEET)

    def corners(self, z=None):
        y, d = self.p.at(0, 0, self.z() if z is None else z)[1], self.deep * self.p.u() * self.b.c()
        k = self.lean
        return np.array([[self.left() - k, y - d], [self.right() - k, y - d], [self.right() + k, y + d], [self.left() + k, y + d]])

    def _build(self, a, _):
        if self.right() - self.left() < 0.05:
            return []
        q, s = self.corners(), self.shine()
        return [polygon(q, MUTED, (0.15 + 0.12 * s) * a), stroke(q, MUTED, 2.0 + 1.5 * s, (0.60 + 0.35 * s) * a, closed=True)]


class Flat:
    """The section of a body: lies in it at first (k = 0), leaves it and turns towards us (k = 1): then it is seen from above, true to
    scale, at `home` with the unit `size`. outer(), inner(): its radii."""

    def __init__(self, board, place, z, outer, inner, home, size, left_behind=True):
        self.b, self.p, self.z, self.outer, self.inner, self.home, self.size = board, place, z, outer, inner, np.array(home, float), size
        self.k = Track(board.scene, 0.0)
        self.inside = board.add(lambda a, _: self._draw(a, 0.0), SECTION)      # stays in the body
        self.copy = board.add(lambda a, _: self._draw(a, self.k()), TOP)

    def frame(self, k):
        s = float(smooth(k))
        c = self.p.at(0, 0, self.z())
        return (1 - s) * c + s * self.home + np.array([0, 0.5 * np.sin(np.pi * s)]), (1 - s) * self.p.u() + s * self.size, (1 - s) * self.b.c() + s

    def circle(self, r, k=1.0, a0=0.0, a1=360.0):
        c, u, q = self.frame(k)
        t = np.radians(np.linspace(a0, a1, 73))
        return c + u * r * np.column_stack([np.cos(t), q * np.sin(t)])

    def point(self, r, deg):
        """A point of the figure in the right column."""
        return self.home + self.size * r * np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])

    def _draw(self, a, k):
        R, r = self.outer(), self.inner()
        if R < 0.004:
            return [dot(self.frame(k)[0], 0.045, BLUE, a)]
        big = self.circle(R, k)
        if r < 0.004:
            return [polygon(big, BLUE, 0.62 * a), stroke(big, BLUE, 2.8, a)]
        small = self.circle(r, k)
        fill = [polygon(washer(big, small), BLUE, 0.62 * a)] if R - r > 0.003 else []
        return [*fill, stroke(big, BLUE, 2.8, a), stroke(small, BLUE, 2.8, a)]


# ---------------------------------------------------------------- layers

class Layers:
    """The half ball cut into n layers that part by `open` (in units of height)."""

    def __init__(self, board, place, n=4):
        self.p, self.n = place, n
        self.open = Track(board.scene, 0.0)
        self.item = board.add(self._build)

    def _build(self, a, _):
        out, h = [], 1 / self.n
        for i in range(self.n):
            up = i * self.open()
            z = np.linspace(i * h, (i + 1) * h, 6)
            ring_ = self.p.ell(r_ball(i * h), i * h + up, 180, 360)
            shell = hull(np.concatenate([self.p.ell(r_ball(q), q + up, n=61) for q in z]))
            out += [polygon(shell, INK, 0.075 * a), stroke(shell, INK, 2.4, 0.8 * a, closed=True), stroke(ring_, INK, 2.0, 0.7 * a)]
        return out


class Stack:
    """The inner cylinders (BLUE) and the outer ones (ORANGE) of n layers. down, up: how far they are drawn (0 to 1); sink: the outer ones are
    lowered by this many layers; red: the lowest outer one is the difference. kind "ring": the same for the cylinder without the cone."""

    def __init__(self, board, place, n, kind="ball", done=False):
        self.p, self.n, self.kind = place, n, kind
        self.down, self.up, self.sink, self.red = (Track(board.scene, v) for v in ((1.0, 1.0, 0.0, 0.0) if done else (0.0,) * 4))
        self.lit = Track(board.scene, 0.0)                           # the smallest sections shine
        self.under = board.add(lambda a, _: self._outer(a, True), SHEET)      # the lowest outer cylinder once it is the difference
        self.inner = board.add(self._inner, SECTION)
        self.outer = board.add(lambda a, _: self._outer(a, False), BODY)
        self.under.op = self.outer.op

    def _style(self):
        return (2.6, 0.95) if self.n < 8 else (1.6, 0.6) if self.n < 20 else (0.9, 0.32)

    def _inner(self, a, _):
        n, g, (w, line) = self.n, self.down() * (self.n - 1), self._style()
        out = []
        side, top = mix(BG, BLUE, 0.52), mix(BG, BLUE, 0.74 + 0.22 * self.lit())
        if self.kind == "ring":                                      # a solid wall; through the opening one sees the steps of the hollow
            mouth, m = self.p.ell(1, 1), self.p.at(0, 0, 1)
            out += [polygon(self.p.slab(1, 0, 1), side, 0.95 * a), polygon(mouth, mix(BG, BLUE, 0.26), a)]
            size = np.array([self.p.u(), self.p.u() * self.p.board.c()])
            for i in range(n):
                e = self.p.ell((i + 1) / n, (i + 1) / n, n=121)
                inside = np.flatnonzero((((e - m) / size) ** 2).sum(axis=1) < 1.0)
                if len(inside) > 2:                                  # one piece: the far part of the circle
                    out.append(stroke(e[inside[0]:inside[-1] + 1], BLUE, 1.1, 0.55 * a))
            cone_ = hull(np.concatenate([mouth, [self.p.at()]]))
            return [*out, stroke(mouth, BLUE, 2.4, a), stroke(self.p.slab(1, 0, 1), BLUE, 2.4, a, closed=True), stroke(cone_, BLUE, 1.6, 0.45 * a, closed=True)]
        for i in range(n - 1):                                       # the smallest section of the top layer is a point
            z, r, k = (i + 1) / n, r_ball((i + 1) / n), float(np.clip(g - i, 0, 1))
            if k > 0.002:
                out += [polygon(self.p.slab(r, z - k / n, z), side, 0.95 * a), stroke(self.p.slab(r, z - k / n, z), BLUE, w, line * a, closed=True)]
            if k > 0.002 or self.lit() > 0.01:
                e = self.p.ell(r, z)
                out += [polygon(e, top, 0.95 * a), stroke(e, BLUE, w, line * a)]
        return out

    def _outer(self, a, under):
        n, k, (w, line) = self.n, self.up(), self._style()
        out = []
        if k < 0.004:
            return out
        if self.kind == "ring":
            return out
        for i in range(n):
            if (i == 0 and self.red() > 0) != under or (i > 0 and n > 20):
                continue
            z, r = (i - self.sink()) / n, r_ball(i / n)
            red = self.red() if i == 0 else 0.0
            color, (w1, l1) = mix(ORANGE, RED, red) if red > 0 else ORANGE, (2.6, 1.0) if i == 0 and red > 0 else (w, line)
            slab = self.p.slab(r, z, z + k / n)
            out += [polygon(slab, color, 0.55 * red * a), stroke(slab, color, w1, l1 * a, closed=True), stroke(self.p.ell(r, z + k / n), color, w1, l1 * a)]
        return out


# ---------------------------------------------------------------- a figure that turns about the axis

class Sweep:
    """A flat figure with corners (r, z) that turns about the vertical axis of a place. `deg`: how far it has turned. cut: (r0, r1, z), a
    segment of it whose trail is BLUE."""

    def __init__(self, board, place, corners, cut=None, color=INK, fill=0.30):
        self.b, self.p, self.corners, self.cut, self.color, self.fill = board, place, corners, cut, color, fill
        self.deg = Track(board.scene, 0.0)
        self.item = board.add(self._build)
        self.trail = board.add(self._trail, BACK)
        self.segment = board.add(self._segment, LINES)
        self.full = board.add(self._full, BACK)

    def _place(self, r, z, deg):
        t = np.radians(deg)
        return self.p.at(r * np.cos(t), r * np.sin(t), z)

    def _build(self, a, _):
        q = np.array([self._place(r, z, self.deg()) for r, z in self.corners])
        return [polygon(q, self.color, self.fill * a), stroke(q, self.color, 3.6, a, closed=True)]

    def _trail(self, a, _):
        d = self.deg()
        return [] if d < 0.5 else [stroke(self.p.ell(r, z, 0, d), self.color, 2.2, 0.65 * a) for r, z in self.corners if r > 0]

    def _full(self, a, _):
        """The finished body, pale (convex hull: only for figures whose body is convex)."""
        out = hull(np.concatenate([self.p.ell(max(r, 1e-4), z) for r, z in self.corners]))
        return [polygon(out, INK, 0.09 * a), stroke(out, INK, 2.6, 0.8 * a, closed=True)]

    def _segment(self, a, _):
        r0, r1, z = self.cut
        d = self.deg()
        out = []
        if d > 0.5:
            big = self.p.ell(r1, z, 0, d)
            small = self.p.ell(r0, z, 0, d) if r0 > 0 else np.array([self.p.at(0, 0, z)])
            out = [polygon(np.concatenate([big, small[::-1]]), BLUE, 0.55 * a), stroke(big, BLUE, 2.4, a)]
            out += [stroke(small, BLUE, 2.4, a)] if r0 > 0 else []
        return [*out, *glowing(np.array([self._place(r0, z, d), self._place(r1, z, d)]), BLUE, 6.0, a, 0.8)]


# ---------------------------------------------------------------- a body of revolution that lies on its side

class Vase:
    """The figure under y = f(x) on [a, b] and the body it gives when it turns about the x axis, which runs to the right. A circle around that axis
    is seen as an ellipse, `slim` times as wide as high. Tracks: deg (how far the figure has turned), x (the place of the section)."""

    def __init__(self, board, origin, unit, f, a, b, slim=0.26):
        self.o, self.u, self.f, self.a, self.b_, self.slim = np.array(origin, float), unit, f, a, b, slim
        self.deg, self.x = Track(board.scene, 0.0), Track(board.scene, a)
        self.X = np.linspace(a, b, 60)
        self.figure = board.add(self._figure)
        self.graph = board.add(self._graph, LINES)
        self.body = board.add(self._body, BACK)
        self.section = board.add(self._section, SECTION)

    def at(self, x, r, deg=0.0):
        """deg = 0: the point (x, r) of the graph; the figure turns away from us."""
        t = np.radians(deg)
        return self.o + self.u * np.array([x + self.slim * r * np.sin(t), r * np.cos(t)])

    def circle(self, x, n=61):
        return np.array([self.at(x, self.f(x), t) for t in np.linspace(0, 360, n)])

    def _curve(self, deg):
        return np.array([self.at(x, self.f(x), deg) for x in self.X])

    def _figure(self, a, _):
        d = self.deg()
        c = self._curve(d)
        q = np.concatenate([[self.at(self.a, 0)], c, [self.at(self.b_, 0)]])
        return [polygon(q, INK, 0.16 * a), stroke(q, INK, 2.2, 0.7 * a, closed=True)]

    def _graph(self, a, _):
        return glowing(self._curve(self.deg()), INK, 4.6, a, 0.5)

    def _body(self, a, _):
        d = self.deg()
        out = []
        if d < 0.5:
            return out
        for x in np.linspace(self.a, self.b_, 9):
            ring_ = np.array([self.at(x, self.f(x), t) for t in np.linspace(0, d, max(3, int(d / 6)))])
            out.append(stroke(ring_, INK, 2.2 if x in (self.a, self.b_) else 1.4, (0.75 if x in (self.a, self.b_) else 0.35) * a))
        k = float(smooth((d - 180) / 180))
        if k > 0.01:
            up, low = self._curve(0), self._curve(180)
            out += [polygon(np.concatenate([up, low[::-1]]), INK, 0.10 * k * a), stroke(up, INK, 2.8, k * a), stroke(low, INK, 2.8, k * a)]
        return out

    def _section(self, a, _):
        q = self.circle(self.x())
        return [polygon(q, BLUE, 0.62 * a), stroke(q, BLUE, 2.8, a)]


# ---------------------------------------------------------------- two crossed cylinders

class Crossed:
    """Two cylinders of radius 1 along the horizontal axes u and v, seen from (phi, theta), parallel projection. Items: one, two (the cylinders),
    sheet, strip1, strip2, square, common (the common body with its two edges), ball, disc. Tracks: x (signed height of the plane), long1,
    long2 (how far the cylinders reach from the crossing point)."""
    LONG, REACH = 1.75, 1.04                                         # half a cylinder; the sheet is a little larger

    def __init__(self, board, x, y, unit, phi=68, theta=-62):
        self.x0, self.u = np.array([x, y], float), unit
        self.M = View(phi=phi, theta=theta, persp=0).rot()
        self.x = Track(board.scene, 0.0)
        self.long1, self.long2 = Track(board.scene, 0.02), Track(board.scene, 0.02)
        add = board.add
        self.one, self.two = add(lambda a, _: self._cylinder(a, 0, self.long1()), BACK), add(lambda a, _: self._cylinder(a, 1, self.long2()), BACK)
        self.common = add(self._common, SHEET)
        self.ball = add(lambda a, _: [Shape(path(self.x0 + self.u * _BIG), fill=rgba(INK, 0.13 * a), stroke=rgba(INK, 0.85 * a), width=2.4)], SHEET)
        self.sheet = add(self._sheet, SECTION)
        self.strip1, self.strip2 = add(lambda a, _: self._strip(a, 0), SECTION), add(lambda a, _: self._strip(a, 1), SECTION)
        self.square = add(self._square, BODY)
        self.disc = add(self._disc, LINES)

    def on(self, X):
        q = np.asarray(X, float) @ self.M.T
        return self.x0 + self.u * q[:, :2]

    def at(self, *p):
        return self.on([p])[0]

    def half(self):
        return r_ball(self.x())

    def _cylinder(self, a, axis, long):
        t = np.linspace(0, 2 * np.pi, 61)
        ends = []
        for s in (-1, 1):
            q = np.zeros((61, 3))
            q[:, axis], q[:, 1 - axis], q[:, 2] = s * long, np.cos(t), np.sin(t)
            ends.append(q)
        out = body(hull(np.concatenate([self.on(e) for e in ends])), a, 0.06, width=2.8, line=0.9)
        near = 0 if self.M[2, axis] < 0 else 1                        # the end that looks at us
        out += [stroke(self.on(ends[near]), INK, 2.6, 0.9 * a), stroke(self.on(ends[1 - near]), INK, 1.4, 0.28 * a)]
        for k in range(0, 60, 6):
            p, q = ends[0][k], ends[1][k]
            out.append(stroke(self.on([p, q]), INK, 1.0, 0.16 * a))
        return out

    def _plate(self, u, v, z):
        return self.on([(-u, -v, z), (u, -v, z), (u, v, z), (-u, v, z)])

    def _sheet(self, a, _):
        L = self.REACH * self.LONG
        q = self._plate(L, L, self.x())
        return [polygon(q, MUTED, 0.17 * a), stroke(q, MUTED, 2.0, 0.7 * a, closed=True)]

    def _strip(self, a, axis):
        w, L = self.half(), self.LONG
        q = self._plate(*((L, w) if axis == 0 else (w, L)), self.x())
        return [polygon(q, INK, 0.16 * a), stroke(q, INK, 2.6, 0.9 * a, closed=True)]

    def _square(self, a, _):
        w = self.half()
        if w < 0.004:
            return [dot(self.at(0, 0, self.x()), 0.045, BLUE, a)]
        q = self._plate(w, w, self.x())
        return [polygon(q, BLUE, 0.60 * a), stroke(q, BLUE, 3.0, a, closed=True)]

    def _disc(self, a, _):
        w, t = self.half(), np.linspace(0, 2 * np.pi, 61)
        return [stroke(self.on(np.column_stack([w * np.cos(t), w * np.sin(t), np.full(61, self.x())])), INK, 3.2, a)] if w > 0.01 else []

    def edges(self):
        t = np.linspace(0, 2 * np.pi, 97)
        return [np.column_stack([np.cos(t), s * np.cos(t), np.sin(t)]) for s in (1, -1)]

    def _common(self, a, _):
        """Every section is the square between four points of the two edges, so the body is the hull of the edges."""
        E = [self.on(e) for e in self.edges()]
        return [*body(hull(np.concatenate(E)), a, 0.12, width=3.0), *[stroke(e, INK, 2.4, 0.75 * a) for e in E]]


# ---------------------------------------------------------------- a ball with a hole

def drilled(board, x, y, unit, r=0.5):
    """The ball of the closing question, half see-through, with a round hole of radius r along the vertical axis. Returns (item, b): the wall of the
    hole reaches from -b to b."""
    p, b = Place(board, x, y, unit), r_ball(r)

    def build(a, _):
        ball = np.array([x, y]) + unit * _BIG
        wall = p.slab(r, -b, b)
        return [polygon(ball, INK, 0.13 * a), stroke(ball, INK, 3.2, a), polygon(wall, BG, 0.55 * a), stroke(wall, INK, 2.4, 0.75 * a, closed=True),
                polygon(p.ell(r, b), BG, 0.9 * a), stroke(p.ell(r, b), INK, 3.0, a), stroke(p.ell(r, -b, 0, 180), INK, 1.8, 0.35 * a)]
    return board.add(build), p, b


# ---------------------------------------------------------------- live numbers with pi

class Area(Pool):
    """The number beside a moving figure: get() times pi, or get() alone (pi=False), true at every moment. While it moves it is rounded to two
    places and says so; when exact() is true it stands behind an equals sign."""
    _parts = {}

    def __init__(self, get, exact, at, size=46, color=BLUE, pi=True, lead=None):
        super().__init__(30)
        self.op, where, g = ValueTracker(0.0), _call(at), Glyphs.of(size)
        if size not in self._parts:
            row = MathTex(r"\approx", "=", r"\pi", "0", font_size=size)
            row.shift(-row[3].get_bottom()[1] * np.array([0, 1, 0]))
            self._parts[size] = [[m.points - np.array([part.get_left()[0], 0, 0]) for m in part.family_members_with_points()] for part in row[:3]] + [
                [part.width for part in row[:3]]]
        about, equal, letter, wide = self._parts[size]
        base = 0.5 * g.g["0"].height
        before, room = [], 0.0
        if lead is not None:
            m = MathTex(lead, "0", font_size=size)
            m.shift(np.array([-m.get_left()[0], -m[1].get_bottom()[1], 0]))
            before, room = [k.points.copy() for k in m[0].family_members_with_points()], m[0].width + 0.12

        def redo(m):
            a = self.op.get_value()
            if a < 0.003:
                return m.draw([])
            v, sure, p = float(get()), exact(), where()
            v = 0.0 if abs(v) < 0.005 else v                         # no minus sign in front of 0,00
            x, y = p[0], p[1] - base
            put = lambda rows, x: [_Raw(k + np.array([x, y, 0.0]), color, a) for k in rows]
            out = put(before, x)
            x += room
            out += put(equal if sure else about, x)
            x += max(wide[0], wide[1]) + 0.16
            s = number_text(round(v, 2), 2) if sure else f"{v:.2f}".replace(".", ",")
            if not (sure and pi and s == "1"):
                more, x = g.text(s, x, y, color, a)
                out += more
            if pi and not (sure and s == "0"):
                out += put(letter, x + 0.05)
            m.draw(out)
        redo(self)
        self.add_updater(redo)

    def show(self, **kw):
        return self.op.animate(**kw).set_value(1.0)

    def hide(self, **kw):
        return self.op.animate(**kw).set_value(0.0)


# ---------------------------------------------------------------- the narrated scene

class Film(VoiceFilm):
    """The base of the skew lines video with the environment variables of the analysis videos and the stop they all share."""
    FROM, TO = "MA_FROM", "MA_TO"
    STOP = (2.45, -2.1)                                              # left end of the pause sign, as in the skew lines task

    def think(self, stop, seconds):
        """The ring of the thinking time (skew_lines_narrated.py): it starts after the last syllable."""
        from manim import TAU, Arc, Create, FadeOut, linear
        ring = Arc(radius=0.28, start_angle=TAU / 4, angle=-TAU, color=INK, stroke_width=7)
        ring.move_to([stop.get_right()[0] + 0.45, stop.get_y(), 0])
        self.play(Create(ring, rate_func=linear), run_time=seconds)
        self.play(FadeOut(ring), run_time=0.3)


# ---------------------------------------------------------------- self-check (no render)

class _Clock:
    """Stands in for the scene: a time that is set by hand."""

    def __init__(self):
        self.renderer, self.log, self._key, self._t0, self.time = self, dict(cut=[]), "check", 0.0, 0.0

    def moving(self, a, b):
        pass

    def add(self, *_):
        pass


def check():
    # water: the depth gives back the volume, one cup fills half of the bowl
    for v in np.linspace(0, BOWL, 40):
        d = bowl_depth(v)
        assert abs(d * d * (3 - d) / 3 - v) < 1e-6
        assert abs(cup_level(v / 2) ** 3 / 3 - v / 2) < 1e-12
    assert abs(bowl_depth(CUP) - (1 - 2 * np.sin(np.pi / 18))) < 1e-4 and bowl_depth(BOWL) == 1
    clock = _Clock()
    b = Board(clock)
    p = Place(b, -4.0, -1.0, 1.7)
    # the half ball: from above-side the outline of the dome is the upper half of a circle and the front half of an ellipse; from the side a half disc
    h = HalfBall(b, p)
    out = h.shape()[0]
    assert abs(out[:, 1].min() - (-1.0 - 1.7)) < 2e-3 and abs(out[:, 0].max() - (-4.0 + 1.7)) < 2e-3      # the bowl reaches one radius down
    h.turn = Track(clock, 1.0)
    out, _, seen, _ = h.shape()
    assert abs(out[:, 1].max() - 0.7) < 2e-3 and abs(out[:, 1].min() - (-1.0 - 1.7 * C0)) < 2e-3 and not seen
    shoe = lambda q: 0.5 * abs(np.dot(q[:, 0], np.roll(q[:, 1], 1)) - np.dot(q[:, 1], np.roll(q[:, 0], 1)))
    b.c = Track(clock, 0.0)
    h.turn = Track(clock, 0.0)
    assert abs(shoe(h.shape()[0]) / 1.7**2 - np.pi / 2) < 2e-3
    k = Cone(b, p)
    assert abs(shoe(k.outline(1.0)[0]) / 1.7**2 - 1.0) < 2e-3          # the triangle
    b.c = Track(clock, C0)
    # sections: disc and ring have the same area on the right
    for z in np.linspace(0, 1, 21):
        disc_, ring_ = Flat(b, p, lambda: z, lambda: r_ball(z), lambda: 0.0, (3, 1), 0.95), Flat(b, p, lambda: z, lambda: 1.0, lambda: z, (3, -1), 0.95)
        a1 = shoe(disc_.circle(r_ball(z))[:-1])
        a2 = shoe(ring_.circle(1.0)[:-1]) - shoe(ring_.circle(z)[:-1])
        assert abs(a1 - a2) < 1e-9 and abs(a1 / (np.pi * 0.95**2) - area(z)) < 2e-3
    # the crossed cylinders: corners of the square lie on the two edges, the ball touches the sides
    x = Crossed(b, -3, 0, 1.3)
    for z in (-0.9, -0.3, 0.0, 0.6, 0.95):
        w = r_ball(z)
        for e in x.edges():
            assert np.min(np.abs(e[:, 2] - z) + np.abs(np.abs(e[:, 0]) - w)) < 0.05
    # what stands in the left part stays there
    q = np.concatenate([x.on(e) for e in ([(s * 1.96, t * 1.96, 1.0) for s in (-1, 1) for t in (-1, 1)],)])
    print("sheet of the crossed cylinders:", q.min(axis=0).round(2), q.max(axis=0).round(2))
    print("ok: water, outlines, equal areas, edges of the common body")
    # cost of a frame
    s = Stack(b, p, 40, done=True)
    for i in (h.solid, h.water, s.inner, s.outer, x.one, x.two, x.common, x.sheet):
        i.now()
    t0 = time.perf_counter()
    for _ in range(10):
        shapes = b.shapes()
    t1 = time.perf_counter()
    for _ in range(10):
        b.mob.draw(shapes)
    t2 = time.perf_counter()
    print(f"{len(shapes)} shapes, {(t1 - t0) * 100:.1f} ms to compute, {(t2 - t1) * 100:.1f} ms to copy")


if __name__ == "__main__":
    check()
