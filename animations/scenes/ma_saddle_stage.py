"""Drawing layer of "up on all four sides: is it a minimum?" (math_analysis/active_videos/saddle/PLAN.md, script version 2).

`Picture` is one floor (the plane, a disc of radius R round a point) with one surface z = fn(x, y) over it, sections of the surface with
a vertical plane that may turn, the plane itself, dots, posts and lines on the floor. Points are (x, y, z) in the coordinates of the
function; one unit of the plane is U = HALF / R on the screen, one unit of height is V. So the disc always has the same size on the
screen, whatever part of the plane it shows. fn may read numbers that change with the time (Tracks).

Shapes, strokes, glow, camera, net and the painting by levels are taken over from ma_two_vars_stage.py (the video on limits in two
variables, state of 24 December): one colour of see-through net needs no order among its own lines; the floor is horizontal and the
camera above it, so what lies below the floor is painted first, then the floor, then the rest; sections and dots are painted on top, and
each of their points is paler for every sheet of the surface between it and the eye (`veil`). Shapes are bare numbers copied into a fixed
pool of manim objects, see _learnings/2026-12-22-2001_swapped-submobjects-leave-ghosts.md.

Flat helpers: `Plot` (the coefficient k against the angle, and the section seen from the front), `Slider`, `Degrees`.
Self-check without a render (about 5 s):  python scenes/ma_saddle_stage.py
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import CapStyleType, LineJointType, MathTex, ValueTracker, VGroup, VMobject  # noqa: E402

from _la3d import (  # noqa: E402,F401  (re-exported for the scene file)
    BG, BLUE, INK, MUTED, ORANGE, RED, Glyphs, Item, Pool, View, _call, _rgb, fit, label, number_text, tex,
)
from skew_lines_stage import Film as VoiceFilm, LiveNumber, Track, smooth  # noqa: E402,F401

HALF = 2.625                                                         # half the width of the floor disc on the screen
RIM = 0.05                                                           # the net begins at this share of R (the walker's dot is over it)
NONE = np.zeros((1, 4))
ROUND, BUTT = CapStyleType.ROUND, CapStyleType.BUTT
VIEWS = dict(C=dict(phi=62, theta=-100, persp=0.014), M=dict(phi=56, theta=-68, persp=0.014))
FLAT = tuple(np.degrees(a) / 2 for a in (np.pi + np.arcsin(2 / 3), 2 * np.pi - np.arcsin(2 / 3)))      # k = 0 for b = 3: 110,9° and 159,1°


def family(b):
    """x² + bxy + y²; b is a number or a callable."""
    get = b if callable(b) else (lambda: b)
    return lambda x, y: x * x + get() * x * y + y * y


def quartic(c):
    """(x + y)² + c x⁴; c is a number or a callable."""
    get = c if callable(c) else (lambda: c)
    return lambda x, y: (x + y) ** 2 + get() * x**4


def around(sign):
    """u = x³ - 3x + y² minus its value at (sign, 0), in the steps s, y from that point."""
    return lambda s, y: 3 * sign * s * s + s**3 + y * y


def coefficient(deg, b=3.0):
    return 1 + b / 2 * np.sin(2 * np.radians(deg))


def ray(deg, r=1.0):
    a = np.radians(deg)
    return np.stack([r * np.cos(a), r * np.sin(a)], axis=-1)


# ---------------------------------------------------------------- shapes (as in ma_two_vars_stage.py)

class Shape:
    """One shape as bare numbers: a filled polygon or a stroke, one colour or a row of colours along the axis `grad`.
    `soft` shapes (net, glow, floor) may run behind words, the layout check skips them."""
    background_stroke_rgbas, background_stroke_width = NONE, 0

    def __init__(self, points, fill=NONE, stroke=NONE, width=0.0, grad=None, cap=BUTT, soft=False):
        self.points, self.fill_rgbas, self.stroke_rgbas = points, np.atleast_2d(fill), np.atleast_2d(stroke)
        self.stroke_width, self.grad, self.cap_style, self.layout_ok = width, grad, cap, soft
        self.joint_type = LineJointType.ROUND

    def family_members_with_points(self):
        return [self]

    def fade(self, k):
        self.fill_rgbas, self.stroke_rgbas = self.fill_rgbas * [1, 1, 1, k], self.stroke_rgbas * [1, 1, 1, k]
        return self


class Ink(VMobject):
    """The manim side of Shape; for the layout check it counts with its most visible part."""
    grad, layout_ok = None, False

    def get_gradient_start_and_end_points(self):
        return self.grad if self.grad is not None else super().get_gradient_start_and_end_points()

    def get_stroke_opacity(self, background=False):
        return self.get_stroke_opacities(background).max()

    def get_fill_opacity(self):
        return self.get_fill_opacities().max()


class InkPool(Pool):
    STYLE = Pool.STYLE + ("grad", "layout_ok", "cap_style", "joint_type")

    def __init__(self, n):
        super().__init__(0)
        self.reserve(n)

    def reserve(self, n):
        self.add(*[Ink() for _ in range(n - len(self.submobjects))])


_STEPS = np.array([0, 1 / 3, 2 / 3, 1])[:, None]


def path(xy, closed=False):
    """The points of a manim path (cubic pieces, four points each) through the screen points xy, (..., n, 2 or 3)."""
    xy = np.asarray(xy, float)[..., :2]
    if closed:
        xy = np.concatenate([xy, xy[..., :1, :]], axis=-2)
    a, b = xy[..., :-1, None, :], xy[..., 1:, None, :]
    out = np.zeros((*xy.shape[:-2], 4 * (xy.shape[-2] - 1), 3))
    out[..., :2] = (a + _STEPS * (b - a)).reshape(*xy.shape[:-2], -1, 2)
    return out


def rgba(color, alpha):
    c = _rgb(color) if isinstance(color, str) else color
    return np.array([*c, min(max(float(alpha), 0.0), 1.0)])


def mix(a, b, k):
    return tuple((1 - k) * np.array(_rgb(a)) + k * np.array(_rgb(b)))


def tone(k, soft=0.22):
    """The colour of a section with the coefficient k: ORANGE above 0, RED below, INK where it lies flat."""
    return mix(INK, ORANGE if k > 0 else RED, float(smooth(min(abs(k) / soft, 1.0))))


def polygon(xy, color, alpha, soft=True):
    return Shape(path(xy, closed=True), fill=rgba(color, alpha), soft=soft)


_T = np.linspace(0, 2 * np.pi, 41)
_DISC = path(np.column_stack([np.cos(_T), np.sin(_T)]))


def _place(c, r):
    out = r * _DISC
    out[:, 0] += c[0]
    out[:, 1] += c[1]
    return out


def disc(c, r, color, alpha, soft=False):
    return Shape(_place(c, r), fill=rgba(color, alpha), soft=soft)


def circle(c, r, width, color, alpha):
    return Shape(_place(c, r), stroke=rgba(color, alpha), width=width, soft=True)


_UNIT = {n: np.linspace(0, 1, n) for n in (6, 9, 18)}


def paint(xy, color, alpha, stops=18, pts=None):
    """What the layers of one stroke share: its path, its row of colours and the axis of the gradient. manim has linear gradients only, so
    the opacity runs along the screen x of the curve, or from end to end when the curve is steep."""
    xy = np.asarray(xy, float)
    c = _rgb(color) if isinstance(color, str) else color
    pts = path(xy) if pts is None else pts
    if np.ndim(alpha) == 0:
        return pts, np.array([[*c, min(max(float(alpha), 0.0), 1.0)]]), None
    a = np.asarray(alpha, float)
    top, low = a.max(), a.min()
    if top <= 4e-3:                                                  # 1 level of 255
        return None
    if low <= 4e-3:
        seen = np.flatnonzero(a > 4e-3)
        i, j = max(seen[0] - 1, 0), min(seen[-1] + 2, len(a))
        xy, a, pts = xy[i:j], a[i:j], pts[4 * i:4 * (j - 1)]
    dx, dy = xy[-1, 0] - xy[0, 0], xy[-1, 1] - xy[0, 1]
    size = max((dx * dx + dy * dy) ** 0.5, 1e-9)
    ax, ay = (1.0, 0.0) if abs(dx) > 0.25 * abs(dy) else (dx / size, dy / size)
    s = (xy[:, 0] - xy[0, 0]) * ax + (xy[:, 1] - xy[0, 1]) * ay
    if abs(s[-1] - s[0]) < 0.03 or top - low < 0.012:
        return pts, np.array([[*c, min(a.mean(), 1.0)]]), None
    if s[-1] < s[0]:
        s, a = s[::-1], a[::-1]
    if (s[1:] < s[:-1]).any():
        order = np.argsort(s)
        s, a = s[order], a[order]
    lo, hi = s[0], s[-1]
    row = np.empty((stops, 4))
    row[:, :3] = c
    row[:, 3] = np.minimum(np.interp(lo + (hi - lo) * _UNIT[stops], s, a), 1.0)
    ends = tuple(np.array([xy[0, 0] + k * ax, xy[0, 1] + k * ay, 0.0]) for k in (lo, hi))
    return pts, row, ends


def stroke(xy, color, width, alpha=1.0, cap=BUTT, soft=False, stops=18, pts=None):
    k = paint(xy, color, alpha, stops, pts)
    return Shape(np.zeros((0, 3))) if k is None else Shape(k[0], stroke=k[1], width=width, grad=k[2], cap=cap, soft=soft)


def _glow(steps=22, reach=8.0):
    """Radii (in dot radii) and opacities of stacked discs that add up to a smooth round glow."""
    rad = np.linspace(reach, 1.0, steps)
    want = np.exp(-((rad / 3.0) ** 1.25))
    want = 0.72 * (want - want[0] * (rad / reach) ** 2)
    out, have = [], 0.0
    for m, w in zip(rad, want):
        out.append((m, (w - have) / (1 - have)))
        have = w
    return out


GLOW = _glow()
LINE_GLOW = ((9, .014), (7, .022), (5.4, .030), (4.1, .042), (3.0, .058), (2.1, .085))


def glowing(xy, color, width, alpha=1.0, glow=1.0, cap=ROUND, soft=False):
    """A stroke with a soft glow; alpha is a number or one value per point."""
    k = paint(xy, color, alpha)
    if k is None:
        return []
    pts, row, ends = k
    out = [Shape(pts, stroke=row * [1, 1, 1, glow * g], width=width * m, grad=ends, cap=cap, soft=True)
           for m, g in LINE_GLOW] if glow > 0.01 else []
    return [*out, Shape(pts, stroke=row, width=width, grad=ends, cap=cap, soft=soft)]


def spark(c, color, alpha=1.0, r=0.075, glow=1.0):
    """A bright point with a soft round glow."""
    if alpha < 0.004:
        return []
    out = [disc(c, r * m, color, alpha * glow * a, soft=True) for m, a in GLOW] if glow > 0.01 else []
    return [*out, disc(c, r, color, alpha)]


# ---------------------------------------------------------------- camera

class Cam(View):
    """The camera as a function of the scene's time: a move is scheduled with fly() and runs under everything else. (x, y) is
    the place of the origin of the plane on the screen."""

    def __init__(self, scene, **state):
        super().__init__(persp=0)
        self.scene, self.memo = scene, (None, None)
        base = dict(phi=0, theta=-90, zoom=1, persp=0, x=0, y=0)
        self.tracks = {k: Track(scene, v) for k, v in {**base, **state}.items()}

    def fly(self, seconds, delay=0.0, **to):
        for name, b in to.items():
            self.tracks[name].go(b, seconds, delay)
        self.memo = (None, None)

    def jump(self, **to):
        for name, b in to.items():
            self.tracks[name] = Track(self.scene, b)
        self.memo = (None, None)

    def get(self, name):
        t = self.scene.renderer.time
        if self.memo[0] != t:
            s = {k: v() for k, v in self.tracks.items()}
            s["sx"], s["sy"] = s["x"], s["y"]
            self.memo = (t, s)
        return self.memo[1][name]


# ---------------------------------------------------------------- the picture

RINGS = (0.2, 0.4, 0.6, 0.8, 1.0)                                    # circles of the net, shares of R
FLOOR, TOP, LAST = range(3)


class Picture:
    """Tracks: sweep (the net has been drawn up to this angle, both halves, 180 = whole), shine (1: the net glows), grown.
    Opacities are Items: item.show(), item.hide(), item.to(0.3), item.now()."""

    def __init__(self, scene, fn, R=1.5, V=0.49, pool=900, weight=1.0, half=HALF, **cam):
        self.scene, self.weight, self.items, self.half = scene, weight, [], half
        self.view = Cam(scene, **cam)
        self.master = ValueTracker(1.0)
        self.set_surface(fn, R, V)
        self.sweep, self.shine = Track(scene, 180.0), Track(scene, 0.0)
        self.angles = np.arange(0, 180, 7.5)                         # one half
        self.floor = self._add(self._floor, FLOOR)
        self.net = Item(self, None)
        self.plane_at = lambda: 0.0
        self.plane = Item(self, None)
        self.mob = InkPool(pool)
        self.mob.add_updater(lambda m: m.draw(self.shapes()))
        scene.add(self.mob)

    def set_surface(self, fn, R=None, V=None):
        self.fn = fn
        self.R = self.R if R is None else R
        self.V = self.V if V is None else V
        self.U = self.half / self.R

    def _add(self, build, band=TOP):
        item = Item(self, build)
        item.band = band
        self.items.append(item)
        return item

    # ---- places
    def w(self, p):
        return np.asarray(p, float) * [self.U, self.U, self.V]

    def on(self, X):
        return self.view.screen(self.w(X))

    def at(self, p):
        return self.on([p])[0]

    def up(self, xy):
        """The points of the surface over the points xy of the plane."""
        xy = np.atleast_2d(np.asarray(xy, float))
        return np.column_stack([xy, self.fn(xy[:, 0], xy[:, 1])])

    def near(self, X):
        """0 far, 1 near: nearer parts of the net are brighter."""
        return 0.5 + 0.5 * np.clip(self.view.depth(self.w(X)) / self.half, -1, 1)

    def veil(self, X, steps=44):
        """1 where nothing is in front of the points X, less behind each sheet of the surface that has been drawn."""
        a = self.net.op.get_value()
        X = np.atleast_2d(np.asarray(X, float))
        if a < 0.02:
            return np.ones(len(X))
        eye = self.view.rot()[2] / [self.U, self.U, self.V]          # towards the camera (persp is small: one direction)
        t = np.linspace(0.05, 2.9 * self.half, steps)
        Y = X[:, None] + t[None, :, None] * eye
        r = np.hypot(Y[..., 0], Y[..., 1])
        ok = r < self.R
        top = float(self.sweep())
        if top < 179.9:
            ok &= np.degrees(np.arctan2(Y[..., 1], Y[..., 0])) % 180 < top
        over = Y[..., 2] > self.fn(np.where(ok, Y[..., 0], 0.0), np.where(ok, Y[..., 1], 0.0))
        cross = (over[:, 1:] != over[:, :-1]) & ok[:, 1:] & ok[:, :-1]
        return 1 - 0.6 * a * (1 - 0.5 ** cross.sum(axis=1))

    # ---- the frame
    def shapes(self):
        a = self.master.get_value()
        if a < 0.004:
            return []
        on = lambda band: [s for i in self.items if i.band == band and i.op.get_value() > 0.003
                           for s in i.build(i.op.get_value(), i.grown.get_value())]
        below, above = self.surface()
        out = below + on(FLOOR) + above + self._plane() + on(TOP) + on(LAST)
        if self.weight != 1:
            for s in out:
                s.stroke_width = s.stroke_width * self.weight
        return [s.fade(a) for s in out] if a < 0.999 else out

    # ---- the surface
    def _halves(self):
        """The angles between which the net stands: a list of rows, one per half, or one closed row."""
        top = float(self.sweep())
        if top >= 180 - 1e-6:
            return [np.concatenate([self.angles, self.angles + 180, [360.0]])]
        if top < 0.05:
            return []
        row = np.append(self.angles[self.angles < top - 0.02], top)
        return [row, row + 180]

    def _strength(self, X):
        return (0.30 + 0.42 * self.near(X)) * (1 + 0.55 * self.shine())

    def surface(self):
        """The net and the skin in two lists: below the floor and above it."""
        out = ([], [])
        o = self.net.op.get_value()
        if o < 0.004:
            return out
        r0 = RIM * self.R
        edges = np.array([r0, *[q * self.R for q in RINGS]])
        for row in self._halves():
            self._skin(out, row, edges, o)
            rr = np.linspace(r0, self.R, 26)                         # the rays
            X = self._grid(row[:-1] if row[-1] - row[0] > 359.9 else row, rr)
            S, A = self.on(X.reshape(-1, 3)).reshape(X.shape), o * self._strength(X.reshape(-1, 3)).reshape(X.shape[:2])
            P = path(S)
            for i in range(len(X)):
                self._runs(out, S[i], X[i, :, 2], A[i], 1.8, P[i])
            arcs = np.arange(row[0], row[-1] - 1e-6, 30.0)           # the circles, in arcs short enough for one gradient each
            T = np.array([np.linspace(lo, min(lo + 30.0, row[-1]), 14) for lo in arcs])
            E = self._grid(T.ravel(), edges[1:]).reshape(len(arcs), 14, -1, 3).transpose(2, 0, 1, 3)      # (circle, arc, point, 3)
            S = self.on(E.reshape(-1, 3)).reshape(E.shape)
            A = o * self._strength(E.reshape(-1, 3)).reshape(E.shape[:3])
            P = path(S)
            for c in range(len(edges) - 1):
                for i in range(len(arcs)):
                    self._runs(out, S[c, i], E[c, i, :, 2], A[c, i], 2.6 if c == len(edges) - 2 else 1.8, P[c, i])
        return out

    def _grid(self, angles, radii):
        t = np.radians(angles)
        X = np.empty((len(t), len(radii), 3))
        X[..., 0], X[..., 1] = np.outer(np.cos(t), radii), np.outer(np.sin(t), radii)
        X[..., 2] = self.fn(X[..., 0], X[..., 1])
        return X

    @staticmethod
    def _runs(out, xy, z, a, width, pts):
        """A line of the net, cut where it goes through the floor."""
        up = (z[1:] + z[:-1]) / 2 > -1e-9
        cut = np.flatnonzero(up[1:] != up[:-1]) + 1
        for i, j in zip([0, *cut], [*cut, len(up)]):
            out[int(up[i])].append(stroke(xy[i:j + 1], BLUE, width, a[i:j + 1], soft=True, stops=9, pts=pts[4 * i:4 * j]))

    def _skin(self, out, row, edges, o, sub=4):
        """Glass between the lines of the net: almost clear where one looks straight at it, denser where one looks along it."""
        eye = self.view.rot()[2]
        for lo, hi in zip(edges, edges[1:]):
            X = self._grid(row, np.linspace(lo, hi, sub))
            W = self.w(X)
            n = np.cross(W[1:, -1] - W[:-1, 0], W[:-1, -1] - W[1:, 0])
            face = np.abs(n @ eye) / np.maximum(np.linalg.norm(n, axis=1), 1e-9)
            mid = X.mean(axis=1)
            mid = (mid[1:] + mid[:-1]) / 2
            a = o * (0.035 + 0.15 * (1 - face) ** 2.2) * (self._strength(mid) + 0.35)
            S = self.on(X.reshape(-1, 3)).reshape(X.shape)
            P = path(np.concatenate([S[:-1], S[1:, ::-1]], axis=1), closed=True)
            for i in np.flatnonzero(a > 0.004):
                out[int(mid[i, 2] > 0)].append(Shape(P[i], fill=np.array([[*_rgb(BLUE), a[i]]]), soft=True))

    # ---- the turning vertical plane
    PLANE = (-0.62, 2.95)                                            # its lower and upper edge, screen units of height

    def _plane(self):
        a = self.plane.op.get_value()
        if a < 0.004:
            return []
        d = 1.07 * self.R * ray(self.plane_at())
        lo, hi = (h / self.V for h in self.PLANE)
        X = self.on([[-d[0], -d[1], lo], [d[0], d[1], lo], [d[0], d[1], hi], [-d[0], -d[1], hi]])
        return [polygon(X, MUTED, 0.13 * a), stroke(np.vstack([X, X[:1]]), MUTED, 2.0, 0.6 * a, soft=True)]

    # ---- things on the floor
    def _circle(self, r, n=73):
        t = np.linspace(0, 360, n)
        return self.on(np.column_stack([ray(t, r), np.zeros(n)]))

    def _floor(self, a, _):
        out = [polygon(self._circle(self.R), MUTED, 0.075 * a), stroke(self._circle(self.R), MUTED, 2.0, 0.55 * a, soft=True)]
        L = 1.16 * self.R
        for e in ((1, 0), (0, 1)):
            s = self.on([[-L * e[0], -L * e[1], 0], [L * e[0], L * e[1], 0]])
            d = s[1, :2] - s[0, :2]
            d = d / max(np.linalg.norm(d), 1e-9)
            m, tip = np.array([-d[1], d[0]]), s[1, :2]
            out += [stroke(np.array([s[0, :2], tip - 0.1 * d]), MUTED, 2.2, 0.85 * a, soft=True),
                    polygon([tip, tip - 0.17 * d + 0.07 * m, tip - 0.17 * d - 0.07 * m], MUTED, 0.9 * a)]
        return out

    def names(self, x="x", y="y"):
        """The names of the two axes."""
        return [self.tag(tex(x, 34, MUTED), lambda: (1.27 * self.R, 0, 0), (0, 0)), self.tag(tex(y, 34, MUTED), lambda: (0, 1.27 * self.R, 0), (0, 0))]

    def ground_line(self, deg, color=MUTED, width=3.0, alpha=1.0):
        """The line through the origin at the angle deg, on the floor."""
        get = _call(deg)
        return self._add(lambda a, g: [stroke(self.on([[*(-g * self.R * ray(float(get()))), 0], [*(g * self.R * ray(float(get()))), 0]]), color, width,
                                              alpha * a, soft=True)], FLOOR)

    def ground_circle(self, r, color=MUTED, width=3.0):
        return self._add(lambda a, _: [stroke(self._circle(r), color, width, a, soft=True)], FLOOR)

    def sector(self, a0, a1, color=RED, alpha=0.2):
        """The directions between a0 and a1 on the floor, both halves."""
        def build(a, _):
            out = []
            for half in (0, 180):
                t = np.linspace(a0, a1, 14) + half
                X = np.vstack([[0, 0, 0], np.column_stack([ray(t, self.R), np.zeros(14)])])
                out.append(polygon(self.on(X), color, alpha * a))
            return out
        return self._add(build, FLOOR)

    # ---- sections and points
    def arm(self, deg, hi, lo=0.0, k=None, width=5.4, glow=0.6, shade=0.45, n=48, color=None):
        """The surface over the ray at the angle deg from the distance lo to hi (numbers, Tracks or callables). Its colour is that of its
        coefficient, k() or the height at its end over the square of the distance."""
        deg, lo, hi = _call(deg), _call(lo), _call(hi)
        item = None

        def build(a, _):
            d, r0, r1 = float(deg()), float(lo()), float(hi())
            if r1 - r0 < 1e-3 * self.R:
                return []
            r = np.linspace(r0, r1, n)
            X = self.up(ray(d, r))
            kk = float(k()) if k is not None else X[-1, 2] / r1**2
            c = color if color is not None else tone(kk)
            out = [stroke(self.on(X[[0, -1]] * [1, 1, 0]), INK, 2.0, shade * a, soft=True)] if shade else []
            return out + glowing(self.on(X), c, width, a * self.veil(X), glow * item.glow.get_value(), soft=True)
        item = self._add(build)
        item.glow = ValueTracker(1.0)
        return item

    def section(self, deg, **kw):
        """The whole section over the line at the angle deg: two arms that behave as one."""
        get = _call(deg)
        return Pair(self.arm(get, lambda: self.R, **kw), self.arm(lambda: get() + 180.0, lambda: self.R, **kw))

    def dot(self, p, color=INK, r=0.085, glow=0.9, band=TOP):
        gp, light = _call(p), _call(glow)
        return self._add(lambda a, _: spark(self.at(gp()), color() if callable(color) else color, a, r, float(light())), band)

    def seg(self, p, q, color=INK, width=3.4, glow=0.0, alpha=1.0, band=TOP):
        gp, gq = _call(p), _call(q)

        def build(a, g):
            u, v = gp(), gq()
            v = u + g * (v - u)
            return [] if g < 1e-3 else glowing(self.on([u, v]), color, width, a * alpha, glow, soft=band == FLOOR)
        return self._add(build, band)

    def curve(self, points, color=INK, width=3.4, band=FLOOR):
        def build(a, g):
            X = points()
            X = X[:max(2, int(round(g * (len(X) - 1))) + 1)]
            return [stroke(self.on(X), color, width, a, soft=True)]
        return self._add(build, band)

    def flash(self, p, color=INK, size=1.0):
        """Two rings run out from p, starting now."""
        t0, gp = self.scene.renderer.time, _call(p)
        self.scene.moving(t0, t0 + 1.6)

        def build(a, _):
            x, out = self.scene.renderer.time - t0, []
            for delay in (0.0, 0.22):
                y = (x - delay) / 1.3
                if 0 < y < 1:
                    out.append(circle(self.at(gp()), 0.12 + size * (1 - (1 - y) ** 3), 3 * (1 - y), color, 0.75 * (1 - y) ** 1.5))
            return out
        return self._add(build).now()

    def tag(self, mob, place, shift=(0.0, 0.32)):
        """Flat words beside a point of space; shift is a screen offset. show(), hide(), to(0.4)."""
        get = _call(place)
        op = ValueTracker(0.0)
        base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in mob.get_family() if len(m.points)]

        def follow(m):
            a = op.get_value() * self.master.get_value()
            if a > 0.003:
                m.move_to(self.at(get()) + np.array([*shift, 0.0]))
            for part, fill, line in base:
                part.set_fill(opacity=fill * a)
                part.set_stroke(opacity=line * a)
        mob.add_updater(follow)
        mob.op = op
        mob.show = lambda **kw: op.animate(**kw).set_value(1.0)
        mob.hide = lambda **kw: op.animate(**kw).set_value(0.0)
        mob.to = lambda v, **kw: op.animate(**kw).set_value(v)
        follow(mob)
        self.scene.add(mob)
        return mob

    def drop(self, *items):
        """Take items that are invisible for good out of the list (keeps the frames cheap)."""
        self.items = [i for i in self.items if i not in items]


class Pair:
    """Several items that are shown, hidden and lit together; every call gives a list of animations."""

    def __init__(self, *items):
        self.items = items

    def show(self, **kw):
        return [i.show(**kw) for i in self.items]

    def hide(self, **kw):
        return [i.hide(**kw) for i in self.items]

    def to(self, v, **kw):
        return [i.to(v, **kw) for i in self.items]

    def now(self, v=1.0):
        for i in self.items:
            i.now(v)
        return self

    def light(self, v, **kw):
        return [i.glow.animate(**kw).set_value(v) for i in self.items]


def still(scene, fn, at, half, R=1.5, V=0.49, sections=(), view="C", weight=0.62, dot=True):
    """A small picture as ordinary manim objects that do not change any more. It must not be moved or scaled (gradients)."""
    q = Picture.__new__(Picture)
    q.scene, q.weight, q.items, q.half = scene, weight, [], half
    q.view, q.master = Cam(scene, x=at[0], y=at[1], **VIEWS[view]), ValueTracker(1.0)
    q.set_surface(fn, R, V * half / HALF)
    q.sweep, q.shine, q.angles = Track(scene, 180.0), Track(scene, 0.0), np.arange(0, 180, 15.0)
    q.floor = q._add(q._floor, FLOOR).now()
    q.net, q.plane, q.plane_at = Item(q, None).now(), Item(q, None), lambda: 0.0
    for deg in sections:
        q.section(deg, shade=0.0, width=6.5).now()
    if dot:
        q.dot((0, 0, 0), INK, 0.05, 0.5).now()
    out = VGroup()
    for s in q.shapes():
        if len(s.points) == 0:
            continue
        m = Ink()
        m.points = np.array(s.points)
        for name in InkPool.STYLE:
            v = getattr(s, name)
            setattr(m, name, np.array(v) if isinstance(v, np.ndarray) else v)
        m.layout_ok = True
        out.add(m)
    out.layout_ok = True
    return out


# ---------------------------------------------------------------- flat things of the right column

class Plot(InkPool):
    """Curves that change every frame: draw() returns shapes; `op` is the opacity. The axes and words are ordinary manim objects."""

    def __init__(self, scene, draw, n=60):
        super().__init__(n)
        self.set_z_index(2)                                          # over the axes and their marks
        self.op = ValueTracker(0.0)

        def redo(m):
            a = self.op.get_value()
            m.draw([] if a < 0.004 else [s.fade(a) for s in draw()])
        redo(self)
        self.add_updater(redo)
        scene.add(self)

    def show(self, **kw):
        return self.op.animate(**kw).set_value(1.0)

    def hide(self, **kw):
        return self.op.animate(**kw).set_value(0.0)


class Wave:
    """The graph of the coefficient k(φ) = 1 + (b/2) sin 2φ, φ from 0° to 180°: ORANGE above 0, RED below. b and upto are callables."""

    def __init__(self, scene, b, upto=lambda: 180.0, x=2.0, y=-1.6, width=4.35, unit=0.5):
        self.x, self.y, self.width, self.unit, self.b, self.upto = x, y, width, unit, b, upto
        self.curve = Plot(scene, self._draw, 40)
        self.spot = lambda deg: self.at(deg, coefficient(deg, self.b()))
        line = lambda p, q, w=2.2, a=1.0: VMobject(stroke_color=MUTED, stroke_width=w, stroke_opacity=a).set_points_as_corners([p, q])
        self.axes = VGroup(line(self.at(-6, 0), self.at(187, 0)), line(self.at(0, -0.85), self.at(0, 2.85)))
        self.level = line(self.at(0, 1), self.at(180, 1), 1.6, 0.45)
        self.ticks = VGroup(*[line(self.at(d, -0.08), self.at(d, 0.08)) for d in (45, 90, 135, 180)],
                            *[line(self.at(-1.6, v), self.at(1.6, v)) for v in (1, 2)])
        self.words = VGroup(*[tex(rf"{d}^\circ", 24, MUTED).move_to(self.at(d, -1.32)) for d in (0, 45, 90, 135, 180)],
                            *[tex(str(v), 26, MUTED).move_to(self.at(-11, v)) for v in (0, 1, 2)])
        self.name = tex(r"k(\varphi)", 32).move_to(self.at(18, 2.75))
        self.flat = [self.axes, self.level, self.ticks, self.words, self.name]

    def at(self, deg, k):
        return np.array([self.x + self.width * deg / 180, self.y + self.unit * k, 0.0])

    def _draw(self):
        top, b = float(self.upto()), float(self.b())
        if top < 0.5:
            return []
        t = np.linspace(0, top, 121)
        k = coefficient(t, b)
        up = k > 0
        cut = np.flatnonzero(up[1:] != up[:-1]) + 1
        out = []
        for i, j in zip([0, *cut], [*cut, len(t)]):
            a, z = max(i - 1, 0), min(j + 1, len(t))
            xy = np.array([self.at(d, max(v, 0) if up[i] else min(v, 0)) for d, v in zip(t[a:z], k[a:z])])
            out += glowing(xy, ORANGE if up[i] else RED, 4.6, 1.0, 0.5, soft=True)
        return out

    def dot(self, scene, deg, r=0.075, alive=None):
        """A point of the graph at the angle deg (number or callable), in the colour of its value."""
        get = _call(deg)
        return Plot(scene, lambda: spark(self.spot(float(get())), tone(coefficient(float(get()), self.b())), 1.0, r, 0.4), 26)


class Front:
    """The section seen from the front, in its own plane: height k s² over the distance s, true to the picture's own scale."""

    def __init__(self, scene, k, x=4.1, y=-1.35, half=2.1, R=1.5, V=0.49):
        self.x, self.y, self.half = x, y, half
        s = np.linspace(-R, R, 61)
        scale = half / HALF
        self.at = lambda q, h: np.array([x + half * q / R, y + V * scale * h, 0.0])

        def draw():
            v = float(k())
            return glowing(np.array([self.at(q, v * q * q) for q in s]), tone(v), 5.4, 1.0, 0.6, soft=True) + spark(self.at(0, 0), INK, 1.0, 0.07, 0.6)
        self.curve = Plot(scene, draw, 60)
        lo, hi = -0.62 * scale, 2.95 * scale
        self.frame = VMobject(stroke_color=MUTED, stroke_width=2.0, stroke_opacity=0.6).set_points_as_corners(
            [[x - 1.07 * half, y + lo, 0], [x + 1.07 * half, y + lo, 0], [x + 1.07 * half, y + hi, 0], [x - 1.07 * half, y + hi, 0], [x - 1.07 * half, y + lo, 0]])
        self.frame.set_fill(MUTED, 0.07)
        self.base = VMobject(stroke_color=MUTED, stroke_width=2.4).set_points_as_corners([[x - half, y, 0], [x + half, y, 0]])
        self.flat = [self.frame, self.base]


