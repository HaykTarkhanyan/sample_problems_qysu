"""Drawing layer of the video about Euler's formula (scenes/ma_euler_narrated.py). No Armenian text here.

    sheet = Sheet(ox, oy, u, box)              the complex plane in a box: 0 stands at (ox, oy), u units of the picture for 1; u is kept as its
                                               logarithm, so a zoom of 2000 runs evenly; `sheet.tie` lets the scale follow the walk
    path = sheet.walk(phi=10, n=0)             the series of e^(i phi) as steps, BLUE horizontal, ORANGE vertical; the knob n = 3.4 is "three steps
                                               and 0,4 of the fourth"; turn = 0: all steps to the right (the series of e^phi); low = 1: the
                                               horizontal steps lie under the horizontal axis; side = 1: the vertical ones beside the vertical axis
    sheet.ring(), sheet.grid(), sheet.arc()    the unit circle (a dot while it is too small to be seen), a grid of decades, an angle
    glass(sheet, ...)                          a round glass round the limit for phi = 1: the partial sums jump over the circle
    scene.go(sheet.to(u=3.3), {path.k.n: 34})  one play from dictionaries {tracker: value}, as in the radius video

Shapes, formulas, numbers, timing and the stops are the general part of scenes/ma_radius_stage.py.
"""
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import TAU, MathTex, Text, ValueTracker, VGroup, logger  # noqa: E402

from ma_radius_stage import (  # noqa: E402
    BG, BLUE, INK, MUTED, NOTHING, ORANGE, Digits, Drawn, Field, RadiusBase, Shape, Ticks, arrow, corners, discs, mix, strokes, tex,
)

LOG_FACT = np.array([0.0, *np.cumsum(np.log(np.arange(1, 80)))])                  # log k!, k = 0..79


def ramp(x, a, b):
    """0 up to a, 1 from b on."""
    return float(np.clip((x - a) / (b - a), 0.0, 1.0))


def steps_of(phi, count, turn=1.0):
    """Lengths of the first `count` steps phi^k/k! and the points S_0 = 0, S_1, ..., S_count as complex numbers."""
    k = np.arange(count)
    size = np.exp(k * np.log(max(phi, 1e-9)) - LOG_FACT[:count])
    return size, np.concatenate([[0.0], np.cumsum(size * np.exp(0.25j * TAU * turn * k))])


def along(phi, n, turn=1.0, count=60):
    """The point after n steps (n need not be whole) and the length of the way."""
    size, s = steps_of(phi, count, turn)
    i = min(int(n), count - 1)
    return s[i] + (s[i + 1] - s[i]) * (n - i), float(size[:i].sum() + size[i] * (n - i))


def soft_scale(size, top, count=44, width=1.0):
    """A smooth function u(n) for the scale of a walk: size(n) is what has to fit, `top` how much room it has. The logarithm of the size is averaged
    over `width` steps, so the zoom has no corner at a whole number of steps."""
    g = np.arange(-2.0, count + 2.0, 0.02)
    y = np.log([size(float(np.clip(q, 0, count))) for q in g])
    w = max(1, int(width / 0.02))
    y = np.convolve(np.pad(y, w, mode="edge"), np.ones(w) / w, mode="same")[w:-w]
    return lambda n: float(top / np.exp(np.interp(n, g, y)))


def clip(a, b, box):
    """The part of the segment from a to b inside the box (left, right, low, high), or None."""
    l, r, lo, hi = box
    d, t0, t1 = b - a, 0.0, 1.0
    for p, q in ((-d[0], a[0] - l), (d[0], r - a[0]), (-d[1], a[1] - lo), (d[1], hi - a[1])):
        if abs(p) < 1e-12:
            if q < 0:
                return None
            continue
        t = q / p
        if p < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
        if t0 >= t1:
            return None
    return a + t0 * d, a + t1 * d


def bow(x, y, r, a0, a1, lift=0.0):
    """The arc round (x, y) from the angle a0 to a1; the radius grows by `lift` per radian."""
    if abs(a1 - a0) < 1e-3 or r < 1e-3:
        return NOTHING
    a = np.linspace(a0, a1, max(4, int(abs(a1 - a0) / TAU * 96)))
    q = r + lift * np.abs(a - a0)
    return corners(np.column_stack([x + q * np.cos(a), y + q * np.sin(a)]))


