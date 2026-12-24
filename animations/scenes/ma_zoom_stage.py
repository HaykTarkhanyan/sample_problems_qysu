"""Drawing layer of the video about the derivative under the microscope (scenes/ma_zoom_narrated.py). No Armenian text here.

    lens = Lens((-3.6, 0), corner=(1, 1))              a window on the point (1, 1); everything in it is measured in steps
    curve = lens.graph(lambda t, s: 2 * t + s * t * t)  x^2 at 1: the height over the point, in steps, t steps to the right, when the step is s
    scene.go({lens.z: 3.0}, t=10, rate=linear)         one zoom from 1 to 1000: z is the zoom as a power of ten, s = 10^-z

A graph is computed for the window at every frame, so lines keep their width and nothing is enlarged as a picture. Everything that moves is
drawn by a function of trackers ("knobs") into fixed shapes that get new points every frame; nothing is swapped while an animation runs
(_learnings/2026-12-22-2001). Shapes, plot, `go` and the pause ring are those of the Taylor video of the same series (scenes/ma_taylor_stage.py).
"""
import math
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


# ---------------------------------------------------------------- a plot with axes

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
    side_x = 0.27                                                  # the letter x stands above the end of its axis, or below (negative)

    def name_x(self):
        return Shown(tex("x", 32, MUTED), place=lambda: (self.now()[1] + 0.12, float(self.Y(0)) + self.side_x))

    def ticks(self, xs=(), ys=(), bare=()):
        """Ticks: numbers or (place, tex) or (place, tex, dx, dy); `bare` are x ticks without a number."""
        return Ticks(self, xs, ys, bare)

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


# ---------------------------------------------------------------- the lens

