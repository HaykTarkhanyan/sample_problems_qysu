"""The stage of the video on uniform continuity (scenes/ma_uniform_narrated.py): a graph with the window of width delta and the band of
height eps, a lens that shows the window enlarged, live numbers, and the scene base. No Armenian text here; it is in the scene file.

    plot = Plot(scene, INV, ...)            every part of the picture has a knob: plot.k.p (the point), plot.k.d (delta), ...
    scene.go({plot.k.p: 0.5}, t=1.4)        one play from a dictionary {tracker: value}

Fixed shapes get new points every frame, nothing is swapped while an animation runs (_learnings/2026-12-22-2001). The drawing helpers
(Shape, Glow, Shown, Drawn, go) follow typical_stage.py of the information theory videos.

The window is open: a point at a distance of exactly delta does not belong to it. So the window is RED when a point of the domain inside
it differs by eps or more: at an edge only a difference larger than eps counts, at an end of the domain inside the window eps itself.
"""
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    RIGHT, TAU, Arc, CapStyleType, Circle, Create, FadeOut, ManimColor, MathTex, RoundedRectangle, ValueTracker, VGroup, VMobject, config, linear, logger, smooth,
    squish_rate_func,
)
from manim.utils.rate_functions import ease_in_out_sine, ease_out_sine  # noqa: E402,F401

from _discrete import pause_icon  # noqa: E402
from _la3d import Glyphs, Pool, whole_frames  # noqa: E402
from _template import BG, BLUE, INK, MUTED, ORANGE, RED, HouseScene, fit, label  # noqa: E402,F401
from narration import NarratedScene  # noqa: E402


RING_X, RING_Y, RING_SIGN = 2.45, -2.1, 3.7                # the pause sign: left end, height, width; the ring follows it


def mix(a, b, u):
    return a + (b - a) * u


def clip01(u):
    return np.clip(u, 0.0, 1.0)


def soft(u):
    u = clip01(u)
    return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- the functions

class Fn:
    """A monotone function, its inverse and a good set of points to draw it between two arguments."""

    def __init__(self, f, inverse, up):
        self.f, self.inverse, self.up = f, inverse, up

    def points(self, a, b, n=90):
        """Arguments between a and b, dense where the graph is steep: even steps in x and even steps in y together."""
        if b - a < 1e-12:
            return np.array([a, b])
        fa, fb = float(self.f(a)), float(self.f(b))
        q = np.concatenate([np.linspace(a, b, n), self.inverse(np.linspace(fa, fb, n))])
        return np.unique(np.clip(q, a, b))


INV = Fn(lambda x: 1 / np.asarray(x, float), lambda y: 1 / np.asarray(y, float), False)
ROOT = Fn(lambda x: np.sqrt(np.maximum(np.asarray(x, float), 0)), lambda y: np.asarray(y, float) ** 2, True)
SQUARE = Fn(lambda x: np.asarray(x, float) ** 2, lambda y: np.sqrt(np.maximum(np.asarray(y, float), 0)), True)


def own_delta(p, eps=0.5):
    """The largest delta that suits the point p for 1/x on (0, 1]."""
    p = np.asarray(p, float)
    return eps * p**2 / (1 + eps * p)


# ---------------------------------------------------------------- drawing: fixed shapes, new points every frame

def rgba(color, opacity):
    return np.array([[*ManimColor(color).to_rgb(), float(np.clip(opacity, 0, 1))]])


def blend(c1, c2, u):
    """The colour between c1 and c2."""
    a, b = ManimColor(c1).to_rgb(), ManimColor(c2).to_rgb()
    return ManimColor.from_rgb(tuple(float(v) for v in mix(a, b, float(clip01(u)))))


def corners(p):
    """The points of a polyline through p (k, 2) as straight cubic curves."""
    p = np.column_stack([np.asarray(p, float), np.zeros(len(p))])
    a, b = p[:-1], p[1:]
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=1).reshape(-1, 3)


