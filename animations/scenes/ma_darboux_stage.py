"""The stage of the video on Darboux sums (scenes/ma_darboux_narrated.py). No Armenian text here; it is in the scene file.

    board = Board(SQUARE)                       axes, area and graph of one function over the unit square of the screen
    steps = Steps(board, points)                lower and upper columns of a division, the red rectangles and their slide
    fine = Fine(board, n=100)                   the same for any number of equal parts, as exact outlines without inner borders
    scale = Scale()                             the fixed scale for s and S with live values
    scene.go({steps.k.red: 1.0}, t=0.8)         one play from a dictionary {tracker: value}

**The slide** (the high point) is one routine for all beats: rectangle i keeps its size and its height and moves sideways on one
eased path while its tracker `steps.u[i]` goes from 0 to 1; it is lit while it moves. It lands exactly on the one before it, because
its lower edge is the upper edge of that one. The target is the first part ("left", increasing functions) or the last ("right").

Fixed shapes get new points every frame, nothing is swapped while an animation runs (_learnings/2026-12-22-2001). The drawing helpers
(Shape, Glow, Shown, Drawn, go) follow ma_uniform_stage.py and typical_stage.py, so that the videos look alike.
All heights come from the functions; the numbers are checked in math_analysis/active_videos/darboux/check_numbers.py.
"""
import sys
import weakref
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    RIGHT, CapStyleType, Circle, ManimColor, MathTex, RoundedRectangle, ValueTracker, VGroup, VMobject, config, linear, logger, smooth,
    squish_rate_func, there_and_back,
)
from manim.utils.rate_functions import ease_in_out_sine, ease_out_sine  # noqa: E402,F401

from _discrete import pause_icon  # noqa: E402
from _la3d import Glyphs, Pool, whole_frames  # noqa: E402
from _template import BG, BLUE, INK, MUTED, ORANGE, RED, HouseScene, fit, label  # noqa: E402,F401
from narration import NarratedScene  # noqa: E402

# ---------------------------------------------------------------- fixed places
X0, Y0, SIDE = -5.85, -2.55, 5.1                          # the unit square of the plot: lower left corner and side
SCALE_X = 0.55                                            # the scale for s and S, as high as the unit square
PANEL = 2.45                                              # left edge of everything on the right
PAUSE_Y = -2.1                                            # the pause sign: place and look of scenes/skew_lines_narrated.py


def mix(a, b, u):
    return a + (b - a) * u


def clip01(u):
    return np.clip(u, 0.0, 1.0)


# ---------------------------------------------------------------- the functions

class Fn:
    """A monotone function on [a, b], drawn over the unit square: a goes to its left side, b to its right side."""

    def __init__(self, f, a=0.0, b=1.0):
        self.f, self.a, self.b = f, a, b

    def bounds(self, points):
        """Exact lower and upper bound on every closed part: for a monotone function the values at its ends."""
        v = np.array([self.f(p) for p in points], float)
        return np.minimum(v[:-1], v[1:]), np.maximum(v[:-1], v[1:])

    def sums(self, points):
        lo, hi = self.bounds(points)
        w = np.diff(np.asarray(points, float))
        return float((lo * w).sum()), float((hi * w).sum())


def _stairs(x):
    """1/[1/x] for x > 0, 0 at 0; the small number keeps 1/(1/k) from falling to k - 1 in floating point."""
    return 1.0 / np.floor(1.0 / x + 1e-9) if x > 0 else 0.0


SQUARE = Fn(lambda x: x * x)
RECIP = Fn(lambda x: 1.0 / x, 1.0, 2.0)
STAIRS = Fn(_stairs)


def equal(n, a=0.0, b=1.0):
    return a + (b - a) * np.arange(n + 1) / n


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


def dashes(a, b, step=0.17, share=0.6):
    """A dashed segment from a to b."""
    a, b = np.asarray(a, float)[:2], np.asarray(b, float)[:2]
    size = float(np.linalg.norm(b - a))
    if size < 1e-3:
        return NOTHING
    k = max(1, int(round(size / step)))
    t = np.arange(k) / k
    return strokes(a + np.outer(t, b - a), a + np.outer(np.minimum(t + share / k, 1), b - a))


def two_way(a, b, tip=0.13):
    """A double arrow: the line and four short strokes; small distances get smaller tips, tiny ones none."""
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