class Decades(Ticks):
    """The numbers 1, 10, 100, ... on the axes (i, 10i, ... on the vertical one). They follow the scale; what comes too close to 0 or to the edge fades."""

    def __init__(self, sheet, ks=range(4), vertical=True):
        VGroup.__init__(self)
        self.field, self.op, self.key = sheet, ValueTracker(0.0), None
        self.op.owner = self
        self.marks = Shape()
        self.add(self.marks)
        self.items = []
        for k in ks:
            s = f"{10 ** k:,}".replace(",", r"\,")
            for axis, t in enumerate((s, "i" if k == 0 else s + "i")[:1 + vertical]):
                m = tex(t, 30, MUTED)
                self.items.append((axis, 10.0 ** k, m))
                self.add(m)
        self.add_updater(Decades.follow)
        self.follow()

    def follow(self):
        a, view = self.op.get_value(), self.field.now()
        if (a, view) == self.key:
            return
        self.key = (a, view)
        l, r, b, t = view[:4]
        ox, oy, u = self.field.where()
        p, q = [], []
        for axis, v, m in self.items:
            d = u * v
            o = ramp(d, 0.6, 0.95) * ramp((r - ox if axis == 0 else t - oy) - d, 0.12, 0.35)
            m.set_fill(opacity=a * o)
            if o < 0.02:                                          # parked inside, so that nothing invisible lies off the frame
                m.move_to([0.5 * (l + r), 0.5 * (b + t), 0])
                continue
            if axis == 0:
                m.move_to([ox + d + 0.20, oy - 0.30, 0])
                p.append([ox + d, oy - 0.07])
                q.append([ox + d, oy + 0.07])
            else:
                m.move_to([ox - 0.16 - m.width / 2, oy + d + 0.24, 0])
                p.append([ox - 0.07, oy + d])
                q.append([ox + 0.07, oy + d])
        self.marks.put(strokes(p, q) if p else NOTHING, stroke=(MUTED, 2.4, 0.9 * a))