def boxes(x0, x1, y0, y1):
    """Rectangles as separate closed subpaths of one shape."""
    x0, x1, y0, y1 = np.broadcast_arrays(*(np.atleast_1d(np.asarray(v, float)) for v in (x0, x1, y0, y1)))
    q = np.stack([np.stack(c, -1) for c in ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))], axis=1)
    q = np.concatenate([q, np.zeros((*q.shape[:2], 1))], axis=2)
    a, b = q[:, :-1], q[:, 1:]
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


class Live(VGroup):
    """A number that follows get() behind a fixed sign ("delta ="); colour from tint()."""

    def __init__(self, sign, get, at, size=36, color=INK, digits=2, tint=None, gap=0.16):
        super().__init__()
        self.op = ValueTracker(0.0)
        self.op.owner = self
        self.get, self.digits, self.color_, self.tint = get, digits, color, tint
        self.g = Glyphs.of(size)
        self.pool = Pool(14)
        self.sign = sign
        if sign is not None:
            sign.move_to([at[0] + sign.width / 2, at[1], 0])
            if isinstance(sign, MathTex):                           # the middle of "=" and of the digits on one height
                sign.shift(np.array([0, at[1] - sign[0][-1].get_center()[1], 0]))
        self.x = at[0] + (sign.width + gap if sign is not None else 0.0)
        self.y = at[1] - 0.115 * size / 36
        self.add(self.pool, *([sign] if sign is not None else []))
        self.layout_ok = True
        self.add_updater(Live.follow)
        self.follow()

    def follow(self):
        a = self.op.get_value()
        color = self.tint() if self.tint else self.color_
        if self.sign is not None:
            self.sign.set_opacity(a)
        if a < 0.004:
            self.pool.draw([])
            return
        digits = self.digits() if callable(self.digits) else self.digits
        v = float(self.get())
        text = f"{v:.{digits}f}".replace(".", ",") if np.isfinite(v) and v < 1000 else ""
        self.pool.draw(self.g.text(text, self.x, self.y, color, a)[0])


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


def cross(at, r=0.15, width=6, color=RED):
    m = VMobject(stroke_color=color, stroke_width=width, cap_style=CapStyleType.ROUND)
    m.points = strokes([[-r, -r], [-r, r]], [[r, r], [r, -r]])
    return m.shift(np.array([*at[:2], 0.0]))


def check(at, size=42):
    return tex(r"\checkmark", size, INK).move_to([*at[:2], 0])


# ---------------------------------------------------------------- the graph with window and band

