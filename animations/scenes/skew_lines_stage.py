"""The drawing layer and the scene base of the skew lines video (first written for the test shot, skew_lines_hero.py).

`Stage` is a `Space` of _la3d.py with its own look: lines without ends that fade out at the border of the picture, soft
glow, nearer parts thicker and brighter, a floor with shadows and threads, small axes in the corner, labels with calm
around them. Every object is an `Item` (show(), hide(), to(0.3), grow()), drawn in fixed bands from back to front; which
of the two lines is nearer is worked out from the view.

The camera is a function of the scene's own time (`Stage.fly`): a move is only scheduled, so words, formulas and other
animations can come and go while it runs, a new move starts with the speed of the old one, and a frame never depends on
the frames before it (split_render may cut anywhere).

`Film` is the base of the narrated scene: it renders waits as moving pictures while a camera move is running, takes the
times of the cues from the pauses of the recorded voice (skew_lines_voice.py), logs pictures that come too late, and can
play a few beats alone.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import RIGHT, UP, FadeIn, FadeOut, MathTex, ValueTracker, VMobject, Wait, config, logger  # noqa: E402

from _la3d import (  # noqa: E402,F401  (re-exported for the scene file)
    BG, BLUE, INK, MUTED, ORANGE, RED, Glyphs, LA3DNarrated, Pool, Space, View, _call, _corners, _Raw, _rgb, fit, label,
    number_text, tex,
)
from skew_lines_voice import Voice  # noqa: E402

# soft glows on a dark ground show blocks and a pulse at every key frame with manim's default (x264, crf 23)
config.video_encoder_options = {**config.video_encoder_options, "crf": "14", "aq-mode": "3"}

FLOOR = -4.7                              # height of the floor under our two lines
CAPTION_Y = -2.72                         # the caption slot; below it only what subtitles may cover
FLOOR_BAND, SHADOW, SHEET, LINE, SEG, DOT, TOP = range(7)
BACK = np.array(_rgb(BG))


def smooth(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


# ---------------------------------------------------------------- shapes with a colour gradient

class Raw:
    """One filled shape as bare numbers: corner points, one colour or a row of colours along the axis `grad`. `soft`
    shapes (grid, threads, shadows) may run behind a label: they step back there, so the layout check skips them."""
    NONE = np.zeros((1, 4))
    stroke_rgbas = background_stroke_rgbas = NONE
    stroke_width = background_stroke_width = 0

    def __init__(self, corners, rgba, grad=None, soft=False):
        pts = np.asarray(corners, float)
        if pts.shape[1] == 2:
            pts = np.column_stack([pts, np.zeros(len(pts))])
        self.points = _corners(pts, closed=True)
        self.fill_rgbas = np.atleast_2d(np.asarray(rgba, float))
        self.grad, self.layout_ok = grad, soft

    def family_members_with_points(self):
        return [self]

    def fade(self, k):
        self.fill_rgbas = self.fill_rgbas * [1, 1, 1, k]
        return self


class Ink(VMobject):
    """The manim side of Raw. For the layout check it counts with its most visible part."""
    grad, layout_ok = None, False

    def get_gradient_start_and_end_points(self):
        return self.grad if self.grad is not None else super().get_gradient_start_and_end_points()

    def get_fill_opacity(self):
        return self.get_fill_opacities().max()


class InkPool(Pool):
    STYLE = Pool.STYLE + ("grad", "layout_ok")

    def __init__(self, n):
        super().__init__(0)
        self.reserve(n)

    def reserve(self, n):
        self.add(*[Ink() for _ in range(n - len(self.submobjects))])


_ROUND = np.column_stack([np.cos(np.linspace(0, 2 * np.pi, 33)[:-1]), np.sin(np.linspace(0, 2 * np.pi, 33)[:-1])])


def disc(c, r, color, alpha, soft=False):
    return Raw(np.asarray(c)[:2] + r * _ROUND, [*(_rgb(color) if isinstance(color, str) else color), alpha], soft=soft)


def ring(c, r, width, color, alpha):
    """A thin circle as a closed band."""
    k = np.vstack([_ROUND, _ROUND[:1]])
    pts = np.vstack([np.asarray(c)[:2] + (r + width / 2) * k, (np.asarray(c)[:2] + (r - width / 2) * k)[::-1]])
    return Raw(pts, [*_rgb(color), alpha])


def clip_polygon(xy, x0, x1, y0, y1):
    """The part of a convex polygon inside the rectangle."""
    for i, sign, m in ((0, 1, x1), (0, -1, -x0), (1, 1, y1), (1, -1, -y0)):
        out = []
        for a, b in zip(xy, np.roll(xy, -1, axis=0)):
            da, db = m - sign * a[i], m - sign * b[i]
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


# ---------------------------------------------------------------- camera

class Track:
    """A number as a function of the scene's time, made of scheduled moves that join with the same speed."""

    def __init__(self, scene, value):
        self.scene, self.start, self.moves, self.arrives = scene, float(value), [], 0.0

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

    def go(self, b, seconds, delay=0.0, speed=0.0, coast=0.0, start=None):
        """Move to b in `seconds`, starting with the present speed (or with `start`) and arriving with `speed`; then coast
        to rest."""
        t0 = self.scene.renderer.time + delay
        t1, a = t0 + seconds, self(t0)
        if self.arrives - t0 > 0.1:                                  # the last move had no time to arrive
            self.scene.log["cut"].append(dict(beat=self.scene._key, at=t0 - self.scene._t0, missing=self.arrives - t0))
        self.arrives = t1
        self.moves.append((t0, t1, a, float(b), (a - self(t0 - 1e-4)) / 1e-4 if start is None else start, speed))
        if coast:
            self.moves.append((t1, t1 + coast, float(b), b + speed * coast / 2, speed, 0.0))
        self.scene.moving(t0, t1 + coast)


