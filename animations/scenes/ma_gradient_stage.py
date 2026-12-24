"""Drawing layer of "in which direction is the climb steepest?" (math_analysis/active_videos/gradient/PLAN.md, script version 2).

`Picture` is one sheet of paper (the map, a horizontal rectangle) and one surface z = fn(x, y) above it over an oval piece of the plane, with
arrows that lie on the map, arrows and steps above it, posts, dots, words. Points are (x, y, z) in the coordinates of the function; the map lies
`below` screen units under the height 0, `low(xy)` gives a point of it. fn may read numbers that change with the time (Tracks).

Three pictures use it:
- `slope_piece`: the ground around the walker in units of the direction arrow, 2x + 4y - c (x² + 2y²). This is the quotient
  (f(P₀ + tv) - f(P₀))/t with t = c, so the microscope (c from 0,8 to 0,08) and the limit are one move; the tangent plane is z = 2x + 4y;
- `hill`: f - 2 over the oval x² + 2y² ≤ 8, so the circles of its net are the level lines and its foot is one of them;
- `claim`: xy/(x² + y²), heights true.

Shapes, strokes, glow, camera, the net and the painting by levels are taken over from ma_saddle_stage.py and ma_two_vars_stage.py (state of
24 December): one colour of see-through net needs no order among its own lines; the map is horizontal and the camera above it, so what lies
below the map is painted first, then the map, then the rest; arrows and dots above the ground are painted on top. Shapes are bare numbers copied into a
fixed pool of manim objects, see _learnings/2026-12-22-2001_swapped-submobjects-leave-ghosts.md.

Self-check without a render (about 5 s):  python scenes/ma_gradient_stage.py
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import CapStyleType, ImageMobject, LineJointType, ValueTracker, VGroup, VMobject  # noqa: E402

from _la3d import (  # noqa: E402,F401  (re-exported for the scene file)
    BG, BLUE, INK, MUTED, ORANGE, RED, Item, Pool, View, _call, _rgb, fit, label, tex,
)
from skew_lines_stage import Film as VoiceFilm, LiveNumber, Track, smooth  # noqa: E402,F401

NONE = np.zeros((1, 4))
ROUND, BUTT = CapStyleType.ROUND, CapStyleType.BUTT
VIEWS = dict(M=dict(phi=56, theta=-68, persp=0.014), T=dict(phi=0, theta=-90, persp=0.0))
BEST = float(np.degrees(np.arctan2(2, 1)))                           # the direction of the gradient (2, 4), from the x axis: 63,4°
SPLIT = float(np.degrees(np.arctan2(4, 3)))                          # the direction (3/5, 4/5): 53,1°
TOP_SLOPE = float(np.sqrt(20))


def slope(deg):
    """The slope at P₀ in the direction deg (from the x axis): 2 v₁ + 4 v₂."""
    a = np.radians(deg)
    return 2 * np.cos(a) + 4 * np.sin(a)


def piece(c):
    """The ground around P₀ in units of the direction arrow: (f(P₀ + c p) - f(P₀)) / c; c is a number or a callable."""
    get = c if callable(c) else (lambda: c)
    return lambda x, y: 2 * x + 4 * y - get() * (x * x + 2 * y * y)


def hill(x, y):
    return 8 - x * x - 2 * y * y                                     # f - 2: the foot of the drawn hill is the level line f = 2


def claim(x, y):
    return x * y / (x * x + y * y)


def ray(deg, r=1.0):
    a = np.radians(deg)
    return np.stack([r * np.cos(a), r * np.sin(a)], axis=-1)


# ---------------------------------------------------------------- shapes (as in ma_two_vars_stage.py and ma_saddle_stage.py)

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
    """The colour of a slope k: ORANGE above 0, RED below, INK where it is 0."""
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

LOW, TOP, LAST = range(3)                                            # painted on the map, above the ground, last of all


def low_band(band):
    return band == LOW


class Picture:
    """Tracks: tall (1: heights as they are, 0: pressed flat into the map), seen (the net is drawn only up to this distance from the point `eye`),
    shine (1: the net glows), glint (the tangent plane lights up), sheen (the map lights up), flare (more glow for arrows that ask for it). Opacities are Items: item.show(), item.hide(), item.to(0.3), item.now()."""

    def __init__(self, scene, fn, half=(1.5, 1.5), U=1.25, V=0.19, below=0.0, sheet=(1.6, 1.6), rings=5, pool=1000, weight=1.0, rim=0.05, **cam):
        self.scene, self.weight, self.items = scene, weight, []
        self.view = Cam(scene, **cam)
        self.master = ValueTracker(1.0)
        self.set_surface(fn, half, U, V, below, sheet, rings, rim)
        self.tall, self.seen, self.shine = Track(scene, 1.0), Track(scene, 99.0), Track(scene, 0.0)
        self.glint, self.sheen, self.flare = (Track(scene, 0.0) for _ in range(3))
        self.eye = np.zeros(2)
        self.map = self._add(self._map, LOW)
        self.net = Item(self, None)
        self.plane = self._add(self._plane, LOW)                     # painted with the ground, see shapes()
        self.items.remove(self.plane)
        self.mob = InkPool(pool)
        self.mob.add_updater(lambda m: m.draw(self.shapes()))
        scene.add(self.mob)

    def set_surface(self, fn, half, U, V, below, sheet, rings=5, rim=0.05):
        """half: the half axes of the oval piece of the plane; U, V: screen units for one unit of the plane and of height; below: how
        far the map lies under the height 0 (screen units); sheet: half sides of the map; rings: number of circles, or their shares."""
        self.fn, self.half, self.U, self.V, self.below, self.sheet, self.rim = fn, np.asarray(half, float), U, V, below, sheet, rim
        self.rings = np.linspace(0, 1, rings + 1)[1:] if np.ndim(rings) == 0 else np.asarray(rings, float)
        self.angles = np.arange(0, 361, 15.0)

    def _add(self, build, band=TOP):
        item = Item(self, build)
        item.band = band
        self.items.append(item)
        return item

    # ---- places
    def w(self, p):
        """Coordinates of the function -> the camera's coordinates; a height below -900 means: on the map."""
        p = np.asarray(p, float)
        z = p[..., 2]
        out = np.empty_like(p)
        out[..., :2] = p[..., :2] * self.U
        out[..., 2] = np.where(z < -900, -self.below, z * self.V * self.tall())
        return out

    def on(self, X):
        return self.view.screen(self.w(np.atleast_2d(np.asarray(X, float))))

    def at(self, p):
        return self.on([p])[0]

    def low(self, xy):
        """The points of the map under the points xy of the plane."""
        xy = np.atleast_2d(np.asarray(xy, float))
        return np.column_stack([xy, np.full(len(xy), -999.0)])

    def up(self, xy):
        """The points of the ground over the points xy of the plane."""
        xy = np.atleast_2d(np.asarray(xy, float))
        return np.column_stack([xy, self.fn(xy[:, 0], xy[:, 1])])

    def near(self, W):
        """0 far, 1 near: nearer parts of the net are brighter."""
        return 0.5 + 0.5 * np.clip(self.view.depth(W) / (self.U * self.half.max()), -1, 1)

    # ---- the frame
    def shapes(self):
        a = self.master.get_value()
        if a < 0.004:
            return []
        on = lambda band: [s for i in self.items if i.band == band and i.op.get_value() > 0.003
                           for s in i.build(i.op.get_value(), i.grown.get_value())]
        under, over = self.surface()
        flat = self.plane.op.get_value()
        out = under + on(LOW) + over + (self._plane(flat, 1.0) if flat > 0.003 else []) + on(TOP) + on(LAST)
        if self.weight != 1:
            for s in out:
                s.stroke_width = s.stroke_width * self.weight
        return [s.fade(a) for s in out] if a < 0.999 else out

    # ---- the ground
    def _strength(self, X, W):
        a = (0.30 + 0.42 * self.near(W)) * (1 + 0.55 * self.shine())
        far = self.seen()
        if far < 90:
            a = a * (1 - smooth((np.hypot(X[:, 0] - self.eye[0], X[:, 1] - self.eye[1]) - far) / 0.7 + 1))
        return a

    def _grid(self, angles, shares):
        t = np.radians(angles)
        X = np.empty((len(t), len(shares), 3))
        X[..., 0], X[..., 1] = self.half[0] * np.outer(np.cos(t), shares), self.half[1] * np.outer(np.sin(t), shares)
        X[..., 2] = self.fn(X[..., 0], X[..., 1])
        return X

    def _lines(self, X, o):
        """Screen points, opacities and paths of many lines at once: X is (line, point, 3)."""
        flat = X.reshape(-1, 3)
        W = self.w(flat)
        S = self.view.screen(W).reshape(X.shape)
        return S, o * self._strength(flat, W).reshape(X.shape[:2]), path(S)

    def surface(self):
        """The net and the skin in two lists: below the map and above it."""
        out = ([], [])
        o = self.net.op.get_value()
        if o < 0.004:
            return out
        edges = np.array([self.rim, *self.rings])
        self._skin(out, edges, o)
        X = self._grid(self.angles[:-1], np.linspace(self.rim, 1, 26))                              # the rays
        S, A, P = self._lines(X, o)
        for i in range(len(X)):
            self._runs(out, S[i], X[i, :, 2], A[i], 1.7, P[i])
        T = np.array([np.linspace(lo, lo + 30.0, 14) for lo in np.arange(0, 360, 30.0)])            # the circles, in arcs
        for q in self.rings:
            X = self._grid(T.ravel(), [q]).reshape(len(T), 14, 3)
            S, A, P = self._lines(X, o)
            for i in range(len(T)):
                self._runs(out, S[i], X[i, :, 2], A[i], 2.6 if q == self.rings[-1] else 1.8, P[i])
        return out

    def _above(self, z):
        return z * self.V > -self.below - 1e-9

    def _runs(self, out, xy, z, a, width, pts):
        """A line of the net, cut where it goes through the map."""
        up = self._above((z[1:] + z[:-1]) / 2)
        cut = np.flatnonzero(up[1:] != up[:-1]) + 1
        for i, j in zip([0, *cut], [*cut, len(up)]):
            out[int(up[i])].append(stroke(xy[i:j + 1], BLUE, width, a[i:j + 1], soft=True, stops=9, pts=pts[4 * i:4 * j]))

    def _skin(self, out, edges, o, sub=4):
        """Glass between the lines of the net: almost clear where one looks straight at it, denser where one looks along it."""
        eye = self.view.rot()[2]
        for lo, hi in zip(edges, edges[1:]):
            X = self._grid(self.angles, np.linspace(lo, hi, sub))
            W = self.w(X)
            n = np.cross(W[1:, -1] - W[:-1, 0], W[:-1, -1] - W[1:, 0])
            face = np.abs(n @ eye) / np.maximum(np.linalg.norm(n, axis=1), 1e-9)
            mid = X.mean(axis=1)
            mid = (mid[1:] + mid[:-1]) / 2
            a = o * (0.045 + 0.15 * (1 - face) ** 2.2) * (self._strength(mid, self.w(mid)) + 0.35 * (self._strength(mid, self.w(mid)) > 0.01))
            S = self.view.screen(W.reshape(-1, 3)).reshape(X.shape)
            P = path(np.concatenate([S[:-1], S[1:, ::-1]], axis=1), closed=True)
            up = self._above(mid[:, 2])
            for i in np.flatnonzero(a > 0.004):
                out[int(up[i])].append(Shape(P[i], fill=np.array([[*_rgb(BLUE), a[i]]]), soft=True))

    tangent = staticmethod(lambda x, y: 2 * x + 4 * y)               # the tangent plane of the piece of the slope

    def _plane(self, a, _):
        """The tangent plane over the same piece: a MUTED edge and a breath of colour."""
        t = np.radians(np.linspace(0, 360, 73))
        x, y = self.half[0] * np.cos(t), self.half[1] * np.sin(t)
        xy = self.on(np.column_stack([x, y, self.tangent(x, y)]))
        k = self.glint()
        return [polygon(xy, MUTED, (0.07 + 0.20 * k) * a), stroke(xy, INK if k > 0.02 else MUTED, 2.4 + 1.6 * k, (0.75 + 0.25 * k) * a, soft=True)]

    # ---- the map
    def _map(self, a, _):
        x, y = self.sheet
        edge = self.on(self.low([[-x, -y], [x, -y], [x, y], [-x, y], [-x, -y]]))
        k = self.sheen()
        out = [polygon(edge[:-1], MUTED, (0.085 + 0.13 * k) * a), stroke(edge, MUTED, 1.8 + 1.4 * k, (0.45 + 0.5 * k) * a, soft=True)]
        for e, L in (((1, 0), 1.09 * x), ((0, 1), 1.09 * y)):
            s = self.on(self.low([[-x * e[0], -y * e[1]], [L * e[0], L * e[1]]]))
            d = s[1, :2] - s[0, :2]
            d = d / max(np.linalg.norm(d), 1e-9)
            m, tip = np.array([-d[1], d[0]]), s[1, :2]
            out += [stroke(np.array([s[0, :2], tip - 0.1 * d]), MUTED, 2.0, 0.7 * a, soft=True),
                    polygon([tip, tip - 0.17 * d + 0.07 * m, tip - 0.17 * d - 0.07 * m], MUTED, 0.8 * a)]
        return out

    def ticks(self, xs, ys, size=24):
        """Small strokes on the two axes and their numbers (map seen from above)."""
        def build(a, _):
            out = []
            for v in xs:
                out.append(stroke(self.on(self.low([[v, -0.07], [v, 0.07]])), MUTED, 2.0, 0.9 * a, soft=True))
            for v in ys:
                out.append(stroke(self.on(self.low([[-0.07, v], [0.07, v]])), MUTED, 2.0, 0.9 * a, soft=True))
            return out
        item = self._add(build, LOW)
        words = [self.tag(tex(str(v), size, MUTED), self.low((v, 0))[0], (0.0 if v > 0 else -0.08, -0.25)) for v in xs]
        words += [self.tag(tex(str(v), size, MUTED), self.low((0, v))[0], (-0.27, 0.0)) for v in ys]
        return Pair(item, *words)

    def level_lines(self, heights, color=MUTED, width=2.2, gaps=False):
        """Level lines f = const of the hill on the map; gaps: each line is open where its number stands (number_at)."""
        def build(a, g):
            out = []
            for h in heights:
                gap = self.number_at(h) if gaps else None
                r = np.sqrt((10 - h) / 8)
                wide = 0.0 if gap is None else 0.24 / (self.U * r * self.half.mean()) * 57.3
                t = np.radians(np.linspace((gap or 0) + wide, (gap or 0) + 360 - wide, 97))
                xy = self.on(self.low(np.column_stack([self.half[0] * r * np.cos(t), self.half[1] * r * np.sin(t)])))
                out.append(stroke(xy, color, width, a, soft=True))
            return out
        return self._add(build, LOW)

    @staticmethod
    def number_at(h):
        return 54.0 if h % 2 else 36.0                               # two rows of numbers: the outer lines are close to each other

    def level_at(self, h, deg):
        """The point of the level line f = h at the angle deg of the oval."""
        r, t = np.sqrt((10 - h) / 8), np.radians(deg)
        return np.array([self.half[0] * r * np.cos(t), self.half[1] * r * np.sin(t)])

    # ---- arrows, steps, posts, dots (points may be callables)
    def arrow(self, p, q, color=INK, width=5.0, tip=0.22, glow=0.0, band=TOP, alpha=1.0):
        """A straight arrow from p to q; color and glow may be callables."""
        gp, gq, light = _call(p), _call(q), _call(glow)

        def build(a, g):
            u, v = gp(), gq()
            s = self.on([u, u + g * (v - u) if g < 0.999 and u[2] > -900 else v])[:, :2]
            if g < 0.999 and u[2] < -900:
                s[1] = s[0] + g * (s[1] - s[0])
            size = np.linalg.norm(s[1] - s[0])
            if size < 0.04:
                return []
            d = (s[1] - s[0]) / size
            m, h, c = np.array([-d[1], d[0]]), min(tip, 0.6 * size), color() if callable(color) else color
            line = glowing(np.array([s[0], s[1] - 0.75 * h * d]), c, width, a * alpha, float(light()), BUTT, soft=band == LOW)
            return [*line, polygon([s[1], s[1] - h * d + 0.42 * h * m, s[1] - h * d - 0.42 * h * m], c, a * alpha, soft=band == LOW)]
        return self._add(build, band)

    def seg(self, p, q, color=INK, width=3.4, glow=0.0, alpha=1.0, band=TOP, dashes=0):
        gp, gq = _call(p), _call(q)

        def build(a, g):
            s = self.on([gp(), gq()])[:, :2]
            s[1] = s[0] + g * (s[1] - s[0])
            if np.linalg.norm(s[1] - s[0]) < 0.01:
                return []
            c = color() if callable(color) else color
            if not dashes:
                return glowing(s, c, width, a * alpha, glow, soft=band == LOW)
            k = np.linspace(0, 1, 2 * dashes)
            return [stroke(np.array([s[0] + k[2 * i] * (s[1] - s[0]), s[0] + k[2 * i + 1] * (s[1] - s[0])]), c, width, a * alpha, soft=True) for i in range(dashes)]
        return self._add(build, band)

    def curve(self, points, color=INK, width=3.4, glow=0.0, band=TOP):
        """A line through points() (n, 3)."""
        def build(a, g):
            X = points()
            X = X[:max(2, int(round(g * (len(X) - 1))) + 1)]
            return glowing(self.on(X), color() if callable(color) else color, width, a, glow, soft=True)
        return self._add(build, band)

    def dot(self, p, color=INK, r=0.085, glow=0.9, band=TOP):
        gp, light = _call(p), _call(glow)
        return self._add(lambda a, _: spark(self.at(gp()), color() if callable(color) else color, a, r, float(light())), band)

    def corner(self, p, u, v, size=0.2, color=INK, width=2.6):
        """A right angle on the map at p between the directions u and v (plane vectors)."""
        gp = _call(p)
        u, v = (np.asarray(k, float) / np.linalg.norm(k) * size for k in (u, v))
        return self._add(lambda a, _: [stroke(self.on(self.low(np.array([gp() + u, gp() + u + v, gp() + v]))), color, width, a, soft=True)], LOW)

    def arc(self, a0, a1, r=1.0, color=MUTED, width=3.0, centre=(0, 0)):
        """An arc on the map from the angle a0 to a1 (numbers or callables)."""
        g0, g1 = _call(a0), _call(a1)

        def build(a, g):
            lo, hi = float(g0()), float(g1())
            hi = lo + g * (hi - lo)
            if abs(hi - lo) < 0.3:
                return []
            t = np.linspace(lo, hi, 60)
            return [stroke(self.on(self.low(ray(t, r) + np.asarray(centre))), color, width, a, soft=True)]
        return self._add(build, LOW)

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
        """Flat words beside a point of space; shift is a screen offset or a callable. show(), hide(), to(0.4)."""
        get, off = _call(place), shift if callable(shift) else (lambda: shift)
        op = ValueTracker(0.0)
        base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in mob.get_family() if len(m.points)]

        def follow(m):
            a = op.get_value() * self.master.get_value()
            if a > 0.003:
                m.move_to(self.at(get()) + np.array([*off(), 0.0]))
            for part, fill, line in base:
                part.set_fill(opacity=fill * a)
                part.set_stroke(opacity=line * a)
        mob.add_updater(follow)
        mob.op = op
        mob.show = lambda **kw: op.animate(**kw).set_value(1.0)
        mob.hide = lambda **kw: op.animate(**kw).set_value(0.0)
        mob.to = lambda v, **kw: op.animate(**kw).set_value(v)
        mob.now = lambda v=1.0: (op.set_value(v), mob)[1]
        follow(mob)
        self.scene.add(mob)
        return mob

    def drop(self):
        """Take items that are invisible for good out of the list (between two pictures); the map stays."""
        self.items = [i for i in self.items if i is self.map]


