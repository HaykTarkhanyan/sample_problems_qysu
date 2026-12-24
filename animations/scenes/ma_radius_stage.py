"""Drawing layer of the video about the radius of convergence (scenes/ma_radius_narrated.py). No Armenian text here.

    field = Field(MAIN)                            the plot: a box on the screen and the window it shows, both live
    bell = field.curve(lambda x, v: f(x))          a graph, cut exactly where it leaves the window
    poly = field.running([p0, p2, p4], root=0)     one curve for all degrees: the knob d = 1.3 is "0,3 of the way from p2 to p4"
    plane = Plane(ox, oy, u, xa, xb, h)            the complex plane; `open` unfolds it from the real line, which stands still
    field.to(plane.graph_view(y0, unit, ya, yb))   the graph exactly under the plane: the same x scale, the same zero
    scene.go(plane.to(r=1.0), {z.k.th: 1.2}, t=2)  one play from dictionaries {tracker: value}

Shapes, plot, formulas and timing are the general part of the stage of the Taylor video (scenes/ma_taylor_stage.py), so that both videos look
alike; new here are `Plane` with its disc and shadow, `glass`, `flags` and `bars`. Everything that moves is drawn by a function of trackers
("knobs") into fixed shapes that get new points every frame; nothing is swapped while an animation runs (_learnings/2026-12-22-2001).
"""
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, TAU, Arc, CapStyleType, Circle, Create, FadeOut, ManimColor, MathTex, RoundedRectangle, Text, ValueTracker, VGroup,
    VMobject, config, linear, logger, smooth, squish_rate_func, there_and_back,
)
from manim.utils.rate_functions import ease_in_out_sine, ease_out_sine  # noqa: E402

from _discrete import pause_icon  # noqa: E402
from _la3d import whole_frames  # noqa: E402
from _template import BG, BLUE, FONT, INK, MUTED, ORANGE, RED, HouseScene, fit, label  # noqa: E402
from narration import NarratedScene  # noqa: E402

NOTHING = np.zeros((0, 3))


# ---------------------------------------------------------------- the graph inside a window

def level_at(f, level, a, b, steps=28):
    """The argument between a and b where f reaches `level`; f(a) and f(b) lie on different sides of it."""
    side = f(a) > level
    for _ in range(steps):
        m = 0.5 * (a + b)
        if (f(m) > level) == side:
            a = m
        else:
            b = m
    return 0.5 * (a + b)


def cut(f, xa, xb, ya, yb, n=360):
    """The graph of f on [xa, xb] inside ya <= y <= yb: pieces (k, 2), each ending exactly where the graph crosses the border."""
    if xb - xa < 1e-6:
        return []
    x = np.linspace(xa, xb, n)
    y = np.asarray(f(x), float)
    side = np.where(y > yb, 1, np.where(y < ya, -1, 0))
    border = {1: yb, -1: ya}
    ends = [-1, *np.flatnonzero(np.diff(side)), n - 1]
    out = []
    for i, j in zip(np.array(ends[:-1]) + 1, ends[1:]):              # the samples i .. j lie on the same side
        s = side[i]
        if s != 0:
            if j < n - 1 and side[j + 1] == -s:                       # straight through the window between two samples
                q = np.linspace(level_at(f, border[s], x[j], x[j + 1]), level_at(f, border[-s], x[j], x[j + 1]), 6)
                out.append(np.column_stack([q, np.clip(f(q), ya, yb)]))
            continue
        piece = np.column_stack([x[i:j + 1], y[i:j + 1]])
        if i > 0:
            b = border[side[i - 1]]
            piece = np.vstack([[[level_at(f, b, x[i - 1], x[i]), b]], piece])
        if j < n - 1:
            b = border[side[j + 1]]
            piece = np.vstack([piece, [[level_at(f, b, x[j + 1], x[j]), b]]])
        out.append(piece)
    return out


def arm(f, root, end, ya, yb, n=300):
    """The graph of f from `root` towards `end`, up to the point where it leaves ya <= y <= yb for the first time (exactly there)."""
    x = np.linspace(root, end, n)
    y = np.asarray(f(x), float)
    out = np.flatnonzero((y > yb) | (y < ya))
    if len(out) == 0:
        return np.column_stack([x, y])
    j = out[0]
    if j == 0:
        return np.array([[root, float(np.clip(y[0], ya, yb))]])
    b = yb if y[j] > yb else ya
    return np.vstack([np.column_stack([x[:j], y[:j]]), [[level_at(f, b, x[j], x[j - 1]), b]]])


def even_steps(p, scale, m):
    """m points along the polyline p, evenly spaced on the screen (`scale`: screen units per unit of x and y)."""
    if len(p) < 2:
        return np.repeat(p[:1], m, axis=0)
    way = np.concatenate([[0.0], np.cumsum(np.hypot(*(np.diff(p, axis=0) * scale).T))])
    q = np.linspace(0, way[-1], m)
    return np.column_stack([np.interp(q, way, p[:, 0]), np.interp(q, way, p[:, 1])])


def grow(p, q, s, scale, m=170):
    """The arm p on its way to the arm q (0 <= s <= 1). Where the two graphs run together nothing moves but the small difference of
    their heights; from the point where they part, the tail of p flows into the tail of q, point by point. (Mixing the values of two
    polynomials instead lets a far branch shoot through the picture within two or three frames.)"""
    if s < 1e-6:
        return p
    if s > 1 - 1e-6:
        return q
    k = max(1, min(len(p), len(q)) - 1)
    apart = np.flatnonzero(np.abs(p[:k, 1] - q[:k, 1]) * scale[1] > 0.02)
    i = max(0, (apart[0] if len(apart) else k) - 1)
    head = (1 - s) * p[:i] + s * q[:i]
    return np.vstack([head, (1 - s) * even_steps(p[i:], scale, m) + s * even_steps(q[i:], scale, m)])


# ---------------------------------------------------------------- paths as arrays

def rgba(color, opacity):
    return np.array([[*ManimColor(color).to_rgb(), float(np.clip(opacity, 0, 1))]])


def corners(p):
    """A polyline through p (k, 2) as straight cubic curves."""
    p = np.column_stack([np.asarray(p, float), np.zeros(len(p))])
    a, b = p[:-1], p[1:]
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=1).reshape(-1, 3)


def strokes(a, b):
    """Separate straight segments a[i] -> b[i] in one shape."""
    a, b = (np.column_stack([v, np.zeros(len(v))]) for v in (np.asarray(a, float).reshape(-1, 2), np.asarray(b, float).reshape(-1, 2)))
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=1).reshape(-1, 3)


