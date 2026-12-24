"""Drawing layer of the video about rearranging a series (scenes/ma_rearrange_narrated.py). No Armenian text here.

    walk = Walk(terms, cx=0.8, c=1.5, unit=4.2, goal=1.5)      number line, point, one row for every step, all from one number walk.k.n
    supply = Supplies(walk, plus, minus)                       the two queues of tiles; a slow step is the front tile that flies into its row
    chips = Chips([("1", BLUE), ...])                          numbers in small frames that change places
    scene.go({walk.k.n: 5}, t=3, rate=linear)                  one play from a dictionary {tracker: value}

**The walk leaves its steps behind:** step i is a bar in row i under the number line, from the old partial sum to the new one. When the
rows no longer fit they move together by themselves, so the whole walk is always in view and closes like a funnel on its limit.

Everything that moves is drawn by a function of trackers ("knobs") into fixed shapes that get new points every frame; nothing is
swapped while an animation runs (_learnings/2026-12-22-2001). The shapes, the glow and `go` follow scenes/ma_lagrange_stage.py, so that
the videos of the series look alike. Exact values: math_analysis/active_videos/rearrange/check_numbers.py.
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
PANEL, PAUSE_Y, RING_X = 2.45, -2.10, 6.60                 # the pause sign and its ring: the place in scenes/skew_lines_narrated.py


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


def boxes(x0, x1, y0, y1):
    """Closed rectangles as one path; the arguments are numbers or arrays."""
    x0, x1, y0, y1 = np.broadcast_arrays(*(np.atleast_1d(np.asarray(v, float)) for v in (x0, x1, y0, y1)))
    if not len(x0):
        return NOTHING
    p = np.stack([np.stack([x0, y0], 1), np.stack([x1, y0], 1), np.stack([x1, y1], 1), np.stack([x0, y1], 1), np.stack([x0, y0], 1)], 1)
    p = np.concatenate([p, np.zeros((*p.shape[:2], 1))], axis=2)
    a, b = p[:, :-1], p[:, 1:]
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=2).reshape(-1, 3)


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


def join(*p):
    p = [q for q in p if len(q)]
    return np.vstack(p) if p else NOTHING


def span(a, b, y, tick=0.10):
    """A measuring bracket: a horizontal line with two end strokes."""
    return join(strokes([[a, y]], [[b, y]]), strokes([[a, y - tick], [b, y - tick]], [[a, y + tick], [b, y + tick]]))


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
    """Static things whose opacity follows the tracker `op`."""

    def __init__(self, *mobs, at=0.0):
        super().__init__(*mobs)
        self.op = ValueTracker(at)
        self.op.owner = self
        self.base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in self.get_family() if len(m.points)]
        self.last = None
        self.add_updater(Shown.follow)
        self.follow()

    def follow(self):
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


def clip01(u):
    return float(min(1.0, max(0.0, u)))


def ease(u):
    u = clip01(u)
    return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- words and formulas

def tex(s, size=36, color=INK):
    return MathTex(s, font_size=size, color=color)


def parts(*items, size=36):
    """A formula from (tex, colour) pairs."""
    m = MathTex(*[t for t, _ in items], font_size=size)
    for piece, (_, c) in zip(m, items):
        piece.set_color(c)
    return m


def series(*fractions, size=40, tail=r"+\cdots"):
    """The sum of the fractions (strings with their signs: "1", "-1/2", "+1/3"), each term in the colour of its sign."""
    items = []
    for s in fractions:
        neg = s[0] == "-"
        body = s.lstrip("+-")
        body = rf"\tfrac{{{body.split('/')[0]}}}{{{body.split('/')[1]}}}" if "/" in body else body
        items.append((("-" if neg else "+" if s[0] == "+" else "") + body, ORANGE if neg else BLUE))
    if tail:
        items.append((tail, INK))
    return parts(*items, size=size)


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


def left_at(mob, x, y, width=None):
    if width:
        fit(mob, width)
    return mob.move_to([x, y, 0], aligned_edge=LEFT)


def cross_at(x, y, r=0.17, width=6, color=INK):
    """INK, not RED: red is the distance to the wanted number in this video."""
    m = VMobject(stroke_color=color, stroke_width=width, cap_style=CapStyleType.ROUND)
    m.points = strokes([[-r, -r], [-r, r]], [[r, r], [r, -r]])
    return m.shift([x, y, 0])


def check_at(x, y, size=42, color=INK):
    return tex(r"\checkmark", size, color).move_to([x, y, 0])


def frame(x0, x1, y0, y1, color=INK, width=2.2, radius=0.12, fill=0.0):
    r = RoundedRectangle(corner_radius=radius, width=x1 - x0, height=y1 - y0).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    return VMobject(stroke_color=color, stroke_width=width, fill_color=color, fill_opacity=fill).set_points(r.points)


def around(mob, pad=0.15, **kw):
    return frame(mob.get_left()[0] - pad, mob.get_right()[0] + pad, mob.get_bottom()[1] - pad, mob.get_top()[1] + pad, **kw)


def path(points, color=INK, width=3.0, opacity=1.0, fill=None):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    m.points = points
    if fill:
        m.set_fill(fill[0], opacity=fill[1])
    return m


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


class Live(VGroup):
    """`A'_n ≈ 1,333`: a running value get() with its left edge at x, `count` gives the running index. The sign is = when the value is exact
    with the places shown, otherwise ≈."""

    def __init__(self, get, x, y, digits=3, size=40, color=INK, count=None, name="A'"):
        super().__init__()
        self.get, self.count, self.digits, self.size, self.color = get, count, digits, size, color
        self.op = ValueTracker(0.0)
        self.op.owner = self
        self.head = left_at(tex(name, size, color), x, y)
        self.base = self.head.get_bottom()[1]
        self.sub_x = self.head.get_right()[0] + 0.03
        x = self.sub_x + (0.46 if count else 0.12)
        self.signs = [tex(t, size, color) for t in (r"\approx", "=")]
        wide = max(m.width for m in self.signs)
        for m in self.signs:
            m.move_to([x + wide / 2, y - 0.02, 0])
        self.x = x + wide + 0.14
        self.num, self.sub = Shape(), Shape()
        self.add(self.head, *self.signs, self.num, self.sub)
        self.add_updater(Live.follow)
        self.follow()

    def follow(self):
        a = self.op.get_value()
        value = float(self.get())
        exact = abs(value * 1000 - round(value * 1000)) < 1e-6
        text = f"{value:.{self.digits}f}"
        if exact:
            text = text.rstrip("0").rstrip(".")
        self.head.set_opacity(a)
        self.signs[0].set_opacity(0.0 if exact else a)
        self.signs[1].set_opacity(a if exact else 0.0)
        self.num.put(Digits.text(text.replace(".", ","), self.x, self.base, self.size)[0], fill=(self.color, a))
        if self.count:
            self.sub.put(Digits.text(str(int(self.count())), self.sub_x, self.base - 0.09, 0.62 * self.size)[0], fill=(self.color, a))


# ---------------------------------------------------------------- the walk

class Walk(VGroup):
    """The number line with the point, and one row per step under it; everything follows from the step count `k.n` (a real number: the
    fraction is the share of the step that is being made).

    X(v) = cx + unit (v - c). Knobs: n; unit, c; first, last (rows in view); dy (largest distance of the rows); rows, names, point, plumb,
    goal, far (RED distance to the goal), env / envl (lines through the right / left ends), rings (crossings), eps (strip), focus with
    f0, f1 (rows outside turn dim), fly (1: a step is a tile that comes from its supply)."""

    def __init__(self, terms, cx=-5.5, c=0.0, unit=7.0, y=2.35, goal=None, goal_tex=None, ticks=(), left=-6.0, right=2.15, floor=-3.6, dy=0.45,
                 names=0, name_x=-6.35, tall=0.20, name_from=0.27, eps=0.1, eps_from=33, axis=(0.0, None), fmt=None, first_gap=0.45, name_size=30, goal_size=42,
                 goal_low=None, r=0.095, **start):
        super().__init__()
        self.terms = np.array([float(t) for t in terms])
        self.s_ = np.concatenate([[0.0], np.cumsum(self.terms)])
        self.cx, self.y, self.goal, self.box = cx, y, goal, (left, right, floor)
        self.name_from = name_from
        self.eps, self.eps_from, self.axis, self.gap, self.r = eps, eps_from, axis, first_gap, r
        self.goal_low, self.name_x = goal_low, name_x
        self.supply = None
        self.op = ValueTracker(0.0)
        self.op.owner = self
        knobs = dict(n=0.0, unit=unit, c=c, first=1.0, last=1e6, dy=dy, rows=1.0, names=1.0, point=1.0, plumb=1.0, goal=0.0, far=0.0, env=0.0, envl=0.0,
                     rings=0.0, eps=0.0, focus=0.0, f0=1.0, f1=1.0, fly=0.0, big=0.0, line=1.0, tall=tall)
        self.k = SimpleNamespace(**{name: ValueTracker(float(start.get(name, v))) for name, v in knobs.items()})
        self.s = {}
        for name, kind in (("strip", Shape), ("edge", Shape), ("links", Shape), ("outB", Shape), ("outO", Shape), ("halfB", Shape), ("halfO", Shape),
                           ("B", Shape), ("O", Shape), ("goal", Shape), ("envB", Glow), ("envO", Glow), ("rings", Shape), ("axis", Shape),
                           ("plumb", Shape), ("far", Glow), ("tile", Shape), ("dot", GlowDot)):
            self.s[name] = kind()
            self.add(self.s[name])
        self.ticks = [(v, tex(t, 30, MUTED)) for v, t in ticks]
        self.goal_name = tex(goal_tex, goal_size, INK) if goal_tex else None
        self.names = [tex(fmt(i) if fmt else self.plain(i), name_size, BLUE if self.terms[i] > 0 else ORANGE) for i in range(names)]
        self.add(*[m for _, m in self.ticks], *self.names)
        if self.goal_name:
            self.add(self.goal_name)
        if goal is not None:
            side = self.s_ > goal + 1e-12
            self.crossed = np.array([i for i in range(1, len(self.s_)) if side[i] != side[i - 1]])
        self.add_updater(Walk.follow)
        self.follow()

    def plain(self, i):
        q = round(1 / abs(self.terms[i]))
        return ("+" if self.terms[i] > 0 else "-") + ("1" if q == 1 else f"1/{q}")

    # ---------- the state

    def X(self, v):
        return self.cx + self.k.unit.get_value() * (np.asarray(v, float) - self.k.c.get_value())

    def shares(self, n=None):
        """(steps done, share of the flight, share of the walk) of the step count n."""
        n = self.k.n.get_value() if n is None else n
        m = min(int(np.floor(n + 1e-9)), len(self.terms))
        f = 0.0 if m == len(self.terms) else max(0.0, n - m)
        if self.k.fly.get_value() > 0.5:
            return m, ease(f / 0.52), ease((f - 0.42) / 0.58)
        return m, ease(f), ease(f)

    def now(self):
        """The partial sum at which the point stands."""
        m, _, w = self.shares()
        return self.s_[m] + (self.terms[m] * w if m < len(self.terms) else 0.0)

    def count(self):
        m, _, w = self.shares()
        return m + (w > 0.5)

    def pitch(self):
        k = self.k
        rows = min(k.n.get_value() + 1, k.last.get_value()) - k.first.get_value() + 1             # one row to spare: no jump when a step begins
        return min(k.dy.get_value(), (self.y - self.gap - self.box[2]) / max(rows - 0.5, 0.5))

    def row(self, i):
        """The height of row i (1, 2, ...)."""
        return self.y - self.gap - (np.asarray(i, float) - self.k.first.get_value()) * self.pitch()

    def at(self, i):
        """The end of row i on the screen."""
        return np.array([float(self.X(self.s_[i])), float(self.row(i))])

    # ---------- drawing

    def follow(self):
        a = self.op.get_value()
        if a < 0.004:
            for m in self.s.values():
                m.clear()
            for m in [t for _, t in self.ticks] + self.names + ([self.goal_name] if self.goal_name else []):
                m.set_opacity(0.0)
            return
        v = SimpleNamespace(**{n: t.get_value() for n, t in vars(self.k).items()})
        s, (left, right, floor), y = self.s, self.box, self.y
        m, fly, w = self.shares()
        here = float(self.X(self.now()))
        dy = self.pitch()
        h = min(v.tall, 0.62 * dy)

        # the line with its ticks
        x0 = float(np.clip(self.X(self.axis[0]), left, right))
        s["axis"].put(join(arrow([x0 - 0.10, y], [right, y], 0.14),
                           *[strokes([[float(self.X(q)), y - 0.07]], [[float(self.X(q)), y + 0.07]]) for q, _ in self.ticks if left - 0.01 <= self.X(q) <= right]),
                      stroke=(MUTED, 2.4, 0.9 * a * v.line))
        for q, mob in self.ticks:
            x = float(self.X(q))
            inside = clip01((x - left) / 0.3 + 1) * clip01((right - 0.15 - x) / 0.2)
            mob.move_to([float(np.clip(x, left, right)), y + 0.38, 0])
            mob.set_opacity(a * inside * v.line)

        # rows
        i = np.arange(1, m + 1)
        yi = self.row(i)
        alpha = np.clip(1 - (v.first - i), 0, 1) * np.clip(v.last + 1 - i, 0, 1)
        lo, hi = np.minimum(self.X(self.s_[i - 1]), self.X(self.s_[i])), np.maximum(self.X(self.s_[i - 1]), self.X(self.s_[i]))
        ok = (hi > left) & (lo < right) & (alpha > 0.01)
        lo, hi = np.maximum(lo, left), np.minimum(hi, right)
        plus = self.terms[i - 1] > 0
        out = (i < v.f0 - 0.5) | (i > v.f1 + 0.5) if v.focus > 0.01 else np.zeros(m, bool)
        for tag, color, sign in (("B", BLUE, plus), ("O", ORANGE, ~plus)):
            full, half = ok & sign & (alpha > 0.99), ok & sign & (alpha <= 0.99)
            for name, pick, o in ((tag, full & ~out, 1.0), ("out" + tag, full & out, 1 - 0.76 * v.focus),
                                  ("half" + tag, half, float(alpha[half].mean()) if half.any() else 0.0)):
                s[name].put(boxes(lo[pick], hi[pick], yi[pick] - h / 2, yi[pick] + h / 2), fill=(color, 0.94 * o * a * v.rows))
        # the thin line from the end of a row down to the next one
        j = np.arange(0, m)
        x = self.X(self.s_[j])
        top = np.where(j == 0, y, self.row(np.maximum(j, 1)) - h / 2)
        show = (x > left) & (x < right) & (j + 1 >= v.first) & (j + 1 <= v.last + 0.01) & (j >= np.where(v.first > 1, v.first, 0))
        s["links"].put(strokes(np.stack([x[show], top[show]], 1), np.stack([x[show], self.row(j[show] + 1) + h / 2], 1)) if show.any() else NOTHING,
                       stroke=(INK, 1.8, 0.55 * a * v.rows))

        # the step that is being made
        if m < len(self.terms) and (fly > 0 or w > 0):
            t, tone = self.terms[m], BLUE if self.terms[m] > 0 else ORANGE
            a0, a1 = float(self.X(self.s_[m])), float(self.X(self.s_[m + 1]))
            ry = float(self.row(m + 1))
            if v.fly > 0.5 and self.supply is not None:
                fx0, fx1, fy, fh = self.supply.front(t)
                q0, q1 = min(a0, a1), max(a0, a1)
                bx = [fx0 + (q0 - fx0) * fly, fx1 + (q1 - fx1) * fly]
                by, bh = fy + (ry - fy) * fly + 0.5 * np.sin(np.pi * fly), fh + (h - fh) * fly
                s["tile"].put(boxes(bx[0], bx[1], by - bh / 2, by + bh / 2), fill=(tone, 0.94 * a * v.rows))
            else:
                b = a0 + (a1 - a0) * w
                s["tile"].put(boxes(np.clip(min(a0, b), left, right), np.clip(max(a0, b), left, right), ry - h / 2, ry + h / 2), fill=(tone, 0.94 * a * v.rows))
        else:
            s["tile"].clear()

        # the names of the terms at the left end of the rows
        room = clip01((dy - self.name_from) / 0.05)
        for q, mob in enumerate(self.names):
            r = q + 1
            seen = r <= m or (r == m + 1 and fly > 0.5)
            fade = float(np.clip(1 - (v.first - r), 0, 1) * np.clip(v.last + 1 - r, 0, 1))
            mob.set_opacity(a * v.names * room * fade * seen * (1 - 0.76 * v.focus * (r < v.f0 - 0.5 or r > v.f1 + 0.5)))
            if seen and fade > 0.01:                                             # rows out of view keep their names where they were
                mob.move_to([self.name_x, float(self.row(r)), 0])

        # the wanted number or the limit
        if self.goal is not None:
            g = float(self.X(self.goal))
            low = self.goal_low if self.goal_low is not None else floor + 0.05
            s["goal"].put(dashes([g, y + 0.12], [g, low], 0.13, 0.10) if left < g < right else NOTHING, stroke=(INK, 2.6, 0.95 * a * v.goal))
            if self.goal_name:
                self.goal_name.move_to([g, y + 0.24 + self.goal_name.height / 2, 0])
                self.goal_name.set_opacity(a * v.goal)
            s["far"].put(strokes([[g, y]], [[here, y]]) if v.far > 0.01 and abs(here - g) > 0.004 else NOTHING, RED, 8, a * v.far, glow=0.8)
            if v.rings > 0.01:
                c = self.crossed[(self.crossed <= m) & (self.crossed >= v.first)]
                s["rings"].put(discs(np.full(len(c), g), self.row(c), min(0.13, 0.75 * dy)) if len(c) else NOTHING, stroke=(INK, 2.6, a * v.rings))
            else:
                s["rings"].clear()
            if v.eps > 0.01:
                e0, e1 = float(self.X(self.goal - self.eps)), float(self.X(self.goal + self.eps))
                top_ = float(self.row(self.eps_from)) + dy / 2
                s["strip"].put(boxes(e0, e1, floor, top_), fill=(INK, 0.13 * a * v.eps))
                s["edge"].put(join(strokes([[e0, floor], [e1, floor]], [[e0, top_], [e1, top_]]), strokes([[e0 - 0.25, top_]], [[e1 + 0.25, top_]])),
                              stroke=(INK, 2.4, 0.9 * a * v.eps))
            else:
                s["strip"].clear()
                s["edge"].clear()

        for name, knob, color, pick in (("envB", v.env, BLUE, 1), ("envO", v.envl, ORANGE, 0)):
            r = np.arange(1 if pick else 2, m + 1, 2)
            s[name].put(corners(np.stack([self.X(self.s_[r]), self.row(r)], 1)) if knob > 0.01 and len(r) > 1 else NOTHING, color, 3.4, a * knob, glow=0.8)

        s["plumb"].put(dashes([here, y - 0.12], [here, float(self.row(m + (w > 0))) + h / 2 + 0.02], 0.05, 0.07) if v.plumb > 0.01 and m + (w > 0) > 0 and left < here < right
                       else NOTHING, stroke=(INK, 1.8, 0.45 * a * v.plumb))
        s["dot"].put(here, y, self.r * (1 + 0.5 * v.big), INK, a * v.point * (left - 0.02 <= here <= right), glow=1 + 0.9 * v.big)


class Supplies(VGroup):
    """The two queues of tiles in the scale of the walk's number line; how many are used follows from the walk's step count."""

    def __init__(self, walk, plus, minus, x=PANEL + 0.10, ys=(1.36, -0.34), pitch=0.40, show=3, unit=None, tall=0.24, names=None, size=30, count=(14, 6), wide=2.4):
        super().__init__()
        self.walk, self.sizes = walk, (np.array([float(q) for q in plus]), np.array([float(q) for q in minus]))
        self.x, self.ys, self.pitch, self.rows, self.tall = x, ys, pitch, show, tall
        self.unit = unit or walk.k.unit.get_value()
        walk.supply = self
        self.op = ValueTracker(0.0)
        self.op.owner = self
        self.k = SimpleNamespace(skip=ValueTracker(0.0), lit=ValueTracker(0.0), wait=ValueTracker(0.0), a0=ValueTracker(1.0), a1=ValueTracker(1.0))
        self.used = [np.concatenate([[0], np.cumsum(walk.terms > 0)]), np.concatenate([[0], np.cumsum(walk.terms < 0)])]
        self.s = {}
        for name in ("B", "O", "Bx", "Ox", "By", "Oy", "more"):
            self.s[name] = Shape()
            self.add(self.s[name])
        self.names = []
        for side, color in ((0, BLUE), (1, ORANGE)):
            row = []
            for q in range(count[side]):
                size_ = self.sizes[side][q]
                text = (names or {}).get((side, q)) or ("1" if abs(size_ - 1) < 1e-9 else f"1/{round(1 / size_)}")
                inside = size_ * self.unit > wide
                m = tex(text, size, BG if inside else color)
                m.inside = inside
                row.append(m)
                self.add(m)
            self.names.append(row)
        self.add_updater(Supplies.follow)
        self.follow()

    def taken(self, side):
        """How many tiles have left the queue (a real number while one is leaving)."""
        m, fly, w = self.walk.shares()
        n = float(self.used[side][m])
        if m < len(self.walk.terms) and (self.walk.terms[m] > 0) == (side == 0):
            n += ease((fly if self.walk.k.fly.get_value() > 0.5 else w) * 1.0)
        return n + self.k.skip.get_value()

    def front(self, term):
        """The box of the tile that is flying, at its place in the queue: x0, x1, y, height."""
        side = 0 if term > 0 else 1
        return self.x, self.x + abs(term) * self.unit, self.ys[side], self.tall

    def follow(self):
        a = self.op.get_value()
        if a < 0.004:
            for m in self.s.values():
                m.clear()
            for m in self.names[0] + self.names[1]:
                m.set_opacity(0.0)
            return
        m, fly, w = self.walk.shares()
        flying = self.walk.k.fly.get_value() > 0.5 and m < len(self.walk.terms) and fly > 0
        dots = []
        for side, tag, color in ((0, "B", BLUE), (1, "O", ORANGE)):
            strength = a * (self.k.a0 if side == 0 else self.k.a1).get_value()
            taken = self.taken(side)
            gone = int(np.floor(taken + 1e-9))
            leaving = side == (0 if m < len(self.walk.terms) and self.walk.terms[m] > 0 else 1) and flying
            j = np.arange(gone, min(gone + self.rows + 2, len(self.sizes[side])))
            slot = j - taken
            alpha = np.clip(self.rows - slot, 0, 1) * np.clip(1 + slot, 0, 1)
            if leaving and len(j) and slot[0] < 0:
                alpha[0] = 0.0                                                   # the walk draws it on its way
            y = self.ys[side] - np.maximum(slot, 0) * self.pitch
            x1 = self.x + self.sizes[side][j] * self.unit
            t = self.tall / 2 * (1 + 0.45 * self.k.lit.get_value() * (np.abs(slot) < 0.5))
            full = alpha > 0.99
            s = self.s
            s[tag].put(boxes(np.full(full.sum(), self.x), x1[full], (y - t)[full], (y + t)[full]) if full.any() else NOTHING, fill=(color, 0.94 * strength))
            part = [q for q in range(len(j)) if 0.01 < alpha[q] <= 0.99]
            for name, q in zip((tag + "x", tag + "y"), part + [None, None]):
                s[name].put(boxes(self.x, x1[q], y[q] - t[q], y[q] + t[q]) if q is not None else NOTHING, fill=(color, 0.94 * strength * alpha[q] if q is not None else 0))
            for q, mob in enumerate(self.names[side]):
                if gone <= q < gone + len(j):
                    r = q - gone
                    if mob.inside:
                        mob.move_to([(self.x + x1[r]) / 2, y[r], 0])
                    else:
                        mob.move_to([x1[r] + 0.14 + mob.width / 2, y[r], 0])
                    mob.set_opacity(strength * alpha[r])
                else:
                    mob.set_opacity(0.0)
            if strength > 0.3:
                dots += [[self.x + 0.10, self.ys[side] - self.rows * self.pitch + 0.14 - 0.10 * q] for q in range(3)]
        dots = np.array(dots)
        self.s["more"].put(discs(dots[:, 0], dots[:, 1], 0.026) if len(dots) else NOTHING, fill=(MUTED, a))


# ---------------------------------------------------------------- numbers in small frames that change places

class Chips(VGroup):
    """Numbers in small frames. Every chip has four trackers: x, y, s (size), a (opacity)."""

    def __init__(self, items, w=0.98, h=0.80, size=42, frames=True):
        super().__init__()
        self.op = ValueTracker(1.0)
        self.op.owner = self
        self.items, self.base = [], []
        for t, color in items:
            box = frame(-w / 2, w / 2, -h / 2, h / 2, color, 2.4, 0.13, fill=0.10)
            if not frames:
                box.set_stroke(width=0).set_fill(opacity=0)
            num = tex(t, size, color).move_to([0.0, 0, 0])
            g = VGroup(box, num)
            fam = [m for m in g.get_family() if len(m.points)]
            self.base.append([(m, m.points.copy(), m.get_fill_opacity(), m.get_stroke_opacity()) for m in fam])
            self.items.append(g)
            self.add(g)
        n = len(items)
        self.x, self.y = [ValueTracker(0.0) for _ in range(n)], [ValueTracker(0.0) for _ in range(n)]
        self.z, self.a = [ValueTracker(1.0) for _ in range(n)], [ValueTracker(0.0) for _ in range(n)]
        self.last = [None] * n
        self.add_updater(Chips.follow)
        self.follow()

    def follow(self):
        o = self.op.get_value()
        for i, parts_ in enumerate(self.base):
            state = (self.x[i].get_value(), self.y[i].get_value(), self.z[i].get_value(), self.a[i].get_value() * o)
            if state == self.last[i]:
                continue
            self.last[i] = state
            x, y, z, a = state
            for m, p, f, s in parts_:
                m.points = p * z + np.array([x, y, 0.0])
                m.set_fill(opacity=f * a)
                m.set_stroke(opacity=s * a)

    def put(self, i, x=None, y=None, s=None, a=None):
        """At once, without an animation."""
        for tr, v in zip((self.x[i], self.y[i], self.z[i], self.a[i]), (x, y, s, a)):
            if v is not None:
                tr.set_value(v)

    def to(self, i, x=None, y=None, s=None, a=None, when=None):
        """The dictionary for go(); when=(from, to): the share of the play in which it happens."""
        out = {}
        for tr, v in zip((self.x[i], self.y[i], self.z[i], self.a[i]), (x, y, s, a)):
            if v is not None:
                out[tr] = win(v, *when) if when else v
        return out


def term_tex(q, sign=True):
    """The number ±1/q as a chip shows it."""
    return ("" if sign else "-") + ("1" if q == 1 else rf"\tfrac{{1}}{{{q}}}")


# ---------------------------------------------------------------- the scene base

class RearrangeBase(NarratedScene, HouseScene):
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
        return [m for m in self.mobjects if hasattr(m, "op") and m.op.get_value() > 0]

    def clear_all(self, t=0.6, keep=()):
        """Everything on the screen fades out, and the layers of the old picture go."""
        what = {m.op: 0.0 for m in self.shown() if m not in keep}
        if what:
            self.go(what, t=t)
        for m in [m for m in self.mobjects if hasattr(m, "op") and m not in keep]:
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

    def left(self, phrase, least=0.4, lead=0.3, cut=0.0):
        """Seconds until the voice reaches the phrase, minus `cut`, at least `least`."""
        rest = self.due(phrase, lead) - self.renderer.time - cut
        if rest < least:
            logger.warning(f"SHORT: {rest:.1f} s in {self._key} up to '{phrase}'")
        return max(least, rest)

    def finish_beat(self, hold=0.0):
        over = self.renderer.time - self._beat_end
        if over > 0.4:
            logger.warning(f"LATE: {self._key} runs {over:.1f} s over its clip")
        super().finish_beat()
        if hold:
            self.wait(hold)

    # ---------- the pause: the same place and the same look in every stop of the series

    def think(self, text, seconds):
        """The pause sign with its words; after the last syllable a ring beside it fills in `seconds`. Size, look and place are those of
        `task_ask` in scenes/skew_lines_narrated.py: keep this spot free on every question card."""
        stop = VGroup(pause_icon(INK), label(text, 26)).arrange(RIGHT, buff=0.25)
        left_at(stop, PANEL, PAUSE_Y, 3.7)
        sign = self.new(stop)

        def draw(s, v):
            t = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi * v.u, max(2, int(120 * v.u) + 2))
            s["ring"].put(corners(np.stack([RING_X + 0.28 * np.cos(t), PAUSE_Y + 0.28 * np.sin(t)], 1)) if v.u > 0.002 else NOTHING, stroke=(INK, 7, v.a))
        ring = Drawn(draw, shapes=("ring",), u=0.0)
        self.go(on(sign), t=0.5)
        self.finish_beat()
        ring.op.set_value(1.0)
        self.add(ring)
        self.go({ring.k.u: 1.0}, t=seconds, rate=linear)
        self.go(off(sign, ring), t=0.3)


__all__ = [n for n in dir() if not n.startswith("__")]