class Plot(VGroup):
    """The graph of a monotone function on a domain, with the window (p - d, p + d), the band f(p) - e to f(p) + e and the lens.

    k.p, k.d, k.e: the point, delta, eps. k.top: the height of the picture in units of y. k.lo: the left end of the domain.
    All other knobs are strengths from 0 to 1.
    """
    KNOBS = dict(
        p=0.5, d=0.1, e=0.5, top=4.0, lo=0.0, ghost=0.0,        # the picture; ghost: what was cut off left of lo
        axes=1.0, numbers=1.0, graph=1.0, grapha=1.0, ends=1.0, hole=0.0,
        band=0.0, win=0.0, box=0.0, dot=0.0, da=0.0, ea=0.0,    # band, window, its frame, the point, the arrows delta and eps
        run=0.0, runa=0.0,                                      # a second point inside the window: place (-1..1) and strength
        lens=0.0,                                               # the lens grows out of the window
        level=0.0, levelx=0.0,                                  # dashed lines from the point of the upper edge to both axes
    )

    def __init__(self, fn, x0, y0, wide, high, hi=1.0, lo_in=False, hi_in=True, right=1.0, steps=(1, 2, 5, 10, 20, 50), ticks=(),
                 lens_at=(0, 0), lens_half=(1.8, 1.35), numbers_y=True, **start):
        super().__init__()
        self.fn, self.x0, self.y0, self.wide, self.high = fn, x0, y0, wide, high
        self.hi, self.lo_in, self.hi_in, self.right, self.steps = hi, lo_in, hi_in, right, steps
        self.lens_at, self.lens_half, self.numbers_y = np.asarray(lens_at, float), np.asarray(lens_half, float), numbers_y
        self.op = ValueTracker(0.0)
        self.op.owner = self
        self.tie = None                                             # a function: delta follows the point p (every point has its own)
        self.k = SimpleNamespace(**{name: ValueTracker(start.get(name, v)) for name, v in self.KNOBS.items()})
        self.s = {}

        def shapes(*names, kind=Shape):
            for name in names:
                self.s[name] = kind()
                self.add(self.s[name])

        shapes("band", "strip", "stripout")
        shapes("axes", "bandlines", "winlines", "guides")
        shapes("ghost")
        shapes("graph", "inside", "bad", "box", kind=Glow)
        shapes("earrow", "darrow")
        shapes("hole", "enddots")
        shapes("runring")
        shapes("dot", kind=GlowDot)
        self.small = Glyphs.of(28)
        self.pool = Pool(40)
        self.add(self.pool)
        self.ticks = []
        for value, sign in ticks:
            m = tex(sign, 28, MUTED)
            m.at, m.show = value, ValueTracker(1.0)
            self.ticks.append(m)
            self.add(m)
        self.dname, self.ename = tex(r"\delta", 32, BLUE), tex(r"\varepsilon", 32, ORANGE)
        self.dname2 = tex(r"\delta", 32, BLUE)
        self.add(self.dname, self.dname2, self.ename)
        shapes("lbox", "lband", "lstrip", "lout", "llines", "lray")
        shapes("lgraph", "lbad", "lframe", kind=Glow)
        shapes("ldot", kind=GlowDot)
        self.layout_ok = True
        self.add_updater(Plot.follow)
        self.follow()

    def tick(self, i):
        return self.ticks[i].show

    # ---- places
    def x(self, q):
        return self.x0 + self.wide * np.asarray(q, float)

    def y(self, v):
        return self.y0 + self.high * np.asarray(v, float) / self.k.top.get_value()

    def at(self, q, v=None):
        return np.array([float(self.x(q)), float(self.y(self.fn.f(q) if v is None else v)), 0.0])

    # ---- the window
    def edges(self, p=None, d=None, lo=None):
        """[(argument, is it a point of the domain inside the window?)] for the left and the right side."""
        p = self.k.p.get_value() if p is None else p
        d = self.k.d.get_value() if d is None else d
        lo = self.k.lo.get_value() if lo is None else lo
        left = (lo, self.lo_in) if p - d < lo - 1e-12 else (p - d, False)
        right = (self.hi, self.hi_in) if p + d > self.hi + 1e-12 else (p + d, False)
        return left, right

    def gap(self):
        """The larger difference of the values at the two edges of the window."""
        p, fp = self.k.p.get_value(), float(self.fn.f(self.k.p.get_value()))
        return max(abs(float(self.fn.f(max(q, 1e-9))) - fp) for q, _ in self.edges(p))

    def badness(self):
        """0: the window is good, 1: it fails (a short blend between them)."""
        p, e = self.k.p.get_value(), self.k.e.get_value()
        fp, out = float(self.fn.f(p)), 0.0
        for q, inside in self.edges(p):
            g = abs(float(self.fn.f(max(q, 1e-9))) - fp)
            out = max(out, float(inside and g >= e - 1e-9), float(soft((g - e * (1 + 1e-7)) / (0.03 * e))))
        return out

    def tint(self):
        return blend(BLUE, RED, self.badness())

    # ---- drawing
    def follow(self):
        a = self.op.get_value()
        if a < 0.004:
            for m in self.s.values():
                m.clear()
            self.pool.draw([])
            for m in (*self.ticks, self.dname, self.dname2, self.ename):
                m.set_opacity(0)
            return
        if self.tie is not None:
            self.k.d.set_value(float(self.tie(self.k.p.get_value())))
        v = SimpleNamespace(**{name: t.get_value() for name, t in vars(self.k).items()})
        fp = float(self.fn.f(v.p))
        self.draw_axes(v, a)
        self.draw_graph(v, a)
        self.draw_window(v, a, fp)
        self.draw_lens(v, a, fp)

    def draw_axes(self, v, a):
        s, x0, y0 = self.s, self.x0, self.y0
        xr, yt = float(self.x(self.right)) + 0.45, y0 + self.high + 0.25
        al = a * v.axes
        tips = strokes([[xr, y0], [xr, y0], [x0, yt], [x0, yt]], [[xr - 0.13, y0 + 0.07], [xr - 0.13, y0 - 0.07], [x0 - 0.07, yt - 0.13], [x0 + 0.07, yt - 0.13]])
        marks = NOTHING
        for m in self.ticks:
            o = al * m.show.get_value()
            m.move_to([float(self.x(m.at)), y0 - 0.12 - m.height / 2, 0]).set_opacity(o)
            if o > 0.3:
                marks = join(marks, strokes([[self.x(m.at), y0 - 0.07]], [[self.x(m.at), y0 + 0.07]]))
        out, left = [], 1.0
        u = self.high / v.top
        if self.numbers_y and v.numbers * al > 0.004:
            weight = {}
            for step in self.steps:
                w = left * float(soft((step * u - 0.60) / 0.16))
                left -= w
                if w > 0.01:
                    for j in range(1, int(v.top / step + 1e-6) + 1):
                        weight[j * step] = weight.get(j * step, 0) + w
            g = self.small
            for value, w in weight.items():
                y = y0 + u * value
                o = w * al * v.numbers * float(clip01((y0 + self.high + 0.2 - y) / 0.2))
                if o > 0.02 and len(out) < 34:
                    t = str(value)
                    out += g.text(t, x0 - 0.2 - g.width(t), y - 0.09, MUTED, o)[0]
                    if o > 0.3:
                        marks = join(marks, strokes([[x0 - 0.07, y]], [[x0 + 0.07, y]]))
        self.pool.draw(out)
        s["axes"].put(join(strokes([[x0 - 0.12, y0], [x0, y0 - 0.12]], [[xr, y0], [x0, yt]]), tips, marks), stroke=(MUTED, 2.2, 0.9 * al))

    def visible(self, a, b, top):
        """The part of [a, b] where the graph is below `top`."""
        if self.fn.up:
            return a, min(b, float(self.fn.inverse(top)))
        return max(a, float(self.fn.inverse(top))), b

    def path(self, a, b, top, n=90):
        a, b = self.visible(a, b, top)
        if b - a < 1e-9:
            return NOTHING
        q = self.fn.points(a, b, n)
        return corners(np.stack([self.x(q), self.y(self.fn.f(q))], 1))

    def draw_graph(self, v, a):
        s = self.s
        top = v.top * 1.035
        lo = max(v.lo, 0.0)
        al = a * v.grapha
        a0, b0 = self.visible(max(lo, 1e-9 if not self.fn.up else 0.0), self.right if self.right < self.hi else self.hi, top)
        cut = mix(b0, a0, clip01(v.graph)) if not self.fn.up else a0
        end = b0 if not self.fn.up else mix(a0, b0, clip01(v.graph))
        q = self.fn.points(cut, end) if end - cut > 1e-9 else np.array([])
        s["graph"].put(corners(np.stack([self.x(q), self.y(self.fn.f(q))], 1)) if len(q) > 1 else NOTHING, BLUE, 4.2, al, glow=0.65)
        s["ghost"].put(self.path(1e-9, lo, top) if v.ghost > 0.004 and lo > 0 else NOTHING, stroke=(MUTED, 2.6, 0.6 * v.ghost * a))
        dots, y1 = NOTHING, float(self.fn.f(self.hi))
        if self.hi <= self.right and y1 <= v.top:
            dots = discs(self.x(self.hi), self.y(y1), 0.07)
        if self.lo_in and (lo > 0 or self.fn.up) and float(self.fn.f(max(lo, 1e-9))) <= top:
            dots = join(dots, discs(self.x(lo), self.y(float(self.fn.f(max(lo, 1e-9)))), 0.07))
        s["enddots"].put(dots, fill=(BLUE, al * v.ends * float(v.graph > 0.02)))
        s["hole"].put(discs(self.x(0), self.y0, 0.075), fill=(BG, v.hole * a), stroke=(INK, 2.6, v.hole * a))

    def draw_window(self, v, a, fp):
        s, y0, high = self.s, self.y0, self.high
        (ql, _), (qr, _) = self.edges(v.p, v.d, v.lo)
        red = self.badness()
        color = blend(BLUE, RED, red)
        cap = v.top * 1.035
        lo_v, hi_v = max(fp - v.e, 0.0), min(fp + v.e, cap)
        bl, br = self.x0, float(self.x(self.right)) + 0.12
        yb, yt = float(self.y(lo_v)), float(self.y(hi_v))
        s["band"].put(boxes(bl, br, yb, yt), fill=(ORANGE, 0.13 * v.band * a))
        lines = [strokes([[bl, self.y(w)]], [[br, self.y(w)]]) for w in (fp - v.e, fp + v.e) if 0 <= w <= cap]
        s["bandlines"].put(join(*lines), stroke=(ORANGE, 2.2, 0.85 * v.band * a))
        # the window: what lies in the domain is filled, the part outside the domain only has its dashed edge
        xl, xr = max(float(self.x(v.p - v.d)), self.x0), min(float(self.x(v.p + v.d)), br)
        dl, dr = float(self.x(ql)), float(self.x(qr))
        s["strip"].put(boxes(dl, dr, y0, y0 + high), fill=(color, 0.13 * v.win * a))
        out = [boxes(p, q, y0, y0 + high) for p, q in ((xl, dl), (dr, xr)) if q - p > 1e-3]
        s["stripout"].put(join(*out), fill=(MUTED, 0.07 * v.win * a))
        sides = [dashes([w, y0], [w, y0 + high]) for w, cut in ((xl, xl <= self.x0 + 1e-6), (xr, xr >= br - 1e-6)) if not cut]
        s["winlines"].put(join(*sides), stroke=(color, 2.2, 0.8 * v.win * a))
        if v.box > 0.004 and dr - dl > 1e-4:
            s["box"].put(corners([[dl, yb], [dr, yb], [dr, yt], [dl, yt], [dl, yb]]), color, 3.2, v.box * a, glow=0.55 + 0.6 * red)
        else:
            s["box"].clear()
        # the graph inside the window, and what leaves the band
        if v.win > 0.004:
            s["inside"].put(self.path(ql, qr, cap, 60), blend(BLUE, INK, 0.25), 5.0, v.win * a, glow=0.3)
            bad = NOTHING
            low, high_v = fp - v.e, fp + v.e
            for q0, q1 in ((ql, v.p), (v.p, qr)):
                f0, f1 = float(self.fn.f(max(q0, 1e-9))), float(self.fn.f(max(q1, 1e-9)))
                for lim in (low, high_v):
                    if min(f0, f1) < lim < max(f0, f1):
                        qc = float(self.fn.inverse(lim))
                        far = (q0, qc) if abs(f0 - fp) > abs(f1 - fp) else (qc, q1)
                        bad = join(bad, self.path(*far, cap, 60))
            s["bad"].put(bad, RED, 6.0, v.win * a, glow=1.1)
        else:
            s["inside"].clear(), s["bad"].clear()
        # the point, its guide and a second point running inside the window
        X, Y = float(self.x(v.p)), float(self.y(fp))
        s["dot"].put(X, Y, 0.085, INK, v.dot * a, glow=0.8)
        guides = dashes([X, y0], [X, Y - 0.1], 0.14) if v.dot > 0.004 else NOTHING
        s["runring"].clear()
        if v.runa > 0.004:
            q = float(np.clip(v.p + v.run * v.d, ql, qr))
            xq, yq = float(self.x(q)), float(self.y(float(self.fn.f(max(q, 1e-9)))))
            s["runring"].put(discs(xq, yq, 0.095), fill=(BG, v.runa * a), stroke=(INK, 3.4, v.runa * a))
            guides = join(guides, dashes([xq, y0], [xq, yq - 0.12], 0.14))
        if v.level > 0.004 or v.levelx > 0.004:                      # where the graph reaches the upper edge
            qe = float(self.fn.inverse(fp + v.e))
            guides = join(guides, dashes([self.x0, self.y(fp + v.e)], [mix(self.x0, self.x(qe), v.level), self.y(fp + v.e)], 0.14),
                          dashes([self.x(qe), self.y(fp + v.e)], [self.x(qe), mix(self.y(fp + v.e), y0, v.levelx)], 0.14) if v.levelx > 0.01 else NOTHING)
        s["guides"].put(guides, stroke=(INK, 2.0, 0.75 * a * max(v.dot, v.runa, v.level)))
        # the arrows of length delta (both sides) and eps
        ya = y0 - 0.90
        arrows = NOTHING
        for side, name in ((-1, self.dname), (1, self.dname2)):
            there = (side < 0 and ql < v.p - 0.5 * v.d) or (side > 0 and qr > v.p + 0.5 * v.d)
            o = v.da * a * there
            size = self.wide * v.d
            name.move_to([max(X + side * size / 2, self.x0), ya - 0.24, 0]).set_opacity(o * float(clip01((size - 0.18) / 0.12)))
            if o > 0.004:
                arrows = join(arrows, two_way([X, ya], [X + side * size, ya]))
        s["darrow"].put(arrows, stroke=(BLUE, 3.0, v.da * a))
        xe = br + 0.22
        ye = float(self.y(min(fp + v.e, cap)))
        self.ename.move_to([xe + 0.25, (Y + ye) / 2, 0]).set_opacity(v.ea * a)
        s["earrow"].put(two_way([xe, Y], [xe, ye]), stroke=(ORANGE, 3.0, v.ea * a))

    def draw_lens(self, v, a, fp):
        """The window enlarged: its frame always has the same size, so the graph turns steeper in it as the point moves."""
        s = self.s
        names = ("lbox", "lband", "lstrip", "lout", "llines", "lray", "lgraph", "lbad", "lframe", "ldot")
        g = v.lens
        if g < 0.004 or a < 0.004:
            for name in names:
                s[name].clear()
            return
        fx, fy = 1.45, 1.50                                          # how much more than the window the lens shows
        c0, half0 = np.array([float(self.x(v.p)), float(self.y(min(fp, v.top)))]), np.array([0.10, 0.10])
        c = mix(c0, self.lens_at, g)
        half = mix(half0, self.lens_half, g)
        o = a * float(soft(g * 1.6))
        ux, uy = half[0] / fx, half[1] / fy                           # screen size of delta and eps
        (ql, _), (qr, _) = self.edges(v.p, v.d, v.lo)
        red = self.badness()
        color = blend(BLUE, RED, red)
        square = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1], [-1, -1]])
        s["lbox"].put(corners(square * half + c), fill=(BG, 0.96 * o), stroke=(INK, 2.0, 0.85 * o))
        side = 1.0 if c0[0] < c[0] else -1.0                         # the two rays go to the side of the lens that faces the window
        far = float(soft((abs(c0[0] - c[0]) - half[0] - 0.1) / 0.5)) if g > 0.99 else 1.0
        s["lray"].put(strokes([c0 + half0 * [side, 1], c0 + half0 * [side, -1]], [c + half * [-side, 1], c + half * [-side, -1]]), stroke=(INK, 1.4, 0.45 * o * far))
        s["lband"].put(boxes(c[0] - half[0], c[0] + half[0], c[1] - uy, c[1] + uy), fill=(ORANGE, 0.14 * o))
        dl, dr = c[0] + (ql - v.p) / v.d * ux, c[0] + (qr - v.p) / v.d * ux
        s["lstrip"].put(boxes(dl, dr, c[1] - half[1], c[1] + half[1]), fill=(color, 0.13 * o))
        ends = [boxes(c[0] - ux, dl, c[1] - half[1], c[1] + half[1])] if dl > c[0] - ux + 1e-3 else []
        ends += [boxes(dr, c[0] + ux, c[1] - half[1], c[1] + half[1])] if dr < c[0] + ux - 1e-3 else []
        s["lout"].put(join(*ends), fill=(MUTED, 0.10 * o))
        s["llines"].put(join(dashes([c[0] - ux, c[1] - half[1]], [c[0] - ux, c[1] + half[1]]), dashes([c[0] + ux, c[1] - half[1]], [c[0] + ux, c[1] + half[1]])),
                        stroke=(color, 2.0, 0.8 * o))
        q = np.linspace(max(v.p - fx * v.d, v.lo, 1e-9), min(v.p + fx * v.d, self.hi), 121)
        yy = (self.fn.f(q) - fp) / v.e
        see = np.abs(yy) <= fy
        path = np.stack([c[0] + (q - v.p) / v.d * ux, c[1] + yy * uy], 1)
        s["lgraph"].put(corners(path[see]) if see.sum() > 1 else NOTHING, BLUE, 4.6, o, glow=0.6)
        wrong = see & (np.abs(yy) >= 1) & (np.abs(q - v.p) <= v.d)
        s["lbad"].put(corners(path[wrong]) if wrong.sum() > 1 and red > 0.01 else NOTHING, RED, 6.0, o, glow=1.0)
        s["lframe"].put(corners([[dl, c[1] - uy], [dr, c[1] - uy], [dr, c[1] + uy], [dl, c[1] + uy], [dl, c[1] - uy]]), color, 3.4, o, glow=0.6)
        s["ldot"].put(c[0], c[1], 0.085, INK, o, glow=0.8)


