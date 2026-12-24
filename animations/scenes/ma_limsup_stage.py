"""The stage of the video on the upper and lower limit (scenes/ma_limsup_narrated.py). No Armenian text here; it is in the scene file.

    plot = Plot(FIRST, unit=1.4)                terms of a sequence over n, curtain, ceiling, floor, the room between them, staircases
    level = Level(plot, 1.0, tex("1"))          a thin INK line at a height, with a name at its right end
    mark = Mark(plot, 4)                        the number N: a line between N and N + 1 and the pale region n > N
    scene.go({plot.k.e: 4.5}, t=1.5)            one play from a dictionary {tracker: value}

**The curtain** (the high point) is one tracker, plot.k.e, the edge in units of n: at 0.5 nothing is covered, at 4.5 the first four terms
are. Ceiling and floor are functions of it: when the edge has passed the dot of number n, the line goes from the exact bound of the terms
from n on to that of the terms from n + 1 on. So a term is always covered first and the line moves afterwards, at any speed.
k.lift and k.sink move ceiling and floor away from these heights (screen units), for their first arrival.

The exact bounds of the infinite tails come from the groups of a sequence (Seq), not from the 24 drawn terms; the numbers are checked in
math_analysis/active_videos/limsup/check_numbers.py. Fixed shapes get new points every frame, nothing is swapped while an animation runs
(_learnings/2026-12-22-2001). The drawing helpers (Shape, Glow, Shown, Drawn, go) follow ma_darboux_stage.py, so that the videos look alike.
"""
import sys
import weakref
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, CapStyleType, Circle, ManimColor, MathTex, RoundedRectangle, ValueTracker, VGroup, VMobject, config, linear, logger,
    smooth, squish_rate_func, there_and_back,
)
from manim.utils.rate_functions import ease_in_out_sine, ease_out_sine  # noqa: E402,F401

from _discrete import pause_icon  # noqa: E402
from _la3d import whole_frames  # noqa: E402
from _template import BG, BLUE, INK, MUTED, ORANGE, RED, HouseScene, fit, label  # noqa: E402,F401
from narration import NarratedScene  # noqa: E402

# ---------------------------------------------------------------- fixed places
X0, STEP = -6.30, 0.310                                   # n = 0 on the screen and the distance of two numbers
N = 24                                                    # terms in the picture
END = X0 + STEP * (N + 0.9)                               # right end of the plot
LOW, HIGH = -3.05, 3.35                                   # the window of the plot
YC = 0.12                                                 # the middle of the window: the value k.mid stands here
PANEL = 2.45                                              # left edge of everything on the right
PAUSE_Y = -2.1                                            # the pause sign: place and look of scenes/skew_lines_narrated.py
NOTHING_COVERED = 0.5


def mix(a, b, u):
    return a + (b - a) * u


def clip01(u):
    return np.clip(u, 0.0, 1.0)


def ease(u):
    u = clip01(u)
    return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- the sequences

class Seq:
    """x_n with its groups (residues of n, limit); in each group the terms are monotone, so the exact bounds of a tail are the first
    term or the limit of a group. `values` instead of a formula: a made-up sequence that goes on near its two limits."""

    def __init__(self, f=None, period=1, groups=(), values=None):
        self.f, self.period, self.groups, self.values = f, period, groups, values

    def __call__(self, n):
        return self.values[n - 1] if self.values is not None else self.f(n)

    def tail(self, n):
        if self.values is not None:
            return [*self.values[n - 1:], *[limit for _, limit in self.groups]]
        first = [next(self.f(k) for k in range(n, n + self.period + 1) if k % self.period in r) for r, _ in self.groups]
        return [*first, *[limit for _, limit in self.groups]]

    def sup(self, n):
        return max(self.tail(n))

    def inf(self, n):
        return min(self.tail(n))