_K = 0.5522847498
_CIRCLE = np.array([[1, 0], [1, _K], [_K, 1], [0, 1], [0, 1], [-_K, 1], [-1, _K], [-1, 0], [-1, 0], [-1, -_K], [-_K, -1],
                    [0, -1], [0, -1], [_K, -1], [1, -_K], [1, 0]], float)


def discs(x, y, r):
    x, y, r = np.broadcast_arrays(*(np.atleast_1d(np.asarray(v, float)) for v in (x, y, r)))
    p = _CIRCLE[None] * r[:, None, None] + np.stack([x, y], -1)[:, None]
    return np.concatenate([p, np.zeros((*p.shape[:2], 1))], axis=2).reshape(-1, 3)


def dashes(a, b, dash=0.11, gap=0.09):
    """A dashed segment."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    n = np.linalg.norm(b - a)
    if n < 1e-6:
        return NOTHING
    s = np.arange(0, n, dash + gap)
    e = np.minimum(s + dash, n)
    d = (b - a) / n
    return strokes(a + s[:, None] * d, a + e[:, None] * d)


def arrow(a, b, head=0.17, wide=0.42):
    """The shaft from a to b and the two strokes of a head at b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    n = np.linalg.norm(b - a)
    if n < 1e-3:
        return NOTHING
    d = (b - a) / n
    side = np.array([-d[1], d[0]])
    h = min(head, 0.6 * n)
    return np.vstack([strokes([a], [b]), corners([b - h * d + h * wide * side, b, b - h * d - h * wide * side])])


def mix(a, b, u):
    return a + (b - a) * u


# ---------------------------------------------------------------- fixed shapes

class Shape(VMobject):
    """One shape for the whole video: put() gives it new points and a new style, clear() empties it."""

    def put(self, points, fill=None, stroke=None):
        a = max((fill or (0, 0))[1], (stroke or (0, 0, 0))[2])
        self.points = points if len(points) and a > 0.004 else NOTHING
        self.fill_rgbas = rgba(*(fill or (BG, 0)))
        color, width, opacity = stroke or (BG, 0, 0)
        self.stroke_rgbas = rgba(color, opacity)
        self.stroke_width = width
        return self

    def clear(self):
        self.points = NOTHING


class Glow(VGroup):
    """A stroke with a soft light round it: the same path in many widths, no visible steps."""
    LAYERS = [(1 - i / 9, 0.036) for i in range(9)]

    def __init__(self):
        super().__init__(*[Shape(cap_style=CapStyleType.ROUND) for _ in range(len(self.LAYERS) + 1)])

    def put(self, points, color, width, opacity=1.0, glow=1.0, spread=7.0):
        for s, (k, o) in zip(self, self.LAYERS):
            s.put(points if glow * opacity > 0.01 else NOTHING, stroke=(color, width * (1 + spread * k), o * glow * opacity))
        self[-1].put(points, stroke=(color, width, opacity))

    def clear(self):
        for s in self:
            s.clear()


class GlowDot(VGroup):
    LAYERS = [(1 - i / 11, 0.052) for i in range(11)]

    def __init__(self):
        super().__init__(*[Shape() for _ in range(len(self.LAYERS) + 1)])

    def put(self, x, y, r, color=INK, opacity=1.0, glow=1.0):
        for s, (k, o) in zip(self, self.LAYERS):
            s.put(discs(x, y, r * (1 + 3.2 * k)) if opacity * glow > 0.01 else NOTHING, fill=(color, o * glow * opacity))
        self[-1].put(discs(x, y, r), fill=(color, opacity))

    def clear(self):
        for s in self:
            s.clear()


class Shown(VGroup):
    """Static things whose opacity follows the tracker `op`; with `place` (a function giving x, y) they ride along."""

    def __init__(self, *mobs, at=0.0, place=None):
        super().__init__(*mobs)
        self.op = ValueTracker(at)
        self.op.owner = self
        self.base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in self.get_family() if len(m.points)]
        self.last, self.place = None, place
        self.here = np.array([*self.get_center()[:2], 0.0])
        self.add_updater(Shown.follow)
        self.follow()

    def follow(self):
        a = self.op.get_value()
        if self.place is not None and (a > 0.004 or self.last is None):      # what is invisible stays where it was last seen
            to = np.array([*self.place(), 0.0])
            self.shift(to - self.here)
            self.here = to
        if a == self.last:
            return
        self.last = a
        for m, f, s in self.base:
            m.set_fill(opacity=f * a)
            m.set_stroke(opacity=s * a)


class Drawn(VGroup):
    """A picture drawn by a function of its trackers: draw(shapes, v) with v.a (the opacity) and one value per knob. `watch` gives what
    else the picture depends on (the window of the plot); while nothing of all this changes, nothing is computed again."""

    def __init__(self, draw, shapes=(), glows=(), dots=(), watch=None, **knobs):
        super().__init__()
        self.op = ValueTracker(0.0)
        self.op.owner = self
        self.k = SimpleNamespace(**{name: ValueTracker(v) for name, v in knobs.items()})
        self.shapes = {}
        for names, kind in ((shapes, Shape), (glows, Glow), (dots, GlowDot)):
            for name in names:
                self.shapes[name] = kind()
                self.add(self.shapes[name])
        self.draw_, self.watch, self.key = draw, watch, None
        self.add_updater(Drawn.follow)
        self.follow()

    def follow(self):
        a = self.op.get_value()
        if a < 0.004:
            if self.key is not False:
                for m in self.shapes.values():
                    m.clear()
                self.key = False
            return
        v = {n: t.get_value() for n, t in vars(self.k).items()}
        if self.watch is not None:
            key = (a, *v.values(), *self.watch())
            if key == self.key:
                return
            self.key = key
        else:
            self.key = None
        self.draw_(self.shapes, SimpleNamespace(a=a, **v))


def on(*mobs, a=1.0):
    return {m.op: a for m in mobs}


def off(*mobs):
    return {m.op: 0.0 for m in mobs}


def win(v, a, b, rate=smooth):
    """The target v, reached between the shares a and b of the play."""
    return (v, a, b, rate)


# ---------------------------------------------------------------- words and formulas

def tex(s, size=36, color=INK):
    return MathTex(s, font_size=size, color=color)


def parts(*items, size=36):
    """A formula from (tex, colour) pairs."""
    m = MathTex(*[t for t, _ in items], font_size=size)
    for piece, (_, c) in zip(m, items):
        piece.set_color(c)
    return m


