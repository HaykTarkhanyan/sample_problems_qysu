"""Drawing layer of the video "can evidence make a judge less certain?" (information_theory/evidence/BRIEF.md).

One world for the flat curve and for the dome, so that the turn needs no swap of pictures:

- a distribution (p1, p2, p3) is the point `ground(p)` of a triangle on the floor z = 0, its entropy is the height;
- the side p3 = 0 lies on y = 0 with p1 running from 0 to 1, so from phi = 90, theta = -90 without perspective one sees
  exactly the entropy curve h(p1) over its axis;
- one bit is half as high as the side of the triangle is long (BIT = SIDE / 2), in the flat part and in space.

What hides what. The dome with everything under it is a convex body, because entropy is concave. A line of sight enters a
convex body through its front and leaves it through its back, so "back of the dome, things inside, front of the dome" is
the right order for every view and every frame; the pieces of the front never overlap each other, nor do those of the
back. Nothing has to be sorted. `check()` tests this and the normals (python scenes/evidence_stage.py, about 1 s).

Shapes are bare numbers (`Shape`) copied into a fixed pool of manim objects (`InkPool`), see
_learnings/2026-12-22-2001_swapped-submobjects-leave-ghosts.md. A stroke may change its opacity along the way.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import CapStyleType, LineJointType, MathTex, ValueTracker, VMobject, Wait, config, logger  # noqa: E402

from _la3d import (  # noqa: E402,F401
    BG, BLUE, INK, MUTED, ORANGE, RED, Glyphs, LA3DNarrated, Pool, View, _corners, _rgb,
)
from skew_lines_voice import Voice  # noqa: E402

SIDE = 8.8                                # length of the side of the triangle = width of the flat curve
BIT = SIDE / 2                            # height of one bit
ROOT3 = np.sqrt(3.0)
NONE = np.zeros((1, 4))
ROUND, BUTT = CapStyleType.ROUND, CapStyleType.BUTT


# ---------------------------------------------------------------- numbers

def smooth(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def ramp(t, a, b):
    """0 before a, 1 after b, smooth between."""
    return smooth((t - a) / (b - a))


def track(*keys):
    """A path through (time, value, speed) with zero acceleration at the keys: no visible start or stop."""
    keys = [(k[0], np.asarray(k[1], float), np.asarray(k[2] if len(k) > 2 else 0.0, float)) for k in keys]

    def at(t):
        if t <= keys[0][0]:
            return keys[0][1]
        for (t0, a, va), (t1, b, vb) in zip(keys, keys[1:]):
            if t <= t1:
                h = t1 - t0
                x = (t - t0) / h
                s0 = 1 - 10 * x**3 + 15 * x**4 - 6 * x**5
                v0 = x - 6 * x**3 + 8 * x**4 - 3 * x**5
                v1 = -4 * x**3 + 7 * x**4 - 3 * x**5
                return a * s0 + b * (1 - s0) + h * (va * v0 + vb * v1)
        return keys[-1][1]
    return at


def entropy(p):
    """Entropy in bits of the distributions in the last axis of p."""
    p = np.clip(np.asarray(p, float), 0.0, 1.0)
    return -(p * np.log2(np.where(p > 0, p, 1.0))).sum(axis=-1)


def ground(p):
    """The point of the triangle that stands for the distribution p, on the floor."""
    p = np.asarray(p, float)
    return np.stack([SIDE * (p[..., 0] + p[..., 2] / 2), SIDE * ROOT3 / 2 * p[..., 2], 0 * p[..., 0]], axis=-1)


def lift(p, bits=None):
    """The same point at the height `bits` (default: its entropy, that is the point of the dome)."""
    q = ground(p)
    q[..., 2] = BIT * (entropy(p) if bits is None else np.asarray(bits, float))
    return q


def normals(p):
    """Outward unit normals of the dome."""
    p = np.clip(np.asarray(p, float), 1e-7, 1.0)
    a, b = np.log2(p[..., 1] / p[..., 0]), np.log2(p[..., 1] / p[..., 2])      # slopes along p1 and along p3
    k = BIT / SIDE
    n = np.stack([-k * a, -k * (2 * b - a) / ROOT3, np.ones_like(a)], axis=-1)
    return n / np.linalg.norm(n, axis=-1, keepdims=True)


# ---------------------------------------------------------------- shapes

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


def _flat(xy):
    xy = np.asarray(xy, float)
    return np.column_stack([xy[:, :2], np.zeros(len(xy))])


def rgba(color, alpha):
    return np.array([*_rgb(color), min(max(float(alpha), 0.0), 1.0)])


def polygon(xy, color, alpha, soft=True):
    return Shape(_corners(_flat(xy), closed=True), fill=rgba(color, alpha), soft=soft)


_CIRC = np.column_stack([np.cos(np.linspace(0, 2 * np.pi, 41)), np.sin(np.linspace(0, 2 * np.pi, 41))])


def disc(c, r, color, alpha, soft=False):
    return Shape(_corners(_flat(np.asarray(c)[:2] + r * _CIRC)), fill=rgba(color, alpha), soft=soft)


def circle(c, r, width, color, alpha):
    return Shape(_corners(_flat(np.asarray(c)[:2] + r * _CIRC)), stroke=rgba(color, alpha), width=width, soft=True)


def stroke(xy, color, width, alpha=1.0, cap=BUTT, soft=False, stops=18):
    """A line through the screen points xy; alpha is a number or one value per point. manim has linear gradients only,
    so the opacity runs along the screen x of the curve (every section of the dome is single-valued in x), or along the
    line from end to end when the curve is steep."""
    if np.ndim(alpha) == 0:
        return Shape(_corners(_flat(xy)), stroke=rgba(color, alpha), width=width, cap=cap, soft=soft)
    a = np.asarray(alpha, float)
    seen = np.flatnonzero(a > 4e-3)                                  # only the part that can be seen (1 level of 255)
    if len(seen) == 0:
        return Shape(np.zeros((0, 3)))
    i, j = max(seen[0] - 1, 0), min(seen[-1] + 2, len(a))
    xy, a = np.asarray(xy)[i:j], a[i:j]
    pts = _corners(_flat(xy))
    d = xy[-1, :2] - xy[0, :2]
    axis = np.array([1.0, 0.0]) if abs(d[0]) > 0.25 * abs(d[1]) else d / max(np.linalg.norm(d), 1e-9)
    s = (xy[:, :2] - xy[0, :2]) @ axis
    if abs(s[-1] - s[0]) < 0.03:
        return Shape(pts, stroke=rgba(color, a.mean()), width=width, cap=cap, soft=soft)
    order = np.argsort(s)
    u = np.linspace(s.min(), s.max(), stops)
    al = np.interp(u, s[order], a[order])
    grad = tuple(np.array([*(xy[0, :2] + k * axis), 0.0]) for k in (u[0], u[-1]))
    return Shape(pts, stroke=np.column_stack([np.tile(_rgb(color), (stops, 1)), np.clip(al, 0, 1)]), width=width,
                 grad=grad, cap=cap, soft=soft)


def _glow(steps=30, reach=9.0):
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
LINE_GLOW = ((10, .010), (8.4, .013), (7, .017), (5.8, .022), (4.7, .029), (3.7, .038), (2.9, .05), (2.2, .07), (1.6, .10))


def glowing(xy, color, width, alpha=1.0, glow=1.0, cap=ROUND, soft=False):
    """A stroke with a soft glow; alpha as in stroke()."""
    out = [stroke(xy, color, width * m, np.multiply(alpha, glow * g), cap, soft=True) for m, g in LINE_GLOW if glow > 0.01]
    return [*out, stroke(xy, color, width, alpha, cap, soft)]


def spark(c, color, alpha=1.0, r=0.075, glow=1.0, core=None):
    """A bright point with a soft round glow."""
    if alpha < 0.004:
        return []
    out = [disc(c, r * m, color, alpha * glow * a, soft=True) for m, a in GLOW] if glow > 0.01 else []
    return [*out, disc(c, r, core or color, alpha)]


_spark = spark


# ---------------------------------------------------------------- the dome

def section(axis, c, n=61):
    """Points of the section p[axis] = c, dense near its ends, where the dome is steep. The others run so that a section
    p3 = c goes from p1 = 0 to p1 = 1 - c."""
    s = np.sin(np.linspace(0, np.pi / 2, n)) ** 2
    p = np.empty((n, 3))
    a, b = [(1, 2), (0, 2), (0, 1)][axis]
    p[:, axis], p[:, a], p[:, b] = c, (1 - c) * s, (1 - c) * (1 - s)
    return p


class Dome:
    """The dome as a see-through net (three families of sections) with a faint glassy skin. Everything is computed once;
    a frame only projects the points. `net(...)`, `skin(...)` return shapes for the back or for the front."""
    LEVELS = (0.05, 0.14, 0.26, 0.40, 0.55, 0.71, 0.87)

    def __init__(self, view, levels=LEVELS, cells=20):
        self.view = view
        self.lines = [self._prepare(section(axis, c)) for axis in range(3) for c in levels]
        self.sides = [self._prepare(section(axis, 0.0, 121)) for axis in range(3)]   # over the sides of the triangle
        # the skin: a triangular lattice, finer near the sides, two triangles to a cell
        g = lambda k: np.sin(np.pi / 2 * k / cells) ** 1.5
        node = lambda i, j: np.array([g(i), g(j), g(cells - i - j)]) / (g(i) + g(j) + g(cells - i - j))
        cell = np.array([[node(i, j), node(i + 1, j), node(i + 1, j + 1) if i + j < cells - 1 else node(i, j + 1), node(i, j + 1)]
                         for i in range(cells) for j in range(cells - i)])
        self.cells, self.normal, self.back = lift(cell), normals(cell), cell[..., 2]     # (cell, corner, ...)
        middle = cell.mean(axis=1)
        self.middle, self.up = lift(middle), normals(middle)

    @staticmethod
    def _prepare(p):
        return p, lift(p), normals(p)

    def facing(self, X, n):
        """Cosine between the normals and the direction to the camera: > 0 on the side one sees from outside."""
        k = self.view.get("persp")
        to = self.view.rot()[2] - k * X                              # (eye - X) scaled; without perspective: the axis
        return (n * to).sum(axis=-1) / np.linalg.norm(to, axis=-1)

    def rim(self, n=181):
        """The outline of the dome as distributions, exact. Its points are where a plane through the eye touches the
        dome, and the dome's highest point in the direction w has a closed form: p_i ~ 2 ** (w . corner_i / (w_z BIT)).
        The planes turn about the view axis; without perspective they contain it, else they are tilted towards the eye."""
        r, k, corners = self.view.rot(), self.view.get("persp"), ground(np.eye(3))
        a = np.linspace(0, np.pi, n + 2)[1:-1, None]
        flat = np.cos(a) * r[0] + np.sin(a) * r[1]
        tilt = np.zeros((n, 1))
        for _ in range(6):
            w = flat + tilt * r[2]
            up = np.maximum(w[:, 2:], 1e-3) * BIT
            e = (w[:, :2] @ corners[:, :2].T) / up
            p = np.exp2(e - e.max(axis=1, keepdims=True))
            p /= p.sum(axis=1, keepdims=True)
            tilt = k * (w * lift(p)).sum(axis=1, keepdims=True)
        return p

    def outline(self, alpha, grown=1.0, width=2.4, glow=0.35):
        if alpha < 0.01 or grown <= 0:
            return []
        p = self.rim()
        xy, a = self.view.screen(lift(p)), alpha * 0.62 * wave(p[:, 2], grown)
        on = np.concatenate([[0], (a > 4e-3).astype(int), [0]])     # while the dome opens only its two feet are there
        out = []
        for i, j in zip(np.flatnonzero(np.diff(on) == 1), np.flatnonzero(np.diff(on) == -1)):
            if j - i > 1:
                out += glowing(xy[i:j], ORANGE, width, a[i:j], glow, cap=BUTT, soft=True)
        return out

    def skin(self, front, alpha, grown=1.0, base=0.028, rim=0.20):
        """Glass: almost clear where one looks straight at it, denser where one looks along it."""
        if alpha < 0.01 or grown <= 0:
            return []
        m = len(self.cells)
        xy = self.view.screen(self.cells.reshape(-1, 3))[:, :2].reshape(m, 4, 2)
        a = alpha * (base + rim * (1 - np.abs(self.facing(self.cells, self.normal))) ** 2.4) * wave(self.back, grown)
        # each cell gets the linear gradient that fits its corners best: no facets
        c, mean = xy.mean(axis=1), a.mean(axis=1)
        d, e = xy - c[:, None], a - mean[:, None]
        M = np.einsum("mki,mkj->mij", d, d) + 1e-6 * np.eye(2)
        g = np.linalg.solve(M, np.einsum("mki,mk->mi", d, e)[..., None])[..., 0]
        size = np.linalg.norm(g, axis=1)
        s = np.einsum("mki,mi->mk", d, g / np.maximum(size, 1e-9)[:, None])
        lo, hi = s.min(axis=1), s.max(axis=1)
        show = ((self.facing(self.middle, self.up) >= 0) == front) & (a.max(axis=1) > 0.002)
        out = []
        for i in np.flatnonzero(show):
            if size[i] * (hi[i] - lo[i]) < 1e-3:
                out.append(polygon(xy[i], ORANGE, mean[i]))
                continue
            u = g[i] / size[i]
            ends = np.clip(mean[i] + size[i] * np.array([lo[i], hi[i]]), a[i].min(), a[i].max())
            out.append(Shape(_corners(_flat(xy[i]), closed=True), fill=np.array([[*_rgb(ORANGE), x] for x in ends]), soft=True,
                             grad=(np.array([*(c[i] + lo[i] * u), 0.0]), np.array([*(c[i] + hi[i] * u), 0.0]))))
        return out

    def net(self, front, alpha, grown=1.0, width=2.0, calm=None, sides=True):
        """The sections, cut where they turn from the back to the front. Nearer and steeper parts are brighter."""
        if alpha < 0.01 or grown <= 0:
            return []
        out = []
        rows = [(line, width, 1.0) for line in self.lines]
        rows += [(side, 1.9 * width, 1.75) for side in self.sides[:2]] if sides else []
        for (p, X, n), w, strength in rows:
            f = self.facing(X, n)
            on = f >= 0 if front else f < 0
            if not on.any():
                continue
            xy = self.view.screen(X)
            near = 0.5 + 0.5 * np.clip(self.view.depth(X - CENTRE) / (0.55 * SIDE), -1, 1)
            a = strength * alpha * ((0.24 + 0.24 * near) if front else (0.13 + 0.10 * near)) * wave(p[:, 2], grown)
            if calm is not None and front:
                a = a * calm(xy)
            edges = np.flatnonzero(np.diff(np.concatenate([[0], on.astype(int), [0]])))
            for i, j in zip(edges[::2], edges[1::2]):
                i, j = max(i - 1, 0), min(j + 1, len(xy))
                if j - i > 1 and a[i:j].max() > 0.004:
                    out.append(stroke(xy[i:j], ORANGE, w, a[i:j], soft=True))
        return out


CENTRE = np.array([SIDE / 2, SIDE / (2 * ROOT3), 0.6 * BIT])


def wave(back, grown, edge=0.35):
    """The dome opens from its front side p3 = 0 backwards: 1 where it has arrived."""
    return smooth((grown * (1 + edge) - np.asarray(back)) / edge)


# ---------------------------------------------------------------- the film (evidence_narrated.py)

angle = lambda p: 2 * float(np.arcsin(np.sqrt(p)))                   # p = sin^2(a / 2): even steps along the curve
share = lambda a: np.sin(np.asarray(a) / 2) ** 2
edge = lambda p: np.stack([p, 1 - np.asarray(p), 0 * np.asarray(p)], axis=-1)     # a point of the side p3 = 0
FOOT = np.array([SIDE / 2, SIDE / (2 * ROOT3), 0.0])                 # the middle of the triangle: the camera keeps it in place


class Track:
    """A number as a function of the scene's time, made of scheduled moves that join with the same speed."""

    def __init__(self, scene, value):
        self.scene, self.start, self.moves = scene, float(value), []

    def __call__(self, t=None):
        t = self.scene.renderer.time if t is None else t
        for t0, t1, a, b, va, vb in reversed(self.moves):            # the move scheduled last wins
            if t >= t0 - 1e-9:
                x = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
                s0 = 1 - 10 * x**3 + 15 * x**4 - 6 * x**5
                v0 = x - 6 * x**3 + 8 * x**4 - 3 * x**5
                v1 = -4 * x**3 + 7 * x**4 - 3 * x**5
                return a * s0 + b * (1 - s0) + (t1 - t0) * (va * v0 + vb * v1)
        return self.start

    def go(self, b, seconds, delay=0.0, speed=0.0, coast=0.0):
        """Move to b in `seconds`, starting with the present speed and arriving with `speed`; then coast to rest."""
        t0 = self.scene.renderer.time + delay
        t1, a = t0 + seconds, self(t0)
        self.moves.append((t0, t1, a, float(b), (a - self(t0 - 1e-4)) / 1e-4, speed))
        if coast:
            self.moves.append((t1, t1 + coast, float(b), b + speed * coast / 2, speed, 0.0))
        self.scene.moving(t0, t1 + coast)