class Sheet(Field):
    """The complex plane in a box of the picture. dot, seg and spot are those of the plot."""

    def __init__(self, ox, oy, u, box):
        self.t = SimpleNamespace(**{n: ValueTracker(v) for n, v in dict(ox=ox, oy=oy, lu=np.log(u), l=box[0], r=box[1], b=box[2], t=box[3]).items()})
        self.tie = None

    def targets(self, u=None, box=None, **values):
        if u is not None:
            values["lu"] = float(np.log(u))
        if box is not None:
            values.update(zip("lrbt", box))
        return values

    def to(self, **values):
        return {getattr(self.t, n): v for n, v in self.targets(**values).items()}

    def jump(self, **values):
        for n, v in self.targets(**values).items():
            getattr(self.t, n).set_value(v)

    def unit(self):
        return self.tie() if self.tie else float(np.exp(self.t.lu.get_value()))

    def free(self):
        """The scale stops following the walk and stays where it is."""
        u = self.unit()
        self.tie = None
        self.jump(u=u)

    def where(self):
        return self.t.ox.get_value(), self.t.oy.get_value(), self.unit()

    def now(self):
        l, r, b, t = (getattr(self.t, n).get_value() for n in "lrbt")
        ox, oy, u = self.where()
        return l, r, b, t, (l - ox) / u, (r - ox) / u, (b - oy) / u, (t - oy) / u

    def X(self, x):
        return self.t.ox.get_value() + self.unit() * np.asarray(x, float)

    def Y(self, y):
        return self.t.oy.get_value() + self.unit() * np.asarray(y, float)

    def turned(self, r, a, dx=0.0, dy=0.0):
        """The place of r e^(ia), for Shown(place=...); r and a may be functions."""
        def place():
            q, w = (f() if callable(f) else f for f in (r, a))
            return tuple(self.at(q * np.cos(w), q * np.sin(w)) + np.array([dx, dy]))
        return place

    # ---------- what stands still or follows the scale

    def grid(self):
        def draw(s, v):
            l, r, b, t = self.now()[:4]
            ox, oy, u = self.where()

            def net(step, o):
                xs = ox + step * np.arange(np.ceil((l - ox) / step), np.floor((r - ox) / step) + 1)
                ys = oy + step * np.arange(np.ceil((b - oy) / step), np.floor((t - oy) / step) + 1)
                return np.vstack([strokes([[q, b] for q in xs], [[q, t] for q in xs]), strokes([[l, q] for q in ys], [[r, q] for q in ys])]), (MUTED, 1.6, o * v.a)
            first = int(np.floor(np.log10(0.32 / u))) + 1                      # the finest decade whose lines are far enough apart
            for k in range(first, first + 3):
                pts, look = net(u * 10.0 ** k, 0.30 * ramp(u * 10.0 ** k, 0.32, 1.3))
                s[f"g{k % 3}"].put(pts, stroke=look)
            if v.half > 0.01:
                pts, look = net(0.5 * u, 0.20 * v.half)
                s["half"].put(pts, stroke=look)
            else:
                s["half"].clear()
        return Drawn(draw, shapes=("g0", "g1", "g2", "half"), watch=self.now, half=0.0)

    def ring(self):
        """The unit circle. While it is too small to be seen, a small dot stands for it."""
        def draw(s, v):
            ox, oy, u = self.where()
            s["ring"].put(discs(ox, oy, u) if u > 0.03 else NOTHING, INK, 2.8, v.a * v.o * ramp(u, 0.03, 0.12), glow=0.25 + v.lit)
            s["far"].put(discs(ox, oy, 0.05) if u < 0.1 else NOTHING, fill=(INK, v.a * ramp(-u, -0.1, -0.04)))
        return Drawn(draw, shapes=("far",), glows=("ring",), watch=self.now, lit=0.0, o=0.85)

    def arc(self, color=INK, width=4.2, glow=0.5, **knobs):
        """An arc round 0 from a0 to a1 (radians): rad in units of the plane, or scr in units of the picture; lift makes it a spiral."""
        def draw(s, v):
            ox, oy, u = self.where()
            r = v.scr if v.scr > 0 else u * v.rad
            s["line"].put(bow(ox, oy, r, v.a0, v.a1, v.lift), color, width, v.a, glow=glow + v.lit)
        return Drawn(draw, glows=("line",), watch=self.now, **{**dict(a0=0.0, a1=0.0, rad=1.0, scr=0.0, lift=0.0, lit=0.0), **knobs})

    def vector(self, color=None, width=6.0, **knobs):
        """The arrow from 0 to rad e^(i th), th in quarter turns. Without a colour: BLUE while it lies, ORANGE while it stands."""
        def draw(s, v):
            ox, oy, u = self.where()
            a = 0.25 * TAU * v.th
            tip = [ox + u * v.rad * np.cos(a), oy + u * v.rad * np.sin(a)]
            c = color
            if c is None:
                q = np.sin(a) ** 2
                c = tuple(int(round(mix(int(BLUE[i:i + 2], 16), int(ORANGE[i:i + 2], 16), q))) for i in (1, 3, 5))
                c = "#%02x%02x%02x" % c
            s["line"].put(arrow([ox, oy], tip, 0.24), c, width, v.a, glow=0.5)
        return Drawn(draw, glows=("line",), watch=self.now, **{**dict(rad=1.0, th=0.0), **knobs})

    # ---------- the walk

    def walk(self, count=44, width=5.0, **knobs):
        """See the head of the file. More knobs: faint, keep: older steps fade to `faint` after the `keep` newest ones; blue, orange: light on the
        horizontal and on the vertical steps; spots: the partial sums; tip: the point where we stand (an ordinary dot, no glow)."""
        names = [f"s{k}" for k in range(count)]
        gap = 0.21

        def draw(s, v):
            l, r, b, t = self.now()[:4]
            ox, oy, u = self.where()
            _, z = steps_of(v.phi, count, v.turn)
            at = np.column_stack([ox + u * z.real, oy + u * z.imag])
            whole = int(v.n + 1e-9)
            light = {0: [], 1: []}
            here, dots = at[min(whole, count)], []
            for k, name in enumerate(names):
                if k >= v.n - 1e-9:
                    s[name].clear()
                    continue
                p, q = at[k].copy(), at[k + 1].copy()
                if k == whole:
                    q = p + (q - p) * (v.n - whole)
                    here = q
                row = k // 2
                if k % 2 == 0 and v.low > 0:
                    p[1], q[1] = (mix(w, oy - 0.20 - gap * row, v.low) for w in (p[1], q[1]))
                elif k % 2 == 1 and v.side > 0:
                    p[0], q[0] = (mix(w, ox - 0.20 - gap * row, v.side) for w in (p[0], q[0]))
                n = float(np.hypot(*(q - p)))
                seen = clip(p, q, (l, r, b, t)) if n > 0.012 else None
                if seen is None:
                    s[name].clear()
                    continue
                side = int(k % 2 == 1 and v.turn > 0.5)
                o = mix(v.faint, 1.0, 1 - ramp(max(0.0, v.n - k - 1), v.keep, v.keep + 2.5))
                inside = l <= q[0] <= r and b <= q[1] <= t
                pts = arrow(*seen, head=min(0.20, 0.42 * n)) if inside and n > 0.16 else strokes([seen[0]], [seen[1]])
                s[name].put(pts, stroke=((BLUE, ORANGE)[side], width, o * v.a))
                light[side].append(pts)
                if inside and k + 1 <= v.n + 1e-9 and max(v.low, v.side) < 0.01 and n > 0.05:
                    dots.append(q)
            for side, name, lit in ((0, "blue", v.blue), (1, "orange", v.orange)):
                s[name].put(np.vstack(light[side]) if light[side] and lit > 0.01 else NOTHING, (BLUE, ORANGE)[side], width, lit * v.a, glow=1.0)
            s["dots"].put(discs([q[0] for q in dots], [q[1] for q in dots], 0.055) if dots else NOTHING, fill=(INK, v.spots * v.a))
            seen = l <= here[0] <= r and b <= here[1] <= t
            s["tip"].put(discs(*here, 0.085) if seen else NOTHING, fill=(INK, v.tip * v.a), stroke=(BG, 1.5, v.tip * v.a))
        return Drawn(draw, shapes=(*names, "dots", "tip"), glows=("blue", "orange"), watch=self.now,
                     **{**dict(phi=1.0, n=0.0, turn=1.0, low=0.0, side=0.0, faint=1.0, keep=99.0, blue=0.0, orange=0.0, spots=1.0, tip=1.0), **knobs})

    def end(self, phi, r=0.095, **knobs):
        """The end of the path, the limit of the partial sums: the only thing in the video with this glow. phi: a function."""
        d = self.dot(lambda v: (np.cos(phi()), np.sin(phi())), INK, r, glow=1.0, **knobs)
        d.watch = lambda w=d.watch: (*w(), phi())
        return d


