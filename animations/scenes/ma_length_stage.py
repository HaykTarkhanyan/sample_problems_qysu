"""Drawing layer of the video about the length of a curve (scenes/ma_length_narrated.py). No Armenian text here.

    pl = Plot((x0, x1, y0, y1), (0, 1), (0, 1))        a plot: data -> screen, and things drawn in data coordinates
    red = Stairs(pl, diagonal, k=0)                    the staircase with 2**k steps over a curve
    scene.go({red.k.h: 1, red.k.v: 1}, t=1); red.finer()   every corner moves inside: two pieces glide, their lengths stay
    blue = Broken(pl, arc, ts)                         an inscribed broken line; the knob `u` pulls the middles onto the curve
    scene.go({line.op: 1, line.k.h: 34.6}, t=8)        one play from a dictionary {tracker: value}

Everything that moves is drawn by a function of trackers ("knobs") into fixed shapes that get new points every frame; nothing is
swapped while an animation runs (_learnings/2026-12-22-2001). Shapes, plot, `go` and the pause are those of ma_lagrange_stage.py.
"""
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, CapStyleType, Circle, ManimColor, MathTex, RoundedRectangle, Text, ValueTracker, VGroup, VMobject, config, linear,
    logger, smooth, squish_rate_func,
)
from manim.utils.rate_functions import ease_in_out_sine, ease_out_sine  # noqa: E402

from _discrete import pause_icon  # noqa: E402
from _la3d import whole_frames  # noqa: E402
from _template import BG, BLUE, FONT, INK, MUTED, ORANGE, RED, HouseScene, fit, label  # noqa: E402
from narration import NarratedScene  # noqa: E402