class Cam(View):
    """The camera as a function of the scene's time; (x, y) is where the middle of the triangle's floor stands."""

    def __init__(self, scene, **state):
        super().__init__(persp=0)
        self.scene, self.memo = scene, (None, None)
        self.tracks = {k: Track(scene, v) for k, v in {**dict(phi=90, theta=-90, zoom=1, persp=0, x=0, y=0), **state}.items()}

    def fly(self, seconds, delay=0.0, drift=None, coast=9.0, **to):
        """Schedule a move. drift = {name: speed}: after it the camera goes on slowly this way and comes to rest."""
        for name, b in to.items():
            v = (drift or {}).get(name, 0.0)
            self.tracks[name].go(b, seconds, delay, v, coast if v else 0.0)
        self.memo = (None, None)

    def jump(self, **to):
        for name, b in to.items():
            self.tracks[name] = Track(self.scene, b)
        self.memo = (None, None)

    def get(self, name):
        t = self.scene.renderer.time
        if self.memo[0] != t:
            s = {k: f(t) for k, f in self.tracks.items()}
            self.memo = (t, s)
            raw = self.rot() @ FOOT
            k = s["zoom"] / (1 - s["persp"] * raw[2])
            s["sx"], s["sy"] = s["x"] - raw[0] * k, s["y"] - raw[1] * k
        return self.memo[1][name]


