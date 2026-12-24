"""The stage of the video on typical reports (scenes/typical_narrated.py): one axis with the bells, the arch of the numbers, the
line of the surprise, the band and the lens, all drawn from trackers ("knobs") by one updater. The look comes from the test shot
(scenes/typical_hero.py). No Armenian text here; it is in the scene file.

    st = Stage(scene)                       every part of the picture has a knob: st.k.roof, st.k.band, ...
    scene.go({st.k.roof: 1}, t=1.4)         one play from a dictionary {tracker: value}

The fixed shapes get new points every frame, nothing is swapped while an animation runs. Exact columns are drawn only at the
stops n = 10, 100, 1000; between them the bells are smooth outlines (the Gamma function continues the factorials).
"""
import sys
from math import log2
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.special import gammaln

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, ORIGIN, RIGHT, UP, CapStyleType, Circle, FadeOut, ManimColor, MathTex, RoundedRectangle, ValueTracker, VGroup, VMobject,
    Wait, config, linear, logger, smooth, squish_rate_func,
)
from manim.utils.rate_functions import ease_in_out_sine, ease_out_cubic, ease_out_sine, there_and_back  # noqa: E402

from _la3d import Glyphs, Pool, whole_frames  # noqa: E402
from _template import BG, BLUE, INK, MUTED, ORANGE, RED, HouseScene, label  # noqa: E402
from narration import NarratedScene  # noqa: E402

P = 0.1
SLOPE = log2(9)                                           # of the line: log2((1 - P) / P)
S0 = -log2(1 - P)                                         # the surprise of a negative result, 0,152 bits
H = S0 + SLOPE * P                                        # the entropy, 0,469 bits
EPS_Q = 0.1 / SLOPE                                       # half of the band: 0,1 bits of surprise = 0,0315 in the share
STOPS = (10, 100, 1000)

# ---------------------------------------------------------------- the layout (scene units), as in the test shot
X0, WIDE = -5.45, 11.3                                    # share 0 and the length of the axis
BASE = -2.30                                              # the axis under the bells
PEAK1, PEAK2 = 4.95, 1.32                                 # height of the peak of "what we get": alone, in the strip
UBASE, BIT = -0.58, 2.20                                  # the upper picture: its zero line and one bit
TOP_Y = UBASE + BIT * 1.8                                 # the line leaves the picture there
OFF = 0.62                                                # the scale of the bells stands left of the first column
LENS_W, LENS_H = 2.15, 0.98                               # half sides of the lens


def mix(a, b, u):
    return a + (b - a) * u


def clip01(u):
    return np.clip(u, 0.0, 1.0)


def soft(u):
    u = clip01(u)
    return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- the numbers

def log2_binom(n, q):
    """log2 C(n, nq); for a real n the Gamma function continues the factorials."""
    q = np.clip(q, 0.0, 1.0)
    return (gammaln(n + 1) - gammaln(n * q + 1) - gammaln(n * (1 - q) + 1)) / np.log(2)


def surprise(q):
    return S0 + SLOPE * np.asarray(q, float)


def entropy(q):
    q = np.clip(np.asarray(q, float), 0.0, 1.0)
    out = np.zeros_like(q)
    for x in (q, 1 - q):
        inside = x > 0
        out[inside] -= x[inside] * np.log2(x[inside])
    return out


def h(q):
    return float(entropy(np.array([q]))[0])


def mass(n, q):
    """What we get: the probability of the share q among n patients."""
    return 2.0 ** (log2_binom(n, q) - n * surprise(q))


def crowd(n, q):
    """The part of all 2^n possible reports that has the share q."""
    return 2.0 ** (log2_binom(n, q) - n)


def refine(n):
    """(shares, weight 0..1) of the dots between n = 100 and n = 1000: the old dots stay, new ones come between them."""
    if n <= 100.0001:
        return np.arange(101) / 100, np.ones(101)
    i = np.arange(1001)
    u = float(soft((np.log10(n) - 2) / 1))
    return i / 1000, np.where(i % 10 == 0, 1.0, u)


# ---------------------------------------------------------------- drawing: fixed shapes, new points every frame

def rgba(color, opacity):
    return np.array([[*ManimColor(color).to_rgb(), float(np.clip(opacity, 0, 1))]])


def corners(p):
    """The points of a polyline through p (k, 2) as straight cubic curves."""
    p = np.column_stack([np.asarray(p, float), np.zeros(len(p))])
    a, b = p[:-1], p[1:]
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=1).reshape(-1, 3)


def boxes(x0, x1, y0, y1):
    """Rectangles as separate closed subpaths of one shape (no seams between neighbours)."""
    x0, x1, y0, y1 = np.broadcast_arrays(*(np.atleast_1d(np.asarray(v, float)) for v in (x0, x1, y0, y1)))
    q = np.stack([np.stack(c, -1) for c in ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))], axis=1)
    q = np.concatenate([q, np.zeros((*q.shape[:2], 1))], axis=2)
    a, b = q[:, :-1], q[:, 1:]
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=2).reshape(-1, 3)


def strokes(a, b):
    """Separate straight segments a[i] -> b[i] in one shape."""
    a, b = (np.column_stack([v, np.zeros(len(v))]) for v in (np.asarray(a, float).reshape(-1, 2), np.asarray(b, float).reshape(-1, 2)))
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=1).reshape(-1, 3)