class CameraView(View):
    """The camera as a function of the scene's time. `look` is the point of space that sits at `at` on the screen; left,
    right, low, top are the borders where the lines have faded out."""
    BASE = dict(phi=60.0, theta=-196.0, zoom=0.6, persp=0.0, fx=0.0, fy=0.0, fz=0.0, ax=0.0, ay=0.0,
                left=-7.05, right=7.05, low=-3.6, top=3.78)
    COAST = 9.0                                                      # seconds in which a drift comes to rest

    def __init__(self, scene, **state):
        super().__init__()
        self.scene, self.memo = scene, (None, None)
        self.tracks = {k: Track(scene, v) for k, v in {**self.BASE, **self.flat(state)}.items()}

    @staticmethod
    def flat(state):
        out = dict(state)
        if "look" in out:
            out["fx"], out["fy"], out["fz"] = map(float, out.pop("look"))
        if "at" in out:
            out["ax"], out["ay"] = map(float, out.pop("at"))
        return out

    def fly(self, seconds, delay=0.0, drift=None, **to):
        """Schedule a move to the given state. drift = {name: speed}: after the move the camera goes on slowly in this
        direction and comes to rest, unless another move takes over."""
        for name, b in self.flat(to).items():
            v = (drift or {}).get(name, 0.0)
            self.tracks[name].go(b, seconds, delay, v, self.COAST if v else 0.0)
        self.memo = (None, None)

    def jump(self, **to):
        """Set the state at once (only while the stage is not visible)."""
        for name, b in self.flat(to).items():
            self.tracks[name] = Track(self.scene, b)
        self.memo = (None, None)

    def now(self):
        """The whole state, to start another camera from the same place."""
        return {k: f() for k, f in self.tracks.items()}

    def state(self):
        t = self.scene.renderer.time
        if self.memo[0] != t:
            s = {k: f(t) for k, f in self.tracks.items()}
            self.memo = (t, s)
            raw = self.rot() @ (np.array([s["fx"], s["fy"], s["fz"]]) - self.origin)
            k = s["zoom"] / (1 - s["persp"] * raw[2])
            s["sx"], s["sy"] = s["ax"] - raw[0] * k, s["ay"] - raw[1] * k
        return self.memo[1]

    def get(self, name):
        return self.state()[name]


# ---------------------------------------------------------------- the stage

class Line3:
    """One of the two lines: get() returns (point, direction, from, to). Its trackers: op (the line), glow, shadow (the
    line's shadow on the floor), lit (how strongly the shadow is lit), sail (threads and sheet down to the shadow)."""

    def __init__(self, get, color):
        self.get, self.color = get, color
        self.op, self.glow, self.shadow, self.lit, self.sail = (ValueTracker(v) for v in (1.0, 1.0, 1.0, 0.0, 1.0))

    def at(self, t):
        p, d, _, _ = self.get()
        return p + t * d

    def to(self, **kw):
        """Animations: line.to(op=0.3, sail=0)."""
        return [getattr(self, k).animate.set_value(v) for k, v in kw.items()]


