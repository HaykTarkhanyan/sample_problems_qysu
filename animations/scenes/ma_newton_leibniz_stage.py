"""The stage of the video on the area function (scenes/ma_newton_leibniz_narrated.py). No Armenian text here; it is in the scene file.

    d = Duo(COSINE, ...)                        the function above, its area function below, one horizontal scale, one wall
    d.k.x                                       the place of the wall: area, wall, guide, point and the lower graph follow it
    Lens(d, ...)                                the strip between x and x + h enlarged, always equally wide
    Bars(d), Tank(d)                            at the side, at the scale of the lower plot
    scene.go({d.k.x: 1.0}, t=0.8)               one play from a dictionary {tracker: value}

Fixed shapes get new points every frame, nothing is swapped while an animation runs (_learnings/2026-12-22-2001). The drawing helpers
(Shape, Glow, Shown, Drawn, go, think) are those of ma_darboux_stage.py, so that the two videos, which belong together, look alike.
All heights come from the functions; the numbers are checked in math_analysis/active_videos/newton_leibniz/check_numbers.py.
"""
import sys
import weakref
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, CapStyleType, Circle, LineJointType, ManimColor, MathTex, RoundedRectangle, ValueTracker, VGroup, VMobject, config, linear, logger,
    smooth, squish_rate_func, there_and_back,
)
from manim.utils.rate_functions import ease_in_out_sine, ease_out_sine  # noqa: E402,F401

from _discrete import pause_icon  # noqa: E402
from _la3d import Glyphs, Pool, whole_frames  # noqa: E402
from _template import BG, BLUE, INK, MUTED, ORANGE, RED, HouseScene, fit, label  # noqa: E402,F401
from narration import NarratedScene  # noqa: E402

# ---------------------------------------------------------------- fixed places
X0, WIDE = -6.30, 7.0                                     # left edge and width of both plots
TOP1, LOW1 = 3.28, 0.62                                   # the upper plot
TOP2, LOW2 = -0.42, -3.20                                 # the lower plot
MID = 0.17                                                # the row of tick names between them
GAP = 0.33                                                # half of the height that dashed verticals leave free there
SIDE_X = 1.42                                             # bars and tank at the side of the lower plot
PANEL = 2.45                                              # left edge of everything on the right
PAUSE_Y = -2.1                                            # the pause sign: place and look of scenes/skew_lines_narrated.py
FOOT = -3.70                                              # the line at the bottom


def mix(a, b, u):
    return a + (b - a) * u


def clip01(u):
    return np.clip(u, 0.0, 1.0)


def calm(u, e=0.16):
    """A constant speed with a soft start and a soft end (e: their share of the time)."""
    u, top = float(u), 1 / (1 - e)
    if u < e:
        return top * u * u / (2 * e)
    if u > 1 - e:
        return 1 - top * (1 - u) ** 2 / (2 * e)
    return top * (u - e / 2)


# ---------------------------------------------------------------- the functions

class Fn:
    """A function in pieces [(from, to, f)] on [a, b] and its exact area function F."""

    def __init__(self, pieces, F):
        self.pieces, self.F = pieces, F
        self.a, self.b = pieces[0][0], pieces[-1][1]

    def f(self, q):
        """The value; at a point between two pieces that of the right one."""
        for a, b, g in self.pieces[::-1]:
            if q >= a - 1e-12:
                return float(g(min(q, b)))
        return float(self.pieces[0][2](self.a))

    def spans(self, a, b, n=150):
        """Sampled pieces of the graph between a and b as (q, f(q))."""
        out = []
        for u, v, g in self.pieces:
            lo, hi = max(a, u), min(b, v)
            if hi - lo > 1e-9:
                q = np.linspace(lo, hi, max(3, int(n * (hi - lo) / (self.b - self.a)) + 3))
                out.append((q, np.array([g(p) for p in q], float)))
        return out


def _line(p, q):
    return lambda t: p[1] + (q[1] - p[1]) * (t - p[0]) / (q[0] - p[0])


def _tank(x):
    """3 litres and the area under the broken line from 0 to x, exact."""
    if x <= 1:
        return 3 + x * x
    if x <= 2:
        return 5 - (2 - x) ** 2
    if x <= 3:
        return 5 - (x - 2) ** 2 / 2
    return 4 + (4 - x) ** 2 / 2


CORNERS = [(0.0, 0.0), (1.0, 2.0), (2.0, 0.0), (3.0, -1.0), (4.0, 0.0)]
PARABOLA = Fn([(0.0, 1.25, lambda t: t * t)], lambda x: x ** 3 / 3)
COSINE = Fn([(0.0, 2 * np.pi, np.cos)], np.sin)
WAVE = Fn([(0.0, 4.0, lambda t: 1 + 0.8 * np.sin(1.5 * t))], lambda x: x + 8 / 15 * (1 - np.cos(1.5 * x)))
STEP = Fn([(0.0, 1.0, lambda t: 1.0), (1.0, 2.0, lambda t: 3.0)], lambda x: x if x <= 1 else 3 * x - 2)
ARCH = Fn([(0.0, np.pi, np.sin)], lambda x: 1 - np.cos(x))
FLOW = Fn([(p[0], q[0], _line(p, q)) for p, q in zip(CORNERS, CORNERS[1:])], _tank)


# ---------------------------------------------------------------- paths (as in ma_darboux_stage.py)

def rgba(color, opacity):
    return np.array([[*ManimColor(color).to_rgb(), float(opacity)]])


def blend(c1, c2, u):
    a, b = ManimColor(c1).to_rgb(), ManimColor(c2).to_rgb()
    return ManimColor.from_rgb(tuple(a + (b - a) * clip01(u)))


def signed(v, soft=0.05):
    """The colour of a height: BLUE above the axis, ORANGE below it, INK on it."""
    return blend(INK, BLUE if v > 0 else ORANGE, abs(v) / soft)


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