def words(text, size=26, color=INK):
    """One line of Armenian words with formulas between $ signs, all on one baseline."""
    group, x = VGroup(), 0.0
    pieces = text.split("$")
    for i, s in enumerate(pieces):
        if not s.strip():
            x += 0.004 * size * (len(s) > 0)
            continue
        if i % 2:
            m = MathTex(s, "x", font_size=1.38 * size, color=color)      # the x gives the baseline and goes
        else:
            m = Text(s.strip() + "Ա", font=FONT, font_size=size, color=color)
        last = m.submobjects[-1]
        base = last.get_bottom()[1]
        m.remove(last)
        gap = 0.0 if len(group) == 0 else 0.0045 * size if (s[0] == " " or pieces[i - 1][-1:] == " ") else 0.0012 * size
        m.shift([x + gap - m.get_left()[0], -base, 0])
        x = m.get_right()[0]
        group.add(m)
    return group


def lines(rows, size=26, color=INK, step=None):
    """Several lines, left aligned, with equal distances of the baselines."""
    out = VGroup()
    for i, r in enumerate((rows,) if isinstance(rows, str) else rows):
        out.add(words(r, size, color).shift(DOWN * i * (step or size / 62)))
    return out


def left_at(mob, x, y):
    return mob.move_to([x, y, 0], aligned_edge=LEFT)


def cross_at(x, y, r=0.16, width=6, color=INK):
    """INK: RED belongs to the error of the approximation."""
    m = VMobject(stroke_color=color, stroke_width=width, cap_style=CapStyleType.ROUND)
    m.points = strokes([[-r, -r], [-r, r]], [[r, r], [r, -r]])
    return m.shift([x, y, 0])


def check_at(x, y, size=42):
    return tex(r"\checkmark", size, INK).move_to([x, y, 0])


def frame(x0, x1, y0, y1, color=INK, width=2.2, radius=0.12, fill=0.0):
    r = RoundedRectangle(corner_radius=min(radius, 0.45 * (y1 - y0)), width=x1 - x0, height=y1 - y0).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    return VMobject(stroke_color=color, stroke_width=width, fill_color=color, fill_opacity=fill).set_points(r.points)


def around(mob, pad=0.15, **kw):
    return frame(mob.get_left()[0] - pad, mob.get_right()[0] + pad, mob.get_bottom()[1] - pad, mob.get_top()[1] + pad, **kw)


def bracket(x, y0, y1, color=INK, width=3.0):
    """The sign of a task: an open bracket on the left of its column. (A closed card would touch the ring of the pause.)"""
    return path_mob(corners([[x + 0.24, y1], [x, y1], [x, y0], [x + 0.24, y0]]), color, width)


def path_mob(points, color=INK, width=3.0, opacity=1.0):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    m.points = points
    return m


def plate(n, x, y, color=INK, r=0.23, size=32):
    return VGroup(Circle(radius=r, color=color, stroke_width=3).set_fill(BG, opacity=1), tex(str(n), size, color)).move_to([x, y, 0])


class Digits:
    """The outlines of the digits, the comma and the minus, taken once from LaTeX: a number that changes every frame costs nothing."""
    CHARS = "0123456789,-"
    _made = {}

    @classmethod
    def of(cls, size):
        if size not in cls._made:
            row = MathTex(*cls.CHARS, font_size=size)
            base = row[0].get_bottom()[1]
            g = {}
            for c, m in zip(cls.CHARS, row):
                pts = [q.points.copy() for q in m.family_members_with_points()]
                left, right = m.get_left()[0], m.get_right()[0]
                g[c] = ([q - np.array([left, base, 0]) for q in pts], right - left)
            wide = max(g[c][1] for c in "0123456789") * 1.10
            cls._made[size] = (g, wide)
        return cls._made[size]

    @classmethod
    def text(cls, s, x, y, size):
        """The points of s with its left edge at x and its baseline at y, and the right edge."""
        g, wide = cls.of(size)
        out = []
        for c in s:
            pts, w = g[c]
            cell = wide if c.isdigit() else w * 1.5
            out += [q + np.array([x + (cell - w) / 2, y, 0]) for q in pts]
            x += cell
        return np.vstack(out) if out else NOTHING, x


def live(get, x, y, digits=2, size=36, color=INK):
    """A number that follows get(), its left edge at x and its middle at y."""
    base = y - 0.115 * size / 36

    def draw(s, v):
        q = round(float(get()), digits) + 0.0                                  # + 0.0: no "-0,00"
        s["num"].put(Digits.text(f"{q:.{digits}f}".replace(".", ","), x, base, size)[0], fill=(color, v.a))
    return Drawn(draw, shapes=("num",), watch=lambda: (get(),))


class Row:
    """The running polynomial as a formula, always in the same place. It is set once at its full length; the terms only fade in, and the
    index changes on its own spot, so the row never jumps or shrinks."""

    def __init__(self, heads, equals, terms, x=-6.5, y=3.05, size=36, color=ORANGE):
        whole = MathTex(rf"P_{{{max(map(str, heads), key=len)}}}", equals, *terms, font_size=size, color=color)
        whole.shift(np.array([x, y, 0]) - self.foot(whole[0]))
        self.head = {}
        for n in heads:                                               # they end at the same place, so no gap is left before "(x)"
            m = MathTex(rf"P_{{{n}}}", font_size=size, color=color)
            self.head[n] = Shown(m.shift([whole[0].get_right()[0] - m.get_right()[0], y - self.foot(m[0])[1], 0]))
        self.equals = Shown(whole[1])
        self.t = [Shown(m) for m in whole[2:]]
        self.y = y

    @staticmethod
    def foot(piece):
        """The lower left corner of the letter P: the row stands on it."""
        p = piece[0]
        return np.array([p.get_left()[0], p.get_bottom()[1], 0.0])

    def all(self):
        return [*self.head.values(), self.equals, *self.t]

    def to(self, n, terms):
        """The row with the index n and its first `terms` terms."""
        return {**{m.op: float(k == n) for k, m in self.head.items()}, self.equals.op: 1.0,
                **{m.op: float(i < terms) for i, m in enumerate(self.t)}}

    def off(self):
        return off(*self.all())


# ---------------------------------------------------------------- the plot