def smoothstep(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def two_digits(v):
    """A positive number with two digits that count, decimal comma: 1; 0,63; 0,1; 0,063; 1,6; 16; 160."""
    e = math.floor(math.log10(v) + 1e-9)
    d = max(0, 1 - e)
    text = f"{round(v, 1 - e):.{d}f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text.replace(".", ",")


class Lens:
    """What the microscope shows. Everything is measured in steps: one step is `unit` units of the screen at every zoom. The tracker z is the zoom
    as a power of ten, so the step is the number s = 10^-z. A function is given as f(t, s): the height over the point, in steps, t steps to
    the right. All pictures made by the methods below follow z."""

    def __init__(self, at, half=(3.0, 3.15), unit=1.0, z=0.0, corner=None):
        self.c, self.half, self.unit = np.asarray(at, float), half, unit
        self.z = ValueTracker(z)
        self.corner = corner                                       # the data coordinates of the point, to draw the axes; None: no axes
        self.w, self.h = half[0] / unit, half[1] / unit             # what the lens shows, in steps

    def s(self):
        return 10.0 ** -self.z.get_value()

    def at(self, t, v):
        return np.stack(np.broadcast_arrays(self.c[0] + self.unit * np.asarray(t, float), self.c[1] + self.unit * np.asarray(v, float)), -1)

    def now(self):
        return (self.z.get_value(),)

    def spot(self, t, v, dx=0.0, dy=0.0):
        """A place that rides with the picture: v may be a function of s."""
        return lambda: tuple(self.at(t, v(self.s()) if callable(v) else v) + np.array([dx, dy]))

    # ---------- the window itself

    def glass(self, cells=None):
        """The window with its grid. The grid shows the zoom: its lines run outwards from the point, a ten times finer one fades in. With
        `cells` (in steps) the grid stands still."""
        x0, x1, y0, y1 = self.c[0] - self.half[0], self.c[0] + self.half[0], self.c[1] - self.half[1], self.c[1] + self.half[1]
        edge = frame(x0, x1, y0, y1, radius=0.16).points
        levels = 6

        def lines_at(gap):
            a = np.arange(0, self.half[0] - 0.02, gap)
            b = np.arange(0, self.half[1] - 0.02, gap)
            a, b = np.concatenate([-a[:0:-1], a]) + self.c[0], np.concatenate([-b[:0:-1], b]) + self.c[1]
            return np.vstack([strokes(np.column_stack([a, np.full_like(a, y0)]), np.column_stack([a, np.full_like(a, y1)])),
                              strokes(np.column_stack([np.full_like(b, x0), b]), np.column_stack([np.full_like(b, x1), b]))])

        def draw(s, v):
            s["back"].put(edge, fill=(INK, 0.035 * v.a), stroke=(INK, 2.6, v.a))
            if cells is not None:
                s["g0"].put(lines_at(cells * self.unit), stroke=(MUTED, 1.5, 0.42 * v.a))
            else:
                z = self.z.get_value()
                for k in range(levels):
                    gap = self.unit * 10.0 ** (z - k)
                    a = smoothstep((gap / self.unit - 0.20) / 0.62)
                    s[f"g{k}"].put(lines_at(gap) if a > 0.01 else NOTHING, stroke=(MUTED, 1.5, 0.36 * a * v.a))
            if self.corner is not None:
                q = -np.asarray(self.corner, float) / self.s()
                pts = []
                if abs(q[0]) < self.w - 0.02:
                    X = self.c[0] + q[0] * self.unit
                    pts.append(strokes([[X, y0]], [[X, y1]]))
                if abs(q[1]) < self.h - 0.02:
                    Y = self.c[1] + q[1] * self.unit
                    pts.append(strokes([[x0, Y]], [[x1, Y]]))
                s["axes"].put(np.vstack(pts) if pts else NOTHING, stroke=(MUTED, 2.8, 0.95 * v.a))
        d = Drawn(draw, shapes=("back", *[f"g{k}" for k in range(levels)], "axes"), watch=self.now)
        d.layout_ok = True                                         # labels inside the lens stand on its grid on purpose
        return d

    # ---------- graphs and lines

    def graph(self, f, color=BLUE, width=5.0, glow=0.45, lo=-np.inf, hi=np.inf, by_height=False, n=361, **knobs):
        """The graph of f(t, s), cut where it leaves the lens. The knob u draws it from the point to both sides, lit makes it glow. With
        `by_height` f gives the place t over which the graph has the height v (for a graph that rises too steeply)."""
        def draw(s, v):
            now = self.s()
            a, b = max(-self.w, lo), min(self.w, hi)
            if by_height:
                y = np.linspace(-self.h, self.h, n) * v.u
                t = f(y, now)
                keep = np.abs(t) <= self.w
                pieces = [np.column_stack([t[keep], y[keep]])]
            else:
                pieces = cut(lambda q: f(q, now), a * v.u if a < 0 else a, b * v.u if b > 0 else b, -self.h, self.h, n)
            pts = [corners(self.at(p[:, 0], p[:, 1])) for p in pieces if len(p) > 1]
            s["line"].put(np.vstack(pts) if pts else NOTHING, color, width, v.a, glow=glow + v.lit)
        return Drawn(draw, glows=("line",), watch=self.now, u=1.0, lit=0.0, **knobs)

    def through(self, m, lo=None, hi=None):
        """The ends, in steps, of the line through the point with the slope m inside the lens; m None: the vertical."""
        if m is None:
            return (0, -self.h), (0, self.h)
        t = min(self.w, self.h / abs(m)) if abs(m) > 1e-9 else self.w
        a, b = max(-t, -t if lo is None else lo), min(t, t if hi is None else hi)
        return (a, m * a), (b, m * b)

    def line(self, m, color=ORANGE, width=5.0, glow=0.35, dashed=False, lo=None, hi=None):
        """The line through the point with the slope m (its knob; "secant" of the graph: a function of s). The knob u draws it, the
        knob `more` makes it wider (1: twice as wide). Its round ends stay inside the lens."""
        fixed = None if callable(m) or m is None else float(m)

        def draw(s, v):
            slope = m(self.s()) if callable(m) else None if m is None else v.m
            p, q = self.through(slope, lo, hi)
            a, b = self.at(*p), self.at(*q)
            w = width * (1 + v.more)
            e = (b - a) / np.linalg.norm(b - a) * 0.0055 * w
            a, b = a + e * (lo is None), b - e * (hi is None)
            b = a + (b - a) * v.u
            if v.u < 0.002:
                s["dash" if dashed else "line"].clear()
            elif dashed:
                s["dash"].put(dashes(a, b, 0.16, 0.11), stroke=(color, width, v.a))
            else:
                s["line"].put(strokes([a], [b]), color, w, v.a, glow=glow + v.lit)
        return Drawn(draw, shapes=("dash",) if dashed else (), glows=() if dashed else ("line",), watch=self.now, u=1.0, lit=0.0, more=0.0, m=fixed or 0.0)

    def chord(self, f, t=1.0, color=MUTED, width=3.6):
        """The secant through the point and the point of the graph t steps to the side (its knob, not 0), as long as the lens."""
        def draw(s, v):
            p, q = self.through(float(f(v.t, self.s())) / v.t)
            s["line"].put(strokes([self.at(*p)], [self.at(*q)]), color, width, v.a, glow=0.15 + v.lit)
        return Drawn(draw, glows=("line",), watch=self.now, t=t, lit=0.0)

    def between(self, f, m, color=RED, alpha=0.5):
        """The area between the graph and the line of slope m over the whole lens."""
        def draw(s, v):
            now = self.s()
            t = np.linspace(-self.w, self.w, 241)
            up, low = np.clip(f(t, now), -self.h, self.h), np.clip(m * t, -self.h, self.h)
            ring = np.vstack([self.at(t, up), self.at(t[::-1], low[::-1])])
            s["area"].put(corners(np.vstack([ring, ring[:1]])), fill=(color, alpha * v.a))
        return Drawn(draw, shapes=("area",), watch=self.now)

    # ---------- points, stairs, the difference

    def dot(self, t=0.0, v=0.0, color=INK, r=0.085, glow=0.45, **knobs):
        """A dot t steps to the right (its knob); the height v may be a function of (t, s)."""
        def draw(s, k):
            y = v(k.t, self.s()) if callable(v) else v
            seen = float(abs(y) <= self.h)
            x, y = self.at(k.t, y)
            s["dot"].put(x, y, r * (1 + 0.5 * k.big), color, k.a * seen, glow=glow * (1 + 0.9 * k.big))
        return Drawn(draw, dots=("dot",), watch=self.now, t=t, big=0.0, **knobs)

    def stairs(self, across, up, color=INK, width=4.5):
        """From the point `across` steps to the side (the knob t), then up to the height up(t, s). The knob u: 0 to 1 across, 1 to 2 up."""
        def draw(s, v):
            y = up(v.t, self.s()) if callable(up) else up
            a, b, c = self.at(0, 0), self.at(v.t, 0), self.at(v.t, float(np.clip(y, -self.h, self.h)))
            pts = [strokes([a], [a + (b - a) * min(1.0, v.u)])]
            if v.u > 1:
                pts.append(strokes([b], [b + (c - b) * (v.u - 1)]))
            s["steps"].put(np.vstack(pts) if v.u > 0.002 else NOTHING, color, width, v.a, glow=0.35)
        return Drawn(draw, glows=("steps",), watch=self.now, u=0.0, t=across)

    def upright(self, t, low, high, color=RED, width=7.0, glow=0.8, dashed=False):
        """A vertical piece t steps to the right between the heights low and high, numbers or functions of s; the knob u draws it."""
        val = lambda q: float(np.clip(q(self.s()) if callable(q) else q, -self.h, self.h))

        def draw(s, v):
            a, b = self.at(t, val(low)), self.at(t, val(high))
            b = a + (b - a) * v.u
            if dashed:
                s["dash"].put(dashes(a, b), stroke=(color, width, v.a))
            else:
                s["line"].put(strokes([a], [b]) if np.linalg.norm(b - a) > 1e-4 else NOTHING, color, width, v.a, glow=glow + v.lit)
        return Drawn(draw, shapes=("dash",) if dashed else (), glows=() if dashed else ("line",), watch=self.now, u=1.0, lit=0.0)

    # ---------- the scale: the zoom above, the bar of one step below

    def scale(self, word=None, size=36, gap=0.36):
        """(zoom, bar): the readout above the left corner; under the lens the bar, exactly one step long, with its value."""
        x0, top, low = self.c[0] - self.half[0], self.c[1] + self.half[1] + gap, self.c[1] - self.half[1] - gap
        times = tex(r"\times", size)
        times.move_to([x0 + 0.06 + times.width / 2, top - 0.02, 0])
        zoom = live_text(lambda: two_digits(10.0 ** self.z.get_value()), x0 + 0.12 + times.width + 0.10, top, size, watch=self.now, also=times)
        x = x0 + 0.06
        still = []
        if word:
            w = left_at(label(word, 24), x, low)
            still.append(w)
            x = w.get_right()[0] + 0.22
        name = left_at(tex("s=", size), x + self.unit + 0.24, low)
        still.append(name)
        ends = strokes([[x, low], [x, low - 0.12], [x + self.unit, low - 0.12]], [[x + self.unit, low], [x, low + 0.12], [x + self.unit, low + 0.12]])

        def bar(s, v):
            s["bar"].put(ends, INK, 5.0 * (1 + 0.4 * v.big), v.a, glow=0.3 + 0.8 * v.big)
        ruler = Drawn(bar, glows=("bar",), big=0.0)
        value = live_text(lambda: two_digits(self.s()), name.get_right()[0] + 0.12, low, size, watch=self.now)
        return zoom, ruler, Shown(*still), value


def live_text(get, x, y, size=36, color=INK, watch=None, also=None):
    """A number given as a text by get(), its left edge at x and its middle at y; `also` is a still sign that belongs to it."""
    base = y - 0.115 * size / 36
    d = Drawn(lambda s, v: s["num"].put(Digits.text(get(), x, base, size)[0], fill=(color, v.a)), shapes=("num",), watch=watch or (lambda: (get(),)))
    if also is not None:
        sign = Shape()
        pts = np.vstack([q.points for q in also.family_members_with_points()])
        d.shapes["sign"] = sign
        d.add(sign)
        draw = d.draw_
        d.draw_ = lambda s, v: (draw(s, v), s["sign"].put(pts, fill=(color, v.a)))
    return d


def cover(x, y, r=0.6, size=54):
    """A disc with a question mark: it hides what happens in the middle of a lens."""
    m = Shown(Circle(radius=r, color=INK, stroke_width=3).set_fill(BG, opacity=1).move_to([x, y, 0]), tex("?", size).move_to([x, y, 0]))
    m.layout_ok = True
    return m


# ---------------------------------------------------------------- the pitch of the hook

def pitch(cx, y0, half=3.0, back=2.3, high=1.05, most=0.85, reach=3.9):
    """A football pitch on the ground, seen from the side and a little from above: (ground, field), both with the knob bend (0: flat; 1: `most` lower
    at the end of the pitch). `half` is half its length on the screen, the ground goes on to `reach`."""
    def down(x, b):
        return -most * b * (np.asarray(x, float) / half) ** 2

    def place(u, w, b):
        """u from -1 to 1 along the pitch, w from 0 (near side) to 1 (far side)."""
        x = u * (half + (back - half) * w)
        return np.column_stack([cx + x, y0 + high * w ** 0.85 + down(x, b)])

    def side(p, q, n=24):
        t = np.linspace(0, 1, n)
        return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t

    marks = [((-1, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, 0)), ((0, 0), (0, 1)),
             ((-1, 0.2), (-0.69, 0.2)), ((-0.69, 0.2), (-0.69, 0.8)), ((-0.69, 0.8), (-1, 0.8)), ((1, 0.2), (0.69, 0.2)), ((0.69, 0.2), (0.69, 0.8)), ((0.69, 0.8), (1, 0.8))]
    phi = np.linspace(0, TAU, 49)

    def draw_field(s, v):
        pts = [corners(place(*side(p, q), v.bend)) for p, q in marks]
        pts.append(corners(place(0.175 * np.cos(phi), 0.5 + 0.27 * np.sin(phi), v.bend)))
        s["lines"].put(np.vstack(pts), stroke=(INK, 2.6, 0.85 * v.a))

    def draw_ground(s, v):
        x = np.linspace(-reach, reach, 61)
        s["line"].put(corners(np.column_stack([cx + x, y0 + down(x, v.bend)])), BLUE, 6.0, v.a, glow=0.6)
    return Drawn(draw_ground, glows=("line",), bend=0.0), Drawn(draw_field, shapes=("lines",), bend=0.0)


# ---------------------------------------------------------------- the scene base

class ZoomBase(NarratedScene, HouseScene):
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

    def finish_beat(self, hold=0.0):
        over = self.renderer.time - self._beat_end
        if over > 0.4:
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