def upright(x, y0, y1, step=0.17):
    """A dashed vertical that leaves the row of tick names free."""
    y0, y1 = min(y0, y1), max(y0, y1)
    out = [dashes((x, u), (x, v), step) for u, v in ((y0, min(y1, MID - GAP)), (max(y0, MID + GAP), y1)) if v - u > 0.05]
    return join(*out)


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
    size = float(np.linalg.norm(b - a))
    if size < 0.02:
        return NOTHING
    d = (b - a) / size
    s = np.array([-d[1], d[0]])
    tip = min(tip, 0.5 * size)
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
        round_ = dict(cap_style=CapStyleType.ROUND, joint_type=LineJointType.ROUND)          # a mitred join would put a spike on the arrow tips
        super().__init__(*[Shape(**round_) for _ in range(len(self.LAYERS) + 1)])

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


def bump(u):
    """Up, a moment at the top, and back."""
    return smooth(float(np.clip(3.0 * min(u, 1 - u), 0, 1)))


def lit(v=1.0, a=0.0, b=1.0):
    """The target v and back again between the shares a and b of the play: something answers the voice."""
    return (v, a, b, bump)


def tex(s, size=34, color=INK):
    return MathTex(s, font_size=size, color=color)


def parts(*items, size=34):
    """A formula from (tex, colour) pairs."""
    m = MathTex(*[t for t, _ in items], font_size=size)
    for piece, (_, c) in zip(m, items):
        piece.set_color(c)
    return m


def tex_groups(items, size=34):
    """One formula whose pieces can be found by their number."""
    return MathTex(*items, font_size=size)


def strike(mob, pad=0.05):
    """A slanting line through a piece of a formula: it cancels."""
    (x0, y0), (x1, y1) = mob.get_corner(DOWN + LEFT)[:2], mob.get_corner(-DOWN - LEFT)[:2]
    return still(strokes([[x0 - pad, y0 - pad]], [[x1 + pad, y1 + pad]]), stroke=(INK, 3.2))


def row(*mobs, buff=0.16):
    return VGroup(*mobs).arrange(RIGHT, buff=buff)