class Pair:
    """Several items that are shown and hidden together; every call gives a list of animations."""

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


# ---------------------------------------------------------------- the two settings of the picture

PIECE = dict(half=(1.52, 1.52), U=1.25, V=0.1875, below=2.1, sheet=(1.6, 1.6), rings=4, rim=0.05)
HILL = dict(half=(np.sqrt(8), 2.0), U=1.1, V=0.31, below=0.0, sheet=(3.0, 2.2), rings=np.sqrt(np.arange(1, 9) / 8), rim=0.04)
CLAIM = dict(half=(1.25, 1.25), U=1.75, V=1.75, below=0.0, sheet=(1.35, 1.35), rings=5, rim=0.055)
AT_PIECE, AT_HILL, AT_CLAIM = dict(x=-3.4, y=0.42, zoom=1.14), dict(x=-3.4, y=0.15, zoom=1.0), dict(x=-3.25, y=0.0, zoom=1.0)
HILL_M = dict(x=0.0, y=-0.75, zoom=1.2)                              # the hill seen from M, alone in the middle of the screen


def small_map(centre, unit, round_=False, heights=(8, 6, 4), color=MUTED):
    """A small map as ordinary manim objects: level lines round the top (ovals, or circles of the round hill) and a dot at the top."""
    out = VGroup()
    c = np.array([*centre, 0.0])
    t = np.linspace(0, 2 * np.pi, 73)
    for h in heights:
        r = np.sqrt(10 - h)
        xy = np.column_stack([r * np.cos(t), r * np.sin(t) / (1 if round_ else np.sqrt(2)), 0 * t])
        out.add(VMobject(stroke_color=color, stroke_width=2.0).set_points(path(c[:2] + unit * xy[:, :2])))
    out.add(VMobject(stroke_width=0, fill_color=INK, fill_opacity=1).set_points(_place(c, 0.055)))
    return out


