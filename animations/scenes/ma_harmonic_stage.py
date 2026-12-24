"""Drawing layer of the video about the tower of bricks and the harmonic series (scenes/ma_harmonic_narrated.py). No Armenian text here.

    t = tower(ex, ty, B)                    the tower that is built from below; knobs n, come, join, push (see there)
    scene.go({t.k.push: 1.0}, on(name), t=1)            one play from a dictionary {tracker: value}

The first half (paths, fixed shapes, Shown and Drawn, words, Plot, the timing base) is the layer of scenes/ma_lagrange_stage.py; the
second half is this video's: bricks, discs with numbers, tiles and columns, runners. Everything that moves is drawn by a function of
trackers ("knobs") into fixed shapes that get new points every frame (_learnings/2026-12-22-2001).
"""
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, CapStyleType, Circle, ManimColor, MathTex, RoundedRectangle, Text, ValueTracker, VGroup, VMobject, config, linear,
    logger, smooth, squish_rate_func, there_and_back,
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


def blink(v=1.0, a=0.0, b=1.0):
    """The target v and back again, between the shares a and b of the play."""
    return (v, a, b, there_and_back)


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


# ---------------------------------------------------------------- bricks, columns, numbers on discs

HN = np.concatenate([[0.0], np.cumsum(1 / np.arange(1, 4097))])               # HN[n] = 1 + 1/2 + ... + 1/n
FLAT = 0.26                                                                  # height of a brick in lengths (6,5 cm to 25 cm)
FLOOR = -3.97                                                                # nothing is drawn below


def rects(x0, x1, y0, y1):
    """Closed rectangles in one shape."""
    x0, x1, y0, y1 = np.broadcast_arrays(*(np.atleast_1d(np.asarray(v, float)) for v in (x0, x1, y0, y1)))
    c = np.stack([np.stack(p, -1) for p in ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))], 1)
    return strokes(c[:, :-1].reshape(-1, 2), c[:, 1:].reshape(-1, 2))


def turn(points, centre, angle):
    c, s = np.cos(angle), np.sin(angle)
    d = points[:, :2] - np.asarray(centre, float)
    out = points.copy()
    out[:, 0], out[:, 1] = centre[0] + c * d[:, 0] - s * d[:, 1], centre[1] + s * d[:, 0] + c * d[:, 1]
    return out


def ramp(v, a, b):
    """0 before a, 1 after b, smooth between."""
    t = float(np.clip((v - a) / (b - a), 0, 1))
    return t * t * (3 - 2 * t)


def mix(a, b, u):
    return a + (b - a) * u


def digits_at(text, x, y, size):
    """The digits of `text` centred at x, y."""
    p, right = Digits.text(text, 0.0, 0.0, size)
    return p + np.array([x - right / 2, y - (p[:, 1].max() + p[:, 1].min()) / 2, 0])


def dimension(a, b, y, tick=0.13):
    """A measuring line from a to b at the height y, with end marks and two heads."""
    head = min(0.15, 0.35 * abs(b - a))
    m = [strokes([[a, y - tick], [b, y - tick]], [[a, y + tick], [b, y + tick]])]
    mid = (a + b) / 2
    m += [arrow([mid, y], [a, y], head), arrow([mid, y], [b, y], head)]
    return np.vstack(m)


def measure(a, b, y, color=INK, width=2.8):
    m = VMobject(stroke_color=color, stroke_width=width)
    m.points = dimension(a, b, y)
    return m


def bracket(a, b, y, d=0.13, color=INK, width=2.8):
    """A flat bracket under the interval a..b, open to the top."""
    m = VMobject(stroke_color=color, stroke_width=width)
    m.points = corners([[a, y + d], [a, y], [b, y], [b, y + d]])
    return m


def dashed_line(a, b, color=MUTED, width=2.4, dash=0.10, gap=0.08):
    m = VMobject(stroke_color=color, stroke_width=width)
    m.points = dashes(a, b, dash, gap)
    return m


def pointer(a, b, color=INK, width=4, head=0.2):
    m = VMobject(stroke_color=color, stroke_width=width)
    m.points = arrow(a, b, head)
    return m


