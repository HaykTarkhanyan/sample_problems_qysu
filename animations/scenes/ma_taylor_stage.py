"""Drawing layer of the video about Taylor's formula (scenes/ma_taylor_narrated.py). No Armenian text here.

    field = Field(NEAR)                                the one plot of the video: a box on the screen and the window it shows, both live
    wave = field.curve(lambda x, v: np.cos(x - v.phase), phase=0.0)
    poly = field.running([p1, p3, p5], root=0)         one curve for all degrees: the knob d = 1.3 is "0,3 of the way from p3 to p5" (`grow`)
    row = Row((1, 3, 5), "(x)=", ("x", r"-\\frac{x^3}{3!}", ...))   the polynomial as a formula: set once at full length, terms fade in
    scene.go(field.to(WIDE), {poly.k.d: 2}, row.to(5, 3), t=1.3)    one play from dictionaries {tracker: value}

Every curve is cut exactly where it leaves the window (`cut`, `arm`): no flat ends, nothing squeezed. Everything that moves is drawn by a
function of trackers ("knobs") into fixed shapes that get new points every frame; nothing is swapped while an animation runs
(_learnings/2026-12-22-2001). The shapes, the glow and `go` follow scenes/typical_stage.py of the information theory videos.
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


def pulse(v=1.0, a=0.0, b=1.0):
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
        s["num"].put(Digits.text(f"{get():.{digits}f}".replace(".", ","), x, base, size)[0], fill=(color, v.a))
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

    def band(self, y, x0=0.0, color=BLUE, strength=0.13):
        """The strip between -y and y from x0 to the right edge of the window."""
        def draw(s, v):
            r = self.now()[1]
            a, lo, hi = float(self.X(x0)), float(self.Y(-y)), float(self.Y(y))
            s["band"].put(corners([[a, lo], [r, lo], [r, hi], [a, hi], [a, lo]]), fill=(color, strength * v.a))
        return Drawn(draw, shapes=("band",), watch=self.now)

    def walk(self, values, color=ORANGE):
        """The values number 1, 2, 3, ... as points (n, value) joined by lines; the knob m says how far the walk has come."""
        p = np.column_stack([np.arange(1, len(values) + 1), values]).astype(float)

        def draw(s, v):
            i = int(min(max(v.m, 1.0), len(p)))
            q = p[:i]
            if i < len(p) and v.m > i:
                q = np.vstack([q, p[i - 1] + (v.m - i) * (p[i] - p[i - 1])])
            xy = self.at(q[:, 0], q[:, 1])
            s["line"].put(corners(xy) if len(xy) > 1 else NOTHING, color, 3.6, v.a, glow=0.4)
            dots = self.at(p[:i, 0], p[:i, 1])
            s["dots"].put(discs(dots[:, 0], dots[:, 1], 0.07), fill=(color, v.a))
        return Drawn(draw, shapes=("dots",), glows=("line",), watch=self.now, m=1.0)

    # ---------- the flag of the high point

    def flag(self, x, top=1.55):
        """The flag stands at the first x > 0 where the error reaches the tolerance: pole, cloth, its number, and a quiet strip along the
        axis from 0 to it. The knob `up` raises it, `say` is the number (it stays the old one while the flag glides)."""
        def draw(s, v):
            X, y0 = float(self.X(v.x)), float(self.Y(0))
            h = mix(y0, float(self.Y(top)), v.up)
            s["strip"].put(strokes([[float(self.X(0)), y0]], [[X, y0]]), stroke=(ORANGE, 15, 0.26 * v.a * v.up))
            s["pole"].put(strokes([[X, y0]], [[X, h]]), stroke=(INK, 3.4, v.a))
            k = 1 + 0.35 * v.big
            s["cloth"].put(corners([[X, h], [X + 0.36 * k, h - 0.13 * k], [X, h - 0.26 * k], [X, h]]), fill=(INK, v.a * v.up))
            text = f"{v.say:.2f}".replace(".", ",")
            wide = Digits.text(text, 0, 0, 30)[1]
            seen = v.num * v.a * max(0.0, 2 * v.up - 1)
            s["back"].put(corners([[X - wide / 2 - 0.2, h + 0.06], [X + wide / 2 + 0.2, h + 0.06], [X + wide / 2 + 0.2, h + 0.4], [X - wide / 2 - 0.2, h + 0.4],
                                   [X - wide / 2 - 0.2, h + 0.06]]), fill=(BG, 0.85 * seen))
            s["num"].put(Digits.text(text, X - wide / 2 + 0.12, h + 0.14, 30)[0], fill=(INK, seen))
            s["sign"].put(corners([[X - wide / 2 - 0.13 + 0.17 * q, h + 0.25 + 0.022 * np.sin(TAU * q)] for q in np.linspace(0, 1, 13)]), stroke=(INK, 2.0, v.num * v.a))
            s["sign2"].put(corners([[X - wide / 2 - 0.13 + 0.17 * q, h + 0.18 + 0.022 * np.sin(TAU * q)] for q in np.linspace(0, 1, 13)]), stroke=(INK, 2.0, v.num * v.a))
        return Drawn(draw, shapes=("strip", "pole", "cloth", "back", "num", "sign", "sign2"), watch=self.now, x=x, say=x, up=0.0, big=0.0, num=1.0)

    def places(self, xs):
        """Where the flag has been: short INK ticks on the axis; the knob k is how many of them are there."""
        def draw(s, v):
            y0 = float(self.Y(0))
            q = [float(self.X(x)) for i, x in enumerate(xs) if v.k > i + 0.5]
            s["marks"].put(strokes([[a, y0 - 0.13] for a in q], [[a, y0 + 0.13] for a in q]) if q else NOTHING, stroke=(INK, 3.4, 0.85 * v.a))
        return Drawn(draw, shapes=("marks",), watch=self.now, k=0.0)

    # ---------- a glass over one point

    def lens(self, x0, upper, lower, at, r=0.92, zoom=76.0):
        """A round glass over the graphs at x0, `zoom` screen units for 1: there the gap between them can be seen. The knob u opens it."""
        mid = 0.5 * (upper(x0) + lower(x0))
        at = np.asarray(at, float)

        def inside(f, c, q):
            t = np.linspace(-q, q, 90)
            p = np.column_stack([t, (f(x0 + t / zoom) - mid) * zoom])
            p = p[np.hypot(p[:, 0], p[:, 1]) < q - 0.02]
            return corners(c + p) if len(p) > 1 else NOTHING

        def draw(s, v):
            p = self.at(x0, mid)
            c, q = mix(p, at, v.u), r * v.u
            s["spot"].put(discs(p[0], p[1], 0.13), stroke=(INK, 2.2, v.a))
            way = at - p
            way = way / np.linalg.norm(way)
            s["ray"].put(strokes([p + 0.13 * way], [c - q * way]) if v.u > 0.3 else NOTHING, stroke=(INK, 1.8, 0.7 * v.a))
            s["glass"].put(discs(c[0], c[1], q), fill=(BG, v.a), stroke=(INK, 3.0, v.a))
            if q < 0.1:
                for name in ("up", "low", "gap", "dots"):
                    s[name].clear()
                return
            s["up"].put(inside(upper, c, q), BLUE, 5.0, v.a, glow=0.4)
            s["low"].put(inside(lower, c, q), ORANGE, 5.0, v.a, glow=0.4)
            h = min(0.5 * (upper(x0) - lower(x0)) * zoom, 0.8 * q)
            s["gap"].put(strokes([c - [0, h]], [c + [0, h]]), RED, 6.0, v.a, glow=0.7 + v.lit)
            s["dots"].put(discs([c[0], c[0]], [c[1] + h, c[1] - h], 0.065), fill=(INK, v.a))
        return Drawn(draw, shapes=("spot", "ray", "glass", "dots"), glows=("up", "low", "gap"), watch=self.now, u=0.0, lit=0.0)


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


# ---------------------------------------------------------------- things that belong to no plot

KEYS = ("7", "8", "9", r"\div", "4", "5", "6", r"\times", "1", "2", "3", "-", "0", ",", "=", "+")


def calculator(x, y, w=2.9, h=4.9):
    """A calculator: (case with display, the keys that will go dark, the two that stay, the middle of the display)."""
    case = VGroup(frame(x - w / 2, x + w / 2, y - h / 2, y + h / 2, INK, 3, 0.25, fill=0.04),
                  frame(x - w / 2 + 0.2, x + w / 2 - 0.2, y + h / 2 - 1.35, y + h / 2 - 0.22, MUTED, 2.2, 0.1))
    other, stay = VGroup(), VGroup()
    step = (w - 0.4) / 4
    for i, s in enumerate(KEYS):
        cx, cy = x - w / 2 + 0.2 + (i % 4 + 0.5) * step, y + h / 2 - 1.95 - (i // 4) * 0.78
        key = VGroup(frame(cx - 0.26, cx + 0.26, cy - 0.29, cy + 0.29, INK, 2.2, 0.08), tex(s, 32).move_to([cx, cy, 0]))
        (stay if s in ("+", r"\times") else other).add(key)
    return Shown(case), Shown(other), [Shown(k) for k in stay], (x, y + h / 2 - 0.785)


def growing_bars(sizes, first, box, color=ORANGE):
    """Bars of the given sizes over a base line, box = (x0, x1, y0, y1) with the largest one filling its height; the knob m is the
    number of the last bar that stands."""
    x0, x1, y0, y1 = box
    n = len(sizes)
    step = (x1 - x0) / n
    top = max(sizes)

    def draw(s, v):
        s["base"].put(strokes([[x0 - 0.1, y0]], [[x1 + 0.1, y0]]), stroke=(MUTED, 2.4, 0.9 * v.a))
        out = []
        for i, q in enumerate(sizes):
            h = (y1 - y0) * q / top * float(np.clip(v.m - (first + i - 1), 0, 1))
            if h > 1e-3:
                a, b = x0 + (i + 0.16) * step, x0 + (i + 0.84) * step
                out.append(corners([[a, y0], [b, y0], [b, y0 + h], [a, y0 + h], [a, y0]]))
        s["bars"].put(np.vstack(out) if out else NOTHING, fill=(color, 0.9 * v.a))
    return Drawn(draw, shapes=("bars", "base"), m=float(first - 1)), [x0 + (i + 0.5) * step for i in range(n)]


# ---------------------------------------------------------------- the scene base

class TaylorBase(NarratedScene, HouseScene):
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

    def swell(self, *mobs, s=1.14, left=False):
        """A swell and back of things that stand still (whole Shown objects, never a part of one); `left`: the left edge stays (beside a bracket)."""
        return [m.animate(rate_func=there_and_back).scale(s, **({"about_point": m.get_left()} if left else {})) for m in mobs]

    def cascade(self, *mobs, s=1.2, width=0.4):
        """One swell after the other, each over the share `width` of the play."""
        step = (1 - width) / max(1, len(mobs) - 1)
        return [m.animate(rate_func=squish_rate_func(there_and_back, i * step, i * step + width)).scale(s) for i, m in enumerate(mobs)]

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