class Picture:
    """The curve and the dome of the film in one world, drawn as in the test shot. Everything is a knob (a ValueTracker):
    pic.to(old=1, stem=1) gives the animations, pic.set(...) sets at once. Where the points are:

    - flat: `at["o"], at["a"], at["b"]` are places on the curve (angles, see `angle`), so a point glides along it;
    - `pic.places = (old, a, b)` with functions returning distributions replaces them (the dome).
    The weight of A always follows from the balance: the old distribution is the average of the new ones."""
    KNOBS = dict(all=1, bits=0, side=0, drawn=0, curve=1, warm=1, thin=0, old=0, stem=0, a=0, b=0, seg=0, beam=0, disc=0, prop=0,
                 mean=0, gap=0, red=1, level=0, area=0, floor=0, opened=0, point=0, g1=0, g2=0, g3=0, tall=0,
                 bump_old=0, bump_a=0, bump_b=0, bump_mean=0, bump_curve=0, bump_side=0, up=0, down=0, rise=1)

    def __init__(self, scene, pool=900, levels=Dome.LEVELS, weight=1.0, **cam):
        self.scene, self.view, self.weight = scene, Cam(scene, **cam), weight      # weight < 1: thinner lines, smaller points
        self.k = {n: ValueTracker(v) for n, v in self.KNOBS.items()}
        self.at = {n: ValueTracker(angle(1 / 6)) for n in "oab"}
        self.flat = tuple((lambda n=n: edge(float(share(self.at[n].get_value())))) for n in "oab")
        self.places, self.point, self.level_to = self.flat, lambda: np.ones(3) / 3, 1.0
        self.dome, self.whole, self.rings = Dome(self.view, levels), section(2, 0.0, 181), []
        self.mob = InkPool(pool)
        self.mob.add_updater(lambda m: m.draw(self._shapes()))
        scene.add(self.mob)

    # ---- knobs
    def __getitem__(self, name):
        return self.k[name].get_value()

    def to(self, **kw):
        return [self.k[n].animate.set_value(v) for n, v in kw.items()]

    def set(self, **kw):
        for n, v in kw.items():
            self.k[n].set_value(v)

    def go(self, **kw):
        """Glide along the curve: go(a=1/3, b=0) with probabilities."""
        return [self.at[n].animate.set_value(angle(p)) for n, p in kw.items()]

    def put(self, **kw):
        for n, p in kw.items():
            self.at[n].set_value(angle(p))

    def flash(self, where, color=INK, size=1.0):
        """Two rings run out from a point, starting now."""
        t0 = self.scene.renderer.time
        self.rings.append((t0, where, color, size))
        self.scene.moving(t0, t0 + 1.6)

    # ---- numbers
    def state(self):
        old, a, b = (f() for f in self.places)
        d = a[0] - b[0]
        return old, a, b, (float((old[0] - b[0]) / d) if abs(d) > 1e-6 else 0.5)

    def values(self):
        """H(X), H(X|Y) for the present picture."""
        old, a, b, w = self.state()
        return float(entropy(old)), float(w * entropy(a) + (1 - w) * entropy(b))

    # ---- places on the screen
    def on(self, X):
        return self.view.screen(X)

    def dot(self, X):
        return self.view.screen(X)[0]

    def spot(self, name):
        """The screen place of old, a, b, mean or of their feet (old_foot, a_foot, b_foot)."""
        old, a, b, w = self.state()
        if name == "mean":
            return self.dot(lift(old, w * entropy(a) + (1 - w) * entropy(b)))
        p = {"old": old, "a": a, "b": b}[name.split("_")[0]]
        return self.dot(ground(p) if name.endswith("foot") else lift(p))

    # ---- drawing, back to front
    def _shapes(self):
        k = {n: t.get_value() for n, t in self.k.items()}
        if k["all"] < 0.004:
            return []
        on, dot, size = self.on, self.dot, self.weight

        def spark(c, color, alpha=1.0, r=0.075, glow=1.0):           # the points of this picture
            return _spark(c, color, alpha, r * size, glow)
        old, a, b, w = self.state()
        A, B, foot = lift(a), lift(b), ground(old)
        X0 = lift(old, k["rise"] * entropy(old))
        mean = lift(old, w * entropy(a) + (1 - w) * entropy(b))
        out, g = [], k["opened"]
        # the floor, the axes
        if k["floor"] > 0.004:
            corners = ground(np.eye(3))
            out.append(polygon(on(corners), MUTED, 0.075 * k["floor"]))
            for axis in (0, 1):
                out.append(stroke(on(ground(section(axis, 0.0, 31))), MUTED, 2.2, 0.75 * k["floor"], soft=True))
        if k["side"] > 0.004:
            both = on(ground(edge(np.array([0.0, 1.0]))))
            out.append(stroke(both, MUTED, 2.6, 0.9 * k["side"], soft=True))
            if k["bump_side"] > 0.004:
                out += glowing(both, INK, 4.5, k["bump_side"], 0.8, soft=True)
        if k["bits"] > 0.004:
            out.append(stroke(on(np.array([[0, 0, 0], [0, 0, 1.12 * BIT]])), MUTED, 2.6, 0.9 * k["bits"], soft=True))
        if k["area"] > 0.004:
            p = edge(np.linspace(b[0], a[0], 60))
            out.append(polygon(on(np.vstack([lift(p), A, B])), ORANGE, 0.20 * k["area"]))
        out += self.dome.skin(False, 1.0, g) + self.dome.net(False, 1.0, g)
        out += self._guides(k)
        # what stands under the curve or the dome
        if k["tall"] > 0.004:                                        # from the middle of the triangle to the top of the dome
            c = np.ones(3) / 3
            out.append(stroke(on(np.array([ground(c), ground(c) + k["tall"] * (lift(c) - ground(c))])), INK, 2.4, 0.8, soft=True))
        if k["stem"] > 0.004:
            out.append(stroke(on(np.array([foot, X0])), INK, 1.8, 0.42 * k["stem"], soft=True))
            out += spark(dot(foot), INK, 0.9 * k["stem"], r=0.05, glow=0)
        if k["level"] > 0.004:
            n, p, q = 23, X0, X0 + np.array([SIDE * (self.level_to - old[0]), 0, 0])
            out += [stroke(on(np.array([p + (2 * i) / (2 * n - 1) * (q - p), p + (2 * i + 1) / (2 * n - 1) * (q - p)])), INK, 2.2,
                           0.6 * k["level"], soft=True) for i in range(n)]
        o = max(k["a"], k["b"])
        if k["beam"] > 0.004:
            out.append(stroke(on(np.array([ground(a), ground(b)])), BLUE, 3.0, 0.45 * k["beam"], soft=True))
        for q, v in ((a, k["a"]), (b, k["b"])):
            if v > 0.004:
                out += spark(dot(ground(q)), BLUE, 0.8 * v, r=0.045, glow=0)
        if k["disc"] > 0.004:                                        # the weights: discs on the axis, area = weight
            for q, v in ((a, w), (b, 1 - w)):
                r = 0.30 * np.sqrt(max(v, 1e-4))
                c = dot(ground(q)) + np.array([0, -r, 0])
                out += [disc(c, r, BLUE, 0.55 * k["disc"]), circle(c, r, 2.4, BLUE, k["disc"])]
        if k["prop"] > 0.004:
            c = dot(foot)
            out.append(polygon([c + [0, -0.03, 0], c + [-0.15, -0.27, 0], c + [0.15, -0.27, 0]], INK, 0.95 * k["prop"]))
        if k["seg"] > 0.004:
            out += glowing(on(np.array([A, A + k["seg"] * (B - A)])), BLUE, 5.0, min(1.0, 8 * k["seg"]), 0.8)
        if (X0[2] - mean[2]) * k["gap"] > 1e-3:
            out += glowing(on(np.array([mean, mean + k["gap"] * (X0 - mean)])), RED, 7.0, k["red"], 1.0)
        if k["mean"] > 0.004:
            c, r = dot(mean), 0.115 * (1 + 0.35 * k["bump_mean"])
            out += [*spark(c, BLUE, k["mean"], r=r, glow=0.75 + 0.6 * k["bump_mean"]), disc(c, 0.48 * r * size, INK, k["mean"])]
        # the front of the dome, the curve, the points
        calm = self._calm(on(np.array([A, B, X0, mean])), k["seg"]) if k["seg"] > 0.01 else None
        out += self.dome.skin(True, 1.0, g) + self.dome.net(True, 1.0, g, calm=calm) + self.dome.outline(1.0, g)
        if k["drawn"] > 1e-3 and k["curve"] > 0.004:
            head = np.pi * k["drawn"]
            p = self.whole if head >= np.pi - 1e-6 else edge(share(np.linspace(0, head, 181)))
            t, hot = k["thin"], k["bump_curve"]
            out += glowing(on(lift(p)), ORANGE, 6.5 - 2.3 * t + 1.6 * hot, k["curve"] * (1 - 0.25 * t), k["warm"] * (1 - 0.5 * t + 0.9 * hot))
            if head < np.pi - 1e-3:
                out += spark(dot(lift(p[-1])), INK, min(1.0, 12 * (1 - k["drawn"])), r=0.07, glow=0.9)
        for q, side in ((A, "up"), (B, "down")):                     # thin arrows along the curve, from the old point outwards
            if k[side] > 0.02:
                out += self._along(old[0], (a if side == "up" else b)[0], k[side])
        if o > 0.004:
            for q, v, hit in ((A, k["a"], k["bump_a"]), (B, k["b"], k["bump_b"])):
                out += spark(dot(q), BLUE, v, r=0.095 * (1 + 0.4 * hit), glow=1.0 + 0.6 * hit)
        now = self.scene.renderer.time
        for t0, where, color, wide in self.rings:                    # not `size`: that is the weight of the lines
            x = now - t0
            if 0 < x < 1.6:
                for delay in (0.0, 0.22):
                    y = (x - delay) / 1.3
                    if 0 < y < 1:
                        out.append(circle(where(), 0.12 + wide * (1 - (1 - y) ** 3), 3 * (1 - y), color, 0.7 * (1 - y) ** 1.5))
        if k["old"] > 0.004:
            hit = k["bump_old"]
            out += spark(dot(X0), INK, k["old"], r=0.1 * (1 + 0.35 * hit), glow=min(1.0, 0.75 + 0.6 * hit))
        if k["all"] < 0.999 or size != 1:
            for s in out:
                s.fill_rgbas = s.fill_rgbas * [1, 1, 1, k["all"]]
                s.stroke_rgbas = s.stroke_rgbas * [1, 1, 1, k["all"]]
                s.stroke_width = s.stroke_width * size
        return out

    @staticmethod
    def _calm(ends, o):
        """The front of the net steps back where the segment and the gap are."""
        def f(xy):
            out = np.ones(len(xy))
            for p, q in ((ends[0], ends[1]), (ends[2], ends[3])):
                d = q - p
                s = np.clip(((xy - p) @ d) / max(d @ d, 1e-9), 0, 1)
                out *= 1 - 0.75 * o * np.exp(-(np.linalg.norm(xy - p - s[:, None] * d, axis=1) / 0.28) ** 2)
            return out
        return f

    def _along(self, p0, p1, grown, off=-0.27):
        """A thin BLUE arrow beside the curve, from the point p0 to p1; under the curve, where no names are (off < 0)."""
        a0, a1 = angle(p0), angle(p1)
        a = np.linspace(a0 + 0.12 * (a1 - a0), a0 + (0.12 + 0.76 * grown) * (a1 - a0), 30)
        xy = self.on(lift(edge(share(a))))[:, :2]
        d = np.gradient(xy, axis=0)
        n = np.column_stack([-d[:, 1], d[:, 0]]) / np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]
        xy = xy + off * n * (1 if n[:, 1].mean() > 0 or p1 < p0 and n[:, 0].mean() < 0 else -1)
        e = (xy[-1] - xy[-4]) / max(np.linalg.norm(xy[-1] - xy[-4]), 1e-9)
        m = np.array([-e[1], e[0]])
        tip = xy[-1] + 0.10 * e
        return [stroke(xy, BLUE, 3.0, 0.9, soft=True), polygon([tip + 0.08 * e, tip - 0.12 * e + 0.09 * m, tip - 0.12 * e - 0.09 * m], BLUE, 0.9)]

    def _guides(self, k):
        """The point in the triangle and its distances to the three sides."""
        if k["point"] < 0.004 and max(k["g1"], k["g2"], k["g3"]) < 0.004:
            return []
        p, out = np.asarray(self.point(), float), []
        for i in range(3):
            v = k[f"g{i + 1}"]
            if v > 0.004:
                out.append(stroke(self.on(np.array([ground(p), ground(self.foot_of(p, i))])), INK, 4.0 if i == 0 else 2.6, (1.0 if i == 0 else 0.6) * v, soft=True))
        return out + spark(self.dot(ground(p)), INK, k["point"], r=0.09, glow=0.6)

    @staticmethod
    def foot_of(p, i):
        """The foot of the perpendicular from p to the side opposite corner i, as a distribution."""
        q = p + p[i] / 2
        q[i] = 0.0
        return q