class Stage(Space):
    CORNER = (-6.0, -2.15)                                           # the small axes x, y, z

    def __init__(self, scene, origin=(2.2, 2.6, 1.0), floor=FLOOR, soft=(1.6, 1.6, 1.2, 1.1), weight=1.0, pool=900, **state):
        super().__init__(scene, origin=origin, unit=1.0, pool=1)
        self.view = CameraView(scene, **state)
        self.view.origin = self.origin
        self.mob = InkPool(pool)
        self.mob.add_updater(self._redraw)
        self.floor, self.soft, self.weight, self.axes_item = floor, soft, weight, None
        self.master = ValueTracker(1.0)                              # opacity of the whole picture
        self.sunk = ValueTracker(1.0)                                # 1: the lines are dim under the floor, 0: they are not
        self.centre = np.array([2.5, 2.5])                           # the middle of the floor grid
        self.quiet, self.lines = [], []
        self.halo = ValueTracker(1.0)                                # the farther line is cut where the nearer one passes
        self.reach = None                                            # height up to which the lines are drawn (hook)
        scene.add(self.mob)

    def fly(self, seconds, **kw):
        self.view.fly(seconds, **kw)

    def _add(self, build, band=SEG):
        item = super()._add(build)
        item.band = band
        self.items.sort(key=lambda i: i.band)
        return item

    def _redraw(self, mob):
        a, out = self.master.get_value(), []
        if a > 0.003:
            for item in self.items:
                o = item.op.get_value()
                if o > 0.003:
                    out += item.build(o, item.grown.get_value())
            if a < 0.999:
                out = [s.fade(a) for s in out]
        mob.draw(out)

    # ---- screen
    def fade(self, xy):
        """1 inside the picture, 0 at its borders and near the small axes."""
        g = self.view.get
        a, b, c, d = self.soft
        x, y = xy[:, 0], xy[:, 1]
        out = (smooth((x - g("left")) / a) * smooth((g("right") - x) / b) * smooth((y - g("low")) / c)
               * smooth((g("top") - y) / d))
        o = self.axes_item.op.get_value() if self.axes_item is not None else 0.0
        if o > 0.01:                                                 # room for the small axes
            out = out * (1 - o * (1 - smooth((np.hypot(x - self.CORNER[0], y - self.CORNER[1]) - 0.8) / 0.9)))
        return out

    def calm(self, xy):
        """Almost 0 behind the labels, 1 away from them: the grid and the threads step back there."""
        out = np.ones(len(xy))
        for m, op in self.quiet:
            a = op.get_value()
            if a > 0.01:
                r = (xy - m.get_center()[:2]) / [m.width / 2 + 0.14, m.height / 2 + 0.14]
                out *= 1 - 0.9 * a * (1 - smooth((np.linalg.norm(r, axis=1) - 0.9) / 0.9))
        return out

    def ends(self, p, q):
        """Screen ends, their divisors (perspective) and depths."""
        g = self.view.get
        X = np.array([self.w(p), self.w(q)]) @ self.view.rot().T
        k = 1 - g("persp") * X[:, 2]
        return X[:, :2] * (g("zoom") / k)[:, None] + [g("sx"), g("sy")], k, X[:, 2]

    def borders(self):
        g = self.view.get
        return g("left"), g("right"), g("low"), g("top")

    def clip(self, xy):
        """The part of the screen segment inside the borders as fractions (u0, u1), or None."""
        u0, u1 = 0.0, 1.0
        d = xy[1] - xy[0]
        x0, x1, y0, y1 = self.borders()
        for i, (lo, hi) in enumerate(((x0, x1), (y0, y1))):
            if abs(d[i]) < 1e-9:
                if not lo <= xy[0][i] <= hi:
                    return None
                continue
            a, b = sorted(((lo - xy[0][i]) / d[i], (hi - xy[0][i]) / d[i]))
            u0, u1 = max(u0, a), min(u1, b)
        return (u0, u1) if u1 - u0 > 1e-6 else None

    # ---- how open the floor is, from the view
    def open_(self):
        return float(smooth((90 - self.view.get("phi")) / 14))       # 0 while the floor is seen edge-on

    def aside(self):
        return self.open_() * float(smooth(self.view.get("phi") / 26))      # and 0 again from above

    # ---- drawing
    def stroke(self, p, q, color, width, alpha=1.0, glow=0.0, stops=24, vignette=True, cue=None, soft=False):
        """The segment pq with the depth cue; alpha is a number or a function of (points, screen points)."""
        xy, k, z = self.ends(p, q)
        c = self.clip(xy)
        if c is None or np.linalg.norm(xy[1] - xy[0]) < 1e-4:
            return []
        u = np.linspace(*c, stops)
        s = xy[0] + u[:, None] * (xy[1] - xy[0])
        t = u * k[0] / (u * k[0] + (1 - u) * k[1])                   # fraction of pq in space (perspective)
        depth = np.clip((z[0] + t * (z[1] - z[0])) / 9.0, -1, 1)
        p, q = np.asarray(p, float), np.asarray(q, float)
        a = alpha(p + t[:, None] * (q - p), s) if callable(alpha) else np.full(stops, float(alpha))
        if vignette:
            a = a * self.fade(s)
        if a.max() < 0.004:
            return []
        cue = self.aside() if cue is None else cue
        light = 1 + cue * np.minimum(0, 0.42 * depth - 0.04)
        rgb = BACK + np.clip(light, 0, 1)[:, None] * (np.array(_rgb(color)) - BACK)
        w = self.weight * width / 100 * (1 + 0.40 * cue * depth[[0, -1]]) / (
            1 + 0.6 * (k[0] + t[[0, -1]] * (k[1] - k[0]) - 1))
        d = (s[-1] - s[0]) / np.linalg.norm(s[-1] - s[0])
        n = np.array([-d[1], d[0]])
        grad = (np.array([*s[0], 0.0]), np.array([*s[-1], 0.0]))
        out = []
        layers = [(m, glow * g) for m, g in LINE_GLOW if glow > 0.01]
        if not vignette and layers:                                  # the glow of a segment is round at its ends, not cut off
            far, f = np.linalg.norm(s[-1] - s[0]), np.linspace(0, 1, 15)
            col = rgb[0] + f[:, None] * (rgb[-1] - rgb[0])
            for m, g in layers:
                c0, c1 = w * m / 2
                b = (a[0] + f * (a[-1] - a[0])) * g * smooth(np.minimum(f, 1 - f) * far / (0.35 * m * w.mean() + 1e-6) + 0.12)
                out.append(Raw([s[0] + n * c0, s[-1] + n * c1, s[-1] - n * c1, s[0] - n * c0], np.column_stack([col, b]), grad, soft))
            layers = []
        for m, g in [*layers, (1.0, 1.0)]:
            seen = np.nonzero(a * g > 0.0015)[0]                     # wide glow layers would reach over the border
            if not len(seen):
                continue
            i, j = max(seen[0] - 1, 0), min(seen[-1] + 1, stops - 1)
            c0, c1 = (w[0] + (w[1] - w[0]) * np.array([i, j]) / (stops - 1)) * m / 2
            out.append(Raw([s[i] + n * c0, s[j] + n * c1, s[j] - n * c1, s[i] - n * c0],
                           np.column_stack([rgb, a * g]), grad, soft))
        return out

    def spark(self, p, color, alpha=1.0, r=0.075, glow=1.0, core=INK):
        """A bright point with a soft round glow."""
        c = self.at(p)
        out = [disc(c, r * m, color, min(1.0, alpha * glow * a)) for m, a in GLOW] if glow > 0.01 else []
        return out + [disc(c, r, core, alpha)]

    def sheet(self, p, q, p2, q2, color, alpha, stops=14):
        """The quadrilateral p q q2 p2, coloured from the side pq (alpha[0]) to the side p2 q2 (alpha[1])."""
        xy = np.array([self.at(v)[:2] for v in (p, q, q2, p2)])
        a, b = xy[:2].mean(axis=0), xy[2:].mean(axis=0)
        seen = self.clip(np.array([a, b]))
        if seen is None:
            return []
        u = np.linspace(*seen, stops)[:, None]
        fall = (alpha[0] + (alpha[1] - alpha[0]) * u[:, 0]) * self.fade(a + u * (b - a))
        cut = clip_polygon(xy, *self.borders())
        if len(cut) < 3 or fall.max() < 0.012:
            return []
        rgba = np.column_stack([np.tile(_rgb(color), (stops, 1)), fall])
        return [Raw(cut, rgba, (np.array([*(a + u[0] * (b - a)), 0.0]), np.array([*(a + u[-1] * (b - a)), 0.0])), True)]

    # ---- the two lines and what belongs to them
    def pair(self, get1, get2):
        """The two lines, BLUE and ORANGE."""
        self.lines = [Line3(get1, BLUE), Line3(get2, ORANGE)]
        self._add(self._grid, FLOOR_BAND)
        self.grid = self.items[0]
        self._add(self._shadows, SHADOW).now()
        self._add(self._sails, SHEET).now()
        self._add(self._lines, LINE).now()
        self.grid.now()
        return self.lines

    def under(self, p):
        """The shadow of a point on the floor."""
        return np.array([p[0], p[1], self.floor])

    def by_depth(self):
        """The farther line first."""
        (p1, d1, _, _), (p2, d2, _, _) = (g.get() for g in self.lines)
        n = np.cross(d1, d2)
        near2 = ((p2 - p1) @ n) * (n @ self.view.rot()[2]) >= 0
        return self.lines if near2 else self.lines[::-1]

    def _far(self, X):
        """Shadows and threads of our lines end softly."""
        return 1 - smooth(((X[..., 0] + X[..., 1]) / np.sqrt(2) - 7.5) / 5.0)

    def _grid(self, a, _):
        g = self.open_() * a
        if g < 0.01:
            return []

        def fall(X, s):
            return 0.50 * g * self.calm(s) * np.exp(-((X[:, :2] - self.centre) ** 2).sum(axis=1) / 60)
        out, (cx, cy) = [], np.round(self.centre - 2.5).astype(int)
        if cx or cy:
            for k in range(-12, 13):
                out += self.stroke((cx + k, cy - 12, self.floor), (cx + k, cy + 12, self.floor), MUTED, 1.7, fall, stops=30,
                                   cue=0, soft=True)
                out += self.stroke((cx - 12, cy + k, self.floor), (cx + 12, cy + k, self.floor), MUTED, 1.7, fall, stops=30,
                                   cue=0, soft=True)
            return out
        for k in range(-9, 15):
            out += self.stroke((k, -9, self.floor), (k, 14, self.floor), MUTED, 1.7, fall, stops=30, cue=0, soft=True)
            out += self.stroke((-9, k, self.floor), (14, k, self.floor), MUTED, 1.7, fall, stops=30, cue=0, soft=True)
        return out

    def _shadows(self, a, _):
        out = []
        for g in self.lines:
            o, lit = g.shadow.get_value() * self.open_() * a, g.lit.get_value()
            if o > 0.01:
                p, d, lo, hi = g.get()
                out += self.stroke(self.under(p + lo * d), self.under(p + hi * d), g.color, 4.4 + 2.6 * lit,
                                   lambda X, s, o=o, lit=lit: (0.80 + 0.2 * lit) * o * self._far(X), glow=0.9 * lit, cue=0,
                                   soft=lit < 0.5)
        return out

    def _sails(self, a, _):
        """Thin threads and a faint sheet from each line down to its shadow."""
        out = []
        for g in self.by_depth():
            p, d, lo, hi = g.get()
            flat = np.hypot(d[0], d[1])
            o = g.sail.get_value() * self.aside() * a
            if o < 0.01 or abs(d[2]) < 1e-3 or flat < 1e-3:
                continue
            side = np.array([-d[1], d[0], 0]) / flat                 # the sheet seen edge-on is not drawn
            o *= min(1.0, abs(side @ self.view.rot()[2]) / 0.8) ** 1.5
            if o < 0.01:
                continue
            step = 0.35 / flat
            ks = np.arange((self.floor - p[2]) / d[2] + step, hi, step)
            for k in ks:
                q0, q1 = p + (k - step) * d, p + k * d
                f = o * self._far(q0)
                out += self.sheet(q0, q1, self.under(q0), self.under(q1), g.color, (0.15 * f, 0.04 * f))
            for k in ks:
                q = p + k * d

                def hang(X, s, q=q, f=o * self._far(q)):
                    up = np.clip((X[:, 2] - self.floor) / (q[2] - self.floor), 0, 1)
                    return f * self.calm(s) * (0.10 + 0.44 * up ** 1.5)
                out += self.stroke(q, self.under(q), g.color, 1.8, hang, stops=18, soft=True)
        return out

    def _lines(self, a, _):
        out, below = [], 1 - 0.8 * self.aside() * self.grid.op.get_value() * self.sunk.get_value()      # dim under the floor
        order = self.by_depth()
        q0, q1 = (order[1].at(v) for v in order[1].get()[2:])
        near, _, _ = self.ends(q0, q1)
        e = (near[1] - near[0]) / max(np.linalg.norm(near[1] - near[0]), 1e-9)
        for i, g in enumerate(order):
            o = g.op.get_value() * a
            if o < 0.004:
                continue
            p, d, lo, hi = g.get()
            if self.reach is not None and abs(d[2]) > 1e-6:
                hi = min(hi, (self.reach() - p[2]) / d[2])
            mine, _, _ = self.ends(p + lo * d, p + hi * d)
            f = (mine[1] - mine[0]) / max(np.linalg.norm(mine[1] - mine[0]), 1e-9)
            cut = self.halo.get_value() * smooth((abs(e[0] * f[1] - e[1] * f[0]) - 0.07) / 0.12) if i == 0 else 0.0

            def alpha(X, s, o=o, cut=cut):
                out = np.where(X[:, 2] < self.floor, below, 1.0) * o
                if cut > 0.01:
                    dist = np.abs((s[:, 0] - near[0, 0]) * e[1] - (s[:, 1] - near[0, 1]) * e[0])
                    out = out * (1 - cut * order[1].op.get_value() * (1 - smooth((dist - 0.07) / 0.10)))
                return out
            out += self.stroke(p + lo * d, p + hi * d, g.color, 6.5, alpha, glow=g.glow.get_value(), stops=90)
        return out

    # ---- objects (points may be callables)
    def seg(self, p, q, color=INK, width=5.5, glow=0.0, dashes=0, band=SEG, vignette=False, soft=False, cue=None):
        """The segment from p to q; glow may be a callable; dashes = n draws n dashes."""
        gp, gq = _call(p), _call(q)

        def build(a, g):
            if g < 1e-3:
                return []
            u, v = gp(), gq()
            v = u + g * (v - u)
            kw = dict(glow=glow() if callable(glow) else glow, stops=2, vignette=vignette, soft=soft, cue=cue)
            if vignette:
                kw["stops"] = 14
            if not dashes:
                return self.stroke(u, v, color, width, a, **kw)
            step = 1 / (2 * dashes - 1)
            return [s for i in range(dashes) for s in
                    self.stroke(u + 2 * i * step * (v - u), u + (2 * i + 1) * step * (v - u), color, width, a, **kw)]
        return self._add(build, band)

    def dot(self, p, color=INK, radius=0.08, glow=0.0, core=INK, band=DOT, vignette=False):
        """A point; glow may be a callable (it is multiplied by the opacity). It goes out when it leaves the picture;
        with vignette it fades towards the border together with the line it stands on."""
        gp = _call(p)

        def build(a, _):
            q = gp()
            x, y = self.at(q)[:2]
            x0, x1, y0, y1 = self.borders()
            a = a * float(smooth((min(x - x0, x1 - x, y - y0, y1 - y) + 0.3) / 0.35))
            if vignette:
                a = a * float(self.fade(np.array([[x, y]]))[0])
            return self.spark(q, color, a, radius * (0.6 + 0.4 * self.weight), glow() if callable(glow) else glow,
                              core) if a > 0.004 else []
        return self._add(build, band)

    def arrow(self, p, q, color=INK, width=5.5, tip=0.24, glow=0.0, band=SEG):
        gp, gq = _call(p), _call(q)

        def build(a, g):
            u, v = gp(), gq()
            v = u + g * (v - u)
            s, e = self.at(u)[:2], self.at(v)[:2]
            size = np.linalg.norm(e - s)
            if size < 0.02:
                return []
            t = min(tip, 0.6 * size)
            d = (e - s) / size
            n = np.array([-d[1], d[0]])
            short = u + (1 - 0.7 * t / size) * (v - u)                # the shaft ends inside the tip
            head = Raw([e, e - t * d + 0.42 * t * n, e - t * d - 0.42 * t * n], [*_rgb(color), a])
            return self.stroke(u, short, color, width, a, glow=glow, stops=2, vignette=False, cue=0) + [head]
        return self._add(build, band)

    def right_angle(self, corner, u, v, size=0.4, color=INK, width=2.8, band=TOP):
        """The mark of a right angle in space, between the directions u and v."""
        gc, gu, gv = _call(corner), _call(u), _call(v)

        def build(a, _):
            c, x, y = gc(), unit(gu()) * size, unit(gv()) * size
            kw = dict(stops=2, vignette=False, cue=0)
            return self.stroke(c + x, c + x + y, color, width, a, **kw) + self.stroke(c + x + y, c + y, color, width, a, **kw)
        return self._add(build, band)

    def face(self, corners, color=INK, alpha=0.12, edge=0.0, band=SHEET, lines=0):
        """A flat polygon in space (a list of points or a callable); lines = n draws n lines each way (4 corners)."""
        get = corners if callable(corners) else lambda: corners

        def build(a, _):
            pts = [np.asarray(p, float) for p in get()]
            cut = clip_polygon(np.array([self.at(p)[:2] for p in pts]), *self.borders())
            _, _, y0, y1 = self.borders()
            y = np.linspace(y0, y1, 24)                              # it fades towards the upper and the lower border
            fall = alpha * a * smooth((y - y0) / self.soft[2]) * smooth((y1 - y) / self.soft[3])
            out = [Raw(cut, np.column_stack([np.tile(_rgb(color), (24, 1)), fall]),
                       (np.array([0.0, y0, 0.0]), np.array([0.0, y1, 0.0])), True)] if len(cut) >= 3 else []
            kw = dict(stops=14, cue=0, soft=True)
            if edge:
                for p, q in zip(pts, pts[1:] + pts[:1]):
                    out += self.stroke(p, q, color, 1.8, edge * a, **kw)
            for k in range(1, lines + 1):
                s = k / (lines + 1)
                for i in (0, 1):
                    p, q = pts[i] + s * (pts[i + 1] - pts[i]), pts[(i + 3) % 4] + s * (pts[i + 2] - pts[(i + 3) % 4])
                    out += self.stroke(p, q, color, 1.2, 0.35 * edge * a, **kw)
            return out
        return self._add(build, band)

    def on_screen(self, v):
        """The part of the direction v that lies in the plane of the screen (for a right angle seen in its true shape)."""
        e = self.view.rot()[2]
        return np.asarray(v, float) - (np.asarray(v, float) @ e) * e

    def path(self, points, color=INK, width=2.8, band=TOP):
        """A thin curve in space through the points (a callable)."""
        def build(a, _):
            pts = points()
            return [s for p, q in zip(pts, pts[1:]) for s in
                    self.stroke(p, q, color, width, a, stops=2, vignette=False, cue=0)]
        return self._add(build, band)

    def flash(self, p, seconds=1.6):
        """Two rings run out from p, starting now."""
        t0, gp = self.scene.renderer.time, _call(p)
        self.scene.moving(t0, t0 + seconds)

        def build(a, _):
            x, out = self.scene.renderer.time - t0, []
            for delay in (0.0, 0.22):
                y = (x - delay) / 1.3
                if 0 < y < 1:
                    out.append(ring(self.at(gp()), 0.12 + 1.15 * (1 - (1 - y) ** 3), 0.03 * (1 - y), INK, 0.75 * (1 - y) ** 1.5))
            return out
        return self._add(build, TOP).now()

    def tag(self, mob, point, shift=(0.0, 0.35)):
        """A flat label beside a point of space: shift is a screen offset or a callable. The grid and the threads step
        back around it. show() / hide() at any time, also while the camera moves."""
        get, off = _call(point), shift if callable(shift) else (lambda: shift)
        op = ValueTracker(0.0)
        base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in mob.get_family() if len(m.points)]

        def follow(m):
            a = op.get_value() * self.master.get_value()
            m.move_to(self.at(get()) + np.array([*off(), 0.0]) if a > 0.003 else (0, 0, 0))
            for part, f, s in base:
                part.set_fill(opacity=f * a)
                part.set_stroke(opacity=s * a)
        mob.add_updater(follow)
        mob.op = op
        mob.show = lambda **kw: op.animate(**kw).set_value(1.0)
        mob.hide = lambda **kw: op.animate(**kw).set_value(0.0)
        mob.to = lambda v, **kw: op.animate(**kw).set_value(v)
        follow(mob)
        self.scene.add(mob)
        self.quiet.append((mob, op))
        return mob

    def beside(self, p, q, gap=0.4):
        """Offset for a label beside the segment pq: at a right angle to it on the screen, on the upper side."""
        gp, gq = _call(p), _call(q)

        def off():
            d = (self.at(gq()) - self.at(gp()))[:2]
            size = np.linalg.norm(d)
            if size < 1e-3:
                return 0.0, gap
            n = np.array([-d[1], d[0]]) / size
            return tuple(gap * (n if n[1] >= 0 else -n))
        return off

    def gizmo(self, size=0.74):
        """The directions of x, y, z in the corner. The axis that points at the viewer shrinks to a point with a ring:
        this view drops that coordinate; `swell` makes it pulse."""
        at = np.array(self.CORNER)
        self.swell = ValueTracker(0.0)
        item = self.axes_item = self._add(lambda a, _: self._axes(a, at, size), TOP)
        for i, name in enumerate("xyz"):
            m = MathTex(name, font_size=30, color=MUTED)

            def follow(m, i=i, name=name):
                v = self.view.rot()[:2, i]
                long, a = np.linalg.norm(v), item.op.get_value() * self.master.get_value()
                away = smooth((long - 0.25) / 0.3)                   # 0: the axis points at the viewer
                e = v / long if long > 1e-6 else np.zeros(2)
                x = self.view.rot()[:2, 0]
                same = name == "y" and (x @ v) / max(np.linalg.norm(x) * long, 1e-9) > 0.97      # x and y in one line
                m.move_to([*(at + v * size * 0.6 + [0, 0.24] if same else at + v * size + e * 0.2 if long > 0.2
                             else at + [-0.26, -0.26]), 0])
                other = 1.0 if name == "z" else smooth((abs(m.get_center()[0] - at[0]) - 0.1) / 0.14)      # not on the z axis,
                other = max(other, 1 - smooth((np.linalg.norm(self.view.rot()[:2, 2]) - 0.1) / 0.25))      # if it is seen
                point = 1 - smooth((long - 0.03) / 0.12)
                m.set_opacity(a * max(away * other, point))
                m.set_color(INK if point > 0.5 and self.swell.get_value() > 0.05 else MUTED)
            follow(m)
            m.add_updater(follow)
            self.scene.add(m)
            self.scene.allow_overlap(m)                              # lines passing here have faded out (fade)
        return item

    def _axes(self, a, at, size):
        out, R = [], self.view.rot()
        rgb = _rgb(MUTED)
        for i in np.argsort(R[2]):
            v = R[:2, i] * size
            long = np.linalg.norm(v)
            if long > 0.02:
                e, tip = v / long, min(0.17, 0.55 * long)
                n = np.array([-e[1], e[0]])
                out += [Raw([at + n * 0.012, at + v - e * tip * 0.8 + n * 0.012, at + v - e * tip * 0.8 - n * 0.012,
                             at - n * 0.012], [*rgb, a]),
                        Raw([at + v, at + v - e * tip + n * tip * 0.4, at + v - e * tip - n * tip * 0.4], [*rgb, a])]
        point = max(1 - smooth((np.linalg.norm(R[:2, i]) - 0.03) / 0.12) for i in range(3))
        s = self.swell.get_value()
        out.append(disc(at, 0.035 + 0.03 * s, MUTED, a))
        if point > 0.01:
            out.append(ring(at, 0.10 + 0.05 * s, 0.022 + 0.02 * s, INK if s > 0.05 else MUTED, a * point))
        return out