def table_points(ex, ty, left=-6.75, bottom=FLOOR + 0.12):
    """The top of a table with its right edge at ex, and its two legs."""
    return np.vstack([rects(left, ex, ty - 0.20, ty), rects([left + 0.35, ex - 2.15], [left + 0.60, ex - 1.90], bottom, ty - 0.20)])


def badge(s, name, x, y, number, a, r=0.215, size=34, ink=1.0):
    """An ORANGE disc that carries a number (dark, strength ink); number None: the plain dot."""
    s[name].put(x, y, r if number is not None else 0.13, ORANGE, a, glow=0.38)
    if number is None:
        s[name + "n"].clear()
    else:
        s[name + "n"].put(digits_at(str(number), x, y, size), fill=(BG, a * ink))


def tower(ex, ty, B):
    """The tower that is built from below. Lengths of bricks are B, the edge of the table is at (ex, ty).

    n: bricks with the newest one; come: the newest one slides in and lifts the others; join: its centre and the common centre of the
    others become one; push: all go right by 1/(2n). At the end of one round (come = join = push = 1) the picture is the start of the
    next (n + 1; 0, 0, 0). c1, c2: strength of the two discs; num: numbers on them; steps: the BLUE shifts; drop: they fall onto the
    measuring line at y = ty - 0.47; lit: light on the top brick; eq: light on all bricks; grow: larger discs; flash: light on the shifts; tip: the only brick falls; dx: everything stands further right."""
    h = FLAT * B
    FAR = 0.87

    def draw(s, v, ex0=ex):
        ex = ex0 + v.dx
        n = int(round(v.n))
        m = n - 1
        lift, slide = ramp(v.come, 0.0, 0.42), ramp(v.come, 0.25, 1.0)
        go = v.push / (2 * n)
        right = np.concatenate([(HN[m] - HN[np.arange(0, m)]) / 2, [-FAR * (1 - slide)]]) + go      # right ends, top first, in brick lengths
        level = np.concatenate([m - np.arange(1, m + 1) + lift, [0.0]])
        X, Y = ex + B * right, ty + h * level
        s["table"].put(table_points(ex, ty, ex - 4.95), fill=(MUTED, 0.30 * v.a), stroke=(MUTED, 2.4, v.a))
        s["edge"].put(dashes([ex, ty - 0.05], [ex, ty + h * max(1.0, m + lift) + 0.30]), stroke=(INK, 2.6, 0.8 * v.a * v.edge))
        if n == 1 and v.tip > 0:
            angle = -1.25 * v.tip**1.6
            down = 3.2 * max(0.0, v.tip - 0.30) ** 2
            gone = v.a * (1 - ramp(v.tip, 0.72, 1.0))
            p = turn(rects(X - B, X, Y, Y + h), (ex, ty), angle) - np.array([-0.5 * down, down, 0])
            c = turn(np.array([[X[0] - B / 2, Y[0] + h / 2, 0]]), (ex, ty), angle)[0] - np.array([-0.5 * down, down, 0])
            s["old"].clear()
            s["new"].put(p, fill=(RED, 0.28 * gone), stroke=(RED, 3.4, gone))
            badge(s, "d2", c[0], c[1], None, gone * v.c2)
            s["d1"].clear()
            s["steps"].clear()
            return
        s["old"].put(rects(X[:m] - B, X[:m], Y[:m], Y[:m] + h) if m else NOTHING, fill=(INK, (0.13 + 0.42 * v.eq) * v.a), stroke=(INK, 3, v.a))
        s["top"].put(rects(X[0] - B, X[0], Y[0], Y[0] + h), fill=(INK, 0.45 * v.a * v.lit))
        fresh = v.a * (ramp(v.come, 0.05, 0.25) if n > 1 else 1.0)
        s["new"].put(rects(X[m] - B, X[m], Y[m], Y[m] + h), fill=(INK, mix(mix(0.26, 0.13, v.push if n > 1 else 1), 0.55, v.eq) * fresh), stroke=(INK, 3, fresh))
        # the shifts: from the end of the brick below (or the edge) to the end of the brick
        low = np.concatenate([right[1:m], [go] if m else [], [0.0]])
        k = np.arange(n) if v.push > 0.002 else np.arange(m)
        if len(k) and v.steps > 0:
            y = ty + h * np.concatenate([level[:m], [0.0]])
            y = mix(y, ty - 0.47, v.drop)
            s["steps"].put(strokes(np.stack([ex + B * low[k], y[k]], 1), np.stack([X[k], y[k]], 1)), BLUE, 10 + 5 * v.flash, v.a * v.steps, glow=0.40 + 1.3 * v.flash, spread=3.0)
        else:
            s["steps"].clear()
        # the centres: x of the others is 0 (the edge), of the new brick -1/2; the common one is at -1/(2n)
        y1, y2 = ty + h * (lift + m / 2), ty + h / 2
        x1, x2 = 0.0, right[m] - go - 0.5
        xc, yc = -1 / (2 * n), (m * y1 + y2) / n
        q = v.join
        X1, Y1 = ex + B * (mix(x1, xc, q) + go), mix(y1, yc, q)
        X2, Y2 = ex + B * (mix(x2, xc, q) + go), mix(y2, yc, q)
        s["link"].put(strokes([[X1, Y1]], [[X2, Y2]]) if m and 0 < min(v.c1, v.c2) else NOTHING, stroke=(ORANGE, 3, 0.8 * v.a * min(v.c1, v.c2) * (1 - q)))
        big = 0.215 * (1 + 0.42 * v.grow)
        if q > 0.80 or m == 0:                                               # one disc more and more: its number comes when the others are gone
            badge(s, "d2", X2, Y2, n if v.num > 0.5 else None, v.a * v.c2, r=big, ink=1.0 if m == 0 else ramp(q, 0.86, 1.0))
            s["d1"].put(X1, Y1, 0.215, ORANGE, v.a * v.c1 if m and q < 0.995 else 0, glow=0)
            s["d1n"].clear()
        else:
            old = 1 - ramp(q, 0.56, 0.74)
            badge(s, "d1", X1, Y1, m, v.a * v.c1, r=big, ink=old)
            badge(s, "d2", X2, Y2, 1, v.a * v.c2, r=big, ink=old)
    t = Drawn(draw, shapes=("table", "edge", "old", "top", "new", "link"), glows=("steps",), dots=("d1", "d2"), n=1.0, come=1.0, join=1.0, push=0.0, c1=0.0, c2=0.0,
              num=1.0, steps=0.0, drop=0.0, lit=0.0, edge=1.0, tip=0.0, dx=0.0, eq=0.0, grow=0.0, flash=0.0)
    for name in ("d1n", "d2n"):
        t.shapes[name] = Shape()
        t.add(t.shapes[name])
    t.shapes["d2"].layout_ok = t.shapes["d1"].layout_ok = True
    return t