def turned(cx, cy, angle, half_long, half_wide):
    """Rectangles standing on end (angle 0) or lying down (angle pi / 2), as separate closed subpaths."""
    cx, cy, angle, hl, hw = np.broadcast_arrays(*(np.atleast_1d(np.asarray(v, float)) for v in (cx, cy, angle, half_long, half_wide)))
    d, e = np.stack([np.sin(angle), np.cos(angle)], 1), np.stack([np.cos(angle), -np.sin(angle)], 1)
    c = np.stack([cx, cy], 1)
    q = np.stack([c + s1 * d * hl[:, None] + s2 * e * hw[:, None] for s1, s2 in ((-1, -1), (-1, 1), (1, 1), (1, -1), (-1, -1))], axis=1)
    q = np.concatenate([q, np.zeros((*q.shape[:2], 1))], axis=2)
    a, b = q[:, :-1], q[:, 1:]
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=2).reshape(-1, 3)


def upright(x, y0, y1):
    """Vertical segments."""
    x, y0, y1 = np.broadcast_arrays(*(np.atleast_1d(np.asarray(v, float)) for v in (x, y0, y1)))
    return strokes(np.stack([x, y0], 1), np.stack([x, y1], 1))


_K = 0.5522847498
_CIRCLE = np.array([[1, 0], [1, _K], [_K, 1], [0, 1], [0, 1], [-_K, 1], [-1, _K], [-1, 0], [-1, 0], [-1, -_K], [-_K, -1],
                    [0, -1], [0, -1], [_K, -1], [1, -_K], [1, 0]], float)


def discs(x, y, r):
    x, y, r = np.broadcast_arrays(*(np.atleast_1d(np.asarray(v, float)) for v in (x, y, r)))
    p = _CIRCLE[None] * r[:, None, None] + np.stack([x, y], -1)[:, None]
    return np.concatenate([p, np.zeros((*p.shape[:2], 1))], axis=2).reshape(-1, 3)


NOTHING = np.zeros((0, 3))


def join(*parts):
    parts = [p for p in parts if len(p)]
    return np.vstack(parts) if parts else NOTHING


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


# ---------------------------------------------------------------- things that show and hide by a tracker

class Shown(VGroup):
    """Static things whose opacity follows the tracker `op`; `slide`: they arrive from there and leave the same way."""

    def __init__(self, *mobs, slide=None, at=0.0):
        super().__init__(*mobs)
        self.op = ValueTracker(at)
        self.op.owner = self
        self.base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in self.get_family() if len(m.points)]
        self.slide, self.last, self.off = slide, None, np.zeros(3)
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
        if self.slide is not None:
            new = (1 - a) * np.asarray(self.slide, float)
            self.shift(new - self.off)
            self.off = new


class Slab(VMobject):
    """A rectangle whose sides are trackers: bars, strips, fillings."""

    def __init__(self, x0, x1, y0, y1, color=INK, fill=0.35, line=2.0, line_a=0.9, at=0.0):
        super().__init__()
        self.x0, self.x1, self.y0, self.y1 = (ValueTracker(v) for v in (x0, x1, y0, y1))
        self.op = ValueTracker(at)
        self.op.owner = self
        self.color_, self.fill_, self.line, self.line_a = color, fill, line, line_a
        self.add_updater(Slab.follow)
        self.follow()

    def follow(self):
        x0, x1, y0, y1, a = (t.get_value() for t in (self.x0, self.x1, self.y0, self.y1, self.op))
        self.points = boxes(x0, x1, y0, y1) if a > 0.004 else NOTHING
        self.fill_rgbas, self.stroke_rgbas = rgba(self.color_, self.fill_ * a), rgba(self.color_, self.line_a * a)
        self.stroke_width = self.line

    def to(self, x0=None, x1=None, y0=None, y1=None):
        return {t: v for t, v in ((self.x0, x0), (self.x1, x1), (self.y0, y0), (self.y1, y1)) if v is not None}


class Drawn(VGroup):
    """A picture drawn by a function of its trackers: draw(self) returns nothing and fills self.shapes[...]."""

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
        self.layout_ok = True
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


def ink_cross(at, r=0.16, width=6):
    m = VMobject(stroke_color=INK, stroke_width=width, cap_style=CapStyleType.ROUND)
    m.points = strokes([[-r, -r], [-r, r]], [[r, r], [r, -r]])
    return m.shift(np.array([*at[:2], 0.0]))


def ink_check(at, size=44):
    return tex(r"\checkmark", size, INK).move_to([*at[:2], 0])


# ---------------------------------------------------------------- the stage