def flat_arrow(p, q, color=ORANGE, width=4.5, tip=0.17):
    """An arrow as one ordinary manim object (a stroke and a head)."""
    p, q = (np.array([*np.asarray(k, float)[:2], 0.0]) for k in (p, q))
    d = (q - p) / np.linalg.norm(q - p)
    m, h = np.array([-d[1], d[0], 0.0]), min(tip, 0.6 * np.linalg.norm(q - p))
    line = VMobject(stroke_color=color, stroke_width=width).set_points(path(np.array([p, q - 0.75 * h * d])))
    head = VMobject(stroke_width=0, fill_color=color, fill_opacity=1).set_points(path(np.array([q, q - h * d + 0.42 * h * m, q - h * d - 0.42 * h * m]), closed=True))
    return VGroup(line, head)


def Arc_(centre, a0, a1, r, color=INK, width=3.0):
    """An arc as one ordinary manim object, angles in degrees."""
    return VMobject(stroke_color=color, stroke_width=width).set_points(path(np.asarray(centre, float)[:2] + ray(np.linspace(a0, a1, 25), r)))


# ---------------------------------------------------------------- flat things of the right column

class Plot(InkPool):
    """Curves that change every frame: draw() returns shapes; `op` is the opacity. The axes and words are ordinary manim objects."""

    def __init__(self, scene, draw, n=60):
        super().__init__(n)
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


