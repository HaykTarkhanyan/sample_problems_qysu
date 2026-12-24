"""Test shot for the video on typical reports: the bells, the curve and the line that touches it, silent
(information_theory/typical/BRIEF.md).

One axis, the share of positives among n patients (each positive with probability 0,1). Two bells: how many reports have
this share (ORANGE, C(n,k)/2^n) and what we get (INK, the binomial probability); the report "all negative" is RED. n goes
from 10 to 1000, the bells part, the red column sinks. Then the orange bell opens into the logarithm of the same numbers:
the dots (how many, in bits per patient), their roof h(q), and the line of the surprise of one report. They touch at 0,1,
right above what we get.

Quick look (from animations/, 480p15; 30 s of video, 2 to 6 min on the laptop):
    python tools/non_essential/with_lock.py <venv python> tools/render_check.py scenes/typical_hero.py TypicalHero
A part only: TYP_FROM=11 TYP_TO=19 (seconds of the shot) before the command.
Final: 1080p60 on Google Cloud (animations/cloud/README.md, quality=h, c2d-highcpu-4, split=3): 90 s of rendering.

How it is drawn: one clock; every shape is a function of the time, and one updater writes the new points into the same
shapes (nothing is swapped while an animation runs). Between two whole n the factorials are continued by the Gamma
function, so every column top glides; at a whole n it is the exact mass. The columns sit at k/n on grids that refine each
other (10, 20, 100, 200, 1000): old columns get narrower and stay in place, new ones grow between them.
"""
import os
import sys
from math import log2
from pathlib import Path

import numpy as np
from scipy.special import gammaln

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import DOWN, LEFT, RIGHT, UL, UP, CapStyleType, MathTex, ManimColor, ValueTracker, VGroup, VMobject, linear, logger  # noqa: E402
from manim.utils.rate_functions import ease_in_out_sine, ease_out_cubic, ease_out_sine, smooth  # noqa: E402

from _la3d import Glyphs, Pool, whole_frames  # noqa: E402
from _template import BG, BLUE, INK, MUTED, ORANGE, RED, HouseScene, label  # noqa: E402

P = 0.1
SLOPE = log2(9)                                           # of the line: log2((1 - P) / P)
S0 = -log2(1 - P)                                         # the surprise of a negative result, 0,152 bits
H = S0 + SLOPE * P                                        # the entropy, 0,469 bits
EPS_Q = 0.1 / SLOPE                                       # the fixed band: 0,1 bits of surprise = 0,0315 in the share

# ---------------------------------------------------------------- the layout (scene units)
X0, WIDE = -5.45, 11.3                                    # share 0 and the length of the axis
BASE = -2.30                                              # the axis under the bells
PEAK1, PEAK2 = 4.95, 1.32                                 # height of the peak of "what we get", before and after
UBASE, BIT = -0.58, 2.20                                  # the upper picture: its zero line and one bit
TOP = 1.8                                                 # bits shown; the line leaves the picture there
OFF = 0.62                                                # the scale of the bells stands left of the first column
N_AT = ((3.95, 3.62), (0.55, -1.00))                      # upper left corner of the number of patients, before and after
LENS_AT, LENS_W, LENS_H, LENS_BIT = (4.35, 2.62), 2.15, 0.98, 95.0   # centre and half sides of the lens; height of one bit in it

# ---------------------------------------------------------------- the time table (seconds)
GROW = (-0.35, 1.4)                                       # the first columns are already rising in the first frame
RUN1 = (3.0, 8.3)                                         # n: 10 -> 1000
PLACES = 8.3                                              # the three places light up one after the other
SPLIT = (10.4, 12.3)                                      # what we get sinks into the lower strip, how many rises
OPEN = (11.9, 14.2)                                       # how many: from the plain scale to the logarithm
BACK = (12.7, 14.5)                                       # n: 1000 -> 100
ROOF = (14.3, 15.5)
LAND = (15.5, 17.5)                                       # the line comes down until it touches the curve
STRINGS = (17.6, 18.8)
LENS = (19.0, 21.9)                                       # it travels for 1,2 s; the line is laid flat; the curve comes off it
LENS_OUT = (22.8, 23.4)
THREAD = (23.3, 24.3)                                     # a light falls from the touching point to what we get
BAND = (24.9, 25.7)
RUN2 = (25.8, 28.8)                                       # n: 100 -> 1000
END = 30.0
CUTS = (1.4, 3.0, 8.3, 10.4, 12.3, 14.5, 15.5, 17.5, 19.0, 21.9, 23.4, 24.9, 25.8, 28.8, END)


def ramp(t, span, rate=smooth):
    a, b = span
    return float(rate(np.clip((t - a) / (b - a), 0.0, 1.0)))