class Stage:
    KNOBS = dict(
        all=0.0, logn=1.0, lq=0.0, bit=BIT,                    # master, n, log of the visible range of shares, height of a bit
        axis=1.0, name=1.0, scale=1.0, t2=0.0, t3=0.0,         # axis, its name, the scale of the bells, extra marks 0,2 and 0,3
        lit0=0.0, lit1=0.0, lit5=0.0,                          # the marks 0; 0,1; 0,5 in their colours
        ink=0.0, org=0.0, red=0.0, cols=0.0, hull=0.0,         # the bells; as exact columns, as smooth outlines
        irise=1.0, orise=1.0, strip=0.0, tall=1.0, up=0.0,     # columns grow; what we get in the strip; the upper zero line
        feet=0.0, open=0.0, upv=0.0, bits=0.0,                 # the orange bell opens into the arch; axis and marks of the bits
        dots=0.0, roof=0.0, roofa=1.0, stairs=0.0, line=0.0, lift=0.0, linea=1.0, s0=S0, sl=SLOPE,
        touch=0.0, strings=0.0, stra=1.0, thread=0.0, hit=0.0, reddot=0.0, redline=0.0, calm=0.0,
        band=0.0, bandw=EPS_Q, bandy=3.0, banda=1.0, zorg=0.0, zink=0.0, eps=0.0, one=0.0,
        cover=0.0, covera=0.0, ua=1.0,                         # numbers given out from the left; the whole upper picture
        lens=0.0, lensa=0.0, lflat=0.0, lwide=0.0, lgap=0.0, lto=0.0, ledge=0.0, ldelta=0.0,
    )

    def __init__(self, scene, axis_name):
        self.scene = scene
        self.k = SimpleNamespace(**{name: ValueTracker(v) for name, v in self.KNOBS.items()})
        self.s, self.order = {}, []
        self.touch_q = P
        self.lens_q, self.lens_at, self.lens_w0, self.lens_bit = P, (4.35, 2.62), 0.05, 95.0
        self.lens_source = True                               # the small frame round the place the lens comes from
        self.small = Glyphs.of(28)

        def shapes(*names, kind=Shape):
            for name in names:
                self.s[name] = kind()
                self.order.append(self.s[name])

        shapes("zorg", "zink")
        self.band = [Shape() for _ in range(16)]
        self.edges = [Shape() for _ in range(16)]
        self.order += [*self.band, *self.edges]
        shapes("cover_back", "org_area", "ink_area", "org_cols", "ink_cols", "red_col", "one_col", "cover_cols")
        self.strings = [Shape() for _ in range(100)]
        self.order += self.strings
        shapes("axis", "scale", "upper", "org_caps", "ink_caps")
        shapes("org_line", "ink_line", kind=Glow)
        shapes("dots")
        shapes("roof", "stairs", "line", "eps_piece", kind=Glow)
        shapes("tip", "eps_guides", "thread")
        shapes("cover_front", kind=Glow)
        shapes("red_axis", "red_line", "touch", "drop", kind=GlowDot)
        self.scale_numbers, self.bit_numbers = Pool(40), Pool(24)
        self.order += [self.scale_numbers, self.bit_numbers]
        self.marks = {v: [tex(t, 30, MUTED), tex(t, 30, c)] for v, t, c in (
            (0.0, "0", RED), (0.1, "0{,}1", INK), (0.2, "0{,}2", INK), (0.3, "0{,}3", INK), (0.5, "0{,}5", ORANGE), (1.0, "1", INK))}
        self.mark_group = VGroup(*[m for pair in self.marks.values() for m in pair])
        self.axis_name = label(axis_name, 24, MUTED)
        self.order += [self.mark_group, self.axis_name]
        shapes("lens_ray", "lens_box", "lens_gap", "lens_guide")
        shapes("lens_curve", "lens_line", kind=Glow)
        shapes("lens_marks")
        shapes("lens_dot", kind=GlowDot)
        self.group = VGroup(*self.order)
        self.group.layout_ok = True                          # lines and numbers of one picture; the texts of the scene are checked
        self.director = VMobject()
        self.director.add_updater(self.redraw)
        self.empty = True
        self.redraw()

    def set(self, **values):
        """Put knobs at values at once (only while the picture is hidden or nothing visible changes)."""
        for name, v in values.items():
            getattr(self.k, name).set_value(v)
        self.redraw()

    # ---- places on the picture
    def q_range(self):
        return float(np.exp(self.k.lq.get_value()))

    def qx(self, q):
        return X0 + WIDE * q / self.q_range()

    def base(self):
        return mix(BASE, UBASE, self.k.up.get_value())

    def at(self, q, bits):
        """A point of the upper picture."""
        return np.array([self.qx(q), self.base() + self.k.bit.get_value() * bits, 0.0])

    def unit(self):
        """Screen height of probability 1 for what we get."""
        peak = mix(PEAK1, PEAK2, self.k.strip.get_value()) * self.k.tall.get_value()
        return peak / float(mass(10 ** self.k.logn.get_value(), P))

    # ---- drawing
    def redraw(self, _=None):
        v = SimpleNamespace(**{name: t.get_value() for name, t in vars(self.k).items()})
        if v.all < 0.004:
            if not self.empty:
                for m in self.order:
                    for x in m.get_family():
                        if isinstance(x, (Shape, Glow, GlowDot)):
                            x.clear()
                self.scale_numbers.draw([]), self.bit_numbers.draw([])
                self.mark_group.set_opacity(0), self.axis_name.set_opacity(0)
            else:
                self.mark_group.set_opacity(0), self.axis_name.set_opacity(0)
            self.empty = True
            return
        self.empty = False
        A = v.all
        self.Q = Q = float(np.exp(v.lq))
        n = 10.0 ** v.logn
        stop = STOPS[int(np.argmin([abs(v.logn - np.log10(m)) for m in STOPS]))]
        quiet = 1 - 0.62 * v.calm                               # what stands back while the line and the curve are talked about
        peak = mix(PEAK1, PEAK2, v.strip) * v.tall
        unit, unit1 = peak / float(mass(n, P)), PEAK1 / float(mass(n, P))
        ub = mix(BASE, UBASE, v.up)
        self.draw_axis(v, A, quiet, unit, peak)
        self.draw_bells(v, A, quiet, n, stop, unit, unit1, ub, peak)
        self.draw_upper(v, A * v.ua, quiet, n, ub)
        self.draw_line(v, A * v.ua, quiet, n, ub, peak)
        self.draw_band(v, A, unit, ub, peak)
        self.draw_lens(v, A, ub, n)

    def x(self, q):
        return X0 + WIDE * np.asarray(q, float) / self.Q

    def draw_axis(self, v, A, quiet, unit, peak):
        s, x = self.s, self.x
        right = X0 + WIDE + 0.25
        a = A * v.axis
        shown = []
        for q, (plain, lit) in self.marks.items():
            place = float(x(q))
            on_axis = clip01((X0 + WIDE + 0.30 - place) / 0.25)
            extra = {0.2: v.t2, 0.3: v.t3}.get(q, 1.0)
            glow = {0.0: v.lit0, 0.1: v.lit1, 0.5: v.lit5}.get(q, 0.0)
            o = float(a * on_axis * extra)
            for m, share in ((plain, 1 - glow), (lit, glow)):
                m.move_to([min(place, right), BASE - 0.36 + float(m.get_center()[1] - m[0][0].get_center()[1]), 0]).set_opacity(o * share * mix(1.0, quiet, 0.6))
            if o > 0.4:
                shown.append(place)
        left = X0 - 0.12 - (OFF - 0.12) * (1 - v.strip) * (v.scale > 0.5)
        s["axis"].put(join(strokes([[left, BASE]], [[right, BASE]]), upright(shown, BASE - 0.09, BASE)), stroke=(MUTED, 2, 0.9 * a * quiet))
        next_mark = 0.5 if self.Q > 0.6 else 0.2
        after = 1.0 if self.Q > 0.6 else min(0.3, self.Q)
        name_x = (x(next_mark) + x(after)) / 2 if self.Q > 0.6 else (x(0.1) + min(x(0.2), right)) / 2
        if self.Q > 0.21:
            low = 0.0 if self.Q > 0.6 else 0.45
        else:
            low = 0.0
        self.axis_name.move_to([float(name_x), BASE - 0.36 - low, 0]).set_opacity(a * v.name * mix(1.0, quiet, 0.6))

        # the scale of the bells stretches with them, its marks move along
        a = A * v.scale * quiet
        out, segs = [], NOTHING
        if a > 0.004:
            top = mix(PEAK1 + 0.35, PEAK2 + 0.18, v.strip) if v.tall > 0.99 else peak + 0.3
            xs = X0 - OFF * (1 - v.strip)
            segs = strokes([[xs, BASE]], [[xs, BASE + top]])
            g = self.small
            for value in (0.4, 0.3, 0.2, 0.1, 0.05, 0.04, 0.03, 0.02, 0.01):
                y = value * unit
                if y > top + 0.05:
                    continue
                tenth = value * 10 % 1 < 1e-9
                if v.strip < 0.5:                             # tall picture: whole steps, finer ones when there is room
                    room = unit * (0.1 if tenth else 0.05 if value == 0.05 else 0.01)
                    o = clip01((room - 0.70 * v.tall) / 0.30) * (1 - 2 * v.strip)
                else:                                         # low strip: one mark near the peak
                    o = clip01((y / PEAK2 - 0.58) / 0.15) * (2 * v.strip - 1) * (value in (0.4, 0.1, 0.04))
                o *= clip01((top + 0.05 - y) / 0.25)
                if o > 0.01:
                    txt = f"{value:g}".replace(".", ",")
                    out += g.text(txt, xs - 0.17 - g.width(txt), BASE + y - 0.09, MUTED, o * a)[0]
                    if o > 0.4:
                        segs = join(segs, strokes([[xs - 0.09, BASE + y]], [[xs, BASE + y]]))
        s["scale"].put(segs, stroke=(MUTED, 2, 0.9 * a))
        self.scale_numbers.draw(out)

    def draw_bells(self, v, A, quiet, n, stop, unit, unit1, ub, peak):
        s, x, Q = self.s, self.x, self.Q
        fine = np.linspace(0, min(Q, 1.0), 2001)

        def lin(q):
            """Orange: the part of the possible reports on the plain scale -> the logarithm of the number per patient."""
            return mix(unit1 * crowd(n, q), v.bit * log2_binom(n, q) / n, v.open)

        self.lin = lin
        k = np.arange(stop + 1)
        q = k / stop
        inside = q <= Q + 1e-9
        k, q = k[inside], q[inside]
        half = WIDE / Q / stop * (1 - {10: 0.20, 100: 0.10, 1000: 0.0}[stop]) / 2
        light = 0.45 * v.hit
        for name, a, h_, base, color, rise in (
                ("ink", v.ink, unit * mass(stop, q), BASE, INK, v.irise), ("org", v.org * (1 - v.open), unit1 * crowd(stop, q), ub, ORANGE, v.orise)):
            a = a * A * v.cols * (quiet if name == "ink" else 1)
            wave = 1 - (1 - clip01(rise * 1.7 - 0.7 * q)) ** 3
            h_ = h_ * wave
            see = h_ > 0.004
            if name == "ink" and v.red > 0:
                see &= k > 0
            fill = (0.30 + (light if name == "ink" else 0)) * a
            s[name + "_cols"].put(boxes(x(q)[see] - half, x(q)[see] + half, base, base + h_[see]) if see.any() else NOTHING, fill=(color, fill))
            s[name + "_caps"].put(strokes(np.stack([x(q)[see] - half, base + h_[see]], 1), np.stack([x(q)[see] + half, base + h_[see]], 1))
                                  if see.any() and stop < 1000 else NOTHING, stroke=(color, 4.0 if stop == 10 else 2.2, a * (1 if stop == 10 else 0.7)))
        # "all negative": the first column of the same bell, RED
        red_h = unit * float(mass(n, 0.0)) * (1 - (1 - clip01(v.irise * 1.7)) ** 3)
        w = WIDE / Q / n * 0.4
        a = A * v.red * v.ink * quiet
        s["red_col"].put(boxes(X0 - w, X0 + w, BASE, BASE + red_h) if red_h > 0.004 else NOTHING, fill=(RED, 0.42 * a), stroke=(RED, 2.2, 0.9 * a))
        self.red_top = BASE + red_h
        # one column picked out (exactly 100 of 1000)
        w = max(WIDE / Q / stop / 2, 0.012)
        s["one_col"].put(boxes(x(P) - w, x(P) + w, BASE, BASE + unit * float(mass(stop, P))), fill=(INK, 0.95 * v.one * A))

        # outlines and the areas under them
        a = A * v.ink * v.hull * quiet
        m = unit * mass(n, fine)
        seen = fine[m > 0.018]
        if a > 0.004 and len(seen) > 1:
            qi = np.unique(np.concatenate([np.linspace(seen[0], seen[-1], 141), P + (seen[-1] - seen[0]) * np.linspace(-0.2, 0.2, 61)]))
            qi = qi[(qi >= 0) & (qi <= Q)]
            yi = BASE + unit * mass(n, qi)
            s["ink_area"].put(corners(np.vstack([np.stack([x(qi), yi], 1), [[x(qi[-1]), BASE], [x(qi[0]), BASE], [x(qi[0]), yi[0]]]])),
                              fill=(INK, (0.30 + light) * a * (1 - v.cols)))
            s["ink_line"].put(corners(np.stack([x(qi), yi], 1)), INK, 3.2, a, glow=0.55 + 0.9 * v.hit)
        else:
            s["ink_area"].clear(), s["ink_line"].clear()
        a = A * v.org * v.hull
        if a > 0.004:
            seen = fine[unit1 * crowd(n, fine) > 0.018]
            wide = mix(0.5 - (seen[0] if len(seen) else 0.0), 0.5, v.feet)
            near = min(4 * np.sqrt(0.25 / n), wide)
            qo = np.unique(np.clip(np.concatenate([0.5 + wide * np.sin(np.linspace(-np.pi / 2, np.pi / 2, 161)),
                                                   0.5 + near * np.linspace(-1, 1, 121)]), 0, 1))
            yo = ub + lin(qo)
            s["org_area"].put(corners(np.vstack([np.stack([x(qo), yo], 1), [[x(qo[-1]), ub], [x(qo[0]), ub], [x(qo[0]), yo[0]]]])),
                              fill=(ORANGE, 0.28 * a * (1 - v.cols) * (1 - v.open)))
            s["org_line"].put(corners(np.stack([x(qo), yo], 1)), ORANGE, 3.2, a, glow=0.5)
        else:
            s["org_area"].clear(), s["org_line"].clear()
        if v.dots > 0.004:
            qd, weight = refine(n)
            keep = qd <= Q + 1e-9
            r = 0.043 * mix(1.0, 0.62, clip01(np.log10(n) - 2)) * weight
            s["dots"].put(discs(x(qd[keep]), ub + lin(qd[keep]), r[keep]), fill=(ORANGE, 0.85 * v.dots * A * v.ua * quiet))
        else:
            s["dots"].clear()
        # zones on the axis: where most of the possible reports are, where what we get is
        for name, a, q0, q1, color, top in (("zorg", v.zorg, 0.401, 0.599, ORANGE, 0.655 * PEAK1), ("zink", v.zink, P - EPS_Q, P + EPS_Q, INK, PEAK1 + 0.25)):
            s[name].put(boxes(x(q0), x(q1), BASE, BASE + top * mix(0.2, 1.0, a)), fill=(color, 0.13 * a * A))
        self.s["red_axis"].put(X0, BASE, 0.075, RED, v.reddot * A, glow=0.0)
        # the numbers of one fixed length, given out from the left: everything up to `cover` positives has one
        a = v.covera * A
        if a > 0.004:
            c = v.cover
            kk = np.arange(0, int(np.floor(c)) + 1)
            hh = unit * mass(1000, kk / 1000)
            hh[-1] *= c - np.floor(c)
            w = WIDE / Q / 2000
            s["cover_cols"].put(boxes(x(kk / 1000) - w, x(kk / 1000) + w, BASE, BASE + np.maximum(hh, 1e-4)), fill=(ORANGE, 0.95 * a))
            xf = float(x(min(c, 1000) / 1000))
            s["cover_back"].put(boxes(X0, xf, BASE, BASE + peak * 1.04), fill=(ORANGE, 0.12 * a))
            s["cover_front"].put(upright(xf, BASE, BASE + peak * 1.04), ORANGE, 3.0, a, glow=0.9)
        else:
            s["cover_cols"].clear(), s["cover_back"].clear(), s["cover_front"].clear()

    def draw_upper(self, v, A, quiet, n, ub):
        """Zero line, marks of the bits, the roof."""
        s, x, Q = self.s, self.x, self.Q
        a = A * clip01(v.up * 4)
        flat = strokes([[mix(x(0.43), X0 - 0.12, v.feet), ub]], [[mix(x(0.57), X0 + WIDE + 0.25, v.feet), ub]])
        tall = strokes([[X0, ub]], [[X0, ub + (TOP_Y + 0.12 - ub) * v.upv]]) if v.upv > 0 else NOTHING
        out, g = [], self.small
        marks = []
        for value in (0.5, 1.0, 1.5):
            y = ub + v.bit * value
            if y > TOP_Y + 0.05:
                continue
            txt = f"{value:g}".replace(".", ",")
            out += g.text(txt, X0 - 0.2 - g.width(txt), y - 0.09, MUTED, v.bits * a * mix(1.0, quiet, 0.6))[0]
            marks.append([X0 - 0.09, y])
        marks = np.array(marks).reshape(-1, 2)
        s["upper"].put(join(flat, tall, strokes(marks, marks + [0.09, 0]) if v.bits > 0.5 else NOTHING), stroke=(MUTED, 2, 0.9 * a * mix(1.0, quiet, 0.6)))
        self.bit_numbers.draw(out if v.bits * a > 0.004 else [])
        front = min(v.roof, 1.0) * min(Q, 1.0)
        if front > 0.002 and v.roofa > 0:
            q = min(Q, 1.0) * (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, 261)))
            q = np.append(q[q < front], front)
            s["roof"].put(corners(np.stack([x(q), ub + v.bit * entropy(q)], 1)), ORANGE, 4.2, v.roofa * A, glow=0.75)
        else:
            s["roof"].clear()

    def draw_line(self, v, A, quiet, n, ub, peak):
        s, x, Q = self.s, self.x, self.Q
        most = min(Q, 1.0)
        top_bits = (TOP_Y - ub) / v.bit

        def y(q):
            return ub + v.bit * (v.s0 + v.sl * np.asarray(q, float) + v.lift)

        end = most if v.sl < 1e-3 else float(np.clip((top_bits - v.s0 - v.lift) / v.sl, 0.02, most))
        # one step per positive (n = 100): the same number of bits each time
        if v.stairs > 0.004:
            steps = np.arange(int(end * 100) + 1) / 100
            path = np.stack([np.repeat(steps, 2)[1:], np.repeat(surprise(steps), 2)[:-1]], 1)
            count = max(2, int(round(min(v.stairs, 1.0) * len(path))))
            path = path[:count]
            fade = 1 - clip01(v.line * 1.6)
            s["stairs"].put(corners(np.stack([x(path[:, 0]), ub + v.bit * path[:, 1]], 1)), BLUE, 3.4, A * fade, glow=0.5)
        else:
            s["stairs"].clear()
        a = A * v.linea * clip01(v.line * 3)
        if a > 0.004:
            q1 = end * min(v.line, 1.0)
            s["line"].put(corners([[x(0), y(0)], [x(q1), y(q1)]]), BLUE, 4.2, a, glow=0.75)
            d = np.array([WIDE / Q, v.bit * v.sl])
            d /= np.linalg.norm(d)
            tip, side = np.array([float(x(q1)), float(y(q1))]) + 0.20 * d, np.array([-d[1], d[0]])
            s["tip"].put(corners([tip, tip - 0.27 * d + 0.10 * side, tip - 0.27 * d - 0.10 * side, tip]), fill=(BLUE, a * (end < 0.999)))
        else:
            s["line"].clear(), s["tip"].clear()

        # the gap: strings from the dots up to the line, opening from the touching point to both sides
        reach = v.strings * 0.62 * Q
        qs = np.arange(100) / 100 * Q
        top = y(qs)
        low = ub + v.bit * mix(log2_binom(n, qs) / n, entropy(qs), v.lto)
        grow = soft((reach - np.abs(qs - self.touch_q)) / (0.08 * Q)) if v.strings > 0 else 0 * qs
        pale = clip01((end + 0.055 * Q - qs) / (0.07 * Q)) if end < most - 1e-6 else np.ones(100)
        for i, one in enumerate(self.strings):
            o = 0.42 * pale[i] * v.stra * A
            if grow[i] <= 0.01 or o < 0.004:
                one.clear()
                continue
            y1 = min(float(top[i]), TOP_Y)
            red = i == 0
            one.put(upright(x(qs[i]), low[i], mix(low[i], y1, grow[i])), stroke=(RED if red else BLUE, 3.4 if red else 1.7, o * (2.2 if red else 1)))
        s["red_line"].put(X0, float(y(0)), 0.062, RED, v.redline * A, glow=0.6)

        x1, y1 = float(x(self.touch_q)), ub + v.bit * h(self.touch_q)
        s["touch"].put(x1, y1, 0.085 * (0.4 + 0.6 * v.touch), INK, v.touch * A, glow=v.touch)
        # the light that falls from the touching point to what we get
        fall = v.thread
        y0, y2 = y1 - 0.13, BASE + peak + 0.05
        if fall > 0.004:
            cut = np.linspace(y0, y2, 15)
            a_, b_ = cut[:-1:2], cut[1::2]
            front = mix(y0, y2, min(fall, 1.0))
            see = a_ > front
            s["thread"].put(upright(x1 + 0 * a_[see], a_[see], np.maximum(b_[see], front)) if see.any() else NOTHING,
                            stroke=(INK, 2.6, 0.95 * A * clip01(2 - fall)))
            s["drop"].put(x1, front, 0.05, INK, A * (fall < 0.999), glow=1.0)
        else:
            s["thread"].clear(), s["drop"].clear()
        # typical: the piece of the line between H - eps and H + eps, carried over to the scale of bits and down to the axis
        if v.eps > 0.004:
            qe = np.array([P - EPS_Q, P + EPS_Q])
            ye = y(qe)
            s["eps_piece"].put(corners(np.stack([x(qe), ye], 1)), INK, 7.0, A * v.eps, glow=0.9)
            u = min(v.eps, 1.0)
            dash = []
            for xq, yq in zip(x(qe), ye):
                cut = np.linspace(xq, X0, 2 * max(3, int((xq - X0) / 0.16)) + 1)
                dash.append(strokes(np.stack([cut[:-1:2], 0 * cut[:-1:2] + yq], 1), np.stack([mix(cut[:-1:2], cut[1::2], u), 0 * cut[1::2] + yq], 1)))
            s["eps_guides"].put(join(*dash), stroke=(INK, 2.0, 0.75 * A * v.eps))
        else:
            s["eps_piece"].clear(), s["eps_guides"].clear()

    def draw_band(self, v, A, unit, ub, peak):
        x = self.x
        full, top = v.bandy - 0.36 * 2.2, v.bandy
        level = mix(BASE, top, min(v.band, 1.0))
        xa, xb = float(x(P - v.bandw)), float(x(P + v.bandw))
        cuts = np.concatenate([[BASE], np.linspace(full, top, len(self.band))])
        for one, edge, y0, y3, o in zip(self.band, self.edges, cuts[:-1], cuts[1:], np.linspace(1, 0, len(self.band) + 1)[:-1]):
            y3 = min(y3, level)
            if v.band <= 0.004 or y3 <= y0 or v.banda * A < 0.004:
                one.clear(), edge.clear()
                continue
            one.put(boxes(xa, xb, y0, y3), fill=(INK, 0.14 * o * v.banda * A))
            edge.put(upright([xa, xb], y0, y3), stroke=(INK, 1.8, 0.7 * o * v.banda * A))

    def draw_lens(self, v, A, ub, n):
        """A box grows out of a point of the picture; in it the line can be laid flat and the picture stretched."""
        s, x, Q = self.s, self.x, self.Q
        a = v.lensa * A
        if a <= 0.004:
            for name in ("lens_box", "lens_ray", "lens_gap", "lens_curve", "lens_line", "lens_marks", "lens_guide", "lens_dot"):
                s[name].clear()
            return
        g, w0, qc = v.lens, self.lens_w0, self.lens_q
        ratio = LENS_H / LENS_W
        small = np.array([w0 * WIDE / Q, w0 * WIDE / Q * ratio])
        centre = ub + v.bit * (h(qc) if abs(qc - self.touch_q) < 1e-9 else (h(qc) + float(surprise(qc))) / 2)
        c0 = np.array([float(x(qc)), centre])
        c = mix(c0, np.array(self.lens_at), g) + np.array([0, 0.5 * np.sin(np.pi * g)])
        half = mix(small, np.array([LENS_W, LENS_H]), g)
        square = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1], [-1, -1]])
        s["lens_box"].put(corners(square * half + c), fill=(BG, 0.97 * float(soft((g - 0.55) / 0.45)) * a), stroke=(INK, 1.8, 0.8 * a))
        s["lens_ray"].put(corners(square * small + c0), stroke=(INK, 1.4, 0.55 * a * self.lens_source))
        vs = np.exp(mix(np.log(v.bit * half[0] / small[0]), np.log(self.lens_bit), v.lwide))       # one bit in the lens
        level = mix(0.0, 0.5, v.lflat) * half[1]
        qs = np.linspace(qc - w0, qc + w0, 161)
        lean = (surprise(qs) - surprise(qc)) * (1 - v.lflat)
        middle = (centre - ub) / v.bit - float(surprise(qc))         # the line passes above the middle when there is a gap
        yl = level + vs * (lean - middle * (1 - v.lflat))
        yc = yl + vs * (entropy(qs) - surprise(qs))
        yd = yl + vs * (log2_binom(n, qs) / n - surprise(qs))
        xs = c[0] + (qs - qc) / w0 * half[0]
        both = np.clip(np.stack([yl, yc]), -half[1], half[1]) + c[1]
        s["lens_gap"].put(corners(np.vstack([np.stack([xs, both[0]], 1), np.stack([xs, both[1]], 1)[::-1], [[xs[0], both[0][0]]]])),
                          fill=(BLUE, 0.22 * a * v.lwide))
        for name, y, color in (("lens_curve", yc, ORANGE), ("lens_line", yl, BLUE)):
            see = np.abs(y) <= half[1]
            s[name].put(corners(np.stack([xs[see], c[1] + y[see]], 1)) if see.sum() > 1 else NOTHING, color, 4.0, a, glow=0.6)
        touching = abs(qc - self.touch_q) < 1e-9
        s["lens_dot"].put(c[0], c[1] + level, 0.075, INK, a if touching else 0.0, glow=0.9)
        # the gap at the middle of the lens, from the line down to the dot (lto = 0) or to the curve (lto = 1)
        marks = NOTHING
        if v.lgap > 0.004:
            i = 80
            foot = mix(yd[i], yc[i], v.lto)
            marks = upright(xs[i], c[1] + yl[i], c[1] + mix(yl[i], foot, v.lgap))
            tick = 0.10
            marks = join(marks, strokes([[xs[i] - tick, c[1] + foot]], [[xs[i] + tick, c[1] + foot]]) if v.lgap > 0.9 else NOTHING)
            self.lens_foot = np.array([xs[i], c[1] + foot, 0])
            self.lens_top = np.array([xs[i], c[1] + yl[i], 0])
        if v.ledge > 0.004:                                          # the gaps at the two edges of the band
            qe = np.array([P - EPS_Q, P + EPS_Q])
            xe = c[0] + (qe - qc) / w0 * half[0]
            ge = vs * (surprise(qe) - entropy(qe))
            marks = join(marks, upright(xe, c[1] + level, c[1] + level - ge * v.ledge))
            self.lens_edges = [np.array([a_, c[1] + level, 0]) for a_ in xe], ge
        s["lens_marks"].put(marks, stroke=(INK, 3.0, a))
        if v.ldelta > 0.004:                                         # outside the band the curve is deeper than delta
            d = vs * (float(surprise(P + EPS_Q)) - h(P + EPS_Q))
            cut = np.linspace(c[0] - half[0], c[0] + half[0], 41)
            keep = cut[:-1:2] <= mix(c[0] - half[0], c[0] + half[0], v.ldelta)
            s["lens_guide"].put(strokes(np.stack([cut[:-1:2], 0 * cut[:-1:2] + c[1] + level - d], 1)[keep],
                                        np.stack([cut[1::2], 0 * cut[1::2] + c[1] + level - d], 1)[keep]), stroke=(INK, 2.0, 0.8 * a))
            self.lens_delta_y = c[1] + level - d
        else:
            s["lens_guide"].clear()