class Cosine:
    """The graph of the slope √20·cos θ, θ from 0° to 360°: ORANGE above 0, RED below; drawn up to the angle upto()."""

    def __init__(self, scene, upto, x=1.85, y=0.05, width=4.4, unit=0.33):
        self.x, self.y, self.width, self.unit, self.upto = x, y, width, unit, upto
        self.light = Track(scene, 1.0)
        self.curve = Plot(scene, self._draw, 60)
        line = lambda p, q, w=2.2, a=1.0: VMobject(stroke_color=MUTED, stroke_width=w, stroke_opacity=a).set_points_as_corners([p, q])
        T = TOP_SLOPE
        self.axes = VGroup(line(self.at(-6, 0), self.at(372, 0)), line(self.at(0, -1.12 * T), self.at(0, 1.18 * T)))
        self.guides = VGroup(line(self.at(0, T), self.at(360, T), 1.4, 0.35), line(self.at(0, -T), self.at(360, -T), 1.4, 0.35))
        self.ticks = VGroup(*[line(self.at(d, -0.25), self.at(d, 0.25)) for d in (90, 180, 270, 360)])
        self.words = VGroup(*[tex(rf"{d}^\circ", 25, MUTED).move_to(self.at(d + dx, -0.95)) for d, dx in ((90, -17), (180, 0), (270, 17), (360, 0))],
                            tex(r"\sqrt{20}", 28, MUTED).move_to(self.at(-32, T)), tex("0", 28, MUTED).move_to(self.at(-17, 0)),
                            tex(r"-\sqrt{20}", 28, MUTED).move_to(self.at(-38, -T)))
        self.name = tex(r"\theta", 34, MUTED).move_to(self.at(384, 0))
        self.flat = [self.axes, self.guides, self.ticks, self.words, self.name]

    def at(self, deg, v):
        return np.array([self.x + self.width * deg / 360, self.y + self.unit * v, 0.0])

    def _draw(self):
        top = float(self.upto())
        if top < 0.5:
            return []
        t = np.unique(np.append(np.linspace(0, top, 181), [d for d in (90.0, 270.0) if d < top]))
        v = TOP_SLOPE * np.cos(np.radians(t))
        out = []
        for lo, hi, c in ((0, 90, ORANGE), (90, 270, RED), (270, 360, ORANGE)):
            k = (t >= lo) & (t <= hi)
            if k.sum() > 1:
                out += glowing(np.array([self.at(d, q) for d, q in zip(t[k], v[k])]), c, 4.8, 1.0, 0.5 * self.light(), soft=True)
        return out

    def dot(self, scene, deg=None, r=0.085):
        """The point of the graph at the present angle, in the colour of its value."""
        get = self.upto if deg is None else _call(deg)
        val = lambda: TOP_SLOPE * np.cos(np.radians(float(get())))
        return Plot(scene, lambda: spark(self.at(float(get()), val()), tone(val(), 0.6), 1.0, r, 0.5), 26)