def glass(sheet, at, r=1.6, count=14):
    """A round glass over the limit for phi = 1: steps, partial sums (ordinary dots), the circle, and the limit with its glow (knob `limit`).
    u opens it, lz is the logarithm of its enlargement, n the number of steps."""
    at = np.asarray(at, float)
    size, z = steps_of(1.0, count)
    centre = np.array([np.cos(1.0), np.sin(1.0)])
    pts = np.column_stack([z.real, z.imag])

    def draw(s, v):
        spot = sheet.at(*centre)
        c, q, k = mix(spot, at, v.u), r * v.u, np.exp(v.lz)
        s["spot"].put(discs(*spot, 0.16), stroke=(INK, 2.4, v.a))
        way = (at - spot) / np.linalg.norm(at - spot)
        s["ray"].put(strokes([spot + 0.16 * way], [c - q * way]) if v.u > 0.3 else NOTHING, stroke=(INK, 1.8, 0.7 * v.a))
        s["face"].put(discs(*c, q), fill=(BG, v.a), stroke=(INK, 3.0, v.a))
        for name in ("arc", "blue", "orange", "dots", "limit"):
            s[name].clear()
        if q < 0.2:
            return
        a = 1.0 + np.linspace(-1, 1, 160) * min(1.2, 1.6 * q / k)
        w = (np.column_stack([np.cos(a), np.sin(a)]) - centre) * k
        w = w[np.hypot(*w.T) < q - 0.03]
        s["arc"].put(corners(c + w), INK, 2.8, 0.85 * v.a, glow=0.25)
        rows, dots = {0: [], 1: []}, []
        for j in range(count):
            if j >= v.n - 1e-9:
                break
            p, e = (pts[j] - centre) * k, (pts[j + 1] - centre) * k
            e = p + (e - p) * min(1.0, v.n - j)
            m = clip_round(p, e, q - 0.03)
            if m is not None and np.hypot(*(e - p)) > 0.01:
                inside = np.hypot(*e) < q - 0.05
                rows[j % 2].append(arrow(c + m[0], c + m[1], 0.17) if inside else strokes([c + m[0]], [c + m[1]]))
            if j + 1 <= v.n + 1e-9 and np.hypot(*e) < q - 0.1:
                dots.append(c + e)
        for side, name, color in ((0, "blue", BLUE), (1, "orange", ORANGE)):
            s[name].put(np.vstack(rows[side]) if rows[side] else NOTHING, stroke=(color, 4.6, v.a))
        s["dots"].put(discs([d[0] for d in dots], [d[1] for d in dots], 0.07) if dots else NOTHING, fill=(INK, v.a))
        s["limit"].put(*c, 0.095, INK, v.a * v.limit, glow=1.0)
    return Drawn(draw, shapes=("spot", "ray", "face", "blue", "orange", "dots"), glows=("arc",), dots=("limit",), watch=sheet.now,
                 u=0.0, lz=np.log(20.0), n=4.0, limit=0.0)