# ---------------------------------------------------------------- the scene base

class TypicalBase(NarratedScene, HouseScene):
    """Timing by the narration, and one play from dictionaries {tracker: value}."""

    def setup(self):
        super().setup()
        self.temporary = []

    def new(self, *mobs, slide=None):
        """Something that shows and hides by its tracker op; it joins the scene when it is shown for the first time."""
        return Shown(*mobs, slide=slide)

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
        if getattr(self, "st", None) is not None:
            self.st.redraw()
        for owner in owners:
            owner.follow()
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

    def ripple(self, at, color=INK, size=0.75):
        """A ring that spreads from a point and is gone."""
        r = Circle(radius=0.1, color=color, stroke_width=3.2).move_to([*np.asarray(at)[:2], 0])
        self.add(r)
        self.temporary.append(r)
        return r.animate(rate_func=ease_out_sine).scale(size / 0.1).set_stroke(width=0.4, opacity=0)

    # ---- the picture answers the voice: nothing new on the screen, what is named gets light for a moment
    def moment(self, draw, a=0.0, b=1.0, shapes=(), glows=(), dots=()):
        """Something that lives for one play only: draw(shapes, u, light) while u runs from 0 to 1 between the shares a, b."""
        def inner(s, v):
            light = float(soft(v.u / 0.2) * soft((1 - v.u) / 0.25))
            if light < 0.01:
                for m in s.values():
                    m.clear()
            else:
                draw(s, v.u, light)
        m = Drawn(inner, shapes=shapes, glows=glows, dots=dots, u=0.0)
        m.op.set_value(1.0)
        self.add(m)
        self.temporary.append(m)
        return {m.k.u: win(1.0, a, b, linear)}

    def halo(self, *mobs, color=INK, a=0.0, b=1.0, pad=0.16, strength=0.20):
        """A soft light behind each of the named things."""
        layers = [[around(m, pad * w, radius=0.10).points for m in mobs] for w in (0.45, 0.65, 0.82, 1.0)]        # few layers: very faint ones change their tint
        parts_ = (0.49, 0.17, 0.17, 0.17)

        def draw(s, u, light):
            for i, paths in enumerate(layers):
                s[f"l{i}"].put(np.vstack(paths), fill=(color, strength * parts_[i] * light))
        return self.moment(draw, a, b, shapes=[f"l{i}" for i in range(4)])

    def walk(self, x0, x1, y, wide, tall, color=INK, a=0.0, b=1.0, steps=None):
        """A light window goes along a row, from place to place (`steps`) or evenly."""
        def draw(s, u, light):
            w = clip01((u - 0.08) / 0.84)
            if steps:                                                # it rests on every place and glides to the next one
                j = min(int(w * steps), steps - 1)
                w = min(j + float(soft((w * steps - j - 0.45) / 0.55)), steps - 1) / (steps - 1)
            x = mix(x0, x1, w)
            s["area"].put(boxes(x - wide / 2, x + wide / 2, y - tall / 2, y + tall / 2), fill=(color, 0.20 * light), stroke=(color, 2.6, 0.8 * light))
        return self.moment(draw, a, b, shapes=("area",))

    def comet(self, path, color=INK, a=0.0, b=1.0, length=0.25, width=7.0):
        """A piece of light runs along a path that is on the screen already."""
        path = np.asarray(path, float)[:, :2]
        way = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))])
        way /= way[-1]

        def draw(s, u, light):
            f = u * (1 + length)
            t = np.linspace(max(0.0, f - length), min(1.0, f), 40)
            s["tail"].put(corners(np.stack([np.interp(t, way, path[:, 0]), np.interp(t, way, path[:, 1])], 1)), color, width, 0.9 * light, glow=1.0)
        return self.moment(draw, a, b, glows=("tail",))

    def flight(self, sign, target, a, b):
        """A copy of a sign goes to where the same sign appears."""
        m = sign.copy()
        m.layout_ok = True
        self.add(m)
        self.temporary.append(m)
        return m.animate(rate_func=squish_rate_func(smooth, a, b)).match_height(target).move_to(target)

    def nod(self, mob, by=1.10):
        """It grows a little and goes back."""
        return mob.animate(rate_func=there_and_back).scale(by)

    def shown(self):
        return [m for m in self.mobjects if isinstance(m, (Shown, Slab, Drawn)) and m.op.get_value() > 0]

    def clear_all(self, t=0.7, keep=(), stage=True):
        """Everything on the screen fades out."""
        what = {m.op: 0.0 for m in self.shown() if m not in keep}
        if stage and getattr(self, "st", None) is not None and self.st.k.all.get_value() > 0:
            what[self.st.k.all] = 0.0
        if what:
            self.go(what, t=t)

    def until_phrase(self, phrase, lead=0.3):
        """As in scenes/narration.py; a picture that comes late is reported."""
        text = self._beats[self._key]["text"]
        i = text.find(phrase)
        if i < 0:
            raise ValueError(f"phrase {phrase!r} not in beat {self._key!r}")
        due, now = self._t0 + max(0.0, i / len(text) * self._dur - lead), self.renderer.time
        if now - due > 0.35:
            logger.warning(f"LATE by {now - due:.1f} s in {self._key} at '{phrase}'")
        if due - now > 1 / config.frame_rate:
            self.wait(due - now)

    def finish_beat(self, hold=0.0):
        over = self.renderer.time - self._beat_end
        if over > 0.4 and hold == 0:
            logger.warning(f"LATE: {self._key} runs {over:.1f} s over its clip")
        super().finish_beat()
        if hold:
            self.wait(hold)


__all__ = [n for n in dir() if not n.startswith("__")]
