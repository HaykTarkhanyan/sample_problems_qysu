"""Drawing layer of the video about the Bolzano-Cauchy theorems (scenes/ma_bisect_narrated.py). No Armenian text here.

    glass = Magnifier(box, segments, 2.4)              the window of the halving; glass.z = 2.5 is halfway between the second and the third halving
    graph = glass.signed(lambda x, v: f(x))            a graph, BLUE below the axis and ORANGE above it, cut exactly there
    tag, point = glass.node(0.5, f, r"\\tfrac12")      a place of the segment with its value and its sign; it fades when it leaves the window
    plot.bars(segments, ys)                            the segments of a halving under each other, knob m
    slope = Slope(x, y, wide)                          the hiker's path; a place on it is the distance along the path
    scene.go({glass.z: 3}, on(tag, point), t=1.5)      one play from dictionaries {tracker: value}

Everything that moves is drawn by a function of trackers ("knobs") into fixed shapes that get new points every frame; nothing is swapped while an
animation runs (_learnings/2026-12-22-2001). The shapes, the glow, `go` and the scene base are those of scenes/ma_taylor_stage.py.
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
        self.add_updater(lambda m: m.follow())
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


def cross_at(x, y, r=0.16, width=6, color=RED):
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
    CHARS = "0123456789,-:"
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
        s["num"].put(Digits.text(f"{get():.{digits}f}".replace(".", ","), x, base, size)[0], fill=(color, v.a))
    return Drawn(draw, shapes=("num",), watch=lambda: (get(),))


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

    side_x = 0.27                                                  # the letter x stands above the end of its axis, or below (negative)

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


# ---------------------------------------------------------------- what only this video has

def split(p, level):
    """A polyline cut where it passes the height `level`: (pieces below, pieces above). Where it only touches the level nothing changes."""
    low, up, piece = [], [], [p[0]]
    side = p[0, 1] > level
    for a, b in zip(p[:-1], p[1:]):
        if (b[1] > level) != side:
            t = (level - a[1]) / (b[1] - a[1])
            q = np.array([mix(a[0], b[0], t), level])
            piece.append(q)
            (up if side else low).append(np.array(piece))
            piece, side = [q], not side
        piece.append(b)
    (up if side else low).append(np.array(piece))
    return [q for q in low if len(q) > 1], [q for q in up if len(q) > 1]


def sign_points(sign, x, y, r=0.20):
    """The strokes of a minus or a plus round (x, y)."""
    k = 0.52 * r
    a, b = [[x - k, y]], [[x + k, y]]
    if sign > 0:
        a.append([x, y - k])
        b.append([x, y + k])
    return strokes(a, b)


def badge(sign, x, y, r=0.20):
    """A sign as a thing of its own: BLUE minus, ORANGE plus."""
    color = ORANGE if sign > 0 else BLUE
    ring = VMobject(stroke_color=color, stroke_width=2.8, fill_color=BG, fill_opacity=1.0)
    ring.points = discs(x, y, r)
    return VGroup(ring, path_mob(sign_points(sign, x, y, r), color, 3.8))


def brace(x0, x1, y, signs, r=0.20):
    """A piece of a segment with the signs at its ends."""
    line = path_mob(strokes([[x0, y]], [[x1, y]]), INK, 4.0)
    return VGroup(line, badge(signs[0], x0, y, r), badge(signs[1], x1, y, r))


def dashed_round(mob, pad=0.2):
    return dashed_frame(mob.get_left()[0] - pad, mob.get_right()[0] + pad, mob.get_bottom()[1] - pad, mob.get_top()[1] + pad)


def dashed_frame(x0, x1, y0, y1, color=MUTED, width=2.4):
    c = [np.array(p, float) for p in ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))]
    return path_mob(np.vstack([dashes(a, b, 0.14, 0.10) for a, b in zip(c, c[1:])]), color, width)


class Tag(Shown):
    """A thing that rides along and fades with the function `seen` (0 ... 1), for example when it leaves the magnifier."""

    def __init__(self, *mobs, place, seen):
        self.seen = seen
        super().__init__(*mobs, place=place)

    def follow(self):
        a = self.op.get_value() * (self.seen() if self.op.get_value() > 0.004 else 0.0)
        if a > 0.004 or self.last is None:
            to = np.array([*self.place(), 0.0])
            self.shift(to - self.here)
            self.here = to
        if a == self.last:
            return
        self.last = a
        for m, f, s in self.base:
            m.set_fill(opacity=f * a)
            m.set_stroke(opacity=s * a)


class Plot(Field):
    """A plot whose graphs change their colour on the axis: BLUE below, ORANGE above. `level` is the height of the axis."""

    def __init__(self, view, level=0.0):
        super().__init__(view)
        self.level = ValueTracker(level)

    def key(self):
        return (*self.now(), self.level.get_value())

    def line(self, y=None, color=MUTED, width=2.6, over=0.16):
        """The axis: a horizontal line at the level (or at y)."""
        def draw(s, v):
            l, r = self.now()[:2]
            h = float(self.Y(self.level.get_value() if y is None else y))
            s["axis"].put(strokes([[l - over, h]], [[r + over, h]]), stroke=(color, width + 2.4 * v.lit, v.a))
        return Drawn(draw, shapes=("axis",), watch=self.key, lit=0.0)

    def signed(self, f, width=6.0, glow=0.35, lo=-np.inf, hi=np.inf, n=420, pale=False, **knobs):
        """The graph of f(x, v) in the two colours; the knob u draws it from the left. `pale`: only for orientation, MUTED."""
        def draw(s, v):
            _, _, _, _, xa, xb, ya, yb = self.now()
            a, e = max(xa, lo), min(xb, hi)
            e = mix(a, e, min(1.0, v.u))
            level = self.level.get_value()
            low, up = [], []
            for p in cut(lambda q: f(q, v), a, e, ya, yb, n):
                if len(p) > 1:
                    q = split(p, level)
                    low += q[0]
                    up += q[1]
            for name, pieces, color in (("low", low, MUTED if pale else BLUE), ("up", up, MUTED if pale else ORANGE)):
                pts = [corners(self.at(p[:, 0], p[:, 1])) for p in pieces]
                s[name].put(np.vstack(pts) if pts else NOTHING, color, width, v.a, glow=glow + v.lit)
        return Drawn(draw, glows=("low", "up"), watch=self.key, u=1.0, lit=0.0, **knobs)

    def rings(self, zeros, r=0.13, glow=False):
        """Rings (or glowing dots) at all points of the graph on the axis: zeros(level) gives their places."""
        def draw(s, v):
            level = self.level.get_value()
            q = zeros(level)
            if not len(q):
                s["ring"].clear()
                return
            p = self.at(np.asarray(q), level)
            s["ring"].put(discs(p[:, 0], p[:, 1], r * (1 + 0.6 * v.big)), fill=(BG, 0.0), stroke=(INK, 3.6, v.a))
        return Drawn(draw, shapes=("ring",), watch=self.key, big=0.0)

    def points(self, xs, f, r=0.09, color=None):
        """Points of the graph at the places xs, each in the colour of its sign; the knob k says how many are there."""
        xs = np.asarray(xs, float)

        def draw(s, v):
            m = int(round(v.k))
            y = np.array([float(f(x)) for x in xs[:m]])
            level = self.level.get_value()
            for name, mask, c in (("low", y < level, BLUE), ("up", y > level, ORANGE)):
                if m == 0 or not mask.any():
                    s[name].clear()
                    continue
                p = self.at(xs[:m][mask], y[mask])
                s[name].put(discs(p[:, 0], p[:, 1], r), fill=(color or c, v.a))
        return Drawn(draw, shapes=("low", "up"), watch=self.key, k=float(len(xs)))

    def bars(self, segments, ys, width=5.0, r=0.085, signs=True):
        """The segments of a halving as bars under each other, BLUE left and ORANGE right ends. Knob m: the bar number m has arrived; on the
        way there the kept half comes down out of the bar above it."""
        def draw(s, v):
            m = min(max(v.m, 0.0), len(segments) - 1.0)
            i = int(np.floor(m + 1e-9))
            rows = [(*segments[k], ys[k]) for k in range(i + 1)]
            if m - i > 1e-6:
                rows.append((*segments[i + 1], mix(ys[i], ys[i + 1], m - i)))
            x0, x1, y = (np.array(z, float) for z in zip(*rows))
            x0, x1 = self.X(x0), self.X(x1)
            s["bar"].put(strokes(np.column_stack([x0, y]), np.column_stack([x1, y])), stroke=(INK, width, 0.85 * v.a))
            s["low"].put(discs(x0, y, r), fill=(BLUE if signs else INK, v.a))
            s["up"].put(discs(x1, y, r), fill=(ORANGE if signs else INK, v.a))
        return Drawn(draw, shapes=("bar", "low", "up"), watch=self.key, m=0.0)

    def through(self, x, y0, y1, color=INK, width=2.2):
        """A thin dashed line at the place x between two heights of the screen; the knob u draws it downwards."""
        def draw(s, v):
            X = float(self.X(x))
            s["dash"].put(dashes([X, y0], [X, mix(y0, y1, v.u)]), stroke=(color, width, 0.85 * v.a))
        return Drawn(draw, shapes=("dash",), watch=self.key, u=1.0)


class Magnifier(Plot):
    """The window of the halving. The depth z is the number of halvings: at a whole number the kept segment fills the window exactly; between
    two of them both directions grow evenly round the point of the axis at the outer end that stays."""

    def __init__(self, box, segments, high):
        self.box, self.segments, self.high = box, segments, high
        self.z, self.level = ValueTracker(0.0), ValueTracker(0.0)

    def now(self):
        z = float(np.clip(self.z.get_value(), 0, len(self.segments) - 1))
        n = int(np.floor(z + 1e-9))
        a, b = self.segments[n]
        if z - n > 1e-9:
            w = (b - a) * 2.0 ** (n - z)
            a, b = (b - w, b) if self.segments[n + 1][1] == b else (a, a + w)
        h = self.high * 2.0 ** -z
        return (*self.box, a, b, -h, h)

    def seen(self, x):
        """1 inside the window, 0 a little outside of it."""
        def share():
            _, _, _, _, a, b, _, _ = self.now()
            return float(np.clip(1 - 9 * max(a - x, x - b, 0.0) / (b - a), 0, 1))
        return share

    def node(self, x, f, name=None, size=34):
        """A place of the segment with its value: (tag on the axis, stem with the point and its sign). The sign stands under a BLUE and over an
        ORANGE point; on the way to an edge of the window it moves to the outer side."""
        y = float(f(x))
        sgn, color = (1, ORANGE) if y > 0 else (-1, BLUE)
        seen = self.seen(x)

        def draw(s, v):
            l, r = self.now()[:2]
            a = v.a * seen()
            p, y0 = self.at(x, y), float(self.Y(0))
            t = (p[0] - 0.5 * (l + r)) / (0.5 * (r - l))
            e = smooth(float(np.clip((abs(t) - 0.55) / 0.4, 0, 1)))
            d = np.array([np.sign(t) * e, sgn * (1 - e)])
            q = p + 0.42 * d / np.linalg.norm(d)
            s["stem"].put(np.vstack([dashes([p[0], y0], p), strokes([[p[0], y0 - 0.09]], [[p[0], y0 + 0.09]])]), stroke=(MUTED, 2.4, a))
            s["dot"].put(discs(p[0], p[1], 0.095), fill=(color, a))
            s["ring"].put(discs(q[0], q[1], 0.20), fill=(BG, a), stroke=(color, 2.8, a))
            s["sign"].put(sign_points(sgn, q[0], q[1]), stroke=(color, 3.8, a))
        drawn = Drawn(draw, shapes=("stem", "dot", "ring", "sign"), watch=self.key)
        if name is None:
            return None, drawn

        def place():                                              # at an edge of the window it stands outside, so its frame does not cross the number
            l, r = self.now()[:2]
            X = float(self.X(x))
            t = (X - 0.5 * (l + r)) / (0.5 * (r - l))
            return X + 0.29 * np.sign(t) * smooth(float(np.clip((abs(t) - 0.55) / 0.4, 0, 1))), float(self.Y(0)) - sgn * 0.44
        return Tag(tex(name, size, INK), place=place, seen=seen), drawn

    def veil(self, n):
        """The half that is dropped at the halving number n + 1 goes dark."""
        (a, b), (c, d) = self.segments[n], self.segments[n + 1]
        lo, hi = (a, c) if c != a else (d, b)

        def draw(s, v):
            l, r, bot, top, xa, xb, _, _ = self.now()
            x0, x1 = float(self.X(max(lo, xa))), float(self.X(min(hi, xb)))
            s["veil"].put(corners([[x0, bot], [x1, bot], [x1, top], [x0, top], [x0, bot]]) if x1 - x0 > 0.01 else NOTHING, fill=(BG, 0.72 * v.a))
        dark = Drawn(draw, shapes=("veil",), watch=self.key)
        dark.layout_ok = True                                     # it lies under the numbers on purpose
        return dark

    def ruler(self, y, low):
        """The whole first segment under the window with the kept piece as a bar, joined to the lower corners of the window."""
        a0, b0 = self.segments[0]

        def draw(s, v):
            l, r, _, _, a, b, _, _ = self.now()
            x0, x1 = l + (r - l) * (a - a0) / (b0 - a0), l + (r - l) * (b - a0) / (b0 - a0)
            s["line"].put(np.vstack([strokes([[l, y]], [[r, y]]), strokes([[l, y - 0.09], [r, y - 0.09]], [[l, y + 0.09], [r, y + 0.09]])]), stroke=(MUTED, 2.6, v.a))
            s["rays"].put(strokes([[x0, y + 0.12], [x1, y + 0.12]], [[l, low], [r, low]]), stroke=(MUTED, 1.8, 0.65 * v.a))
            b, t = self.now()[2:4]
            s["glass"].put(corners([[l, b], [r, b], [r, t], [l, t], [l, b]]), stroke=(MUTED, 1.8, 0.6 * v.a))
            w = max(x1 - x0, 0.06)
            m = 0.5 * (x0 + x1)
            s["bar"].put(strokes([[m - w / 2, y]], [[m + w / 2, y]]), stroke=(INK, 9.0, v.a))
        return Drawn(draw, shapes=("line", "rays", "bar", "glass"), watch=self.key)


def sheet(box, color="#33404f", pad=0.0):
    """The grey sheet over a graph; the knob u pulls it away to the right."""
    l, r, b, t = box

    def draw(s, v):
        x = mix(l - pad, r + pad, v.u)
        s["sheet"].put(corners([[x, b], [r + pad, b], [r + pad, t], [x, t], [x, b]]) if v.u < 0.998 else NOTHING, fill=(color, v.a), stroke=(MUTED, 1.6, 0.6 * v.a))
    grey = Drawn(draw, shapes=("sheet",), u=0.0)
    grey.layout_ok = True                                         # points and numbers stand on it
    return grey


# ---------------------------------------------------------------- the hiker

def house(x, y, k, flag=False):
    """A small house standing on (x, y), k is its width: outlines as points."""
    h = 0.62 * k
    pts = [corners([[x - k / 2, y], [x - k / 2, y + h], [x + k / 2, y + h], [x + k / 2, y], [x - k / 2, y]]),
           corners([[x - 0.66 * k, y + h], [x, y + h + 0.55 * k], [x + 0.66 * k, y + h]]),
           corners([[x - 0.12 * k, y], [x - 0.12 * k, y + 0.34 * k], [x + 0.12 * k, y + 0.34 * k], [x + 0.12 * k, y]])]
    if flag:
        top = y + h + 0.55 * k
        pts.append(corners([[x, top], [x, top + 0.62 * k], [x + 0.42 * k, top + 0.46 * k], [x, top + 0.30 * k]]))
    return np.vstack(pts)


class Slope(Field):
    """A mountain side with one path, a village below and a hut above. A place on the path is given by its distance s along the path from the
    village, 0 <= s <= 1. All boxes of the video have the same proportions, so s is the same distance in all of them."""
    SHAPE = 8.0 / 5.4                                              # width : height of the box

    def __init__(self, x, y, wide):
        super().__init__((*self.box(x, y, wide), 0, 1, 0, 1))
        t = np.linspace(0, 1, 600)
        self.px = 0.13 + 0.74 * t
        self.py = 0.10 + 0.60 * t + 0.052 * np.sin(3.3 * np.pi * t) * np.sin(np.pi * t) ** 0.5
        way = np.hypot(np.diff(self.px) * self.SHAPE, np.diff(self.py))
        self.way = np.concatenate([[0], np.cumsum(way)]) / way.sum()

    @classmethod
    def box(cls, x, y, wide):
        """(left, right, low, high) of a box with the middle (x, y)."""
        high = wide / cls.SHAPE
        return x - wide / 2, x + wide / 2, y - high / 2, y + high / 2

    def move(self, x, y, wide):
        return dict(zip(self.k[:4], self.box(x, y, wide)))

    def place(self, s):
        return np.interp(s, self.way, self.px), np.interp(s, self.way, self.py)

    def scale_(self):
        l, r = self.now()[:2]
        return (r - l) / 8.0

    def ground(self):
        def draw(s, v):
            l, r, b, t = self.now()[:4]
            k = self.scale_()
            p = self.at(self.px[::6], self.py[::6])
            first, last = p[0], p[-1]
            rim = np.vstack([[[l, first[1]]], p, [[mix(last[0], r, 0.55), last[1] + 0.02], [r, last[1] - 0.55 * k]]])
            s["hill"].put(corners(np.vstack([rim, [[r, b], [l, b], [l, first[1]]]])), fill=(MUTED, 0.16 * v.a))
            s["rim"].put(corners(rim), stroke=(MUTED, 2.2, 0.8 * v.a))
            q = self.at(self.px, self.py)
            way = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
            a = np.arange(0, way[-1] - 0.05, 0.25 * k)
            ends = [np.column_stack([np.interp(z, way, q[:, 0]), np.interp(z, way, q[:, 1])]) for z in (a, np.minimum(a + 0.15 * k, way[-1]))]
            s["steps"].put(strokes(*ends), stroke=(INK, 4.2, v.a))
            homes = np.vstack([house(first[0] - 0.42 * k, first[1], 0.40 * k), house(first[0] - 0.92 * k, first[1], 0.34 * k)])
            s["village"].put(homes, stroke=(INK, 2.6, v.a))
            s["hut"].put(house(last[0] + 0.40 * k, last[1], 0.46 * k, flag=True), stroke=(INK, 2.6, v.a))
        return Drawn(draw, shapes=("hill", "rim", "steps", "village", "hut"), watch=self.now)

    def path(self, color=INK, width=6.0, glow=0.5):
        """The path as a measured line: the knob u says how much of it, from the village."""
        def draw(s, v):
            q = np.linspace(0, v.u, 120)
            s["way"].put(corners(self.at(*self.place(q))) if v.u > 0.004 else NOTHING, color, width, v.a, glow=glow)
        return Drawn(draw, glows=("way",), watch=self.now, u=0.0)

    def walker(self, where, clock, hollow=False):
        """The hiker at the time clock.get_value(): a filled dot (day 1) or a ring (day 2) on the path."""
        def draw(s, v):
            p = self.at(*self.place(where(clock.get_value())))
            r = 0.155 * (0.45 + 0.55 * self.scale_())
            y = p[1] + 0.02
            if hollow:
                s["ring"].put(discs(p[0], y, 1.25 * r), fill=(BG, 0.0), stroke=(INK, 4.2, v.a))
            else:
                s["dot"].put(discs(p[0], y, 0.85 * r), fill=(INK, v.a))
        return Drawn(draw, shapes=("ring",) if hollow else ("dot",), watch=lambda: (*self.now(), clock.get_value()))

    def spark(self, s0):
        """The glow at the place where the two meet."""
        def draw(s, v):
            p = self.at(*self.place(s0))
            s["dot"].put(p[0], p[1] + 0.02, 0.11 * (1 + 0.5 * v.big), INK, v.a, glow=1.0 + 0.6 * v.big)
        return Drawn(draw, dots=("dot",), watch=self.now, big=0.0)


def clock_face(clock, place, size=44):
    """The time of the day as 9:40, in steps of ten minutes, in a thin frame; place() is its middle."""
    def draw(s, v):
        minutes = int(round(clock.get_value() * 6)) * 10
        text = f"{minutes // 60}:{minutes % 60:02d}"
        x, y = place()
        w = Digits.text("18:00", 0, 0, size)[1]
        now = Digits.text(text, 0, 0, size)[1]
        s["num"].put(Digits.text(text, x + w / 2 - now, y - 0.115 * size / 36, size)[0], fill=(INK, v.a))
        a, b = w / 2 + 0.18, 0.30 * size / 44
        s["frame"].put(corners([[x - a, y - b], [x + a, y - b], [x + a, y + b], [x - a, y + b], [x - a, y - b]]), fill=(BG, 0.6 * v.a), stroke=(MUTED, 2.2, v.a))
    return Drawn(draw, shapes=("frame", "num"), watch=lambda: (clock.get_value(), *place()))


def polyline(points):
    """A function t -> s from corners (t, s)."""
    t, s = np.array(points, float).T
    return lambda x: np.interp(x, t, s)


def day_graph(field, where, clock, dashed=False, start=8.0):
    """The distance of one day against the time, drawn up to now."""
    def draw(s, v):
        t = clock.get_value()
        q = np.linspace(start, max(t, start + 1e-3), 80)
        p = field.at(q, where(q))
        if dashed:
            way = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
            n = max(1, int(np.ceil(way[-1] / 0.24)))
            a = np.arange(n) * 0.24
            b = np.minimum(a + 0.14, way[-1])
            a = np.minimum(a, way[-1])
            ends = [np.column_stack([np.interp(z, way, p[:, 0]), np.interp(z, way, p[:, 1])]) for z in (a, b)]
            s["line"].put(strokes(*ends), INK, 4.6, v.a, glow=0.2)
        else:
            s["line"].put(corners(p), INK, 4.6, v.a, glow=0.2)
    return Drawn(draw, glows=("line",), watch=lambda: (*field.now(), clock.get_value()))


def gap_arrow(field, upper, lower, at, dx=0.0):
    """The difference upper - lower at the place at.get_value() as an arrow from the graph of `lower` to that of `upper`: BLUE when it is negative,
    ORANGE when it is positive, a glowing INK point when it is zero."""
    def draw(s, v):
        x = at.get_value()
        p, q = field.at(x, float(lower(x))), field.at(x, float(upper(x)))
        d = float(upper(x)) - float(lower(x))
        size = abs(q[1] - p[1])
        color = ORANGE if d > 0 else BLUE
        s["way"].put(arrow(p, q, 0.20) if size > 0.03 else NOTHING, color, 6.0, v.a, glow=0.55)
        near = float(np.clip(1 - size / 0.10, 0, 1))
        if near > 0.01:
            s["zero"].put(0.5 * (p[0] + q[0]), 0.5 * (p[1] + q[1]), 0.11 * (1 + 0.5 * v.big), INK, v.a * near, glow=0.9 + 0.6 * v.big)
        else:
            s["zero"].clear()
    return Drawn(draw, glows=("way",), dots=("zero",), watch=lambda: (*field.now(), at.get_value()), big=0.0)


def globe(x, y, r, angle=0.62, flat=0.30):
    """(sphere, equator, slanted diameter with its two ends): everything stands still."""
    ball = VMobject(stroke_color=MUTED, stroke_width=3.0, fill_color=MUTED, fill_opacity=0.12)
    ball.points = discs(x, y, r)
    t = np.linspace(0, np.pi, 60)
    front = path_mob(corners(np.column_stack([x + r * np.cos(-t), y + flat * r * np.sin(-t)])), INK, 4.4)
    back = np.column_stack([x + r * np.cos(t), y + flat * r * np.sin(t)])
    way = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(back, axis=0).T))])
    a = np.arange(0, way[-1] - 0.05, 0.22)
    ends = [np.column_stack([np.interp(z, way, back[:, 0]), np.interp(z, way, back[:, 1])]) for z in (a, a + 0.12)]
    behind = path_mob(strokes(*ends), INK, 3.0, 0.75)
    p = np.array([r * np.cos(angle), flat * r * np.sin(angle)])
    two = VMobject(fill_color=INK, fill_opacity=1.0, stroke_width=0)
    two.points = discs([x - p[0], x + p[0]], [y - p[1], y + p[1]], 0.105)
    across = path_mob(dashes([x - p[0], y - p[1]], [x + p[0], y + p[1]]), INK, 2.6)
    return Shown(ball), Shown(front, behind), Shown(across, two)


# ---------------------------------------------------------------- the scene base

class BisectBase(NarratedScene, HouseScene):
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