def straight(ex, ty, B, count):
    """Bricks that come down one by one with all right ends at the edge; the knob c counts them, dx as in tower()."""
    h = FLAT * B

    def draw(s, v, ex0=ex):
        ex = ex0 + v.dx
        i = np.arange(count)
        u = np.clip(v.c - i, 0, 1)
        k = u > 0.01
        y = ty + h * i + 0.9 * (1 - u) ** 2
        full = k & (u > 0.98)
        s["table"].put(table_points(ex, ty, ex - 4.95), fill=(MUTED, 0.30 * v.a), stroke=(MUTED, 2.4, v.a))
        s["edge"].put(dashes([ex, ty - 0.05], [ex, ty + h * count + 0.30]), stroke=(INK, 2.6, 0.8 * v.a * v.edge))
        s["bricks"].put(rects(ex - B, ex, y[full], y[full] + h) if full.any() else NOTHING, fill=(INK, 0.13 * v.a), stroke=(INK, 3, v.a))
        c = k & ~full
        o = v.a * float(u[c][0]) if c.any() else 0
        s["last"].put(rects(ex - B, ex, y[c], y[c] + h) if c.any() else NOTHING, fill=(INK, 0.13 * o), stroke=(INK, 3, o))
    return Drawn(draw, shapes=("table", "edge", "bricks", "last"), c=0.0, edge=1.0, dx=0.0)