class Fog(ImageMobject):
    """Fog over the whole screen as one see-through picture (many soft discs on top of each other turned violet and green: 8-bit colours are
    rounded at every layer). It drifts to the right; `clear` is a place of the screen where it is thin, with its size; show(), hide(), to(0.5)."""
    H, W = 270, 480

    def __init__(self, scene, clear=(0.0, 0.0), size=1.6, strength=0.62, speed=14.0, seed=509, title=False):
        rng = np.random.default_rng(seed)
        y, x = np.mgrid[0:self.H, 0:3 * self.W].astype(float)
        cloud = np.zeros_like(x)
        for _ in range(170):
            r = rng.uniform(24, 75)
            cloud += rng.uniform(0.4, 1.0) * np.exp(-(((x - rng.uniform(0, 3 * self.W)) / (1.7 * r)) ** 2 + ((y - rng.uniform(0, self.H)) / (0.75 * r)) ** 2))
        lo, hi = np.percentile(cloud, (3, 97))
        cloud = 0.12 + 0.88 * np.clip((cloud - lo) / (hi - lo), 0, 1)
        X, Y = np.meshgrid(np.linspace(-7.11, 7.11, self.W), np.linspace(4, -4, self.H))
        edge = smooth(np.clip((3.3 - Y) / 2.2, 0, 1)) if title else 1.0      # thin behind the title
        mask = strength * edge * (1 - 0.86 * np.exp(-(((X - clear[0]) / size) ** 2 + ((Y - clear[1]) / size) ** 2)))
        data = np.zeros((self.H, self.W, 4), dtype=np.uint8)
        data[..., :3] = [150, 162, 176]
        super().__init__(data)
        self.height = 7.99
        self.op, t0 = ValueTracker(0.0), scene.renderer.time

        def drift(m):
            a = self.op.get_value()
            if a < 0.003:
                m.pixel_array[..., 3] = 0
                return
            u = max(0.0, 1.9 * self.W - speed * (scene.renderer.time - t0))      # enough for a minute at the slow speed
            k = int(np.floor(u))
            f = u - k
            part = (1 - f) * cloud[:, k:k + self.W] + f * cloud[:, k + 1:k + 1 + self.W]
            m.pixel_array[..., 3] = np.round(255 * a * mask * part).astype(np.uint8)
        drift(self)
        self.add_updater(drift)
        scene.add(self)

    def to(self, v, **kw):
        return self.op.animate(**kw).set_value(v)

    def show(self, **kw):
        return self.to(1.0, **kw)

    def hide(self, **kw):
        return self.to(0.0, **kw)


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
    f = lambda x, y: 10 - x * x - 2 * y * y
    # the pieces are what they say
    for c in (0.8, 0.3, 0.08):
        for p in ((1.0, 0.0), (0.0, 1.0), (-0.4, 0.9), (-1.0, -1.0)):
            assert np.isclose(piece(c)(*p), (f(-1 + c * p[0], -1 + c * p[1]) - 7) / c)
    assert np.isclose(slope(0), 2) and np.isclose(slope(90), 4) and np.isclose(slope(SPLIT), 4.4) and np.isclose(slope(45), 3 * np.sqrt(2))
    assert np.isclose(slope(BEST), TOP_SLOPE) and abs(slope(BEST + 90)) < 1e-12 and np.isclose(slope(BEST + 180), -TOP_SLOPE)
    t = np.linspace(0, 360, 41)
    assert np.allclose(slope(BEST + t), TOP_SLOPE * np.cos(np.radians(t)))
    assert np.allclose(tone(1.0), _rgb(ORANGE)) and np.allclose(tone(-1.0), _rgb(RED)) and np.allclose(tone(0.0), _rgb(INK))
    clock = _Clock()
    # inside the frame; and the circles of the hill are the level lines
    c = Track(clock, 0.8)
    cases = [("piece 1", piece(0.8), PIECE, "M", AT_PIECE), ("piece 10", piece(0.08), PIECE, "M", AT_PIECE), ("hill", hill, HILL, "M", HILL_M),
             ("hill above", hill, HILL, "T", AT_HILL), ("claim", claim, CLAIM, "M", AT_CLAIM)]
    for name, fn, kw, view, at in cases:
        pic = Picture(clock, fn, **kw, **VIEWS[view], **at)
        if view == "T":
            pic.tall = Track(clock, 0.0)
        X = pic._grid(np.arange(0, 360, 5.0), np.linspace(pic.rim, 1, 12)).reshape(-1, 3)
        x, y = pic.sheet
        S = np.vstack([pic.on(X), pic.on(pic.low([[-x, -y], [x, -y], [x, y], [-x, y]]))])
        right = 6.95 if name == "hill" else 0.5                          # the hill has the screen for itself
        assert S[:, 0].min() > -6.95 and S[:, 0].max() < right and S[:, 1].min() > -3.7 and S[:, 1].max() < 3.45, (name, S.min(axis=0), S.max(axis=0))
        print(f"{name:11s} x {S[:, 0].min():.2f} to {S[:, 0].max():.2f}, y {S[:, 1].min():.2f} to {S[:, 1].max():.2f}")
    pic = Picture(clock, hill, **HILL, **VIEWS["T"], **AT_HILL)
    for h in range(2, 10):
        assert np.allclose(f(*pic.level_at(h, 37.0)), h) and np.allclose(hill(*pic._grid([37.0], [np.sqrt((10 - h) / 8)])[0, 0, :2]), h - 2)
    pic.tall = Track(clock, 0.0)
    assert np.allclose(pic.at((1, 0, 5)), [AT_HILL["x"] + HILL["U"], AT_HILL["y"], 0]) and np.allclose(pic.at(pic.low((0, 1))[0])[:2], [AT_HILL["x"], AT_HILL["y"] + HILL["U"]])
    print("ok: slopes, pieces, level lines, camera from above, every picture inside the left part")
    pic = Picture(clock, piece(lambda: c()), **PIECE, **VIEWS["M"], **AT_PIECE)
    pic.net.now(), pic.map.now(), pic.plane.now()
    pic.arrow(pic.low((0, 0))[0], lambda: pic.low(ray(BEST))[0], band=LOW).now()
    pic.arrow((0, 0, 0), lambda: np.array([*ray(BEST), slope(BEST)]), ORANGE, glow=0.8).now()
    n, t0 = 10, time.perf_counter()
    for i in range(n):
        clock.time = 0.01 * i
        shapes = pic.shapes()
    t1 = time.perf_counter()
    for _ in range(n):
        pic.mob.draw(shapes)
    print(f"ground, plane, two arrows: {len(shapes)} shapes, {(t1 - t0) / n * 1000:.1f} ms to compute, {(time.perf_counter() - t1) / n * 1000:.1f} ms to copy")


if __name__ == "__main__":
    check()