# ---------------------------------------------------------------- the scene base

class UniformBase(NarratedScene, HouseScene):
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
        r = Circle(radius=0.1, color=color, stroke_width=3.2).move_to([*np.asarray(at)[:2], 0])
        self.add(r)
        self.temporary.append(r)
        return r.animate(rate_func=ease_out_sine).scale(size / 0.1).set_stroke(width=0.4, opacity=0)

    def pulse(self, *mobs, s=1.10):
        """A swell and back of something that stands still."""
        from manim import there_and_back
        return [m.animate(rate_func=there_and_back).scale(s) for m in mobs]

    def marker(self, color=INK, width=3.4, glow=0.8):
        """A line that glides under the part of a formula the voice names: go({**under(m, part), ...})."""
        def draw(s, v):
            s["line"].put(strokes([[v.x0, v.y]], [[v.x1, v.y]]), color, width, v.a, glow=glow)
        return Drawn(draw, glows=("line",), x0=0.0, x1=0.1, y=0.0)

    def under(self, m, part, at_once=False, low=0.13):
        """Targets that bring the marker m under `part`; at_once: put it there while it is still hidden."""
        out = {m.k.x0: part.get_left()[0], m.k.x1: part.get_right()[0], m.k.y: part.get_bottom()[1] - low}
        if at_once:
            for tracker, value in out.items():
                tracker.set_value(value)
            return {}
        return out

    def shown(self):
        return [m for m in self.mobjects if hasattr(m, "op") and m.op.get_value() > 0]

    def clear_all(self, t=0.7, keep=()):
        """Everything on the screen fades out."""
        what = {m.op: 0.0 for m in self.shown() if m not in keep}
        if what:
            self.go(what, t=t)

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
        over = self.renderer.time - self._beat_end
        if over > 0.4 and hold == 0:
            logger.warning(f"LATE: {self._key} runs {over:.1f} s over its clip")
        super().finish_beat()
        if hold:
            self.wait(hold)

    def think(self, words, seconds):
        """The pause: sign, words and a ring that fills, as in `task_ask` of scenes/skew_lines_narrated.py; the same look and the same
        spot in all five videos of the series (right half, y = -2.1)."""
        sign = self.new(VGroup(pause_icon(INK), label(words, 26, INK)).arrange(RIGHT, buff=0.25))
        fit(sign, RING_SIGN)
        sign.move_to([RING_X + sign.width / 2, RING_Y, 0])
        self.go(on(sign), t=0.5)
        self.finish_beat()
        ring = Arc(radius=0.28, start_angle=TAU / 4, angle=-TAU, color=INK, stroke_width=7).move_to([RING_X + RING_SIGN + 0.45, RING_Y, 0])
        self.play(Create(ring, rate_func=linear), run_time=whole_frames(seconds))
        self.play(FadeOut(ring), run_time=whole_frames(0.3))
        return (sign,)


__all__ = [n for n in dir() if not n.startswith("__")]