FIRST = Seq(lambda n: (-1) ** n * (1 + 1 / n), 2, (((0,), 1.0), ((1,), -1.0)))
RISING = Seq(lambda n: 1 - 1 / n, 1, (((0,), 1.0),))
MEETING = Seq(lambda n: (-1) ** n / n, 2, (((0,), 0.0), ((1,), 0.0)))
THREE = Seq(lambda n: (0, 1, 0, -1)[n % 4] * (1 - 1 / n) + 1 / n, 4, (((1,), 1.0), ((0, 2), 0.0), ((3,), -1.0)))
C_UP, C_DOWN = 1.0, -1.05                                 # upper and lower limit of the made-up one (letters only on the screen)
ANY = Seq(groups=(((), C_UP), ((), C_DOWN)), values=(
    0.35, 1.92, -0.55, 1.12, 1.62, -1.72, 0.18, 1.38, -0.92, 0.94, 0.62, 1.22, -1.42, 1.15, -0.30, 0.90, 1.05, 0.40, 1.09, -1.22, 0.93, 1.03,
    -1.12, 0.98))


# ---------------------------------------------------------------- paths

def rgba(color, opacity):
    return np.array([[*ManimColor(color).to_rgb(), float(opacity)]])


def blend(c1, c2, u):
    a, b = ManimColor(c1).to_rgb(), ManimColor(c2).to_rgb()
    return ManimColor.from_rgb(tuple(a + (b - a) * clip01(u)))


def corners(p):
    """A path of straight segments through the points p (n, 2)."""
    p = np.column_stack([np.asarray(p, float), np.zeros(len(p))])
    a, b = p[:-1], p[1:]
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=1).reshape(-1, 3)


def boxes(x0, x1, y0, y1):
    """Closed rectangles as one path; the arguments are numbers or arrays."""
    x0, x1, y0, y1 = np.broadcast_arrays(*(np.atleast_1d(np.asarray(v, float)) for v in (x0, x1, y0, y1)))
    p = np.stack([np.stack([x0, y0], 1), np.stack([x1, y0], 1), np.stack([x1, y1], 1), np.stack([x0, y1], 1), np.stack([x0, y0], 1)], 1)
    p = np.concatenate([p, np.zeros((*p.shape[:2], 1))], axis=2)
    a, b = p[:, :-1], p[:, 1:]
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=2).reshape(-1, 3)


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


NOTHING = np.zeros((0, 3))


def join(*parts_):
    parts_ = [p for p in parts_ if len(p)]
    return np.vstack(parts_) if parts_ else NOTHING


def dashes(a, b, step=0.24, share=0.62):
    """A dashed segment from a to b; the pattern is fixed to b, so it does not run when a moves."""
    a, b = np.asarray(a, float)[:2], np.asarray(b, float)[:2]
    size = float(np.linalg.norm(b - a))
    if size < 1e-3:
        return NOTHING
    d = (b - a) / size
    ends = size - step * np.arange(int(size / step) + 1)
    starts = np.maximum(ends - share * step, 0.0)
    keep = ends - starts > 0.01
    return strokes(a + np.outer(starts[keep], d), a + np.outer(ends[keep], d))


def two_way(a, b, tip=0.12):
    """A double arrow; small distances get smaller tips, tiny ones none."""
    a, b = np.asarray(a, float)[:2], np.asarray(b, float)[:2]
    size = float(np.linalg.norm(b - a))
    if size < 0.02:
        return NOTHING
    d = (b - a) / size
    s = np.array([-d[1], d[0]])
    tip = min(tip, 0.42 * size)
    out = [strokes([a], [b])]
    for end, way in ((a, 1), (b, -1)):
        for side in (1, -1):
            out.append(strokes([end], [end + tip * (way * d + 0.55 * side * s)]))
    return join(*out)


def arrow(a, b, tip=0.13):
    """One arrow from a to b."""
    a, b = np.asarray(a, float)[:2], np.asarray(b, float)[:2]
    d = (b - a) / float(np.linalg.norm(b - a))
    s = np.array([-d[1], d[0]])
    return join(strokes([a], [b]), *[strokes([b], [b - tip * (d + 0.55 * side * s)]) for side in (1, -1)])


# ---------------------------------------------------------------- shapes that stay and get new points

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


KINDS = {"shapes": Shape, "glows": Glow, "dots": GlowDot}


# ---------------------------------------------------------------- things that show and hide by a tracker