def support(ex, ty, B):
    """The rule: two bricks on a third; the surface where they touch; s moves the two with their centre; rise lifts everything by one brick, under
    lets a new one slide in below; keep: light on the three, which stay as they were."""
    h = FLAT * B

    def draw(s, v):
        low, mid, top = 0.0, 0.10 + v.s, 0.20 + v.s
        s["table"].put(table_points(ex, ty, ex - 4.95), fill=(MUTED, 0.30 * v.a), stroke=(MUTED, 2.4, v.a))
        u = v.a * ramp(v.under, 0.0, 0.25)
        x = ex - 0.87 * B * (1 - ramp(v.under, 0.05, 1.0))
        s["new"].put(rects(x - B, x, ty, ty + h), fill=(INK, 0.30 * u), stroke=(INK, 3, u))
        base = ty
        ty_ = base + h * v.rise
        s["low"].put(rects(ex + B * low - B, ex + B * low, ty_, ty_ + h), fill=(INK, (0.13 + 0.35 * v.keep) * v.a), stroke=(INK, 3, v.a))
        X = ex + B * np.array([mid, top])
        s["two"].put(rects(X - B, X, ty_ + h * np.array([1, 2]), ty_ + h * np.array([2, 3])), fill=(INK, (mix(0.13, 0.30, v.pair) + 0.25 * v.keep) * v.a), stroke=(INK, 3, v.a))
        s["touch"].put(strokes([[ex + B * (mid - 1), ty_ + h]], [[ex + B * low, ty_ + h]]), INK, 8, v.a * v.touch, glow=0.8, spread=3.0)
        cx, cy = ex + B * (0.15 + v.s - 0.5), ty_ + 2 * h
        s["down"].put(dashes([cx, cy], [cx, ty_ + h], 0.09, 0.07), stroke=(ORANGE, 4, v.a * v.c))
        badge(s, "d2", cx, cy, 2, v.a * v.c)
    t = Drawn(draw, shapes=("table", "new", "low", "two", "down"), glows=("touch",), dots=("d2",), s=0.0, pair=0.0, touch=0.0, c=0.0, rise=0.0, under=0.0, keep=0.0)
    t.shapes["d2n"] = Shape()
    t.add(t.shapes["d2n"])
    return t


def falling_pair(ex, ty, B):
    """Two bricks pushed by one half together: they tip over (knob u)."""
    h = FLAT * B

    def draw(s, v):
        s["table"].put(rects(ex - 1.35 * B, ex, ty - 0.14, ty), fill=(MUTED, 0.30 * v.a), stroke=(MUTED, 2, v.a))
        X = ex + B * np.array([0.5, 1.0])
        p = rects(X - B, X, ty + h * np.array([0, 1]), ty + h * np.array([1, 2]))
        s["edge"].put(dashes([ex, ty], [ex, ty + 2 * h + 0.3], 0.07, 0.06), stroke=(MUTED, 2.2, v.a))
        s["pair"].put(turn(p, (ex, ty), -0.42 * v.u), fill=(RED, 0.25 * v.a), stroke=(RED, 3, v.a))
        c = turn(np.array([[ex + 0.25 * B, ty + h, 0]]), (ex, ty), -0.42 * v.u)[0]
        badge(s, "d2", c[0], c[1], 2, v.a, r=0.17, size=28)
    t = Drawn(draw, shapes=("table", "edge", "pair"), dots=("d2",), u=0.0)
    t.shapes["d2n"] = Shape()
    t.add(t.shapes["d2n"])
    return t