NOTHING = np.zeros((0, 3))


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
    """The two strokes of a head at b and the shaft from a."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    n = np.linalg.norm(b - a)
    if n < 1e-3:
        return NOTHING
    d = (b - a) / n
    side = np.array([-d[1], d[0]])
    h = min(head, 0.6 * n)
    return np.vstack([strokes([a], [b]), corners([b - h * d + h * wide * side, b, b - h * d - h * wide * side])])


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
            s.put(discs(x, y, r * (1 + 2.7 * k)) if opacity * glow > 0.01 else NOTHING, fill=(color, 0.85 * o * glow * opacity))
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
        if self.place is not None:
            to = np.array([*self.place(), 0.0])
            self.shift(to - self.here)
            self.here = to
        a = self.op.get_value()
        if a == self.last:
            return
        self.last = a
        for m, f, s in self.base:
            m.set_fill(opacity=f * a)
            m.set_stroke(opacity=s * a)


class Drawn(VGroup):
    """A picture drawn by a function of its trackers: draw(shapes, v) with v.a (the opacity) and one value per knob."""

    def __init__(self, draw, shapes=(), glows=(), dots=(), **knobs):
        super().__init__()
        self.op = ValueTracker(0.0)
        self.op.owner = self
        self.k = SimpleNamespace(**{name: ValueTracker(v) for name, v in knobs.items()})
        self.shapes = {}
        for names, kind in ((shapes, Shape), (glows, Glow), (dots, GlowDot)):
            for name in names:
                self.shapes[name] = kind()
                self.add(self.shapes[name])
        self.draw_ = draw
        self.add_updater(Drawn.follow)
        self.follow()

    def follow(self):
        a = self.op.get_value()
        if a < 0.004:
            for m in self.shapes.values():
                m.clear()
            return
        self.draw_(self.shapes, SimpleNamespace(a=a, **{n: t.get_value() for n, t in vars(self.k).items()}))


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


def cross_at(x, y, r=0.17, width=6, color=RED):
    m = VMobject(stroke_color=color, stroke_width=width, cap_style=CapStyleType.ROUND)
    m.points = strokes([[-r, -r], [-r, r]], [[r, r], [r, -r]])
    return m.shift([x, y, 0])


def check_at(x, y, size=42):
    return tex(r"\checkmark", size, INK).move_to([x, y, 0])


def frame(x0, x1, y0, y1, color=INK, width=2.2, radius=0.12, fill=0.0):
    r = RoundedRectangle(corner_radius=radius, width=x1 - x0, height=y1 - y0).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    return VMobject(stroke_color=color, stroke_width=width, fill_color=color, fill_opacity=fill).set_points(r.points)


def around(mob, pad=0.15, **kw):
    return frame(mob.get_left()[0] - pad, mob.get_right()[0] + pad, mob.get_bottom()[1] - pad, mob.get_top()[1] + pad, **kw)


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


# ---------------------------------------------------------------- a plot

class Plot:
    """Data to screen; everything here takes data coordinates and returns a Shown or a Drawn."""

    def __init__(self, box, xr, yr):
        self.x0, self.x1, self.y0, self.y1 = box
        self.xr, self.yr = xr, yr
        self.sx = (self.x1 - self.x0) / (xr[1] - xr[0])
        self.sy = (self.y1 - self.y0) / (yr[1] - yr[0])
        self.shift = ValueTracker(0.0)                                       # the whole plot glides sideways by this

    def X(self, x):
        return self.x0 + self.shift.get_value() + (np.asarray(x, float) - self.xr[0]) * self.sx

    def Y(self, y):
        return self.y0 + (np.asarray(y, float) - self.yr[0]) * self.sy

    def at(self, x, y):
        return np.stack([self.X(x), self.Y(y)], -1)

    def path(self, f, a, b, n=140):
        x = np.linspace(a, b, n)
        return self.at(x, f(x))

    # ---------- axes: thin lines with small ticks

    def axes(self, xticks=(), yticks=(), names=("x", None), over=0.35, zero=(0.0, 0.0), top=None):
        """Ticks are numbers, (place, tex) or (place, tex, shift to the side); `zero` is where the axes cross; `over`: how far they
        run beyond the data."""
        ax, ay = float(self.X(zero[0])), float(self.Y(zero[1]))
        x_end, y_end = self.x1 + over, (self.Y(top) if top is not None else self.y1) + 0.10
        m = VMobject(stroke_color=MUTED, stroke_width=2.4, stroke_opacity=0.9)
        m.points = np.vstack([arrow([self.x0 - 0.12, ay], [x_end, ay], 0.14), arrow([ax, self.y0 - 0.12], [ax, y_end], 0.14)])
        group = VGroup(m)
        self.names = {}
        tick = VMobject(stroke_color=MUTED, stroke_width=2.4, stroke_opacity=0.9)
        a, b = [], []
        for t in xticks:
            v, s, dx = (*t, 0.0)[:3] if isinstance(t, tuple) else (t, f"{t:g}".replace(".", "{,}"), 0.0)
            sx = float(self.X(v))
            a.append([sx, ay - 0.07])
            b.append([sx, ay + 0.07])
            if s:
                self.names[("x", v)] = tex(s, 30, MUTED).move_to([sx + dx, ay - 0.36, 0])
        for t in yticks:
            v, s = t if isinstance(t, tuple) else (t, f"{t:g}".replace(".", "{,}"))
            sy = float(self.Y(v))
            a.append([ax - 0.07, sy])
            b.append([ax + 0.07, sy])
            if s:
                n = tex(s, 30, MUTED)
                self.names[("y", v)] = n.move_to([ax - 0.20 - n.width / 2, sy, 0])
        if a:
            tick.points = strokes(a, b)
            group.add(tick)
        for i, name in enumerate(names):
            if name is None:
                continue
            n = name if not isinstance(name, str) else tex(name, 34, MUTED)
            n.next_to([x_end, ay, 0], RIGHT, buff=0.14) if i == 0 else n.next_to([ax, y_end, 0], RIGHT, buff=0.18)
            group.add(n)
        group.add(*self.names.values())
        cx, cy = group.get_center()[:2]
        return Shown(group, place=lambda: (cx + self.shift.get_value(), cy))

    # ---------- drawn things

    def graph(self, f, a, b, color=BLUE, width=5.0, glow=0.35, n=140, **knobs):
        """The graph of f(x, v) on [a, b]; the knob u draws it from the left, `lit` adds light."""
        x = np.linspace(a, b, n)

        def draw(s, v):
            p = self.at(x, f(x, v))
            if v.u < 0.999:
                k = v.u * (n - 1)
                i = int(k)
                p = np.vstack([p[:i + 1], p[i] + (k - i) * (p[min(i + 1, n - 1)] - p[i])]) if k > 0.01 else p[:0]
            s["line"].put(corners(p) if len(p) > 1 else NOTHING, color, width, v.a, glow=glow + v.lit)
        return Drawn(draw, glows=("line",), u=1.0, lit=0.0, **knobs)

    def seg(self, ends, color=ORANGE, width=4.5, glow=0.35, dashed=False, **knobs):
        """A segment between the two data points ends(v); the knob u draws it from its first end."""
        def draw(s, v):
            (xa, ya), (xb, yb) = ends(v)
            a, b = self.at(xa, ya), self.at(xb, yb)
            b = a + (b - a) * min(1.0, v.u)
            if dashed:
                s["dash"].put(dashes(a, b), stroke=(color, width, v.a))
            else:
                s["line"].put(strokes([a], [b]) if v.u > 0.002 else NOTHING, color, width, v.a, glow=glow + v.lit)
        return Drawn(draw, shapes=("dash",) if dashed else (), glows=() if dashed else ("line",), u=1.0, lit=0.0, **knobs)

    def spot(self, place, color=INK, r=0.095, glow=1.0, **knobs):
        """The glowing dot at place(v); the knob `big` makes it swell."""
        def draw(s, v):
            x, y = self.at(*place(v))
            s["dot"].put(x, y, r * (1 + 0.5 * v.big), color, v.a, glow=glow * (1 + 0.9 * v.big))
        return Drawn(draw, dots=("dot",), big=0.0, **knobs)

    def bead(self, place, color=BLUE, r=0.075, hollow=False, **knobs):
        """A plain small dot, or a hollow ring."""
        def draw(s, v):
            xs, ys = place(v)
            p = self.at(np.atleast_1d(xs), np.atleast_1d(ys))
            pts = discs(p[:, 0], p[:, 1], r)
            if hollow:
                s["dot"].put(pts, fill=(BG, v.a), stroke=(color, 3.4, v.a))
            else:
                s["dot"].put(pts, fill=(color, v.a))
        return Drawn(draw, shapes=("dot",), **knobs)


def tangent_ends(x, y, slope, half, plot):
    """Data ends of a tangent segment with a fixed half length on the screen."""
    d = np.array([plot.sx, slope * plot.sy])
    q = half / np.linalg.norm(d)
    return (x - q, y - q * slope), (x + q, y + q * slope)


# ---------------------------------------------------------------- the curves: point(s) in data coordinates for a parameter t

def diagonal(t):
    t = np.asarray(t, float)
    return np.stack([t, t], -1)


def arc(t):
    """The quarter circle from (0, 1) to (1, 0); t is the angle from the y axis, 0 to pi/2."""
    t = np.asarray(t, float)
    return np.stack([np.sin(t), np.cos(t)], -1)


def power(t):
    """The graph of x sqrt(x)."""
    t = np.asarray(t, float)
    return np.stack([t, t**1.5], -1)


ENDS = {diagonal: (0.0, 1.0), arc: (0.0, np.pi / 2), power: (0.0, 4 / 3)}


def mix(a, b, u):
    return a + (b - a) * u


def part_of(p, u):
    """The beginning of the polyline p, the share u of its length."""
    if u >= 0.9995:
        return p
    size = np.linalg.norm(np.diff(p, axis=0), axis=1)
    s = np.concatenate([[0], np.cumsum(size)])
    at = u * s[-1]
    i = int(np.clip(np.searchsorted(s, at) - 1, 0, len(size) - 1))
    q = p[i] + (p[i + 1] - p[i]) * (at - s[i]) / size[i]
    return np.vstack([p[:i + 1], q])


# ---------------------------------------------------------------- the staircase and the broken line

class Stairs(Drawn):
    """The staircase with 2**level steps over a curve, each step first to the right, then up or down.

    h, v (0 to 1): the outer half of every horizontal leg glides to the height of the new corner, the outer half of every vertical leg
    to its side; both keep their length. At 1 the way is the staircase with twice as many steps: finer() then only changes the names.
    ph, pv: all horizontal legs glide to the height to[1], all vertical ones to the side to[0] (they fill 1 there).
    cut: so many steps from the left are gone (the chord takes their place). u: the share that is drawn."""

    def __init__(self, plot, curve, level=0, to=(0.0, 0.0), width=5.0, color=RED, glow=0.45):
        self.plot, self.curve, self.level, self.to = plot, curve, level, to
        self.width_, self.color_, self.glow_ = width, color, glow
        super().__init__(self.picture, glows=("fade", "line"), h=0.0, v=0.0, ph=0.0, pv=0.0, cut=0.0, u=1.0, lit=0.0)

    @property
    def n(self):
        return 2**self.level

    def on_curve(self, level=None):
        a, b = ENDS[self.curve]
        return self.curve(np.linspace(a, b, 2**(self.level if level is None else level) + 1))

    def outer(self):
        p = self.on_curve()
        return np.stack([p[1:, 0], p[:-1, 1]], 1)

    def vertices(self):
        p, c = self.on_curve(), self.outer()
        out = np.empty((2 * len(c) + 1, 2))
        out[::2], out[1::2] = p, c
        return out

    def finer(self):
        self.level += 1
        for t in (self.k.h, self.k.v):
            t.set_value(0.0)
        self.follow()

    def set_level(self, level):
        self.level = level
        for t in (self.k.h, self.k.v, self.k.ph, self.k.pv, self.k.cut):
            t.set_value(0.0)
        self.follow()

    def picture(self, s, v):
        at, w, g = self.plot.at, self.width_, self.glow_ + v.lit
        s["fade"].clear()
        if max(v.h, v.v) > 1e-6:
            p, m = self.on_curve(), self.on_curve(self.level + 1)[1::2]
            a, b = p[:-1], p[1:]
            y, x = mix(a[:, 1], m[:, 1], v.h), mix(b[:, 0], m[:, 0], v.v)
            put = [(a[:, 0], a[:, 1], m[:, 0], a[:, 1]), (m[:, 0], y, b[:, 0], y), (x, a[:, 1], x, m[:, 1]), (b[:, 0], m[:, 1], b[:, 0], b[:, 1])]
            pts = np.vstack([strokes(at(q[0], q[1]), at(q[2], q[3])) for q in put])
        elif max(v.ph, v.pv) > 1e-6:
            p = self.on_curve()
            a, b = p[:-1], p[1:]
            y, x = mix(a[:, 1], self.to[1], v.ph), mix(b[:, 0], self.to[0], v.pv)
            pts = np.vstack([strokes(at(a[:, 0], y), at(b[:, 0], y)), strokes(at(x, a[:, 1]), at(x, b[:, 1]))])
        else:
            p = self.vertices()
            if v.cut > 1e-6:
                i = min(int(v.cut), self.n)
                q = v.cut - i
                if i < self.n and q > 1e-3:
                    s["fade"].put(corners(at(*p[2 * i:2 * i + 3].T)), self.color_, w, v.a * (1 - q), glow=g)
                    i += 1
                p = p[2 * i:]
            pts = corners(part_of(at(*p.T), v.u)) if len(p) > 1 and v.u > 1e-3 else NOTHING
        s["line"].put(pts, self.color_, w, v.a, glow=g)


class Broken(Drawn):
    """An inscribed broken line: its vertices lie on the curve at the parameters ts. The knob u pulls the middle of every chord onto
    the curve; at 1 it is the line with the new vertices, more() takes them over. `size` is its length in the data's unit now.
    upto: only the chords up to this number are drawn (4.5: four and a half)."""

    def __init__(self, plot, curve, ts, width=5.0, color=BLUE, glow=0.5, dot=0.075):
        self.plot, self.curve, self.ts = plot, curve, np.asarray(ts, float)
        self.width_, self.color_, self.glow_, self.dot_ = width, color, glow, dot
        super().__init__(self.picture, glows=("line",), shapes=("dots",), u=0.0, upto=1e9, lit=0.0)

    def data(self, u=None):
        u = self.k.u.get_value() if u is None else u
        p = self.curve(self.ts)
        if u < 1e-6:
            return p
        new = mix((p[:-1] + p[1:]) / 2, self.curve((self.ts[:-1] + self.ts[1:]) / 2), u)
        out = np.empty((2 * len(p) - 1, 2))
        out[::2], out[1::2] = p, new
        return out

    @property
    def size(self):
        return float(np.linalg.norm(np.diff(self.data(), axis=0), axis=1).sum())

    def more(self):
        t = np.empty(2 * len(self.ts) - 1)
        t[::2], t[1::2] = self.ts, (self.ts[:-1] + self.ts[1:]) / 2
        self.set_ts(t)

    def set_ts(self, ts):
        self.ts = np.asarray(ts, float)
        self.k.u.set_value(0.0)
        self.follow()

    def picture(self, s, v):
        p = self.data(v.u)
        q = self.plot.at(*p.T)
        if v.upto < len(q) - 1:
            i = int(v.upto)
            q = np.vstack([q[:i + 1], q[i] + (v.upto - i) * (q[i + 1] - q[i])]) if v.upto > 1e-3 else q[:1]
        s["line"].put(corners(q) if len(q) > 1 else NOTHING, self.color_, self.width_, v.a, glow=self.glow_ + v.lit)
        small = self.dot_ * min(1.0, 3.0 / np.sqrt(len(p)))
        s["dots"].put(discs(q[:, 0], q[:, 1], small), fill=(self.color_, v.a))


class Roaming(Broken):
    """An inscribed broken line whose vertices slide along the curve from one division to the next: `way` runs from 0 to the last row
    of `table` (one row of parameters per division). sizes(w) gives its lengths up to that point, for the trace on the ruler."""

    def __init__(self, plot, curve, table, **kw):
        self.table, self.way = np.asarray(table, float), ValueTracker(0.0)
        super().__init__(plot, curve, self.table[0], **kw)

    def row(self, w):
        i = int(np.clip(w, 0, len(self.table) - 1.000001))
        return mix(self.table[i], self.table[i + 1], smooth(min(1.0, w - i)))

    def data(self, u=None):
        return self.curve(self.row(self.way.get_value()))

    def sizes(self, w, step=0.04):
        return np.array([np.linalg.norm(np.diff(self.curve(self.row(q)), axis=0), axis=1).sum() for q in np.arange(0.0, w + 1e-9, step)])


# ---------------------------------------------------------------- the ruler of lengths

class Ruler:
    """A vertical number line for lengths, from a to b, at x; marks are small arrow heads, on its left or its right side."""

    def __init__(self, x, y0, y1, a, b):
        self.x, self.y0, self.y1, self.a, self.b = x, y0, y1, a, b
        m = VMobject(stroke_color=MUTED, stroke_width=2.4, stroke_opacity=0.9)
        m.points = strokes([[x, y0 - 0.22], [x - 0.11, y0], [x - 0.11, y1]], [[x, y1 + 0.22], [x + 0.11, y0], [x + 0.11, y1]])
        self.line = Shown(m, tex(f"{a:g}", 30, MUTED).move_to([x - 0.36, y0, 0]), tex(f"{b:g}", 30, MUTED).move_to([x - 0.36, y1, 0]))

    def y(self, size):
        return self.y0 + (self.y1 - self.y0) * (size - self.a) / (self.b - self.a)

    def mark(self, size, color, side=1, glow=0.5):
        """side 1: it stands on the right and points to the left. `size` is a number or a function without arguments."""
        value = size if callable(size) else lambda: size

        def draw(s, v):
            y, x = self.y(value()), self.x
            tip = np.array([x + side * 0.05, y])
            s["line"].put(strokes([[x - 0.13, y]], [[x + 0.13, y]]), color, 4.0, v.a, glow=glow + v.lit)
            s["head"].put(corners([tip, tip + [side * 0.30, 0.15], tip + [side * 0.30, -0.15], tip]), fill=(color, v.a))
        return Drawn(draw, shapes=("head",), glows=("line",), lit=0.0)

    def name(self, mob, size, side=1, gap=0.46):
        """Words or a formula beside a mark."""
        x = self.x + side * gap
        return Shown(mob.move_to([x, self.y(size), 0], aligned_edge=LEFT if side > 0 else RIGHT))


def number(value, x, y, size, color=INK, form="{:.3f}"):
    """A live number, left edge x, baseline y; the digits come from Digits, so a change in every frame costs nothing."""
    def draw(s, v):
        text = form.format(value()).replace(".", ",")
        s["num"].put(Digits.text(text, x, y, size)[0], fill=(color, v.a))
    return Drawn(draw, shapes=("num",))


# ---------------------------------------------------------------- the lens

LENS = np.array([0.74, 0.70])                              # its middle on the screen
LENS_R = 1.56


def clip(a, b, middle=LENS, r=LENS_R - 0.03):
    """The part of the segment a-b inside the circle, or None."""
    a, b, m = np.asarray(a, float), np.asarray(b, float), np.asarray(middle, float)
    d, f = b - a, a - m
    qa, qb, qc = d @ d, 2 * f @ d, f @ f - r * r
    disc = qb * qb - 4 * qa * qc
    if disc <= 0:
        return None
    t0, t1 = (-qb - np.sqrt(disc)) / (2 * qa), (-qb + np.sqrt(disc)) / (2 * qa)
    t0, t1 = max(t0, 0.0), min(t1, 1.0)
    return (a + t0 * d, a + t1 * d) if t1 > t0 else None


def clipped(p):
    """A polyline cut off at the rim of the lens, as separate segments."""
    out = [clip(a, b) for a, b in zip(p[:-1], p[1:])]
    out = [s for s in out if s is not None]
    return strokes([s[0] for s in out], [s[1] for s in out]) if out else NOTHING


def lens(spot, radius):
    """The rim of the lens, the small ring where it looks and the two lines between them; spot() and radius() give the ring."""
    def draw(s, v):
        p, r = np.asarray(spot(), float), radius()
        d = LENS - p
        size = np.linalg.norm(d)
        d = d / size
        side = np.array([-d[1], d[0]])
        tilt = (LENS_R - r) / size                                           # outer tangents of the two circles
        a = [p + r * (-tilt * d + q * np.sqrt(1 - tilt**2) * side) for q in (1, -1)]
        b = [LENS + LENS_R * (-tilt * d + q * np.sqrt(1 - tilt**2) * side) for q in (1, -1)]
        s["ties"].put(strokes(a, b), stroke=(MUTED, 2.0, 0.55 * v.a))
        s["glass"].put(discs(*LENS, LENS_R), fill=(BG, v.a), stroke=(INK, 3.2, v.a))
        s["ring"].put(discs(*p, r), stroke=(INK, 2.6, v.a))
    return Drawn(draw, shapes=("ties", "glass", "ring"))


def still(points, fill=None, stroke=None):
    """A shape that never changes; fill (colour, opacity), stroke (colour, width, opacity)."""
    m = VMobject(stroke_width=0, fill_opacity=0)
    m.points = points
    if fill:
        m.set_fill(fill[0], opacity=fill[1])
    if stroke:
        m.set_stroke(stroke[0], width=stroke[1], opacity=(*stroke, 1.0)[2])
    return m


def lit_line(points, color, width=5.0, glow=0.45):
    """A still line with the soft light of the moving ones."""
    g = Glow()
    g.put(points, color, width, 1.0, glow=glow)
    return g


# ---------------------------------------------------------------- the scene base

class LengthBase(NarratedScene, HouseScene):
    """Timing by the narration, and one play from dictionaries {tracker: value}."""

    def setup(self):
        super().setup()
        self.temporary = []

    def new(self, *mobs):
        return Shown(*mobs)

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

    def pulse(self, knob, t=0.7, high=1.0, *more):
        """A knob goes up and comes back."""
        self.go({knob: high}, *more, t=t / 2, rate=ease_in_out_sine)
        self.go({knob: 0.0}, t=t / 2, rate=ease_in_out_sine)

    def shown(self):
        return [m for m in self.mobjects if isinstance(m, (Shown, Drawn)) and m.op.get_value() > 0]

    def clear_all(self, t=0.6, keep=()):
        """Everything on the screen fades out, and the layers of the old picture go."""
        what = {m.op: 0.0 for m in self.shown() if m not in keep}
        if what:
            self.go(what, t=t)
        for m in [m for m in self.mobjects if getattr(m, "stays", False) and m not in keep]:
            m.stays = False
            self.remove(m)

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
        due, now = self.due(phrase, lead), self.renderer.time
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

    def finish_beat(self, hold=0.0):
        over = self.renderer.time - self._beat_end
        if over > 0.4:
            logger.warning(f"LATE: {self._key} runs {over:.1f} s over its clip")
        super().finish_beat()
        if hold:
            self.wait(hold)

    # ---------- the pause: the same place and the same look in every stop

    def think(self, text, seconds):
        """The pause sign with its words; beside it a ring fills in `seconds`. Size, look and place are those of `task_ask` in
        scenes/skew_lines_narrated.py, the same in all five math analysis videos: keep this spot free on every question card."""
        x, y = 2.45, -2.10
        stop = VGroup(pause_icon(INK), label(text, 26)).arrange(RIGHT, buff=0.25)
        fit(stop, 3.7)
        left_at(stop, x, y)
        sign = self.new(stop)
        cx = x + 3.7 + 0.45

        def draw(s, v):
            t = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi * v.u, max(2, int(120 * v.u) + 2))
            s["ring"].put(corners(np.stack([cx + 0.28 * np.cos(t), y + 0.28 * np.sin(t)], 1)) if v.u > 0.002 else NOTHING, stroke=(INK, 7, v.a))
        ring = Drawn(draw, shapes=("ring",), u=0.0)
        self.go(on(sign), t=0.5)
        self.finish_beat()
        ring.op.set_value(1.0)
        self.add(ring)
        self.go({ring.k.u: 1.0}, t=seconds, rate=linear)
        self.go(off(sign, ring), t=0.3)


__all__ = [n for n in dir() if not n.startswith("__")]