class Field:
    """The plot: view = (left, right, low, high on the screen, xa, xb, ya, yb of the window). All eight are trackers, so the plot can
    move, grow and zoom; everything made by the methods below follows."""

    def __init__(self, view):
        self.k = [ValueTracker(v) for v in view]

    def to(self, view):
        return dict(zip(self.k, view))

    def jump(self, view):
        for t, v in zip(self.k, view):
            t.set_value(v)

    def now(self):
        return tuple(t.get_value() for t in self.k)

    def X(self, x):
        l, r, _, _, xa, xb, _, _ = self.now()
        return l + (np.asarray(x, float) - xa) * (r - l) / (xb - xa)

    def Y(self, y):
        _, _, b, t, _, _, ya, yb = self.now()
        return b + (np.asarray(y, float) - ya) * (t - b) / (yb - ya)

    def at(self, x, y):
        return np.stack(np.broadcast_arrays(self.X(x), self.Y(y)), -1)

    def spot(self, x, y, dx=0.0, dy=0.0):
        """A place on the screen that stays at the data point (x, y): for Shown(place=...)."""
        return lambda: tuple(self.at(x, y) + np.array([dx, dy]))

    # ---------- axes and ticks

    def axes(self):
        def draw(s, v):
            l, r, b, t, xa, xb, ya, yb = self.now()
            x0, y0 = float(self.X(0)), float(self.Y(0))
            pts = []
            if ya <= 0 <= yb:
                pts.append(arrow([l - 0.08, y0], [r + 0.26, y0], 0.14))
            if xa <= 0 <= xb:
                pts.append(arrow([x0, b - 0.08], [x0, t + 0.18], 0.14))
            s["axes"].put(np.vstack(pts) if pts else NOTHING, stroke=(MUTED, 2.4, 0.9 * v.a))
        return Drawn(draw, shapes=("axes",), watch=self.now)

    side_x = -0.27                                                 # the letter x stands above the end of its axis, or below (negative)

    def name_x(self):
        return Shown(tex("x", 32, MUTED), place=lambda: (self.now()[1] + 0.12, float(self.Y(0)) + self.side_x))

    def ticks(self, xs=(), ys=(), bare=()):
        """Ticks: numbers or (place, tex) or (place, tex, dx, dy); `bare` are x ticks without a number."""
        return Ticks(self, xs, ys, bare)

    # ---------- curves

    def curve(self, f, color=BLUE, width=5.0, glow=0.35, lo=-np.inf, hi=np.inf, root=None, n=360, **knobs):
        """The graph of f(x, v), cut at the window. The knob u draws it: from the left, or with `root` from there to both sides."""
        def draw(s, v):
            _, _, _, _, xa, xb, ya, yb = self.now()
            a, e = max(xa, lo), min(xb, hi)
            if v.u < 0.999:
                a, e = (a, mix(a, e, v.u)) if root is None else (mix(root, a, v.u), mix(root, e, v.u))
            pts = [corners(self.at(p[:, 0], p[:, 1])) for p in cut(lambda q: f(q, v), a, e, ya, yb, n) if len(p) > 1]
            s["line"].put(np.vstack(pts) if pts else NOTHING, color, width, v.a, glow=glow + v.lit)
        return Drawn(draw, glows=("line",), watch=self.now, u=1.0, lit=0.0, **knobs)

    def part(self, f, ends, color=ORANGE, width=4.0, glow=0.6, watch=None):
        """The graph of f between two live places: ends() gives them (the ends of the open interval of convergence)."""
        def draw(s, v):
            _, _, _, _, xa, xb, ya, yb = self.now()
            a, b = ends()
            pts = [corners(self.at(p[:, 0], p[:, 1])) for p in cut(f, max(a, xa), min(b, xb), ya, yb) if len(p) > 1]
            s["line"].put(np.vstack(pts) if pts else NOTHING, color, width, v.a, glow=glow)
        return Drawn(draw, glows=("line",), watch=lambda: (*self.now(), *ends()))

    def running(self, polys, root=0.0, color=ORANGE, width=5.0, glow=0.55, d=0.0):
        """One curve for a whole list of polynomials: the knob d says which one, between two numbers the first grows into the second.
        The knob u draws it from the point of contact to both sides."""
        def draw(s, v):
            l, r, b, t, xa, xb, ya, yb = self.now()
            scale = np.array([(r - l) / (xb - xa), (t - b) / (yb - ya)])
            i = int(min(max(v.d, 0.0), len(polys) - 1))
            part = v.d - i if i + 1 < len(polys) else 0.0
            sides = []
            for end in (xa, xb):
                end = mix(root, end, v.u)
                if abs(end - root) < 1e-6:
                    continue
                a = arm(polys[i], root, end, ya, yb)
                sides.append(a if part < 1e-6 else grow(a, arm(polys[i + 1], root, end, ya, yb), part, scale))
            pts = [corners(self.at(p[:, 0], p[:, 1])) for p in sides if len(p) > 1]
            s["line"].put(np.vstack(pts) if pts else NOTHING, color, width, v.a, glow=glow + v.lit)
        return Drawn(draw, glows=("line",), watch=self.now, u=1.0, lit=0.0, d=d)

    def ghost(self, poly, **kw):
        """A polynomial that has been: thin and quiet."""
        return self.curve(lambda x, v: poly(x), MUTED, 2.6, 0.0, **kw)

    # ---------- points and segments; places in data coordinates

    def dot(self, place, color=INK, r=0.085, glow=0.8, hollow=False, watch=(), **knobs):
        """A glowing dot at place(v), or a hollow ring; the knob `big` makes it swell."""
        def draw(s, v):
            x, y = self.at(*place(v))
            q = r * (1 + 0.5 * v.big)
            if hollow:
                s["ring"].put(discs(x, y, q), fill=(BG, v.a), stroke=(color, 3.4, v.a))
            else:
                s["dot"].put(x, y, q, color, v.a, glow=glow * (1 + 0.9 * v.big))
        return Drawn(draw, shapes=("ring",) if hollow else (), dots=() if hollow else ("dot",), big=0.0,
                     watch=lambda: (*self.now(), *(t.get_value() for t in watch)), **knobs)

    def seg(self, ends, color=INK, width=4.5, glow=0.35, dashed=False, watch=(), **knobs):
        """A segment between the two data points ends(v); the knob u draws it from its first end."""
        def draw(s, v):
            p, q = ends(v)
            a, b = self.at(*p), self.at(*q)
            b = a + (b - a) * min(1.0, v.u)
            if dashed:
                s["dash"].put(dashes(a, b), stroke=(color, width, v.a))
            else:
                s["line"].put(strokes([a], [b]) if v.u > 0.002 else NOTHING, color, width, v.a, glow=glow + v.lit)
        return Drawn(draw, shapes=("dash",) if dashed else (), glows=() if dashed else ("line",), u=1.0, lit=0.0,
                     watch=lambda: (*self.now(), *(t.get_value() for t in watch)), **knobs)

    def gap(self, f, g, x, width=6.0):
        """The error at the place x: the RED segment between the two graphs."""
        return self.seg(lambda v: ((v.x, float(f(v.x))), (v.x, float(g(v.x)))), RED, width, 0.7, x=x)

    def guide(self, x, y, base=0.0):
        """A dashed vertical line from the axis to the point (x, y)."""
        return self.seg(lambda v: ((v.x, base), (v.x, float(y(v.x)) if callable(y) else y)), MUTED, 2.4, dashed=True, x=x)

