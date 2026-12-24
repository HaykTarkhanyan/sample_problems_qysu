"""The wall that the graph does not show: radius of convergence, for students who work along (script: math_analysis/active_videos/radius/PLAN.md,
version 2; narration/ma_radius.hy.json, 22 beats, five stops).

The sine's polynomials reach ever farther; those of 1/(1 + x^2) at 1/2 and at 2 (stop); they never get past 1; a friend's three sentences
(stop); the exact remainder; the axis opens into the plane; the terms at i (stop); the disc grows until it touches i and -i, its shadow is
(-1, 1); 1/(1 - x) fails on its calm side too; how far is 1 from i (stop); why not smaller, why not larger; the centre slides, the disc
breathes; 1/((x - 1)^2 + 4) (stop); takeaway; a question for the comments.

Steps (from animations/; the heavy ones run on the cloud bench, not on the laptop):
    python tools/non_essential/check_anchors.py scenes/ma_radius_narrated.py narration/ma_radius.hy.json
    python tools/non_essential/draft_narration.py narration/ma_radius.hy.json
    NARRATION_DRAFT=1 python tools/non_essential/layout_check.py scenes/ma_radius_narrated.py MaRadiusNarrated
    NARRATION_DRAFT=1 MA_FROM=disc MA_TO=disc python tools/render_check.py scenes/ma_radius_narrated.py MaRadiusNarrated
MA_FROM / MA_TO show only those beats (without sound); the beats before them run with skipped animations, so every beat finds the picture
it needs. About 8:45 of video. The drawing layer is ma_radius_stage.py.
"""
import math
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_radius_stage import (  # noqa: E402
    BG, BLUE, INK, MUTED, ORANGE, RED, RIGHT, TAU, Field, Plane, RadiusBase, Row, VGroup, around, arrow, bars, bracket, check_at, corners, cross_at,
    Shown, ease_in_out_sine, fit, flag_sign, flags, frame, glass, label, left_at, linear, lines, live, off, on, parts, path_mob, plate, strokes, tex, win, words,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": "Պատը, որը գրաֆիկի վրա չի երևում",
    "order_n": "$P_n$-ը $n$-րդ կարգի Թեյլորի բազմանդամն է",
    "soon": "Ինչո՞ւ։ Քիչ հետո", "error": "սխալանքը",
    # the stops
    "choose": "Դադար տվեք և ընտրեք", "find": "Դադար տվեք և գտեք", "compute": "Դադար տվեք և հաշվեք", "solve": "Դադար տվեք և լուծեք",
    "two_q": ("Ի՞նչ կլինի սխալանքի հետ,", "երբ աստիճանը մեծանա"),
    "two_options": ("կձգտի զրոյի", "գրեթե չի փոխվի", "կաճի"),
    # the friend's three sentences
    "said_1": ("Եթե ֆունկցիան ամենուրեք ողորկ է,", "$P_n(x)\\to f(x)$ ամենուրեք"),
    "said_2": "$P_n(2)$-ը չի ձգտում $f(2)$-ին",
    "said_3": ("Ուրեմն ինչ-որ կետում", "$f$-ը ողորկ չէ"),
    "smooth": "Ողորկ՝ ունի բոլոր կարգի ածանցյալները",
    "slip_q": ("Ո՞ր նախադասությունից", "է սկսվում սխալը"),
    "exist": "$P_n$-երը գոյություն ունեն",
    # the remainder
    "remainder": "մնացորդային անդամ", "is_taylor": "ուրեմն $P_{2n}$-ը Թեյլորի բազմանդամն է",
    # the plane
    "plane": "կոմպլեքս հարթություն", "singular": ("Եզակի կետեր՝", "հայտարարը զրո է"), "zero_at": "հայտարարը զրո է, երբ",
    "next": "հաջորդը", "sums": "գումարները՝", "sizes": "անդամների մոդուլները",
    "series": "աստիճանային շարք", "radius": ("զուգամիտության", "շառավիղ"),
    "converges": "զուգամիտում է բացարձակ", "diverges": "տարամիտում է", "theorem": "թեորեմ 5.1",
    "ends": ("$-1$-ում զուգամիտում է,", "$1$-ում տարամիտում է"),
    "it_converges": "շարքը զուգամիտում է",
    "if_farther": ("Եթե զուգամիտեր", "ավելի հեռու կետում"), "bounded": ("$i$ կետի մոտ գումարը", "սահմանափակ է"),
    "centre": "կենտրոնը", "degree": "աստիճանը",
    # the final task
    "last": "Վերջին խնդիրը", "inside_q": "ներսո՞ւմ, թե՞ դրսում",
    # takeaway and closing
    "take_1": "Ողորկությունը տալիս է միայն $P_n$-երը", "take_2": "Շարքը զուգամիտում է շրջանում", "take_ends": "ծայրերում ամեն ինչ հնարավոր է",
    "take_3": "Անկրճատելի կոտորակ՝", "irreducible": "անկրճատելի", "take_far": "$R$-ը հեռավորությունն է մինչև մոտակա եզակի կետը", "take_const": ("Եթե $q$-ն հաստատուն է,", "$R=\\infty$"),
    "home": "Մի հարց տանը մտածելու համար", "comments": "Պատասխանը գրեք մեկնաբանություններում",
}

BEATS = ["hook", "polys", "two_ask", "two_answer", "jump", "slip_ask", "slip_answer", "rest", "plane", "i_ask", "size", "disc", "left", "centre_ask",
         "centre_answer", "why", "larger", "breathe", "task_ask", "task_answer", "takeaway", "closing"]
THINK = {"two_ask": 6, "slip_ask": 8, "i_ask": 7, "centre_ask": 6, "task_ask": 8}               # seconds, PLAN.md

# ---------------------------------------------------------------- functions (numbers: math_analysis/active_videos/radius/check_numbers.py)


def bell(x):
    return 1 / (1 + np.asarray(x, float) ** 2)