class Tag:
    """Words that follow a place of the picture; the opacity is a tracker of their own: tag.show(), tag.hide()."""

    def __init__(self, scene, mob, place):
        self.mob, self.op = mob, ValueTracker(0.0)
        base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in mob.get_family() if len(m.points)]

        def follow(m):
            a = self.op.get_value()
            if a > 0.003:
                m.move_to(place())
            for part, f, s in base:
                part.set_fill(opacity=f * a)
                part.set_stroke(opacity=s * a)
        mob.add_updater(follow)
        follow(mob)
        scene.add(mob)

    def show(self):
        return self.op.animate.set_value(1.0)

    def hide(self):
        return self.op.animate.set_value(0.0)

    def to(self, v):
        return self.op.animate.set_value(v)


def two(x):
    return round(100 * x) / 100


class Panel(Pool):
    """The live rows H(X), I(X;Y), H(X|Y) in the order of the picture. The rows always fit together: I(X;Y) is shown as the
    difference of the two rounded numbers, which is its own rounded value wherever the picture rests (check_numbers.py).
    `rows[i]` is the opacity of a row."""
    NAMES = ((r"H(X)", INK), (r"I(X;Y)", RED), (r"H(X\,|\,Y)", BLUE))

    def __init__(self, scene, get, x=4.62, y=0.9, step=0.75, size=42):
        super().__init__(90)
        self.get, self.rows, self.all = get, [ValueTracker(0.0) for _ in range(3)], ValueTracker(1.0)
        g = Glyphs.of(size)
        fixed = []
        for i, (s, col) in enumerate(self.NAMES):
            m = MathTex(s, font_size=size, color=col)
            m.move_to([x - m.width / 2, y - step * i, 0])
            about, same = (MathTex(c, font_size=size, color=col).move_to([x + 0.27, y - step * i, 0]) for c in (r"\approx", "="))
            fixed.append([[q.points.copy() for q in k.family_members_with_points()] for k in (m, about, same)])

        def redo(m):
            h, mean = self.get()
            h, mean = two(h), two(mean)
            out = []
            for i, v in enumerate((h, h - mean, mean)):
                a = self.rows[i].get_value() * self.all.get_value()
                if a < 0.004:
                    continue
                col, zero = self.NAMES[i][1], abs(v) < 5e-3
                paint = rgba(col, a)
                out += [Shape(q, fill=paint) for q in fixed[i][0] + fixed[i][2 if zero else 1]]
                for r in g.text("0" if zero else f"{v:.2f}".replace(".", ","), x + 0.52, y - step * i - 0.14, col, a)[0]:
                    out.append(Shape(r.points, fill=paint))
            m.draw(out)
        self.add_updater(redo)
        redo(self)
        scene.add(self)

    def show(self, *rows, v=1.0, **kw):
        return [self.rows[i].animate(**kw).set_value(v) for i in rows]

    def hide(self):
        return [r.animate.set_value(0.0) for r in self.rows]