class Ticks(VGroup):
    """A set of ticks with their numbers; they follow the window and are hidden outside it."""

    def __init__(self, field, xs, ys, bare):
        super().__init__()
        self.field, self.op, self.key = field, ValueTracker(0.0), None
        self.op.owner = self
        self.marks = Shape()
        self.add(self.marks)
        self.items, self.bare = [], bare
        for axis, values in ((0, xs), (1, ys)):
            for t in values:
                v, s, dx, dy = (*t, 0.0, 0.0)[:4] if isinstance(t, tuple) else (t, f"{t:g}", 0.0, 0.0)
                m = tex(s, 30, MUTED)
                self.items.append((axis, v, m, dx, dy))
                self.add(m)
        self.add_updater(Ticks.follow)
        self.follow()

    def follow(self):
        a = self.op.get_value()
        view = self.field.now()
        if (a, view) == self.key:
            return
        self.key = (a, view)
        _, _, _, _, xa, xb, ya, yb = view
        x0, y0 = float(self.field.X(0)), float(self.field.Y(0))
        p, q = [], []
        for axis, v, m, dx, dy in self.items:
            seen = (xa <= v <= xb and ya <= 0 <= yb) if axis == 0 else (ya <= v <= yb and xa <= 0 <= xb)
            m.set_fill(opacity=a * seen)
            if not seen:                                          # parked inside, so that nothing invisible lies off the frame
                m.move_to([0.5 * (view[0] + view[1]), 0.5 * (view[2] + view[3]), 0])
                continue
            if axis == 0:
                X = float(self.field.X(v))
                m.move_to([X + dx, y0 - 0.34 + dy, 0])
                ends = ([X, y0 - 0.07], [X, y0 + 0.07])
            else:
                Y = float(self.field.Y(v))
                m.move_to([x0 - 0.18 - m.width / 2 + dx, Y + dy, 0])
                ends = ([x0 - 0.07, Y], [x0 + 0.07, Y])
            p.append(ends[0])
            q.append(ends[1])
        for v in self.bare:
            if xa <= v <= xb:
                X = float(self.field.X(v))
                p.append([X, y0 - 0.05])
                q.append([X, y0 + 0.05])
        self.marks.put(strokes(p, q) if p else NOTHING, stroke=(MUTED, 2.4, 0.9 * a))


# ---------------------------------------------------------------- what this video needs besides the plot

def rounds(x, y, r, dash=0.15, gap=0.11):
    """A dashed circle; the number of dashes is whole, so nothing jumps at the end, and it changes only a little while the circle grows."""
    if r < 0.05:
        return NOTHING
    n = max(6, int(round(TAU * r / (dash + gap))))
    a = np.arange(n) * TAU / n
    t = np.linspace(0, dash / (dash + gap) * TAU / n, 4)
    out = [corners(np.column_stack([x + r * np.cos(q + t), y + r * np.sin(q + t)])) for q in a]
    return np.vstack(out)


def flags(field, f, polys, xs, top=1.32):
    """Two flags at the places where the error is 0,1, on both sides of 0, with the RED gap at each. The knob i goes through the polynomials
    (1.3: on the way from number 1 to number 2, then the gaps are out of sight), `up` raises the flags. No number on them."""
    def draw(s, v):
        i = int(min(max(v.i, 0.0), len(xs) - 1))
        part = v.i - i if i + 1 < len(xs) else 0.0
        x = mix(xs[i], xs[min(i + 1, len(xs) - 1)], part)
        y0, h = float(field.Y(0)), mix(float(field.Y(0)), float(field.Y(top)), v.up)
        X = np.array([float(field.X(-x)), float(field.X(x))])
        s["poles"].put(strokes([[q, y0] for q in X], [[q, h] for q in X]), stroke=(INK, 3.4, v.a))
        k = 1 + 0.35 * v.big
        cloth = [corners([[q, h], [q + d * 0.36 * k, h - 0.13 * k], [q, h - 0.26 * k], [q, h]]) for q, d in zip(X, (1, -1))]     # towards 0
        s["cloth"].put(np.vstack(cloth), fill=(INK, v.a * v.up))
        near = max(0.0, 1 - 6 * min(part, 1 - part)) if part else 1.0
        p = polys[i if part < 0.5 else min(i + 1, len(xs) - 1)]
        a, b = field.at([-x, x], [float(f(x))] * 2), field.at([-x, x], [float(p(x))] * 2)
        s["gaps"].put(strokes(a, b), RED, 7.0, v.a * v.up * near * v.gap, glow=0.7)
    return Drawn(draw, shapes=("poles", "cloth"), glows=("gaps",), watch=field.now, i=0.0, up=0.0, big=0.0, gap=1.0)


def flag_sign(x, y):
    """The small flag of the legend, standing at x, y."""
    return VGroup(path_mob(strokes([[x, y - 0.27]], [[x, y + 0.27]]), INK, 3.4),
                  path_mob(corners([[x, y + 0.27], [x + 0.32, y + 0.15], [x, y + 0.03]]), INK, 3.4))