class LiveNumber(Pool):
    """A number that follows get(), with fixed LaTeX in front of it (lead); its centre, or with left=True its left end,
    is at the point `at` of the screen (or a callable); show() / hide()."""

    def __init__(self, get, at, lead=None, size=42, color=INK, digits=2, left=False):
        super().__init__(40)
        self.op, where, g = ValueTracker(0.0), _call(at), Glyphs.of(size)
        base, before, room = 0.5 * g.g["0"].height, [], 0.0
        if lead is not None:
            m = MathTex(lead, "0", font_size=size)
            m.shift(-m[1].get_bottom()[1] * UP - m.get_left()[0] * RIGHT)      # on the baseline, from x = 0
            before, room = [k.points.copy() for k in m[0].family_members_with_points()], m[0].width + 0.14 * size / 42

        def redo(m):
            a = self.op.get_value()
            if a < 0.003:
                return m.draw([])
            v, p = float(get()), where()
            s = number_text(v, digits)
            s = ("-" if v < 0 and float(s.replace(",", ".")) != 0 else "") + s
            x = p[0] - (0 if left else (room + g.width(s)) / 2)
            shift = np.array([x, p[1] - base, 0.0])
            m.draw([_Raw(k + shift, color, a) for k in before] + g.text(s, x + room, p[1] - base, color, a)[0])
        redo(self)
        self.add_updater(redo)

    def show(self, **kw):
        return self.op.animate(**kw).set_value(1.0)

    def hide(self, **kw):
        return self.op.animate(**kw).set_value(0.0)