class Film(LA3DNarrated):
    """Base of the narrated scene. FROM / TO (environment variables) play only these beats: the beats before are run without
    rendering, so every beat finds the picture it needs; such a part has no sound. A camera move or a ring is a function of
    the scene's time: waits are rendered frame by frame while one is running (`moving`)."""
    FROM, TO = "EVIDENCE_FROM", "EVIDENCE_TO"
    BEATS = ()

    def setup(self):
        super().setup()
        self.spans, self.partial, self.voices, self.late = [], False, {}, []

    def moving(self, t0, t1):
        self.spans.append((t0, t1))

    def play(self, *args, **kwargs):
        if len(args) == 1 and isinstance(args[0], Wait):
            a = self.renderer.time
            b = a + args[0].run_time
            self.always_update_mobjects = any(s < b - 1e-6 and e > a + 1e-6 for s, e in self.spans)
        super().play(*args, **kwargs)

    def say(self, key):
        if not self.partial:
            return super().say(key)
        seconds = self._beats[key]["seconds"]
        self._beat_end = self.renderer.time + seconds + self.PAD
        return seconds

    def spoken(self, phrase):
        """Seconds from the start of the beat to the phrase: by the pauses of the recording, in a silent draft by the letters."""
        if self._key not in self.voices:
            beat = self._beats[self._key]
            self.voices[self._key] = Voice(beat["text"], Path(self.NARRATION_DIR) / beat["file"])
        return self.voices[self._key].find(phrase)

    def until_phrase(self, phrase, lead=0.3):
        said = self.spoken(phrase)
        rest = self._t0 + max(0.0, said - lead) - self.renderer.time
        if rest > 1 / config.frame_rate:
            self.wait(rest)
        late = self.renderer.time - self._t0 - said
        if late > 0.15:
            self.late.append((self._key, phrase, round(late, 2)))
            logger.warning(f"late by {late:.1f} s in {self._key}: {phrase}")

    def cue(self, phrase, lead=0.3):
        """Seconds until the voice reaches the phrase (for moves that must arrive with it)."""
        return max(0.2, self._t0 + self.spoken(phrase) - lead - self.renderer.time)

    def finish_beat(self):
        over = self.renderer.time - self._beat_end
        if over > 0.05:
            self.late.append((self._key, "end", round(over, 2)))
            logger.warning(f"beat {self._key} runs {over:.1f} s over its clip")
        super().finish_beat()

    def run_beats(self):
        names = list(self.BEATS)
        first, last = os.environ.get(self.FROM, names[0]), os.environ.get(self.TO, names[-1])
        self.partial = (first, last) != (names[0], names[-1])
        for name in names[:names.index(last) + 1]:
            if self.partial and name in (names[0], first):
                self.next_section(name, skip_animations=name != first)
            getattr(self, f"b_{name}")()