class Shown(VGroup):
    """Static things whose opacity follows the tracker `op`."""

    def __init__(self, *mobs, at=0.0, z=6):
        super().__init__(*mobs)
        self.op = ValueTracker(at)
        self.op.owner = weakref.ref(self)
        self.base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in self.get_family() if len(m.points)]
        self.last = None
        self.set_z_index(z)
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
    """A picture drawn by a function of its trackers: draw(self.s, values) fills the shapes; `z` orders it among the others.
    `layers` is a list of (kind, name) or (kind, name, z) from the back to the front, kind "shapes", "glows" or "dots"."""

    def __init__(self, draw, layers, z=2, extra=(), layout_ok=True, **knobs):
        super().__init__()
        self.op = ValueTracker(0.0)
        self.op.owner = weakref.ref(self)
        self.k = SimpleNamespace(**{name: ValueTracker(v) for name, v in knobs.items()})
        self.s = {}
        for i, (kind, name, *own) in enumerate(layers):
            self.s[name] = KINDS[kind]()
            self.s[name].set_z_index(own[0] if own else z + 0.01 * i)
            self.add(self.s[name])
        self.extra = list(extra)                                     # names in the picture; draw() sets their place and opacity
        for m in self.extra:
            m.set_z_index(6)
            self.add(m)
        self.draw_ = draw
        self.layout_ok = layout_ok
        self.add_updater(Drawn.follow)
        self.follow()

    def follow(self):
        a = self.op.get_value()
        if a < 0.004:
            for m in self.s.values():
                m.clear()
            for m in self.extra:
                m.set_opacity(0.0)
            return
        self.draw_(self.s, SimpleNamespace(a=a, **{n: t.get_value() for n, t in vars(self.k).items()}))


def on(*mobs, a=1.0):
    return {m.op: a for m in mobs}


def off(*mobs):
    return {m.op: 0.0 for m in mobs}


def win(v, a, b, rate=smooth):
    """The target v, reached between the shares a and b of the play."""
    return (v, a, b, rate)


def tex(s, size=34, color=INK):
    return MathTex(s, font_size=size, color=color)


def parts(*items, size=34):
    """A formula from (tex, colour) pairs."""
    m = MathTex(*[t for t, _ in items], font_size=size)
    for piece, (_, c) in zip(m, items):
        piece.set_color(c)
    return m


def row(*mobs, buff=0.16):
    return VGroup(*mobs).arrange(RIGHT, buff=buff)


