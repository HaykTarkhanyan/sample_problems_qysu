"""Test shot of the video "two lines that never meet" (linear_algebra/skew_lines/BRIEF.md): 29.4 s, silent.

From the front (no perspective) the two lines cross and the crossing glows. The camera turns: the one bright point is
two points, 3 apart. It rises to the view from above: the lines look parallel, and the shortest segment MN grows between
them. One camera path, driven by one clock; every picture is a function of the clock, so a frame does not depend on the
frames before it and split_render may cut the shot anywhere.

Draft (from animations/, 480p15, 1.5-3 min on the laptop):
    python tools/non_essential/with_lock.py <venv python> tools/render_check.py scenes/skew_lines_hero.py SkewLinesHero
Final: 1080p60 on Google Cloud, quality=h (cloud/README.md): 2 min of rendering on c2d-highcpu-8 with split=6.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import DOWN, FadeIn, FadeOut, ManimColor, MathTex, ValueTracker, VMobject, config, interpolate_color, linear  # noqa: E402

from _la3d import BG, BLUE, INK, MUTED, ORANGE, HouseScene, Pool, Space, SpaceMixin, label  # noqa: E402

# ---------------------------------------------------------------- the data (exercise E.2.13)
A, D1 = np.array([1.0, 3, 1]), np.array([1.0, 1, 2])
C, D2 = np.array([0.0, -1, -4]), np.array([2.0, 2, 6])
N1 = np.cross(D1, D2)                                                # (2, -2, 0), perpendicular to both lines
P1, P2 = A + 2 * D1, C + 1.5 * D2                                    # (3, 5, 5) and (3, 2, 5): one point from the front
M, N = A - 2.5 * D1, C                                               # the shortest segment
FLOOR = -4.7
assert np.allclose(P1, [3, 5, 5]) and np.allclose(P2, [3, 2, 5]) and np.isclose(np.linalg.norm(P1 - P2), 3)
assert np.isclose((N - M) @ D1, 0) and np.isclose((N - M) @ D2, 0) and np.isclose(np.linalg.norm(N - M), 3 / np.sqrt(2))

# soft glows on a dark ground show blocks and a pulse at every key frame with manim's default (x264, crf 23)
config.video_encoder_options = {**config.video_encoder_options, "crf": "13", "aq-mode": "3"}

BACK = np.array(ManimColor(BG).to_rgb())


def smooth(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def ramp(t, a, b):
    """0 before a, 1 after b, smooth between."""
    return smooth((t - a) / (b - a))


def track(*keys):
    """A path through (time, value, speed) with zero acceleration at the keys: no visible start or stop."""
    keys = [(k[0], k[1], k[2] if len(k) > 2 else 0.0) for k in keys]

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


# ---------------------------------------------------------------- drawing with gradients

class Ink(VMobject):
    """A shape whose colours run along the axis `grad` = (start, end). For the layout check it counts with its most
    visible part."""
    grad = None

    def get_gradient_start_and_end_points(self):
        return self.grad if self.grad is not None else super().get_gradient_start_and_end_points()

    def get_stroke_opacity(self, background=False):
        return self.get_stroke_opacities(background).max()

    def get_fill_opacity(self):
        return self.get_fill_opacities().max()


class InkPool(Pool):
    STYLE = Pool.STYLE + ("grad",)

    def __init__(self, n):
        super().__init__(0)
        self.reserve(n)

    def reserve(self, n):
        self.add(*[Ink() for _ in range(n - len(self.submobjects))])


def shape(points, rgba, grad=None, closed=True):
    """A filled polygon; rgba is one colour or a row of them along grad."""
    m = Ink(stroke_width=0)
    m.set_points_as_corners([*points, points[0]] if closed else points)
    m.fill_rgbas = np.atleast_2d(rgba).astype(float)
    m.stroke_rgbas = np.zeros((1, 4))
    m.grad = grad
    return m


def clip_polygon(xy, w, h):
    """The part of a convex polygon inside |x| <= w, |y| <= h."""
    for i, m in ((0, w), (1, h)):
        for side in (1, -1):
            out = []
            for a, b in zip(xy, np.roll(xy, -1, axis=0)):
                da, db = m - side * a[i], m - side * b[i]
                if da >= 0:
                    out.append(a)
                if da * db < 0:
                    out.append(a + (b - a) * da / (da - db))
            xy = np.array(out)
            if len(xy) < 3:
                return xy
    return xy


def _glow(steps=34, reach=9.0):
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


def disc(c, r, color, alpha):
    a = np.linspace(0, 2 * np.pi, 33)
    pts = np.column_stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a), 0 * a])
    return shape(pts, [*ManimColor(color).to_rgb(), alpha], closed=False)


class Stage(Space):
    """Space with its own drawing: lines without ends that fade out towards the border of the frame, nearer parts
    thicker and brighter, a floor grid, shadows and drop lines. `layers` are functions returning shapes, back to front."""
    CORNER = (-5.85, -2.9)                                           # the small axes x, y, z
    SOFT = (1.8, 1.8, 1.3, 1.2)                                      # width of the fade: left, right, bottom, top

    def __init__(self, scene, **kw):
        super().__init__(scene, **kw)
        self.mob = InkPool(420)
        self.mob.add_updater(self._redraw)
        self.layers = []
        self.quiet = []                                              # labels (mobject, opacity) with calm around them
        self.low = lambda: -2.95                                     # the lower border: higher while a caption is shown
        self.cue = lambda: 0.0                                       # how much depth changes brightness and width

    def _redraw(self, mob):
        mob.draw([m for layer in self.layers for m in layer()])

    @property
    def box(self):
        """Lines have faded out at this border: left, right, bottom, top."""
        return -7.05, 7.05, self.low(), 3.78

    def sheet(self, p, q, p2, q2, color, alpha, stops=16):
        """The quadrilateral p q q2 p2, coloured from the side pq (alpha[0]) to the side p2 q2 (alpha[1])."""
        xy = np.array([self.at(v)[:2] for v in (p, q, q2, p2)])
        a, b = xy[:2].mean(axis=0), xy[2:].mean(axis=0)
        seen = self.clip(np.array([a, b]))
        if seen is None:
            return []
        u = np.linspace(*seen, stops)[:, None]
        fall = (alpha[0] + (alpha[1] - alpha[0]) * u[:, 0]) * self.fade(a + u * (b - a))
        cut = clip_polygon(xy, 7.08, 3.98)
        if len(cut) < 3 or fall.max() < 0.012:
            return []
        rgba = np.column_stack([np.tile(ManimColor(color).to_rgb(), (stops, 1)), fall])
        return [shape(np.column_stack([cut, np.zeros(len(cut))]), rgba, (np.array([*(a + u[0] * (b - a)), 0.0]), np.array([*(a + u[-1] * (b - a)), 0.0])))]

    def fade(self, xy):
        x0, x1, y0, y1 = self.box
        a, b, c, d = self.SOFT
        x, y = xy[:, 0], xy[:, 1]
        corner = smooth((np.hypot(x - self.CORNER[0], y - self.CORNER[1]) - 0.8) / 0.9)        # room for the axes
        return corner * smooth((x - x0) / a) * smooth((x1 - x) / b) * smooth((y - y0) / c) * smooth((y1 - y) / d)

    def calm(self, xy):
        """Almost 0 behind the labels, 1 away from them: the grid and the threads step back there."""
        out = np.ones(len(xy))
        for m, alpha in self.quiet:
            if alpha() > 0.01:
                r = (xy - m.get_center()[:2]) / [m.width / 2 + 0.14, m.height / 2 + 0.14]
                out *= 1 - 0.9 * alpha() * (1 - smooth((np.linalg.norm(r, axis=1) - 0.9) / 0.9))
        return out

    def ends(self, p, q):
        """Screen ends, their divisors and depths."""
        X = np.array([self.w(p), self.w(q)]) @ self.view.rot().T
        k = 1 - self.view.get("persp") * X[:, 2]
        xy = X[:, :2] * (self.view.get("zoom") / k)[:, None] + [self.view.get("sx"), self.view.get("sy")]
        return xy, k, X[:, 2]

    def clip(self, xy):
        """The part of the screen segment inside BOX as fractions (u0, u1), or None."""
        u0, u1 = 0.0, 1.0
        d = xy[1] - xy[0]
        for i, (lo, hi) in enumerate(((self.box[0], self.box[1]), (self.box[2], self.box[3]))):
            if abs(d[i]) < 1e-9:
                if not lo <= xy[0][i] <= hi:
                    return None
                continue
            a, b = sorted(((lo - xy[0][i]) / d[i], (hi - xy[0][i]) / d[i]))
            u0, u1 = max(u0, a), min(u1, b)
        return (u0, u1) if u1 - u0 > 1e-6 else None

    def stroke(self, p, q, color, width, alpha=1.0, glow=0.0, stops=28, vignette=True, cue=None):
        """The segment pq with the depth cue; alpha is a number or a function of (points, screen points)."""
        xy, k, z = self.ends(p, q)
        c = self.clip(xy)
        if c is None or np.linalg.norm(xy[1] - xy[0]) < 1e-4:
            return []
        u = np.linspace(*c, stops)
        s = xy[0] + u[:, None] * (xy[1] - xy[0])
        t = u * k[0] / (u * k[0] + (1 - u) * k[1])                   # fraction of pq in space (perspective)
        depth = np.clip((z[0] + t * (z[1] - z[0])) / 9.0, -1, 1)
        a = alpha(np.asarray(p) + t[:, None] * (np.asarray(q) - p), s) if callable(alpha) else np.full(stops, alpha)
        if vignette:
            a = a * self.fade(s)
        if a.max() < 0.004:
            return []
        cue = self.cue() if cue is None else cue
        light = 1 + cue * np.minimum(0, 0.42 * depth - 0.04)
        rgb = BACK + np.clip(light, 0, 1)[:, None] * (np.array(ManimColor(color).to_rgb()) - BACK)
        w = width / 100 * (1 + 0.40 * cue * depth[[0, -1]]) / (1 + 0.6 * (k[0] + t[[0, -1]] * (k[1] - k[0]) - 1))
        d = (s[-1] - s[0]) / np.linalg.norm(s[-1] - s[0])
        n = np.array([-d[1], d[0]])
        grad = (np.array([*s[0], 0.0]), np.array([*s[-1], 0.0]))
        out = []
        for m, g in [*((m, glow * g) for m, g in LINE_GLOW if glow), (1.0, 1.0)]:
            seen = np.nonzero(a * g > 0.0015)[0]                     # wide glow layers would reach over the border
            if not len(seen):
                continue
            i, j = max(seen[0] - 1, 0), min(seen[-1] + 1, stops - 1)
            c0, c1 = (w[0] + (w[1] - w[0]) * np.array([i, j]) / (stops - 1)) * m / 2
            pts = np.array([s[i] + n * c0, s[j] + n * c1, s[j] - n * c1, s[i] - n * c0])
            out.append(shape(np.column_stack([pts, np.zeros(4)]), np.column_stack([rgb, a * g]), grad))
        return out

    def spark(self, p, color, alpha=1.0, r=0.075, glow=1.0, core=INK):
        """A bright point with a soft round glow."""
        c = self.at(p)
        out = [disc(c, r * m, color, min(1.0, alpha * glow * a)) for m, a in GLOW]
        return out + [disc(c, r, core, alpha)]


# ---------------------------------------------------------------- the shot

class SkewLinesHero(SpaceMixin, HouseScene):
    DRAW = (-0.5, 2.7)                                               # the lines are drawn upwards, their heads level
    GO, SIDE, RISE, TOP = 5.2, 13.0, 15.8, 22.2                      # the turn starts, seen from the side, the rise, above
    MEET, END = 23.6, 29.4                                           # MN starts to grow

    def construct(self):
        self.clock = ValueTracker(0.0)
        t = self.clock.get_value
        go, side, rise, top = self.GO, self.SIDE, self.RISE, self.TOP
        early = side - 2.0                                           # the floor opens before the turn is over: depth
        sp = Stage(self, origin=(2.2, 2.6, 1.0), unit=1.0)
        mid = (P1 + P2) / 2                                          # the camera follows this point of space
        path = {
            "theta": track((go, -90), (side, -196, -1.0), (rise, -198.8, -1.0), (top, -225)),
            "phi": track((go + 0.2, 90), (early, 62, -0.6), (rise, 59.1, -0.6), (top, 0)),
            "zoom": track((go, 0.80), (early, 0.60), (rise, 0.61, 0.004), (top, 1.12)),
            "persp": track((go, 0.0), (side, 0.022), (rise, 0.022), (top - 0.3, 0.0)),
        }
        ax = track((go, 0.0), (early, -0.3), (rise, -0.3), (top, -2.65))
        ay = track((go, 1.0), (early, 2.0), (rise, 2.0), (top, 0.35))
        low = track((go + 0.8, -2.95), (go + 3.0, -3.78), (top - 3.0, -3.78), (top - 0.8, -2.95))   # room for the captions
        view = sp.view

        def look(name):
            if name in path:
                return path[name](t())
            raw = view.rot() @ sp.w(mid)                             # sx, sy keep `mid` at (ax, ay)
            k = look("zoom") / (1 - look("persp") * raw[2])
            return ax(t()) - raw[0] * k if name == "sx" else ay(t()) - raw[1] * k
        view.get = look
        sp.low = lambda: low(t())

        floor = lambda p: np.array([p[0], p[1], FLOOR])
        open_ = lambda: smooth((90 - look("phi")) / 14)              # 0 while the floor is seen edge-on
        far = lambda X: 1 - smooth(((X[..., 0] + X[..., 1]) / np.sqrt(2) - 7.5) / 5.0)      # shadows end softly
        sp.cue = lambda: aside()
        aside = lambda: open_() * smooth(look("phi") / 26)           # and 0 again from above

        lines2 = ((A, D1, BLUE, -7.0, 7.2), (C, D2, ORANGE, -1.6, 4.8))   # point, direction, colour, drawn from .. to

        def by_depth():
            """The farther line first."""
            return lines2 if N1 @ view.rot()[2] >= 0 else lines2[::-1]

        def grid():
            g = open_()
            if g < 0.01:
                return []
            fall = lambda X, s: 0.50 * g * sp.calm(s) * np.exp(-((X[:, 0] - 2.5) ** 2 + (X[:, 1] - 2.5) ** 2) / 60)
            out = []
            for k in range(-9, 15):
                out += sp.stroke((k, -9, FLOOR), (k, 14, FLOOR), MUTED, 1.7, fall, stops=36, cue=0)
                out += sp.stroke((-9, k, FLOOR), (14, k, FLOOR), MUTED, 1.7, fall, stops=36, cue=0)
            return out

        def shadows():
            g = open_()
            return [m for p, d, col, a, b in lines2 for m in
                    sp.stroke(floor(p + a * d), floor(p + b * d), col, 4.4, lambda X, s: 0.80 * g * far(X), cue=0)]

        def sails():
            """Thin threads and a faint sheet from each line down to its shadow."""
            face = min(1.0, abs(N1 @ view.rot()[2]) / np.linalg.norm(N1) / 0.8) ** 1.5    # 0 when they are seen edge-on
            g = aside() * face
            if g < 0.01:
                return []
            out = []
            for p, d, col, _, b in by_depth():
                step = 0.35 / np.hypot(d[0], d[1])
                k0 = (FLOOR - p[2]) / d[2]
                ks = np.arange(k0 + step, b, step)
                for k in ks:                                         # the sheet, one strip per thread
                    q0, q1 = p + (k - step) * d, p + k * d
                    out += sp.sheet(q0, q1, floor(q0), floor(q1), col, (0.15 * g * far(q0), 0.04 * g * far(q0)))
                for k in ks:
                    q = p + k * d
                    up = lambda X, q=q: np.clip((X[:, 2] - FLOOR) / (q[2] - FLOOR), 0, 1)
                    hang = lambda X, s, q=q: g * far(q) * sp.calm(s) * (0.10 + 0.44 * up(X, q) ** 1.5)
                    out += sp.stroke(q, floor(q), col, 1.8, hang, stops=24)
            for q, col in ((P1, BLUE), (P2, ORANGE)):                # the drop lines of the two marked points
                out += sp.stroke(q, floor(q), col, 2.6, 0.8 * aside(), stops=12)
                foot = sp.at(floor(q))
                a = 0.95 * aside() * float(sp.fade(foot[None, :2])[0]) ** 0.5
                out += [disc(foot, 0.055, col, a)] if a > 0.02 else []
            return out

        def lines():
            below = 1 - 0.8 * aside()                                # the part under the floor is dim
            out = []
            for p, d, col, a, b in by_depth():
                if t() < self.DRAW[1]:
                    b = min(b, (height(t()) - p[2]) / d[2])
                out += sp.stroke(p + a * d, p + b * d, col, 6.5,
                                 lambda X, s: np.where(X[:, 2] < FLOOR, below, 1.0), glow=1.0, stops=90)
            return out

        height = lambda at: -0.6 + 13 * ramp(at, *self.DRAW)         # of the heads while the lines are being drawn
        times = np.linspace(*self.DRAW, 2001)
        cross = float(times[np.argmax(height(times) >= P1[2])])      # the heads reach the false crossing

        def heads():
            z = height(t())
            if not -0.55 < z < 12.3:
                return []
            out = []
            for p, d in ((A, D1), (C, D2)):
                q = p + d * (z - p[2]) / d[2]
                f = float(sp.fade(sp.at(q)[None, :2])[0])
                out += sp.spark(q, INK, 0.9 * f, r=0.045 * (0.3 + 0.7 * f), glow=0.8) if f > 0.03 else []
            return out

        def link():
            a = ramp(t(), go + 0.6, go + 2.0) * (1 - 0.45 * ramp(t(), top - 1.0, self.MEET + 0.6))
            if a < 0.01:
                return []
            out = []
            n = 9                                                    # dashes
            for i in range(n):
                f0, f1 = 2 * i / (2 * n - 1), (2 * i + 1) / (2 * n - 1)
                out += sp.stroke(P1 + f0 * (P2 - P1), P1 + f1 * (P2 - P1), INK, 3.6, 0.95 * a, stops=2, vignette=False)
            return out

        def marks():
            x = t() - cross
            if x < -0.02:
                return []
            on_ = smooth(x / 0.35)
            pulse = 1 + 0.9 * np.exp(-max(x, 0) * 2.2) + 0.10 * np.sin(2 * np.pi * x / 1.8) * smooth(x - 1) * (1 - ramp(t(), go, go + 2))
            dim = 1 - 0.45 * ramp(t(), top - 1.0, self.MEET + 0.6)
            out = []
            c = sp.at(mid)
            for delay in (0.0, 0.22):                                # two rings run out when the lines meet
                y = (x - delay) / 1.3
                if 0 < y < 1:
                    m = Ink(stroke_width=3.0 * (1 - y))
                    a = np.linspace(0, 2 * np.pi, 49)
                    r = 0.12 + 1.15 * (1 - (1 - y) ** 3)
                    m.set_points_as_corners(np.column_stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a), 0 * a]))
                    m.stroke_rgbas = np.array([[*ManimColor(INK).to_rgb(), 0.75 * (1 - y) ** 1.5]])
                    m.fill_rgbas = np.zeros((1, 4))
                    out.append(m)
            order = ((P1, BLUE), (P2, ORANGE)) if N1 @ view.rot()[2] >= 0 else ((P2, ORANGE), (P1, BLUE))
            apart = ramp(t(), go + 0.3, go + 2.2)                   # one white light turns into two coloured ones
            for q, col in order:
                out += sp.spark(q, interpolate_color(ManimColor(INK), ManimColor(col), apart), on_ * dim, r=0.085,
                                glow=(0.92 + 0.08 * apart) * pulse)
            return out

        def shortest():
            g = ramp(t(), self.MEET, self.MEET + 1.5)
            if g <= 0:
                return []
            q = N + g * (M - N)
            out = sp.stroke(N, q, INK, 6.5, 1.0, glow=1.0, stops=2, vignette=False)
            out += sp.spark(N, INK, ramp(t(), self.MEET - 0.2, self.MEET + 0.3), r=0.08, glow=0.7)
            out += sp.spark(q, INK, ramp(t(), self.MEET, self.MEET + 0.3), r=0.08, glow=0.7)
            a = ramp(t(), self.MEET + 1.4, self.MEET + 2.1)
            if a > 0.01:
                e, u, r = np.array([1.0, 1, 0]) / np.sqrt(2), (M - N) / np.linalg.norm(M - N), 0.3
                for q, s in ((N, 1), (M, -1)):
                    out += sp.stroke(q + r * e, q + r * e + s * r * u, INK, 2.6, a, stops=2, vignette=False)
                    out += sp.stroke(q + r * e + s * r * u, q + s * r * u, INK, 2.6, a, stops=2, vignette=False)
            return out

        sp.layers = [grid, shadows, sails, lines, link, heads, marks, shortest]
        self.add(self.clock, sp.mob)
        self.gizmo(sp)

        def beside():
            """A little above the dashed segment, at a right angle to it on the screen."""
            d = sp.at(P2) - sp.at(P1)
            size = np.linalg.norm(d)
            return (0.0, 0.4) if size < 1e-3 else (-0.4 * d[1] / size, 0.4 * d[0] / size)

        self.float(sp, MathTex("3", font_size=48, color=INK), mid, beside,
                           lambda: ramp(t(), go + 4.6, go + 5.6) * (1 - 0.45 * ramp(t(), top - 1.0, self.MEET + 0.6)))
        length = MathTex(r"\frac{3}{\sqrt{2}}\approx 2{,}12", font_size=46, color=INK)
        self.float(sp, length, (M + N) / 2, lambda: (-0.5 - length.width / 2, 0.0),
                   lambda: ramp(t(), self.MEET + 1.9, self.MEET + 2.7))

        cap = [label(s, 30).to_edge(DOWN, buff=0.42) for s in (
            "Դիմացից՝ կարծես հատվում են", "Վերևից՝ կարծես զուգահեռ են", "Ամենակարճ հատվածն ուղղահայաց է երկուսին էլ")]
        self.to(2.2)
        self.to(3.0, FadeIn(cap[0], run_time=0.799))
        self.to(go + 0.2)
        self.to(go + 1.0, FadeOut(cap[0], run_time=0.799))
        self.to(top - 0.8)
        self.to(top, FadeIn(cap[1], run_time=0.799))
        self.to(self.MEET + 1.0)
        self.to(self.MEET + 1.6, FadeOut(cap[1], run_time=0.599))
        self.to(self.MEET + 2.4, FadeIn(cap[2], run_time=0.799))
        self.to(self.END)

    def to(self, end, *anims):
        """Run the clock to `end` in plays of at most 1 s (more plays: more places where split_render can cut)."""
        while True:
            now = self.clock.get_value()
            left = round(end - now, 6)
            if left < 1e-4:
                return
            dt = left if anims or left <= 1.2 else 1.0
            # a hair less than dt: manim takes np.arange(0, run_time, 1 / fps), and with 3.2 - 2.4 = 0.8000000000000003
            # that is one frame too many, seen as a hitch in the camera move
            self.play(self.clock.animate(run_time=dt - 1e-6, rate_func=linear).set_value(round(now + dt, 6)), *anims)
            anims = ()

    def float(self, sp, mob, point, shift, alpha):
        """A flat label that stays beside a point of space; alpha() is its opacity."""
        def follow(m):
            m.move_to(sp.at(point) + np.array([*shift(), 0.0]) if alpha() > 0 else (0, 0, 0))
            m.set_opacity(alpha())
        follow(mob)
        mob.add_updater(follow)
        self.add(mob)
        sp.quiet.append((mob, alpha))
        self.allow_overlap(mob)                                      # the dimmed grid and threads run on behind it
        return mob

    def gizmo(self, sp, size=0.78):
        """The directions of x, y, z in the corner. An axis that points at the viewer shrinks to a point: that is the
        coordinate this view drops."""
        at = np.array(sp.CORNER)
        fade_in = lambda: ramp(self.clock.get_value(), 0.0, 1.0)

        def arrows():
            out = []
            R = sp.view.rot()
            rgb = ManimColor(MUTED).to_rgb()
            for i in np.argsort(R[2]):
                v = R[:2, i] * size
                size_v = np.linalg.norm(v)
                if size_v > 0.02:
                    e, tip = v / size_v, min(0.17, 0.55 * size_v)
                    n = np.array([-e[1], e[0]])
                    p = np.array([at + n * 0.012, at + v - e * tip * 0.8 + n * 0.012, at + v - e * tip * 0.8 - n * 0.012,
                                  at - n * 0.012])
                    q = np.array([at + v, at + v - e * tip + n * tip * 0.4, at + v - e * tip - n * tip * 0.4])
                    out += [shape(np.column_stack([k, np.zeros(len(k))]), [*rgb, fade_in()]) for k in (p, q)]
            return out + [disc(at, 0.035, MUTED, fade_in())]
        sp.layers.append(arrows)
        for i, name in enumerate("xyz"):
            m = MathTex(name, font_size=30, color=MUTED)

            def follow(m, i=i, name=name):
                v = sp.view.rot()[:2, i]
                size_v = np.linalg.norm(v)
                e = v / size_v if size_v > 1e-6 else np.zeros(2)
                m.move_to([*(at + v * size + e * 0.2), 0])
                beside = 1.0 if name == "z" else smooth((abs(m.get_center()[0] - at[0]) - 0.1) / 0.14)
                m.set_opacity(fade_in() * smooth((size_v - 0.25) / 0.3) * beside)      # not on the z axis
            follow(m)
            m.add_updater(follow)
            self.add(m)
            self.allow_overlap(m)                                    # lines passing here have faded out (Stage.fade)