# ---------------------------------------------------------------- the narrated scene

class Film(LA3DNarrated):
    """Base of the narrated scene. FROM / TO (names of environment variables) play only these beats: the beats before are
    run without rendering, so every beat finds the picture it needs; such a part has no sound."""
    FROM, TO = "SKEW_FROM", "SKEW_TO"
    BEATS = ()

    def setup(self):
        super().setup()
        self.spans, self.partial, self.caption = [], False, None
        self.voices, self.log = {}, dict(cues=[], beats=[], cut=[])

    def moving(self, t0, t1):
        """The picture changes by itself from t0 to t1 (a camera move): waits must be rendered frame by frame."""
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
        """Seconds from the start of the beat to the phrase, by the pauses of its recording (skew_lines_voice.py)."""
        if self._key not in self.voices:
            beat = self._beats[self._key]
            self.voices[self._key] = Voice(beat["text"], Path(self.NARRATION_DIR) / beat["file"])
        return self.voices[self._key].find(phrase)

    def until_phrase(self, phrase, lead=0.3):
        """Wait until `lead` seconds before the voice reaches the phrase; a picture that comes later is logged."""
        said = self.spoken(phrase)
        rest = self._t0 + max(0.0, said - lead) - self.renderer.time
        if rest > 1 / config.frame_rate:
            self.wait(rest)
        start = self.renderer.time - self._t0
        self.log["cues"].append(dict(beat=self._key, phrase=phrase, lead=lead, said=said, start=start))
        if start - said > 0.1:
            logger.warning(f"late by {start - said:.1f} s in {self._key}: {phrase}")

    def cue(self, phrase, lead=0.3):
        """Seconds until the voice reaches the phrase (for moves that must arrive with it)."""
        return max(0.2, self._t0 + self.spoken(phrase) - lead - self.renderer.time)

    def finish_beat(self):
        late = self.renderer.time - self._beat_end
        self.log["beats"].append(dict(beat=self._key, start=self._t0, clip=self._dur, over=late))
        if late > 0.05:
            logger.warning(f"beat {self._key} runs {late:.1f} s over its clip")
        super().finish_beat()

    def tear_down(self):
        """SKEW_LOG = a file: what cue_check.py reads (when every picture came, moves that were cut short)."""
        if os.environ.get("SKEW_LOG"):
            Path(os.environ["SKEW_LOG"]).write_text(json.dumps(self.log, ensure_ascii=False, indent=1), encoding="utf-8")
        super().tear_down()

    def run_beats(self):
        names = list(self.BEATS)
        first, last = os.environ.get(self.FROM, names[0]), os.environ.get(self.TO, names[-1])
        self.partial = (first, last) != (names[0], names[-1])
        for name in names[:names.index(last) + 1]:
            if self.partial and name in (names[0], first):
                self.next_section(name, skip_animations=name != first)
            getattr(self, f"b_{name}")()

    def subtitle(self, text, size=28):
        """The caption slot: cross-fades to the new text (None clears it); returns the animations."""
        out = [FadeOut(self.caption)] if self.caption is not None else []
        self.caption = None if text is None else fit(label(text, size), 11.0).move_to([0, CAPTION_Y, 0])
        return out + ([FadeIn(self.caption, shift=UP * 0.08)] if text is not None else [])