def zoom_tower(count, start, end):
    """The tower of `count` bricks. start = (x, y, B): there its top four bricks stand as a tower of four with the edge at (x, y);
    end = (x, y, B): the edge of the table of the whole tower. The knob s goes from the first picture to the second, as one zoom."""
    i = np.arange(1, count + 1)
    right, level = (HN[count] - HN[i - 1]) / 2, count - i
    ref = np.array([right[4], (count - 4) * FLAT])                            # the end of brick 5 is the edge of the first tower
    p0, B0 = np.array(start[:2]), start[2]
    p1, B1 = np.array(end[:2]) + end[2] * ref, end[2]

    def draw(s, v):
        B = B0 * (B1 / B0) ** v.s
        left = mix(-6.75, end[0] - 2.6, v.s)
        p = p0 + (p1 - p0) * (B0 - B) / (B0 - B1)
        ex, ty = p - B * ref
        X, Y0 = ex + B * right, ty + B * FLAT * level
        y0, y1 = np.maximum(Y0, FLOOR), Y0 + B * FLAT
        k = y1 > FLOOR + 0.02
        width = mix(3, 2, v.s)
        s["four"].put(rects(X[:4] - B, X[:4], y0[:4], y1[:4]), fill=(INK, 0.26 * v.a), stroke=(INK, width, v.a))
        r = k & (i > 4)
        s["rest"].put(rects(X[r] - B, X[r], y0[r], y1[r]) if r.any() else NOTHING, fill=(INK, 0.13 * v.a), stroke=(INK, width, v.a))
        if ty > FLOOR + 0.05:
            s["table"].put(rects(left, ex, max(FLOOR, ty - 0.20), ty), fill=(MUTED, 0.30 * v.a), stroke=(MUTED, 2.4, v.a))
        else:
            s["table"].clear()
    return Drawn(draw, shapes=("table", "rest", "four"), s=0.0)


def rising(boxes, color=BLUE, fill=0.42, width=2.4, rest=1.0):
    """Separate rectangles (x0, x1, y0, y1); the knob u says how many have grown from their lower side, `dim` weakens them."""
    b = np.asarray(boxes, float)

    def draw(s, v):
        g = np.clip(v.u - np.arange(len(b)), 0, 1)
        g = g * g * (3 - 2 * g)
        k = g > 0.01
        s["b"].put(rects(b[k, 0], b[k, 1], b[k, 2], b[k, 2] + g[k] * (b[k, 3] - b[k, 2])) if k.any() else NOTHING, fill=(color, fill * v.a), stroke=(color, width, v.a))
    return Drawn(draw, shapes=("b",), u=float(len(b)) * rest)


def runlight(boxes, color=INK, strength=0.55, width=1.7):
    """Light on boxes (x0, x1, y0, y1) that stand still: at the knob w it is brightest (outside 0 .. n - 1: none), the first `upto` boxes
    stay lit. Nothing but light: it lies over the picture and goes again."""
    b = np.asarray(boxes, float)
    i, layers = np.arange(len(b)), 8

    def draw(s, v):
        f = np.maximum(np.clip(1 - np.abs(i - v.w) / width, 0, 1), 0.62 * np.clip(v.upto - i, 0, 1))
        q = np.ceil(layers * f - 0.05).astype(int)
        for j in range(1, layers + 1):
            k = q == j
            s[f"l{j}"].put(rects(b[k, 0], b[k, 1], b[k, 2], b[k, 3]) if k.any() else NOTHING, fill=(color, strength * j / layers * v.a))
    return Drawn(draw, shapes=tuple(f"l{j}" for j in range(1, layers + 1)), w=-9.0, upto=0.0)


def tower_boxes(count, ex, ty, B, bottom_first=True):
    """The bricks of a standing tower as boxes, with the edge of the table at (ex, ty)."""
    i = np.arange(count, 0, -1) if bottom_first else np.arange(1, count + 1)
    X = ex + B * (HN[count] - HN[i - 1]) / 2
    y = ty + B * FLAT * (count - i)
    return np.stack([X - B, X, y, y + B * FLAT], 1)