def glass(field, f, polys, x0, at, r=1.2):
    """A round glass over the graph at x0, and only inside it the polynomials: the knob d goes through them, those before stay as ghosts.
    zoom: screen units for 1; mid: the height in the middle of the glass; u opens it."""
    at = np.asarray(at, float)

    def draw(s, v):
        p = field.at(x0, float(f(x0)))
        c, q = mix(p, at, v.u), r * v.u
        s["spot"].put(discs(p[0], p[1], 0.17), stroke=(INK, 2.4, v.a))
        way = (at - p) / np.linalg.norm(at - p)
        s["ray"].put(strokes([p + 0.17 * way], [c - q * way]) if v.u > 0.3 else NOTHING, stroke=(INK, 1.8, 0.7 * v.a))
        s["glass"].put(discs(c[0], c[1], q), fill=(BG, v.a), stroke=(INK, 3.0, v.a))
        if q < 0.1:
            for name in ("upright", "graph", "ghosts", "now", "gap", "dots", "dot"):
                s[name].clear()
            return

        def inside(g):
            t = np.linspace(-q, q, 120)
            w = np.column_stack([t, (g(x0 + t / v.zoom) - v.mid) * v.zoom])
            w = w[np.hypot(w[:, 0], w[:, 1]) < q - 0.02]
            return corners(c + w) if len(w) > 1 else NOTHING

        i = int(min(max(v.d, 0.0), len(polys) - 1))
        part = v.d - i if i + 1 < len(polys) else 0.0
        now = (lambda t: (1 - part) * polys[i](t) + part * polys[i + 1](t)) if part else polys[i]
        s["upright"].put(dashes(c - [0, q - 0.02], c + [0, q - 0.02]), stroke=(MUTED, 2.0, 0.8 * v.a))
        s["graph"].put(inside(f), BLUE, 5.5, v.a, glow=0.4)
        old = [w for w in (inside(g) for g in polys[:i + (part > 0)]) if len(w)]
        s["ghosts"].put(np.vstack(old) if old else NOTHING, stroke=(MUTED, 2.4, 0.6 * v.a))
        s["now"].put(inside(now), ORANGE, 4.2, v.a * v.show, glow=0.5)
        y, h = (float(f(x0)) - v.mid) * v.zoom, (float(now(x0)) - v.mid) * v.zoom
        h = float(np.clip(h, -q + 0.1, q - 0.1))
        s["gap"].put(strokes([c + [0, y]], [c + [0, h]]), RED, 5.5, v.a * v.show, glow=0.6)
        s["dots"].put(discs(c[0], c[1] + y, 0.075), fill=(BLUE, v.a))
        s["dot"].put(c[0], c[1] + h, 0.08, ORANGE, v.a * v.show, glow=0.8)
    return Drawn(draw, shapes=("spot", "ray", "glass", "upright", "ghosts", "dots"), glows=("graph", "gap", "now"), dots=("dot",), watch=field.now,
                 u=0.0, zoom=5.5, mid=0.86, d=0.0, show=0.0)


def bars(size, box, n=7, one=1.45, cap=1.95):
    """The sizes of the terms at the point z as bars: size() gives |z|, bar number k has the height |z|^(2k), the dashed line is 1. Bars that
    are too tall are cut at `cap` and open at the top. The knob m says how many bars stand."""
    x0, x1, y0 = box
    step = (x1 - x0) / n
    mid = [x0 + (k + 0.5) * step for k in range(n)]

    def draw(s, v):
        s["base"].put(strokes([[x0 - 0.08, y0]], [[x1 + 0.08, y0]]), stroke=(MUTED, 2.4, 0.9 * v.a))
        s["one"].put(dashes([x0 - 0.08, y0 + one], [x1 + 0.08, y0 + one]), stroke=(MUTED, 2.2, 0.9 * v.a))
        shut, cut_ = [], []
        for k, x in enumerate(mid):
            up = float(np.clip(v.m - k, 0, 1))
            h = one * size() ** (2 * k) * up
            if h < 2e-3:
                continue
            a, b, t = x - 0.32 * step, x + 0.32 * step, min(h, cap)
            if h > cap:
                cut_.append(corners([[a, y0], [b, y0], [b, y0 + t], [x + 0.10 * step, y0 + t - 0.12], [x - 0.08 * step, y0 + t + 0.06], [a, y0 + t - 0.06], [a, y0]]))
            else:
                shut.append(corners([[a, y0], [b, y0], [b, y0 + t], [a, y0 + t], [a, y0]]))
        s["bars"].put(np.vstack(shut + cut_) if shut or cut_ else NOTHING, fill=(ORANGE, 0.92 * v.a))
    return Drawn(draw, shapes=("base", "one", "bars"), watch=lambda: (size(),), m=float(n)), mid


# ---------------------------------------------------------------- the complex plane over the graph

