"""The stage of the video on area in polar coordinates (scenes/ma_polar_narrated.py). No Armenian text here; it is in the scene file.

    disc = Disc()                               the circle, its centre and the rays that divide the turn
    hand = Hand(SPIRAL)                         the ray, the bright segment on it and the point at its end; k.th is its angle
    swept = Swept(SPIRAL)                       curve and covered area up to the angle k.th
    fan = Fan(8)                                inner and outer sectors, the red pieces and how they turn back into one sector
    fine = FineFan()                            any number of parts as two exact outlines
    plot, cols, fines = Plot(), Cols(8), FineCols()   the graph of x^2 with the same sums as columns
    gauge = Gauge()                             the scale from 0 to 1 ("part of the disc") with the three guesses and the marks s, S

**One turn** drives everything: hand.k.th, fan.k.lowg, plot.k.wall and cols.k.lowg get their targets in the same linear play, so the ray, the
opening sector, the line in the plot and the opening column always belong to the same x.

**The fan closes** (the high point): red piece i keeps its two distances and only turns back about the centre while its tracker fan.u[i] goes
from 0 to 1. It lands on the one before it, because it begins at the distance where that one ends.

The fixed shapes, the trackers and the scene base (go, think, until_phrase with a warning when a picture is late) are those of
ma_darboux_stage.py, so that the two sister videos look alike. The numbers are checked in math_analysis/active_videos/polar/check_numbers.py.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from _la3d import Glyphs, Pool  # noqa: E402
from ma_darboux_stage import (  # noqa: E402,F401  (re-exported for the scene file)
    BG, BLUE, INK, MUTED, NOTHING, ORANGE, PANEL, RED, DarbouxBase, Drawn, ValueTracker, VGroup, around, arrow, boxes, check, clip01, corners, cross,
    dashes, discs, ease_in_out_sine, fit, frame, join, label, linear, mix, off, on, parts, row, still, strokes, tex, there_and_back, two_way, win,
)

# ---------------------------------------------------------------- fixed places
C = (-3.95, 0.10)                                         # the disc: centre and radius
R = 2.65
SCALE_X = 0.62                                            # the scale, as high as the disc
PX, PY, PSIDE = 2.75, -1.75, 3.75                         # the unit square of the plot of x^2
TAU = 2 * np.pi


# ---------------------------------------------------------------- the curves: distance as a function of the angle
def spiral(t):
    return np.asarray(t, float) / TAU


def lemniscate(t):
    return np.sqrt(np.maximum(np.cos(2 * np.asarray(t, float)), 0.0))


LEMNISCATE = ((-np.pi / 4, np.pi / 4), (3 * np.pi / 4, 5 * np.pi / 4))        # where r exists, in the turn from -pi/4 to 7 pi/4


def general(t):
    """The example of `region` and `formula`: in the middle one of five parts the largest distance is inside."""
    return 0.75 + 0.15 * np.cos(4 * np.asarray(t, float))


ALPHA, BETA = np.pi / 6, 5 * np.pi / 6


def bounds(rfun, angles, k=81):
    """Smallest and largest distance on every closed part."""
    q = np.linspace(0, 1, k)
    v = rfun(angles[:-1, None] + np.diff(angles)[:, None] * q[None])
    return v.min(axis=1), v.max(axis=1)


# ---------------------------------------------------------------- paths
def polar(c, r, t):
    t = np.asarray(t, float)
    return np.stack([c[0] + r * np.cos(t), c[1] + r * np.sin(t)], axis=-1)


def flat(p):
    p = np.asarray(p, float).reshape(-1, 2)
    return np.column_stack([p, np.zeros(len(p))])


def arc(c, r, a, b):
    """An arc of the circle from the angle a to b (either way round) as cubic curves."""
    k = max(1, int(np.ceil(abs(b - a) / (np.pi / 9) - 1e-9)))
    t = np.linspace(a, b, k + 1)
    h = 4 / 3 * np.tan((b - a) / k / 4) * r
    p, d = polar(c, r, t), h * np.stack([-np.sin(t), np.cos(t)], axis=-1)
    return flat(np.stack([p[:-1], p[:-1] + d[:-1], p[1:] - d[1:], p[1:]], axis=1))


def piece(c, r0, r1, a, b):
    """The part of the ring between the distances r0 and r1 over the angles a to b, closed; a sector when r0 is 0."""
    if r1 < 1e-6 or b - a < 1e-6:
        return NOTHING
    if r0 < 1e-6:
        return join(strokes([c], [polar(c, r1, a)]), arc(c, r1, a, b), strokes([polar(c, r1, b)], [c]))
    return join(strokes([polar(c, r0, a)], [polar(c, r1, a)]), arc(c, r1, a, b), strokes([polar(c, r1, b)], [polar(c, r0, b)]), arc(c, r0, b, a))


def curve_points(c, unit, rfun, a, b):
    t = np.linspace(a, b, max(12, int(abs(b - a) / TAU * 420)))
    r = unit * rfun(t)
    return np.stack([c[0] + r * np.cos(t), c[1] + r * np.sin(t)], axis=-1)


def dashed_arc(c, r, a, b, step=0.17, share=0.6):
    n = max(1, int(round(abs(b - a) * r / step)))
    t = np.linspace(a, b, n + 1)
    return join(*[arc(c, r, u, u + (w - u) * share) for u, w in zip(t, t[1:])])


# ---------------------------------------------------------------- disc, ray, covered area

class Disc(Drawn):
    """The MUTED circle with its centre. Knobs: four, eight (the rays that divide the turn), one (a radius drawn at 40 degrees), rim (the
    circle lights up)."""

    def __init__(self, c=C, unit=R, **start):
        self.c, self.unit = np.asarray(c, float), unit
        layers = [("shapes", "rays"), ("shapes", "circle"), ("glows", "lit"), ("glows", "one"), ("shapes", "centre")]
        super().__init__(self.picture, layers, z=0.6, **{"four": 0.0, "eight": 0.0, "one": 0.0, "rim": 0.0, **start})

    def at(self, r, t):
        return np.array([*polar(self.c, self.unit * r, t), 0.0])

    def picture(self, s, v):
        c, u = self.c, self.unit
        s["circle"].put(arc(c, u, 0, TAU), stroke=(MUTED, 2.6, v.a))
        s["lit"].put(arc(c, u, 0, TAU) if v.rim > 0.01 else NOTHING, INK, 4.5, v.rim * v.a, glow=1.0)
        four, eight = np.arange(4) * TAU / 4, (np.arange(4) + 0.5) * TAU / 4
        k = max(v.four, v.eight)
        s["rays"].put(join(strokes([c] * 4, polar(c, u * np.ones(4), four)) if k > 0.01 else NOTHING,
                           strokes([c] * 4, polar(c, u * np.ones(4) * clip01(v.eight), eight)) if v.eight > 0.01 else NOTHING), stroke=(MUTED, 2.0, 0.75 * k * v.a))
        tip = polar(c, u * clip01(v.one * 2), np.radians(40))
        s["one"].put(strokes([c], [tip]) if v.one > 0.01 else NOTHING, INK, 4.0, float(clip01(v.one * 2)) * v.a, glow=0.6)
        s["centre"].put(discs(*c, 0.055), fill=(MUTED, v.a))


def there(spans, t):
    return any(a - 1e-6 <= t <= b + 1e-6 for a, b in spans)


class Hand(Drawn):
    """The ray, the segment from the centre to the point, and the point. Where no distance exists the ray is MUTED and dashed and has no point.
    Knobs: th (the angle), ray, seg, pt (strengths), twin (the same half a turn later)."""

    def __init__(self, rfun=spiral, spans=((0.0, TAU),), c=C, unit=R, reach=1.0, z=3.6, **start):
        self.rfun, self.spans, self.c, self.unit, self.reach = rfun, spans, np.asarray(c, float), unit, reach
        layers = [("shapes", "ray"), ("shapes", "dash"), ("glows", "seg"), ("glows", "seg2"), ("dots", "pt"), ("dots", "pt2")]
        super().__init__(self.picture, layers, z=z, **{"th": spans[0][0], "ray": 1.0, "seg": 1.0, "pt": 1.0, "twin": 0.0, **start})

    def r(self):
        return float(self.rfun(self.k.th.get_value()))

    def picture(self, s, v):
        c, u = self.c, self.unit
        ok = there(self.spans, v.th)
        end = polar(c, u * self.reach, v.th)
        s["ray"].put(strokes([c], [end]) if ok else NOTHING, stroke=(INK, 2.4, 0.55 * v.ray * v.a))
        s["dash"].put(NOTHING if ok else dashes(c, end, 0.2), stroke=(MUTED, 3.0, v.ray * v.a))
        for name, dot, turn, o in (("seg", "pt", 0.0, 1.0), ("seg2", "pt2", np.pi, v.twin)):
            r = float(self.rfun(v.th + turn)) if ok else 0.0
            p = polar(c, u * r, v.th + turn)
            s[name].put(strokes([c], [p]) if ok and u * r > 0.02 and o > 0.01 else NOTHING, INK, 5.0, v.seg * o * v.a, glow=0.8)
            s[dot].put(*p, 0.085, INK, v.pt * o * v.a if ok else 0.0, glow=0.9)


class Swept(Drawn):
    """The curve r(theta) and what the segment has covered, up to the angle k.th. Knobs: th, area, curve (strengths), lit (the curve lights up)."""

    def __init__(self, rfun=spiral, spans=((0.0, TAU),), c=C, unit=R, **start):
        self.rfun, self.spans, self.c, self.unit = rfun, spans, np.asarray(c, float), unit
        super().__init__(self.picture, [("shapes", "area"), ("glows", "curve")], z=3.0, **{"th": spans[0][0], "area": 1.0, "curve": 1.0, "lit": 0.0, **start})
        self.s["area"].set_z_index(0.2)

    def picture(self, s, v):
        area, line = [], []
        for a, b in self.spans:
            e = min(v.th, b)
            if e - a < 1e-3:
                continue
            p = curve_points(self.c, self.unit, self.rfun, a, e)
            line.append(corners(p))
            area.append(corners(np.vstack([self.c, p, self.c])))
        s["area"].put(join(*area), fill=(INK, 0.17 * v.area * v.a))
        s["curve"].put(join(*line), INK, 4.2, v.curve * v.a, glow=0.5 + 0.9 * v.lit)


class Slice(Drawn):
    """One BLUE sector that can open to a whole disc. Knobs: r, from_, to (angles)."""

    def __init__(self, r, a, b, c=C, unit=R, color=BLUE, z=1.4):
        self.c, self.unit = np.asarray(c, float), unit

        def draw(s, v):
            path = piece(self.c, 0.0, unit * v.r, v.from_, v.to) if v.to - v.from_ < TAU - 1e-4 else arc(self.c, unit * v.r, 0, TAU)
            s["s"].put(path, fill=(color, 0.38 * v.a), stroke=(color, 3.2, v.a))
        super().__init__(draw, [("shapes", "s")], z=z, r=r, from_=a, to=b)


# ---------------------------------------------------------------- the fans

class Fan(Drawn):
    """Inner and outer sectors of one division, the red pieces between them and how they turn back into the first part.

    Knobs: low, up, red (strengths), lowg, upg (how many parts are open, counted from the first; the fraction is the angle of the one that is
    opening), fill (fill of the BLUE sectors), first (the first piece lights up), seam (at 0 the pieces are one sector), rim (the empty sector that
    waits), ghost (what stays behind), rays (the two rays of the first part). u[i]: how far piece i has turned back.
    """

    def __init__(self, angles, lo, hi, c=C, unit=R, z=1.0, **start):
        self.a, self.lo, self.hi = (np.asarray(v, float) for v in (angles, lo, hi))
        self.n, self.c, self.unit = len(self.lo), np.asarray(c, float), unit
        self.u = [ValueTracker(0.0) for _ in range(self.n)]
        layers = [("shapes", "low"), ("shapes", "ghost"), ("shapes", "up"), ("shapes", "rim"), ("shapes", "red"), ("shapes", "one"), ("glows", "rays"),
                  ("glows", "litglow"), ("shapes", "lit")]
        knobs = dict(low=0.0, up=0.0, red=0.0, lowg=self.n, upg=self.n, fill=1.0, first=0.0, seam=1.0, rim=0.0, ghost=1.0, rays=0.0)
        super().__init__(self.picture, layers, z=z, **{**knobs, **start})

    @classmethod
    def of(cls, n, **kw):
        """The spiral with n equal parts: a part begins at the distance i/n and ends at (i+1)/n."""
        i = np.arange(n)
        return cls(np.arange(n + 1) * TAU / n, i / n, (i + 1) / n, **kw)

    def opened(self, radii, g):
        out = []
        for i in range(self.n):
            o = float(clip01(g - i))
            if o > 1e-3:
                out.append(piece(self.c, 0.0, self.unit * radii[i], self.a[i], mix(self.a[i], self.a[i + 1], o)))
        return join(*out)

    def red_piece(self, i, turned=True):
        back = self.u[i].get_value() * (self.a[i] - self.a[0]) if turned else 0.0
        return piece(self.c, self.unit * self.lo[i], self.unit * self.hi[i], self.a[i] - back, self.a[i + 1] - back)

    def picture(self, s, v):
        c, unit, a = self.c, self.unit, v.a
        s["low"].put(self.opened(self.lo, v.lowg) if v.low > 0.004 else NOTHING, fill=(BLUE, 0.36 * v.low * v.fill * a), stroke=(BLUE, 3.0, v.low * mix(0.40, 1.0, v.fill) * a))
        s["up"].put(self.opened(self.hi, v.upg) if v.up > 0.004 else NOTHING, stroke=(ORANGE, 2.8, v.up * mix(0.45, 1.0, v.fill) * a))
        if v.rays > 0.01:
            s["rays"].put(strokes([c, c], polar(c, unit * np.ones(2), self.a[:2])), INK, 3.6, v.rays * a, glow=0.8)
        else:
            s["rays"].clear()
        top = unit * float(self.hi.max())
        s["rim"].put(join(dashes(c, polar(c, top, self.a[0]), 0.14), dashes(c, polar(c, top, self.a[1]), 0.14), dashed_arc(c, top, self.a[0], self.a[1], 0.14))
                     if v.rim > 0.01 else NOTHING, stroke=(RED, 2.4, v.rim * a))
        if v.red < 0.004:
            for name in ("red", "ghost", "one", "lit", "litglow"):
                s[name].clear()
            return
        o = v.red * a
        u = np.array([t.get_value() for t in self.u])
        lit = clip01(np.minimum(u, 1 - u) * 14)
        lit[0] = max(lit[0], v.first)
        quiet = [i for i in range(self.n) if lit[i] < 0.01]
        moving = [i for i in range(self.n) if lit[i] >= 0.01]
        gone = [i for i in range(self.n) if u[i] > 0.004]
        s["red"].put(join(*[self.red_piece(i) for i in quiet]), fill=(RED, 0.55 * o), stroke=(RED, 2.4, v.seam * o))
        s["ghost"].put(join(*[self.red_piece(i, False) for i in gone]), stroke=(MUTED, 1.8, 0.75 * v.ghost * o))
        path = join(*[self.red_piece(i) for i in moving])
        g = float(lit.max())
        s["lit"].put(path, fill=(RED, mix(0.55, 0.85, g) * o), stroke=(RED, 2.4, o))
        s["litglow"].put(path, RED, 2.8, 0.9 * g * o, glow=1.2)
        s["one"].put(piece(c, 0.0, top, self.a[0], self.a[1]), stroke=(RED, 3.4, (1 - v.seam) * o))


def outline(c, unit, angles, radii):
    """The boundary of a fan with many sectors, from the first ray to the last, without inner borders."""
    out, before = [], c
    for a, b, r in zip(angles, angles[1:], radii):
        p = polar(c, unit * r, a)
        if np.linalg.norm(p - before) > 1e-6:
            out.append(strokes([before], [p]))
        if r > 1e-9:
            out.append(arc(c, unit * r, a, b))
        before = polar(c, unit * r, b)
    out.append(strokes([before], [c]))
    return join(*out)


class FineFan(Drawn):
    """Both fans for the whole number nearest to k.n as two outlines with the red band between them."""

    def __init__(self, rfun=spiral, a=0.0, b=TAU, c=C, unit=R, n=8, **start):
        self.rfun, self.ab, self.c, self.unit = rfun, (a, b), np.asarray(c, float), unit
        self.kept = {}
        layers = [("shapes", "low"), ("shapes", "red"), ("shapes", "lowline"), ("shapes", "upline")]
        super().__init__(self.picture, layers, z=1.5, **{"n": float(n), "low": 1.0, "up": 1.0, "red": 1.0, **start})

    @property
    def n(self):
        return max(1, int(round(self.k.n.get_value())))

    def paths(self, n):
        if n not in self.kept:
            angles = np.linspace(*self.ab, n + 1)
            lo, hi = bounds(self.rfun, angles)
            low, up = outline(self.c, self.unit, angles, lo), outline(self.c, self.unit, angles, hi)
            self.kept[n] = low, up, join(up, low[::-1])
        return self.kept[n]

    def picture(self, s, v):
        low, up, band = self.paths(self.n)
        s["low"].put(low, fill=(BLUE, 0.34 * v.low * v.a))
        s["red"].put(band, fill=(RED, 0.80 * v.red * v.a))
        s["lowline"].put(low, stroke=(BLUE, 2.0, v.low * v.a))
        s["upline"].put(up, stroke=(ORANGE, 2.0, v.up * v.a))


def joints(fan):
    """Each arc runs along the outer edge of a piece and the inner edge of the next one: the same distance. Knob g: how many are drawn."""
    def draw(s, v):
        out = []
        for i in range(fan.n - 1):
            o = float(clip01(v.g - i))
            if o > 0.02:
                out.append(arc(fan.c, fan.unit * fan.hi[i], fan.a[i], mix(fan.a[i], fan.a[i + 2], o)))
        s["arcs"].put(join(*out), INK, 4.6, v.a, glow=0.8)
    return Drawn(draw, [("glows", "arcs")], z=3.8, g=0.0)


def lengths(rfun=spiral, n=56, c=C, unit=R):
    """The segments of n directions side by side: "the sum of the lengths". Knob g: how far the turn has come."""
    t = (np.arange(n) + 1) * TAU / n
    ends = np.stack([c[0] + unit * rfun(t) * np.cos(t), c[1] + unit * rfun(t) * np.sin(t)], axis=-1)

    def draw(s, v):
        k = int(round(n * v.g))
        s["rays"].put(strokes([c] * k, ends[:k]) if k else NOTHING, stroke=(INK, 2.0, 0.55 * v.a))
    return Drawn(draw, [("shapes", "rays")], z=2.6, g=0.0)


def way_back(r=1.08, a=np.radians(337), b=np.radians(24)):
    """The arrow from the last part back to the first one, outside the circle. Knob g: how much of it is drawn."""
    def draw(s, v):
        e = mix(a, b, v.g)
        p = polar(C, R * r, e)
        d = np.array([np.sin(e), -np.cos(e)])                       # the direction of the way back at its end
        n = np.array([-d[1], d[0]])
        tip = strokes([p, p], [p - 0.2 * (d + 0.6 * n), p - 0.2 * (d - 0.6 * n)])
        s["way"].put(join(arc(C, R * r, a, e), tip) if v.g > 0.02 else NOTHING, stroke=(MUTED, 4.0, v.a))
    return Drawn(draw, [("shapes", "way")], z=3.0, g=0.0)


# ---------------------------------------------------------------- the plot of x^2 with the same sums

def px(q):
    return PX + PSIDE * np.asarray(q, float)


def py(v):
    return PY + PSIDE * np.asarray(v, float)


class Plot(Drawn):
    """Axes and graph of x^2 on [0, 1]. Knobs: graph (how much is drawn), area, wall (the line that goes with the ray), walla."""

    def __init__(self, **start):
        names = [tex(t, 28, MUTED).move_to([x, y, 0]) for t, x, y in (("0", PX - 0.12, PY - 0.30), ("1", PX + PSIDE, PY - 0.30), ("1", PX - 0.26, PY + PSIDE))]
        layers = [("shapes", "area"), ("shapes", "axes"), ("glows", "graph"), ("glows", "wall")]
        super().__init__(self.picture, layers, z=3.0, extra=names, **{"graph": 1.0, "area": 0.0, "wall": 0.0, "walla": 0.0, **start})
        self.names = names
        self.s["area"].set_z_index(0.2)
        self.s["axes"].set_z_index(0.6)

    def picture(self, s, v):
        x1, y1 = PX + PSIDE, PY + PSIDE
        s["axes"].put(join(strokes([[PX, PY], [PX, PY]], [[x1 + 0.25, PY], [PX, y1 + 0.25]]), strokes([[x1, PY - 0.08], [PX - 0.08, y1]], [[x1, PY + 0.08], [PX + 0.08, y1]])),
                      stroke=(MUTED, 2.4, v.a))
        for m in self.extra:
            m.set_opacity(v.a)
        q = np.linspace(0, max(v.graph, 1e-3), 120)
        p = np.column_stack([px(q), py(q * q)])
        s["graph"].put(corners(p) if v.graph > 0.01 else NOTHING, INK, 4.2, v.a, glow=0.5)
        s["area"].put(corners(np.vstack([[PX, PY], p, [p[-1][0], PY]])), fill=(INK, 0.17 * v.area * v.a))
        x = float(px(v.wall))
        s["wall"].put(strokes([[x, PY]], [[x, py(max(v.wall**2, 0.02))]]), INK, 4.6, v.walla * v.a, glow=0.8)


class Cols(Drawn):
    """Lower and upper columns of x^2 for n equal parts; they open to the right with lowg, upg like the sectors of a Fan."""

    def __init__(self, n, only=None, **start):
        self.n, self.only = n, only

        def draw(s, v):
            i = np.arange(n) if only is None else np.array(only)
            for name, power, g, strength in (("low", i, v.lowg, v.low), ("up", i + 1, v.upg, v.up)):
                o = clip01(g - i)
                k = (o > 1e-3) & (power > 0) & (strength > 0.004)
                path = boxes(px(i[k] / n), px((i[k] + o[k]) / n), PY, py((power[k] / n) ** 2)) if k.any() else NOTHING
                if name == "low":
                    s["low"].put(path, fill=(BLUE, 0.36 * strength * v.a), stroke=(BLUE, 3.0, strength * v.a))
                else:
                    s["up"].put(path, stroke=(ORANGE, 2.8, strength * v.a))
        super().__init__(draw, [("shapes", "low"), ("shapes", "up")], z=1.0, **{"low": 0.0, "up": 0.0, "lowg": n, "upg": n, **start})


class FineCols(Drawn):
    """Both sums of x^2 for the whole number nearest to k.n, as two outlines with the red band."""

    def __init__(self, n=8, **start):
        def draw(s, v):
            m = max(1, int(round(v.n)))
            x = np.repeat(px(np.arange(m + 1) / m), 2)[1:-1]
            low, up = (np.column_stack([x, np.repeat(py((np.arange(m) + d) ** 2 / m**2), 2)]) for d in (0, 1))
            s["low"].put(corners(np.vstack([[x[0], PY], low, [x[-1], PY], [x[0], PY]])), fill=(BLUE, 0.34 * v.a))
            s["red"].put(corners(np.vstack([up, low[::-1], up[:1]])), fill=(RED, 0.80 * v.a))
            s["lowline"].put(corners(low), stroke=(BLUE, 2.0, v.a))
            s["upline"].put(corners(up), stroke=(ORANGE, 2.0, v.a))
        super().__init__(draw, [("shapes", k) for k in ("low", "red", "lowline", "upline")], z=1.5, **{"n": float(n), **start})


# ---------------------------------------------------------------- the scale "part of the disc"

def sums(n):
    """Inner and outer fan of the spiral as parts of the disc; the same numbers as the sums of x^2 on [0, 1]."""
    return (n - 1) * (2 * n - 1) / (6 * n * n), (n + 1) * (2 * n + 1) / (6 * n * n)


class Gauge(Drawn):
    """The vertical scale from 0 to 1, as high as the disc.

    k.s, k.S: the two marks, k.sa, k.Sa: their strength, k.val: the live values (`digits` decimals), k.red: the piece between them, k.mid: the
    stretch between them lit in INK with its name; k.guess: the three ticks; k.xa, k.xc: a and c are crossed out, k.yes: b is checked; k.more:
    three other numbers; k.pa, k.pb, k.pc: a tick lights up."""
    AT = {"a": 1 / 2, "b": 1 / 3, "c": 1 / 4}
    MORE = (0.30, 0.35, 0.38)

    def __init__(self, letters, name, **start):
        self.digits, self.source = 2, None
        self.ends = [tex(t, 28, MUTED).move_to([SCALE_X + 0.30, self.y(v) + d, 0]) for t, v, d in (("0", 0, 0.02), ("1", 1, 0))]
        self.head = name.move_to([SCALE_X, self.y(1) + 0.36, 0])
        self.labels = {}
        for (k, v), letter, t in zip(self.AT.items(), letters, ("1/2", "1/3", "1/4")):
            g = row(letter, tex(t, 30), buff=0.12)
            self.labels[k] = g.move_to([SCALE_X - 0.30 - g.width / 2, self.y(v), 0])
        self.names = {"s": tex("s=", 34, BLUE), "S": tex("S=", 34, ORANGE)}
        self.mid = tex(r"\frac P\pi", 34)
        self.glyphs, self.pool = Glyphs.of(34), Pool(24)
        layers = [("shapes", "line"), ("shapes", "midline"), ("glows", "red"), ("shapes", "more"), ("glows", "a"), ("glows", "b"), ("glows", "c"), ("shapes", "x"),
                  ("shapes", "yes"), ("glows", "low"), ("glows", "up")]
        knobs = dict(s=0.0, S=1.0, sa=0.0, Sa=0.0, val=1.0, red=0.0, mid=0.0, guess=1.0, xa=0.0, xc=0.0, yes=0.0, more=0.0, pa=0.0, pb=0.0, pc=0.0)
        extra = (*self.ends, self.head, *self.labels.values(), *self.names.values(), self.mid, self.pool)
        super().__init__(self.picture, layers, z=5.0, extra=extra, **{**knobs, **start})

    @staticmethod
    def y(v):
        return C[1] - R + 2 * R * v

    def bar(self, v, half=0.17):
        return strokes([[SCALE_X - half, self.y(v)]], [[SCALE_X + half, self.y(v)]])

    def picture(self, s, v):
        a = v.a
        if self.source is not None:
            v.s, v.S = self.source()
            self.k.s.set_value(v.s), self.k.S.set_value(v.S)
        s["line"].put(join(strokes([[SCALE_X, self.y(0)]], [[SCALE_X, self.y(1)]]), self.bar(0, 0.10), self.bar(1, 0.10)), stroke=(MUTED, 2.6, a))
        for m in (*self.ends, self.head):
            m.set_opacity(a)
        out = {"a": v.xa, "b": 0.0, "c": v.xc}
        for k, beat in (("a", v.pa), ("b", v.pb), ("c", v.pc)):
            o = v.guess * mix(1.0, 0.42, out[k]) * a
            s[k].put(strokes([[SCALE_X - 0.20, self.y(self.AT[k])]], [[SCALE_X + 0.02, self.y(self.AT[k])]]), INK, 4.0 + 1.5 * beat, o, glow=0.3 + 1.2 * beat)
            self.labels[k].set_opacity(o)
        crosses = []
        for k in ("a", "c"):
            if out[k] > 0.01:
                x, y, r = self.labels[k].get_left()[0] - 0.24, self.y(self.AT[k]), 0.12 * out[k]
                crosses.append(strokes([[x - r, y - r], [x - r, y + r]], [[x + r, y + r], [x + r, y - r]]))
        s["x"].put(join(*crosses), stroke=(INK, 5.0, a))
        x, y = self.labels["b"].get_left()[0] - 0.26, self.y(1 / 3)
        s["yes"].put(corners([[x - 0.13, y + 0.0], [x - 0.04, y - 0.11], [x + 0.13, y + 0.14]]) if v.yes > 0.01 else NOTHING, stroke=(INK, 5.0, v.yes * a))
        s["more"].put(join(*[self.bar(q, 0.10) for q in self.MORE]) if v.more > 0.01 else NOTHING, stroke=(INK, 3.0, v.more * a))
        gap = (v.S - v.s) * 2 * R
        stretch = strokes([[SCALE_X, self.y(v.s)]], [[SCALE_X, self.y(v.S)]]) if gap > 0.004 else NOTHING
        s["midline"].put(stretch, stroke=(INK, 12.0, 0.45 * v.mid * a))
        s["red"].put(stretch if v.red > 0.004 else NOTHING, RED, 8.0, v.red * a, glow=0.5, spread=2.0)
        s["low"].put(self.bar(v.s), BLUE, 5.5, v.sa * a, glow=0.8)
        s["up"].put(self.bar(v.S), ORANGE, 5.5, v.Sa * a, glow=0.8)
        self.mid.move_to([SCALE_X + 0.62, (self.y(v.s) + self.y(v.S)) / 2, 0]).set_opacity(v.mid * a)
        # the live values stand at their marks and give way to each other when these come close
        ys, yS, room = self.y(v.s), self.y(v.S), 0.50
        if yS - ys < room and v.sa > 0.01 and v.Sa > 0.01:
            m = (ys + yS) / 2
            ys, yS = m - room / 2, m + room / 2
        x, shapes = SCALE_X + 0.32, []
        for key, y, value, color, strength in (("s", ys, v.s, BLUE, v.sa), ("S", yS, v.S, ORANGE, v.Sa)):
            o, m = strength * v.val * a, self.names[key]
            m.move_to([x + m.width / 2, y, 0]).set_opacity(float(o))
            if o > 0.004:
                shapes += self.glyphs.text(f"{value:.{self.digits}f}".replace(".", ","), x + m.width + 0.10, y - 0.108, color, o)[0]
        self.pool.draw(shapes)


def mean_disc(r=0.5):
    """The circle whose radius is the mean distance, one half; its disc is a quarter of the unit disc. Knobs: ring, fill."""
    name = tex(r"\frac12", 32).move_to([*(polar(C, R * r, np.radians(62)) + np.array([0.28, 0.42])), 0])

    def draw(s, v):
        s["fill"].put(arc(C, R * r, 0, TAU), fill=(INK, 0.24 * v.fill * v.a))
        s["ring"].put(dashed_arc(C, R * r, 0, max(TAU * v.ring, 0.05), 0.16) if v.ring > 0.01 else NOTHING, stroke=(INK, 3.0, v.a))
        name.set_opacity(float(clip01(v.ring * 2 - 1)) * v.a)
    return Drawn(draw, [("shapes", "fill"), ("shapes", "ring")], z=3.3, extra=(name,), ring=0.0, fill=0.0)


# ---------------------------------------------------------------- numbers that change

class Ticker(Drawn):
    """One of several formulas at the same place, chosen by the knob i."""

    def __init__(self, mobs, z=6):
        self.mobs = mobs

        def draw(s, v):
            j = int(round(v.i))
            for k, m in enumerate(mobs):
                m.set_opacity(v.a if k == j else 0.0)
        super().__init__(draw, [], z=z, extra=mobs, i=0.0)


class Live(Drawn):
    """Rows such as "n = 12" or "2 pi r = 4,0 pi" with live numbers: items are (tex before, function, decimals, tex after, colour)."""

    def __init__(self, items, at, size=36, gap=0.8, z=6):
        self.glyphs, self.pool = Glyphs.of(size), Pool(16 * len(items))
        self.items = [(tex(b, size, c), f, d, tex(e, size, c) if e else None, c) for b, f, d, e, c in items]
        fixed = [m for b, _, _, e, _ in self.items for m in (b, e) if m is not None]
        self.width_ = sum(b.width + 0.12 + self.glyphs.width(self.text(f, d)) + (e.width + 0.05 if e else 0) for b, f, d, e, _ in self.items) + gap * (len(items) - 1)

        def draw(s, v):
            x, y = at
            out = []
            for b, f, d, e, c in self.items:
                b.move_to([x + b.width / 2, y, 0]).set_opacity(v.a)
                x += b.width + 0.12
                shapes, x = self.glyphs.text(self.text(f, d), x, y - 0.0036 * size, c, v.a)
                out += shapes
                if e:
                    e.move_to([x + 0.05 + e.width / 2, y - 0.0036 * size + e.height / 2, 0]).set_opacity(v.a)
                    x += e.width + 0.05
                x += gap
            self.pool.draw(out)
        super().__init__(draw, [], z=z, extra=(*fixed, self.pool))

    @staticmethod
    def text(f, digits):
        return f"{f():.{digits}f}".replace(".", ",")


# ---------------------------------------------------------------- the friend's rule: a disc whose radius can change

class RuleDisc(Drawn):
    """Knobs: r (the radius), g (how much of the turn has rays), rays (their strength), rim (the circle lights up)."""
    UNIT = 0.86

    def __init__(self, r=2.0):
        self.glyphs, self.pool = Glyphs.of(34), Pool(8)
        self.r_is = tex("r=", 34)
        layers = [("shapes", "fill"), ("shapes", "rays"), ("shapes", "circle"), ("glows", "lit"), ("shapes", "back"), ("glows", "ray"), ("dots", "pt")]
        super().__init__(self.picture, layers, z=2.0, extra=(self.r_is, self.pool), r=r, g=0.0, rays=1.0, rim=0.0)

    def picture(self, s, v):
        u, a = self.UNIT * v.r, v.a
        s["fill"].put(arc(C, u, 0, TAU), fill=(INK, 0.10 * a))
        s["circle"].put(arc(C, u, 0, TAU), stroke=(INK, 3.0, a))
        s["lit"].put(arc(C, u, 0, TAU) if v.rim > 0.01 else NOTHING, INK, 5.0, v.rim * a, glow=1.5)
        k = int(np.floor(v.g * 72 + 1e-6))
        t = np.arange(1, k) * TAU / 72
        s["rays"].put(strokes([C] * len(t), polar(C, u * np.ones(len(t)), t)) if len(t) and v.rays > 0.01 else NOTHING, stroke=(INK, 1.6, 0.42 * v.rays * a))
        end = polar(C, u, v.g * TAU)
        s["ray"].put(strokes([C], [end]), INK, 4.6, a, glow=0.8)
        s["pt"].put(*end, 0.075, INK, a, glow=0.7)
        text = f"{v.r:.1f}".replace(".", ",")
        text = text[:-2] if text.endswith(",0") else text
        wide = self.r_is.width + 0.1 + self.glyphs.width(text)
        x, y = C[0] + u / 2 - wide / 2, C[1] - 0.36                       # under the segment, on a quiet ground
        s["back"].put(boxes(x - 0.10, x + wide + 0.06, y - 0.19, y + 0.19), fill=(BG, 0.82 * a))
        self.r_is.move_to([x + self.r_is.width / 2, y, 0]).set_opacity(a)
        self.pool.draw(self.glyphs.text(text, x + self.r_is.width + 0.1, y - 0.11, INK, a)[0])


# ---------------------------------------------------------------- why the square

def twice(col_x=-4.70, base=-2.35):
    """A column that gets a second one on top, and a sector enlarged twice about its tip. Knobs: col, two (the upper half), sec, big (1 to 2), old."""
    w, h, tip, r0 = 1.35, 1.90, np.array([-0.55, base]), 2.35
    a, b = np.radians(32), np.radians(72)

    def draw(s, v):
        s["col"].put(boxes(col_x, col_x + w, base, base + h), fill=(INK, 0.24 * v.col * v.a), stroke=(INK, 3.0, v.col * v.a))
        s["col2"].put(boxes(col_x, col_x + w, base + h, base + h + h * v.two) if v.two > 0.01 else NOTHING, fill=(INK, 0.12 * v.a), stroke=(INK, 3.0, v.a))
        s["big"].put(piece(tip, 0.0, r0 * v.big, a, b) if v.big > 1.001 else NOTHING, fill=(INK, 0.12 * v.sec * v.a), stroke=(INK, 3.2, v.sec * v.a))
        s["sec"].put(piece(tip, 0.0, r0, a, b), fill=(INK, 0.24 * v.sec * v.a), stroke=(INK, 3.2, v.sec * v.a))
        s["ang"].put(arc(tip, 0.70, a, b), stroke=(INK, 2.6, v.sec * v.a))
    out = Drawn(draw, [("shapes", k) for k in ("col", "col2", "big", "sec", "ang")], z=2.0, col=0.0, two=0.0, sec=0.0, big=1.0)
    out.places = dict(col=(col_x + w / 2, base - 0.55), sec=(tip[0] + 1.75, base - 0.55))
    return out


def share_of_disc(r=2.25, a=np.radians(20), b=np.radians(65)):
    """A sector in its whole disc, with its radius and its angle."""
    def draw(s, v):
        s["disc"].put(arc(C, r, 0, TAU), fill=(INK, 0.08 * v.a), stroke=(MUTED, 2.6, v.a))
        s["sec"].put(piece(C, 0.0, r, a, b), fill=(INK, 0.30 * v.a), stroke=(INK, 3.4, v.a))
        s["ang"].put(arc(C, 0.72, a, b), stroke=(INK, 2.8, v.a))
    out = Drawn(draw, [("shapes", k) for k in ("disc", "sec", "ang")], z=2.0)
    out.places = dict(r=tuple(polar(C, r * 0.62, a) + np.array([0.10, -0.24])), d=tuple(polar(C, 1.12, (a + b) / 2)))
    return out


# ---------------------------------------------------------------- the general curve
G, GU = (-3.60, -2.35), 5.0                               # its centre and unit


def rays_ab(names):
    """The rays alpha and beta, the axis of the angle 0. Knobs: th, ang (the angle and the distance of one point)."""
    ends = [polar(G, GU * float(general(t)) + 0.38, t) for t in (ALPHA, BETA)]
    names["alpha"].move_to([*ends[0], 0])
    names["beta"].move_to([*ends[1], 0])

    def draw(s, v):
        s["axis"].put(strokes([G], [[G[0] + 3.0, G[1]]]), stroke=(MUTED, 2.4, v.a))
        s["ab"].put(strokes([G, G], [polar(G, GU * float(general(t)), t) for t in (ALPHA, BETA)]), stroke=(INK, 2.4, 0.7 * v.a))
        s["ang"].put(arc(G, 0.62, 0, max(v.th, 0.02)), stroke=(INK, 3.0, v.ang * v.a))
        for k in ("alpha", "beta"):
            names[k].set_opacity(v.a)
        mid = polar(G, 0.98, 0.25)                                   # between the axis and the ray alpha
        names["theta"].move_to([*mid, 0]).set_opacity(v.ang * v.a)
        r = float(general(v.th))
        n = np.array([np.sin(v.th), -np.cos(v.th)])
        names["r"].move_to([*(polar(G, GU * r * 0.62, v.th) + 0.26 * n), 0]).set_opacity(v.ang * v.a)
    return Drawn(draw, [("shapes", k) for k in ("axis", "ab", "ang")], z=2.4, extra=tuple(names.values()), th=ALPHA, ang=0.0)


def general_fan(n, **kw):
    angles = np.linspace(ALPHA, BETA, n + 1)
    return Fan(angles, *bounds(general, angles), c=G, unit=GU, **kw)


def part_borders(n):
    """The rays between the parts of the general figure."""
    t = np.linspace(ALPHA, BETA, n + 1)[1:-1]

    def draw(s, v):
        s["b"].put(strokes([G] * len(t), [polar(G, GU * float(general(q)), q) for q in t]), stroke=(MUTED, 2.0, 0.8 * v.a))
    return Drawn(draw, [("shapes", "b")], z=0.7)


def middle_part(n=5):
    """The middle part: its smallest distance is at its ends, its largest inside. Knobs: lo, hi."""
    angles = np.linspace(ALPHA, BETA, n + 1)
    i = n // 2
    a, b = angles[i], angles[i + 1]
    lo, hi = (float(v[i]) for v in bounds(general, angles))

    def draw(s, v):
        s["low"].put(piece(G, 0.0, GU * lo, a, b) if v.lo > 0.01 else NOTHING, fill=(BLUE, 0.36 * v.lo * v.a), stroke=(BLUE, 3.4, v.lo * v.a))
        s["up"].put(piece(G, 0.0, GU * hi, a, b) if v.hi > 0.01 else NOTHING, stroke=(ORANGE, 3.4, v.hi * v.a))
        s["top"].put(*polar(G, GU * hi, np.pi / 2), 0.085, INK, v.hi * v.a, glow=0.7)
    return Drawn(draw, [("shapes", "low"), ("shapes", "up"), ("dots", "top")], z=1.8, lo=0.0, hi=0.0)


# ---------------------------------------------------------------- the lemniscate
CL, RL = (-3.55, 0.10), 2.55                              # its disc: a little further to the middle, there is no scale beside it


def allowed(spans=LEMNISCATE, color=INK):
    """Pale sheets over the angles for which the distance exists. Knobs: one, two; none (the empty parts, for one pulse)."""
    empty = ((np.pi / 4, 3 * np.pi / 4), (5 * np.pi / 4, 7 * np.pi / 4))

    def draw(s, v):
        for name, (a, b), o in (("one", spans[0], v.one), ("two", spans[1], v.two)):
            s[name].put(piece(CL, 0.0, RL, a, b) if o > 0.01 else NOTHING, fill=(color, 0.10 * o * v.a), stroke=(color, 2.0, 0.55 * o * v.a))
        s["none"].put(join(*[piece(CL, 0.0, RL, a, b) for a, b in empty]) if v.none > 0.01 else NOTHING, fill=(MUTED, 0.30 * v.none * v.a))
    return Drawn(draw, [("shapes", k) for k in ("one", "two", "none")], z=0.3, one=0.0, two=0.0, none=0.0)


def too_wide():
    """The wrong range from -pi/2 to pi/2, only its outline."""
    def draw(s, v):
        a, b = -np.pi / 2, np.pi / 2
        ends = polar(CL, RL * np.ones(2), np.array([a, b]))
        s["edge"].put(join(dashes(CL, ends[0], 0.18), dashes(CL, ends[1], 0.18), dashed_arc(CL, RL * 0.985, a, b, 0.18)), stroke=(INK, 3.4, v.a))
    return Drawn(draw, [("shapes", "edge")], z=2.2)


def angle_ticks(size=30):
    """Eight ticks round the circle, from -pi/4 to 3 pi/2."""
    names = (r"-\frac{\pi}{4}", "0", r"\frac{\pi}{4}", r"\frac{\pi}{2}", r"\frac{3\pi}{4}", r"\pi", r"\frac{5\pi}{4}", r"\frac{3\pi}{2}")
    t = (np.arange(8) - 1) * np.pi / 4
    mobs = [tex(n, size, MUTED).move_to([*polar(CL, RL + (0.30 if n in ("0", r"\pi") else 0.44), q), 0]) for n, q in zip(names, t)]

    def draw(s, v):
        s["t"].put(strokes(polar(CL, (RL - 0.09) * np.ones(8), t), polar(CL, (RL + 0.09) * np.ones(8), t)), stroke=(MUTED, 3.2, v.a))
        for m in mobs:
            m.set_opacity(v.a)
    return Drawn(draw, [("shapes", "t")], z=2.0, extra=mobs)


def cosine(x0=2.65, wide=3.95, y0=-1.25, high=0.82):
    """The graph of cos 2 theta from -pi/4 to 7 pi/4: two whole humps above the axis, two below it. Knobs: g (how much is drawn), plus, minus, beat."""
    X = lambda t: x0 + wide * (np.asarray(t, float) + np.pi / 4) / TAU
    marks = [tex(m, 38, c).move_to([float(X(k * np.pi / 2)), y0 + (0.36 if k % 2 == 0 else -0.36) * high, 0]) for k, m, c in ((0, "+", INK), (1, "-", MUTED), (2, "+", INK), (3, "-", MUTED))]
    names = [tex(n, 26, MUTED).move_to([float(X(q)), y, 0]) for n, q, y in ((r"-\frac{\pi}{4}", -np.pi / 4, y0 - 0.40), (r"\frac{7\pi}{4}", 7 * np.pi / 4, y0 + 0.42))]

    def hump(k):
        t = np.linspace(k * np.pi / 2 - np.pi / 4, k * np.pi / 2 + np.pi / 4, 40)
        return corners(np.vstack([np.column_stack([X(t), y0 + high * np.cos(2 * t)]), [X(t[0]), y0]]))

    def draw(s, v):
        s["axis"].put(strokes([[x0 - 0.15, y0]], [[x0 + wide + 0.15, y0]]), stroke=(MUTED, 2.4, v.a))
        s["plus"].put(join(hump(0), hump(2)), fill=(INK, 0.24 * v.plus * v.a))
        s["minus"].put(join(hump(1), hump(3)), fill=(MUTED, (0.30 + 0.35 * v.beat) * v.minus * v.a))
        t = np.linspace(-np.pi / 4, mix(-np.pi / 4, 7 * np.pi / 4, max(v.g, 0.01)), 200)
        s["graph"].put(corners(np.column_stack([X(t), y0 + high * np.cos(2 * t)])), INK, 3.8, v.a, glow=0.5)
        for k, m in enumerate(marks):
            m.set_opacity((v.plus if k % 2 == 0 else v.minus) * v.a)
        for m in names:
            m.set_opacity(v.a)
    return Drawn(draw, [("shapes", "axis"), ("shapes", "plus"), ("shapes", "minus"), ("glows", "graph")], z=2.0, extra=(*marks, *names), g=0.0, plus=0.0, minus=0.0, beat=0.0)


__all__ = [n for n in dir() if not n.startswith("__")]