class Slider:
    """The number b on a line from 0 to 3, with a knob and the running number above it."""

    def __init__(self, scene, get, x=2.05, width=4.4, y=1.88):
        self.x, self.width, self.y = x, width, y
        self.at = lambda v: np.array([x + width * v / 3, y, 0.0])
        line = lambda p, q, w: VMobject(stroke_color=MUTED, stroke_width=w).set_points_as_corners([p, q])
        self.line = VGroup(line(self.at(0), self.at(3), 3.0), *[line(self.at(v) + [0, -0.09, 0], self.at(v) + [0, 0.09, 0], 2.4) for v in range(4)])
        self.words = VGroup(*[tex(str(v), 28, MUTED).move_to(self.at(v) + [0, -0.4, 0]) for v in range(4)])
        self.name = tex("b", 38).move_to(self.at(0) + [-0.42, 0.0, 0])
        self.knob = Plot(scene, lambda: spark(self.at(float(get())), INK, 1.0, 0.12, 0.35), 26)
        self.number = LiveNumber(lambda: round(float(get()), 1), lambda: self.at(float(get())) + [0, 0.44, 0], size=34, digits=1)
        scene.add(self.number)
        self.flat = [self.line, self.words, self.name]


class Degrees(Pool):
    """φ = 137°, a whole number that follows get()."""

    def __init__(self, scene, get, at, size=46):
        super().__init__(40)
        from _la3d import _Raw
        self.op, g = ValueTracker(0.0), Glyphs.of(size)
        lead = MathTex(r"\varphi=", "0", r"^\circ", font_size=size)
        lead.shift(-lead[1].get_bottom()[1] * np.array([0, 1, 0]) - lead.get_left()[0] * np.array([1, 0, 0]))
        first = [k.points.copy() for k in lead[0].family_members_with_points()]
        ring = [k.points - np.array([lead[1].get_right()[0], 0, 0]) for k in lead[2].family_members_with_points()]
        room, base = lead[1].get_left()[0], np.asarray(at, float)

        def redo(m):
            a = self.op.get_value()
            if a < 0.004:
                return m.draw([])
            s = number_text(float(round(get())), 0)
            end = room + g.width(s)
            m.draw([_Raw(k + base, INK, a) for k in first] + g.text(s, base[0] + room, base[1], INK, a)[0]
                   + [_Raw(k + base + [end, 0, 0], INK, a) for k in ring])
        redo(self)
        self.add_updater(redo)
        scene.add(self)

    def show(self, **kw):
        return self.op.animate(**kw).set_value(1.0)

    def hide(self, **kw):
        return self.op.animate(**kw).set_value(0.0)