def bell_poly(degree):
    """1 - x^2 + x^4 - ... up to x^degree."""
    return lambda x: sum((-1) ** (k // 2) * np.asarray(x, float) ** k for k in range(0, degree + 1, 2))


def sine_poly(n):
    return lambda x: sum((-1) ** (k // 2) * x**k / math.factorial(k) for k in range(1, n + 1, 2))


def bell_at(c, degree):
    """The Taylor polynomial of 1/(1 + x^2) with centre c: a_k = (-1)^k Im 1/(c - i)^(k + 1), summed as a geometric progression."""
    w = 1 / (c - 1j)
    return lambda x: np.imag(w * (1 - (-w * (np.asarray(x, float) - c)) ** (degree + 1)) / (1 + w * (np.asarray(x, float) - c)))


def flag_place(degree):
    """The x > 0 where the error x^(degree + 2)/(1 + x^2) is 0,1."""
    lo, hi = 0.0, 1.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m ** (degree + 2) / (1 + m * m) < 0.1 else (lo, m)
    return lo


FIRST = [bell_poly(d) for d in (0, 2, 4, 6)]
RUN = (2, 6, 14, 30)
FAR = [bell_poly(d) for d in RUN]
FLAGS = [flag_place(d) for d in RUN]
SINE = [sine_poly(n) for n in (1, 5, 13)]
AT_TWO = [float(p(2)) for p in FIRST]
assert [round(v, 2) for v in FLAGS] == [0.61, 0.80, 0.90, 0.95] and AT_TWO == [1, -3, 13, -51]
assert [round(float(bell_at(1, d)(2)), 4) for d in (6, 14, 22)] == [0.1875, 0.1992, 0.2]
R2, R5 = math.sqrt(2), math.sqrt(5)

# ---------------------------------------------------------------- the windows of the plot: left, right, low, high, xa, xb, ya, yb
LEFT_BOX = (-6.5, 1.4, -2.9, 2.05)
SINES = (-6.6, 6.6, -2.95, 1.75, -7, 7, -2.1, 2.1)
CALM = (-6.6, 6.6, -2.6, 1.45, -3.2, 3.2, -0.35, 1.45)
MAIN = (*LEFT_BOX, -2.6, 2.6, -0.75, 1.55)
TALL = (*LEFT_BOX, -2.6, 2.6, -58, 22)
WIDE = (-6.6, 6.6, -3.1, 2.75, -2.6, 2.6, -0.95, 1.75)
BESIDE = (2.2, 6.6, -1.55, 1.75, -2.6, 2.6, -1.1, 1.4)
END = (-0.6, 6.5, -2.70, 0.30, -9, 9, -0.8, 9.6)
# the complex plane above the graph: 0 at (ox, oy), u units for 1
STACK = dict(ox=-2.90, oy=1.55, u=1.20, xa=-3.10, xb=3.55, h=1.70)
TASK = dict(ox=-3.35, oy=1.30, u=0.82, xa=-3.80, xb=5.50, h=2.50)
SMALL = dict(ox=5.15, oy=0.15, u=1.05, xa=-1.60, xb=1.60, h=1.60)
LOW, TASK_LOW = -2.75, -2.85                                                  # the height of the axis of the graph below
UP, TASK_UP = (1.35, -0.50, 1.50), (5.6, -0.06, 0.34)                         # its vertical unit and range

COL = 2.30                                                                    # left edge of the right column
CARD = (2.05, -2.80, 2.60)                                                    # the bracket beside every task: x, low, high
ROW = dict(x=-6.5, y=2.80, size=38)


def col(mob, y, dx=0.0, width=4.45):
    """Into the right column, its left edge on the edge of the column, never wider than the column."""
    return left_at(fit(mob, width - dx), COL + dx, y)


class MaRadiusNarrated(RadiusBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_radius"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        self.partial = (first, last) != (BEATS[0], BEATS[-1])
        self.build()
        for k, name in enumerate(BEATS[:j + 1]):
            if self.partial and k in (0, i):
                self.next_section(name, skip_animations=k < i)
            getattr(self, f"b_{name}")()

    def build(self):
        """Plot and plane and everything that lives in them; invisible in the scene until it is needed."""
        f = self.field = Field(SINES)
        g = self.plane = Plane(**STACK)
        self.axes_, self.x_name = f.axes(), f.name_x()
        one = (1, "1", -0.04, 0.24)                                           # the graph passes through (0, 1): its number stands above it
        o = (0, "0", 0.18, 0.0)
        self.ticks = {
            "calm": f.ticks((o,), (one,)),
            "main": f.ticks((-2, -1, o, (0.5, r"\tfrac12", 0.0, -0.06), 1, 2), (one,)),
            "beside": f.ticks(((-2, "-2"), o, (2, "2", 0.0, 0.0)), (one,)),
            "tall": f.ticks((-2, -1, (0, "0", 0.18, 0.02), 1, (2, "2", 0.24, 0.0)), ((-50, "-50"), (-25, "-25"), (13, "13"))),
            "wide": f.ticks((-2, (-1, "-1", 0.27, 0.0), o, (1, "1", -0.19, 0.0), 2), (one,)),
            "low": f.ticks((-3, -2, (-1, "-1", 0.27, 0.0), o, (1, "1", -0.19, 0.0), 2, 3), (one,)),
            "task": f.ticks((-3, -2, -1, o, 1, 2, 3, 4, 5), ((0.25, r"\tfrac14", -0.02, 0.16),)),
            "end": f.ticks(((0, "0", 0.18, 0.0),), ((1, "1", 0.46, 0.20),)),
            "plane": g.ticks(((-1, "-1", -0.30, 0.02), (1, "1", 0.20, 0.02), (2, "2", 0.0, 0.02))),
        }
        # the functions, BLUE and thick; a polynomial lies on them as a thinner ORANGE line, so that both are seen
        self.wave = f.curve(lambda x, v: np.sin(x), BLUE, 7.0)
        self.sines = f.running(SINE, width=4.0)
        self.sine_ghosts = [f.ghost(p) for p in SINE[:-1]]
        self.bell = f.curve(lambda x, v: bell(x), BLUE, 7.0)
        self.first = f.curve(lambda x, v: self.between(FIRST, v.d)(x), ORANGE, 4.0, 0.5, d=0.0)          # at x = 2 its dot must lie on it: values are mixed
        self.run = f.running(FAR, width=4.0)
        self.ghosts = [f.ghost(p) for p in FAR]
        self.other = [f.curve(lambda x, v: 1 / (1 - x), BLUE, 6.0, hi=0.9999)]      # its right branch lies below the picture
        self.moved = f.curve(lambda x, v: bell_at(self.plane.get("c"), 14)(x), ORANGE, 4.0, 0.5)
        self.moved.watch = lambda: (*f.now(), g.get("c"))
        self.sum = f.part(bell, lambda: (g.get("c") - g.radius(), g.get("c") + g.radius()))
        self.hill = f.curve(lambda x, v: 1 / ((x - 1) ** 2 + 4), BLUE, 6.0)
        self.last = f.curve(lambda x, v: np.where(np.abs(x) < 1e-6, 1.0, x / np.where(np.abs(x) < 1e-6, 1.0, np.expm1(x))), BLUE, 6.0)
        self.walls = [f.seg(lambda v, q=q: ((q, f.now()[6]), (q, f.now()[7])), RED, 3.0, dashed=True) for q in (-1, 1)]
        # the plane
        self.grid, self.line, self.disc, self.shadow = g.grid(), g.line(), g.disc(), g.shadow(f)
        self.outer = g.outer(R2)
        self.sing = [g.dot(lambda v, q=q: (0, q), RED, 0.10) for q in (1, -1)]
        self.sing_names = [self.new(tex(s, 36, RED), place=g.spot(0, q, dx, 0.25 * q)) for s, q, dx in (("i", 1, -0.22), ("-i", -1, -0.26))]
        self.legs = [g.seg(lambda v, ends=ends: ends, INK, 4.0, 0.3) for ends in (((1, 0), (0, 0)), ((0, 0), (0, 1)))]
        self.hyp = g.seg(lambda v: ((1, 0), (0, 1)), INK, 4.5, 0.4)
        self.centre = g.dot(lambda v: (g.get("c"), 0), INK, 0.085, watch=(g.t.c,))
        self.x0 = Shown(tex("x_0", 34), place=lambda: (float(g.X(g.get("c"))) - 0.27, g.get("oy") - 0.30))
        self.two = g.witness(2)
        self.z = g.point(INK, 0.075)
        self.z_ray, self.z_name = g.ray(self.z), g.name_of(self.z, "z")
        self.bars, self.bar_x = bars(lambda: self.z.k.rad.get_value(), (2.65, 6.75, -2.70), one=1.20, cap=1.66)
        self.names = self.new(tex(r"\mathbb{C}", 40, MUTED), place=lambda: (g.now()[0] + 0.22, g.now()[3] - 0.20))
        self.layers(self.axes_, self.x_name, *self.ticks.values(), *self.ghosts, *self.sine_ghosts, *self.walls, self.wave, self.bell, *self.other, self.hill, self.last,
                    self.sines, self.first, self.run, self.moved, self.sum, self.grid, self.disc, self.outer, self.line, self.shadow, *self.legs, self.hyp, self.z_ray,
                    *self.sing, self.centre, self.two, self.z)
        self.row = Row((0, 2, 4, 6), "(x)=", ("1", "-x^2", "+x^4", "-x^6"), **ROW)

    @staticmethod
    def between(polys, d):
        i = int(min(max(d, 0.0), len(polys) - 1))
        s = d - i if i + 1 < len(polys) else 0.0
        return polys[i] if s < 1e-9 else lambda x: (1 - s) * polys[i](x) + s * polys[i + 1](x)

    @property
    def plot(self):
        return self.axes_, self.x_name

    @property
    def plane_parts(self):
        return self.grid, self.line, self.names, *self.sing, *self.sing_names

    def draw_in(self, curve, a=1.0):
        """Targets that draw a curve from its start."""
        curve.k.u.set_value(0.0)
        return {curve.op: win(a, 0.0, 0.08), curve.k.u: 1.0}

    def same_scale(self):
        """The graph stands exactly under the plane."""
        for q in (-1.0, 0.0, 2.0):
            assert abs(float(self.field.X(q)) - float(self.plane.X(q))) < 1e-6, f"{self._key}: the two pictures are shifted at x = {q}"

    # ================================================================ the question

    def b_hook(self):
        title = self.new(label(W["title"], 38).move_to([0, 3.35, 0]))
        what = self.new(words(W["order_n"], 25, MUTED).move_to([-3.55, 2.45, 0]), tex(r"P_n^{(k)}(0)=f^{(k)}(0),\ \ 0\le k\le n", 34, MUTED).move_to([3.65, 2.45, 0]))
        for m in (title, *self.plot, self.wave, self.sines):                  # something is there from the first frame
            m.op.set_value(1.0)
            m.follow()
            if m not in self.mobjects:
                self.add(m)
        self.beat("hook")
        self.until_phrase("Սա սինուսն է")
        self.go(on(what), t=0.7)
        self.until_phrase("Աստիճանը մեծացնելիս")
        half = 0.5 * (self.due("ավելի հանգիստ գրաֆիկ") - self.renderer.time) - 0.5
        for i in (1, 2):
            self.go(on(self.sine_ghosts[i - 1], a=0.5), {self.sines.k.d: float(i)}, t=half - 0.6, rate=ease_in_out_sine)
            self.wait(0.5)
        self.until_phrase("ավելի հանգիստ գրաֆիկ")
        self.go(off(self.wave, self.sines, *self.sine_ghosts, what, *self.plot), t=0.5)
        self.field.jump(CALM)
        self.go(on(*self.plot, self.ticks["calm"]), self.draw_in(self.bell), t=1.6)
        self.until_phrase("որի համարիչը")
        self.law = self.new(tex(r"f(x)=\frac{1}{1+x^2}", 50, BLUE).move_to([3.9, 2.15, 0]))
        self.go(on(self.law), t=0.7)
        self.until_phrase("Մինչև ո՞ւր")
        ask = [self.new(tex("?", 60, ORANGE).move_to([x, -1.05, 0])) for x in (-4.9, 4.9)]
        self.go(on(*ask), t=0.6)
        self.go(*self.swell(*ask, s=1.25), t=1.0)
        self.finish_beat()

    # ================================================================ the polynomials, and x = 1/2

    def b_polys(self):
        f, row = self.field, self.row
        self.beat("polys")
        self.until_phrase("Դրանք սկսվում են մեկով")
        law = self.new(col(tex(r"f(x)=\frac{1}{1+x^2}", 46, BLUE), 2.02))
        self.wipe(f.to(MAIN), on(self.ticks["main"], law), row.to(0, 1), keep=(self.bell, *self.plot), t=1.1)
        arcs = []
        for a, b in zip(row.t, row.t[1:]):
            x0, x1, y = a.get_center()[0] + 0.05, b.get_center()[0] + 0.05, ROW["y"] + 0.33
            q = np.linspace(0, 1, 13)
            path = np.column_stack([x0 + (x1 - x0) * q, y + 0.95 * q * (1 - q)])
            arcs.append(self.new(path_mob(corners(path), INK, 3.0), path_mob(corners([path[-1] + [-0.17, 0.10], path[-1], path[-1] + [0.02, 0.19]]), INK, 3.0)))
        times = self.new(tex(r"\cdot\,(-x^2)", 32).move_to([row.t[1].get_center()[0] - 0.05, ROW["y"] + 0.86, 0]))
        step = 0.5 * (self.due("բազմապատկած մինուս") - self.renderer.time)
        self.go(row.to(2, 2), on(arcs[0]), t=max(0.6, step), rate=ease_in_out_sine)
        self.until_phrase("բազմապատկած մինուս")
        self.go(on(times), t=0.5)
        self.go(row.to(4, 3), on(arcs[1]), t=0.8)
        self.go(row.to(6, 4), on(arcs[2]), t=0.8)
        self.until_phrase("քիչ հետո")
        soon = self.new(left_at(label(W["soon"], 24, MUTED), row.t[3].get_right()[0] + 0.45, ROW["y"]))
        self.go(on(soon), t=0.5)
        self.until_phrase("մեկ երկրորդ կետում")
        lens = self.lens = glass(f, bell, FIRST, 0.5, (0.12, 0.98), r=1.18)
        lens.k.u.set_value(0.0)
        self.go({lens.op: win(1.0, 0.0, 0.1), lens.k.u: 1.0}, t=0.9)
        self.until_phrase("Ճիշտ արժեքը")
        true = self.new(col(tex(r"f\!\left(\tfrac12\right)=\tfrac45=0{,}8", 42, BLUE), 2.05))
        self.go({law.op: win(0.0, 0.0, 0.4), true.op: win(1.0, 0.4, 1.0)}, self.ripple([0.12, 0.98 + (0.8 - 0.86) * 5.5], BLUE, 0.5), t=0.8)
        rows = [self.new(col(parts((rf"P_{d}\!\left(\tfrac12\right)", ORANGE), (s, ORANGE), size=40), y))
                for d, s, y in ((0, "=1", 0.98), (2, r"=0{,}75", 0.14), (4, r"=0{,}8125", -0.70), (6, r"\approx0{,}797", -1.54))]
        lens.k.d.set_value(0.0)
        self.go({lens.k.show: 1.0}, on(rows[0]), t=0.5)
        self.until_phrase("ամեն նոր բազմանդամ")
        self.go({lens.k.d: 1.0}, on(rows[1]), t=0.7, rate=ease_in_out_sine)
        self.go({lens.k.d: win(2.0, 0.0, 0.6), lens.k.zoom: win(20.0, 0.3, 1.0), lens.k.mid: win(0.8, 0.3, 1.0)}, on(rows[2]), t=1.0, rate=ease_in_out_sine)
        self.go({lens.k.d: 3.0}, on(rows[3]), t=0.7, rate=ease_in_out_sine)
        self.finish_beat(hold=0.6)
        self.half = (true, *rows, *arcs, times, soon)

    # ================================================================ x = 2

    OPTION_Y = (0.62, -0.18, -0.98)

    def b_two_ask(self):
        f = self.field
        self.beat("two_ask")
        self.until_phrase("իքսը հավասար երկուսի")
        self.go(off(self.lens, *self.half), t=0.6)
        two = f.dot(lambda v: (2, 0), INK, 0.08)
        self.guide = f.guide(2, bell)
        self.guide.k.u.set_value(0.0)
        self.go(on(two), self.ripple(f.at(2, 0)), {self.guide.op: win(1.0, 0.4, 0.5), self.guide.k.u: win(1.0, 0.4, 1.0)}, t=1.0)
        self.until_phrase("մեկ հինգերորդ")
        top = f.dot(lambda v: (2, 0.2), BLUE, 0.085)
        value = self.new(tex(r"f(2)=\tfrac15", 38, BLUE), place=f.spot(2, 0.2, -0.05, 0.62))
        self.go(on(top, value), t=0.6)
        self.until_phrase("Ի՞նչ կլինի")
        self.card = self.new(bracket(*CARD))
        self.question = self.new(left_at(tex("x=2:", 38), COL + 0.1, 2.28), left_at(fit(lines(W["two_q"], 27), 4.25), COL + 0.1, 1.58))
        self.go(on(self.card, self.question), t=0.6)
        self.options = [self.new(plate(i + 1, COL + 0.4, y), left_at(label(s, 28), COL + 0.95, y)) for i, (s, y) in enumerate(zip(W["two_options"], self.OPTION_Y))]
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(self.options[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ գրեթե")
        self.go(on(self.options[1]), t=0.5)
        self.until_phrase("Երրորդ՝ կաճի")
        self.go(on(self.options[2]), t=0.5)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["choose"])
        self.go(on(stop), t=0.5)
        self.think(THINK["two_ask"])
        self.asked = (stop, value, two, top)

    def b_two_answer(self):
        f, p, row = self.field, self.first, self.row
        stop, value, two, top = self.asked
        self.beat("two_answer")
        self.until_phrase("Երրորդը")
        yes = self.new(frame(COL + 0.05, 6.72, self.OPTION_Y[2] - 0.40, self.OPTION_Y[2] + 0.40), check_at(6.40, self.OPTION_Y[2]))
        self.go(off(stop), on(yes), t=0.4)
        p.k.d.set_value(0.0)
        self.wait(0.5)
        # the vertical axis is pressed together: the values at 2 do not fit otherwise
        dot = f.dot(lambda v: (2, float(self.between(FIRST, p.k.d.get_value())(2))), ORANGE, 0.095, watch=(p.k.d,))
        gap = f.seg(lambda v: ((2, 0.2), (2, float(self.between(FIRST, p.k.d.get_value())(2)))), RED, 6.0, 0.7, watch=(p.k.d,))
        self.go(off(value, two, *self.options, yes, self.question, self.ticks["main"], self.guide), {self.ticks["tall"].op: win(1.0, 0.5, 1.0)}, f.to(TALL), row.to(0, 1), t=1.0)
        self.until_phrase("տալիս են մեկ")
        rows = [self.new(left_at(parts((rf"P_{d}(2)=", ORANGE), *q, size=40), COL + 0.1, y)) for d, q, y in
                ((0, (("1", ORANGE),), 2.05), (2, (("1-4=", INK), ("-3", ORANGE)), 1.30), (4, (("-3+16=", INK), ("13", ORANGE)), 0.55), (6, (("13-64=", INK), ("-51", ORANGE)), -0.20))]
        self.go(on(p, dot, gap, rows[0]), t=0.5)
        for i, phrase in enumerate(("մինուս երեք", "տասներեք", "մինուս հիսունմեկ"), 1):
            self.until_time(self.due(phrase, 0.35), phrase)
            self.go({p.k.d: float(i)}, row.to(2 * i, i + 1), {rows[i].op: win(1.0, 0.3, 1.0)}, t=0.75, rate=ease_in_out_sine)

        self.until_phrase("Մի բազմանդամից")
        x = COL + 0.1
        law = [self.new(left_at(tex(r"f=1-x^2\cdot f", 40, BLUE), x + 0.42, 2.05)), self.new(left_at(tex(r"P_{2n+2}=1-x^2\cdot P_{2n}", 40, ORANGE), x + 0.42, 1.38))]
        rule = self.new(path_mob(strokes([[x, 1.02]], [[x + 4.3, 1.02]]), MUTED, 2.4), tex("-", 44).move_to([x + 0.13, 1.72, 0]))
        core = left_at(parts(("r_{2n+2}", RED), (r"=-x^2\cdot", INK), ("r_{2n}", RED), size=46), x + 0.1, 0.42)
        self.law_r = self.new(core, around(core, 0.16))
        self.go({m.op: win(0.0, 0.0, 0.4) for m in rows}, {law[0].op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.go(on(law[1]), t=0.7)
        self.go(on(rule), {self.law_r.op: win(1.0, 0.35, 1.0)}, t=1.0)
        self.until_phrase("Մեկ երկրորդ կետում")
        small = self.new(left_at(parts((r"x=\tfrac12:\quad", INK), ("|r|", RED), (r":4", INK), size=42), x, -0.62))
        self.go(on(small), t=0.6)
        self.until_phrase("երկուսում՝ չորս անգամ")
        large = self.new(left_at(parts((r"x=2:\quad", INK), ("|r|", RED), (r"\cdot4", INK), size=42), x, -1.32))
        self.go(on(large), {gap.k.lit: 0.9}, t=0.6)
        self.go({gap.k.lit: 0.0}, t=0.5)
        self.until_phrase("ընտրեց առաջինը")
        again = [self.new(plate(i + 1, COL + 0.4, y, MUTED), left_at(label(W["two_options"][i], 26, MUTED), COL + 0.9, y), cross_at(6.35, y, 0.14)) for i, y in enumerate((-2.05, -2.62))]
        self.go(on(again[0]), t=0.6)
        self.until_phrase("ով երկրորդը")
        self.go(on(again[1]), t=0.6)
        self.finish_beat()

    # ================================================================ the wall

    def b_jump(self):
        f, p = self.field, self.run
        self.beat("jump")
        self.until_phrase("ամբողջ գրաֆիկին")
        self.go({m.op: 0.0 for m in self.shown() if m not in (self.bell, *self.plot)}, t=0.4)
        p.k.d.set_value(0.0)
        names = [self.new(left_at(tex(rf"P_{{{d}}}(x)=1-x^2+\dots-x^{{{d}}}" if d > 2 else r"P_2(x)=1-x^2", 40, ORANGE), -6.5, 3.25)) for d in RUN]
        self.go(on(self.ticks["wide"]), f.to(WIDE), {p.op: win(1.0, 0.5, 1.0), names[0].op: win(1.0, 0.5, 1.0)}, t=1.2)
        self.until_phrase("Դրոշակը կանգնած է")
        self.flags = flags(f, bell, FAR, FLAGS)
        word = left_at(label(W["error"], 25), 1.55, 3.25)
        meaning = self.new(flag_sign(0.98, 3.25), word, left_at(tex(r"|f(x)-P_n(x)|=0{,}1", 34, RED), word.get_right()[0] + 0.2, 3.25))
        self.go(on(meaning), {self.flags.op: win(1.0, 0.0, 0.15), self.flags.k.up: 1.0}, t=1.0)
        self.until_phrase("սխալանքը մեկ տասներորդ է", 0.1)
        self.beat_of(self.flags.k.big, 1.0)
        self.until_phrase("Աստիճանը մեծացնելիս")
        each = (self.due("այստեղ պատ կա") - self.renderer.time) / 3
        for i in (1, 2, 3):
            self.go({p.k.d: float(i), self.flags.k.i: float(i)}, on(self.ghosts[i - 1], a=0.5), {names[i - 1].op: win(0.0, 0.0, 0.35), names[i].op: win(1.0, 0.45, 0.9)},
                    t=min(1.5, each - 0.5), rate=ease_in_out_sine)
            self.wait(max(0.1, each - 1.55))
        self.until_phrase("այստեղ պատ կա")
        for w in self.walls:
            w.k.u.set_value(0.0)
        self.go({w.op: win(1.0, 0.0, 0.1) for w in self.walls}, {w.k.u: 1.0 for w in self.walls}, t=0.9)
        self.until_phrase("գրաֆիկի վրա այն")
        runner = f.dot(lambda v: (v.x, float(bell(v.x))), INK, 0.10, glow=1.0, x=-2.5)
        self.go(on(self.ghosts[3], a=0.35), on(*self.ghosts[:3], a=0.35), {p.op: 0.0, self.flags.op: 0.35, self.bell.k.lit: 0.6}, on(runner), t=0.5)
        rest = max(0.5, self._beat_end - self.renderer.time)
        self.go({runner.k.x: -2.5 + 5.0 * rest / (rest + 1.5)}, t=rest, rate=linear)      # it does not stop at the end of the words
        self.finish_beat()
        self.go({runner.k.x: 2.5}, t=1.5, rate=linear)
        self.go({self.bell.k.lit: 0.0}, off(runner), t=0.5)

    # ================================================================ the friend's three sentences

    def b_slip_ask(self):
        self.beat("slip_ask")
        law = self.new(left_at(tex(r"f(x)=\frac{1}{1+x^2}", 44, BLUE), -6.4, 3.05))
        y1, y2, y3 = 1.42, 0.02, -1.42
        self.until_phrase("երեք նախադասությամբ")
        bubble = self.new(frame(-6.5, 1.3, -2.30, 2.15, MUTED, 2.6, 0.3), path_mob(strokes([[-5.9, -2.30], [-5.3, -2.30]], [[-6.25, -2.70], [-6.25, -2.70]]), MUTED, 2.6))
        nums = self.new(*[plate(i + 1, -6.02, y) for i, y in enumerate((y1, y2, y3))])
        self.wipe(on(law, bubble, nums), t=0.8)
        f = self.field
        f.jump(BESIDE)
        self.first.k.d.set_value(3.0)
        two = f.dot(lambda v: (2, 0.2), BLUE, 0.085)
        low = f.dot(lambda v: (2, 0), INK, 0.075, glow=0.4)
        self.go(on(*self.plot, self.ticks["beside"], self.bell), {self.first.op: 0.9}, t=0.6)
        x = -5.5
        said = [self.new(left_at(fit(lines(W["said_1"], 27, step=0.58), 5.5), x, y1)), self.new(left_at(words(W["said_2"], 27), x, y2)), self.new(left_at(lines(W["said_3"], 27, step=0.58), x, y3))]
        self.until_phrase("Առաջին՝ եթե")
        self.go(on(said[0]), t=0.6)
        smooth = self.new(left_at(label(W["smooth"], 23, MUTED), -5.0, -2.95))
        self.go(on(smooth), t=0.6)
        self.until_phrase("Երկրորդ՝ երկուսում")
        self.go(on(said[1], two, low), self.ripple(f.at(2, 0)), t=0.6)
        self.until_phrase("Երրորդ՝ ուրեմն")
        q = 0.62
        link = self.new(path_mob(np.vstack([corners([[q - 0.2, y1], [q, y1], [q, y3 + 0.02]]), strokes([[q - 0.2, y2]], [[q, y2]]), arrow([q, y3], [q - 0.75, y3], 0.18)]), INK, 3.4))
        self.go(on(said[2]), {link.op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.until_phrase("Ո՞ր նախադասությունից")
        self.card = self.new(bracket(*CARD))
        ask = self.new(left_at(fit(lines(W["slip_q"], 29), 4.25), COL + 0.1, 1.42))
        plates = self.new(*[plate(i + 1, COL + 0.55 + 1.35 * i, 0.02, r=0.34, size=46) for i in range(3)])
        self.go(off(*self.plot, self.ticks["beside"], self.bell, self.first, two, low), t=0.4)
        self.go(on(self.card, ask, plates), t=0.6)
        self.go(*self.swell(plates, s=1.12), t=0.9)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["find"])
        self.go(on(stop), t=0.5)
        self.think(THINK["slip_ask"])
        self.claim = (stop, ask, plates, said, link, (y1, y2, y3))

    def b_slip_answer(self):
        stop, ask, plates, said, link, (y1, y2, y3) = self.claim
        x, at = COL, 1.72
        self.beat("slip_answer")
        self.until_phrase("Առաջինից")
        no = [self.new(cross_at(at, y, 0.20)) for y in (y1, y3)]
        self.go(off(stop, ask, plates, self.card), on(no[0]), t=0.5)
        self.until_phrase("Երրորդն էլ է սխալ")
        self.go(on(no[1]), t=0.5)
        self.until_phrase("երբեք զրո չի դառնում")
        never = self.new(left_at(tex(r"1+x^2\ge1", 44), x, y3))
        self.go(on(never), t=0.6)
        self.until_phrase("իսկապես հետևում է")
        self.go(*self.swell(link, s=1.05), t=0.9)
        self.until_phrase("երկրորդը ճիշտ է")
        four = self.new(left_at(fit(parts(("r_{2n+2}(2)", RED), (r"=-4\cdot", INK), ("r_{2n}(2)", RED), size=42), 4.5), x, y2), check_at(at, y2, 46))
        self.go(on(four), t=0.6)
        self.until_phrase("չորս անգամ մեծանում")
        self.go(*self.swell(four, s=1.05), t=1.0)
        self.until_phrase("տալիս է բազմանդամները")
        gives = self.new(left_at(fit(words(W["exist"], 28), 4.6), x, y1 + 0.46))
        self.go(on(gives), t=0.6)
        self.until_phrase("սխալանքը կձգտի զրոյի")
        core = left_at(fit(parts(("r_n(x)", RED), (r"=f(x)-P_n(x)\to0", INK), (r"\ ?", INK), size=40), 4.35), x + 0.05, y1 - 0.42)
        what = self.new(core, around(core, 0.14))
        self.go(on(what), t=0.6)
        self.go(*self.swell(what, s=1.05), t=0.9)
        self.finish_beat()

    # ================================================================ the exact remainder

    def b_rest(self):
        f = self.field
        self.beat("rest")
        self.until_phrase("բազմանդամը բազմապատկենք", 0.9)
        y = (2.65, 1.45, 0.65, -0.45)
        xs = (-5.25, -3.80, -2.05, -0.25)                                     # one column for each power of x
        top = self.new(left_at(parts(("(1+x^2)", INK), ("(1-x^2+x^4)", ORANGE), size=56), -6.4, y[0]))
        self.wipe(on(top), t=0.7)
        first = [self.new(tex(s, 54, ORANGE).move_to([q, y[1], 0])) for s, q in zip(("1", "-x^2", "+x^4"), xs)]
        second = [self.new(tex(s, 54, ORANGE).move_to([q, y[2], 0])) for s, q in zip(("+x^2", "-x^4", "+x^6"), xs[1:])]
        by = self.new(tex(r"1\,\cdot", 34, MUTED).move_to([-6.25, y[1], 0])), self.new(tex(r"x^2\,\cdot", 34, MUTED).move_to([-6.2, y[2], 0]))
        self.go(on(*first, by[0]), t=0.6)
        self.go(on(*second, by[1]), t=0.6)
        self.until_phrase("անդամները կրճատվում են")
        cut = [self.new(path_mob(strokes([[q - 0.52, b - 0.27]], [[q + 0.52, b + 0.27]]), INK, 3.4)) for q in xs[1:3] for b in y[1:3]]
        self.allow_overlap(*cut)                                              # they strike the terms out
        bar = self.new(path_mob(strokes([[-6.45, 0.10]], [[0.45, 0.10]]), MUTED, 2.6))
        left = self.new(tex("=", 54).move_to([-6.1, y[3], 0]), tex("1", 54).move_to([xs[0], y[3], 0]), tex("+x^6", 54).move_to([xs[3], y[3], 0]))
        self.go({m.op: win(1.0, 0.0, 0.5) for m in cut}, {m.op: win(0.5, 0.3, 0.8) for m in (first[1], first[2], second[0], second[1])}, {bar.op: win(1.0, 0.4, 0.8), left.op: win(1.0, 0.6, 1.0)}, t=1.6)
        self.until_phrase("Մյուս աստիճանների")
        core = left_at(tex(r"(1+x^2)\,P_{2n}(x)=1-(-x^2)^{n+1}", 50), -6.25, -2.05)
        every = self.new(core, around(core, 0.18, color=MUTED))
        self.go(on(every), t=0.7)
        self.until_phrase("մնացորդային անդամը")
        rest = self.new(col(label(W["remainder"], 26), 2.55), col(parts(("r_{2n}(x)", RED), (r"=\frac{(-x^2)^{n+1}}{1+x^2}", INK), size=44), 1.62))
        self.go(on(rest), t=0.7)
        why = self.new(col(tex(r"r_{2n}^{(k)}(0)=0,\ \ k\le2n+1", 34, MUTED), 0.62), col(words(W["is_taylor"], 23, MUTED), 0.12))
        self.go(on(why), t=0.7)
        self.until_phrase("այն և միայն այն դեպքում")
        core = col(parts(("r_{2n}(x)", RED), (r"\to0\iff|x|<1", INK), size=42), -0.98, dx=0.18, width=4.35)
        exact = self.new(core, around(core, 0.18))
        self.go(on(exact), t=0.7)
        half = self.new(col(tex(r"|r_{2n}(\pm1)|=\tfrac12", 36, MUTED), -1.95, dx=0.18))
        self.go(on(half), t=0.6)
        self.until_phrase("բայց պատճառը", 1.6)
        self.go(off(top, *first, *second, *by, *cut, bar, left, every), t=0.5)
        f.jump(MAIN)
        ask = self.new(tex("?", 54, RED), place=f.spot(1, 1.12, 0.42, 0.0))
        for w in self.walls:
            w.k.u.set_value(1.0)
        self.go(on(*self.plot, self.bell, *self.walls), {self.ticks["wide"].op: 1.0}, t=0.7)
        self.go(on(ask), t=0.5)
        self.go(*self.swell(ask, s=1.25), t=0.9)
        self.finish_beat()

    # ================================================================ the line opens into a plane

    def b_plane(self):
        f, g = self.field, self.plane
        self.beat("plane")
        self.until_phrase("իքս քառակուսին լինի")
        self.wipe(keep=(self.bell, *self.plot), t=0.4)
        self.go(f.to(g.graph_view(g.get("oy"), *UP)), t=0.9, rate=ease_in_out_sine)
        zero = self.new(col(tex("1+x^2=0", 46), 2.25)), self.new(col(tex("x^2=-1", 46), 1.45))
        self.go({zero[0].op: win(1.0, 0.0, 0.6), zero[1].op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.until_phrase("Մեր առանցքի վրա")
        self.go(on(self.line), {self.line.k.lit: 1.0}, t=0.6)
        walker = g.dot(lambda v: (v.x, 0), INK, 0.10, glow=1.0, x=-3.0)
        self.go(on(walker), t=0.3)
        self.run_to("ի թիվը", {walker.k.x: 3.4}, rate=ease_in_out_sine)      # nowhere on the line is x^2 = -1
        self.until_phrase("ի թիվը")
        core = col(parts(("i^2", RED), ("=-1", INK), size=56), 0.35, dx=0.2)
        there = self.new(core, around(core, 0.2))
        self.go(off(walker), {self.line.k.lit: 0.0}, on(there), t=0.7)
        self.until_phrase("Բացենք առանցքը", 0.1)
        self.same_scale()
        self.go(f.to(g.graph_view(LOW, *UP)), {self.ticks["low"].op: win(1.0, 0.6, 1.0)}, t=1.5, rate=ease_in_out_sine)      # the graph leaves with a copy of the axis
        text = label(W["plane"], 24, MUTED).move_to([-0.38, 3.33, 0])
        name = self.new(around(text, 0.08, color=BG, width=0, fill=0.9), text)
        self.allow_overlap(name)                                              # it lies on its own plate over the grid
        self.go(on(self.grid), t=0.2)
        self.go(g.to(open=1.0), {self.names.op: win(1.0, 0.6, 1.0), name.op: win(1.0, 0.7, 1.0)}, t=2.7, rate=ease_in_out_sine)
        self.until_phrase("Ահա ի կետը")
        steps = [g.seg(lambda v, q=q: ((0, 0), (0, q)), INK, 4.5, 0.4) for q in (1, -1)]
        for i, phrase in enumerate(("Ահա ի կետը", "մինուս ի կետը")):
            self.until_time(self.due(phrase), phrase)
            self.go(self.draw_in(steps[i]), {self.sing[i].op: win(1.0, 0.7, 1.0), self.sing_names[i].op: win(1.0, 0.7, 1.0)}, t=1.0)
            self.go(self.ripple(g.at(0, 1 - 2 * i), RED, 0.6), {self.sing[i].k.big: 1.0}, t=0.6)
            self.go({self.sing[i].k.big: 0.0}, t=0.4)
        self.until_phrase("Սրանք կոտորակի", 0.6)
        head = self.new(col(lines(W["singular"], 27, RED, step=0.5), -1.00))
        eq = self.new(col(tex("1+i^2=0", 42), -1.92)), self.new(col(tex("1+(-i)^2=0", 42), -2.58))
        self.go(on(head), off(*steps), t=0.6)
        self.go(on(*eq), t=0.6)
        self.finish_beat()
        self.go({m.k.big: 1.0 for m in self.sing}, t=1.25, rate=ease_in_out_sine)
        self.go({m.k.big: 0.0 for m in self.sing}, t=1.25, rate=ease_in_out_sine)

    # ================================================================ the terms at i

    SLOT = (2.84, 3.92, 5.00, 6.16)

    def b_i_ask(self):
        self.beat("i_ask")
        keep = (*self.plane_parts, self.bell, *self.plot, self.ticks["low"])
        self.until_phrase("Ի՞նչ է կատարվում այնտեղ")
        self.card = self.new(bracket(*CARD))
        poly = self.new(left_at(tex("P_4(x)=1-x^2+x^4", 42, ORANGE), COL + 0.1, 2.15))
        self.wipe(on(self.card, poly), keep=keep, t=0.8)
        self.go({self.sing[0].k.big: 1.0}, t=0.5)
        self.go({self.sing[0].k.big: 0.0}, t=0.5)
        self.until_phrase("ամեն անդամում")
        terms = [self.new(tex(s, 42, ORANGE).move_to([x, 1.32, 0])) for s, x in zip(("1", "-x^2", "+x^4"), self.SLOT)]
        fall = [self.new(path_mob(arrow([x, 0.98], [x, 0.46], 0.16), MUTED, 3.4)) for x in self.SLOT[:3]]
        put = self.new(left_at(parts(("x=i,", INK), (r"\quad i^2=-1", INK), size=38), COL + 0.1, -1.02))
        self.go(on(*terms), t=0.6)
        self.go(on(*fall, put), t=0.6)
        self.until_phrase("Ի՞նչ երեք թիվ")
        box = [self.new(frame(x - 0.40, x + 0.40, -0.38, 0.34, INK if i < 3 else MUTED, 2.6)) for i, x in enumerate(self.SLOT)]
        ask = [self.new(tex("?", 42).move_to([x, -0.02, 0])) for x in self.SLOT]
        self.go(on(*box[:3], *ask[:3]), t=0.6)
        self.until_phrase("ո՞րը կլինի հաջորդը")
        next_ = self.new(label(W["next"], 22, MUTED).move_to([self.SLOT[3] - 0.02, 0.62, 0]))
        self.go(on(box[3], ask[3], next_), t=0.6)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["compute"])
        self.go(on(stop), t=0.5)
        self.think(THINK["i_ask"])
        self.slots = (stop, put, ask, box, terms, fall, next_, poly)

    def b_size(self):
        g, z = self.plane, self.z
        stop, put, ask, box, terms, fall, next_, poly = self.slots
        self.beat("size")
        ones = [self.new(tex("1", 46, ORANGE).move_to([x, -0.02, 0])) for x in self.SLOT]
        self.until_phrase("Մեկ, մեկ, մեկ")
        self.go(off(stop), {m.op: win(0.0, 0.15 * i, 0.15 * i + 0.2) for i, m in enumerate(ask[:3])}, {m.op: win(1.0, 0.25 * i, 0.25 * i + 0.4) for i, m in enumerate(ones[:3])}, t=1.4)
        self.until_phrase("հաջորդն էլ է մեկ")
        self.go(off(ask[3]), on(ones[3]), t=0.5)
        self.until_phrase("Ի քառակուսին մինուս")
        z.k.rad.set_value(1.0)
        z.k.th.set_value(0.25)
        self.bars.k.m.set_value(0.0)
        factor = self.new(left_at(parts(("-i^2", ORANGE), ("=1", INK), size=42), COL + 0.1, -1.02))
        word = left_at(label(W["sums"], 20), 3.86, -1.02)
        sums = self.new(word, left_at(tex("1,2,3,4", 32, ORANGE), word.get_right()[0] + 0.12, -1.04))
        self.go({put.op: win(0.0, 0.0, 0.4), factor.op: win(1.0, 0.4, 1.0)}, t=0.7)
        self.go(on(self.bars), {self.bars.k.m: 4.0}, {sums.op: win(1.0, 0.5, 1.0)}, t=1.5, rate=linear)
        self.until_phrase("Ով երկրորդ տեղում")
        lost = self.new(left_at(parts(("-i^2", ORANGE), ("=-1", INK), size=42), 4.35, -1.02), cross_at(6.62, -1.02, 0.15))
        self.go({sums.op: win(0.0, 0.0, 0.4), lost.op: win(1.0, 0.4, 1.0)}, t=0.7)
        self.until_phrase("ցանկացած զետ կետում")
        head = self.new(col(label(W["sizes"], 25), -0.58))
        law = self.new(col(tex(r"\left|(-z^2)^k\right|=|z|^{2k}", 50), 1.55))
        z.k.rad.set_value(0.8)
        z.k.th.set_value(0.10)
        mark = self.new(tex("1", 28, MUTED).move_to([2.40, -1.50, 0]))
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (*ones, *box, *terms, *fall, next_, poly, factor, lost, self.card)}, {self.bars.op: win(0.0, 0.0, 0.25)}, t=0.5)
        self.go(on(self.bars, head, law, mark, z, self.z_name), {self.bars.k.m: 7.0}, t=0.7)
        self.until_phrase("միայն զրոյի և զետի")
        self.go(self.draw_in(self.z_ray), t=0.7)
        self.until_phrase("ոչ թե ուղղությունից", 1.2)
        self.go({z.k.th: 1.10}, t=max(2.2, self._beat_end - self.renderer.time), rate=ease_in_out_sine)      # once round: the bars stand still
        self.finish_beat()
        self.scale = (head, mark, law)

    # ================================================================ the disc

    def b_disc(self):
        f, g, z = self.field, self.plane, self.z
        head, mark, law = self.scale
        self.beat("disc")
        self.until_phrase("աճեցնենք շրջան")
        g.jump(c=0.0, r=0.0)
        self.go(off(law, self.z_ray), on(self.centre, self.disc, self.shadow), g.to(r=0.10), {z.k.th: 1.09, z.k.rad: 0.62}, t=0.7)
        rest = self.new(col(tex("|z|<1:", 40), 2.30), col(tex(r"|r_{2n}(z)|=\frac{|z|^{2n+2}}{|1+z^2|}\to0", 42, RED), 1.45))
        self.run_to("դիպչում է ի և", g.to(r=1.0), side=[("անդամները ձգտում են", on(rest), 0.8)], rate=ease_in_out_sine)
        self.go(*[self.ripple(g.at(0, q), RED, 0.8) for q in (1, -1)], {m.k.big: 1.0 for m in self.sing}, {self.disc.k.lit: 0.9}, t=0.6)
        self.go({m.k.big: 0.0 for m in self.sing}, {self.disc.k.lit: 0.0}, t=0.6)
        self.until_phrase("Այս շրջանագծի վրա")
        self.go({rest.op: 0.0, z.k.rad: 1.0}, t=0.8, rate=ease_in_out_sine)
        self.go({z.k.th: 1.03}, t=0.7, rate=ease_in_out_sine)
        self.until_phrase("և դրսում")
        self.go({z.k.rad: 1.13}, t=0.8, rate=ease_in_out_sine)
        self.until_phrase("երկու հարևան")
        diff = self.new(col(parts(("P_{2n}(z)-P_{2n-2}(z)", ORANGE), ("=(-z^2)^n", INK), size=38), 2.10))
        self.go(on(diff), t=0.7)
        self.until_phrase("ոչ մի թվի")
        core = col(tex(r"|z|\ge1:\ \ \left|(-z^2)^n\right|\ge1", 40), 1.20, dx=0.16)
        never = self.new(core, around(core, 0.16), col(tex(r"\Rightarrow\ (-z^2)^n\not\to0", 40), 0.36, dx=0.16))
        self.go(on(never), t=0.7)
        self.until_phrase("Շրջանի ստվերը")
        self.go(off(z, self.z_name), {self.shadow.k.lit: 1.0, self.shadow.k.fall: 1.0, self.shadow.k.low: 1.0}, t=1.2, rate=ease_in_out_sine)
        span = self.new(tex(r"(-1;\,1)", 38, BLUE), place=f.spot(2.15, 0.82))
        self.go({self.shadow.k.lit: 0.0}, on(span), t=0.6)
        self.until_phrase("Ահա պատը")
        self.same_scale()
        for w in self.walls:
            w.k.u.set_value(1.0)
        high = (g.get("oy") - f.now()[3]) / (g.get("oy") - float(f.Y(0)))              # the guides now end where the walls begin
        self.go(on(*self.walls), on(self.ghosts[2], self.ghosts[3], a=0.9), {self.bell.k.lit: 0.5, self.shadow.k.fall: high}, t=0.8)
        self.finish_beat()
        self.go({m.k.big: 0.8 for m in self.sing}, {self.shadow.k.lit: 1.0, self.disc.k.lit: 0.5}, t=1.5, rate=ease_in_out_sine)
        self.go({m.k.big: 0.0 for m in self.sing}, {self.shadow.k.lit: 0.0, self.disc.k.lit: 0.0, self.bell.k.lit: 0.0}, t=1.5, rate=ease_in_out_sine)
        self.span = span

    def b_left(self):
        f, g = self.field, self.plane
        self.beat("left")
        keep = (*self.plane_parts, self.bell, *self.plot, self.ticks["low"], self.disc, self.shadow, self.centre)
        self.until_phrase("անվերջ շարունակենք")
        series = self.new(col(tex(r"1-x^2+x^4-x^6+\dots", 42, ORANGE), 2.35), col(label(W["series"], 25), 1.82))
        self.wipe(on(series), {self.shadow.k.fall: 1.0}, keep=keep, t=0.8)
        self.until_phrase("զուգամիտության շառավիղն է")
        core = col(tex("R=1", 48, BLUE), 0.95, dx=0.14)
        radius = self.new(core, around(core, 0.16, color=BLUE), left_at(lines(W["radius"], 25, step=0.42), core.get_right()[0] + 0.45, 0.95))
        spoke = g.seg(lambda v: ((0, 0), (1, 0)), INK, 5.0, 0.4)
        self.go(on(radius), self.draw_in(spoke), t=0.8)
        self.until_phrase("աջը ձախից")
        other = g.seg(lambda v: ((0, 0), (-1, 0)), INK, 5.0, 0.4)
        spoke.k.u.set_value(0.0)
        self.go(self.draw_in(spoke), self.draw_in(other), t=0.9)
        law = [self.new(col(tex("|x-x_0|<R:", 40), -0.05), col(label(W["converges"], 25), -0.58)),
               self.new(col(tex("|x-x_0|>R:", 40), -1.32), col(label(W["diverges"], 25), -1.85)), self.new(col(label(W["theorem"], 22, MUTED), -2.50))]
        self.go({m.op: win(1.0, 0.25 * i, 0.25 * i + 0.5) for i, m in enumerate(law)}, on(self.x0), t=1.2)
        self.until_phrase("մեկ հանած իքս")
        one = g.dot(lambda v: (1, 0), RED, 0.10)
        self.pole = one
        formula = self.new(col(tex(r"\frac{1}{1-x}", 46, BLUE), 2.42), col(tex(r"P_n(x)=1+x+\dots+x^n", 38, ORANGE), 1.38))
        self.go(off(*self.sing, *self.sing_names, self.bell, series, radius, *law, spoke, other, self.x0), t=0.5)
        self.go({m.op: win(1.0, 0.0, 0.2) for m in self.other}, on(formula, one), self.ripple(g.at(1, 0), RED, 0.6), t=0.8)
        self.until_phrase("մինուս երեքում էլ")
        far = f.dot(lambda v: (-3, 0.25), INK, 0.085)
        guide = f.guide(-3, 0.25)
        values = [self.new(left_at(parts((rf"P_{n}(-3)", ORANGE), (f"={v}", ORANGE), size=36), COL + 2.25 * (n % 2), 0.70 - 0.58 * (n // 2))) for n, v in enumerate((1, -2, 7, -20))]
        true = self.new(col(tex(r"\frac{1}{1-(-3)}=\frac14", 38, BLUE), -0.70))
        self.go(on(far, guide, true), self.ripple(f.at(-3, 0.25), size=0.42), t=0.7)
        self.go({m.op: win(1.0, 0.2 * i, 0.2 * i + 0.4) for i, m in enumerate(values)}, t=1.4)
        self.until_phrase("Իսկ ծայրերում")
        ends = self.new(col(tex(r"x+\frac{x^2}{2}+\frac{x^3}{3}+\dots", 38), -1.74), col(lines(W["ends"], 24, step=0.44), -2.68))
        self.go({self.shadow.k.hollow: 1.0}, on(ends), t=0.7)
        self.finish_beat(hold=0.5)

    # ================================================================ another centre

    def b_centre_ask(self):
        g, x = self.plane, COL + 0.1
        self.beat("centre_ask")
        self.until_phrase("Վերադառնանք մեր կոտորակին")
        self.card = self.new(bracket(*CARD))
        law = self.new(left_at(tex(r"f(x)=\frac{1}{1+x^2}", 42, BLUE), x, 2.02))
        self.wipe(on(self.card, law, self.bell, *self.sing, *self.sing_names, self.ticks["plane"]), keep=(self.grid, self.line, self.names, *self.plot, self.ticks["low"], self.centre), t=0.9)
        self.until_phrase("վերցնենք մեկը")
        start = self.new(left_at(tex("x_0=1", 42), x, 1.10))
        self.go(g.to(c=1.0), {start.op: win(1.0, 0.4, 1.0), self.x0.op: 1.0}, t=1.2, rate=ease_in_out_sine)
        self.go(self.ripple(g.at(1, 0)), t=0.5)
        self.until_phrase("հաշվում ենք այնտեղ")
        poly = self.new(left_at(fit(tex(r"P_n(x)=a_0+a_1(x-1)+\dots", 38, ORANGE), 4.35), x, 0.32))
        self.go(on(poly), t=0.6)
        self.until_phrase("Որքա՞ն է հեռավորությունը")
        ask = self.new(left_at(tex(r"d(1,\,i)=\ ?", 50), x, -0.72))
        self.go(on(ask), {self.sing[0].k.big: 1.0, self.centre.k.big: 1.0}, t=0.6)
        self.go({self.sing[0].k.big: 0.0, self.centre.k.big: 0.0}, t=0.6)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["compute"])
        self.go(on(stop), t=0.5)
        self.think(THINK["centre_ask"])
        self.far = (stop, ask, poly, law, start)

    def b_centre_answer(self):
        g, x = self.plane, COL + 0.1
        stop, ask, poly, law, start = self.far
        self.beat("centre_answer")
        self.until_phrase("Արմատ երկու")
        found = self.new(left_at(tex(r"d(1,\,i)=\sqrt2", 50), x, -0.72))
        self.go(off(stop, ask), on(found), t=0.4)
        self.until_phrase("մեկ քայլ ձախ")
        self.go(self.draw_in(self.legs[0]), t=0.6)
        self.until_phrase("մեկ քայլ վերև")
        self.go(self.draw_in(self.legs[1]), t=0.6)
        square = self.new(left_at(tex("1^2+1^2=2", 42), x, -1.50))
        self.go(self.draw_in(self.hyp), on(square), t=0.7)
        self.until_phrase("Ով ստացավ երկու")
        added = self.new(left_at(tex("1+1=2", 42), x, -2.25), cross_at(x + 2.15, -2.25, 0.17))
        self.go(on(added), t=0.6)
        self.until_phrase("Այս շառավղով շրջանը")
        g.jump(r=0.0)
        self.disc.k.fill.set_value(0.0)
        self.disc.k.edge.set_value(0.0)
        self.disc.k.dash.set_value(1.0)
        self.go(off(added), on(self.disc), t=0.3)
        self.run_to("ի և մինուս ի կետերին", g.to(r=R2), rate=ease_in_out_sine)
        self.go(*[self.ripple(g.at(0, q), RED, 0.8) for q in (1, -1)], {m.k.big: 1.0 for m in self.sing}, t=0.6)
        self.go({m.k.big: 0.0 for m in self.sing}, t=0.4)
        self.until_phrase("դեռ պետք է ապացուցել")
        maybe = self.new(left_at(parts((r"R=\sqrt2", BLUE), (r"\ ?", INK), size=52), x, -2.30))
        self.go(on(maybe), t=0.6)
        self.go(*self.swell(maybe, s=1.12), t=0.9)
        self.until_phrase("հենց այս շրջանում", 0.5)
        self.beat_of(self.disc.k.fill, 1.6, 0.8)                              # is it this disc? It fills for a moment and is empty again
        self.finish_beat()

    def b_why(self):
        g, z = self.plane, self.z
        self.beat("why")
        keep = (*self.plane_parts, self.bell, *self.plot, self.ticks["low"], self.ticks["plane"], self.disc, self.centre, self.x0, self.hyp)
        self.until_phrase("երկու պարզ կոտորակի", 0.8)
        split = self.new(col(parts((r"\frac{1}{1+z^2}=\frac{1}{2i}\Big(", INK), (r"\frac{1}{z-i}", RED), ("-", INK), (r"\frac{1}{z+i}", RED), (r"\Big)", INK), size=40), 2.10))
        self.wipe(on(split), keep=keep, t=0.8)
        for m in self.sing:
            self.go({m.k.big: 1.0}, t=0.4)
            self.go({m.k.big: 0.0}, t=0.4)
        self.until_phrase("կենտրոնին ավելի մոտ է")
        for k, v in dict(c=1.0, rad=0.95, th=0.19).items():
            getattr(z.k, k).set_value(v)
        quot = self.new(col(parts((r"q=\frac{z-x_0}{a-x_0}", INK), (r",\ \ a=\pm i", RED), size=40), 0.92))
        self.go(on(z, self.z_name, quot), self.draw_in(self.z_ray), t=0.8)
        self.until_phrase("անվերջ երկրաչափական")
        sum_ = self.new(col(tex("|q|<1:", 40), 0.12), col(tex(r"\frac{1}{z-a}=-\frac{1+q+q^2+\dots}{a-x_0}", 42), -0.64))
        self.go(on(sum_), t=0.8)
        self.go({z.k.th: 0.30, z.k.rad: 0.70}, t=1.4, rate=ease_in_out_sine)
        self.until_phrase("շրջանի ներսում", 0.6)
        core = col(parts((r"|q|<1\iff", INK), (r"|z-x_0|<\sqrt2", BLUE), size=42), -1.74, dx=0.14)
        good = self.new(core, around(core, 0.16, color=BLUE), col(label(W["it_converges"], 27), -2.52))
        self.shadow.k.hollow.set_value(1.0)
        self.shadow.k.fall.set_value(0.0)
        self.shadow.k.low.set_value(0.0)
        self.go({self.disc.k.fill: 1.0, self.disc.k.edge: 1.0, self.disc.k.dash: 0.0, self.disc.k.lit: 0.6}, on(good), {self.shadow.op: win(1.0, 0.3, 0.8)}, t=1.0)
        self.go({self.disc.k.lit: 0.0, self.shadow.k.fall: 1.0, self.shadow.k.low: 1.0}, t=0.9)
        self.finish_beat(hold=1.0)

    def b_larger(self):
        g, z, rho = self.plane, self.z, 1.85
        self.beat("larger")
        keep = (*self.plane_parts, self.bell, *self.plot, self.ticks["low"], self.ticks["plane"], self.disc, self.shadow, self.centre, self.x0)
        self.until_phrase("ավելի մեծ շրջա՞ն")
        self.outer.k.r.set_value(R2)
        self.wipe(on(self.outer), keep=keep, t=0.5)
        self.go({self.outer.k.r: rho}, t=0.9, rate=ease_in_out_sine)
        self.until_phrase("ավելի հեռու կետում")
        far = g.point(MUTED, 0.085, c=1.0, rad=rho, th=0.07)
        ray = g.ray(far, MUTED)
        name = self.new(tex(r"\rho", 36, MUTED), place=g.spot(1 + 0.62 * rho * math.cos(TAU * 0.07), 0.62 * rho * math.sin(TAU * 0.07), -0.05, 0.26))
        head = self.new(col(lines(W["if_farther"], 25, step=0.46), 2.50))
        terms = self.new(col(tex(r"|a_n|\,\rho^n\le M", 42), 1.66))
        self.go(on(far, name, head), self.draw_in(ray), t=0.8)
        self.go(on(terms), t=0.6)
        self.until_phrase("կմնար սահմանափակ", 1.2)
        bound = self.new(col(tex(r"|z-x_0|\le R:", 40), 1.02), col(tex(r"\sum|a_n|\,R^n\le\frac{M}{1-R/\rho}", 42), 0.22), col(lines(W["bounded"], 25, step=0.44), -0.80))
        self.go(on(bound), t=0.7)
        self.until_phrase("անսահմանափակ աճում է", 1.9)
        for k, v in dict(c=1.0, rad=0.70, th=0.375).items():                  # straight towards i
            getattr(z.k, k).set_value(v)

        def size():
            x, y = g.place(z)
            return 1 / abs(1 + complex(x, y) ** 2)
        left = self.new(col(tex("|f(z)|=", 46, RED), -1.72))
        number = live(size, left.get_right()[0] + 0.15, -1.72, 1, 46, RED)
        self.go(on(z, self.z_name, left, number), t=0.4)
        self.go({z.k.rad: R2 - 0.0012}, {self.z_name.op: win(0.0, 0.5, 0.7), self.sing[0].k.big: win(1.0, 0.6, 1.0)}, t=2.2, rate=ease_in_out_sine)
        grows = self.new(left_at(tex(r"\to\infty", 46, RED), left.get_right()[0] + 1.80, -1.72))
        self.go(on(grows), {self.sing[0].k.big: 0.0}, t=0.5)
        self.until_phrase("Ուրեմն շառավիղը")
        no = self.new(cross_at(*g.at(1 + rho * math.cos(TAU * 0.09), -rho * math.sin(TAU * 0.09)), 0.22))
        core = col(tex(r"R=\sqrt2", 52, BLUE), -2.60, dx=0.16)
        sure = self.new(core, around(core, 0.18, color=BLUE))
        self.go(on(no, sure), t=0.6)
        self.finish_beat(hold=1.0)
        self.go(off(no, self.outer, far, ray, name, z), t=0.5)

    def b_breathe(self):
        f, g = self.field, self.plane
        self.beat("breathe")
        keep = (*self.plane_parts, self.bell, *self.plot, self.ticks["low"], self.ticks["plane"], self.disc, self.shadow, self.centre, self.x0)
        self.until_phrase("Հիմա երկուսը")
        near = self.new(col(tex(r"2-1<\sqrt2", 44), 2.25))
        self.wipe(on(near, self.two), keep=keep, t=0.7)
        self.go(self.ripple(g.at(2, 0)), t=0.6)
        self.until_phrase("Այնտեղ, որտեղ")
        xs = (2.95, 4.72, 6.22)
        head = self.new(label(W["centre"], 22, MUTED).move_to([xs[0], 1.40, 0]), label(W["degree"], 22, MUTED).move_to([xs[1], 1.40, 0]), tex("P_n(2)", 32, ORANGE).move_to([xs[2], 1.40, 0]))
        table = [self.new(*[tex(s, 38, k).move_to([x, y, 0]) for s, k, x in zip(r, (INK, INK, ORANGE), xs)]) for r, y in
                 ((("0", "6", "-51"), 0.78), (("1", "6", r"0{,}1875"), 0.10), (("1", "14", r"\approx0{,}199"), -0.52), (("1", "22", r"\approx0{,}200"), -1.14))]
        line = self.new(path_mob(strokes([[2.4, 0.44]], [[6.9, 0.44]]), MUTED, 2.0))
        true = self.new(tex(r"f(2)=\tfrac15", 38, BLUE).move_to([5.85, -1.92, 0]))
        value = f.dot(lambda v: (2, float(bell_at(1, 14)(2))), ORANGE, 0.09)
        self.go(on(head, table[0], line), t=0.6)
        self.until_phrase("նոր բազմանդամները")
        self.go(on(table[1], self.moved, value), t=0.6)
        self.go(on(table[2], table[3], true), t=0.7)
        self.until_phrase("Սահեցնենք կենտրոնն")
        self.same_scale()
        g.reach = (0.0, 1.0)                                                   # from here on the radius is the distance to i
        law = self.new(col(tex(r"R=\sqrt{1+x_0^2}", 52, BLUE), 1.70))
        now = [self.new(col(tex("x_0=", 42), 0.55)), self.new(col(tex("R=", 42, BLUE), -0.20))]
        x = now[0].get_right()[0] + 0.15
        c, r = live(lambda: g.get("c"), x, 0.55, 2, 42), live(g.radius, x, -0.20, 2, 42, BLUE)
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (near, head, *table, line, true, value)}, {self.moved.op: win(0.0, 0.3, 1.0), self.sum.op: win(1.0, 0.0, 0.7)},
                {m.op: win(1.0, 0.4, 1.0) for m in (law, *now, c, r)}, t=0.7)
        self.allow_overlap(*self.sing_names, self.ticks["plane"], self.x0, beat=True)      # the edge of the disc passes over them
        total = self._beat_end - self.renderer.time + 0.9
        self.go({g.t.c: -0.6}, {m.k.big: win(0.7, 0.5, 0.9) for m in self.sing}, t=0.58 * total, rate=ease_in_out_sine)
        self.go({g.t.c: 0.0}, {m.k.big: 0.0 for m in self.sing}, t=0.42 * total, rate=ease_in_out_sine)
        self.finish_beat(allow=1.0)

    # ================================================================ the final task

    def b_task_ask(self):
        f, g, x = self.field, self.plane, COL + 0.1
        self.beat("task_ask")
        self.until_phrase("Վերջին խնդիրը")
        self.wipe(t=0.5)
        g.reach = None
        g.jump(**TASK, open=0.0, c=0.0, r=0.0)
        f.jump(g.graph_view(g.get("oy"), *TASK_UP))
        self.card = self.new(bracket(*CARD))
        head = self.new(left_at(label(W["last"], 30), x, 2.15))
        self.go({m.op: win(1.0, 0.0, 0.3) for m in (*self.plot, self.ticks["task"])}, on(self.card, head), self.draw_in(self.hill), t=1.2)
        self.until_phrase("հայտարարը՝ իքս հանած")
        law = self.new(tex(r"f(x)=\frac{1}{(x-1)^2+4}", 50, BLUE).move_to([-3.2, -1.05, 0]))
        self.go(on(law), t=0.7)
        root = self.new(label(W["zero_at"], 25, MUTED).move_to([-3.2, -2.12, 0]), tex(r"(z-1)^2=-4", 46).move_to([-3.2, -2.72, 0]))
        self.go(on(root), t=0.7)
        self.until_phrase("Կենտրոնը զրոն է")
        start = self.new(left_at(tex("x_0=0", 42), x, 1.35))
        self.go(on(self.centre, start), self.ripple(g.at(0, 0)), t=0.7)
        self.until_phrase("Գտեք զուգամիտության")
        ask = self.new(left_at(tex(r"R=\ ?", 50), x, 0.55))
        self.go(on(ask), t=0.6)
        self.until_phrase("Երկուսը և երկուսուկեսը")
        self.points = [g.witness(2), g.witness(2.5)]
        self.point_names = [self.new(tex(s, 32), place=g.spot(q, 0, dx, 0.36)) for q, s, dx in ((2, "2", -0.06), (2.5, r"2{,}5", 0.14))]
        both = self.new(left_at(parts((r"2,\quad2{,}5:", INK), size=42), x, -0.42), left_at(label(W["inside_q"], 27), x, -1.08))
        self.go(off(self.ticks["task"]), on(*self.points, *self.point_names, both), t=0.7)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["solve"])
        self.go(on(stop), t=0.5)
        self.think(THINK["task_ask"])
        self.task = (stop, head, ask, both, start, law, root)

    def b_task_answer(self):
        f, g, x = self.field, self.plane, COL + 0.1
        stop, head, ask, both, start, law, root = self.task
        self.beat("task_answer")
        self.until_phrase("Շառավիղն արմատ")
        core = left_at(tex(r"R=\sqrt5", 52, BLUE), x + 0.1, 2.05)
        found = self.new(core, around(core, 0.16, color=BLUE))
        self.go(off(stop, ask, head, both, start), on(found), t=0.6)
        self.until_phrase("երկուսը ներսում է")
        between = self.new(left_at(tex(r"2<\sqrt5<2{,}5", 46), x, 1.05))
        marks = self.new(check_at(x + 0.13, 0.42, 36), cross_at(x + 2.16, 0.42, 0.13, 5))
        self.go(on(between, marks), t=0.7)
        self.until_phrase("Եզակի կետերը", 1.1)
        self.go(off(law, root), t=0.35)
        self.go(on(self.line), t=0.05)
        self.go(f.to(g.graph_view(TASK_LOW, *TASK_UP)), {self.ticks["task"].op: win(1.0, 0.6, 1.0)}, t=0.9, rate=ease_in_out_sine)
        self.go(on(self.grid, self.names), g.to(open=1.0), t=1.0, rate=ease_in_out_sine)
        poles = [g.dot(lambda v, q=q: (1, q), RED, 0.10) for q in (2, -2)]
        names = [self.new(tex(s, 34, RED), place=g.spot(1, q, 0.44, 0.15 * q)) for s, q in (("1+2i", 2), ("1-2i", -2))]
        across = g.seg(lambda v: ((0, 0), (1, 0)), INK, 4.5, 0.4)
        ups = [g.seg(lambda v, q=q: ((1, 0), (1, q)), INK, 4.5, 0.4) for q in (2, -2)]
        self.until_time(self.due("մեկ քայլ աջ են", 0.1))
        self.go(self.draw_in(across), t=0.6)
        self.until_phrase("երկու քայլ վերև")
        roots = self.new(left_at(parts((r"z=1\pm2i", RED), size=44), x, -0.42), left_at(tex("1^2+2^2=5", 44), x, -1.12))
        self.go(self.draw_in(ups[0]), self.draw_in(ups[1]), {m.op: win(1.0, 0.7, 1.0) for m in (*poles, *names)}, on(roots), t=0.9)
        for k, v in dict(fill=1.0, edge=1.0, dash=0.0, lit=0.0).items():
            getattr(self.disc.k, k).set_value(v)
        for k, v in dict(fall=0.0, low=0.0, hollow=1.0, lit=0.0).items():
            getattr(self.shadow.k, k).set_value(v)
        g.jump(r=0.0)
        self.go(on(self.disc, self.shadow), g.to(r=R5), t=1.2, rate=ease_in_out_sine)
        self.until_phrase("Ով ստացավ երկու")
        wrong = g.dot(lambda v: (0, 2), MUTED, 0.09, glow=0.2)
        no = self.new(cross_at(0, 0, 0.15, 5), place=g.spot(0, 2, -0.42, 0.0))
        self.go(on(wrong, no), {self.shadow.k.fall: 1.0, self.shadow.k.low: 1.0}, {across.k.lit: 1.2}, t=0.7)
        self.go({across.k.lit: 0.0}, t=0.6)
        self.until_phrase("միայն առանցքին", 1.0)
        self.go({self.hill.k.lit: 0.9, self.line.k.lit: 1.0}, {m.k.big: 1.0 for m in poles}, t=0.8)
        self.go({self.hill.k.lit: 0.0, self.line.k.lit: 0.0}, {m.k.big: 0.0 for m in poles}, t=0.8)
        self.finish_beat()

    # ================================================================ takeaway and the open question

    def b_takeaway(self):
        g, x = self.plane, -6.35
        self.beat("takeaway")
        self.wipe(t=0.5)
        g.reach = None
        g.jump(**SMALL, open=1.0, c=0.0, r=1.0)
        self.shadow.k.fall.set_value(0.0)
        self.shadow.k.low.set_value(0.0)
        card = self.new(frame(-6.75, 3.05, -3.35, 3.45))
        one = self.new(left_at(words(W["take_1"], 27), x, 2.95), left_at(parts((r"P_n(x)\to f(x)\iff", INK), (r"r_n(x)\to0", RED), size=40), x, 2.25))
        two = self.new(left_at(label(W["take_2"], 27), x, 1.28), left_at(tex("|x-x_0|<R", 38, BLUE), x, 0.62), left_at(label(W["converges"], 24), x + 2.25, 0.62),
                       left_at(tex("|x-x_0|>R", 38), x, 0.02), left_at(label(W["diverges"], 24), x + 2.25, 0.02), left_at(label(W["take_ends"], 24, MUTED), x, -0.56))
        top = left_at(label(W["take_3"], 27), x + 0.05, -1.35)
        three = self.new(top, left_at(tex(r"f=\frac{p}{q},\ \ q(x_0)\ne0", 38), top.get_right()[0] + 0.3, -1.35),
                         left_at(parts((r"R=\min\{|a-x_0|:\ ", INK), ("q(a)=0", RED), (r"\}", INK), size=42), x + 0.05, -2.10),
                         left_at(words(W["take_far"], 23), x + 0.05, -2.70), frame(x - 0.17, 2.85, -3.05, -0.92))
        self.until_phrase("Ողորկությունը բավական չէ")
        self.go(on(card, one), t=0.7)
        self.until_phrase("Աստիճանային շարքը")
        small = (self.grid, self.line, self.disc, self.shadow, self.centre)
        self.go(on(two), on(*small), t=0.7)
        self.beat_of(self.disc.k.lit, 1.4)
        self.until_phrase("բաց միջակայքը")
        self.beat_of(self.shadow.k.lit, 1.4)
        self.until_phrase("Երկու բազմանդամի")
        self.go(on(three), t=0.7)
        const = self.new(lines(W["take_const"], 24, MUTED, step=0.5).move_to([5.05, -2.45, 0]))
        self.go(on(const), t=0.6)
        self.until_phrase("հեռավորությունն է մոտակա")
        spokes = [g.seg(lambda v, q=q: ((0, 0), (0, q)), INK, 4.0, 0.4) for q in (1, -1)]
        self.go(self.draw_in(spokes[0]), self.draw_in(spokes[1]), {m.op: win(1.0, 0.6, 1.0) for m in (*self.sing, *self.sing_names)}, t=1.1)
        self.until_phrase("նույնիսկ եթե այն")
        self.go({m.k.big: 1.0 for m in self.sing}, t=0.8)
        self.go({m.k.big: 0.0 for m in self.sing}, t=0.8)
        self.finish_beat()
        self.takeaway = (card, one, two, three)

    def b_closing(self):
        f = self.field
        self.beat("closing")
        self.until_phrase("Մի հարց տանը մտածելու համար")
        # the takeaway card stays until the last frame: small, but every line at size 20 or more
        x0, x = -6.85, -6.62
        rows = (left_at(parts((r"P_n(x)\to f(x)\iff", INK), (r"r_n(x)\to0", RED), size=30), x, 1.42),
                left_at(tex("|x-x_0|<R", 30, BLUE), x, 0.62), left_at(label(W["converges"], 20), x + 1.86, 0.62),
                left_at(tex("|x-x_0|>R", 30), x, 0.12), left_at(label(W["diverges"], 20), x + 1.86, 0.12), left_at(label(W["take_ends"], 20, MUTED), x, -0.36),
                left_at(tex(r"f=\frac{p}{q},\ \ q(x_0)\ne0,", 30), x, -1.14), left_at(label(W["irreducible"], 20), x + 2.75, -1.14), left_at(parts((r"R=\min\{|a-x_0|:\ ", INK), ("q(a)=0", RED), (r"\}", INK), size=30), x, -1.76))
        small = self.new(frame(x0, -1.05, -2.20, 1.86), *rows)
        gone = [m for m in self.shown() if m not in self.takeaway]
        self.go(off(*gone), t=0.4)
        s, middle, to = 0.53, np.array([-1.85, 0.05, 0]), np.array([0.5 * (x0 - 1.05), -0.17, 0])
        for m in self.takeaway:
            m.clear_updaters()
        self.play(*[m.animate.scale(s, about_point=middle).shift(to - middle).set_opacity(0) for m in self.takeaway], run_time=0.9)
        self.remove(*self.takeaway)
        self.go(on(small), t=0.4)
        x = -0.75
        home = self.new(left_at(fit(label(W["home"], 33), 7.4), x, 3.05))
        self.go(on(home), t=0.6)
        self.until_phrase("Այս կոտորակի համարիչն")
        law = self.new(left_at(tex(r"f(x)=\frac{x}{e^x-1},\ \ x\ne0", 48, BLUE), x, 2.08))
        self.go(on(law), t=0.7)
        f.jump(END)
        self.until_phrase("Զրո կետում վերցնում")
        at_0 = self.new(left_at(tex("f(0)=1", 48, BLUE), 4.55, 2.08))
        self.go(on(at_0), t=0.5)
        self.go(on(*self.plot, self.ticks["end"]), self.draw_in(self.last), t=1.3)
        self.until_phrase("ամենուրեք ողորկ է")
        self.beat_of(self.last.k.lit, 1.2)
        self.until_phrase("Որքա՞ն է նրա շարքի")
        ask = self.new(left_at(tex(r"x_0=0,\qquad R=\ ?", 52), x, 1.02))
        self.go(on(ask), t=0.7)
        self.go(*self.swell(ask, s=1.08), t=1.0)
        say = self.new(left_at(label(W["comments"], 24, MUTED), x, -3.35))
        self.go(on(say), t=0.6)
        self.finish_beat(hold=2.0)
