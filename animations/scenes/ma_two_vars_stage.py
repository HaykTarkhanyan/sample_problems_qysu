"""Drawing layer of "how many ways lead to a point" (math_analysis/active_videos/two_vars/PLAN.md, script version 2).

`Picture` is one floor (the plane, a disc of radius R) with one surface z = fn(x, y) over it, the eps layer, the disc of
radius delta, the ways of a walker, posts, dots, two cones and measuring arrows. Heights are true to scale. A point is
(x, y, z) in the book's coordinates; the origin of the plane stands at a chosen place of the screen.

What hides what, without sorting hundreds of lines (measured by `python scenes/ma_two_vars_stage.py`, see `check()`):

- the net and the glassy skin of a surface have one colour, and see-through paint of one colour gives the same picture in
  any order; nearer parts are only brighter;
- everything that lies in a horizontal plane (the floor with its disc and shadows, the two faces of the eps layer) cuts the
  space into levels, and the camera is always above (phi < 90): so the levels are painted from the lowest to the highest,
  and every piece of the surface goes into its level. This is exact;
- ways, dots and lines that stand out are painted on top, but each of their points knows how many sheets of the surface lie
  between it and the eye (`Picture.veil`) and is paler behind them.

Shapes are bare numbers copied into a fixed pool of manim objects (`InkPool`), see
_learnings/2026-12-22-2001_swapped-submobjects-leave-ghosts.md. Shape, Ink and the strokes are those of the dome of the
evidence video (scenes/evidence_stage.py); camera tracks, sync with the voice and FROM/TO come from skew_lines_stage.py.
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import CapStyleType, LineJointType, ValueTracker, VMobject  # noqa: E402

from _la3d import (  # noqa: E402,F401  (re-exported for the scene file)
    BG, BLUE, INK, MUTED, ORANGE, RED, Item, Pool, View, _call, _rgb, fit, label, tex,
)
from skew_lines_stage import Film as VoiceFilm, LiveNumber, Track, smooth, unit  # noqa: E402,F401

R = 1.25                                                             # radius of the piece of the plane that is shown
R0 = 0.06                                                            # the small hole of every surface at the point itself
NONE = np.zeros((1, 4))
ROUND, BUTT = CapStyleType.ROUND, CapStyleType.BUTT


# ---------------------------------------------------------------- the functions (numbers: check_numbers.py of the video)

def f1(x, y):
    return x * y / (x * x + y * y)


def f2(x, y):
    return x * x * y / (x**4 + y * y)


def f3(x, y):
    return x * x * y / (x * x + y * y)


def f_p(x, y):
    return (x * x - y * y) / (x * x + y * y)


def f_q(x, y):
    return x**3 / (x * x + y * y)


def sheet(x, y):
    return 0.5 + 0.3 * x + 0.2 * y * y


def ray(deg, r=1.0):
    """The point of the plane at the angle deg and the distance r (numbers or arrays)."""
    a = np.radians(deg)
    return np.stack([r * np.cos(a), r * np.sin(a)], axis=-1)


# ---------------------------------------------------------------- shapes (as in evidence_stage.py)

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
    """The points of a manim path (cubic pieces, four points each) through the screen points xy, (..., n, 2 or 3); several
    lines of one length may be done at once. Piece i of a line is the rows 4 i to 4 i + 3, so a part of it is a slice."""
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
    """The colour between a and b."""
    return tuple((1 - k) * np.array(_rgb(a)) + k * np.array(_rgb(b)))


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
    """What the layers of one stroke share: its path, its row of colours and the axis of the gradient. manim has linear
    gradients only, so the opacity runs along the screen x of the curve, or from end to end when the curve is steep."""
    xy = np.asarray(xy, float)
    c = _rgb(color) if isinstance(color, str) else color
    pts = path(xy) if pts is None else pts
    if np.ndim(alpha) == 0:
        return pts, np.array([[*c, min(max(float(alpha), 0.0), 1.0)]]), None
    a = np.asarray(alpha, float)
    top = a.max()
    if top <= 4e-3:                                                  # 1 level of 255
        return None
    low = a.min()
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
    """A line through the screen points xy; alpha is a number or one value per point; pts: its path, if it is known."""
    k = paint(xy, color, alpha, stops, pts)
    return Shape(np.zeros((0, 3))) if k is None else Shape(k[0], stroke=k[1], width=width, grad=k[2], cap=cap, soft=soft)


def _glow(steps=22, reach=8.0):
    """Radii (in dot radii) and opacities of stacked discs that add up to a smooth round glow."""
    rad = np.linspace(reach, 1.0, steps)
    want = np.exp(-((rad / 3.0) ** 1.25))                            # opacity wanted at each radius, 0 at the rim
    want = 0.72 * (want - want[0] * (rad / reach) ** 2)
    out, have = [], 0.0
    for m, w in zip(rad, want):
        out.append((m, (w - have) / (1 - have)))
        have = w
    return out


GLOW = _glow()
LINE_GLOW = ((9, .014), (7, .022), (5.4, .030), (4.1, .042), (3.0, .058), (2.1, .085))


def glowing(xy, color, width, alpha=1.0, glow=1.0, cap=ROUND, soft=False):
    """A stroke with a soft glow; alpha as in stroke()."""
    k = paint(xy, color, alpha)
    if k is None:
        return []
    pts, row, ends = k
    out = [Shape(pts, stroke=row * [1, 1, 1, glow * g], width=width * m, grad=ends, cap=cap, soft=True)
           for m, g in LINE_GLOW] if glow > 0.01 else []
    return [*out, Shape(pts, stroke=row, width=width, grad=ends, cap=cap, soft=soft)]


def spark(c, color, alpha=1.0, r=0.075, glow=1.0, core=None):
    """A bright point with a soft round glow."""
    if alpha < 0.004:
        return []
    out = [disc(c, r * m, color, alpha * glow * a, soft=True) for m, a in GLOW] if glow > 0.01 else []
    return [*out, disc(c, r, core or color, alpha)]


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
            s["sx"], s["sy"] = s["x"], s["y"]                        # the origin projects to (0, 0) before the shift
            self.memo = (t, s)
        return self.memo[1][name]


# ---------------------------------------------------------------- the picture

RINGS = (0.25, 0.5, 0.75, 1.0, R)
FLOOR, SURF, TOP = range(3)


class Picture:
    """Knobs that change with the scene's time are Tracks (`pic.delta.go(0.2, 3.0)`): A, eps (the layer), delta (the disc),
    sweep (the net has been drawn up to this angle, both halves, 180 = whole), cone (the same for the cones), only (1: the
    surface over the rim of the disc and outside it is pale), shine (1: the net glows), broken (1: parts of the surface over the disc that leave the
    layer are RED). Opacities are Items: item.show(), item.hide(), item.to(0.3), item.now()."""

    def __init__(self, scene, fn=sheet, unit_=2.1, pool=1100, slopes=(), weight=1.0, **cam):
        self.scene, self.U, self.weight, self.items = scene, unit_, weight, []
        self.view = Cam(scene, **cam)
        self.master = ValueTracker(1.0)
        self.tall = 1.0                                              # heights are true to scale; no_limit draws them taller, with an axis
        for name, v in dict(A=0.0, eps=0.2, delta=1.0, sweep=180.0, cone=0.0, only=0.0, broken=0.0, grown=1.0, shine=0.0).items():
            setattr(self, name, Track(scene, v))
        self.cone_at = 40.0                                          # the angle where the cones begin (the point P of the scene)
        self.set_surface(fn, slopes)
        self.floor = self._add(self._floor, FLOOR)
        self.round = self._add(self._round, FLOOR)                   # the disc of radius delta
        self.radius = self._add(self._radius, FLOOR)
        self.hole = self._add(self._hole, FLOOR)
        self.layer = Item(self, None)                                # drawn by levels(), not as an item
        self.net = Item(self, None)
        self.cones = self._add(self._cones, TOP)
        self.mob = InkPool(pool)
        self.mob.add_updater(lambda m: m.draw(self.shapes()))
        scene.add(self.mob)
        self.names = [self.tag(tex(s, 30 if unit_ > 1.5 else 26, MUTED), [*(1.27 * R * np.array(e)), 0.0], (0.0, 0.0), follow=self.floor.op,
                               dim=lambda i=i: float(smooth((np.linalg.norm(self.view.rot()[:2, i]) - 0.44) / 0.14)) if self.tall == 1.0 else 0.0)
                      for i, (s, e) in enumerate((("x", (1.0, 0.0)), ("y", (0.0, 1.0))))]

    def set_surface(self, fn, slopes=()):
        """slopes: more rays near the x axis, for the narrow ridge of the second function."""
        self.fn = fn
        extra = [np.degrees(np.arctan(k)) for k in slopes]
        self.angles = np.unique(np.round([*np.arange(0, 180, 7.5), *extra, *[180 - e for e in extra]], 6))      # one half

    def _add(self, build, band=TOP):
        item = Item(self, build)
        item.band = band
        self.items.append(item)
        return item

    # ---- places
    def w(self, p):
        return np.asarray(p, float) * [self.U, self.U, self.U * self.tall]

    def on(self, X):
        """Screen points of an array of points."""
        return self.view.screen(self.w(X))

    def at(self, p):
        return self.on([p])[0]

    def up(self, xy, fn=None):
        """The points of the surface over the points xy of the plane."""
        xy = np.atleast_2d(np.asarray(xy, float))
        return np.column_stack([xy, (fn or self.fn)(xy[:, 0], xy[:, 1])])

    def side(self, z, k=1.0, r=1.12 * R):
        """A point over the rim at the height z, at the right (k = 1) or left (k = -1) border of the picture as one sees it."""
        e = self.view.rot()[0, :2]
        return np.array([*(k * r * e / np.linalg.norm(e)), z])

    def near(self, X):
        """0 far, 1 near: nearer parts of the net are brighter."""
        return 0.5 + 0.5 * np.clip(self.view.depth(self.w(X)) / (self.U * R), -1, 1)

    # ---- how many sheets of the surface are in front of a point
    def veil(self, X, steps=44):
        """1 where nothing is in front of the points X, less behind each sheet of the surface."""
        a = self.net.op.get_value()
        X = np.atleast_2d(np.asarray(X, float))
        if a < 0.02:
            return np.ones(len(X))
        eye = self.view.rot()[2]                                     # towards the camera (persp is small: one direction)
        t = np.linspace(0.05, 2.9 * R, steps)
        Y = X[:, None] + t[None, :, None] * eye
        r = np.hypot(Y[..., 0], Y[..., 1])
        ok = (r > R0) & (r < R)
        with np.errstate(all="ignore"):
            over = Y[..., 2] > np.where(ok, self.fn(np.where(ok, Y[..., 0], 1.0), np.where(ok, Y[..., 1], 1.0)), 0.0)
        cross = (over[:, 1:] != over[:, :-1]) & ok[:, 1:] & ok[:, :-1]
        return 1 - 0.42 * a * (1 - 0.5 ** cross.sum(axis=1)) / 0.5 * 0.75

    # ---- the frame
    def shapes(self):
        a = self.master.get_value()
        if a < 0.004:
            return []
        on = lambda band: [s for i in self.items if i.band == band and i.op.get_value() > 0.003
                           for s in i.build(i.op.get_value(), i.grown.get_value())]
        planes = [(0.0, on(FLOOR))]
        o = self.layer.op.get_value()
        if o > 0.003:
            z0, z1 = self.A() - self.eps(), self.A() + self.eps()
            planes += [(z0, self._plate(z0, o) + self._wall(z0, z1, o)), (z1, self._plate(z1, o))]
        planes.sort(key=lambda p: p[0])
        levels = self.surface([z for z, _ in planes])
        out = levels[0]
        for (_, shapes), net in zip(planes, levels[1:]):
            out = out + shapes + net
        out += on(TOP)
        if self.weight != 1:
            for s in out:
                s.stroke_width = s.stroke_width * self.weight
        return [s.fade(a) for s in out] if a < 0.999 else out

    # ---- the surface
    def _halves(self):
        """The angles (degrees) between which the net stands: a list of rows, one per half, or one closed row."""
        top = float(self.sweep())
        if top >= 180 - 1e-6:
            return [np.concatenate([self.angles, self.angles + 180, [360.0]])]
        if top < 0.05:
            return []
        row = np.append(self.angles[self.angles < top - 0.02], top)
        return [row, row + 180]

    def _strength(self, X, r):
        """Opacity of the net: depth, and the pale part outside the disc."""
        a = (0.30 + 0.42 * self.near(X)) * (1 + 0.55 * self.shine())
        o = self.only()
        if o > 0.003:
            d = self.delta()
            a = a * (1 - o * 0.80 * smooth((r - 0.93 * d) / (0.06 * d)))
        return a

    def surface(self, zs):
        """The net and the skin in len(zs) + 1 lists, from the lowest level to the highest."""
        out = [[] for _ in range(len(zs) + 1)]
        o = self.net.op.get_value()
        if o < 0.004:
            return out
        r1 = R0 + self.grown() * (R - R0)
        edges = np.unique(np.round([R0, *[q for q in RINGS if q < r1], r1, *([self.delta()] if self.only() > 0.003 and
                                                                             R0 < self.delta() < r1 else [])], 6))
        if len(edges) < 2:
            return out
        zs = np.asarray(zs)
        red = self.broken()
        lim = (self.A(), self.eps(), self.delta())
        for row in self._halves():
            self._skin(out, zs, row, edges, o)
            # the rays
            rr = np.unique(np.concatenate([np.geomspace(R0, r1, 22), np.linspace(R0, r1, 12)]))
            turn = row[:-1] if row[-1] - row[0] > 359.9 else row
            X = self._grid(turn, rr)
            S, A = self.on(X.reshape(-1, 3)).reshape(X.shape), o * self._strength(X.reshape(-1, 3), np.tile(rr, len(X))).reshape(X.shape[:2])
            P = path(S)
            for i in range(len(X)):
                self._runs(out, zs, S[i], X[i, :, 2], A[i], 1.8, P[i])
            if red > 0.01:
                self._red(out, zs, S, X[..., 2], np.broadcast_to(rr, X.shape[:2]), lim, o * red, P)
            # the circles, in arcs short enough for one gradient each
            arcs = np.arange(row[0], row[-1] - 1e-6, 30.0)
            T = np.array([np.linspace(lo, min(lo + 30.0, row[-1]), 14) for lo in arcs])
            E = self._grid(T.ravel(), edges[1:]).reshape(len(arcs), 14, -1, 3).transpose(2, 0, 1, 3)      # (circle, arc, point, 3)
            S, P = self.on(E.reshape(-1, 3)).reshape(E.shape), None
            P = path(S)
            for c, q in enumerate(edges[1:]):
                near = np.full(len(arcs) * 14, q - (1e-3 if q == self.delta() else 0))
                A = o * self._strength(E[c].reshape(-1, 3), near).reshape(len(arcs), 14)
                for i in range(len(arcs)):
                    self._runs(out, zs, S[c, i], E[c, i, :, 2], A[i], 2.6 if q == edges[-1] else 1.8, P[c, i])
                if red > 0.01:
                    self._red(out, zs, S[c], E[c, ..., 2], np.full(E.shape[1:3], q), lim, o * red, P[c])
        return out

    def _grid(self, angles, radii):
        """Points of the surface for all angles (degrees) and radii: (angle, radius, 3)."""
        t = np.radians(angles)
        X = np.empty((len(t), len(radii), 3))
        X[..., 0], X[..., 1] = np.outer(np.cos(t), radii), np.outer(np.sin(t), radii)
        X[..., 2] = self.fn(X[..., 0], X[..., 1])
        return X

    @staticmethod
    def _runs(out, zs, xy, z, a, width, pts, color=BLUE):
        """A line of the net, cut where it goes from one level to the next."""
        mid = (z[1:] + z[:-1]) / 2
        level = np.searchsorted(zs, mid)
        cut = np.flatnonzero(np.diff(level)) + 1
        for i, j in zip([0, *cut], [*cut, len(mid)]):
            out[level[i]].append(stroke(xy[i:j + 1], color, width, a[i:j + 1], soft=True, stops=9, pts=pts[4 * i:4 * j]))

    @staticmethod
    def _red(out, zs, xy, z, r, lim, o, pts):
        """What sticks out of the layer over the open disc, for several lines (line, point, ...) at once."""
        A, eps, d = lim
        bad = (np.abs(z - A) >= eps) & (r < d - 1e-6)
        for n in np.flatnonzero(bad.any(axis=1)):
            flag = np.flatnonzero(np.diff(np.concatenate([[0], bad[n].astype(int), [0]])))
            for i, j in zip(flag[::2], flag[1::2]):
                if j - i > 1:
                    k = int(np.searchsorted(zs, z[n, i:j].mean()))
                    part = pts[n, 4 * i:4 * (j - 1)]
                    out[k] += [Shape(part, stroke=rgba(RED, o * a), width=3.6 * m, soft=True) for m, a in ((5, .06), (3, .10), (1, 1.0))]

    def _skin(self, out, zs, row, edges, o, sub=4):
        """Glass between the lines of the net: almost clear where one looks straight at it, denser where one looks along it.
        The cells end at the lines of the net, so their borders cannot be seen."""
        eye = self.view.rot()[2]
        for lo, hi in zip(edges, edges[1:]):
            X = self._grid(row, np.linspace(lo, hi, sub))
            n = np.cross(X[1:, -1] - X[:-1, 0], X[:-1, -1] - X[1:, 0])
            face = np.abs(n @ eye) / np.maximum(np.linalg.norm(n, axis=1), 1e-9)
            mid = X.mean(axis=1)
            mid = (mid[1:] + mid[:-1]) / 2
            a = o * (0.035 + 0.15 * (1 - face) ** 2.2) * (self._strength(mid, np.full(len(mid), (lo + hi) / 2)) + 0.35)
            S = self.on(X.reshape(-1, 3)).reshape(X.shape)
            P = path(np.concatenate([S[:-1], S[1:, ::-1]], axis=1), closed=True)
            level = np.searchsorted(zs, mid[:, 2])
            for i in np.flatnonzero(a > 0.004):
                out[level[i]].append(Shape(P[i], fill=np.array([[*_rgb(BLUE), a[i]]]), soft=True))

    # ---- things in horizontal planes
    def _circle(self, r, z=0.0, n=73):
        t = np.linspace(0, 360, n)
        return self.on(np.column_stack([ray(t, r), np.full(n, z)]))

    def _floor(self, a, _):
        out = [polygon(self._circle(R), MUTED, 0.075 * a), stroke(self._circle(R), MUTED, 2.0, 0.55 * a, soft=True)]
        L = 1.16 * R
        for e in ((1, 0), (0, 1)):
            p, q = np.array([-L * e[0], -L * e[1], 0]), np.array([L * e[0], L * e[1], 0])
            s = self.on([p, q])
            d = s[1, :2] - s[0, :2]
            d = d / max(np.linalg.norm(d), 1e-9)
            m, tip = np.array([-d[1], d[0]]), s[1, :2]
            out += [stroke(np.array([s[0, :2], tip - 0.1 * d]), MUTED, 2.2, 0.85 * a, soft=True),
                    polygon([tip, tip - 0.17 * d + 0.07 * m, tip - 0.17 * d - 0.07 * m], MUTED, 0.9 * a)]
        return out

    def _round(self, a, _):
        d = self.delta()
        xy = self._circle(d)
        return [polygon(xy, BLUE, 0.20 * a), *glowing(xy, BLUE, 4.0, a, 0.7, soft=True)]

    def _radius(self, a, g):
        d = self.delta()
        p = np.array([*(d * g * ray(-20.0)), 0.0])
        return [stroke(self.on([np.zeros(3), p]), BLUE, 4.0, a, soft=True)]

    def _hole(self, a, _):
        """The point itself is not looked at: a hollow ring on the floor."""
        c = self.at((0, 0, 0))
        return [disc(c, 0.085, BG, a), circle(c, 0.085, 3.0, INK, a)]

    def _plate(self, z, a):
        """One face of the eps layer."""
        xy = self._circle(1.10 * R, z)
        return [polygon(xy, ORANGE, 0.055 * a), stroke(xy, ORANGE, 2.4, 0.85 * a, soft=True)]

    def _wall(self, z0, z1, a):
        """The band between the two faces as one sees it from the side; from above it would only be a stripe across the picture."""
        a = a * float(smooth((self.view.get("phi") - 62) / 20))
        if a < 0.004:
            return []
        lo, hi = self._circle(1.10 * R, z0)[:, :2], self._circle(1.10 * R, z1)[:, :2]
        i, j = np.argmin(lo[:, 0]), np.argmax(lo[:, 0])
        xy = np.array([lo[i], lo[j], hi[j], hi[i]])
        return [polygon(xy, ORANGE, 0.09 * a)]

    # ---- the cones z = r and z = -r
    CONE_R = 0.9

    def _cones(self, a, _):
        out, top = [], float(self.cone())
        if top < 0.05:
            return out
        c = self.CONE_R
        a = a * float(smooth(top / 6))                               # nothing appears or goes from one frame to the next
        lit = float(smooth(top / 10) * (1 - smooth((top - 160) / 19)))      # the moving lines are bright while they move
        row = np.append(np.arange(0, 180, 15.0)[np.arange(0, 180, 15.0) < top - 0.02], min(top, 180.0))
        for s in (-1, 1):
            for half in (0, 180):
                for i, t in enumerate(row):
                    p = np.array([*ray(t + half + self.cone_at, c), s * c])
                    xy = self.on([p * (R0 / c), p])
                    out.append(stroke(xy, MUTED, 1.7, 0.55 * a, soft=True))
                    if i == len(row) - 1 and lit > 0.01:
                        out.append(stroke(xy, INK, 3.2, 0.95 * a * lit, soft=True))
                for q, w in ((0.45, 1.5), (c, 2.4)):
                    t = np.linspace(half, half + min(top, 180.0), 40)
                    out.append(stroke(self.on(np.column_stack([ray(t + self.cone_at, q), np.full(40, s * q)])), MUTED, w, 0.62 * a, soft=True))
        return out

    # ---- objects: points may be callables
    def seg(self, p, q, color=INK, width=4.0, glow=0.0, dashes=0, band=TOP, alpha=1.0, cap=ROUND):
        gp, gq = _call(p), _call(q)

        def build(a, g):
            u, v = gp(), gq()
            v = u + g * (v - u)
            if g < 1e-3 or np.linalg.norm(v - u) < 1e-6:
                return []
            if not dashes:
                return glowing(self.on([u, v]), color, width, a * alpha, glow, cap, soft=band == FLOOR)
            s = np.linspace(0, 1, 2 * dashes)
            return [stroke(self.on([u + s[2 * i] * (v - u), u + s[2 * i + 1] * (v - u)]), color, width, a * alpha, soft=True)
                    for i in range(dashes)]
        return self._add(build, band)

    def dot(self, p, color=INK, r=0.08, glow=0.9, band=TOP):
        """color may be a callable that returns a colour."""
        gp = _call(p)
        return self._add(lambda a, _: spark(self.at(gp()), color() if callable(color) else color, a, r, glow), band)

    def curve(self, points, color=INK, width=4.5, glow=0.6, band=TOP, alpha=1.0, veil=False, head=0.0):
        """A line through points() (n, 3); it is drawn from its first point (grow); head: length of an arrow head."""
        def build(a, g):
            X = points()
            if g < 1e-3 or len(X) < 2:
                return []
            X = X[:max(2, int(round(g * (len(X) - 1))) + 1)]
            v = a * alpha * (self.veil(X) if veil else 1.0)
            xy, c = self.on(X), color() if callable(color) else color
            out = glowing(xy, c, width, v, glow, soft=band == FLOOR)
            if head > 0:
                e = xy[-1, :2] - xy[-min(3, len(xy)), :2]
                e = e / max(np.linalg.norm(e), 1e-9)
                m, tip = np.array([-e[1], e[0]]), xy[-1, :2] + 0.6 * head * e
                out.append(polygon([tip, tip - head * e + 0.42 * head * m, tip - head * e - 0.42 * head * m], c, a * alpha))
            return out
        return self._add(build, band)

    def measure(self, p, q, color=INK, width=3.4, tip=0.16):
        """An arrow with two heads between two points."""
        gp, gq = _call(p), _call(q)

        def build(a, _):
            s = self.on([gp(), gq()])[:, :2]
            size = np.linalg.norm(s[1] - s[0])
            if size < 0.03:
                return []
            d = (s[1] - s[0]) / size
            m, h = np.array([-d[1], d[0]]), min(tip, 0.42 * size)
            out = [stroke(np.array([s[0] + 0.7 * h * d, s[1] - 0.7 * h * d]), color, width, a)]
            for e, k in ((s[0], 1), (s[1], -1)):
                out.append(polygon([e, e + k * h * d + 0.42 * h * m, e + k * h * d - 0.42 * h * m], color, a, soft=False))
            return out
        return self._add(build)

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

    def tag(self, mob, place, shift=(0.0, 0.32), follow=None, dim=None):
        """Flat words beside a point of space; shift is a screen offset or a callable. show(), hide(), to(0.4);
        follow: a tracker whose opacity it shares; dim: a callable factor of the opacity."""
        get, off = _call(place), shift if callable(shift) else (lambda: shift)
        op = ValueTracker(0.0) if follow is None else follow
        base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in mob.get_family() if len(m.points)]

        def redo(m):
            a = op.get_value() * self.master.get_value() * (1.0 if dim is None else dim())
            if a > 0.003:
                m.move_to(self.at(get()) + np.array([*off(), 0.0]))
            for part, fill, line in base:
                part.set_fill(opacity=fill * a)
                part.set_stroke(opacity=line * a)
        mob.add_updater(redo)
        mob.op = op
        mob.show = lambda **kw: op.animate(**kw).set_value(1.0)
        mob.hide = lambda **kw: op.animate(**kw).set_value(0.0)
        mob.to = lambda v, **kw: op.animate(**kw).set_value(v)
        redo(mob)
        self.scene.add(mob)
        return mob

    def way(self, paths, fn=None, **kw):
        return Way(self, paths, fn, **kw)


class Way:
    """A way to the origin and the one who walks it. paths: a function (or several) that gives the points of the plane for an
    array of s from 0 (outside) to 1 (at the point); several is walked at the same time. Tracks: s (how far the walkers are), lift (0: on the floor, 1: at the
    height of the function), red (0 INK, 1 RED). Items: line (the way at its height), shadow (the way on the floor, when it is
    lifted), walker (dots with their posts)."""

    def __init__(self, pic, paths, fn=None, width=4.6, n=64, start=0.0, veil=True, shade=0.5):
        self.pic, self.paths, self.fn = pic, paths if isinstance(paths, (list, tuple)) else [paths], fn
        self.s, self.lift, self.red = Track(pic.scene, start), Track(pic.scene, 0.0), Track(pic.scene, 0.0)
        self.width, self.n, self.use_veil, self.shade = width, n, veil, shade
        self.shadow = pic._add(self._shadow, FLOOR)
        self.line = pic._add(self._line, TOP)
        self.walker = pic._add(self._walker, TOP)
        self.glow = ValueTracker(0.6)
        self.thick, self.bold = None, ValueTracker(0.0)              # a callable: radius inside which the way is thicker; how much

    def height(self, xy):
        fn, k = self.fn or self.pic.fn, self.lift()
        return np.zeros(len(xy)) if k < 1e-4 else k * fn(xy[:, 0], xy[:, 1])

    def points(self, go, upto=None):
        s = np.linspace(0, self.s() if upto is None else upto, self.n)
        xy = go(s)
        return np.column_stack([xy, self.height(xy)])

    def color(self):
        k = self.red()
        return INK if k < 1e-3 else mix(INK, RED, k)

    def _shadow(self, a, _):
        k = self.lift()
        if k < 0.02 or self.s() < 1e-3:
            return []
        return [stroke(self.pic.on(self.points(p) * [1, 1, 0]), INK, 2.4, self.shade * k * a, soft=True) for p in self.paths]

    def _line(self, a, _):
        out = []
        if self.s() < 1e-3:
            return out
        for p in self.paths:
            X = self.points(p)
            v = self.pic.veil(X) if self.use_veil and self.lift() > 0.5 else 1.0
            xy = self.pic.on(X)
            out += glowing(xy, self.color(), self.width, a * v, self.glow.get_value() * self.width / 4.6, soft=self.lift() < 0.02)
            bold = self.bold.get_value()
            if self.thick is not None and bold > 0.01:
                inside = np.hypot(X[:, 0], X[:, 1]) < self.thick()
                if inside.sum() > 2:
                    out += glowing(xy[inside], self.color(), (1 + 0.6 * bold) * self.width, a * bold * (v[inside] if np.ndim(v) else v), 0.5)
        return out

    def _walker(self, a, _):
        out = []
        a = a * float(1 - smooth((self.s() - 0.84) / 0.16))          # they go out at the hole: several glows would hide it
        if a < 0.004:
            return out
        for p in self.paths:
            X = self.points(p)[-1]
            if abs(X[2]) > 0.02:
                out.append(stroke(self.pic.on([X * [1, 1, 0], X]), INK, 2.0, 0.5 * a, soft=True))
            out += spark(self.pic.at(X), self.color(), a, 0.085, 1.0)
        return out

    def show(self, **kw):
        return [self.line.show(**kw), self.shadow.show(**kw)]

    def hide(self, **kw):
        return [i.hide(**kw) for i in (self.line, self.shadow, self.walker)]

    def to(self, v):
        return [i.to(v) for i in (self.line, self.shadow)]

    def now(self):
        for i in (self.line, self.shadow):
            i.now()
        return self


def straight(deg, both=True, dense=False):
    """The line through the origin at the angle deg, walked from outside to the hole; deg may be a callable. dense: more
    points near the hole, for a line whose height changes fast there."""
    get = deg if callable(deg) else (lambda: deg)
    rad = (lambda s: R * (R0 / R) ** s) if dense else (lambda s: R + s * (R0 - R))
    one = lambda s: ray(get(), rad(s))
    return [one, lambda s: -ray(get(), rad(s))] if both else [one]


def bent(first, turn):
    """A smooth curve into the origin: it arrives in the direction `first` (degrees) and has turned by `turn` since the rim."""
    return lambda s: ray(first + turn * (R + s * (R0 - R)) / R, R + s * (R0 - R))


def spiral(first, turns):
    return lambda s: ray(first + 360 * turns * (1 - s), R + s * (R0 - R))


X_END = np.sqrt((np.sqrt(1 + 4 * R * R) - 1) / 2)                    # the parabola y = x² leaves the floor disc here


def parabola(sign):
    end = R0 * 0.999                                                 # x where it reaches the hole
    x = lambda s: X_END + np.asarray(s) * (end - X_END)
    return lambda s: np.stack([sign * x(s), x(s) ** 2], axis=-1)


# ---------------------------------------------------------------- the narrated scene

class Film(VoiceFilm):
    """The base of the skew lines video (cues from the pauses of the voice, camera moves under everything else, a part of the
    beats alone) with the environment variables of the analysis videos, and the stop that all five of them share."""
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


VIEWS = dict(T=dict(phi=0, theta=-90, persp=0.0), M=dict(phi=56, theta=-68, persp=0.018), S=dict(phi=86, theta=-68, persp=0.018))


def check():
    clock = _Clock()
    pic = Picture(clock, fn=f1, x=-2.9, y=0.25, **VIEWS["M"])
    # the camera: from above x runs to the right and y upwards, one unit is U long; the origin stays where it was put
    pic.view.jump(**VIEWS["T"])
    assert np.allclose(pic.at((1, 0, 0)), [-2.9 + pic.U, 0.25, 0]) and np.allclose(pic.at((0, 1, 0)), [-2.9, 0.25 + pic.U, 0])
    for v in VIEWS.values():
        pic.view.jump(**v)
        assert np.allclose(pic.at((0, 0, 0))[:2], [-2.9, 0.25])
        assert np.isclose(pic.view.rot()[2, 2], np.cos(np.radians(v["phi"]))) and pic.view.rot()[2, 2] > 0      # from above
    # levels: a sight line from the eye meets horizontal planes from the highest to the lowest, so painting upwards is right;
    # and every piece of the net lies on the right side of every plane, up to one step along the line
    pic.view.jump(**VIEWS["M"])
    pic.net.now()
    zs = [-0.25, 0.0, 0.25]
    for fn, slopes in ((f1, ()), (f2, SLOPES), (f3, ()), (sheet, ())):
        pic.set_surface(fn, slopes)
        lists, worst = [], 0.0
        real, seen = Picture._runs, []
        Picture._runs = staticmethod(lambda out, zs_, xy, z, *more: (seen.append((np.searchsorted(zs_, (z[1:] + z[:-1]) / 2), z)),
                                                                     real(out, zs_, xy, z, *more)))
        lists = pic.surface(zs)
        Picture._runs = staticmethod(real)
        for level, z in seen:
            lo, hi = np.minimum(z[1:], z[:-1]), np.maximum(z[1:], z[:-1])
            for i, c in enumerate(zs):
                worst = max(worst, np.max(np.where(level > i, c - lo, hi - c), initial=0.0) if len(z) else 0.0)
        assert len(lists) == 4 and worst < 0.13, (fn.__name__, worst)
    # the veil: a point under the ridge of f2 is behind one sheet, a point above everything is not
    pic.set_surface(f2, SLOPES)
    v = pic.veil([[0.0, 0.0, 0.9], [0.5, 0.25, 0.51], [0.5, 0.26, -0.3]])
    assert v[0] == 1.0 and v[1] > 0.99 and v[2] < 0.8, v
    # the hole: nothing of any surface is nearer to the axis than R0, the first function keeps its opening
    for fn in (f1, f2, f3, sheet, f_p, f_q):
        pic.set_surface(fn, SLOPES if fn is f2 else ())
        for row in pic._halves():
            assert np.allclose(np.hypot(*ray(row, R0).T), R0)
    # the crossing point of `crest` is on the line, on the parabola and at the height 1/2, for every k that is shown
    for k in np.geomspace(0.05, 0.8, 9):
        assert np.isclose(f2(k, k * k), 0.5) and np.isclose(np.degrees(np.arctan2(k * k, k)), np.degrees(np.arctan(k)))
        assert np.hypot(k, k * k) < R
    s = np.linspace(0, 1, 200)
    way = parabola(-1)(s)
    assert np.allclose(f2(*way.T), 0.5) and np.isclose(np.hypot(*way[0]), R) and np.hypot(*way[-1]) < 1.01 * R0
    # the turning line draws the net exactly where it has been, both halves at one height
    for deg in (0.0, 31.0, 45.0, 90.0, 135.0, 180.0):
        a, b = ray(deg, 0.7), -ray(deg, 0.7)
        assert np.isclose(f1(*a), np.sin(2 * np.radians(deg)) / 2, atol=1e-12) and np.isclose(f1(*a), f1(*b))
    pic.set_surface(f1)
    pic.sweep = Track(clock, 100.0)
    rows = pic._halves()
    assert len(rows) == 2 and rows[0][-1] == 100.0 and rows[1][0] == 180.0 and np.all(np.diff(rows[0]) > 0)
    # inside the frame: every picture of the video with room for the right column (x < 1) and the caption (y > -2.45)
    for name, fn, extra in (("M", f1, {}), ("S", f1, dict(zoom=1.12)), ("M", f2, {}), ("M", f3, {}), ("M", sheet, {}), ("S", f3, dict(zoom=0.95))):
        pic.view.jump(**VIEWS[name], **{"zoom": 1.0, **extra})
        t = np.linspace(0, 360, 361)
        X = np.vstack([pic.up(ray(t, q), fn) for q in (0.2, 0.6, 0.92, R)])
        if fn is f3 and extra:
            X = np.vstack([X, *[np.column_stack([ray(t, 0.9), np.full(361, z)]) for z in (-0.9, 0.9)]])
        S_ = pic.on(X)
        assert S_[:, 0].max() < 0.9 and S_[:, 0].min() > -6.9 and S_[:, 1].min() > -2.45 and S_[:, 1].max() < 3.3, (name, fn.__name__, S_.min(axis=0), S_.max(axis=0))
    print("ok: camera, levels, veil, hole, crossing points at 1/2, turning line, every surface inside the left part")
    # the cost of one frame: numbers for the shapes, then copied into the pool
    for name, setup in COSTS.items():
        clock.time = 0.0
        pic = Picture(clock, fn=f1, x=-2.9, y=0.25, **VIEWS["M"])
        setup(pic)
        n = 12
        t0 = time.perf_counter()
        for i in range(n):
            clock.time = 0.01 * i                                    # a new time: nothing is taken from the memo
            shapes = pic.shapes()
        t1 = time.perf_counter()
        for _ in range(n):
            pic.mob.draw(shapes)
        t2 = time.perf_counter()
        print(f"{name:34s} {len(shapes):5d} shapes, {(t1 - t0) / n * 1000:5.1f} ms to compute, {(t2 - t1) / n * 1000:4.1f} ms to copy")


SLOPES = (0.03, 0.05, 0.1, 0.2)                                      # more rays where the ridge of f2 is narrow


def _cost_turn(pic):
    pic.net.now(), pic.floor.now(), pic.hole.now()
    w = pic.way(straight(120.0), start=1.0, veil=False).now()
    w.lift = Track(pic.scene, 1.0)


def _cost_definition(pic):
    pic.set_surface(sheet)
    for i in (pic.net, pic.floor, pic.hole, pic.layer, pic.round):
        i.now()
    pic.A, pic.eps, pic.broken = Track(pic.scene, 0.5), Track(pic.scene, 0.2), Track(pic.scene, 1.0)


def _cost_crest(pic):
    pic.set_surface(f2, SLOPES)
    for i in (pic.net, pic.floor, pic.hole, pic.round):
        i.now()
    for path in ([parabola(1), parabola(-1)], straight(20.0)):
        w = pic.way(path, start=1.0).now()
        w.lift = Track(pic.scene, 1.0)
        w.walker.now()


def _cost_cones(pic):
    pic.set_surface(f3)
    for i in (pic.net, pic.floor, pic.hole, pic.layer, pic.round, pic.cones):
        i.now()
    pic.cone, pic.only, pic.eps, pic.delta = (Track(pic.scene, v) for v in (180.0, 1.0, 0.5, 0.5))
    for path in (straight(30.0), [parabola(1)], [spiral(20, 1.2)]):
        w = pic.way(path, start=0.8).now()
        w.lift = Track(pic.scene, 1.0)
        w.walker.now()


COSTS = {"turn: whole net and the line": _cost_turn, "definition: layer, disc, red parts": _cost_definition,
         "crest: ridge, line, veil": _cost_crest, "cones: layer, disc, three walkers": _cost_cones}


if __name__ == "__main__":
    check()