def mix(a, b, u):
    return a + (b - a) * u


def qx(q):
    return X0 + WIDE * q


# ---------------------------------------------------------------- the numbers

def log2_binom(n, q):
    """log2 C(n, nq); for a real n the Gamma function continues the factorials."""
    q = np.clip(q, 0.0, 1.0)
    return (gammaln(n + 1) - gammaln(n * q + 1) - gammaln(n * (1 - q) + 1)) / np.log(2)


def surprise(q):
    return S0 + SLOPE * q


def entropy(q):
    q = np.clip(np.asarray(q, float), 0.0, 1.0)
    out = np.zeros_like(q)
    for x in (q, 1 - q):
        inside = x > 0
        out[inside] -= x[inside] * np.log2(x[inside])
    return out


def mass(n, q):
    """What we get: the probability of the share q among n patients."""
    return 2.0 ** (log2_binom(n, q) - n * surprise(q))


def crowd(n, q):
    """How many: the part of all 2^n reports that has the share q."""
    return 2.0 ** (log2_binom(n, q) - n)


GRIDS = (10, 20, 100, 200, 1000)


def grid(n):
    """(shares, widths in shares, weight 0..1) of the columns at a real n."""
    j = min(int(np.searchsorted(GRIDS, n + 1e-9, side="right")) - 1, len(GRIDS) - 2)
    a, b = GRIDS[j], GRIDS[j + 1]
    u = float(ease_in_out_sine(np.clip(np.log(n / a) / np.log(b / a), 0, 1)))
    i = np.arange(b + 1)
    old = i % (b // a) == 0
    return i / b, np.where(old, mix(1 / a, 1 / b, u), u / b), np.where(old, 1.0, u)


# ---------------------------------------------------------------- drawing: fixed shapes, new points every frame

def rgba(color, opacity):
    return np.array([[*ManimColor(color).to_rgb(), float(opacity)]])


def corners(p):
    """The points of a polyline through p (k, 2) as straight cubic curves."""
    p = np.column_stack([np.asarray(p, float), np.zeros(len(p))])
    a, b = p[:-1], p[1:]
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=1).reshape(-1, 3)


def boxes(x0, x1, y0, y1):
    """Rectangles as separate closed subpaths of one shape (no seams between neighbours)."""
    x0, x1, y0, y1 = np.broadcast_arrays(*(np.asarray(v, float) for v in (x0, x1, y0, y1)))
    q = np.stack([np.stack(c, -1) for c in ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))], axis=1)
    q = np.concatenate([q, np.zeros((*q.shape[:2], 1))], axis=2)
    a, b = q[:, :-1], q[:, 1:]
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=2).reshape(-1, 3)


def strokes(a, b):
    """Separate straight segments a[i] -> b[i] in one shape."""
    a, b = (np.column_stack([v, np.zeros(len(v))]) for v in (np.asarray(a, float), np.asarray(b, float)))
    return np.stack([a, a + (b - a) / 3, a + 2 * (b - a) / 3, b], axis=1).reshape(-1, 3)


_K = 0.5522847498
_CIRCLE = np.array([[1, 0], [1, _K], [_K, 1], [0, 1], [0, 1], [-_K, 1], [-1, _K], [-1, 0], [-1, 0], [-1, -_K], [-_K, -1],
                    [0, -1], [0, -1], [_K, -1], [1, -_K], [1, 0]], float)


def discs(x, y, r):
    x, y, r = np.broadcast_arrays(*(np.asarray(v, float) for v in (x, y, r)))
    p = _CIRCLE[None] * r[:, None, None] + np.stack([x, y], -1)[:, None]
    return np.concatenate([p, np.zeros((*p.shape[:2], 1))], axis=2).reshape(-1, 3)


NOTHING = np.zeros((0, 3))
FINE = np.linspace(0, 1, 2001)


class Shape(VMobject):
    """One shape for the whole shot: put() gives it new points and a new style, clear() empties it."""

    def put(self, points, fill=None, stroke=None):
        self.points = points if len(points) else NOTHING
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
            s.put(points if glow * opacity > 0.004 else NOTHING, stroke=(color, width * (1 + spread * k), o * glow * opacity))
        self[-1].put(points if opacity > 0.004 else NOTHING, stroke=(color, width, opacity))

    def clear(self):
        for s in self:
            s.clear()


class GlowDot(VGroup):
    LAYERS = [(1 - i / 11, 0.052) for i in range(11)]

    def __init__(self):
        super().__init__(*[Shape() for _ in range(len(self.LAYERS) + 1)])

    def put(self, x, y, r, color=INK, opacity=1.0, glow=1.0):
        for s, (k, o) in zip(self, self.LAYERS):
            s.put(discs([x], [y], [r * (1 + 3.2 * k)]) if opacity * glow > 0.004 else NOTHING, fill=(color, o * glow * opacity))
        self[-1].put(discs([x], [y], [r]) if opacity > 0.004 else NOTHING, fill=(color, opacity))