def lines(texts, size=26, color=INK, buff=0.12):
    return VGroup(*[label(t, size, color) for t in texts]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def at_left(mob, x, y, width=4.4):
    fit(mob, width)
    return mob.move_to([x, y, 0], aligned_edge=LEFT)


def at_mid(mob, x, y):
    return mob.move_to([x, y, 0])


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
    """INK, not RED: red is the difference of the two columns."""
    m = VMobject(stroke_color=INK, stroke_width=width, cap_style=CapStyleType.ROUND)
    m.points = strokes([[-r, -r], [-r, r]], [[r, r], [r, -r]])
    return m.shift(np.array([*at[:2], 0.0]))


def check(at, size=42):
    return tex(r"\checkmark", size, INK).move_to([*at[:2], 0])


# ---------------------------------------------------------------- two plots, one wall

class Duo(VGroup):
    """The function f above and its area function F below, over the same points; everything follows the wall k.x.

    Knobs (0 to 1 unless said otherwise): axes, low (the axes of the two plots), graph (how much of f is drawn), grapha (its strength),
    x (place of the wall), l (left end of the area), area (its strength), new (the newest strip a little brighter), wall, guide, dot,
    trace (strength of the lower graph), to (how far it is drawn; with `link` always as far as the wall), tan (tangent of F at the wall),
    h (a step, any sign), strip (the strip between x and x + h), rise (the growth of F over it, a BLUE bar: the same amount), sec (the
    secant of F over it), phi (F shifted up by C), grid,
    lf, lF, lP (the graph of f, of F, of the shifted F lights up).
    """
    KNOBS = dict(axes=1.0, low=0.0, graph=1.0, grapha=1.0, x=None, l=None, area=0.0, new=0.0, wall=0.0, guide=0.0, dot=0.0, trace=0.0,
                 to=None, tan=0.0, h=0.0, strip=0.0, rise=0.0, sec=0.0, phi=0.0, C=1.0, grid=0.0, lf=0.0, lF=0.0, lP=0.0)

    def __init__(self, fn, base1, unit1, base2=LOW2, unit2=1.0, ticks=(), up=(), down=(), names=("t", "x"), solo=False, tick_y=MID,
                 range1=(LOW1, TOP1), range2=(LOW2, TOP2), left_tick=False, **start):
        super().__init__()
        self.fn, self.base1, self.unit1, self.base2, self.unit2 = fn, base1, unit1, base2, unit2
        self.ticks, self.ups, self.downs, self.solo = ticks, up, down, solo
        self.range1, self.range2 = range1, range2
        self.link = True
        self.op = ValueTracker(0.0)
        self.op.owner = weakref.ref(self)
        first = {**self.KNOBS, "x": fn.a, "l": fn.a, "to": fn.a, **start}
        self.k = SimpleNamespace(**{name: ValueTracker(float(v)) for name, v in first.items()})
        self.s = {}
        for name, kind, z in (("grid", Shape, 0.0), ("plus", Shape, 0.2), ("minus", Shape, 0.21), ("newest", Shape, 0.22), ("strip", Shape, 0.3),
                              ("axes", Shape, 0.5), ("axes2", Shape, 0.51), ("guide", Shape, 1.0), ("level", Shape, 1.1), ("rise", Glow, 2.5), ("phi", Glow, 2.6), ("trace", Glow, 2.8), ("graph", Glow, 3.0),
                              ("sec", Glow, 3.1), ("tan", Glow, 3.2), ("hollow", Shape, 3.25), ("full", Shape, 3.26), ("wall2", Glow, 3.3),
                              ("wall", Glow, 3.4), ("foot", GlowDot, 3.5), ("dot2", GlowDot, 3.55), ("dot", GlowDot, 3.6)):
            self.s[name] = kind()
            self.s[name].set_z_index(z)
            self.add(self.s[name])
        self.names, self.names2 = [], []                             # those of the upper axes, those of the lower ones
        for q, t in ticks:
            self.names.append(at_mid(tex(t, 28, MUTED), float(self.X(q)) - (0.0 if q > fn.a or not left_tick else 0.14), tick_y))
        for v, t in up:
            m = tex(t, 28, MUTED)
            self.names.append(at_mid(m, X0 - 0.14 - m.width / 2, float(self.Y(v))))
        for v, t in down:
            m = tex(t, 28, MUTED)
            self.names2.append(at_mid(m, X0 - 0.14 - m.width / 2, float(self.Z(v))))
        self.names.append(at_mid(tex(names[0], 30, MUTED), X0 + WIDE + 0.36, base1 - 0.26))
        if not solo:
            self.names2.append(at_mid(tex(names[1], 30, MUTED), X0 + WIDE + 0.36, base2 - 0.02 + (0.26 if base2 < -3 else -0.26)))
        for m in (*self.names, *self.names2):
            m.set_z_index(6)
            self.add(m)
        self.add_updater(Duo.follow)
        self.follow()

    # ---- the two maps
    def X(self, q):
        return X0 + WIDE * (np.asarray(q, float) - self.fn.a) / (self.fn.b - self.fn.a)

    def Y(self, v):
        return self.base1 + self.unit1 * np.asarray(v, float)

    def Z(self, v):
        return self.base2 + self.unit2 * np.asarray(v, float)

    def on_f(self, q):
        return np.array([float(self.X(q)), float(self.Y(self.fn.f(q))), 0.0])

    def on_F(self, q, c=0.0):
        return np.array([float(self.X(q)), float(self.Z(self.fn.F(q) + c)), 0.0])

    # ---- pieces of the picture
    def region(self, a, b, sign):
        """The part of the area between a and b above (sign 1) or below (-1) the axis."""
        out = []
        for q, v in self.fn.spans(a, b):
            v = np.maximum(v, 0) if sign > 0 else np.minimum(v, 0)
            if np.abs(v).max() > 1e-9:
                x, y = self.X(q), self.Y(v)
                p = np.vstack([[x[0], self.base1], np.column_stack([x, y]), [x[-1], self.base1], [x[0], self.base1]])
                out.append(corners(p))
        return join(*out)

    def curve(self, a, b, c=0.0, n=160):
        if b - a < 1e-6:
            return NOTHING
        q = np.unique(np.concatenate([np.linspace(a, b, max(3, int(n * (b - a) / (self.fn.b - self.fn.a)) + 3)),
                                      [u for u, _, _ in self.fn.pieces if a < u < b]]))
        return corners(np.column_stack([self.X(q), self.Z([self.fn.F(p) + c for p in q])]))

    def line_at(self, q, rise, half, c=0.0):
        """A straight piece through the point of F at q with the slope `rise` in the units of the plot."""
        d = np.array([WIDE / (self.fn.b - self.fn.a), self.unit2 * rise])
        d = d / np.linalg.norm(d) * half
        p = self.on_F(q, c)[:2]
        back, ahead = min(1.0, (p[0] - X0 + 0.02) / d[0]), min(1.0, (X0 + WIDE + 0.25 - p[0]) / d[0])      # it stays inside the plot
        return strokes([p - back * d], [p + ahead * d])

    def follow(self):
        a = self.op.get_value()
        s, fn = self.s, self.fn
        if a < 0.004:
            for m in s.values():
                m.clear()
            for m in (*self.names, *self.names2):
                m.set_opacity(0.0)
            return
        v = SimpleNamespace(**{n: t.get_value() for n, t in vars(self.k).items()})
        o1, o2 = a * v.axes, a * v.low
        (l1, t1), (l2, t2) = self.range1, self.range2
        xr = X0 + WIDE + 0.24
        tick = [strokes([[self.X(q), self.base1 - 0.08]], [[self.X(q), self.base1 + 0.08]]) for q, _ in self.ticks]
        tick += [strokes([[X0 - 0.08, self.Y(u)]], [[X0 + 0.08, self.Y(u)]]) for u, _ in self.ups]
        upper = join(strokes([[X0, self.base1], [X0, l1]], [[xr, self.base1], [X0, t1 + 0.14]]), *tick)
        tick = [strokes([[self.X(q), self.base2 - 0.08]], [[self.X(q), self.base2 + 0.08]]) for q, _ in self.ticks]
        tick += [strokes([[X0 - 0.08, self.Z(u)]], [[X0 + 0.08, self.Z(u)]]) for u, _ in self.downs]
        lower = NOTHING if self.solo or o2 < 0.004 else join(strokes([[X0, self.base2], [X0, l2]], [[xr, self.base2], [X0, t2 + 0.14]]), *tick)
        s["axes"].put(upper, stroke=(MUTED, 2.4, o1))
        s["axes2"].put(lower, stroke=(MUTED, 2.4, o2))
        for m in self.names:
            m.set_opacity(o1)
        for m in self.names2:
            m.set_opacity(o2)
        if v.grid > 0.01:
            s["grid"].put(join(*[upright(float(self.X(q)), l2, t1, 0.13) for q, _ in self.ticks if q > fn.a]), stroke=(MUTED, 1.4, 0.45 * v.grid * a))
        else:
            s["grid"].clear()
        # the graph of f, piece by piece; between two pieces a hollow and a full dot
        reach = mix(fn.a, fn.b, v.graph)
        g = v.grapha * a
        s["graph"].put(join(*[corners(np.column_stack([self.X(q), self.Y(w)])) for q, w in fn.spans(fn.a, reach)]) if v.graph > 0.004 else NOTHING,
                       INK, 4.0 + 1.6 * v.lf, g, glow=0.40 + 1.5 * v.lf)
        jumps = [(p[1], float(p[2](p[1])), float(q[2](q[0]))) for p, q in zip(fn.pieces, fn.pieces[1:]) if abs(p[2](p[1]) - q[2](q[0])) > 1e-9 and reach > q[0]]
        s["hollow"].put(join(*[discs(self.X(q), self.Y(u), 0.085) for q, u, _ in jumps]), fill=(BG, g), stroke=(INK, 3.0, g))
        s["full"].put(join(*[discs(self.X(q), self.Y(w), 0.085) for q, _, w in jumps]), fill=(INK, g))
        # the area
        x, h = v.x, v.h
        for name, sign, color in (("plus", 1, BLUE), ("minus", -1, ORANGE)):
            s[name].put(self.region(v.l, x, sign) if v.area > 0.004 and x > v.l else NOTHING, fill=(color, 0.32 * v.area * a))
        fx = fn.f(x)
        if v.new > 0.01 and x - v.l > 0.01:
            u = max(v.l, x - 0.028 * (fn.b - fn.a))
            s["newest"].put(self.region(u, x, 1 if fx > 0 else -1), fill=(BLUE if fx > 0 else ORANGE, 0.40 * v.new * a))
        else:
            s["newest"].clear()
        if v.strip > 0.004 and abs(h) > 1e-9:
            u, w = min(x, x + h), max(x, x + h)
            s["strip"].put(self.region(u, w, 1), fill=(BLUE, 0.62 * v.strip * a))
            s["wall2"].put(strokes([[self.X(x + h), self.base1]], [[self.X(x + h), self.Y(fn.f(x + h))]]), BLUE, 2.6, v.strip * a, glow=0.4)
        else:
            s["strip"].clear(), s["wall2"].clear()
        # the wall and what hangs on it
        xs, foot = float(self.X(x)), float(self.Y(fx))
        if v.wall > 0.004:
            s["wall"].put(strokes([[xs, self.base1]], [[xs, foot]]) if abs(foot - self.base1) > 0.02 else NOTHING, signed(fx), 6.5, v.wall * a, glow=1.0)
            s["foot"].put(xs, self.base1, 0.062, INK, v.wall * a, glow=0.5)
        else:
            s["wall"].clear(), s["foot"].clear()
        if self.solo:
            return
        p = self.on_F(x)
        s["guide"].put(upright(xs, min(self.base1, foot) - 0.05, p[1] + 0.1) if v.guide > 0.01 else NOTHING, stroke=(MUTED, 2.2, v.guide * a))
        to = x if self.link else v.to
        s["trace"].put(self.curve(fn.a, to) if v.trace > 0.004 else NOTHING, INK, 5.2 + 1.8 * v.lF, v.trace * a, glow=0.95 + 1.4 * v.lF)
        s["phi"].put(self.curve(fn.a, fn.b, v.C) if v.phi > 0.004 else NOTHING, INK, 3.2 + 1.6 * v.lP, v.phi * a, glow=1.7 * v.lP)
        if v.dot > 0.004:
            s["dot"].put(p[0], p[1], 0.085, INK, v.dot * a, glow=1.1)
        else:
            s["dot"].clear()
        s["tan"].put(self.line_at(x, fx, 1.05) if v.tan > 0.004 else NOTHING, signed(fx), 5.0, v.tan * a, glow=0.8)
        if v.rise > 0.004 and abs(h) > 1e-9:
            q = self.on_F(x + h)
            s["level"].put(dashes(p[:2], (q[0], p[1]), 0.12), stroke=(MUTED, 2.2, v.rise * a))
            s["rise"].put(strokes([[q[0], p[1]]], [[q[0], q[1]]]), BLUE, 5.5, v.rise * a, glow=0.7)
        else:
            s["level"].clear(), s["rise"].clear()
        if v.sec > 0.004 and abs(h) > 1e-9:
            q = self.on_F(x + h)
            d = (q - p)[:2] / np.linalg.norm(q - p) * (1 if h > 0 else -1)
            s["sec"].put(strokes([p[:2] - 1.0 * d], [q[:2] + 1.0 * d] if h > 0 else [p[:2] + 1.0 * d]), INK, 2.8, 0.85 * v.sec * a, glow=0.0)
            s["dot2"].put(q[0], q[1], 0.07, INK, v.sec * a, glow=0.5)
        else:
            s["sec"].clear(), s["dot2"].clear()


# ---------------------------------------------------------------- the strip under a lens

class Lens(Drawn):
    """The strip between x and x + h of a Duo, enlarged to a fixed width; heights from the axis up at a fixed scale. The lower column is
    BLUE, the piece up to the upper one RED. Works for functions that are monotone on the strip: the bounds are the values at its ends.

    Knobs: g (the lens opens out of the strip), lev (the two bounds as dashed levels), red (strength of the RED piece); lights: lo, hi (the
    top of the lower and of the upper column), wid (the width), hts (the heights at the two ends), run with runa (a dot on the graph)."""
    BOX = (PANEL, PANEL + 4.35, 0.52, 3.62)
    HALF = 0.92

    def __init__(self, duo, unit, base=1.10, mid=None):
        self.d, self.unit, self.base = duo, unit, base
        self.mid = (self.BOX[0] + self.BOX[1]) / 2 if mid is None else mid
        layers = [("shapes", t) for t in ("rays", "back", "swept", "blue", "red", "axis")]
        layers += [("glows", "graph"), ("shapes", "edges"), ("glows", "wall"), ("shapes", "levels"), ("shapes", "frame"), ("glows", "light"), ("dots", "run")]
        super().__init__(self.picture, layers, z=4.4, g=0.0, lev=0.0, red=1.0, lo=0.0, hi=0.0, wid=0.0, hts=0.0, run=0.0, runa=0.0)

    def ends(self):
        """The two ends of the strip and the values there, from left to right."""
        x, h = self.d.k.x.get_value(), self.d.k.h.get_value()
        u, w = min(x, x + h), max(x, x + h)
        return u, w, self.d.fn.f(u), self.d.fn.f(w)

    def y(self, v):
        return self.base + self.unit * v

    def picture(self, s, v):
        d, a = self.d, v.a
        x, h = d.k.x.get_value(), d.k.h.get_value()
        if abs(h) < 1e-9:
            h = 1e-9
        u, w, fu, fw = min(x, x + h), max(x, x + h), None, None
        fu, fw = d.fn.f(u), d.fn.f(w)
        X = lambda q: self.mid + (np.asarray(q, float) - (u + w) / 2) / (w - u) * 2 * self.HALF
        bx0, bx1, by0, by1 = self.BOX
        o = a * float(clip01(v.g * 1.8))
        # out of the strip in the plot
        cx, cy = float(d.X((u + w) / 2)), float(d.Y(max(fu, fw) / 2))
        g = v.g
        rect = (mix(cx - 0.05, bx0, g), mix(cx + 0.05, bx1, g), mix(cy - 0.1, by0, g), mix(cy + 0.1, by1, g))
        s["back"].put(boxes(*rect), fill=(BG, 0.98 * o))
        s["frame"].put(boxes(*rect), stroke=(INK, 1.8, 0.75 * o))
        top = float(d.Y(fw))
        s["rays"].put(strokes([[d.X(w), top], [d.X(w), d.base1]], [[rect[0], rect[3]], [rect[0], rect[2]]]), stroke=(INK, 1.3, 0.35 * o))
        o = a * float(clip01(v.g * 3 - 2))                           # the inside comes when the lens is open
        if o < 0.004:
            for name in ("swept", "blue", "red", "axis", "graph", "edges", "wall", "levels", "light", "run"):
                s[name].clear()
            return
        lo, hi = min(fu, fw), max(fu, fw)
        xl, xr, base = float(X(u)), float(X(w)), self.base
        more = (bx1 - bx0) / 2 - self.HALF - 0.42                      # how far the graph goes on at both sides
        q = np.linspace(u - more / (2 * self.HALF) * (w - u), w + more / (2 * self.HALF) * (w - u), 60)
        q = np.clip(q, d.fn.a, d.fn.b)
        curve = np.column_stack([X(q), [self.y(d.fn.f(p)) for p in q]])
        left = curve[curve[:, 0] < xl]
        s["swept"].put(corners(np.vstack([[left[0][0], base], left, [xl, self.y(fu)], [xl, base], [left[0][0], base]])) if len(left) > 1 else NOTHING,
                       fill=(BLUE, 0.16 * o))
        s["blue"].put(boxes(xl, xr, base, self.y(lo)), fill=(BLUE, 0.46 * o))
        s["red"].put(boxes(xl, xr, self.y(lo), self.y(hi)) if (hi - lo) * self.unit > 0.004 else NOTHING, fill=(RED, 0.55 * v.red * o))
        s["edges"].put(boxes(xl, xr, base, self.y(hi)), stroke=(INK, 2.2, 0.9 * o))
        s["axis"].put(join(strokes([[curve[0][0], base]], [[curve[-1][0], base]]), strokes([[xl, base - 0.08], [xr, base - 0.08]], [[xl, base], [xr, base]])),
                      stroke=(MUTED, 2.4, o))
        s["graph"].put(corners(curve), INK, 4.0, o, glow=0.4)
        xw = xl if h > 0 else xr
        s["wall"].put(strokes([[xw, base]], [[xw, self.y(fu if h > 0 else fw)]]), BLUE, 6.5, o, glow=0.8)
        s["levels"].put(join(dashes((xl - 0.42, self.y(lo)), (xr + 0.42, self.y(lo)), 0.12), dashes((xl - 0.42, self.y(hi)), (xr + 0.42, self.y(hi)), 0.12))
                        if v.lev > 0.01 else NOTHING, stroke=(INK, 2.2, 0.9 * v.lev * o))
        lines_ = [(v.lo, (xl, self.y(lo)), (xr, self.y(lo))), (v.hi, (xl, self.y(hi)), (xr, self.y(hi))), (v.wid, (xl, base), (xr, base)),
                  (v.hts, (xl, base), (xl, self.y(fu))), (v.hts, (xr, base), (xr, self.y(fw)))]
        on_ = [(p, q) for w_, p, q in lines_ if w_ > 0.01]
        s["light"].put(strokes([p for p, _ in on_], [q for _, q in on_]) if on_ else NOTHING, INK, 6.0, max(w_ for w_, _, _ in lines_) * o, glow=1.3)
        if v.runa > 0.01:
            q = u + v.run * (w - u)
            s["run"].put(float(X(q)), self.y(d.fn.f(q)), 0.085, INK, v.runa * o, glow=1.2)
        else:
            s["run"].clear()


# ---------------------------------------------------------------- at the side: three bars, a tank

class Bars(Drawn):
    """What the area of the cosine has gained, lost and gained again; the moving end is always at the height of the point on F."""

    def __init__(self, duo):
        self.d = duo
        super().__init__(self.picture, [("shapes", "zero"), ("shapes", "plus"), ("shapes", "minus"), ("shapes", "level")], z=2.4, level=1.0, lit=0.0)

    def picture(self, s, v):
        d, a = self.d, v.a
        x, H = d.k.x.get_value(), np.pi / 2
        at = lambda i: (SIDE_X + 0.27 * i, SIDE_X + 0.27 * i + 0.21)
        s["zero"].put(strokes([[SIDE_X - 0.10, d.base2]], [[SIDE_X + 0.85, d.base2]]), stroke=(MUTED, 2.2, a))
        plus, minus = [], []
        for i, (u, w) in enumerate(((0, H), (H, 3 * H), (3 * H, 4 * H))):
            if x > u + 1e-6:
                y0, y1 = float(d.Z(np.sin(u))), float(d.Z(np.sin(min(x, w))))
                (minus if i == 1 else plus).append(boxes(*at(i), y0, y1))
        s["plus"].put(join(*plus), fill=(BLUE, (0.55 + 0.45 * v.lit) * a), stroke=(BLUE, 2.4 + 4.0 * v.lit, a))
        s["minus"].put(join(*minus), fill=(ORANGE, (0.55 + 0.45 * v.lit) * a), stroke=(ORANGE, 2.4 + 4.0 * v.lit, a))
        i = 0 if x < H else 1 if x < 3 * H else 2
        y = float(d.Z(np.sin(x)))
        s["level"].put(dashes((float(d.X(x)) + 0.16, y), (at(i)[0] - 0.04, y), 0.13), stroke=(MUTED, 1.8, 0.9 * v.level * a))


class Tank(Drawn):
    """A tank at the scale of the lower plot: its level is always at the height of the point on V."""

    def __init__(self, duo, ticks=(3, 4, 5)):
        self.d = duo
        self.x0, self.x1 = SIDE_X, SIDE_X + 0.62
        self.tags = [at_mid(tex(str(t), 28, MUTED), self.x1 + 0.22, float(duo.Z(t))) for t in ticks]
        self.marks = ticks
        super().__init__(self.picture, [("shapes", "water"), ("glows", "level"), ("shapes", "wall")], z=2.4, extra=self.tags)

    def picture(self, s, v):
        d, a = self.d, v.a
        y0, y = d.base2, float(d.on_F(d.k.x.get_value())[1])
        top = float(d.Z(5.7))
        s["water"].put(boxes(self.x0, self.x1, y0, y), fill=(BLUE, 0.40 * a))
        s["level"].put(strokes([[self.x0 + 0.03, y]], [[self.x1 - 0.03, y]]), BLUE, 4.5, a, glow=0.7)
        s["wall"].put(join(strokes([[self.x0, top], [self.x0, y0], [self.x1, y0]], [[self.x0, y0], [self.x1, y0], [self.x1, top]]),
                           *[strokes([[self.x1 - 0.12, d.Z(t)]], [[self.x1, d.Z(t)]]) for t in self.marks]), stroke=(INK, 3.0, 0.9 * a))
        for m in self.tags:
            m.set_opacity(a)


class Runner(Drawn):
    """A point at k.q that runs along the graphs of a Duo. Knobs: onf, onF (the dot above, below), wall (the height of f there), tan (the
    tangent of F there, its slope is that height), tan2 (the tangent of F + C there); near `gap` the tangent fades: a corner has none."""

    def __init__(self, duo, gap=None, **knobs):
        self.d, self.gap = duo, gap
        layers = [("glows", "wall"), ("glows", "tan"), ("glows", "tan2"), ("dots", "f"), ("dots", "F")]
        super().__init__(self.picture, layers, z=3.7, **{"q": duo.fn.a, "onf": 0.0, "onF": 0.0, "wall": 0.0, "tan": 0.0, "tan2": 0.0, **knobs})

    def picture(self, s, v):
        d, q = self.d, v.q
        fq = d.fn.f(q)
        near = 1.0 if self.gap is None else float(clip01((abs(q - self.gap) - 0.06) * 9))
        x, y = float(d.X(q)), float(d.Y(fq))
        s["wall"].put(strokes([[x, d.base1]], [[x, y]]) if v.wall > 0.01 and abs(y - d.base1) > 0.02 else NOTHING, signed(fq), 6.0, v.wall * v.a, glow=1.0)
        s["tan"].put(d.line_at(q, fq, 0.95) if v.tan * near > 0.01 else NOTHING, signed(fq), 5.0, v.tan * near * v.a, glow=0.9)
        s["tan2"].put(d.line_at(q, fq, 0.95, d.k.C.get_value()) if v.tan2 > 0.01 else NOTHING, signed(fq), 5.0, v.tan2 * v.a, glow=0.9)
        s["f"].put(x, y, 0.085, INK, v.onf * v.a, glow=1.2)
        p = d.on_F(q)
        s["F"].put(p[0], p[1], 0.085, INK, v.onF * v.a, glow=1.2)


# ---------------------------------------------------------------- live numbers

class Live(VGroup):
    """A number that follows a function of the trackers: decimal comma, the colour of its sign; before it an equals sign when the number
    is whole, else the sign for "about"."""

    def __init__(self, value, x, y, size=36, digits=2):
        super().__init__()
        self.value, self.at, self.digits, self.size = value, (x, y), digits, size
        self.op = ValueTracker(0.0)
        self.op.owner = weakref.ref(self)
        self.glyphs, self.pool = Glyphs.of(size), Pool(14)
        self.signs = [tex(t, size) for t in ("=", r"\approx")]
        for m in self.signs:
            m.move_to([x + m.width / 2, y, 0])
            m.set_z_index(6)
        self.pool.set_z_index(6)
        self.add(self.pool, *self.signs)
        self.layout_ok = True                                       # its digits are copied paths, not texts
        self.add_updater(Live.follow)
        self.follow()

    def follow(self):
        a = self.op.get_value()
        if a < 0.004:
            self.pool.draw([])
            for m in self.signs:
                m.set_opacity(0.0)
            return
        v = float(self.value())
        r = round(v, self.digits)
        whole = abs(v - round(v)) < 5e-4
        text = str(abs(int(round(v)))) if whole else f"{abs(r):.{self.digits}f}".replace(".", ",")
        if r < 0:
            text = "-" + text
        color = signed(v)
        for m, shown in zip(self.signs, (whole, not whole)):
            m.set_fill(color, opacity=a if shown else 0.0)
        x = self.at[0] + self.signs[1].width + 0.18
        self.pool.draw(self.glyphs.text(text, x, self.at[1] - 0.0038 * self.size, color, a)[0])


# ---------------------------------------------------------------- small pictures

def hook_columns(duo, n=8, b=1.0):
    """Lower and upper columns of n equal parts under an increasing function, as in the Darboux video: lower BLUE, difference RED."""
    p = b * np.arange(n + 1) / n
    lo, hi = np.array([duo.fn.f(q) for q in p[:-1]]), np.array([duo.fn.f(q) for q in p[1:]])
    x = duo.X(p)

    def draw(s, v):
        gl, gu = clip01(v.low * n - np.arange(n)), v.up
        s["low"].put(boxes(x[:-1], x[1:], duo.base1, mix(duo.base1, duo.Y(lo), gl)), fill=(BLUE, 0.36 * v.a), stroke=(BLUE, 2.4, v.a * float(clip01(v.low * 8))))
        top = mix(duo.Y(1.0), duo.Y(hi), gu)
        s["red"].put(boxes(x[:-1], x[1:], duo.Y(lo), top), fill=(RED, 0.50 * v.a * v.up))
        s["up"].put(boxes(x[:-1], x[1:], duo.base1, top) if v.up > 0.01 else NOTHING, stroke=(INK, 2.0, 0.85 * v.a * float(clip01(v.up * 5))))
    return Drawn(draw, [("shapes", "low"), ("shapes", "red"), ("shapes", "up")], z=2.0, low=0.0, up=0.0)


def side_strips(duo, at=1.0):
    """The two strips at the jump, between 1 - h and 1 and between 1 and 1 + h (k.h)."""
    def draw(s, v):
        h = v.h
        s["strips"].put(join(duo.region(at - h, at, 1), duo.region(at, at + h, 1)) if h > 1e-3 else NOTHING, fill=(BLUE, 0.60 * v.a))
        both = join(boxes(duo.X(at - h), duo.X(at), duo.base1, duo.Y(duo.fn.f(at - 0.01))) if v.la > 0.01 else NOTHING,
                    boxes(duo.X(at), duo.X(at + h), duo.base1, duo.Y(duo.fn.f(at))) if v.ra > 0.01 else NOTHING)
        s["lit"].put(both if h > 1e-3 else NOTHING, fill=(BLUE, 0.55 * max(v.la, v.ra) * v.a), stroke=(INK, 3.5, max(v.la, v.ra) * v.a))
        s["rim"].put(boxes(duo.X([at - h, at]), duo.X([at, at + h]), duo.base1, duo.Y([duo.fn.f(at - 0.01), duo.fn.f(at)])) if h > 1e-3 else NOTHING,
                     stroke=(BLUE, 2.6, v.a))
    return Drawn(draw, [("shapes", "strips"), ("shapes", "rim"), ("shapes", "lit")], z=2.0, h=0.25, la=0.0, ra=0.0)


def guides(duo, h, names):
    """MUTED guides through both plots at 1 - h, 1, 1 + h, with their names in the row between the plots."""
    def draw(s, v):
        out = []
        for q, m in zip((1 - v.h, 1.0, 1 + v.h), names):
            x = float(duo.X(q))
            out.append(upright(x, LOW2, TOP1, 0.14))
            m.move_to([x, MID, 0]).set_opacity(v.a * v.nm if m is not names[1] else 0.0)      # the 1 is a tick name of the plot
        s["g"].put(join(*out), stroke=(MUTED, 1.8, 0.8 * v.a))
    return Drawn(draw, [("shapes", "g")], z=1.0, extra=names, h=h, nm=1.0)


def poles():
    """1/t² above and -1/t below on [-1, 1], both cut off at the edge of their plot; at 0 a dashed line, the graphs never meet.
    Knobs: up (the upper graph), low (the lower one), ends (its two ends and the arrow between them), run with runa (two dots that climb
    along the upper graph towards 0), brk (the break at 0 lights up)."""
    base1, unit1, cap1 = LOW1, 0.33, 8.0
    base2, unit2, cap2 = -1.80, 0.36, 3.85
    X = lambda q: X0 + WIDE * (np.asarray(q, float) + 1) / 2
    names = [at_mid(tex(t, 28, MUTED), float(X(q)), MID) for q, t in ((-1, "-1"), (0, "0"), (1, "1"))]
    names += [at_mid(tex("t", 30, MUTED), X0 + WIDE + 0.36, base1 - 0.26), at_mid(tex("t", 30, MUTED), X0 + WIDE + 0.36, base2 - 0.26)]

    def branch(f, cap, side, base, unit, share):
        end = cap ** (-1 / (2 if f == 2 else 1))                     # where the graph leaves the plot
        q = np.linspace(1.0, end, 120)[: max(2, int(120 * share))]
        v = 1 / q ** 2 if f == 2 else -side / q
        return corners(np.column_stack([X(side * q), base + unit * v]))

    def draw(s, v):
        xr = X0 + WIDE + 0.24
        ticks = lambda base: strokes([[X(q), base - 0.08] for q in (-1, 0, 1)], [[X(q), base + 0.08] for q in (-1, 0, 1)])
        s["axes"].put(join(strokes([[X0 - 0.1, base1]], [[xr, base1]]), ticks(base1)), stroke=(MUTED, 2.4, v.a))
        s["axes2"].put(join(strokes([[X0 - 0.1, base2]], [[xr, base2]]), ticks(base2)), stroke=(MUTED, 2.4, v.a * v.lowa))
        s["zero"].put(join(dashes((X(0), base1), (X(0), TOP1 + 0.1), 0.15), dashes((X(0), LOW2), (X(0), TOP2), 0.15) if v.lowa > 0.5 else NOTHING),
                      stroke=(MUTED, 2.0, v.a))
        fill = [branch(2, cap1, side, base1, unit1, v.up) for side in (-1, 1)] if v.up > 0.02 else []
        s["up"].put(join(*fill), INK, 4.0, v.a, glow=0.5)
        s["low"].put(join(*[branch(1, cap2, side, base2, unit2, v.low) for side in (-1, 1)]) if v.low > 0.02 else NOTHING, INK, 5.0, v.a, glow=0.9)
        t = mix(1.0, cap1 ** -0.5, v.run)
        for name, side in (("run1", -1), ("run2", 1)):
            s[name].put(float(X(side * t)), base1 + unit1 / t ** 2, 0.09, INK, v.runa * v.a, glow=1.2)
        s["brk"].put(join(strokes([[X(0), base1]], [[X(0), TOP1 + 0.1]]), strokes([[X(0), LOW2]], [[X(0), TOP2]]) if v.lowa > 0.5 else NOTHING), INK, 4.5,
                     v.brk * v.a, glow=1.4)
        p, q = (float(X(-1)), base2 + unit2), (float(X(1)), base2 - unit2)
        s["end1"].put(*p, 0.09, INK, v.ends * v.a, glow=1.0)
        s["end2"].put(*q, 0.09, INK, v.ends * v.a, glow=1.0)
        s["jump"].put(join(dashes((p[0] + 0.15, p[1]), (q[0], p[1]), 0.14)), stroke=(INK, 1.8, 0.7 * v.ends * v.a))
        s["drop"].put(arrow((q[0], p[1]), (q[0], q[1] + 0.12), 0.14), stroke=(INK, 3.4, v.ends * v.a))
        for m in names[:4]:
            m.set_opacity(v.a)
        names[4].set_opacity(v.a * v.lowa)
    layers = [("shapes", "axes"), ("shapes", "axes2"), ("shapes", "zero"), ("glows", "up"), ("glows", "low"), ("shapes", "jump"), ("shapes", "drop"),
              ("dots", "end1"), ("dots", "end2"), ("glows", "brk"), ("dots", "run1"), ("dots", "run2")]
    out = Drawn(draw, layers, z=2.6, extra=names, up=0.0, low=0.0, lowa=0.0, ends=0.0, run=0.0, runa=0.0, brk=0.0)
    out.X, out.base2, out.unit2 = X, base2, unit2
    return out


def card_picture(kind, x, y, move):
    """The small moving pictures of the takeaway card at (x, y). `move` = (factor, fixed point, shift): where k.move = 1 puts them when the card
    makes room for the open question. 1: the wall sweeps (k.w); 2: height above, slope below (k.q); 3: the area as a bar (k.bar), which
    stands between the two ends of the shifted graph (k.up)."""
    k, about, shift = move[0], np.array(move[1], float), np.array(move[2], float)

    def place(z):
        def to(p):
            if not len(p):
                return p
            return p + z * (about + k * (p - about) + shift - p)
        return to

    def one(s, v):
        T, end = place(v.move), 1.35 * np.pi
        X, Y = (lambda q: x - 0.75 + 1.5 * np.asarray(q) / end), (lambda q: y + 0.42 * np.cos(q))
        q = np.linspace(0, end, 70)
        r = np.linspace(0, max(1e-3, v.w * end), 60)
        area = lambda h: corners(np.vstack([[X(0), y], np.column_stack([X(r), h]), [X(r[-1]), y], [X(0), y]]))
        s["plus"].put(T(area(np.maximum(Y(r), y))), fill=(BLUE, 0.45 * v.a))
        s["minus"].put(T(area(np.minimum(Y(r), y))), fill=(ORANGE, 0.45 * v.a))
        s["axis"].put(T(strokes([[x - 0.8, y]], [[x + 0.85, y]])), stroke=(MUTED, 2.0, v.a))
        s["graph"].put(T(corners(np.column_stack([X(q), Y(q)]))), stroke=(INK, 3.4, v.a))
        s["wall"].put(T(strokes([[X(r[-1]), y]], [[X(r[-1]), Y(r[-1])]])), stroke=(signed(np.cos(r[-1])), 5, v.a))

    def two(s, v):
        T = place(v.move)
        low = lambda q: y - 0.75 + 0.62 * np.asarray(q) ** 1.7
        rise = lambda q: 0.62 * 1.7 * q ** 0.7 / 1.4
        q = np.linspace(0, 1, 40)
        m = np.array([x - 0.7 + 1.4 * v.q, float(low(v.q))])
        d = np.array([1.0, rise(v.q)]) / np.hypot(1.0, rise(v.q)) * 0.46
        s["axis"].put(T(strokes([[x - 0.7, y + 0.10]], [[x + 0.75, y + 0.10]])), stroke=(MUTED, 2.0, v.a))
        s["wall"].put(T(strokes([[m[0], y + 0.10]], [[m[0], y + 0.10 + 1.165 * rise(v.q)]])), stroke=(BLUE, 6, v.a))
        s["graph"].put(T(corners(np.column_stack([x - 0.7 + 1.4 * q, low(q)]))), stroke=(INK, 3.6, v.a))
        s["tan"].put(T(strokes([m - d], [m + d])), stroke=(BLUE, 5, v.a))

    def three(s, v):
        T = place(v.move)
        q = np.linspace(0, 1, 40)
        curve = lambda c: np.column_stack([x - 0.62 + 1.1 * q, y - 0.55 + c + 0.72 * q ** 1.4])
        base = y - 0.55 + 0.38 * v.up
        s["bar"].put(T(boxes(x + 0.52, x + 0.70, base, base + 0.72 * max(v.bar, 1e-3))), fill=(BLUE, 0.75 * v.a), stroke=(BLUE, 2, v.a))
        s["axis"].put(T(strokes([[x - 0.66, y - 0.55]], [[x + 0.80, y - 0.55]])), stroke=(MUTED, 2.0, v.a))
        s["low"].put(T(corners(curve(0.0))), stroke=(INK, 3.6, v.a))
        s["high"].put(T(corners(curve(0.38))), stroke=(INK, 2.0 + 1.6 * v.up, v.a))
        s["level"].put(T(dashes((x - 0.62, y - 0.17), (x + 0.70, y - 0.17), 0.10)), stroke=(INK, 1.8, v.up * v.a))
        s["ends"].put(T(discs([x - 0.62, x + 0.48], [y - 0.17, y + 0.55], 0.055)), fill=(INK, v.up * v.a))
    draw, names, knobs = {1: (one, ("plus", "minus", "axis", "graph", "wall"), dict(w=0.0)), 2: (two, ("axis", "wall", "graph", "tan"), dict(q=0.58)),
                          3: (three, ("bar", "axis", "level", "low", "high", "ends"), dict(bar=0.0, up=0.0))}[kind]
    return Drawn(draw, [("shapes", n) for n in names], z=5.0, move=0.0, **knobs)


# ---------------------------------------------------------------- the scene base (as in ma_darboux_stage.py)

class AreaBase(NarratedScene, HouseScene):
    """Timing by the narration, and one play from dictionaries {tracker: value}."""

    def setup(self):
        super().setup()
        self.temporary, self.marks = [], []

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
        for m in self.marks:
            m.op.set_value(0.0)
        self.remove(*self.marks)
        self.marks = []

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

    def swell(self, *mobs, s=1.12, a=0.0, b=1.0, left=False):
        """What the voice names swells and goes back; with `left` its left edge stays where it is."""
        kw = {"about_edge": LEFT} if left else {}
        return [m.animate(rate_func=squish_rate_func(bump, a, b)).scale(s, **kw) for m in mobs]

    def mark(self, *mobs, a=0.0, b=1.0, down=0.10):
        """A line runs along under what the voice names, from left to right, and is gone at the end of the play."""
        out = {}
        for mob in mobs:
            x0, x1, y = mob.get_left()[0], mob.get_right()[0], mob.get_bottom()[1] - down

            def draw(s, v, x0=x0, x1=x1, y=y):
                tail, head = smooth(float(clip01(2.2 * v.u - 1.2))), smooth(float(clip01(2.2 * v.u)))
                s["l"].put(strokes([[mix(x0, x1, tail), y]], [[mix(x0, x1, head), y]]) if head - tail > 0.004 else NOTHING, INK, 4.5, v.a, glow=1.0)
            line = Drawn(draw, [("glows", "l")], z=6.5, u=0.0)
            line.op.set_value(1.0)
            self.add(line)
            self.marks.append(line)
            out[line.k.u] = (1.0, a, b, linear)
        return out

    def ready(self, *mobs):
        """They are in the scene from now on; what they show is up to their knobs."""
        for m in mobs:
            m.op.set_value(1.0)
            m.follow()
            self.add(m)

    def shown(self):
        return [m for m in self.mobjects if hasattr(m, "op") and m.op.get_value() > 0]

    def leave(self, *keep):
        """Everything on the screen fades out, except `keep`."""
        return {m.op: 0.0 for m in self.shown() if m not in keep}

    def panel(self, *items, width=4.4):
        """Rows of the panel as (mobject, y); returns them as things that show and hide."""
        return [self.new(at_left(m, PANEL, y, width)) for m, y in items]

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

    def time_left(self, least=0.4, most=20.0):
        """Seconds from now to the end of the voice of this beat."""
        return float(np.clip(self._beat_end - self.PAD - self.renderer.time, least, most))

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


__all__ = [n for n in dir() if not n.startswith("__")]