# ---------------------------------------------------------------- the narrated scene

class Film(VoiceFilm):
    """The base of the skew lines video with the environment variables of the analysis videos, and the stop that all of them share."""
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
    """Stands in for the scene in check(): a time that is set by hand."""

    def __init__(self):
        self.renderer, self.spans, self.log, self._key, self._t0 = self, [], dict(cut=[]), "check", 0.0
        self.time = 0.0

    def moving(self, a, b):
        self.spans.append((a, b))

    def add(self, *_):
        pass


def check():
    clock = _Clock()
    pic = Picture(clock, family(3), x=-2.9, y=-0.4, **VIEWS["C"])
    for v in VIEWS.values():
        pic.view.jump(**v)
        assert np.allclose(pic.at((0, 0, 0))[:2], [-2.9, -0.4]) and pic.view.rot()[2, 2] > 0
    # the section at every angle has the height k(φ) r², with the sign and the zeros of the plan
    for d in (0, 45, 90, FLAT[0], 135, FLAT[1], 180):
        assert np.isclose(pic.up(ray(d, 1.3))[0, 2], coefficient(d) * 1.69)
    assert abs(coefficient(FLAT[0])) < 1e-12 and abs(coefficient(FLAT[1])) < 1e-12 and coefficient(135) == -0.5
    assert np.allclose(tone(1.0), _rgb(ORANGE)) and np.allclose(tone(-0.5), _rgb(RED)) and np.allclose(tone(0.0), _rgb(INK))
    # one point under the far wing is veiled, a point above everything is not
    pic.net.now()
    v = pic.veil([[0.0, 0.0, 6.0], [1.0, 1.0, 0.2]])
    assert v[0] == 1.0 and v[1] < 0.95, v
    # inside the frame
    cases = [("b", family(3), 1.5, 0.49, "C", -0.4), ("b", family(3), 1.5, 0.49, "M", -0.4), ("x4", quartic(1), 1.4, 0.5625, "C", -0.4),
             ("-x4", quartic(-1), 1.4, 0.5625, "C", -0.4), ("u+", around(1), 1.0, 0.6, "C", -0.4), ("u-", around(-1), 1.0, 0.6, "C", 0.4)]
    for name, fn, R, V, view, y in cases:
        pic.set_surface(fn, R, V)
        pic.view.jump(**VIEWS[view], y=y)
        X = np.vstack([pic.up(ray(np.linspace(0, 360, 361), q * R)) for q in (0.2, 0.6, 1.0)])
        S = pic.on(X)
        assert S[:, 0].min() > -6.9 and S[:, 0].max() < 0.6 and S[:, 1].min() > -2.7 and S[:, 1].max() < 3.55, (name, S.min(axis=0), S.max(axis=0))
    print("ok: camera, sections, colours, veil, every surface inside the left part")
    pic.set_surface(family(3), 1.5, 0.49)
    pic.floor.now()
    pic.section(120.0).now()
    pic.plane.now()
    n, t0 = 10, time.perf_counter()
    for i in range(n):
        clock.time = 0.01 * i
        shapes = pic.shapes()
    t1 = time.perf_counter()
    for _ in range(n):
        pic.mob.draw(shapes)
    print(f"whole net, plane, section: {len(shapes)} shapes, {(t1 - t0) / n * 1000:.1f} ms to compute, {(time.perf_counter() - t1) / n * 1000:.1f} ms to copy")


if __name__ == "__main__":
    check()