def number(v):
    return f"{v:g}".replace(".", ",")


CAPTIONS = ("Մեկ առանցք, երեք տարբեր տեղ",
            "Ուղիղը կորին շոշափում է մեկ կետում",
            "Ինչ ստանում ենք, հենց այդ կետի տակ է")
CAP_TIMES = ((8.4, 10.7), (17.1, 23.2), (23.5, 99))


class TypicalHero(HouseScene):

    # ------------------------------------------------------------ what every quantity is at the time t

    def patients(self, t):
        up = ramp(t, RUN1, ease_in_out_sine)
        back = ramp(t, BACK, ease_in_out_sine)
        again = ramp(t, RUN2, ease_in_out_sine)
        return 10.0 ** (1 + 2 * up - back + again)

    def redraw(self, _=None):
        t = self.clock.get_value()
        s = self.s
        n = self.patients(t)
        split, opened = ramp(t, SPLIT), ramp(t, OPEN)
        grown = (t - GROW[0]) / (GROW[1] - GROW[0])
        peak = mix(PEAK1, PEAK2, split)                       # screen height of the peak of "what we get"
        unit = peak / float(mass(n, P))                       # screen height of probability 1
        ubase = mix(BASE, UBASE, split)                       # the orange bell and its axis rise
        unit1 = PEAK1 / float(mass(n, P))

        def lin(q):
            """The orange height: plain scale -> logarithm per patient (the same numbers)."""
            return mix(unit1 * crowd(n, q), BIT * log2_binom(n, q) / n, opened)

        hit = ramp(t, (THREAD[1] - 0.15, THREAD[1] + 0.25)) * (1 - 0.75 * ramp(t, (THREAD[1] + 0.35, THREAD[1] + 1.3)))
        lit = 0.55 + 0.9 * hit

        # the columns
        q, w, on = grid(n)
        gap = np.interp(np.log10(n), [1, 1.6, 2.3], [0.20, 0.14, 0.0])
        half = np.maximum(w * WIDE * (1 - gap) / 2, 0.0)
        up = 1 - (1 - np.clip(grown * 1.7 - 0.7 * q, 0, 1)) ** 3 if grown < 1 else 1.0
        cols = np.interp(np.log10(n), [2.0, 2.3], [1.0, 0.0])   # above 200 patients the area under the outline takes over
        line = np.interp(np.log10(n), [1.15, 1.75], [0.0, 1.0]) # the outline takes over from the caps
        up = up * smooth_array(np.clip(on / 0.7, 0, 1))
        hi, ho = unit * mass(n, q) * up, unit1 * crowd(n, q) * up
        x = qx(q)
        plain = 1 - ramp(t, (OPEN[0] - 0.3, OPEN[0] + 0.6))     # the orange columns are gone before the bell opens
        for name, h, base, color, a in (("ink", hi, BASE, INK, 1.0), ("orange", ho, ubase, ORANGE, plain)):
            see = (h > 0.004) & (half > 1e-4)
            if name == "ink":
                see &= q > 1e-9
            pts = boxes(x[see] - half[see], x[see] + half[see], base, base + h[see])
            s[name + "_cols"].put(pts, fill=(color, (0.30 + 0.45 * hit * (name == "ink")) * a * cols))
            s[name + "_caps"].put(strokes(np.stack([x[see] - half[see], base + h[see]], 1),
                                          np.stack([x[see] + half[see], base + h[see]], 1)),
                                  stroke=(color, 4.0, a * (1 - line)))
        # "all negative": the first column of the same bell, RED
        red_h = float(hi[0])
        a = 1.0 if red_h > 0.004 else 0.0
        s["red_col"].put(boxes([X0 - half[0]], [X0 + half[0]], BASE, BASE + red_h) if a else NOTHING, fill=(RED, 0.42),
                         stroke=(RED, 2.2, 0.9))

        # outlines and the areas under them
        qi = FINE[unit * mass(n, FINE) > 0.018]
        qi = np.unique(np.concatenate([np.linspace(qi[0], qi[-1], 121), P + (qi[-1] - qi[0]) * np.linspace(-0.2, 0.2, 61)]))
        qi = qi[qi >= 0]
        yi = BASE + unit * mass(n, qi) * (1 if grown >= 1 else 0)
        s["ink_area"].put(corners(np.vstack([np.stack([qx(qi), yi], 1), [[qx(qi[-1]), BASE], [qx(qi[0]), BASE],
                                                                         [qx(qi[0]), yi[0]]]])), fill=(INK, (0.30 + 0.45 * hit) * (1 - cols)))
        s["ink_line"].put(corners(np.stack([qx(qi), yi], 1)), INK, 3.2, line, glow=lit)

        runs = ramp(t, (OPEN[0], OPEN[0] + 0.9), ease_in_out_sine)  # the feet of the orange bell run out along its axis
        seen = FINE[unit1 * crowd(n, FINE) > 0.018]
        wide = mix(0.5 - seen[0], 0.5, runs)
        near = min(4 * np.sqrt(0.25 / n), wide)
        qo = np.unique(np.clip(np.concatenate([0.5 + wide * np.sin(np.linspace(-np.pi / 2, np.pi / 2, 161)),
                                               0.5 + near * np.linspace(-1, 1, 121)]), 0, 1))
        yo = ubase + lin(qo)
        beads = ramp(t, (BACK[0] + 0.9, BACK[1]))               # the outline breaks up into the dots
        s["orange_area"].put(corners(np.vstack([np.stack([qx(qo), yo], 1), [[qx(qo[-1]), ubase], [qx(qo[0]), ubase],
                                                                            [qx(qo[0]), yo[0]]]])),
                             fill=(ORANGE, 0.28 * (1 - cols) * (1 - opened)))
        s["orange_line"].put(corners(np.stack([qx(qo), yo], 1)), ORANGE, 3.2, line * (1 - beads), glow=0.5)
        if beads > 0:
            r = 0.043 * np.where(on >= 1, 1.0, on)
            s["dots"].put(discs(x, ubase + lin(q), r), fill=(ORANGE, 0.85 * beads))
        else:
            s["dots"].clear()

        self.draw_axes(t, unit, split)
        self.draw_main(t, ubase, n)
        side = mix(0.5, 0.905, ramp(t, (OPEN[0] + 0.5, OPEN[1] + 0.2)))
        self.draw_words(t, n, red_h, split, peak, (side, ubase + float(lin(np.linspace(side - 0.085, min(side + 0.085, 1), 25)).max()) + 0.36))

    # ------------------------------------------------------------ axes and ticks

    def draw_axes(self, t, unit, split):
        s = self.s
        reach = 1.0
        marks = np.array([0, 0.1, 0.5, 1.0])
        s["axis"].put(np.vstack([strokes([[X0 - 0.12 - (OFF - 0.12) * (1 - split), BASE]], [[X0 + (WIDE + 0.25) * reach, BASE]]),
                                 strokes(np.stack([qx(marks), 0 * marks + BASE], 1), np.stack([qx(marks), 0 * marks + BASE - 0.09], 1))]),
                      stroke=(MUTED, 2, 0.9))
        # the probability scale of the bells: it stretches with them and its ticks move along
        top = mix(PEAK1 + 0.35, PEAK2 + 0.18, split)
        xs = X0 - OFF * (1 - split)
        s["scale"].put(strokes([[xs, BASE]], [[xs, BASE + top]]), stroke=(MUTED, 2, 0.9))
        g, out = self.small, []
        for v in (0.4, 0.3, 0.2, 0.1, 0.05, 0.04, 0.03, 0.02, 0.01):
            y = v * unit
            if y > top + 0.05:
                continue
            tenth = v * 10 % 1 < 1e-9
            if split < 0.5:                                   # tall picture: whole steps, finer ones when there is room
                room = unit * (0.1 if tenth else 0.05 if v == 0.05 else 0.01)
                a = np.clip((room - 0.70) / 0.30, 0, 1) * (1 - 2 * split)
            else:                                             # low strip: one tick near the peak
                a = np.clip((y / PEAK2 - 0.58) / 0.15, 0, 1) * (2 * split - 1) * (v in (0.1, 0.04, 0.02))
            a *= np.clip((top + 0.05 - y) / 0.25, 0, 1) * ramp(t, (0.1, 0.9))
            if a > 0.01:
                txt = number(v)
                out += g.text(txt, xs - 0.17 - g.width(txt), BASE + y - 0.09, MUTED, a)[0]
                if a > 0.4:
                    s["scale"].points = np.vstack([s["scale"].points, strokes([[xs - 0.09, BASE + y]], [[xs, BASE + y]])])
        self.scale_numbers.draw(out)
        # the upper picture: zero line, ticks 0,5; 1; 1,5
        a = ramp(t, SPLIT)
        base = mix(BASE, UBASE, split)
        ys = base + BIT * np.array([0.5, 1.0, 1.5])
        out = ramp(t, (OPEN[0], OPEN[0] + 0.9), ease_in_out_sine)
        rise = ramp(t, (OPEN[0] + 0.8, OPEN[1] + 0.1))
        s["upper"].put(np.vstack([strokes([[mix(qx(0.43), X0 - 0.12, out), base]], [[mix(qx(0.57), X0 + WIDE + 0.25, out), base]]),
                                  strokes([[X0, base]], [[X0, base + (BIT * TOP + 0.12) * rise]]) if rise > 0 else NOTHING,
                                  strokes(np.stack([0 * ys + X0 - 0.09, ys], 1), np.stack([0 * ys + X0, ys], 1))
                                  if rise > 0.9 else NOTHING]) if a > 0 else NOTHING, stroke=(MUTED, 2, 0.9 * a))
        out = []
        for v in (0.5, 1, 1.5):
            txt = number(v)
            o = ramp(t, (OPEN[1] - 0.5, OPEN[1] + 0.3))
            if o > 0:
                out += g.text(txt, X0 - 0.2 - g.width(txt), base + BIT * v - 0.09, MUTED, o)[0]
        self.bit_numbers.draw(out)

    # ------------------------------------------------------------ the roof, the line, the strings, the thread, the band

    def draw_main(self, t, base, n):
        s = self.s
        q = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, 261))
        front = ramp(t, ROOF, ease_in_out_sine)
        if front > 0:
            q1 = np.append(q[q < front], front)
            s["roof"].put(corners(np.stack([qx(q1), base + BIT * entropy(q1)], 1)) if len(q1) > 1 else NOTHING, ORANGE, 4.2, 1.0,
                          glow=0.75)
        else:
            s["roof"].clear()

        # the line comes down onto the curve
        land = ramp(t, LAND, ease_out_sine)
        lift = 0.62 * (1 - land)
        a = ramp(t, (LAND[0], LAND[0] + 0.7))
        end = (TOP - S0 - lift) / SLOPE
        if a > 0:
            y = lambda v: base + BIT * (surprise(v) + lift)                                        # noqa: E731
            s["line"].put(corners([[qx(0), y(0)], [qx(end), y(end)]]), BLUE, 4.2, a, glow=0.75)
            d = np.array([WIDE, BIT * SLOPE])
            d /= np.linalg.norm(d)
            tip, side = np.array([qx(end), y(end)]) + 0.20 * d, np.array([-d[1], d[0]])
            s["tip"].put(corners([tip, tip - 0.27 * d + 0.10 * side, tip - 0.27 * d - 0.10 * side, tip]), fill=(BLUE, a))
        else:
            s["line"].clear(), s["tip"].clear()

        x1, y1 = qx(P), base + BIT * H
        touch = ramp(t, (LAND[1] - 0.45, LAND[1] + 0.25))
        self.touch.put(x1, y1, 0.085 * (0.4 + 0.6 * touch), INK, touch, glow=touch)
        ring = ramp(t, (LAND[1] - 0.1, LAND[1] + 1.2), ease_out_sine)
        s["ring"].put(discs([x1], [y1], [0.12 + 0.75 * ring]) if 0 < ring < 1 else NOTHING, stroke=(INK, 3 * (1 - ring) + 0.4, 0.9 * (1 - ring)))

        # the gap: a string from every dot up to the line, opening from the touching point to both sides
        reach = ramp(t, STRINGS, ease_in_out_sine) * 0.62
        k = np.arange(0, 60)
        qs = k / 100
        lo, hi = log2_binom(n, qs) / n, np.minimum(surprise(qs), TOP)
        grow = smooth_array(np.clip((reach - np.abs(qs - P)) / 0.08, 0, 1))
        pale = np.clip((0.575 - qs) / 0.07, 0, 1)
        for i, one in enumerate(self.strings):
            if grow[i] <= 0.01:
                one.clear()
                continue
            red = i == 0
            one.put(strokes([[qx(qs[i]), base + BIT * lo[i]]], [[qx(qs[i]), base + BIT * mix(lo[i], hi[i], grow[i])]]),
                    stroke=(RED if red else BLUE, 3.4 if red else 1.7, (0.95 if red else 0.42) * pale[i]))
        self.red_dot.put(qx(0), base + BIT * S0, 0.062, RED, float(grow[0]), glow=0.6)

        # the thread from the touching point down to what we get
        fall = ramp(t, THREAD, ease_in_out_sine)
        y0, y2 = y1 - 0.13, BASE + PEAK2 + 0.05
        cut = np.linspace(y0, y2, 15)
        a, b = cut[:-1:2], cut[1::2]
        front = mix(y0, y2, fall)
        see = a > front
        s["thread"].put(strokes(np.stack([0 * a[see] + x1, a[see]], 1), np.stack([0 * a[see] + x1, np.maximum(b[see], front)], 1))
                        if fall > 0 and see.any() else NOTHING, stroke=(INK, 2.6, 0.95))
        self.drop.put(x1, front, 0.05, INK, 1.0 if 0 < fall < 1 else 0.0, glow=1.0)

        # the fixed band: from the lower axis up past the touching point, fading out above it
        glow = ramp(t, BAND)
        full, top = base + BIT * 0.66, base + BIT * 1.02
        level = mix(BASE, top, glow)
        xa, xb = qx(P - EPS_Q), qx(P + EPS_Q)
        cuts = np.concatenate([[BASE], np.linspace(full, top, len(self.band))])
        for one, edge, y0, y3, o in zip(self.band, self.edges, cuts[:-1], cuts[1:], np.linspace(1, 0, len(self.band) + 1)[:-1]):
            y3 = min(y3, level)
            on = glow > 0 and y3 > y0
            one.put(boxes([xa], [xb], y0, y3) if on else NOTHING, fill=(INK, 0.14 * o))
            edge.put(strokes([[xa, y0], [xb, y0]], [[xa, y3], [xb, y3]]) if on else NOTHING, stroke=(INK, 1.8, 0.7 * o))
        self.draw_lens(t, base)

    def draw_lens(self, t, base):
        """A box grows out of the touching point; in it the line is laid flat and the gap is stretched."""
        s = self.s
        g = ramp(t, (LENS[0], LENS[0] + 1.2))
        away = ramp(t, LENS_OUT)
        a = ramp(t, (LENS[0], LENS[0] + 0.35)) * (1 - away)
        flat = ramp(t, (LENS[0] + 1.0, LENS[0] + 1.8), ease_in_out_sine)
        wide = ramp(t, (LENS[0] + 1.6, LENS[1]), ease_in_out_sine)
        names = ("lens_box", "lens_ray", "lens_gap", "lens_curve", "lens_line", "lens_mark")
        if a <= 0.004:
            for k in names:
                s[k].clear()
            self.lens_dot.put(0, 0, 0.01, INK, 0)
            self.lens_words.set_opacity(0)
            return
        w0 = 0.05                                              # half of the window, in shares
        small = np.array([w0 * WIDE, w0 * WIDE * LENS_H / LENS_W])
        c0 = np.array([qx(P), base + BIT * H])
        c = mix(c0, np.array(LENS_AT), g) + np.array([0, 0.5 * np.sin(np.pi * g)])      # over the dome, not through it
        half = mix(small, np.array([LENS_W, LENS_H]), g)
        square = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1], [-1, -1]])
        s["lens_box"].put(corners(square * half + c), fill=(BG, 0.97 * ramp(g, (0.55, 1.0)) * (1 - away)), stroke=(INK, 1.8, 0.8 * a))
        s["lens_ray"].put(corners(square * small + c0), stroke=(INK, 1.4, 0.55 * a))
        vs = np.exp(mix(np.log(BIT * half[0] / small[0]), np.log(LENS_BIT), wide))
        level = mix(0.0, 0.5, flat) * half[1]
        qs = np.linspace(P - w0, P + w0, 161)
        lean = (surprise(qs) - H) * (1 - flat)
        yl = level + vs * lean
        yc = level + vs * (entropy(qs) - surprise(qs) + lean)
        xs = c[0] + (qs - P) / w0 * half[0]
        inside = lambda y: np.abs(y) <= half[1]                                                    # noqa: E731
        both = np.clip(np.stack([yl, yc]), -half[1], half[1]) + c[1]
        s["lens_gap"].put(corners(np.vstack([np.stack([xs, both[0]], 1), np.stack([xs, both[1]], 1)[::-1], [[xs[0], both[0][0]]]])),
                          fill=(BLUE, 0.22 * a * wide))
        for name, y, color in (("lens_curve", yc, ORANGE), ("lens_line", yl, BLUE)):
            see = inside(y)
            s[name].put(corners(np.stack([xs[see], c[1] + y[see]], 1)), color, 4.0, a, glow=0.6)
        self.lens_dot.put(c[0], c[1] + level, 0.075, INK, a, glow=0.9)
        q3 = 0.13
        gap = surprise(q3) - float(entropy(np.array([q3]))[0])
        x3, y3 = c[0] + (q3 - P) / w0 * half[0], c[1] + level
        o = ramp(t, (LENS[1] - 0.3, LENS[1] + 0.3)) * a
        s["lens_mark"].put(strokes([[x3, y3]], [[x3, y3 - vs * gap]]), stroke=(INK, 2.6, o))
        self.lens_words.set_opacity(o)

    # ------------------------------------------------------------ words and numbers

    def draw_words(self, t, n, red_h, split, peak, orange_at):
        w, s = self.words, self.s
        shown = ramp(t, (0.3, 1.1))
        # the number of patients: first at the top, then beside "what we get"
        below = split > 0.5
        o = ramp(t, (SPLIT[1] - 0.5, SPLIT[1] + 0.2)) if below else 1 - ramp(t, (SPLIT[0], SPLIT[0] + 0.6))
        w["n"].move_to([*N_AT[int(below)], 0], aligned_edge=UL).set_opacity(o)
        x, y = w["n"][1][0][1].get_right()[0] + 0.16, w["n"][1][0][0].get_bottom()[1]
        self.n_number.draw(self.big.text(str(int(round(n))), x, y, INK, o)[0])
        # names of the bells; that of "what we get" fades over too, or it would run into the other one halfway
        w["ink"].move_to([-3.55, BASE + (0.66 if below else peak - 0.25), 0], aligned_edge=LEFT).set_opacity(shown * o)
        w["orange"].move_to([qx(orange_at[0]), orange_at[1], 0]).set_opacity(shown)
        # "all negative" has its name under its place on the axis; the number stands on its column
        w["red"].set_opacity(shown)
        gone = ramp(t, (SPLIT[0], SPLIT[0] + 0.6))
        w["red10"].move_to([X0, BASE + red_h + 0.27, 0]).set_opacity(shown * (1 - ramp(t, (RUN1[0], RUN1[0] + 0.7))))
        w["red1000"].set_opacity(ramp(t, (RUN1[1] - 0.5, RUN1[1] + 0.3)) * (1 - gone))
        # three places on one axis
        for i, (name, q, color) in enumerate((("red", 0.0, RED), ("ink", P, INK), ("orange", 0.5, ORANGE))):
            t0 = PLACES + 0.5 * i
            lit = ramp(t, (t0, t0 + 0.5))
            keep = 1.0 if name == "red" else 1 - ramp(t, (SPLIT[0], SPLIT[0] + 0.6))
            s[name + "_place"].put(discs([qx(q)], [BASE], [0.075 * lit]) if lit * keep > 0.004 else NOTHING, fill=(color, lit * keep))
            r = ramp(t, (t0, t0 + 1.1), ease_out_sine)
            s[name + "_ripple"].put(discs([qx(q)], [BASE], [0.08 + 0.42 * r]) if 0 < r < 1 else NOTHING,
                                    stroke=(color, 3 * (1 - r) + 0.4, 0.9 * (1 - r)))
            w["ticks"][i].set_opacity(1 - lit)
            w["lit_ticks"][i].set_opacity(lit)
        for name, a, b in (("in100", BAND[1] - 0.4, RUN2[0] + 0.3), ("in1000", RUN2[1] - 0.3, 99)):
            w[name].set_opacity(ramp(t, (a, a + 0.6)) * (1 - ramp(t, (b, b + 0.6))))
        w["inside"].set_opacity(ramp(t, (BAND[1] - 0.4, BAND[1] + 0.2)))
        for i, (a, b) in enumerate(CAP_TIMES):
            self.caps[i].set_opacity(ramp(t, (a, a + 0.6)) * (1 - ramp(t, (b - 0.5, b))))
        w["bits"].set_opacity(ramp(t, (OPEN[1] - 0.4, OPEN[1] + 0.4)))
        w["blue"].set_opacity(ramp(t, (LAND[1] - 0.6, LAND[1] + 0.2)))

    # ------------------------------------------------------------ the scene

    def construct(self):
        start, stop = float(os.environ.get("TYP_FROM", 0)), float(os.environ.get("TYP_TO", END))
        self.clock = ValueTracker(start)
        self.small, self.big = Glyphs.of(28), Glyphs.of(46)
        self.s = s = {}

        def shapes(*names, kind=Shape):
            for k in names:
                s[k] = kind()
                self.add(s[k])

        director = VMobject()
        self.add(director)                                      # first in the scene: everything after it is redrawn
        self.band, self.edges = [Shape() for _ in range(16)], [Shape() for _ in range(16)]
        self.add(*self.band, *self.edges)
        shapes("orange_area", "ink_area", "orange_cols", "ink_cols", "red_col")
        self.strings = [Shape() for _ in range(60)]
        self.add(*self.strings)
        shapes("axis", "scale", "upper", "orange_caps", "ink_caps")
        shapes("orange_line", "ink_line", kind=Glow)
        shapes("dots")
        shapes("roof", "line", kind=Glow)
        shapes("tip", "thread", "ring", *[k + end for k in ("red", "ink", "orange") for end in ("_place", "_ripple")])
        self.red_dot, self.touch, self.drop = GlowDot(), GlowDot(), GlowDot()
        self.scale_numbers, self.bit_numbers, self.n_number = Pool(40), Pool(20), Pool(12)
        self.add(self.red_dot, self.touch, self.drop, self.scale_numbers, self.bit_numbers, self.n_number)
        shapes("lens_ray", "lens_box", "lens_gap")
        shapes("lens_curve", "lens_line", kind=Glow)
        shapes("lens_mark")
        self.lens_dot = GlowDot()
        self.add(self.lens_dot)

        # words
        def tick(v, q, c):
            return MathTex(v, font_size=30, color=c).next_to([qx(q), BASE, 0], DOWN, buff=0.2)

        places = (("0", 0), ("0{,}1", 0.1), ("0{,}5", 0.5))
        ticks = VGroup(*[tick(v, q, MUTED) for v, q in (*places, ("1", 1))])
        lit_ticks = VGroup(*[tick(v, q, c) for (v, q), c in zip(places, (RED, INK, ORANGE))])
        share = label("դրականների մասնաբաժինը", 24, MUTED).move_to([qx(0.75), BASE - 0.36, 0])
        red = VGroup(label("բոլորը", 22, RED), label("բացասական", 22, RED)).arrange(DOWN, buff=0.07)
        red.move_to([X0, BASE - 0.60, 0], aligned_edge=UP)
        blue = VGroup(label("որքան հազվադեպ", 24, BLUE), label("է մեկը", 24, BLUE)).arrange(DOWN, buff=0.1, aligned_edge=RIGHT)
        at = 1.40                                                 # bits: the height of its first line, left of the line
        blue.shift(np.array([qx((at - S0) / SLOPE) - 0.38, UBASE + BIT * at, 0]) - blue[0].get_right())
        blue[1].align_to(blue[0], LEFT)
        self.words = {
            "ink": label("ինչ ենք ստանում", 26, INK), "orange": label("քանիսն են", 26, ORANGE), "red": red, "blue": blue,
            "red10": MathTex(r"0{,}35", font_size=32, color=RED),
            "red1000": MathTex(r"\approx 10^{-46}", font_size=32, color=RED).move_to([X0 + 0.02, BASE + 0.32, 0]),
            "bits": label("բիթ՝ մեկ պացիենտի հաշվով", 22, MUTED).move_to([X0 + 0.2, UBASE + BIT * TOP, 0], aligned_edge=LEFT),
            "n": VGroup(label("պացիենտների թիվը", 22, MUTED), MathTex("n =", font_size=46, color=INK)).arrange(
                DOWN, buff=0.2, aligned_edge=LEFT),
            "ticks": ticks, "lit_ticks": lit_ticks, "inside": label("շերտի մեջ", 22, MUTED),
        }
        self.words["inside"].move_to([3.95, N_AT[1][1], 0], aligned_edge=UL)
        n_row = self.words["n"].copy().move_to([*N_AT[1], 0], aligned_edge=UL)[1]
        for n, digits in ((100, 0), (1000, 1)):
            k = np.arange(n + 1)
            part = 100 * float(mass(n, k / n)[np.abs(k / n - P) <= EPS_Q].sum())
            logger.info(f"inside the band for n = {n}: {part:.3f} %")
            text = MathTex(f"{part:.{digits}f}".replace(".", "{,}") + r"\,\%", font_size=46, color=INK)
            self.words[f"in{n}"] = text.next_to([3.95, 0, 0], RIGHT, buff=0).set_y(n_row.get_center()[1] + 0.05)
        (cx, cy), third = LENS_AT, 0.03 / 0.05 * LENS_W
        lens = VGroup(MathTex(r"0{,}007", font_size=30, color=INK).move_to([cx + third + 0.12, cy + 0.14, 0], aligned_edge=LEFT),
                      *[MathTex(v, font_size=26, color=MUTED).move_to([cx + dx, cy - LENS_H + 0.2, 0])
                        for v, dx in ((r"0{,}1", 0), (r"0{,}13", third))])
        self.lens_words = lens
        self.caps = [label(c, 30).to_edge(DOWN, buff=0.34) for c in CAPTIONS]
        self.add(VGroup(ticks, lit_ticks), share, *[self.words[k] for k in ("n", "ink", "orange", "red", "red10", "red1000", "bits", "blue",
                                                                      "inside", "in100", "in1000")],
                 lens, *self.caps)
        self.redraw()
        director.add_updater(self.redraw)

        marks = [start, *[c for c in CUTS if start < c < stop], stop]
        for a, b in zip(marks[:-1], marks[1:]):
            self.play(self.clock.animate(rate_func=linear).set_value(b), run_time=whole_frames(b - a))
        logger.info(f"end: {self.clock.get_value():.1f} s")

    def play(self, *args, **kwargs):
        self.__dict__.setdefault("_warned_off_frame", set()).add(id(self.clock))      # a tracker is not on the screen
        super().play(*args, **kwargs)


def smooth_array(u):
    return u * u * (3 - 2 * u)