def powers(sheet, m):
    """The way of (1 + i)^t from t = 1 to the tracker m, MUTED, with an ordinary dot at every whole power."""
    at = lambda t: sheet.at(2.0 ** (t / 2) * np.cos(t * TAU / 8), 2.0 ** (t / 2) * np.sin(t * TAU / 8))

    def draw(s, v):
        q = m.get_value()
        s["way"].put(corners(at(np.linspace(1, q, max(3, int(14 * q))))) if q > 1.01 else NOTHING, stroke=(MUTED, 3.2, v.a))
        p = at(np.arange(1, int(q + 1e-6) + 1))
        s["dots"].put(discs(p[:, 0], p[:, 1], 0.065), fill=(INK, v.a))
    return Drawn(draw, shapes=("way", "dots"), watch=lambda: (*sheet.now(), m.get_value()))


def clip_round(a, b, r):
    """The part of the segment from a to b inside the circle of radius r round 0, or None."""
    d = b - a
    A, B, C = float(d @ d), float(a @ d), float(a @ a) - r * r
    if A < 1e-12:
        return None
    w = B * B - A * C
    if w <= 0:
        return None
    t0, t1 = max(0.0, (-B - np.sqrt(w)) / A), min(1.0, (-B + np.sqrt(w)) / A)
    return (a + t0 * d, a + t1 * d) if t1 > t0 else None


def number(get, x, y, digits=2, size=44, color=INK):
    """A live number like 22 026,47: its left edge at x, its middle at y, a gap between the thousands. The digits come from LaTeX once."""
    base = y - 0.115 * size / 36

    def draw(s, v):
        whole = f"{round(float(get()), digits) + 0.0:,.{digits}f}".replace(",", " ").replace(".", ",")
        pts, at = [], x
        for i, piece in enumerate(whole.split(" ")):
            p, at = Digits.text(piece, at + 0.0032 * size * (i > 0), base, size)
            pts.append(p)
        s["num"].put(np.vstack(pts), fill=(color, v.a))
    return Drawn(draw, shapes=("num",), watch=lambda: (get(),))


class EulerBase(RadiusBase):
    """As the base of the radius video; `due` takes the first match of a phrase, so it refuses one that starts inside a longer word."""

    def new(self, *mobs, place=None):
        """Reports words below size 22 and formulas below size 28 (a formula or a line that `fit` had to shrink)."""
        for m in (q for mob in mobs for q in mob.get_family() if isinstance(q, (Text, MathTex))):
            least = 28 if isinstance(m, MathTex) else 22
            if m.font_size < least - 0.5:
                logger.warning(f"SMALL: {m.font_size:.1f} in {getattr(self, '_key', None)}: {getattr(m, 'original_text', None) or m.tex_string!r}")
        return super().new(*mobs, place=place)

    def due(self, phrase, lead=0.3):
        text = self._beats[self._key]["text"]
        i = text.find(phrase)
        if i > 0 and text[i - 1].isalpha():
            raise ValueError(f"phrase {phrase!r} is found inside a longer word in beat {self._key!r}")
        return super().due(phrase, lead)