def staircase(x, v):
    """The outline of the columns of heights v over the points x (screen coordinates), from left to right."""
    return np.column_stack([np.repeat(x, 2)[1:-1], np.repeat(v, 2)])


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
    `layers` is a list of (kind, name) from the back to the front, kind "shapes", "glows" or "dots"."""

    def __init__(self, draw, layers, z=2, extra=(), **knobs):
        super().__init__()
        self.op = ValueTracker(0.0)
        self.op.owner = weakref.ref(self)
        self.k = SimpleNamespace(**{name: ValueTracker(v) for name, v in knobs.items()})
        self.s = {}
        for i, (kind, name) in enumerate(layers):
            self.s[name] = KINDS[kind]()
            self.s[name].set_z_index(z + 0.01 * i)
            self.add(self.s[name])
        self.extra = list(extra)                                     # names in the picture; draw() sets their place and opacity
        for m in self.extra:
            m.set_z_index(z + 0.5)
            self.add(m)
        self.draw_ = draw
        self.layout_ok = True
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
    """INK, not RED: red is the difference S - s in this video."""
    m = VMobject(stroke_color=INK, stroke_width=width, cap_style=CapStyleType.ROUND)
    m.points = strokes([[-r, -r], [-r, r]], [[r, r], [r, -r]])
    return m.shift(np.array([*at[:2], 0.0]))


def check(at, size=42):
    return tex(r"\checkmark", size, INK).move_to([*at[:2], 0])


# ---------------------------------------------------------------- the plot

class Board(VGroup):
    """Axes, area and graph of one function over the unit square. k.graph and k.area: how much is drawn from the left;
    k.areaa: strength of the area; k.grapha: strength of the graph; k.dots: the ends of the graph."""

    def __init__(self, fn, ticks=((0.0, "0"), (1.0, "1")), up=((1.0, "1"),), curve=True, **start):
        super().__init__()
        self.fn, self.curve = fn, curve
        self.op = ValueTracker(0.0)
        self.op.owner = weakref.ref(self)
        knobs = dict(axes=1.0, graph=1.0, grapha=1.0, area=0.0, areaa=1.0)
        self.k = SimpleNamespace(**{name: ValueTracker(start.get(name, v)) for name, v in knobs.items()})
        self.s = {}
        for name, kind, z in (("area", Shape, 0.0), ("axes", Shape, 0.1), ("graph", Glow, 3.0)):
            self.s[name] = kind()
            self.s[name].set_z_index(z)
            self.add(self.s[name])
        self.names = []
        for q, t in ticks:
            m = tex(t, 28, MUTED).move_to([float(self.x(q)), Y0 - 0.36, 0])
            if q == fn.a:
                m.shift(0.14 * RIGHT * -1)
            self.names.append(m)
        for v, t in up:
            self.names.append(tex(t, 28, MUTED).move_to([X0 - 0.30, float(self.y(v)), 0]))
        for m in self.names:
            m.set_z_index(6)
            self.add(m)
        self.ups = [v for v, _ in up]
        self.layout_ok = True
        self.add_updater(Board.follow)
        self.follow()

    def x(self, q):
        return X0 + SIDE * (np.asarray(q, float) - self.fn.a) / (self.fn.b - self.fn.a)

    def y(self, v):
        return Y0 + SIDE * np.asarray(v, float)

    def at(self, q, v=None):
        return np.array([float(self.x(q)), float(self.y(self.fn.f(q) if v is None else v)), 0.0])

    def path(self, share, n=140):
        q = np.linspace(self.fn.a, mix(self.fn.a, self.fn.b, share), n)
        return np.column_stack([self.x(q), self.y([self.fn.f(p) for p in q])])

    def follow(self):
        a = self.op.get_value()
        v = {n: t.get_value() for n, t in vars(self.k).items()}
        o = a * v["axes"]
        self.s["axes"].put(join(strokes([[X0, Y0], [X0, Y0]], [[X0 + SIDE + 0.32, Y0], [X0, Y0 + SIDE + 0.32]]),
                                strokes([[X0 + SIDE, Y0 - 0.08]], [[X0 + SIDE, Y0 + 0.08]]),
                                *[strokes([[X0 - 0.08, self.y(u)]], [[X0 + 0.08, self.y(u)]]) for u in self.ups]), stroke=(MUTED, 2.4, o))
        for m in self.names:
            m.set_opacity(o)
        if not self.curve:
            return
        self.s["graph"].put(corners(self.path(v["graph"])) if v["graph"] > 0.004 else NOTHING, INK, 4.4, a * v["grapha"], glow=0.55)
        if v["area"] > 0.004 and v["areaa"] * a > 0.004:
            p = self.path(v["area"])
            self.s["area"].put(corners(np.vstack([[p[0][0], Y0], p, [p[-1][0], Y0], [p[0][0], Y0]])), fill=(INK, 0.16 * v["areaa"] * a))
        else:
            self.s["area"].clear()


class Steps(VGroup):
    """The columns of one division of a monotone function.

    lo, hi: the exact bounds on the parts (by default from the function); lo0, hi0: other heights from which they come (k.ml and k.mu
    go from 0 to 1), for a new point in an old column. Knobs: low, up, red (strengths), lowg, upg (how many columns have grown, counted
    from the left), fill (strength of the fill of the BLUE and ORANGE columns), seam (borders between the red rectangles; at 0 they
    are one column), rim (the empty column that waits for them), ghost (what stays behind), fat (a factor for the widths: when every
    part of a division is halved, the new rectangles in the column at fat = 2 are exactly the old ones). u[i]: how far rectangle i
    has slid.
    """

    def __init__(self, board, points, lo=None, hi=None, lo0=None, hi0=None, side="left", **start):
        super().__init__()
        self.b, self.p, self.side = board, np.asarray(points, float), side
        lo_, hi_ = board.fn.bounds(self.p)
        self.lo = lo_ if lo is None else np.asarray(lo, float)
        self.hi = hi_ if hi is None else np.asarray(hi, float)
        self.lo0 = self.lo if lo0 is None else np.asarray(lo0, float)
        self.hi0 = self.hi if hi0 is None else np.asarray(hi0, float)
        self.n = len(self.p) - 1
        self.op = ValueTracker(0.0)
        self.op.owner = weakref.ref(self)
        knobs = dict(low=0.0, up=0.0, red=0.0, lowg=self.n, upg=self.n, ml=1.0, mu=1.0, fill=1.0, seam=1.0, rim=0.0, ghost=1.0, fat=1.0)
        self.k = SimpleNamespace(**{name: ValueTracker(start.get(name, v)) for name, v in knobs.items()})
        self.u = [ValueTracker(0.0) for _ in range(self.n)]
        self.s = {}
        for i, (name, kind) in enumerate((("up", Shape), ("upline", Shape), ("low", Shape), ("ghost", Shape), ("rim", Shape), ("red", Shape),
                                          ("one", Shape), ("litglow", Glow), ("lit", Shape))):
            self.s[name] = kind()
            self.s[name].set_z_index(1 + 0.02 * i if name not in ("lit", "litglow") else 4.0 + 0.02 * i)
            self.add(self.s[name])
        self.layout_ok = True
        self.add_updater(Steps.follow)
        self.follow()

    # ---- numbers
    @property
    def wide(self):
        return float(np.diff(self.p).max())

    def heights(self):
        return mix(self.lo0, self.lo, self.k.ml.get_value()), mix(self.hi0, self.hi, self.k.mu.get_value())

    def order(self):
        """The rectangles from the lowest to the highest, without the empty ones; the first one is already in its place."""
        idx = [i for i in np.argsort(self.lo, kind="stable") if self.hi[i] - self.lo[i] > 1e-9]
        return idx

    def goal(self, i):
        """Left end of rectangle i when it stands in the column (units of x)."""
        return self.p[0] if self.side == "left" else self.p[-1] - (self.p[i + 1] - self.p[i])

    def boxes_now(self):
        """Screen boxes (x0, x1, y0, y1) of all red rectangles at this moment."""
        lo, hi = self.heights()
        u = np.array([t.get_value() for t in self.u])
        left = mix(self.p[:-1], np.array([self.goal(i) for i in range(self.n)]), u)
        return self.b.x(left), self.b.x(left + np.diff(self.p) * self.k.fat.get_value()), self.b.y(lo), self.b.y(hi)

    def column(self, wide=None):
        """The box of the whole column, `wide` units of x wide (default: the longest part)."""
        w = self.wide * self.k.fat.get_value() if wide is None else wide
        x0 = self.p[0] if self.side == "left" else self.p[-1] - w
        low, high = float(self.lo.min()), float(self.hi.max())
        return float(self.b.x(x0)), float(self.b.x(x0 + w)), float(self.b.y(low)), float(self.b.y(high))

    # ---- the picture
    def follow(self):
        a = self.op.get_value()
        s = self.s
        if a < 0.004:
            for m in s.values():
                m.clear()
            return
        v = SimpleNamespace(**{n: t.get_value() for n, t in vars(self.k).items()})
        lo, hi = self.heights()
        x, y0 = self.b.x(self.p), Y0
        gl, gu = clip01(v.lowg - np.arange(self.n)), clip01(v.upg - np.arange(self.n))
        ylo, yhi = mix(y0, self.b.y(lo), gl), self.b.y(hi)
        # the ORANGE columns: outline from the axis, fill only above the BLUE ones, so that the colours never mix
        k = gu > 0.004
        base = mix(y0, ylo, v.low)
        if k.any() and v.up > 0.004:
            s["up"].put(boxes(x[:-1][k], x[1:][k], base[k], yhi[k]), fill=(ORANGE, 0.24 * v.up * v.fill * (1 - v.red) * a * float(gu.max())))
            s["upline"].put(boxes(x[:-1][k], x[1:][k], y0, yhi[k]), stroke=(ORANGE, 2.6, v.up * mix(0.45, 1.0, v.fill) * a))
        else:
            s["up"].clear(), s["upline"].clear()
        k = gl > 0.004
        s["low"].put(boxes(x[:-1][k], x[1:][k], y0, ylo[k]) if k.any() else NOTHING, fill=(BLUE, 0.34 * v.low * v.fill * a),
                     stroke=(BLUE, 3.0, v.low * mix(0.45, 1.0, v.fill) * a))
        # the red rectangles
        if v.red < 0.004:
            for name in ("ghost", "red", "one", "litglow", "lit"):
                s[name].clear()
        else:
            bx0, bx1, by0, by1 = self.boxes_now()
            u = np.array([t.get_value() for t in self.u])
            full = hi - lo > 1e-9
            lit = np.where(full, clip01(np.minimum(u, 1 - u) * 14), 0.0)
            still_ = full & (lit < 0.01)
            o = v.red * a
            s["red"].put(boxes(bx0[still_], bx1[still_], by0[still_], by1[still_]) if still_.any() else NOTHING, fill=(RED, 0.52 * o),
                         stroke=(RED, 2.4, v.seam * o))
            moved = full & (u > 0.004)
            gx0, gx1 = x[:-1][moved], x[1:][moved]
            s["ghost"].put(boxes(gx0, gx1, by0[moved], by1[moved]) if moved.any() else NOTHING, stroke=(MUTED, 1.6, 0.75 * v.ghost * o))
            j = lit >= 0.01
            if j.any():
                b = boxes(bx0[j], bx1[j], by0[j], by1[j])
                g = float(lit[j].max())
                s["lit"].put(b, fill=(RED, mix(0.52, 0.85, g) * o), stroke=(RED, 2.4, o))
                s["litglow"].put(b, RED, 2.8, 0.9 * g * o, glow=1.2)
            else:
                s["lit"].clear(), s["litglow"].clear()
            cx0, cx1, cy0, cy1 = self.column(None)
            s["one"].put(boxes(cx0, cx1, cy0, cy1), stroke=(RED, 3.2, (1 - v.seam) * o))
        if v.rim > 0.004:
            cx0, cx1, cy0, cy1 = self.column(None)
            s["rim"].put(join(*[dashes(p, q, 0.13) for p, q in (((cx0, cy0), (cx0, cy1)), ((cx1, cy0), (cx1, cy1)), ((cx0, cy1), (cx1, cy1)))]),
                         stroke=(RED, 2.2, v.rim * a))
        else:
            s["rim"].clear()


class Fine(VGroup):
    """Lower and upper columns for n equal parts as exact outlines: two staircases and the red band between them, no inner borders.
    k.n may move; the picture always belongs to the whole number nearest to it."""

    def __init__(self, board, n=100, **start):
        super().__init__()
        self.b = board
        self.op = ValueTracker(0.0)
        self.op.owner = weakref.ref(self)
        self.k = SimpleNamespace(**{name: ValueTracker(start.get(name, v)) for name, v in dict(n=float(n), low=1.0, up=1.0, red=1.0).items()})
        self.s = {}
        for i, name in enumerate(("low", "red", "lowline", "upline")):
            self.s[name] = Shape()
            self.s[name].set_z_index(1.5 + 0.02 * i)
            self.add(self.s[name])
        self.layout_ok = True
        self.add_updater(Fine.follow)
        self.follow()

    @property
    def n(self):
        return max(1, int(round(self.k.n.get_value())))

    def division(self):
        return equal(self.n, self.b.fn.a, self.b.fn.b)

    def sums(self):
        return self.b.fn.sums(self.division())

    def outlines(self):
        """The two staircases on the screen, (2n, 2) each."""
        p = self.division()
        lo, hi = self.b.fn.bounds(p)
        x = self.b.x(p)
        return staircase(x, self.b.y(lo)), staircase(x, self.b.y(hi))

    def follow(self):
        a = self.op.get_value()
        if a < 0.004:
            for m in self.s.values():
                m.clear()
            return
        v = SimpleNamespace(**{n: t.get_value() for n, t in vars(self.k).items()})
        low, up = self.outlines()
        self.s["low"].put(corners(np.vstack([[low[0][0], Y0], low, [low[-1][0], Y0], [low[0][0], Y0]])), fill=(BLUE, 0.30 * v.low * a))
        self.s["red"].put(corners(np.vstack([up, low[::-1], up[:1]])), fill=(RED, 0.80 * v.red * a))
        self.s["lowline"].put(corners(low), stroke=(BLUE, 2.0, v.low * a))
        self.s["upline"].put(corners(up), stroke=(ORANGE, 2.0, v.up * a))


# ---------------------------------------------------------------- the scale for s and S

class Scale(VGroup):
    """A vertical number line from 0 to 1, always at the same place, as high as the unit square.

    k.s, k.S: the two sums; k.sa, k.Sa: their marks; k.red: the piece between them; k.val: the live values (`digits` decimals);
    k.g1, k.g2, k.ga: two old marks (s_1 and S_2); k.many: marks of many divisions; k.L, k.U, k.La, k.Ua; k.one, k.onea: the
    common number; k.sig, k.siga: a Riemann sum.
    """
    KNOBS = dict(s=0.0, S=1.0, sa=0.0, Sa=0.0, red=0.0, val=1.0, g1=0.0, g2=1.0, ga=0.0, many=0.0, L=0.3, U=0.37, La=0.0, Ua=0.0,
                 one=1 / 3, onea=0.0, sig=1 / 3, siga=0.0)

    def __init__(self):
        super().__init__()
        self.op = ValueTracker(0.0)
        self.op.owner = weakref.ref(self)
        self.k = SimpleNamespace(**{name: ValueTracker(v) for name, v in self.KNOBS.items()})
        self.digits = 2
        self.source = None                                           # a function that gives (s, S), instead of k.s and k.S
        self.lows = [SQUARE.sums(equal(n))[0] for n in (1, 2, 3, 4, 5, 6, 8, 11)]
        self.ups = [SQUARE.sums(equal(n))[1] for n in (1, 2, 3, 4, 5, 6, 8, 11)]
        self.s = {}
        for i, (name, kind) in enumerate((("line", Shape), ("many1", Shape), ("many2", Shape), ("red", Glow), ("old", Shape), ("oldS", Shape),
                                          ("low", Glow), ("up", Glow), ("L", Glow), ("U", Glow), ("one", Glow), ("sig", Glow))):
            self.s[name] = kind()
            self.s[name].set_z_index(5 + 0.02 * i)
            self.add(self.s[name])
        self.ends = [tex(t, 28, MUTED).move_to([SCALE_X - 0.36, self.y(v), 0]) for t, v in (("0", 0), ("1", 1))]
        self.names = {k: tex(t, 34, c) for k, t, c in (("s", "s=", BLUE), ("S", "S=", ORANGE), ("s_1", "s_1", BLUE), ("S_2", "S_2", ORANGE),
                                                      ("L", "L", BLUE), ("U", "U", ORANGE), ("sig", r"\sigma", INK))}
        self.names["one"] = tex(r"\int_a^b\! f(x)\,dx", 28, INK)
        self.glyphs = Glyphs.of(34)
        self.pool = Pool(24)
        for m in (*self.ends, *self.names.values(), self.pool):
            m.set_z_index(6)
            self.add(m)
        self.layout_ok = True
        self.add_updater(Scale.follow)
        self.follow()

    @staticmethod
    def y(v):
        return Y0 + SIDE * v

    def bar(self, v, half=0.17):
        return strokes([[SCALE_X - half, self.y(v)]], [[SCALE_X + half, self.y(v)]])

    def tag(self, key, x, y, opacity):
        m = self.names[key]
        m.move_to([x + m.width / 2, y, 0]).set_opacity(float(opacity))

    def follow(self):
        a = self.op.get_value()
        s = self.s
        if a < 0.004:
            for m in s.values():
                m.clear()
            for m in (*self.ends, *self.names.values()):
                m.set_opacity(0.0)
            self.pool.draw([])
            return
        if self.source is not None:
            for t, value in zip((self.k.s, self.k.S), self.source()):
                t.set_value(value)
        v = SimpleNamespace(**{n: t.get_value() for n, t in vars(self.k).items()})
        s["line"].put(join(strokes([[SCALE_X, self.y(0)]], [[SCALE_X, self.y(1)]]), self.bar(0, 0.10), self.bar(1, 0.10)), stroke=(MUTED, 2.6, a))
        for m in self.ends:
            m.set_opacity(a)
        s["many1"].put(join(*[self.bar(q, 0.13) for q in self.lows]), stroke=(BLUE, 3.0, 0.8 * v.many * a))
        s["many2"].put(join(*[self.bar(q, 0.13) for q in self.ups]), stroke=(ORANGE, 3.0, 0.8 * v.many * a))
        gap = v.S - v.s
        s["red"].put(strokes([[SCALE_X, self.y(v.s)]], [[SCALE_X, self.y(v.S)]]) if gap * SIDE > 0.004 and v.red > 0.004 else NOTHING, RED, 8.0,
                     v.red * a, glow=0.5, spread=2.0)
        s["low"].put(self.bar(v.s), BLUE, 5.5, v.sa * a, glow=0.8)
        s["up"].put(self.bar(v.S), ORANGE, 5.5, v.Sa * a, glow=0.8)
        # the live values stand at their marks and give way to each other when these come close
        ys, yS = self.y(v.s), self.y(v.S)
        room = 0.52
        if yS - ys < room and v.sa > 0.01 and v.Sa > 0.01:
            m = (ys + yS) / 2
            ys, yS = m - room / 2, m + room / 2
        ys = max(ys, Y0 + 0.02)
        x = SCALE_X + 0.32
        out = []
        for key, y, value, color, o in (("s", ys, v.s, BLUE, v.sa), ("S", yS, v.S, ORANGE, v.Sa)):
            o = o * v.val * a
            self.tag(key, x, y - 0.108 + self.names[key].height / 2, o)
            if o > 0.004:
                whole = abs(value - round(value)) < 1e-6
                text = str(int(round(value))) if whole else f"{value:.{self.digits}f}".replace(".", ",")
                out += self.glyphs.text(text, x + self.names[key].width + 0.10, y - 0.108, color, o)[0]
        self.pool.draw(out)
        s["old"].put(self.bar(v.g1, 0.13), stroke=(BLUE, 3.0, 0.55 * v.ga * a))
        s["oldS"].put(self.bar(v.g2, 0.13), stroke=(ORANGE, 3.0, 0.55 * v.ga * a))
        self.tag("s_1", SCALE_X - 0.62, self.y(v.g1), v.ga * a)
        self.tag("S_2", SCALE_X - 0.68, self.y(v.g2), v.ga * a)
        s["L"].put(self.bar(v.L, 0.24), BLUE, 5.5, v.La * a, glow=0.9)
        s["U"].put(self.bar(v.U, 0.24), ORANGE, 5.5, v.Ua * a, glow=0.9)
        apart = max(0.0, 0.40 - (v.U - v.L) * SIDE) / 2
        self.tag("L", SCALE_X + 0.40, self.y(v.L) - apart, v.La * a)
        self.tag("U", SCALE_X + 0.40, self.y(v.U) + apart, v.Ua * a)
        s["one"].put(self.bar(v.one, 0.26), INK, 6.0, v.onea * a, glow=1.1)
        self.tag("one", SCALE_X + 0.38, self.y(v.one), v.onea * a)
        s["sig"].put(self.bar(v.sig, 0.20), INK, 4.5, v.siga * a, glow=0.7)
        self.tag("sig", SCALE_X - 0.52, self.y(v.sig), v.siga * a)


# ---------------------------------------------------------------- one closed part of any function (upper, point_answer)

class Part(Drawn):
    """One closed part of a graph whose lowest place is inside and whose upper bound is not reached: (x - 2/5)^2 + 1/5 on [0, 1),
    3/10 at 1. Its lower bound is 1/5, its upper bound 14/25. A point x' = 0,65 splits it.

    Knobs: inf, sup (the two levels), cut (the point x'), m2, M2 (the bounds of the two pieces), wide (the two widths)."""
    AT, INF, SUP, CUT = 3.05, 0.20, 0.56, 0.65
    WIDE, HIGH = 3.25, 3.9

    def __init__(self, y):
        self.y0 = y
        n = {k: tex(t, 32, c) for k, t, c in (("a", "x_i", MUTED), ("b", "x_{i+1}", MUTED), ("c", "x'", INK), ("m", "m_i", BLUE), ("M", "M_i", ORANGE),
                                             ("m1", "m'", BLUE), ("m2", "m''", BLUE), ("M1", "M'", ORANGE), ("M2", "M''", ORANGE), ("d1", r"\Delta'", INK), ("d2", r"\Delta''", INK))}
        spots = dict(a=(0, y - 0.32), b=(1, y - 0.32), c=(self.CUT, y - 0.32))
        for k, (q, yy) in spots.items():
            n[k].move_to([self.x(q), yy, 0])
        n["m"].move_to([self.AT - 0.33, self.v(self.INF), 0])
        n["M"].move_to([self.AT - 0.33, self.v(self.SUP), 0])
        for k, q, level in (("m1", self.CUT / 2, self.INF), ("m2", (1 + self.CUT) / 2, self.INF)):
            n[k].move_to([self.x(q), self.v(level) - 0.42, 0])
        for k, q in (("M1", self.CUT / 2), ("M2", (1 + self.CUT) / 2)):
            n[k].move_to([self.x(q), self.v(self.SUP) + 0.30, 0])
        for k, q in (("d1", self.CUT / 2), ("d2", (1 + self.CUT) / 2)):
            n[k].move_to([self.x(q), y - 0.93, 0])
        self.n = n
        layers = [("shapes", "blue"), ("shapes", "orange"), ("shapes", "base"), ("shapes", "guide"), ("shapes", "levels1"), ("shapes", "levels2"),
                  ("glows", "graph"), ("glows", "low"), ("glows", "up"), ("shapes", "hollow"), ("shapes", "full"), ("shapes", "widths")]
        super().__init__(self.picture, layers, z=2, extra=n.values(), inf=0.0, sup=0.0, cut=0.0, m2=0.0, M2=0.0, wide=0.0)

    @staticmethod
    def g(x):
        return (x - 0.4) ** 2 + 0.2

    def x(self, q):
        return self.AT + self.WIDE * q

    def v(self, value):
        return self.y0 + self.HIGH * value

    def picture(self, s, v):
        a, n, c = v.a, self.n, self.CUT
        x0, x1, xc, y0 = self.x(0), self.x(1), self.x(c), self.y0
        s["base"].put(join(strokes([[x0, y0]], [[x1, y0]]), strokes([[x0, y0 - 0.1], [x1, y0 - 0.1]], [[x0, y0 + 0.1], [x1, y0 + 0.1]])), stroke=(MUTED, 2.6, a))
        q = np.linspace(0, 1, 90)
        s["graph"].put(corners(np.column_stack([self.x(q), self.v(self.g(q))])), INK, 4.0, a, glow=0.5)
        s["hollow"].put(discs(x1, self.v(self.SUP), 0.085), fill=(BG, a), stroke=(INK, 3.2, a))
        s["full"].put(discs(x1, self.v(0.3), 0.085), fill=(INK, a))
        old = 1 - 0.55 * max(v.m2, v.M2)
        s["blue"].put(boxes(x0, x1, y0, self.v(self.INF)), fill=(BLUE, 0.22 * v.inf * a))
        s["orange"].put(boxes(x0, x1, self.v(self.INF), self.v(self.SUP)), fill=(ORANGE, 0.12 * v.sup * a * (1 - v.M2)))
        s["levels1"].put(dashes((x0, self.v(self.INF)), (x1, self.v(self.INF)), 0.16) if v.inf > 0.01 else NOTHING, stroke=(BLUE, 3.4, v.inf * old * a))
        s["levels2"].put(dashes((x0, self.v(self.SUP)), (x1 - 0.1, self.v(self.SUP)), 0.16) if v.sup > 0.01 else NOTHING, stroke=(ORANGE, 3.4, v.sup * old * a))
        s["guide"].put(dashes((xc, y0), (xc, self.v(self.SUP)), 0.14) if v.cut > 0.01 else NOTHING, stroke=(INK, 2.0, 0.7 * v.cut * a))
        s["low"].put(strokes([[x0, self.v(self.INF)], [xc, self.v(self.g(c))]], [[xc, self.v(self.INF)], [x1, self.v(self.g(c))]]), BLUE, 5.0, v.m2 * a, glow=0.7)
        s["up"].put(strokes([[x0, self.v(self.g(0))], [xc, self.v(self.SUP)]], [[xc, self.v(self.g(0))], [x1 - 0.1, self.v(self.SUP)]]), ORANGE, 5.0, v.M2 * a, glow=0.7)
        s["widths"].put(join(two_way((x0, y0 - 0.66), (xc - 0.03, y0 - 0.66)), two_way((xc + 0.03, y0 - 0.66), (x1, y0 - 0.66))), stroke=(INK, 2.8, v.wide * a))
        for k, o in (("a", 1), ("b", 1), ("c", v.cut), ("m", v.inf), ("M", v.sup), ("m1", v.m2), ("m2", v.m2), ("M1", v.M2), ("M2", v.M2), ("d1", v.wide), ("d2", v.wide)):
            n[k].set_opacity(float(o * a))


# ---------------------------------------------------------------- the staircase with infinitely many jumps

def stairs_picture(board, last=12):
    """f(x) = 1/[1/x]: value 1/k on (1/(k+1), 1/k], drawn from the top step down to k = `last`, then three dots and the origin.
    Knobs: g (how many steps are drawn), tail (the dots), origin."""
    k = np.arange(1, last + 1)
    left, right, height = board.x(1 / (k + 1)), board.x(1 / k), board.y(1 / k)
    r = np.minimum(0.075, 0.36 * (right - left))

    def draw(s, v):
        o = clip01(v.g - (k - 1))
        shown = o > 0.01
        ends = mix(right, left, o)
        if shown.any():
            s["steps"].put(strokes(np.column_stack([right, height])[shown], np.column_stack([ends + r * (o > 0.99), height])[shown]), INK, 4.6, v.a, glow=0.5)
            done = o > 0.99
            s["hollow"].put(discs(left[done], height[done], r[done]) if done.any() else NOTHING, fill=(BG, v.a), stroke=(INK, 2.6, v.a))
            s["full"].put(discs(right[shown], height[shown], r[shown]), fill=(INK, v.a))
        else:
            s["steps"].clear(), s["hollow"].clear(), s["full"].clear()
        t = np.array([0.054, 0.038, 0.022])
        s["tail"].put(discs(board.x(t), board.y(t), 0.022), fill=(INK, v.tail * v.a))
        s["origin"].put(float(board.x(0)), float(board.y(0)), 0.075, INK, v.origin * v.a, glow=0.3)
    return Drawn(draw, [("glows", "steps"), ("shapes", "tail"), ("shapes", "hollow"), ("shapes", "full"), ("dots", "origin")], z=3.2, g=0.0, tail=0.0, origin=0.0)


# ---------------------------------------------------------------- Dirichlet's function

def dirichlet_levels(board):
    """Two dotted levels, no curve: 1 at the rational points, 0 at the irrational ones."""
    x = board.x(0) + np.arange(0.06, SIDE, 0.115)

    def draw(s, v):
        s["top"].put(discs(x, board.y(1), 0.021), fill=(INK, v.top * v.a))
        s["low"].put(discs(x + 0.05, board.y(0), 0.021), fill=(INK, v.low * v.a))
    return Drawn(draw, [("shapes", "top"), ("shapes", "low")], z=3.0, top=0.0, low=0.0)


def dirichlet_lens(board, n=1000, i=620):
    """The part [i/n, (i+1)/n] enlarged to the width of the lens, with the heights of the plot: its RED rectangle reaches from 0 to 1.
    Knobs: g (the lens opens), cut (the part is halved), pts (one rational and one irrational point in every piece)."""
    xm, wide, room = float(board.x((i + 0.5) / n)), 1.7, 0.42
    y0, y1 = float(board.y(0)), float(board.y(1))

    def draw(s, v):
        g, o = v.g, v.a * float(clip01(v.g * 1.6))
        half = mix(0.02, wide / 2 + room, g)
        s["box"].put(boxes(xm - half, xm + half, y0 - 0.02, y1 + 0.36), fill=(BG, 0.97 * o), stroke=(INK, 2.0, 0.85 * o))
        s["rays"].put(strokes([[xm - 0.012, y0 - 0.46], [xm + 0.012, y0 - 0.46]], [[xm - half, y0 - 0.02], [xm + half, y0 - 0.02]]), stroke=(INK, 1.4, 0.5 * o))
        w = wide / 2 * g
        gap = 0.13 * v.cut
        pieces = ((xm - w - gap, xm - gap), (xm + gap, xm + w + gap))
        s["red"].put(boxes([p[0] for p in pieces], [p[1] for p in pieces], y0, y1), fill=(RED, 0.52 * o))
        edge = [boxes(*p, y0, y1) for p in pieces] if v.cut > 0.01 else [boxes(xm - w, xm + w, y0, y1)]
        s["edge"].put(join(*edge), stroke=(RED, 3.0, o))
        # before the cut one point of each kind in the part, after it one of each kind in each piece
        q = np.array([[0.30, 0.62], [0.36, 0.70]])                                    # places inside a piece: rational, irrational
        one = np.array([xm - w + 2 * w * q[0, 0], xm - w + 2 * w * q[0, 1]])
        two = np.array([[p[0] + (p[1] - p[0]) * q[1, 0], p[0] + (p[1] - p[0]) * q[1, 1]] for p in pieces])
        p1, p2 = v.pts * (1 - clip01(v.cut * 4)), v.pts * clip01(v.cut * 4 - 2)
        rat, irr = np.array([one[0], *two[:, 0]]), np.array([one[1], *two[:, 1]])
        for k in range(3):
            strength = (p1 if k == 0 else p2) * o
            s[f"rat{k}"].put(rat[k], y1, 0.085, INK, strength, glow=0.3)
            s[f"irr{k}"].put(discs(irr[k], y0, 0.085), fill=(BG, strength), stroke=(INK, 3.2, strength))
    layers = [("shapes", "box"), ("shapes", "rays"), ("shapes", "red"), ("shapes", "edge")]
    layers += [x for k in range(3) for x in (("dots", f"rat{k}"), ("shapes", f"irr{k}"))]
    return Drawn(draw, layers, z=4.5, g=0.0, cut=0.0, pts=0.0)


# ---------------------------------------------------------------- the spike

def spike_graph(board, at=0.5):
    """0 everywhere, 1 at one point: the axis with a hole and a dot at the height 1."""
    x, y0, y1 = float(board.x(at)), float(board.y(0)), float(board.y(1))

    def draw(s, v):
        s["line"].put(strokes([[board.x(0), y0], [x + 0.09, y0]], [[x - 0.09, y0], [board.x(1), y0]]), INK, 4.4, v.a, glow=0.5)
        s["hole"].put(discs(x, y0, 0.085), fill=(BG, v.a), stroke=(INK, 3.0, v.a))
        s["guide"].put(dashes((x, y0 + 0.12), (x, y1 - 0.1), 0.16), stroke=(INK, 1.8, 0.45 * v.a * v.guide))
        s["dot"].put(x, y1, 0.095, INK, v.a, glow=0.4)
    return Drawn(draw, [("shapes", "guide"), ("glows", "line"), ("shapes", "hole"), ("dots", "dot")], z=3.4, guide=1.0)


def spike_columns(board, n, at=0.5):
    """The parts of n equal ones that contain the point: only over them the upper column is not empty."""
    p = equal(n)
    touch = [(u, v) for u, v in zip(p, p[1:]) if u <= at + 1e-12 and v >= at - 1e-12]

    def draw(s, v):
        x0, x1 = board.x([u for u, _ in touch]), board.x([w for _, w in touch])
        s["bars"].put(strokes(np.column_stack([x0, np.full(len(x0), Y0)]), np.column_stack([x1, np.full(len(x0), Y0)])), ORANGE, 7.0, v.lit * v.a, glow=0.8)
        top, line, fill = mix(Y0, board.y(1), v.g), 2.8 if n < 50 else 1.0, 0.52 if n < 50 else 0.9
        s["red"].put(boxes(x0, x1, Y0, top), fill=(RED, fill * v.red * v.a))
        s["rim"].put(boxes(x0, x1, Y0, top) if v.g > 0.01 else NOTHING, stroke=(ORANGE, line, v.a * float(clip01(v.g * 4))))
    out = Drawn(draw, [("shapes", "red"), ("shapes", "rim"), ("glows", "bars")], z=2.0, lit=0.0, g=0.0, red=1.0)
    out.count, out.sum = len(touch), sum(w - u for u, w in touch)
    return out


# ---------------------------------------------------------------- small pictures

def cuts(board, points, y=Y0, size=0.11, color=MUTED, width=2.8, **knobs):
    """The points of a division as ticks on the axis (or on a ruler at the height y). k.fall: they drop from y to the axis."""
    x = board.x(np.asarray(points, float))

    def draw(s, v):
        yy = mix(y, Y0, v.fall)
        s["t"].put(strokes(np.column_stack([x, np.full(len(x), yy - size)]), np.column_stack([x, np.full(len(x), yy + size)])), stroke=(color, width, v.a))
        s["ruler"].put(strokes([[x[0], yy]], [[x[-1], yy]]), stroke=(color, 2.2, v.a * v.ruler * (1 - v.fall)))
    return Drawn(draw, [("shapes", "ruler"), ("shapes", "t")], z=2.6, **{"fall": 0.0, "ruler": 0.0, **knobs})


def lamps(rects, color=INK, fill=0.12, edge=0.0, line=INK, z=0.05):
    """Boxes (x0, x1, y0, y1) that answer the voice: one after another while k.r runs from 0 to their number + 0.4, or all together by k.all."""
    def draw(s, v):
        for i, (x0, x1, y0, y1) in enumerate(rects):
            o = max(float(clip01(2.5 * (v.r - i)) * clip01(2.5 * (i + 1.4 - v.r))), v.all) * v.a
            s[f"l{i}"].put(boxes(x0, x1, y0, y1), fill=(color, fill * o), stroke=(line, 3.0, edge * o))
    out = Drawn(draw, [("shapes", f"l{i}") for i in range(len(rects))], z=z, r=0.0, all=0.0)
    out.count = len(rects)
    return out


def ground(board, color=INK, **knobs):
    """The segment on the axis, lit from its left end to the share k.u."""
    def draw(s, v):
        s["l"].put(strokes([[X0, Y0]], [[X0 + SIDE * v.u, Y0]]) if v.u > 0.004 else NOTHING, color, 6.0, v.a, glow=1.0)
    return Drawn(draw, [("glows", "l")], z=2.5, **{"u": 0.0, **knobs})


def climber(board):
    """A dot that runs along the graph to k.q; the way behind it is lit."""
    def draw(s, v):
        q = np.linspace(board.fn.a, v.q, 60)
        s["way"].put(corners(np.column_stack([board.x(q), board.y([board.fn.f(p) for p in q])])) if v.q - board.fn.a > 0.01 else NOTHING, INK, 5.4, v.a, glow=0.9)
        x, y = board.at(v.q)[:2]
        s["dot"].put(x, y, 0.10, INK, v.a, glow=0.8)
    return Drawn(draw, [("glows", "way"), ("dots", "dot")], z=3.9, q=board.fn.a)


def restless(board, n=8, waves=7.0):
    """The graph of x^2 comes loose and turns into a faster and faster wave (k.t from 0 to 1): some function, we do not know which.
    out.sums() gives its lower and upper sum for n equal parts at this moment, for the scale."""
    q = np.linspace(0.0, 1.0, 50 * n + 1)

    def values(t):
        wave = 0.5 + 0.44 * np.sin(2 * np.pi * mix(0.75, waves, t ** 1.4) * q)
        return mix(q ** 2, wave, float(smooth(clip01(t / 0.35))))

    def draw(s, v):
        s["g"].put(corners(np.column_stack([board.x(q), board.y(values(v.t))])), INK, 4.4, v.a, glow=mix(0.55, 0.35, v.t))
    out = Drawn(draw, [("glows", "g")], z=3.0, t=0.0)

    def sums():
        y = values(out.k.t.get_value())
        pieces = [y[50 * i:50 * i + 51] for i in range(n)]
        return sum(p.min() for p in pieces) / n, sum(p.max() for p in pieces) / n
    out.sums = sums
    return out


def magnifier(board, n=101, at=52, half=0.0215, box=1.0, center=(-4.62, 1.32)):
    """A small square of the plot round the parts near number `at` of n equal ones, enlarged; exact columns, the length of one
    part under it. Knobs: g (it opens), lam (the arrow of length lambda)."""
    fn = board.fn
    qx, qv = at / n, fn.f(at / n)
    k = np.arange(int(np.floor((qx - half) * n)), int(np.ceil((qx + half) * n)))
    u, w = np.clip(k / n, qx - half, qx + half), np.clip((k + 1) / n, qx - half, qx + half)
    lo, hi = np.clip([fn.f(j / n) for j in k], qv - half, qv + half), np.clip([fn.f((j + 1) / n) for j in k], qv - half, qv + half)
    c = np.array(center, float)
    name = tex(r"\lambda", 34, INK)

    def draw(s, v):
        g, o = v.g, v.a * float(clip01(v.g * 1.6))
        here = np.array([float(board.x(qx)), float(board.y(qv))])
        small = half * SIDE
        mid, size = mix(here, c, g), mix(small, box, g)
        X, Y = (lambda q: mid[0] + (np.asarray(q) - qx) / half * size), (lambda q: mid[1] + (np.asarray(q) - qv) / half * size)
        s["back"].put(boxes(mid[0] - size, mid[0] + size, mid[1] - size, mid[1] + size), fill=(BG, 0.98 * o))
        s["rays"].put(strokes([here + [-small, small], here + [-small, -small]], [mid + [size, size], mid + [size, -size]]), stroke=(INK, 1.4, 0.45 * o))
        s["here"].put(boxes(here[0] - small, here[0] + small, here[1] - small, here[1] + small), stroke=(INK, 1.8, 0.85 * o))
        s["low"].put(boxes(X(u), X(w), mid[1] - size, Y(lo)), fill=(BLUE, 0.34 * o), stroke=(BLUE, 1.6, 0.5 * o))
        s["red"].put(boxes(X(u), X(w), Y(lo), Y(hi)), fill=(RED, 0.60 * o), stroke=(RED, 2.0, o))
        s["frame"].put(boxes(mid[0] - size, mid[0] + size, mid[1] - size, mid[1] + size), stroke=(INK, 2.2, 0.9 * o))
        a, b = float(X(at / n)), float(X((at + 1) / n))
        ya = mid[1] - size - 0.17
        s["arrow"].put(two_way((a, ya), (b, ya), 0.1), stroke=(INK, 2.8, v.lam * o))
        name.move_to([(a + b) / 2, ya - 0.26, 0]).set_opacity(float(v.lam * o))
    return Drawn(draw, [("shapes", t) for t in ("back", "rays", "here", "low", "red", "frame", "arrow")], z=4.5, extra=(name,), g=0.0, lam=0.0)


def uneven_division(y, x0, x1, first, added):
    """A segment with a division; the points `added` come one after another (k.m), each into the part that is the longest at that
    moment, which is lit with its name lambda. The points are shares of the segment."""
    name = tex(r"\lambda", 38, INK)
    pts = [np.sort(np.array([0.0, 1.0, *first, *added[:j]])) for j in range(len(added) + 1)]
    longest = []
    for p in pts:
        j = int(np.argmax(np.diff(p)))
        longest.append((p[j], p[j + 1]))
    for p, (u, w), q in zip(pts, longest, added):
        assert u < q < w, "every new point cuts the longest part"

    def draw(s, v):
        m = float(np.clip(v.m, 0, len(added)))
        j = min(int(m), len(added) - 1) if added else 0
        f = m - j
        X = lambda q: x0 + (x1 - x0) * np.asarray(q)
        p = pts[j]
        ticks = [strokes(np.column_stack([X(p), np.full(len(p), y - 0.14)]), np.column_stack([X(p), np.full(len(p), y + 0.14)]))]
        s["base"].put(join(strokes([[x0, y]], [[x1, y]]), *ticks), stroke=(MUTED, 3.0, v.a))
        s["new"].put(strokes([[X(added[j]), y - 0.14 - 0.5 * (1 - f)]], [[X(added[j]), y + 0.14 - 0.5 * (1 - f)]]) if f > 0.004 else NOTHING, stroke=(INK, 3.2, v.a * float(clip01(f * 3))))
        a_, b_ = longest[j], longest[min(j + 1, len(added))]
        h = float(clip01(f * 2 - 1))
        u, w = mix(a_[0], b_[0], h), mix(a_[1], b_[1], h)
        s["lit"].put(strokes([[X(u), y]], [[X(w), y]]), INK, 5.5, v.lit * v.a, glow=1.0)
        s["arrow"].put(two_way((X(u), y + 0.36), (X(w), y + 0.36)), stroke=(INK, 2.8, v.lit * v.a))
        name.move_to([float(X((u + w) / 2)), y + 0.66, 0]).set_opacity(float(v.lit * v.a))
    return Drawn(draw, [("shapes", "base"), ("shapes", "new"), ("shapes", "arrow"), ("glows", "lit")], z=3.0, extra=(name,), m=0.0, lit=0.0)


def reduced_fractions(q_max):
    """All reduced p/q in [0, 1] with 2 <= q <= q_max, as (p, q)."""
    return [(p, q) for q in range(2, q_max + 1) for p in range(1, q) if np.gcd(p, q) == 1]


# ---------------------------------------------------------------- the scene base

class DarbouxBase(NarratedScene, HouseScene):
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
            if abs(k.get_value() - v) > 1e-9:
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

    def ripple(self, at, color=INK, size=0.7):
        """A ring that spreads from a point and is gone."""
        r = Circle(radius=0.1, color=color, stroke_width=3.2).move_to([*np.asarray(at)[:2], 0]).set_z_index(7)
        self.add(r)
        self.temporary.append(r)
        return r.animate(rate_func=ease_out_sine).scale(size / 0.1).set_stroke(width=0.4, opacity=0)

    def pulse(self, *mobs, s=1.10):
        """A swell and back of something that stands still."""
        return [m.animate(rate_func=there_and_back).scale(s) for m in mobs]

    def shown(self):
        return [m for m in self.mobjects if hasattr(m, "op") and m.op.get_value() > 0]

    def clear_all(self, t=0.7, keep=()):
        """Everything on the screen fades out."""
        what = {m.op: 0.0 for m in self.shown() if m not in keep}
        if what:
            self.go(what, t=t)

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
        end = self._beat_end + hold
        rest = end - self.renderer.time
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

    # ---- the slide
    def slide(self, steps, times, first=0):
        """The rectangles of `steps` glide into the column one after another, the lit one alone; `times`: seconds for each move,
        starting with number `first` (0 is the first one that moves)."""
        movers = steps.order()[1:][first:first + len(times)]
        for i, t in zip(movers, times):
            self.go({steps.u[i]: 1.0}, t=t, rate=ease_in_out_sine)

    def slide_all(self, steps, t):
        """All of them at once."""
        self.go({steps.u[i]: 1.0 for i in steps.order()[1:]}, t=t, rate=ease_in_out_sine)


__all__ = [n for n in dir() if not n.startswith("__")]