def walker(points, color=INK, r=0.10):
    """A dot on a path given as a list of arcs (arrays of points); the knob p counts the arcs it has gone."""

    def draw(s, v):
        j = int(np.clip(v.p, 0, len(points) - 1e-6))
        q = points[j]
        t = (v.p - j) * (len(q) - 1)
        a = min(int(t), len(q) - 2)
        x, y = q[a] + (t - a) * (q[a + 1] - q[a])
        s["dot"].put(x, y, r, color, v.a, glow=0.5)
    return Drawn(draw, dots=("dot",), p=0.0)


def moving_tiles(start, end, color=BLUE, fill=0.42, width=2.4, bow=0.0, span=1.6):
    """Rectangles that go from `start` to `end` (rows x0, x1, y0, y1) one after the other: tile i moves while the knob u runs from i to
    i + span of its own steps. A bow lifts the middle of the way."""
    a, b = np.asarray(start, float), np.asarray(end, float)

    def draw(s, v):
        t = np.clip((v.u - np.arange(len(a))) / span, 0, 1)
        t = (t * t * (3 - 2 * t))[:, None]
        p = a + (b - a) * t
        up = bow * np.sin(np.pi * t[:, 0])
        s["b"].put(rects(p[:, 0], p[:, 1], p[:, 2] + up, p[:, 3] + up), fill=(color, fill * v.a), stroke=(color, width, v.a))
    return Drawn(draw, shapes=("b",), u=0.0)


def standing_bars(lines_, posts):
    """Bars that lie on a line ((x0, x1, y) each) stand up as columns ((x, width, y0, height) each, half as high as in the end); the knob
    u turns them, the knob d doubles their height."""
    n = len(lines_)

    def draw(s, v):
        out = []
        for j in range(n):
            (xa, xb, y), (x, w, g, height) = lines_[j], posts[j]
            u = ramp(v.u, 0.12 * j, 1 - 0.12 * (n - 1 - j))
            long = mix(xb - xa, height, u) * (1 + v.d)
            thick = mix(0.10, w, u)
            c = np.array([mix((xa + xb) / 2, x, u), mix(y, g + long / 2, u)])
            box = rects(c[0] - long / 2, c[0] + long / 2, c[1] - thick / 2, c[1] + thick / 2)
            out.append(turn(box, c, np.pi / 2 * u))
        s["b"].put(np.vstack(out), fill=(BLUE, mix(1.0, 0.42, v.u) * v.a), stroke=(BLUE, 2.4, v.a))
    return Drawn(draw, shapes=("b",), u=0.0, d=0.0)


def columns(pl, values, color=BLUE, fill=0.40):
    """Columns of the width 1 with the heights values[0], values[1], ... on [1, 2], [2, 3], ...; the knob d moves all to the left, u is how
    many have grown, `first` lights up the first one."""
    a = np.asarray(values, float)
    k = np.arange(1, len(a) + 1)

    def draw(s, v):
        g = np.clip(v.u - (k - 1), 0, 1)
        g = g * g * (3 - 2 * g)
        on_ = g > 0.01
        box = rects(pl.X(k - v.d)[on_], pl.X(k + 1 - v.d)[on_], pl.Y(0), pl.Y(a * g)[on_]) if on_.any() else NOTHING
        s["b"].put(box, fill=(color, fill * v.a), stroke=(color, 2.8, v.a))
        s["one"].put(rects(pl.X(1 - v.d), pl.X(2 - v.d), pl.Y(0), pl.Y(a[0])), fill=(color, 0.35 * v.a * v.first), stroke=(INK, 5, v.a * v.first))
    return Drawn(draw, shapes=("b", "one"), u=float(len(a)), d=0.0, first=0.0)


def area(pl, f, a, b, color=INK, strength=0.26):
    """The area under f from a to the knob b."""
    def draw(s, v):
        x = np.linspace(a, max(a + 1e-3, v.b), 90)
        p = np.vstack([pl.at(x, f(x)), pl.at([x[-1], a], [0, 0]), pl.at([a], [f(a)])])
        s["p"].put(corners(p) if v.b > a + 2e-3 else NOTHING, fill=(color, strength * v.a))
    return Drawn(draw, shapes=("p",), b=float(b))