# ---------------------------------------------------------------- self-check

def check():
    rng = np.random.default_rng(509)
    view = View(phi=66, theta=-112, persp=0.02)
    dome = Dome(view)
    # normals against finite differences
    p = rng.dirichlet([2, 2, 2], 500)
    n, X = normals(p), lift(p)
    for d in ([1, -1, 0], [0, -1, 1], [1, 1, -2]):
        q = lift(p + 1e-6 * np.array(d)) - X
        assert np.abs((q * n).sum(axis=1)).max() < 1e-9
    # what hides what: from a point inside the body towards the camera one leaves it exactly once, through the front;
    # away from the camera one leaves through the back or the floor
    eye = view.rot()[2] / view.get("persp")
    inside = 0
    for _ in range(400):
        a, b = rng.dirichlet([1, 1, 1], 2)
        w = rng.uniform(0.1, 0.9)
        q = w * lift(a) + (1 - w) * lift(b)                          # a point of a chord
        to = (eye - q) / np.linalg.norm(eye - q)
        ts = np.linspace(0, 12, 3000)
        Y = q + ts[:, None] * to
        p3 = Y[:, 1] / (SIDE * ROOT3 / 2)
        p1 = Y[:, 0] / SIDE - p3 / 2
        P = np.column_stack([p1, 1 - p1 - p3, p3])
        ok = (P > 0).all(axis=1)
        within = ok & (Y[:, 2] <= BIT * entropy(np.where(ok[:, None], P, 1 / 3)))
        changes = np.flatnonzero(np.diff(within.astype(int)))
        assert len(changes) <= 1
        if len(changes) == 1 and P[changes[0]].min() > 1e-3:
            i = changes[0]
            assert dome.facing(Y[i], normals(P[i])) > -0.03
            inside += 1
    # the outline: seen edge-on, and nothing of the dome is outside it
    cloud = lift(rng.dirichlet([1, 1, 1], 20000))
    for phi, theta, persp in ((66, -112, 0.02), (54, -106, 0.018), (80, -95, 0.0), (40, -40, 0.03)):
        other = Dome(View(phi=phi, theta=theta, persp=persp), cells=3)
        p = other.rim()
        keep = p.min(axis=1) > 1e-6
        assert np.abs(other.facing(lift(p), normals(p))[keep]).max() < 2e-3, (phi, theta)
        xy, all_ = other.view.screen(lift(p))[:, :2], other.view.screen(cloud)[:, :2]
        d = np.gradient(xy, axis=0)
        out = np.column_stack([d[:, 1], -d[:, 0]]) / np.maximum(np.linalg.norm(d, axis=1), 1e-12)[:, None]
        assert (np.einsum("ij,nj->in", out, all_).max(axis=1) - (out * xy).sum(axis=1))[5:-5].max() < 0.02
    flat = View(phi=90, theta=-90, persp=0)
    s = section(2, 0.0)
    assert np.allclose(flat.screen(lift(s))[:, 0], SIDE * s[:, 0]) and np.allclose(flat.screen(lift(s))[:, 1], BIT * entropy(s))
    print(f"ok: normals, {inside} sight lines leave the dome through its front, outline, the side p3 = 0 is the curve")


if __name__ == "__main__":
    check()