def lines(texts, size=26, color=INK, buff=0.12):
    return VGroup(*[label(t, size, color) if isinstance(t, str) else t for t in texts]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def frame(x0, x1, y0, y1, color=INK, width=2.0, radius=0.10, fill=0.0):
    """A frame as a plain path: the layout check then reports lines that cut a text, not everything inside the frame."""
    r = RoundedRectangle(corner_radius=radius, width=x1 - x0, height=y1 - y0).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    return VMobject(stroke_color=color, stroke_width=width, fill_color=color, fill_opacity=fill).set_points(r.points)


def around(mob, pad=0.12, **kw):
    return frame(mob.get_left()[0] - pad, mob.get_right()[0] + pad, mob.get_bottom()[1] - pad, mob.get_top()[1] + pad, **kw)


def still(points, fill=None, stroke=None):
    """A shape that never changes; fill (colour, opacity), stroke (colour, width)."""
    m = VMobject(stroke_width=0, fill_opacity=0)
    m.points = points
    if fill:
        m.set_fill(fill[0], opacity=fill[1])
    if stroke:
        m.set_stroke(stroke[0], width=stroke[1], opacity=1.0)
    return m


def cross(at, r=0.15, width=6):
    """INK, not RED: red is a term above the level in question."""
    m = VMobject(stroke_color=INK, stroke_width=width, cap_style=CapStyleType.ROUND)
    m.points = strokes([[-r, -r], [-r, r]], [[r, r], [r, -r]])
    return m.shift(np.array([*at[:2], 0.0]))


def strike(mob, width=5, pad=0.10):
    """One slanted stroke through a formula: it does not hold."""
    a, b = mob.get_corner(DOWN + LEFT)[:2] - pad, mob.get_corner(-DOWN + RIGHT)[:2] + pad
    return still(strokes([a], [b]), stroke=(INK, width))


def check(at, size=42):
    return tex(r"\checkmark", size, INK).move_to([*at[:2], 0])


# ---------------------------------------------------------------- the plot

class Plot(Drawn):
    """Terms of a sequence over n with curtain, ceiling and floor. Knobs (all trackers in self.k):

    view      mid, lnu (the logarithm of the unit): the value `mid` stands at YC
    terms     shown (how many are there, from the left), dots (their strength), s0, s1, s2 (strength of a group of terms, 1 is normal),
              l0, l1, l2 (glow of a group), wave (a pulse that runs from the left to the right, 0 to 1),
              red, level (terms above `level` turn RED), after (only those with a number above `after`)
    curtain   e (its edge), cloth (its strength)
    lines     top, bot (strength of ceiling and floor), lift, sink (distance from their place), room (the fill between them),
              stairs (strength of the two staircases over all n), share (how much of them is drawn), only (0: ceiling only, 1: both)
    axes      axes (strength), ones (strength of the second set of ticks), named (of all names on the axes)
    `group`   n -> 0, 1 or 2, by default even and odd numbers
    """
    R = 0.075
    SHINE = [(3.2 - 0.24 * i, 0.045) for i in range(9)]              # the light round a lit term: (size, strength) of each layer

    def __init__(self, seq, unit=1.4, mid=0.0, ticks=(), later=(), numbers=(5, 10, 15, 20), low_numbers=False, count=N, group=None, **start):
        self.seq, self.count, self.low_numbers = seq, count, low_numbers
        self.shining = [False] * count
        self.group = np.array([(group or (lambda n: n % 2))(n) for n in range(1, count + 1)])
        self.xs = np.array([seq(n) for n in range(1, count + 1)], float)
        self.tops = np.array([seq.sup(n) for n in range(1, count + 1)] + [seq.sup(count)], float)
        self.bots = np.array([seq.inf(n) for n in range(1, count + 1)] + [seq.inf(count)], float)
        self.ticks = [(v, tex(t, 28, MUTED), False) for v, t in ticks] + [(v, tex(t, 28, MUTED), True) for v, t in later]
        self.numbers = [(n, tex(str(n), 26, MUTED)) for n in numbers]
        self.n_name = tex("n", 32, MUTED)
        knobs = dict(mid=mid, lnu=np.log(unit), shown=count, dots=1.0, s0=1.0, s1=1.0, s2=1.0, l0=0.0, l1=0.0, l2=0.0, wave=0.0, red=0.0, level=9.0, after=0.0,
                     e=NOTHING_COVERED, cloth=0.0, top=0.0, bot=0.0, lift=0.0, sink=0.0, room=0.0, stairs=0.0, share=1.0, only=1.0, axes=1.0, ones=0.0, named=1.0)
        layers = [("shapes", "room", 0.4), ("shapes", "axes", 1.0), ("shapes", "folda", 2.0), ("shapes", "foldb", 2.01), ("shapes", "hem", 2.02),
                  ("glows", "stairt", 2.8), ("glows", "stairb", 2.81), ("glows", "floor", 3.5), ("glows", "ceiling", 3.6)]
        layers += [("shapes", f"g{n}_{i}", 3.7 + 0.005 * i) for i in range(len(self.SHINE)) for n in range(1, count + 1)]
        layers += [("shapes", f"d{n}", 3.8) for n in range(1, count + 1)]
        super().__init__(self.picture, layers, extra=[m for _, m, _ in self.ticks] + [m for _, m in self.numbers] + [self.n_name], **{**knobs, **start})

    # ---- places
    @staticmethod
    def x(n):
        return X0 + STEP * np.asarray(n, float)

    def y(self, v):
        return YC + np.exp(self.k.lnu.get_value()) * (np.asarray(v, float) - self.k.mid.get_value())

    def at(self, n):
        """The dot of number n on the screen."""
        return np.array([float(self.x(n)), float(self.y(self.seq(n))), 0.0])

    @staticmethod
    def step_at(v, e):
        """Between the bounds of the tails: the edge covers the dot of n at e = n, then the line moves."""
        n = int(np.floor(e + 0.5))
        i = min(max(n - 1, 0), len(v) - 2)
        return mix(v[i], v[i + 1], ease((e - n - 0.04) / 0.40))

    def ceiling_y(self):
        return float(self.y(self.step_at(self.tops, self.k.e.get_value()))) + self.k.lift.get_value()

    def floor_y(self):
        return float(self.y(self.step_at(self.bots, self.k.e.get_value()))) - self.k.sink.get_value()

    # ---- the picture
    def picture(self, s, v):
        x, y = self.x(np.arange(1, self.count + 1)), self.y(self.xs)
        inside = clip01((y - LOW + 0.10) / 0.10) * clip01((HIGH + 0.10 - y) / 0.10)
        base = float(np.clip(self.y(0.0), LOW, HIGH))
        o = v.a * v.axes
        s["axes"].put(join(strokes([[X0, base], [X0, LOW - 0.02]], [[END + 0.05, base], [X0, HIGH + 0.05]]),
                           *[strokes([[self.x(n), base - 0.06]], [[self.x(n), base + 0.06]]) for n, _ in self.numbers if v.named > 0.5],
                           *[strokes([[X0 - 0.07, self.y(q)]], [[X0 + 0.07, self.y(q)]]) for q, _, second in self.ticks
                             if LOW <= self.y(q) <= HIGH and (not second or v.ones > 0.5) and v.named > 0.5]), stroke=(MUTED, 2.2, o))
        for q, m, second in self.ticks:
            h = float(self.y(q))
            m.move_to([X0 - 0.14 - m.width / 2, float(np.clip(h, LOW, HIGH)), 0]).set_opacity(o * v.named * (v.ones if second else 1.0) * (LOW - 0.02 <= h <= HIGH + 0.02))
        low = LOW - 0.30 if self.low_numbers else base - 0.27
        for n, m in self.numbers:
            m.move_to([float(self.x(n)), low, 0]).set_opacity(o * v.named)
        self.n_name.move_to([END + 0.22, base, 0]).set_opacity(o)

        edge = float(self.x(v.e))
        fold = np.linspace(X0, edge, 2 * 9 + 1)
        c = v.a * v.cloth
        s["folda"].put(boxes(fold[0::2][:-1], fold[1::2], LOW, HIGH), fill=(MUTED, 0.17 * c))
        s["foldb"].put(boxes(fold[1::2], fold[2::2], LOW, HIGH), fill=(MUTED, 0.27 * c))
        s["hem"].put(strokes([[edge, LOW]], [[edge, HIGH]]), stroke=(MUTED, 5.0, c))

        top, bot = self.ceiling_y(), self.floor_y()
        hidden = lambda h: float(clip01((h - LOW + 0.05) / 0.05) * clip01((HIGH + 0.05 - h) / 0.05))
        s["ceiling"].put(strokes([[edge, top]], [[END, top]]), ORANGE, 6.0, v.a * v.top * hidden(top), glow=0.9)
        s["floor"].put(dashes([edge, bot], [END, bot]), ORANGE, 5.0, v.a * v.bot * hidden(bot), glow=0.6)
        s["room"].put(boxes(edge, END, np.clip(bot, LOW, HIGH), np.clip(top, LOW, HIGH)), fill=(ORANGE, 0.10 * v.a * v.room))
        self.staircase(s["stairt"], self.tops, v.a * v.stairs, v.share, False)
        self.staircase(s["stairb"], self.bots, v.a * v.stairs * v.only, v.share, True)

        n = np.arange(1, self.count + 1)
        covered = clip01((v.e - n) / 0.22 + 0.5) * (v.cloth > 0.01)
        there = clip01(v.shown - n + 1)
        strength = np.array([v.s0, v.s1, v.s2])[self.group]
        lit = np.array([v.l0, v.l1, v.l2])[self.group]
        if 0 < v.wave < 1:
            lit = np.maximum(lit, np.exp(-((n - mix(-2, self.count + 3, v.wave)) / 1.5) ** 2)) * (1 - covered)
        red = v.red * clip01((self.xs - v.level) * 1e6) * (n > v.after)
        dots = there * inside * v.a * v.dots
        for i in range(self.count):
            a, r = float(dots[i] * strength[i]), self.R * (0.4 + 0.6 * float(there[i])) * (1 + 0.32 * float(lit[i]))
            color, shine = blend(blend(BLUE, RED, red[i]), MUTED, covered[i]), max(float(lit[i]), 0.9 * float(red[i])) * (1 - float(covered[i]))
            p = (x[i], y[i])
            if shine * a > 0.02 or self.shining[i]:                    # most terms do not shine; nothing to do for them
                self.shining[i] = shine * a > 0.02
                for q, (size, light) in enumerate(self.SHINE):
                    s[f"g{i + 1}_{q}"].put(discs(*p, size * r) if self.shining[i] else NOTHING, fill=(color, light * shine * a))
            s[f"d{i + 1}"].put(discs(*p, r), fill=(color, a * mix(1.0, 0.40, float(covered[i]))))

    def staircase(self, shape, v, opacity, share, dashed):
        if opacity < 0.004 or share < 0.004:
            shape.clear()
            return
        last = share * self.count
        pieces = []
        for i in range(self.count):
            if last <= i:
                break
            a, b = self.x(i + 0.5), self.x(min(i + 1.5, last + 0.5)) if i + 1 < self.count else min(END, self.x(last + 0.9))
            h = float(self.y(v[i]))
            if LOW - 0.05 <= h <= HIGH + 0.05:
                pieces.append(strokes([[a, h]], [[b, h]]) if not dashed else dashes([a, h], [b, h], step=STEP / 2, share=0.66))
            if i and v[i] != v[i - 1]:
                h0 = float(np.clip(self.y(v[i - 1]), LOW, HIGH))
                pieces.append(strokes([[a, h0]], [[a, float(np.clip(h, LOW, HIGH))]]) if not dashed
                              else dashes([a, h0], [a, float(np.clip(h, LOW, HIGH))], step=0.12))
        shape.put(join(*pieces), ORANGE, 4.6, opacity, glow=0.5)


class Level(Drawn):
    """A thin INK line at the height k.v of a plot, from number k.a to the right edge, with a name at its right end."""

    def __init__(self, plot, v, name=None, width=2.6, dashed=False, start=0.0):
        self.plot, self.tag, self.width_, self.dashed = plot, name, width, dashed
        super().__init__(self.line, [("shapes", "l", 2.6)], extra=[name] if name is not None else [], layout_ok=False, v=v, g=1.0, a0=start, named=1.0)

    def line(self, s, v):
        y = float(self.plot.y(v.v))
        a = v.a * float(LOW - 0.02 <= y <= HIGH + 0.02)
        x0 = float(self.plot.x(v.a0))
        x1 = mix(x0, END, v.g)
        s["l"].put(dashes([x0, y], [x1, y], 0.16) if self.dashed else strokes([[x0, y]], [[x1, y]]), stroke=(INK, self.width_, 0.85 * a))
        if self.tag is not None:
            self.tag.move_to([END + 0.12 + self.tag.width / 2, y, 0]).set_opacity(a * v.named * float(v.g > 0.9))


class Mark(Drawn):
    """The number N: a line between N and N + 1, the letter over it, and the pale region n > N."""

    def __init__(self, plot, n, name="N"):
        self.plot = plot
        self.letter = tex(name, 34)
        super().__init__(self.line, [("shapes", "field", 0.5), ("shapes", "l", 2.7)], extra=[self.letter], n=n, field=1.0)

    def line(self, s, v):
        x = float(self.plot.x(v.n + 0.5))
        s["field"].put(boxes(x, END, LOW, HIGH), fill=(INK, 0.055 * v.a * v.field))
        s["l"].put(dashes([x, HIGH], [x, LOW], 0.18), stroke=(INK, 2.6, 0.9 * v.a))
        self.letter.move_to([x, HIGH + 0.20, 0]).set_opacity(v.a)


# ---------------------------------------------------------------- the scene's base

class LimsupBase(NarratedScene, HouseScene):
    """Timing by the narration, and one play from dictionaries {tracker: value}."""

    def setup(self):
        super().setup()
        self.temporary = []

    def new(self, *mobs, z=6):
        """Something that shows and hides by its tracker op; it joins the scene when it is shown for the first time."""
        return Shown(*mobs, z=z)

    def go(self, *what, t=0.6, rate=None):
        """One play from dictionaries (a later one wins) and animations. A value may be win(value, from, to)."""
        targets, anims = {}, []
        for w in what:
            targets.update(w) if isinstance(w, dict) else anims.append(w)
        owners = []
        for k, value in targets.items():
            ref = getattr(k, "owner", None)                         # a weak one: a plain one would be copied with every animation
            owner = ref() if ref is not None else None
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
            if abs(k.get_value() - v) > 1e-9 or func is there_and_back:
                anims.append((k.animate(rate_func=func) if func else k.animate).set_value(v))
        if anims:
            self.play(*anims, run_time=whole_frames(t))
        elif t > 0:
            self.wait(t)
        for m in self.mobjects:
            if hasattr(m, "op"):
                m.follow()
        for owner in owners:
            if owner.op.get_value() < 1e-3 and owner in self.mobjects:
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

    def ripple(self, at, color=INK, size=0.5):
        """A ring that spreads from a point and is gone."""
        r = Circle(radius=0.1, color=color, stroke_width=3.2).move_to([*np.asarray(at)[:2], 0]).set_z_index(7)
        self.add(r)
        self.temporary.append(r)
        return r.animate(rate_func=ease_out_sine).scale(size / 0.1).set_stroke(width=0.4, opacity=0)

    def pulse(self, *mobs, s=1.12):
        """A swell and back of something that stands still."""
        return [m.animate(rate_func=there_and_back).scale(s) for m in mobs]

    def wave(self, plot, t=1.4):
        """A pulse through the uncovered terms, from the left to the right."""
        plot.k.wave.set_value(0.0)
        self.go({plot.k.wave: 1.0}, t=t, rate=linear)
        plot.k.wave.set_value(0.0)

    def ready(self, *mobs):
        """They are in the scene from now on; what they show is up to their knobs."""
        for m in mobs:
            m.op.set_value(1.0)
            m.follow()
            self.add(m)

    def shown(self):
        return [m for m in self.mobjects if hasattr(m, "op") and m.op.get_value() > 0]

    def leave(self, *keep, share=1.0):
        """Everything on the screen fades out, except `keep`, within this share of the play."""
        return {m.op: 0.0 if share == 1 else win(0.0, 0.0, share) for m in self.shown() if m not in keep}

    @staticmethod
    def late(*mobs):
        """They come in the second half of the play, when the old texts are gone."""
        return {m.op: win(1.0, 0.45, 1.0) for m in mobs}

    # ---- time
    def phrase_time(self, phrase, lead=0.3):
        text = self._beats[self._key]["text"]
        i = text.find(phrase)
        if i < 0:
            raise ValueError(f"phrase {phrase!r} not in beat {self._key!r}")
        return self._t0 + max(0.0, i / len(text) * self._dur - lead)

    def until_phrase(self, phrase, lead=0.3):
        """As in scenes/narration.py; a picture that comes late is reported."""
        due, now = self.phrase_time(phrase, lead), self.renderer.time
        if now - due > 0.35:
            logger.warning(f"LATE by {now - due:.1f} s in {self._key} at '{phrase}'")
        if due - now > 1 / config.frame_rate:
            self.wait(due - now)

    def time_to(self, phrase, least=0.4, most=20.0, lead=0.3):
        """Seconds from now to the phrase, for a move that should last until then."""
        return float(np.clip(self.phrase_time(phrase, lead) - self.renderer.time, least, most))

    def finish_beat(self, hold=0.0):
        """Wait for the end of the clip and its pad, plus `hold` seconds of silence that belong to the picture. Moves that run into
        the hold use it up; they do not make the video longer."""
        rest = self._beat_end + hold - self.renderer.time
        if rest < -0.1:
            logger.warning(f"LATE: {self._key} runs {-rest:.1f} s over its time")
        if rest > 0.01:
            self.wait(rest)

    # ---- the pause, the same in all videos (scenes/skew_lines_narrated.py)
    def think(self, words, seconds):
        """The pause sign at the spoken words; after the last syllable a ring fills in `seconds`. Everything else stands still."""
        sign = row(pause_icon(INK), label(words, 26, INK), buff=0.25)
        fit(sign, 3.7)
        sign.move_to([PANEL + sign.width / 2, PAUSE_Y, 0])
        x, y = sign.get_right()[0] + 0.45, PAUSE_Y
        sign = self.new(sign)
        t = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi, 241)
        full = np.column_stack([x + 0.28 * np.cos(t), y + 0.28 * np.sin(t)])

        def draw(s, v):
            k = int(round(240 * v.u))
            s["ring"].put(corners(full[:k + 1]) if k >= 1 else NOTHING, stroke=(INK, 7, v.a))
        ring = Drawn(draw, [("shapes", "ring")], z=6, u=0.0)
        self.go(on(sign), t=0.5)
        self.finish_beat()
        ring.op.set_value(1.0)
        self.add(ring)
        self.go({ring.k.u: 1.0}, t=seconds, rate=linear)
        return sign, ring


__all__ = [n for n in dir() if not n.startswith("__")]
