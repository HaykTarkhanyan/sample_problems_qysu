"""Drawing layer of the video about Weierstrass's theorems (scenes/ma_extremes_narrated.py). No Armenian text here.

    pl = Plot((x0, x1, y0, y1), (0, 3), (0, 280))      a plot: data -> screen, and things drawn in data coordinates
    line = pl.seg(lambda v: ((0, v.h), (3, 240 + v.h)), h=0.0)
    scene.go({line.op: 1, line.k.h: 34.6}, t=8)        one play from a dictionary {tracker: value}

Everything that moves is drawn by a function of trackers ("knobs") into fixed shapes that get new points every frame; nothing is
swapped while an animation runs (_learnings/2026-12-22-2001). The shapes, the glow, `go` and the pause are those of
scenes/ma_lagrange_stage.py; new here: Chip (a condition: unlit, lit, broken), Mark (a box to tick), Carton (the sheet that is cut and
folded) and Line (the graph of x with a lens on its missing end).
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


# ---------------------------------------------------------------- marks: a box to tick, a condition

TICK = np.array([[-0.14, 0.01], [-0.04, -0.11], [0.16, 0.15]])
CROSS = ([[-0.12, -0.12], [-0.12, 0.12]], [[0.12, 0.12], [0.12, -0.12]])


def rounded(x0, x1, y0, y1, r=0.12):
    return RoundedRectangle(corner_radius=r, width=x1 - x0, height=y1 - y0).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0]).points


def state(name):
    """The knobs of a Mark or a Chip: "off" (empty), "ok" (check) or "bad" (RED cross)."""
    return {"ok": float(name == "ok"), "bad": float(name == "bad")}


class Mark(Drawn):
    """An empty box; the knobs ok and bad put a check or a RED cross into it."""

    def __init__(self, x, y, size=1.0):
        def draw(s, v):
            q = 0.21 * size
            s["box"].put(rounded(x - q, x + q, y - q, y + q, 0.05), stroke=(INK, 2.6, 0.9 * v.a))
            s["tick"].put(corners(np.array([x, y]) + size * TICK), stroke=(INK, 6 * size, v.a * v.ok))
            s["cross"].put(strokes([x, y] + size * np.array(CROSS[0]), [x, y] + size * np.array(CROSS[1])), stroke=(RED, 6.5 * size, v.a * v.bad))
        super().__init__(draw, shapes=("box", "tick", "cross"), ok=0.0, bad=0.0)

    def to(self, name):
        return {getattr(self.k, k): v for k, v in state(name).items()}


class Chip:
    """One condition: a frame with a mark and its words. Unlit (a hollow mark, pale), lit (a check) or broken (RED cross and frame)."""
    H, PALE = 0.50, 0.62

    def __init__(self, text, x0, y):
        """`text` stands already; it is moved so that the chip begins at x0."""
        text.move_to([x0 + 0.62 + text.width / 2, y, 0])
        self.x0, self.x1, self.y = x0, x0 + 0.62 + text.width + 0.24, y
        self.words = Shown(text)
        m = np.array([x0 + 0.33, y])

        def draw(s, v):
            q = 0.05 * v.beat
            path = rounded(self.x0 - q, self.x1 + q, y - self.H / 2 - q, y + self.H / 2 + q, 0.14)
            s["pale"].put(path, stroke=(MUTED, 2.2, 0.8 * v.a * (1 - v.ok) * (1 - v.bad)))
            s["lit"].put(path, INK, 2.6, v.a * v.ok, glow=0.35 + 1.1 * v.beat)
            s["broken"].put(path, RED, 2.8, v.a * v.bad, glow=0.5 + 1.0 * v.beat)
            s["ring"].put(discs(*m, 0.11), stroke=(MUTED, 2.6, 0.9 * v.a * (1 - v.ok) * (1 - v.bad)))
            s["tick"].put(corners(m + 0.92 * TICK), stroke=(INK, 5.5, v.a * v.ok))
            s["cross"].put(strokes(m + 0.92 * np.array(CROSS[0]), m + 0.92 * np.array(CROSS[1])), stroke=(RED, 6, v.a * v.bad))
        self.box = Drawn(draw, shapes=("pale", "ring", "tick", "cross"), glows=("lit", "broken"), ok=0.0, bad=0.0, beat=0.0)
        self.pair = (self.words, self.box)

    def to(self, name):
        """Targets for a state; "off" leaves the words pale; None takes the whole chip away."""
        if name is None:
            return {self.words.op: 0.0, self.box.op: 0.0}
        return {self.words.op: self.PALE if name == "off" else 1.0, self.box.op: 1.0,
                **{getattr(self.box.k, k): v for k, v in state(name).items()}}


# ---------------------------------------------------------------- the sheet of paper that becomes a box

class Carton(Drawn):
    """A square sheet with the side 12, its corners cut out (side s), the flaps folded up. Knobs: s; lines (the cuts are drawn), cut (the
    corners leave), tilt (seen from above -> from the side), fold (the flaps stand)."""

    def __init__(self, at, unit, **start):
        self.at_, self.unit = np.asarray(at, float), unit

        def draw(s, v):
            f = lambda *q: self.point(v, *q)  # noqa: E731
            a, b, turn = v.s, 12 - v.s, np.pi / 2 * v.fold
            out, up = v.s * np.cos(turn), v.s * np.sin(turn)
            flaps = {"back": [f(a, b), f(b, b), f(b, b + out, up), f(a, b + out, up)], "left": [f(a, a), f(a, b), f(a - out, b, up), f(a - out, a, up)],
                     "right": [f(b, a), f(b, b), f(b + out, b, up), f(b + out, a, up)], "front": [f(a, a), f(b, a), f(b, a - out, up), f(a, a - out, up)]}
            line = (INK, 3.0, v.a * v.lines)
            whole = float(v.lines < 0.5)
            s["base"].put(self.closed([f(a, a), f(b, a), f(b, b), f(a, b)]), fill=(MUTED, 0.34 * v.a * (1 - whole)), stroke=line)
            for name, p in flaps.items():
                s[name].put(self.closed(p), fill=(MUTED, (0.34 - 0.10 * v.fold) * v.a * (1 - whole)), stroke=line)
            c, squares = 1.3 * v.cut, []
            for sx, sy in ((0, 0), (1, 0), (1, 1), (0, 1)):
                x0, y0 = (b if sx else 0) + c * (1 if sx else -1), (b if sy else 0) + c * (1 if sy else -1)
                squares.append(self.closed([f(x0, y0), f(x0 + a, y0), f(x0 + a, y0 + a), f(x0, y0 + a)]))
            s["corners"].put(np.vstack(squares), fill=(MUTED, 0.34 * v.a * (1 - v.cut) * (1 - whole)), stroke=(INK, 3.0, v.a * v.lines * (1 - v.cut)))
            s["sheet"].put(self.closed([f(0, 0), f(12, 0), f(12, 12), f(0, 12)]), fill=(MUTED, 0.34 * v.a * whole), stroke=(INK, 3.0, v.a * (1 - v.lines)))
        knobs = {"s": 2.5, "lines": 0.0, "cut": 0.0, "tilt": 0.0, "fold": 0.0, **start}
        super().__init__(draw, shapes=("base", "back", "left", "right", "front", "corners", "sheet"), **knobs)

    @staticmethod
    def closed(p):
        return corners([*p, p[0]])

    def point(self, v, x, y, z=0.0):
        """Data point (cm) -> screen; the picture stays centred while the flaps rise."""
        t = v.tilt
        u = np.array([(x - 6) + 0.42 * t * (y - 6), (1 - 0.58 * t) * (y - 6) + 0.92 * t * (z - 0.5 * v.s * v.fold)])
        return self.at_ + self.unit * u

    def now(self):
        return SimpleNamespace(**{n: q.get_value() for n, q in vars(self.k).items()})

    def edge(self, name):
        """The middle of an edge, for its label: "height" (front left), "front", "side" (right)."""
        v = self.now()
        a, b, h = v.s, 12 - v.s, v.s * v.fold
        return {"height": self.point(v, a, a, h / 2) + [-0.30, 0.0], "front": self.point(v, 6, a) + [0.0, -0.32], "side": self.point(v, b, 6) + [0.42, -0.20]}[name]


# ---------------------------------------------------------------- the graph of x under a lens that hangs on its end (1, 1)

class Line:
    """f(x) = x with (1, 1) fixed on the screen; the knob z enlarges everything 2^z times about that point. As the picture is similar to
    itself, the visible part of the graph always runs from the lower left corner of the window to the end."""

    def __init__(self, end, wide, high):
        self.end, self.wide, self.high = np.asarray(end, float), wide, high
        self.z, self.x = ValueTracker(0.0), ValueTracker(0.5)
        self.corner = self.end - [wide, high]

    def at(self, x, y=None):
        k = 2 ** self.z.get_value()
        return self.end - [(1 - x) * self.wide * k, (1 - (x if y is None else y)) * self.high * k]

    def far(self):
        """0 at the full size, 1 as soon as the origin has left the window."""
        return float(np.clip(self.z.get_value() / 0.45, 0, 1))


# ---------------------------------------------------------------- the scene base

class ExtremesBase(NarratedScene, HouseScene):
    """Timing by the narration, and one play from dictionaries {tracker: value}."""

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