class Plane(Field):
    """The complex plane: 0 at (ox, oy) on the screen, u units for 1 in both directions, from xa to xb and from -h to h. `open` = 0: only the
    real line; it unfolds upwards and downwards while `open` goes to 1. dot, seg, spot and ticks are those of the plot. The disc has its
    centre c on the real line; `radius` is either the tracker r or, tied, the distance from c to the points of `reach`."""

    def __init__(self, ox, oy, u, xa, xb, h):
        self.t = SimpleNamespace(**{n: ValueTracker(v) for n, v in dict(ox=ox, oy=oy, u=u, xa=xa, xb=xb, h=h, open=0.0, c=0.0, r=0.0).items()})
        self.reach = None

    def to(self, **values):
        return {getattr(self.t, n): v for n, v in values.items()}

    def jump(self, **values):
        for n, v in values.items():
            getattr(self.t, n).set_value(v)

    def get(self, n):
        return getattr(self.t, n).get_value()

    def X(self, x):
        return self.get("ox") + self.get("u") * np.asarray(x, float)

    def Y(self, y):
        return self.get("oy") + self.get("u") * self.get("open") * np.asarray(y, float)

    def now(self):
        g = self.get
        l, r, k = g("ox") + g("u") * g("xa"), g("ox") + g("u") * g("xb"), g("u") * g("h") * g("open")
        return l, r, g("oy") - k, g("oy") + k, g("xa"), g("xb"), -g("h"), g("h")

    def graph_view(self, y0, unit, ya, yb):
        """The window of the graph that stands exactly under (or on) the plane: the same x scale, its axis at the height y0."""
        l, r = self.now()[:2]
        return l, r, y0 + unit * ya, y0 + unit * yb, self.get("xa"), self.get("xb"), ya, yb

    def radius(self):
        if self.reach is None:
            return self.get("r")
        return float(np.hypot(self.get("c") - self.reach[0], self.reach[1]))

    def state(self):
        return (*self.now(), self.get("c"), self.radius())

    def grid(self):
        def draw(s, v):
            l, r, b, t, xa, xb, ya, yb = self.now()
            k = self.get("open")
            for name, step, o in (("half", 0.5, 0.14), ("whole", 1.0, 0.29)):
                xs = np.arange(np.ceil(xa / step), np.floor(xb / step) + 1) * step
                ys = np.arange(np.ceil(ya / step), np.floor(yb / step) + 1) * step
                X, Y = self.X(xs), self.Y(ys)
                lines_ = [strokes([[q, b] for q in X], [[q, t] for q in X]), strokes([[l, q] for q in Y], [[r, q] for q in Y])]
                s[name].put(np.vstack(lines_) if k > 0.01 else NOTHING, stroke=(MUTED, 1.6, o * v.a))
            s["up"].put(arrow([float(self.X(0)), b], [float(self.X(0)), t + 0.12 * k], 0.14) if k > 0.05 else NOTHING, stroke=(MUTED, 2.4, 0.9 * v.a))
        return Drawn(draw, shapes=("half", "whole", "up"), watch=self.now)

    def line(self):
        """The real line. It never moves while the plane opens."""
        def draw(s, v):
            l, r = self.now()[:2]
            y = self.get("oy")
            s["line"].put(arrow([l - 0.05, y], [r + 0.2, y], 0.14), stroke=(MUTED, 2.6, v.a))
            s["light"].put(strokes([[l, y]], [[r, y]]) if v.lit > 0.01 else NOTHING, INK, 4.0, v.lit * v.a, glow=0.9)
        return Drawn(draw, shapes=("line",), glows=("light",), watch=self.now, lit=0.0)

    def disc(self):
        """The disc: `fill` its face, `edge` the circle, `dash` the circle as a dashed line (a disc that is only supposed)."""
        def draw(s, v):
            x, y, r = float(self.X(self.get("c"))), self.get("oy"), self.get("u") * self.radius()
            s["face"].put(discs(x, y, r) if r > 0.01 else NOTHING, fill=(BLUE, 0.20 * v.fill * v.a))
            s["edge"].put(discs(x, y, r) if r > 0.01 else NOTHING, BLUE, 3.6, v.edge * v.a, glow=0.5 + v.lit)
            s["dash"].put(rounds(x, y, r), stroke=(BLUE, 3.6, v.dash * v.a))
        return Drawn(draw, shapes=("face", "dash"), glows=("edge",), watch=self.state, fill=1.0, edge=1.0, dash=0.0, lit=0.0)

    def shadow(self, graph):
        """The shadow of the disc on the real line; `low`: also on the axis of the graph below, `fall`: the two guides between them, `hollow`:
        rings at its ends."""
        def draw(s, v):
            c, r = self.get("c"), self.radius()
            y, y1 = self.get("oy"), float(graph.Y(0))
            a, b = float(self.X(c - r)), float(self.X(c + r))
            if b - a < 0.02:
                for q in s.values():
                    q.clear()
                return
            s["bar"].put(strokes([[a, y]], [[b, y]]), BLUE, 9.0, 0.95 * v.a, glow=0.5 + v.lit, spread=3.0)
            s["low"].put(strokes([[a, y1]], [[b, y1]]), stroke=(BLUE, 9.0, 0.9 * v.low * v.a))
            g = [dashes([q, y], [q, mix(y, y1, v.fall)], 0.10, 0.10) for q in (a, b)] if v.fall > 0.01 else []
            s["fall"].put(np.vstack(g) if g else NOTHING, stroke=(BLUE, 2.4, 0.8 * v.a))
            rings = [(a, y), (b, y)] + [(a, y1), (b, y1)] * int(v.low > 0.5)
            s["ends"].put(discs([q[0] for q in rings], [q[1] for q in rings], 0.10), fill=(BG, v.hollow * v.a), stroke=(BLUE, 3.6, v.hollow * v.a))
        return Drawn(draw, shapes=("fall", "low", "ends"), glows=("bar",), watch=lambda: (*self.state(), *graph.now()), low=0.0, fall=0.0, hollow=0.0, lit=0.0)

    def witness(self, x, r=0.085):
        """A point of the real line that shows whether it lies in the open disc: a hollow ring outside, a filled glowing dot inside."""
        def draw(s, v):
            X, y = float(self.X(x)), self.get("oy")
            inside = float(np.clip((self.radius() - abs(x - self.get("c"))) / 0.05, 0, 1)) * v.live
            s["ring"].put(discs(X, y, r), fill=(BG, v.a), stroke=(INK, 3.2, v.a))
            s["dot"].put(X, y, r * (1.05 + 0.25 * inside), INK, v.a * inside, glow=1.2)
        return Drawn(draw, shapes=("ring",), dots=("dot",), watch=self.state, live=1.0)

    def outer(self, r):
        """A larger circle round the centre, dashed and MUTED: a disc that is only supposed."""
        def draw(s, v):
            s["ring"].put(rounds(float(self.X(self.get("c"))), self.get("oy"), self.get("u") * v.r), stroke=(MUTED, 3.2, v.a))
        return Drawn(draw, shapes=("ring",), watch=self.state, r=r)

    def point(self, color=INK, r=0.085, **polar):
        """A point z = c + rad e^(i th) (th in turns), c its own knob."""
        return self.dot(lambda v: (v.c + v.rad * np.cos(TAU * v.th), v.rad * np.sin(TAU * v.th)), color, r, **{"c": 0.0, "rad": 0.8, "th": 0.1, **polar})

    @staticmethod
    def place(z):
        """The place of a point made by `point`, from its knobs."""
        c, r, th = z.k.c.get_value(), z.k.rad.get_value(), z.k.th.get_value()
        return c + r * np.cos(TAU * th), r * np.sin(TAU * th)

    def ray(self, z, color=INK):
        """The segment from the centre of the point z to z, live."""
        return self.seg(lambda v: ((z.k.c.get_value(), 0), self.place(z)), color, 3.6, 0.3, watch=(z.k.c, z.k.rad, z.k.th))

    def name_of(self, z, s, away=0.30, size=34, color=INK):
        """The letter of z, always on the far side of the centre."""
        def place():
            x, y = self.place(z)
            c = z.k.c.get_value()
            n = max(np.hypot(x - c, y), 1e-6)
            return tuple(self.at(x, y) + away * np.array([(x - c) / n, y / n]))
        return Shown(tex(s, size, color), place=place)


# ---------------------------------------------------------------- the scene base

