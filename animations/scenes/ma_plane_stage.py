"""Drawing layer of "a surface under the microscope" (math_analysis/active_videos/plane/PLAN.md, script version 2).

`Lens` is one window of the screen, the same for the three surfaces of the video. It shows the piece of a surface around a point, enlarged 1/s times in all
three directions, with the plane that the two partial derivatives give, the error between them (posts and a fence along the edge, RED), points, segments,
words. Everything is measured in steps: one step is UNIT units of the screen at every zoom. The zoom is a track, so the surface, the circles of its net, the
error and the numbers follow it by themselves.

What hides what: the net and the skin of a surface have one colour and are see-through, so their own order cannot be seen; the plane lies under the bowl and
under the third surface everywhere and the camera is above it, so it is painted before them; the second surface goes through its horizontal plane, so its
lines are cut there and painted below, plane, above. Posts, points and lines that stand out are painted on top.

Shapes, strokes, glow and the camera are taken over from ma_two_vars_stage.py (state of 24 December). Shapes are bare numbers copied into a fixed pool of
manim objects, see _learnings/2026-12-22-2001_swapped-submobjects-leave-ghosts.md; sync with the voice comes from skew_lines_stage.py.

Self-check without a render (about 5 s):  python scenes/ma_plane_stage.py
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import RIGHT, UP, CapStyleType, LineJointType, MathTex, Text, ValueTracker, VGroup, VMobject  # noqa: E402

from _la3d import (  # noqa: E402,F401  (re-exported for the scene file)
    BG, BLUE, INK, MUTED, ORANGE, RED, Glyphs, Item, Pool, View, _call, _Raw, _rgb, fit, label, tex,
)
from skew_lines_stage import Film as VoiceFilm, Track, smooth  # noqa: E402,F401

UNIT = 0.56                                                          # screen units for one step, at every zoom
WINDOW = (-6.7, -1.7, -2.75, 2.85)                                   # the lens: x0, x1, y0, y1
HOME = dict(x=-4.2, y=-0.6)                                          # the place of the point P0 in it
VIEWS = dict(B=dict(phi=67, theta=-57, persp=0.012), M=dict(phi=56, theta=-68, persp=0.012), S=dict(phi=82, theta=-68, persp=0.012))      # B: the bowl
NEAR, FAR = 2.3, 3.8                                                 # radius of the piece that is shown, in steps: the bowl, the other two
R0 = 0.1                                                             # where the rays of the net begin
NONE = np.zeros((1, 4))
ROUND, BUTT = CapStyleType.ROUND, CapStyleType.BUTT


# ---------------------------------------------------------------- the surfaces in steps (numbers: check_numbers.py of the video)

def bowl(u, v, s):
    """x² + y² around (1; 1)."""
    return 2 * u + 2 * v + s * (u * u + v * v)


def second(u, v, s):
    """x² y / (x² + y²) around the origin: the same at every zoom."""
    d = np.maximum(u * u + v * v, 1e-18)
    return u * u * v / d


def third(u, v, s):
    """x² y² / (x² + y²) around the origin."""
    d = np.maximum(u * u + v * v, 1e-18)
    return s * u * u * v * v / d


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


# ---------------------------------------------------------------- the lens

BACK, LOW, TOP = range(3)


class Lens:
    """What the microscope shows: one window of the screen, the same for every surface. Everything is measured in steps; the track z is the zoom as a power
    of ten, so the step is s = 10^-z. A surface is fn(u, v, s): its height over the point P0, in steps, at the place (u, v) steps away.

    Tracks: z (zoom), a and b (the slopes of the plane Z = a u + b v), unfold (the net has been opened from the two axes: 0 nothing, 1 whole).
    Items (show(), hide(), to(0.3), grow(), now()): glass (the window), mask with its slits, level (the disc at the height of P0), axes, net (grow: from
    the middle), sheet (the plane; grow: from the middle), fence (RED posts along the edge between plane and surface)."""

    def __init__(self, scene, pool=1500, **cam):
        self.scene, self.items, self.memo = scene, [], None
        self.view = Cam(scene, **{**VIEWS["M"], **HOME, **cam})
        self.master = ValueTracker(1.0)
        for name, v in dict(z=0.0, a=0.0, b=0.0, unfold=1.0).items():
            setattr(self, name, Track(scene, v))
        self.set_surface(second, FAR, 1.0, cut=True)
        self.glass = self._add(self._glass, BACK)
        self.mask = self._add(self._mask, BACK)
        self.slits = []                                              # (direction in degrees, a track: 0 closed, 1 open)
        self.level = self._add(self._level, LOW)
        self.axes = self._add(self._axes, LOW)
        self.net, self.sheet = Item(self, None), Item(self, None)
        self.fence = self._add(self._fence, TOP)
        self.mob = InkPool(pool)
        self.mob.add_updater(lambda m: m.draw(self.shapes()))
        scene.add(self.mob)
        self.names = [self.tag(tex(s, 30, MUTED), lambda e=e: np.array([*(1.1 * self.rim * np.array(e)), 0.0]), sh, follow=self.axes.op)
                      for s, e, sh in (("x", (1.0, 0.0), (0.1, -0.2)), ("y", (0.0, 1.0), lambda: (-0.2, 0.17) if self.view.get("theta") > -62 else (0.22, 0.05)))]

    def set_surface(self, fn, rim, tall, cut=False):
        """rim: the radius of the piece in steps; tall: factor of the heights; cut: the surface goes through its (horizontal) plane."""
        self.fn, self.rim, self.tall, self.cut = fn, rim, tall, cut

    def s(self):
        return 10.0 ** -self.z()

    def _add(self, build, band=TOP):
        item = Item(self, build)
        item.band = band
        self.items.append(item)
        return item

    # ---- places
    def on(self, X):
        """Screen points of an array of points (u, v, height), all in steps."""
        return self.view.screen(np.asarray(X, float) * [UNIT, UNIT, UNIT * self.tall])

    def at(self, p):
        return self.on([p])[0]

    def S(self, u, v):
        """A point of the surface."""
        return np.array([u, v, float(self.fn(u, v, self.s()))])

    def Z(self, u, v):
        """The point of the plane above or below it."""
        return np.array([u, v, self.a() * u + self.b() * v])

    def near(self, X):
        """0 far, 1 near: nearer parts of the net are brighter."""
        W = np.atleast_2d(X) * [UNIT, UNIT, UNIT * self.tall]
        return 0.5 + 0.5 * np.clip(self.view.depth(W) / (UNIT * self.rim), -1, 1)

    # ---- the frame
    def shapes(self):
        on = lambda *bands: [s for i in self.items if i.band in bands and i.op.get_value() > 0.003 for s in i.build(i.op.get_value(), i.grown.get_value())]
        back, a = on(BACK), self.master.get_value()
        if a < 0.004:
            return back
        below, above = self.surface()
        out = on(LOW) + below + self._sheet() + above + on(TOP)
        return back + ([s.fade(a) for s in out] if a < 0.999 else out)

    def _seen(self, deg):
        """How much of the net stands at the angle deg while it opens from the two axes."""
        k = self.unfold()
        if k > 0.999:
            return np.ones(np.shape(deg))
        away = np.abs((np.asarray(deg, float) + 45) % 90 - 45)       # from the nearest axis, 0 to 45
        return smooth((60 * k - away) / 12)

    def circles(self, r1):
        """The circles of the net, (radius in steps, opacity): their true distances are 10^(k/4), so they run outwards under the zoom."""
        z, out = self.z(), []
        for k in range(int(np.floor(4 * (np.log10(0.09 / UNIT) - z))), int(np.ceil(4 * (np.log10(r1) - z))) + 1):
            q = 10 ** (k / 4 + z)
            a = float(smooth((q * UNIT - 0.12) / 0.2) * (1 - smooth((q - 0.86 * self.rim) / (0.12 * self.rim))))
            if q < r1 and a > 0.01:
                out.append((q, a))
        return [*out, (r1, 1.0)]

    def _grid(self, angles, radii):
        """Points of the surface for all angles (degrees) and radii: (angle, radius, 3)."""
        t = np.radians(angles)
        X = np.empty((len(t), len(radii), 3))
        X[..., 0], X[..., 1] = np.outer(np.cos(t), radii), np.outer(np.sin(t), radii)
        X[..., 2] = self.fn(X[..., 0], X[..., 1], self.s())
        return X

    def surface(self):
        """The net and the skin in two lists: below the plane and above it (everything is above it, unless the surface is `cut`)."""
        out, o = ([], []), self.net.op.get_value()
        r1 = R0 + self.net.grown.get_value() * (self.rim - R0)
        if o < 0.004 or r1 < R0 + 0.02:
            return out
        strength = lambda X: 0.30 + 0.42 * self.near(X)
        self._skin(out, r1, o)
        rr = np.linspace(R0, r1, 18)
        turn = np.arange(0, 360, 15.0)
        middle = 0.25 + 0.75 * smooth(rr / (0.45 * self.rim))        # 24 rays meet at the point: paler there
        X = self._grid(turn, rr)
        xy, A = self.on(X.reshape(-1, 3)).reshape(X.shape), o * middle * strength(X.reshape(-1, 3)).reshape(X.shape[:2]) * self._seen(turn)[:, None]
        P = path(xy)
        for i in range(len(X)):
            self._runs(out, xy[i], X[i, :, 2], A[i], 1.8, P[i])
        arcs = np.arange(0, 360, 30.0)
        T = np.array([np.linspace(lo, lo + 30.0, 13) for lo in arcs])
        seen = self._seen(T)
        for q, fade in self.circles(r1):
            E = self._grid(T.ravel(), [q]).reshape(len(arcs), 13, 3)
            xy = self.on(E.reshape(-1, 3)).reshape(E.shape)
            A, P = o * fade * strength(E.reshape(-1, 3)).reshape(E.shape[:2]) * seen, path(xy)
            for i in range(len(arcs)):
                self._runs(out, xy[i], E[i, :, 2], A[i], 2.8 if q == r1 else 1.8, P[i])
        return out

    def _runs(self, out, xy, z, a, width, pts):
        """A line of the net, cut where it goes through the plane."""
        if not self.cut:
            out[1].append(stroke(xy, BLUE, width, a, soft=True, stops=9, pts=pts))
            return
        over = ((z[1:] + z[:-1]) / 2 >= 0).astype(int)
        cut = np.flatnonzero(np.diff(over)) + 1
        for i, j in zip([0, *cut], [*cut, len(over)]):
            out[over[i]].append(stroke(xy[i:j + 1], BLUE, width, a[i:j + 1], soft=True, stops=9, pts=pts[4 * i:4 * j]))

    def _skin(self, out, r1, o):
        """Glass between the lines of the net: almost clear where one looks straight at it, denser where one looks along it."""
        eye = self.view.rot()[2]
        deg = np.arange(0, 361, 7.5)
        X = self._grid(deg, np.linspace(R0, r1, 5))
        W = X * [1, 1, self.tall]
        n = np.cross(W[1:, 1:] - W[:-1, :-1], W[:-1, 1:] - W[1:, :-1])
        face = np.abs(n @ eye) / np.maximum(np.linalg.norm(n, axis=2), 1e-9)
        mid = (X[1:, 1:] + X[:-1, :-1]) / 2
        a = o * (0.05 + 0.17 * (1 - face) ** 2.0) * (1.05 * self.near(mid.reshape(-1, 3)).reshape(face.shape) + 0.35) * self._seen((deg[1:] + deg[:-1]) / 2)[:, None]
        xy = self.on(X.reshape(-1, 3)).reshape(X.shape)
        cells = np.stack([xy[:-1, :-1], xy[:-1, 1:], xy[1:, 1:], xy[1:, :-1]], axis=2)
        P = path(cells, closed=True)
        for i, j in zip(*np.nonzero(a > 0.004)):
            over = 1 if not self.cut or mid[i, j, 2] >= 0 else 0
            out[over].append(Shape(P[i, j], fill=np.array([[*_rgb(BLUE), a[i, j]]]), soft=True))

    # ---- the plane, the fence, the level of the point
    def _ring(self, r, h=None, n=73):
        """The circle of radius r (steps) on the plane, or at the height h."""
        c = ray(np.linspace(0, 360, n), r)
        z = c @ [self.a(), self.b()] if h is None else np.full(n, h)
        return np.column_stack([c, z])

    def _sheet(self):
        a, g = self.sheet.op.get_value(), self.sheet.grown.get_value()
        if a < 0.004 or g < 0.01:
            return []
        r = 1.05 * self.rim * g
        xy = self.on(self._ring(r))
        out = [polygon(xy, ORANGE, 0.13 * a)]
        for deg in range(0, 180, 30):
            e = ray(deg, r)
            ends = [[*(k * e), k * float(e @ [self.a(), self.b()])] for k in (-1, 1)]
            out.append(stroke(self.on(ends), ORANGE, 1.5, 0.26 * a, soft=True))
        return [*out, stroke(xy, ORANGE, 3.0, 0.95 * a, soft=True)]

    def _fence(self, a, g):
        """The error along the edge of the window: from the plane to the surface."""
        deg = np.linspace(0, 360, 73)
        c = ray(deg, self.rim)
        lo = np.column_stack([c, c @ [self.a(), self.b()]])
        hi = np.column_stack([c, self.fn(c[:, 0], c[:, 1], self.s())])
        hi = lo + g * (hi - lo)
        low, high = self.on(lo), self.on(hi)
        out = []
        for i in range(0, 72, 3):
            out.append(polygon([low[i], *high[i:i + 4], *low[i + 3:i:-1]], RED, 0.17 * a))
        for i in range(0, 72, 3):
            if np.linalg.norm(high[i] - low[i]) > 0.012:
                out.append(stroke([low[i], high[i]], RED, 2.8, 0.9 * a, soft=True))
        return out

    def _level(self, a, _):
        xy = self.on(self._ring(self.rim, 0.0))
        return [polygon(xy, MUTED, 0.10 * a), stroke(xy, MUTED, 1.8, 0.6 * a, soft=True)]

    def _axes(self, a, g):
        out = []
        for e in ((1, 0), (0, 1)):
            q = 1.12 * self.rim * np.array([*e, 0.0])
            s = self.on([-q * g, q * g])[:, :2]
            d = (s[1] - s[0]) / max(np.linalg.norm(s[1] - s[0]), 1e-9)
            m, tip = np.array([-d[1], d[0]]), s[1]
            out += [stroke(np.array([s[0], tip - 0.1 * d]), MUTED, 2.4, 0.9 * a, soft=True),
                    polygon([tip, tip - 0.17 * d + 0.07 * m, tip - 0.17 * d - 0.07 * m], MUTED, 0.95 * a)]
        return out

    # ---- the window and its mask
    def _glass(self, a, _):
        xy = rounded(*WINDOW, 0.18)
        return [polygon(xy, INK, 0.035 * a), stroke(np.vstack([xy, xy[:1]]), INK, 2.8, 0.9 * a, soft=True)]

    def _mask(self, a, _):
        """An opaque plate on the glass; the slits are cut into it."""
        x0, x1, y0, y1 = WINDOW
        out = [Shape(path(rounded(x0 + 0.05, x1 - 0.05, y0 + 0.05, y1 - 0.05, 0.15), closed=True), fill=rgba(mix(BG, MUTED, 0.20), a), soft=True)]
        for deg, k in self.slits:
            if k() > 0.01:
                e = 1.13 * self.rim * k() * ray(deg)
                xy = self.on([[*-e, 0.0], [*e, 0.0]])
                out.append(stroke(xy, BG, 27, a, cap=ROUND, soft=True))
        return out

    def slit(self, deg, seconds=1.2, delay=0.0):
        k = Track(self.scene, 0.0)
        k.go(1.0, seconds, delay)
        self.slits.append((deg, k))

    # ---- objects: points may be callables, in steps
    def seg(self, p, q, color=INK, width=4.0, glow=0.0, dashes=0, band=TOP, alpha=1.0, cap=ROUND):
        gp, gq = _call(p), _call(q)

        def build(a, g):
            u, v = gp(), gq()
            v = u + g * (v - u)
            xy = self.on([u, v])
            if g < 1e-3 or np.linalg.norm(xy[1] - xy[0]) < 0.008:
                return []
            if not dashes:
                return glowing(xy, color, width, a * alpha, glow, cap, soft=band == LOW)
            s = np.linspace(0, 1, 2 * dashes)
            return [stroke(self.on([u + s[2 * i] * (v - u), u + s[2 * i + 1] * (v - u)]), color, width, a * alpha, soft=True) for i in range(dashes)]
        return self._add(build, band)

    def section(self, deg, color=BLUE, width=4.5, glow=0.6):
        """The line of the surface over the direction deg, from edge to edge of the piece."""
        def build(a, _):
            c = np.linspace(-self.rim, self.rim, 61)[:, None] * ray(deg)
            return glowing(self.on(np.column_stack([c, self.fn(c[:, 0], c[:, 1], self.s())])), color, width, a, glow, BUTT)
        return self._add(build)

    def post(self, u, v=None, color=RED, width=7.0, glow=0.8):
        """The error over the place (u, v), numbers or a callable that gives both: from the plane to the surface."""
        get = u if callable(u) else (lambda: (u, v))
        return self.seg(lambda: self.Z(*get()), lambda: self.S(*get()), color, width, glow, cap=BUTT)

    def patch(self, r, color=INK, width=3.6, glow=0.6, fill=0.13):
        """All places nearer to P0 than r (a number or a callable) in the horizontal plane; grow(): from the middle."""
        get = _call(r)

        def build(a, g):
            q = float(get()) * g
            if q < 0.02:
                return []
            xy = self.on(self._ring(q, 0.0))
            return [polygon(xy, color, fill * a), *glowing(xy, color, width, a, glow)]
        return self._add(build)

    def dot(self, p, color=INK, r=0.075, glow=0.8, band=TOP):
        gp = _call(p)
        return self._add(lambda a, _: spark(self.at(gp()), color, a, r, glow), band)

    def curve(self, points, color=BLUE, width=5.0, glow=0.5):
        """A flat line on the glass through the screen points points(), (n, 2); it is cut where it leaves the window."""
        x0, x1, y0, y1 = WINDOW

        def build(a, _):
            xy = np.asarray(points(), float)
            ok = (xy[:, 1] > y0 + 0.06) & (xy[:, 1] < y1 - 0.06) & (xy[:, 0] > x0 + 0.05) & (xy[:, 0] < x1 - 0.05)
            return glowing(xy[ok], color, width, a, glow, BUTT) if ok.sum() > 2 else []
        return self._add(build)

    def bracket(self, p, q, side=-0.2, color=INK, width=3.0):
        """The height from p to q, measured beside it: a line with two short ends."""
        gp, gq = _call(p), _call(q)

        def build(a, g):
            s = self.on([gp(), gq()])[:, :2]
            s[1] = s[0] + g * (s[1] - s[0])
            o, e = np.array([side, 0.0]), np.array([0.08, 0.0])
            return [stroke(np.array([s[0] + o, s[1] + o]), color, width, a), *[stroke(np.array([k + o - e, k + o + e]), color, width, a) for k in s]]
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

    def tag(self, mob, place, shift=(0.0, 0.32), follow=None):
        """Flat words beside a point of space; shift is an offset on the screen or a callable. show(), hide(), to(0.4); follow: a tracker whose opacity it shares."""
        get, off = _call(place), shift if callable(shift) else (lambda: shift)
        op = ValueTracker(0.0) if follow is None else follow
        base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in mob.get_family() if len(m.points)]

        def redo(m):
            a = op.get_value() * self.master.get_value()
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


def rounded(x0, x1, y0, y1, r):
    """The corners of a rectangle with round edges."""
    t = np.radians(np.linspace(0, 90, 9))
    out = []
    for k, (cx, cy) in enumerate(((x1 - r, y1 - r), (x0 + r, y1 - r), (x0 + r, y0 + r), (x1 - r, y0 + r))):
        a = t + k * np.pi / 2
        out.append(np.column_stack([cx + r * np.cos(a), cy + r * np.sin(a)]))
    return np.vstack(out)


# ---------------------------------------------------------------- words with formulas

def words(text, size=26, color=INK):
    """One line of Armenian words with formulas between $ signs, all on one baseline (as in ma_zoom_stage.py)."""
    group, x, pieces = VGroup(), 0.0, text.split("$")
    for i, s in enumerate(pieces):
        if not s.strip():
            x += 0.004 * size * (len(s) > 0)
            continue
        m = MathTex(s, "x", font_size=1.38 * size, color=color) if i % 2 else Text(s.strip() + "Ա", font="Arial", font_size=size, color=color)
        last = m.submobjects[-1]                                     # the extra letter gives the baseline and goes
        base = last.get_bottom()[1]
        m.remove(last)
        gap = 0.0 if len(group) == 0 else 0.0045 * size if (s[0] == " " or pieces[i - 1][-1:] == " ") else 0.0012 * size
        m.shift([x + gap - m.get_left()[0], -base, 0])
        x = m.get_right()[0]
        group.add(m)
    return group


# ---------------------------------------------------------------- numbers that run

def two_digits(v):
    """A positive number with two digits that count, decimal comma: 1; 0,63; 0,1; 0,063; 16; 160; 1000."""
    e = int(np.floor(np.log10(v) + 1e-9))
    text = f"{round(v, 1 - e):.{max(0, 1 - e)}f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text.replace(".", ",")


class LiveText(Pool):
    """A number given as text by get(), its left end at x and its middle at y, with still LaTeX in front of it; show(), hide()."""

    def __init__(self, get, x, y, lead=None, size=36, color=INK, gap=0.12):
        super().__init__(48)
        self.op, g = ValueTracker(0.0), Glyphs.of(size)
        base, before, room = y - 0.5 * g.g["0"].height, [], 0.0
        if lead is not None:
            m = MathTex(lead, "0", font_size=size)
            m.shift((base - m[1].get_bottom()[1]) * UP + (x - m.get_left()[0]) * RIGHT)
            before, room = [k.points.copy() for k in m[0].family_members_with_points()], m[0].width + gap
        self.seen = None

        def redo(m):
            a, s = self.op.get_value(), get()
            if (a, s) == self.seen:
                return
            self.seen = (a, s)
            m.draw([] if a < 0.003 else [_Raw(k, color, a) for k in before] + g.text(s, x + room, base, color, a)[0])
        redo(self)
        self.add_updater(redo)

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
    lens = Lens(clock)
    x0, x1, y0, y1 = WINDOW
    for i in (lens.glass, lens.axes, lens.net, lens.sheet, lens.fence):
        i.now()
    # the second surface: the same picture at every zoom that the voice names; the circles stand at the same radii
    lens.set_surface(second, FAR, 1.0, cut=True)
    seen = []
    for z in (0.0, 1.0, 2.0, 3.0):
        lens.z = Track(clock, z)
        below, above = lens.surface()
        assert below and above
        seen.append(np.concatenate([s.points.ravel() for s in below + above]))
    assert all(len(s) == len(seen[0]) and np.allclose(s, seen[0], atol=1e-9) for s in seen), "the second surface changed under the zoom"
    # the error in the lens: s ρ² for the bowl, f for the second, s p for the third; the plane lies under the bowl and the third surface
    t, rr = np.meshgrid(np.radians(np.arange(0, 360, 5)), np.linspace(0.02, 3, 12))
    u, v = rr * np.cos(t), rr * np.sin(t)
    for s in (1.0, 0.25, 0.1, 0.01):
        assert np.allclose(bowl(u, v, s) - 2 * u - 2 * v, s * (u * u + v * v))
        assert np.allclose(((1 + s * u) ** 2 + (1 + s * v) ** 2 - 2) / s, bowl(u, v, s))
        assert np.allclose((s * u) ** 2 * (s * v) / ((s * u) ** 2 + (s * v) ** 2) / s, second(u, v, s)) and (third(u, v, s) >= 0).all()
        assert np.allclose((s * u) ** 2 * (s * v) ** 2 / ((s * u) ** 2 + (s * v) ** 2) / s, third(u, v, s))
    # everything stays inside the window
    for name, fn, rim, tall, slopes, cam in (("bowl", bowl, NEAR, 0.5, (2, 2), "B"), ("second", second, FAR, 1.0, (0, 0), "M"), ("second", second, FAR, 1.0, (0, 0), "S"),
                                             ("third", third, FAR, 1.0, (0, 0), "M")):
        lens.view.jump(**VIEWS[cam])
        lens.set_surface(fn, rim, tall, cut=fn is second)
        lens.a, lens.b = (Track(clock, k) for k in slopes)
        for z in (0.0, 2.0):
            lens.z = Track(clock, z)
            pts = np.vstack([s.points[:, :2] for s in lens.shapes()[2:] if len(s.points)])
            lo, hi = pts.min(axis=0), pts.max(axis=0)
            assert lo[0] > x0 + 0.1 and hi[0] < x1 - 0.1 and lo[1] > y0 + 0.08 and hi[1] < y1 - 0.08, (name, cam, z, lo, hi)
    assert [two_digits(k) for k in (1, 0.1, 0.25, 0.025, 0.0063, 16.2, 40, 1000)] == ["1", "0,1", "0,25", "0,025", "0,0063", "16", "40", "1000"]
    print("ok: scale-free picture, errors, every surface inside the window, number texts")
    clock.time = 0.0
    n = 10
    t0 = time.perf_counter()
    for i in range(n):
        clock.time = 0.01 * i
        shapes = lens.shapes()
    t1 = time.perf_counter()
    for _ in range(n):
        lens.mob.draw(shapes)
    print(f"{len(shapes)} shapes, {(t1 - t0) / n * 1000:.1f} ms to compute, {(time.perf_counter() - t1) / n * 1000:.1f} ms to copy")


if __name__ == "__main__":
    check()
