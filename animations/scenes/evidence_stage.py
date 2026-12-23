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
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import CapStyleType, LineJointType, VMobject  # noqa: E402

from _la3d import BG, BLUE, INK, MUTED, ORANGE, RED, Pool, View, _corners, _rgb  # noqa: E402,F401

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