class RadiusBase(NarratedScene, HouseScene):
    """Timing by the narration, and one play from dictionaries {tracker: value}."""
    STOP_AT, STOP_WIDE = (2.45, -2.10), 3.7                     # the pause sign of every stop: left edge, height on the screen, width
    RING_AT = (6.60, -2.10)                                     # the ring, as in `task_ask` of scenes/skew_lines_narrated.py (measured)

    def setup(self):
        super().setup()
        self.temporary, self.partial = [], False

    def say(self, key):
        """A part of the video (MA_FROM / MA_TO) has no sound and no subtitles: its clock starts later than the clips."""
        if not self.partial:
            return super().say(key)
        seconds = self._beats[key]["seconds"]
        self._beat_end = self.renderer.time + seconds + self.PAD
        return seconds

    def new(self, *mobs, place=None):
        return Shown(*mobs, place=place)

    def layers(self, *mobs):
        """Things that stay in the scene in this order, bottom first, also while they are invisible."""
        for m in mobs:
            m.stays = True
        self.add(*mobs)

    def go(self, *what, t=0.6, rate=None):
        """One play from dictionaries (a later one wins) and animations. A value may be win(value, from, to)."""
        targets, anims = {}, []
        for w in what:
            targets.update(w) if isinstance(w, dict) else anims.append(w)
        owners = []
        for k, value in targets.items():
            owner = getattr(k, "owner", None)
            if owner is not None:
                owners.append(owner)
                v = value[0] if isinstance(value, tuple) else value
                if v > 0 and owner not in self.mobjects:
                    self.add(owner)
            if isinstance(value, tuple):
                v, a, b, r = value
                func = squish_rate_func(r, a, b)
            else:
                v, func = value, rate
            if abs(k.get_value() - v) > 1e-9:
                anims.append((k.animate(rate_func=func) if func else k.animate).set_value(v))
        if anims:
            self.play(*anims, run_time=whole_frames(t))
        elif t > 0:
            self.wait(t)
        for owner in owners:
            owner.follow()
            if owner.op.get_value() < 1e-3 and owner in self.mobjects and not getattr(owner, "stays", False):
                self.remove(owner)
        if self.temporary:
            self.remove(*self.temporary)
            self.temporary = []

    def play(self, *args, **kw):
        warned = self.__dict__.setdefault("_warned_off_frame", set())
        for a in args:
            m = getattr(a, "mobject", None)
            if isinstance(m, ValueTracker):
                warned.add(id(m))                                  # a tracker is not on the screen
        super().play(*args, **kw)

    def ripple(self, at, color=INK, size=0.75):
        """A ring that spreads from a point and is gone."""
        r = Circle(radius=0.1, color=color, stroke_width=3.2).move_to([*np.asarray(at)[:2], 0])
        self.add(r)
        self.temporary.append(r)
        return r.animate(rate_func=ease_out_sine).scale(size / 0.1).set_stroke(width=0.4, opacity=0)

    def swell(self, *mobs, s=1.14):
        """A swell and back of things that stand still (whole Shown objects, never a part of one)."""
        return [m.animate(rate_func=there_and_back).scale(s) for m in mobs]

    def beat_of(self, knob, t=0.8, high=1.0, *more):
        """A knob goes up and comes back."""
        self.go({knob: high}, *more, t=t / 2, rate=ease_in_out_sine)
        self.go({knob: 0.0}, t=t / 2, rate=ease_in_out_sine)

    def shown(self):
        return [m for m in self.mobjects if isinstance(m, (Shown, Drawn, Ticks)) and m.op.get_value() > 0]

    def wipe(self, *also, keep=(), t=0.6, first=0.4):
        """Everything on the screen fades out except `keep`; `also` are further targets of the same play (they win). With `also` the old
        things are gone after the share `first`, and new things only then appear: two pictures never lie on each other."""
        if not also:
            self.go({m.op: 0.0 for m in self.shown() if m not in keep}, t=t)
            return
        what = {m.op: win(0.0, 0.0, first) for m in self.shown() if m not in keep}
        for w in also:
            if not isinstance(w, dict):
                raise TypeError("wipe takes dictionaries")
            for k, v in w.items():
                if getattr(k, "owner", None) is None or isinstance(v, tuple):
                    what[k] = v
                elif v < k.get_value() - 1e-6:
                    what[k] = win(v, 0.0, first)
                else:
                    what[k] = win(v, 0.8 * first, 1.0) if k.get_value() < 0.01 else v
        self.go(what, t=t)

    # ---------- time

    def due(self, phrase, lead=0.3):
        """The moment the voice reaches the phrase."""
        text = self._beats[self._key]["text"]
        i = text.find(phrase)
        if i < 0:
            raise ValueError(f"phrase {phrase!r} not in beat {self._key!r}")
        return self._t0 + max(0.0, i / len(text) * self._dur - lead)

    def until_phrase(self, phrase, lead=0.3):
        """As in scenes/narration.py; a picture that comes late is reported."""
        self.until_time(self.due(phrase, lead), phrase)

    def until_time(self, due, phrase=""):
        now = self.renderer.time
        if now - due > 0.35:
            logger.warning(f"LATE by {now - due:.1f} s in {self._key} at '{phrase}'")
        if due - now > 1 / config.frame_rate:
            self.wait(due - now)

    def run_to(self, phrase, *what, side=(), rate=None, least=0.5, lead=0.3):
        """One move from now until the voice reaches `phrase`; side = [(phrase, dictionary, seconds)] start at their own words."""
        now = self.renderer.time
        total = self.due(phrase, lead) - now
        if total < least:
            logger.warning(f"SHORT: {total:.1f} s for a move in {self._key} up to '{phrase}'")
            total = least
        extra = {}
        for words_, targets, seconds in side:
            a = min(0.98, max(0.0, (self.due(words_, lead) - now) / total))
            b = min(1.0, a + seconds / total)
            extra.update({k: win(v, a, b) for k, v in targets.items()})
        self.go(*what, extra, t=total, rate=rate)

    def finish_beat(self, hold=0.0, allow=0.0):
        """`allow`: seconds without words that the last move of the beat takes on purpose."""
        over = self.renderer.time - self._beat_end
        if over > 0.4 + allow:
            logger.warning(f"LATE: {self._key} runs {over:.1f} s over its clip")
        super().finish_beat()
        if hold:
            self.wait(hold)

    # ---------- the stops: look and order of the pause as in scenes/skew_lines_narrated.py

    def stop_sign(self, text, size=26):
        """The pause sign with its words, always at the same place; it comes with the words 'Pause the video'."""
        x, y = self.STOP_AT
        sign = VGroup(pause_icon(INK), label(text, size)).arrange(RIGHT, buff=0.25)
        return self.new(left_at(fit(sign, self.STOP_WIDE), x, y))

    def think(self, seconds):
        """After the last syllable a ring fills for the whole thinking time, with everything still in view."""
        self.finish_beat()
        ring = Arc(radius=0.28, start_angle=TAU / 4, angle=-TAU, color=INK, stroke_width=7).move_to([*self.RING_AT, 0])
        self.play(Create(ring, rate_func=linear), run_time=seconds)
        self.play(FadeOut(ring), run_time=0.3)


__all__ = [n for n in dir() if not n.startswith("__")]