def runner(line, y, place, color, r=0.13):
    """A glowing point on a number line with the way it has gone; line: number -> screen, place(v): its number; the knob `big` swells it."""
    def draw(s, v):
        x = float(line(place(v)))
        s["way"].put(strokes([[line(0), y]], [[x, y]]) if x - line(0) > 0.01 else NOTHING, stroke=(color, 7, 0.55 * v.a))
        s["dot"].put(x, y, r * (1 + 0.45 * v.big), color, v.a, glow=0.65 + v.big)
    return Drawn(draw, shapes=("way",), dots=("dot",), big=0.0)


def steps_place(log_n, kind):
    """x_n = H_n/10 or y_n = 1 + 1/4 + ... + 1/n^2, for the counter n = 10^log_n - 1 (so that 0 is n = 0); between two steps of the
    first ten it glides."""
    n = 10.0**log_n - 1
    if n < 2000:
        i = int(n)
        u = n - i
        i0 = [HN[i] / 10, SQ[i]][kind]
        i1 = [HN[i + 1] / 10, SQ[i + 1]][kind]
        return i0 + (i1 - i0) * u * u * (3 - 2 * u)
    if kind == 0:
        return (np.log(n) + 0.5772156649015329 + 1 / (2 * n)) / 10
    return np.pi**2 / 6 - 1 / n + 1 / (2 * n * n)


SQ = np.concatenate([[0.0], np.cumsum(1 / np.arange(1, 4097) ** 2.0)])        # 1 + 1/4 + ... + 1/n^2


def pile(x0, x1, base, unit, groups):
    """The column 1 and the groups of 1/2 climb on each other; the knob u counts the pieces, `unit` is the height of 1 (a knob too)."""
    heights = np.array([1.0] + [HN[2 ** (m + 1)] - HN[2**m] for m in range(groups)])
    ends = np.concatenate([[0], np.cumsum(heights)])

    def draw(s, v):
        g = np.clip(v.u - np.arange(len(heights)), 0, 1)
        k = g > 0.01
        lift = 0.5 * (1 - g) ** 2
        full = k & (g > 0.98)
        y0 = base + v.unit * ends[:-1]
        y1 = base + v.unit * ends[1:]
        s["b"].put(rects(x0, x1, y0[full], y1[full]) if full.any() else NOTHING, fill=(BLUE, 0.42 * v.a), stroke=(BLUE, 2.4, v.a))
        c = k & ~full
        o = float(g[c][0]) if c.any() else 0
        s["last"].put(rects(x0, x1, (y0 + lift)[c], (y1 + lift)[c]) if c.any() else NOTHING, fill=(BLUE, 0.42 * v.a * o), stroke=(BLUE, 2.4, v.a * o))
    return Drawn(draw, shapes=("b", "last"), u=0.0, unit=float(unit)), ends


class Counter(Drawn):
    """n = ... that runs: value(v) gives the whole number, drawn with thin spaces between the thousands."""

    def __init__(self, value, x, y, size=40, color=INK, **knobs):
        def draw(s, v):
            text = f"{int(value(v)):,}".split(",")
            out, at = [], x
            for part in text:
                p, right = Digits.text(part, at, y, size)
                out.append(p)
                at = right + 0.10
            s["n"].put(np.vstack(out), fill=(color, v.a))
        super().__init__(draw, shapes=("n",), **knobs)


# ---------------------------------------------------------------- the scene base

class HarmonicBase(NarratedScene, HouseScene):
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

    def swell(self, *mobs, s=1.14, left=False):
        """A swell and back of things that stand still (whole Shown objects, never a part of one); `left`: the left edge stays."""
        return [m.animate(rate_func=there_and_back).scale(s, **({"about_point": m.get_left()} if left else {})) for m in mobs]

    def cascade(self, *mobs, s=1.22, width=0.4):
        """One swell after the other, each over the share `width` of the play."""
        step = (1 - width) / max(1, len(mobs) - 1)
        return [m.animate(rate_func=squish_rate_func(there_and_back, i * step, i * step + width)).scale(s) for i, m in enumerate(mobs)]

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
