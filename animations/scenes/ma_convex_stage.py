"""Drawing layer of the video about beads on a wire (scenes/ma_convex_narrated.py). No Armenian text here.

    pl = Plot((x0, x1, y0, y1), (-2, 4), (-2, 17))     a plot: data -> screen, and things drawn in data coordinates
    load = Load(pl, f, places, weights)                beads on the graph; load.centre follows their weights and places
    scene.go({load.w[1]: 16}, t=8)                     one play from a dictionary {tracker: value}

Everything that moves is drawn by a function of trackers ("knobs") into fixed shapes that get new points every frame; nothing is
swapped while an animation runs (_learnings/2026-12-22-2001). Shapes, glow, `go`, Plot and the timing are those of ma_lagrange_stage.py
(the same series); new here: Load, Rulers, emblem.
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
        gap = 0.0 if len(group) == 0 else 0.0058 * size if (s[0] == " " or pieces[i - 1][-1:] == " ") else 0.0012 * size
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
    """The outlines of the digits, the comma, the minus and the percent sign, taken once from LaTeX: a number that changes every frame costs nothing."""
    CHARS = {**{c: c for c in "0123456789,-"}, "%": r"\%"}
    _made = {}

    @classmethod
    def of(cls, size):
        if size not in cls._made:
            row = MathTex(*cls.CHARS.values(), font_size=size)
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
            cell = wide if c.isdigit() else w * (1.12 if c == "%" else 1.5)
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

    def guide(self, ends, color=MUTED, width=2.6, opacity=0.8, **knobs):
        """A dashed thin line between the two data points ends(v)."""
        def draw(s, v):
            a, b = ends(v)
            s["dash"].put(dashes(self.at(*a), self.at(*b), 0.08, 0.08), stroke=(color, width, opacity * v.a))
        return Drawn(draw, shapes=("dash",), **knobs)

    def ray(self, line, color=INK, width=3.4, glow=0.0, box=None, **knobs):
        """The straight line y = kx + b, line(v) = (k, b), cut at the edges of the plot (or of `box`: x range, y range)."""
        xr, yr = box or (self.xr, self.yr)

        def draw(s, v):
            ends = clip_line(*line(v), xr, yr)
            if ends is None:
                s["line"].clear()
                return
            a, b = self.at(*ends[0]), self.at(*ends[1])
            s["line"].put(strokes([a], [a + (b - a) * v.u]) if v.u > 0.002 else NOTHING, color, width + 2.4 * v.thick, v.a, glow=glow + v.lit)
        return Drawn(draw, glows=("line",), u=1.0, lit=0.0, thick=0.0, **knobs)

    def arrows(self, pairs, color=INK, width=3.0, head=0.13, **knobs):
        """Arrows between data points: pairs(v) gives [(from, to), ...]; the knob u lets them grow."""
        def draw(s, v):
            out = []
            for a, b in pairs(v):
                a, b = self.at(*a), self.at(*b)
                if np.linalg.norm(b - a) * v.u > 0.03:
                    out.append(arrow(a, a + (b - a) * v.u, head))
            s["a"].put(np.vstack(out) if out else NOTHING, stroke=(color, width, v.a))
        return Drawn(draw, shapes=("a",), u=1.0, **knobs)


def tangent_ends(x, y, slope, half, plot):
    """Data ends of a tangent segment with a fixed half length on the screen."""
    d = np.array([plot.sx, slope * plot.sy])
    q = half / np.linalg.norm(d)
    return (x - q, y - q * slope), (x + q, y + q * slope)


# ---------------------------------------------------------------- beads and their centre

def bead_r(w):
    """Radius of a bead: it grows with the weight, far slower than the weight; the number beside it is the exact value."""
    return 0.155 * np.maximum(np.asarray(w, float), 1e-6) ** 0.20


def clip_line(k, b, xr, yr):
    """The part of y = kx + b inside the box, as two data points, or None."""
    lo, hi = xr
    if abs(k) > 1e-9:
        a, c = sorted(((yr[0] - b) / k, (yr[1] - b) / k))
        lo, hi = max(lo, a), min(hi, c)
    elif not yr[0] <= b <= yr[1]:
        return None
    return ((lo, k * lo + b), (hi, k * hi + b)) if hi - lo > 1e-6 else None


def percents(shares):
    """Whole percent that add up to 100 (largest remainders)."""
    q = np.asarray(shares, float) * 100
    n = np.floor(q + 1e-9).astype(int)
    for i in np.argsort(-(q - n), kind="stable")[:100 - n.sum()]:
        n[i] += 1
    return n


def number(v, digits):
    """A decimal comma; a whole number is written without it."""
    s = f"{v:.{digits}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",")


class Load:
    """Beads with weights on the graph of f, their centre of gravity and everything that hangs on it.

    x[i], w[i] are trackers; with `route` (a function of the tracker `s` that returns all weights) the weights follow it instead.
    The pictures (Drawn): beads, tags (the numbers), centre, foot and side (guides to the two rulers), track, hull."""

    def __init__(self, pl, f, places, weights, tags=None, mode="w", route=None, dot=0.105, digits=1):
        self.pl, self.f, self.route, self.mode, self.digits = pl, f, route, mode, digits
        self.x = [ValueTracker(v) for v in places]
        self.w = [ValueTracker(v) for v in weights]
        self.s = ValueTracker(0.0)
        self.tags_at = tags or [(0.0, 0.42)] * len(places)
        n = len(places)
        self.beads = Drawn(self._beads, shapes=("beads",), pop=0.0)
        self.tags = Drawn(self._tags, shapes=("n",), big=0.0)
        self.centre = pl.spot(lambda v: self.bar(), ORANGE, dot)
        self.foot = pl.guide(lambda v: (self.bar(), (self.bar()[0], pl.yr[0])), ORANGE)
        self.side = pl.guide(lambda v: (self.bar(), (pl.xr[0], self.bar()[1])), ORANGE)
        self.hull = Drawn(self._hull, shapes=("area",))
        self.n = n

    def places(self):
        return np.array([t.get_value() for t in self.x])

    def weights(self):
        return np.asarray(self.route(self.s.get_value()), float) if self.route else np.array([t.get_value() for t in self.w])

    def bar(self, w=None):
        w = self.weights() if w is None else np.asarray(w, float)
        x = self.places()
        return float(w @ x / w.sum()), float(w @ self.f(x) / w.sum())

    def _beads(self, s, v):
        x, w = self.places(), self.weights()
        if self.mode == "%":
            w = 4 * w / w.sum()
        p = self.pl.at(x, self.f(x))
        s["beads"].put(discs(p[:, 0], p[:, 1], bead_r(w) * (1 + 0.35 * v.pop)), fill=(INK, v.a), stroke=(BG, 2.5, v.a))

    def _tags(self, s, v):
        x, w = self.places(), self.weights()
        p = self.pl.at(x, self.f(x))
        texts = [f"{q}%" for q in percents(w / w.sum())] if self.mode == "%" else [number(q, self.digits) for q in w]
        out = []
        for (px, py), (dx, dy), t in zip(p, self.tags_at, texts):
            size = 32 if self.mode == "%" else 36
            size = size * (1 + 0.25 * v.big)
            pts, right = Digits.text(t, 0.0, 0.0, 36)
            pts = pts * (size / 36)
            wide, high = right * size / 36, 0.236 * size / 36
            ax = px + dx + (0 if dx > 0.05 else -wide if dx < -0.05 else -wide / 2)
            out.append(pts + np.array([ax, py + dy - high / 2, 0]))
        s["n"].put(np.vstack(out), fill=(INK, v.a))

    def _hull(self, s, v):
        x = self.places()
        p = self.pl.at(x, self.f(x))
        s["area"].put(corners(np.vstack([p, p[:1]])), fill=(ORANGE, 0.13 * v.a), stroke=(ORANGE, 2.2, 0.55 * v.a))

    def tail(self, long=0.16, n=70, width=4.0):
        """The way of the centre along the route during the last `long` of s, brighter towards the dot."""
        def draw(s, v):
            now = self.s.get_value()
            q = np.linspace(max(0.0, now - long), now, n)
            if now < 1e-4:
                for i in range(6):
                    s[f"t{i}"].clear()
                return
            p = self.pl.at(*np.array([self.bar(self.route(t)) for t in q]).T)
            step = (n - 1) // 6
            for i in range(6):
                s[f"t{i}"].put(corners(p[i * step:(i + 1) * step + (1 if i < 5 else n)]), stroke=(ORANGE, width, v.a * (0.10 + 0.14 * i)))
        return Drawn(draw, shapes=tuple(f"t{i}" for i in range(6)))


class Rulers:
    """Two scales outside the picture: places below, heights on the left. The numbers in `loose`, such as ("y", 0), are pictures
    of their own (loose[("y", 0)]), because they come and go."""

    def __init__(self, pl, xticks, yticks, xname=None, yname=None, size=30, loose=()):
        self.pl, self.names = pl, {}
        x0, y0 = float(pl.X(pl.xr[0])) - 0.10, float(pl.Y(pl.yr[0]))
        line = VMobject(stroke_color=MUTED, stroke_width=2.4, stroke_opacity=0.9)
        line.points = np.vstack([arrow([x0, y0], [pl.x1 + 0.25, y0], 0.14), arrow([x0, y0], [x0, pl.y1 + 0.22], 0.14)])
        a, b, own = [], [], {}
        for t in xticks:
            v, s = t if isinstance(t, tuple) else (t, f"{t:g}")
            q = float(pl.X(v))
            if ("x", v) in loose:
                own[("x", v)] = strokes([[q, y0 - 0.07]], [[q, y0 + 0.07]])
            else:
                a.append([q, y0 - 0.07])
                b.append([q, y0 + 0.07])
            if s:
                self.names[("x", v)] = tex(s, size, MUTED).move_to([q, y0 - 0.33, 0])
        for t in yticks:
            v, s = t if isinstance(t, tuple) else (t, f"{t:g}")
            q = float(pl.Y(v))
            a.append([x0 - 0.07, q])
            b.append([x0 + 0.07, q])
            if s:
                m = tex(s, size, MUTED)
                self.names[("y", v)] = m.move_to([x0 - 0.18 - m.width / 2, q, 0])
        ticks = VMobject(stroke_color=MUTED, stroke_width=2.4, stroke_opacity=0.9)
        ticks.points = strokes(a, b) if a else NOTHING
        self.loose = {}
        for k, m in self.names.items():
            if k in loose:
                t = VMobject(stroke_color=MUTED, stroke_width=2.4, stroke_opacity=0.9)
                t.points = own.get(k, NOTHING)
                self.loose[k] = Shown(m, *([t] if k in own else []))
        group = VGroup(line, *([ticks] if a else []), *[m for k, m in self.names.items() if k not in loose])
        if xname is not None:
            group.add(xname.next_to([pl.x1 + 0.25, y0, 0], RIGHT, buff=0.12))
        if yname is not None:
            group.add(yname.next_to([x0, pl.y1 + 0.22, 0], RIGHT, buff=0.16))
        self.x0, self.y0 = x0, y0
        self.mob = Shown(group)


def _emblem(up, x, y, w, h, line=False):
    """Points of the small graph, or of its tangent in the middle (which is nowhere above it)."""
    t = np.linspace(-0.72, 0.80, 2) if line else np.linspace(-1, 1, 41)
    g = 0.9 * ((0 if line else t**2) + 0.28 * t) - 0.10
    top = 0.9 * 1.28 - 0.10
    return np.stack([x + t * w / 2, y + (1.0 if up else -1.0) * (g - top / 2) * h / 1.2], 1)


def emblem_line(x, y, w=1.05, h=0.80):
    """The line under the graph of the convex emblem, and the centre above it."""
    m = VMobject(stroke_color=INK, stroke_width=3.2)
    m.points = corners(_emblem(True, x, y, w, h, line=True))
    p = _emblem(True, x, y, w, h)
    dot = VMobject(stroke_width=0, fill_color=ORANGE, fill_opacity=1)
    dot.points = discs(*((p[3] + p[37]) / 2), 0.065)
    return VGroup(m, dot)


def emblem(up, x, y, w=1.05, h=0.80):
    """The sign of a convex (up) or concave function: a small graph with its chord."""
    pts = _emblem(up, x, y, w, h)
    graph = VMobject(stroke_color=BLUE, stroke_width=4.5, cap_style=CapStyleType.ROUND)
    graph.points = corners(pts)
    i, j = 3, 37
    chord = VMobject(stroke_color=ORANGE, stroke_width=3.2)
    chord.points = strokes([pts[i]], [pts[j]])
    dots = VMobject(stroke_width=0, fill_color=INK, fill_opacity=1)
    dots.points = discs(pts[[i, j], 0], pts[[i, j], 1], 0.055)
    return VGroup(graph, chord, dots)


def plate(digit, x, y, r=0.21, color=INK):
    c = VMobject(stroke_color=color, stroke_width=2.8, fill_color=BG, fill_opacity=1)
    c.points = discs(x, y, r)
    return VGroup(c, tex(str(digit), 30, color).move_to([x, y, 0]))


# ---------------------------------------------------------------- the scene base

class ConvexBase(NarratedScene, HouseScene):
    """Timing by the narration, and one play from dictionaries {tracker: value}."""

    def setup(self):
        super().setup()
        self.temporary = []

    def new(self, *mobs):
        return Shown(*mobs)

    def below(self, *mobs):
        """Like new(), but it comes in under everything else."""
        m = Shown(*mobs)
        m.low = True
        return m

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
                    if getattr(owner, "low", False):
                        self.mobjects.insert(0, owner)                 # guides lie under the graph, the chord and the dots
                    else:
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
