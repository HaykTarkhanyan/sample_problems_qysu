"""A polynomial that hugs the graph: Taylor's formula, for students who work along (script: math_analysis/active_videos/taylor/PLAN.md,
version 2; narration/ma_taylor.hy.json, 21 beats, five stops).

sin 1 with + and x only; which parabola hugs the cosine (stop); where the coefficients come from; Peano; P_3 of the sine (stop); the
polynomials hug one wave after another; Lagrange's bound; the degree for a millionth (stop); sin 3 from pi; the logarithm beyond 1
(stop); a function whose polynomials are all zero; cos(1/5) (stop); takeaway; a question for the comments.

Steps (from animations/; PY = the main checkout's .venv python, every run through tools/non_essential/with_lock.py):
    PY tools/non_essential/check_anchors.py scenes/ma_taylor_narrated.py narration/ma_taylor.hy.json
    PY tools/non_essential/draft_narration.py narration/ma_taylor.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/ma_taylor_narrated.py MaTaylorNarrated
    NARRATION_DRAFT=1 MA_FROM=sin_run MA_TO=sin_run PY tools/render_check.py scenes/ma_taylor_narrated.py MaTaylorNarrated
MA_FROM / MA_TO show only those beats (without sound); the beats before them run with skipped animations, so every beat finds the picture
it needs. The whole video is rendered on Google Cloud (cloud/README.md); about 9 min of video. The drawing layer is ma_taylor_stage.py.
"""
import math
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_taylor_stage import (  # noqa: E402
    BLUE, INK, MUTED, ORANGE, RED, RIGHT, Field, Row, TaylorBase, VGroup, around, arrow, bracket, calculator, check_at, corners, cross_at, discs,
    ease_in_out_sine, fit, frame, growing_bars, label, left_at, linear, lines, live, off, on, parts, path_mob, plate, pulse, squish_rate_func,
    strokes, tex, there_and_back, win, words,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": "Բազմանդամ, որը գրկում է գրաֆիկը",
    "radian": "1 ռադիան", "error": "սխալանքը",
    # the stops
    "choose": "Դադար տվեք և ընտրեք", "compute": "Դադար տվեք և հաշվեք", "think": "Դադար տվեք և մտածեք",
    "hug_q": ("Ո՞ր պարաբոլն է զրոյի մոտ", "գրկում գրաֆիկը"),
    # the coefficients
    "lower": "ավելի ցածր աստիճանները", "higher": "ավելի բարձր աստիճանները", "taylor": "Թեյլորի բազմանդամ",
    # Peano, Lagrange
    "peano": "Պեանո", "n_fixed": "$n$-ը ֆիքսված է",
    "peano_if": ("Թեորեմ 6.1՝ զրո կետում գոյություն ունեն", "մինչև $n$-րդ կարգի ածանցյալներ"),
    "remainder": "մնացորդային անդամ", "lagrange": "Լագրանժի տեսքը",
    "lagrange_if": ("$0$-ից $x$ հատվածը պարունակող", "շրջակայքում $f$-ն ունի մինչև", "$(n+1)$-րդ կարգի ածանցյալներ"),
    "there_is": "գոյություն ունի $c$",
    # the degree for a millionth
    "odd": "$n$-ը կենտ է", "factorials": "սինուսի ֆակտորիալները", "no_guarantee": "չի երաշխավորում",
    # find the slip
    "slip": "Գտեք սխալը",
    "claim_1": "Հայտարարներն աճում են", "claim_2": "Անդամները փոքրանում են", "claim_3": "Որքան շատ անդամ, այնքան լավ",
    # a function whose polynomials are all zero
    "proof": "Ապացույցը՝ Մուսոյան, 9.5.2", "x_fixed": "$x$-ը ֆիքսված է, $n\\to\\infty$",
    # the final task
    "last": "Վերջին խնդիրը", "smallest": "ամենափոքր աստիճանը՝", "cos_derivatives": "կոսինուսի ածանցյալները զրո կետում",
    # takeaway and closing
    "take_1": "Մինչև $n$-րդ կարգի ածանցյալները համընկնում են", "take_2": "Պեանո՝ կետի մոտ",
    "take_3": "Լագրանժ՝ վերին եզր, ընտրում ենք աստիճանը", "take_4": "Ֆիքսված $x$-ի համար՝",
    "home": "Մի հարց տանը մտածելու համար", "home_q": ("Ո՞ր $x$-երի համար է $P_n(x)\\to f(x)$", "Գրաֆիկը զգուշացնո՞ւմ է"),
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
}

BEATS = ["hook", "hug_ask", "hug_answer", "why", "factorial", "peano", "sin_ask", "sin_answer", "sin_run", "lagrange", "lagrange_sin",
         "degree_ask", "degree_answer", "shift", "slip_ask", "slip_why", "flat", "task_ask", "task_answer", "takeaway", "closing"]
THINK = {"hug_ask": 6, "sin_ask": 8, "degree_ask": 8, "slip_ask": 8, "task_ask": 8}          # seconds, PLAN.md

# ---------------------------------------------------------------- functions (numbers: math_analysis/active_videos/taylor/check_numbers.py)
PI = math.pi
DEGREES = (1, 3, 5, 7, 9, 11, 13)


def sin_poly(n):
    return lambda x: sum((-1) ** (k // 2) * x**k / math.factorial(k) for k in range(1, n + 1, 2))


def log_poly(n):
    return lambda x: sum((-1) ** (k + 1) * x**k / k for k in range(1, n + 1))


def flat_f(x):
    """e^(-1/x^2), and 0 at 0."""
    x = np.asarray(x, float)
    near = np.abs(x) < 1e-3
    return np.where(near, 0.0, np.exp(-1 / np.where(near, 1.0, x) ** 2))


def parabola(a):
    return lambda x: 1 - a * x**2


ANY = 0.7                                                                     # cos(x - 0,7) stands for "any function"


def any_poly(n):
    c, s = math.cos(ANY), math.sin(ANY)
    return lambda x: sum(a * x**k / math.factorial(k) for k, a in enumerate((c, s, -c, -s)[:n + 1]))


def reach(p, tol=0.1):
    """The first x > 0 where p is more than tol away from the sine (a grid of 0,0001): the place of the flag."""
    x = np.arange(0, 7, 1e-4)
    return float(x[np.argmax(np.abs(p(x) - np.sin(x)) > tol)])


SIN = [sin_poly(n) for n in DEGREES]
LOG = [log_poly(n) for n in (5, 10, 20)]
FLAGS = [reach(p) for p in SIN]
assert [round(v, 2) for v in FLAGS] == [0.85, 1.67, 2.46, 3.24, 4.02, 4.79, 5.55]
TERMS = [1.5**k / k for k in range(3, 21)]                                    # sizes of the terms of the logarithm at 1,5
VALUES = [float(log_poly(n)(1.5)) for n in range(1, 13)]                      # and the values of its first twelve polynomials there

# ---------------------------------------------------------------- the windows of the one plot: left, right, low, high, xa, xb, ya, yb
LEFT_BOX = (-6.5, 1.4, -2.75, 2.45)
HOOK = (-2.4, 6.5, -2.75, 0.9, -3.3, 3.3, -1.35, 1.35)
NEAR = (*LEFT_BOX, -2.2, 2.2, -1.45, 1.45)                                    # the cosine near 0
CLOSE = (*LEFT_BOX, -1.2, 1.2, -0.30, 1.28)
HALF = (*LEFT_BOX, -0.35, 3.65, -1.28, 1.35)                                  # the sine beside a column of formulas
WIDE = (-6.6, 6.6, -2.75, 2.45, -7, 7, -2.5, 2.5)                             # the sine over the whole width
SHIFT = (*LEFT_BOX, -0.6, 5.0, -1.75, 1.94)
LOGS = (*LEFT_BOX, -1.15, 2.55, -2.7, 2.0)
JUMPS = (*LEFT_BOX, -0.5, 14.2, -6.4, 6.4)                                    # n and P_n(1,5)
FLAT = (*LEFT_BOX, -2.2, 2.2, -0.45, 1.25)
TASK = (-6.5, 1.4, -0.45, 2.45, -2.2, 2.2, -0.35, 1.27)
END = (0.4, 6.4, -2.35, 0.05, -3.2, 3.2, -0.22, 1.2)

COL = 2.30                                                                    # left edge of the right column
CARD = (2.05, -2.80, 2.60)                                                    # the bracket beside every task: x, low, high
LENS_AT = (-2.2, -1.78)


def col(mob, y, dx=0.0, width=4.45):
    """Into the right column, its left edge on the edge of the column, never wider than the column."""
    return left_at(fit(mob, width - dx), COL + dx, y)


def side_by_side(*mobs, buff=0.2):
    return VGroup(*mobs).arrange(RIGHT, buff=buff)


class MaTaylorNarrated(TaylorBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_taylor"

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
        """The one plot and everything that lives in it; it stays invisible in the scene until it is needed."""
        f = self.field = Field(HOOK)
        self.axes_, self.x_name = f.axes(), f.name_x()
        top = (1, "1", -0.02, 0.28)                                               # the cosine passes through (0, 1): its number stands above it
        self.ticks = {
            "hook": f.ticks(((0, "0", 0.17, 0.0), 1)),
            "any": f.ticks((-2, (-1, "-1", 0.42, 0.0), (0, "0", -0.17, 0.0), 1, (2, "2", 0.24, 0.0)), (top, -1)),
            "near": f.ticks(((-2, "-2", 0.03, 0.0), (-1, "-1", 0.30, 0.0), (0, "0", -0.17, 0.0), (1, "1", -0.18, 0.0), (2, "2", -0.03, 0.0)), (top, -1)),
            "jumps": f.ticks((1, 5, 11), (5, -5)),
            "close": f.ticks(((0, "0", -0.17, 0.0), (0.5, r"\tfrac12", 0.0, -0.06), (1, "1", -0.18, 0.0)), (top,)),
            "peano": f.ticks((-1, (0, "0", -0.17, 0.0), 1), (top,)),
            "half": f.ticks(((0, "0", 0.17, 0.0), 1, 2, 3), (1, -1)),
            "wide": f.ticks(((0, "0", 0.17, 0.0), 1, 5), (1, -1), bare=[v for v in range(-6, 7) if v not in (0, 1, 5)]),
            "shift": f.ticks(((0, "0", 0.17, 0.0), 1, 2, (3, "3", -0.10, 0.0), (PI, r"\pi", 0.18, 0.62), 4), (1, -1)),
            "log": f.ticks(((0, "0", -0.17, 0.0), (1, "1", -0.16, 0.0), (1.5, r"1{,}5", 0.0, 0.0), 2), (1, -1, -2)),
            "flat": f.ticks((-2, -1, (0, "0", -0.17, 0.0), 1, 2), (1,)),
            "task": f.ticks((-2, -1, (0, "0", -0.17, 0.0), (0.2, r"\tfrac15", 0.0, -0.06), 1, 2), (top,)),
            "end": f.ticks(((0, "0", -0.17, 0.0),)),
        }
        # the functions, BLUE and thick; a polynomial lies on them as a thinner ORANGE line, so that both are seen
        self.wave = f.curve(lambda x, v: np.cos(x - v.phase), BLUE, 7.0, phase=PI / 2)       # phase 0: cosine, pi/2: sine
        self.whole = f.curve(lambda x, v: np.sin(x), BLUE, 8.0, 1.3, lo=-PI, hi=PI)           # one whole wave, lit
        self.slide = f.curve(lambda x, v: np.cos(x - v.phase), BLUE, 3.4, 0.25, lo=0.0, phase=PI / 2)      # the derivatives of the sine, one after the other
        self.log = f.curve(lambda x, v: np.log1p(x), BLUE, 7.0, lo=-0.9995)
        self.flat = f.curve(lambda x, v: flat_f(x), BLUE, 7.0)
        self.bell = f.curve(lambda x, v: 1 / (1 + x**2), BLUE, 6.0)
        self.first, self.third = (f.curve(lambda x, v, a=a: 1 - a * x**2, MUTED, 3.4, 0.0, root=0) for a in (1, 0.25))
        self.second = f.running([parabola(0.5)], width=3.8)
        self.any = f.running([any_poly(2), any_poly(3)], width=3.8)           # of "any function" in factorial
        self.ghosts = [f.ghost(p) for p in SIN[:-1]]
        self.poly = f.running(SIN, width=4.0)
        self.log_ghosts = [f.ghost(p) for p in LOG[:-1]]
        self.logs = f.running(LOG, width=4.0)
        self.tangent = f.running([lambda x: PI - x], root=PI, width=4.0)
        self.zero = f.running([lambda x: 0.0 * x], width=4.0)
        self.flag, self.places = f.flag(FLAGS[0]), f.places(FLAGS[:-1])
        self.start = f.dot(lambda v: (v.x, 0), INK, 0.075, glow=0.5, x=0.0)                   # the start point x0
        self.lens = f.lens(1.0, np.sin, SIN[1], LENS_AT)
        self.layers(self.axes_, self.x_name, *self.ticks.values(), self.places, *self.ghosts, *self.log_ghosts, self.slide, self.wave, self.whole, self.log,
                    self.flat, self.bell, self.first, self.third, self.second, self.any, self.poly, self.logs, self.tangent, self.zero, self.flag,
                    self.start, self.lens)
        # the running polynomial as a formula, always at the same place
        self.row_cos = Row((2,), "(x)=", ("1", r"-\frac{x^2}{2}"))
        self.row_any = Row((2, 3), "(x)=", ("a_0", "+a_1x", "+a_2x^2", "+a_3x^3"))
        self.row_sin = Row(DEGREES, "(x)=", ("x", *(("-" if (n // 2) % 2 else "+") + rf"\frac{{x^{{{n}}}}}{{{n}!}}" for n in DEGREES[1:])))
        self.row_nine = Row((9,), "(1)=", ("1", r"-\frac{1}{3!}", r"+\frac{1}{5!}", r"-\frac{1}{7!}", r"+\frac{1}{9!}"))
        self.row_log = Row((4, 5, 10, 20), "(x)=", ("x", r"-\frac{x^2}{2}", r"+\frac{x^3}{3}", r"-\frac{x^4}{4}", r"+\dots"))
        self.row_zero = Row(("n", 1, 10, 100), "(x)=", ("0",))
        # the point 5/6 and what belongs to it: in sin_answer, lagrange and lagrange_sin
        self.dot_56 = f.dot(lambda v: (1, 5 / 6), INK, 0.085)
        self.name_56 = self.new(tex(r"\frac56", 36, ORANGE), place=f.spot(1, 5 / 6, -0.45, 0.42))
        self.in_lens = self.new(tex(r"\sin1", 34, BLUE).move_to([-3.62, -1.42, 0]), tex(r"\frac56", 34, ORANGE).move_to([-3.5, -2.15, 0]))
        self.unknown = self.new(tex("?", 40, RED).move_to([LENS_AT[0] + 0.32, LENS_AT[1] + 0.16, 0]))

    @property
    def plot(self):
        return self.axes_, self.x_name

    WAVE = {"hook": PI / 2, "hug_ask": 0, "hug_answer": 0, "why": 0, "factorial": ANY, "peano": 0, "sin_ask": PI / 2, "sin_answer": PI / 2,
            "sin_run": PI / 2, "lagrange": PI / 2, "lagrange_sin": PI / 2, "shift": PI / 2, "task_answer": 0}

    def finish_beat(self, hold=0.0):
        """At the end of every beat that shows the wave it is the right function: cosine (0), sine (pi/2) or the shifted one."""
        if self.wave.op.get_value() > 0.5:
            have, want = self.wave.k.phase.get_value(), self.WAVE[self._key]
            assert abs(have - want) < 1e-6, f"{self._key}: the curve is cos(x - {have:.3f}), not cos(x - {want:.3f})"
        super().finish_beat(hold)

    def draw_in(self, curve, a=1.0):
        """Targets that draw a curve from its start."""
        curve.k.u.set_value(0.0)
        return {curve.op: win(a, 0.0, 0.08), curve.k.u: 1.0}

    # ================================================================ the question

    def b_hook(self):
        case, keys, two, (cx, cy) = calculator(-4.75, -0.15)
        for m in (case, keys, *two):                                          # something is there from the first frame
            m.op.set_value(1.0)
            m.follow()
            self.add(m)
        shows = self.new(tex(r"\sin 1=\ ?", 42).move_to([cx, cy + 0.17, 0]))
        unit = self.new(label(W["radian"], 22, MUTED).move_to([cx, cy - 0.33, 0]))
        x0 = -2.30
        need = self.new(left_at(side_by_side(label(W["error"], 28), tex(r"<\frac{1}{1\,000\,000}", 38, RED)), x0, 3.0))
        items = [("a_0", ORANGE)]
        for k in (1, 2, 3):
            items += [("+", INK), (f"a_{k}", ORANGE)] + [(r"\cdot", INK), ("x", ORANGE)] * k
        total = left_at(parts(*items, size=42), x0, 1.75)                     # written out: nothing but + and x
        kinds = [t for t, _ in items]
        letters = self.new(*[m for m, t in zip(total, kinds) if t == "x"])
        signs = self.new(*[m for m, t in zip(total, kinds) if t in ("+", r"\cdot")])
        coefficients = [self.new(m) for m, t in zip(total, kinds) if t[0] == "a"]
        marks = [self.new(tex("?", 46, ORANGE).move_to(m)) for m in coefficients]

        big, here, there = 1.18, np.array([-4.75, -0.15, 0.0]), np.array([0.0, -0.35, 0.0])      # it starts large in the middle
        machine = (case, keys, *two, shows, unit)
        for m in machine:
            m.scale(big, about_point=here).shift(there - here)
        title = self.new(label(W["title"], 38).move_to([0, 3.35, 0]))
        title.op.set_value(1.0)
        title.follow()
        self.add(title)
        self.beat("hook")
        self.until_phrase("Պատկերացրեք")
        self.wait(1.2)
        self.go({keys.op: 0.18}, t=1.0)
        self.go(*self.swell(*two, s=1.2), t=1.1)
        self.until_phrase("սինուս մեկը")
        self.go(on(shows, unit), t=0.6)
        self.until_phrase("մեկ միլիոներորդի")
        self.go({title.op: win(0.0, 0.0, 0.3), need.op: win(1.0, 0.6, 1.0)}, *[m.animate.scale(1 / big, about_point=there).shift(here - there) for m in machine], t=1.2)
        self.until_phrase("հաշվվում են բազմանդամները")
        self.go(on(letters, signs, *coefficients), t=0.8)
        self.go(*self.swell(signs, *two, s=1.12), t=1.0)
        self.until_phrase("սինուսը փոխարինենք")
        self.go({m.op: win(1.0, 0.0, 0.3) for m in (*self.plot, self.ticks["hook"])}, self.draw_in(self.wave), t=1.8)
        self.until_phrase("ո՞ր մեկով")
        self.go(off(*coefficients), on(*marks), t=0.5)
        self.until_phrase("որտեղի՞ց իմանանք")
        f = self.field
        dot, guide = f.dot(lambda v: (1, math.sin(1)), INK), f.guide(1, math.sin(1))
        what = self.new(tex("?", 56, RED), place=f.spot(1, math.sin(1), 0.0, 0.50))
        self.go(on(guide, dot, what), t=0.6)
        self.go(*self.swell(what, s=1.25), t=1.0)
        self.until_phrase("սխալանքը փոքր է")
        self.go(*self.swell(need, s=1.16), t=1.1)
        self.until_phrase("ճիշտ պատասխանը")
        self.go({dot.k.big: pulse(), self.wave.k.lit: pulse(0.6)}, *self.swell(shows, what, s=1.2), t=1.3)
        self.finish_beat()

    # ================================================================ which parabola

    OPTION_Y = (1.08, 0.02, -1.04)

    def b_hug_ask(self):
        f = self.field
        self.beat("hug_ask")
        self.until_phrase("Սկսենք կոսինուսից")
        self.go({m.op: 0.0 for m in self.shown() if m not in (self.wave, *self.plot)}, t=0.45)
        self.go(on(self.ticks["near"]), f.to(NEAR), {self.wave.k.phase: 0.0}, t=1.1)       # the sine slides into the cosine
        self.until_phrase("Գագաթի մոտ")
        x, y = f.at(0, 1)
        ring = self.new(path_mob(discs(x, y, 0.46), INK, 3.2))
        self.go(on(ring), t=0.5)
        self.go(*self.swell(ring, s=1.15), t=0.9)
        self.until_phrase("Ո՞ր պարաբոլն է")
        self.card = self.new(bracket(*CARD))
        self.question = self.new(left_at(fit(lines(W["hug_q"], 27), 4.25), COL + 0.1, 2.0))
        self.go(on(self.card, self.question), t=0.6)
        self.until_phrase("զրոյի մոտ")
        a, b, y0 = float(f.X(-0.45)), float(f.X(0.45)), float(f.Y(0))
        near = self.new(path_mob(strokes([[a, y0], [a, y0 - 0.14], [b, y0 - 0.14]], [[b, y0], [a, y0 + 0.14], [b, y0 + 0.14]]), INK, 6))
        self.go(on(near), t=0.5)
        self.options = [self.new(plate(i + 1, COL + 0.4, y), left_at(tex(s, 38), COL + 0.95, y))
                        for i, (s, y) in enumerate(zip(("1-x^2", r"1-\frac{x^2}{2}", r"1-\frac{x^2}{4}"), self.OPTION_Y))]
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(self.options[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ մեկ")
        self.go(on(self.options[1]), t=0.5)
        self.until_phrase("Երրորդ՝ մեկ")
        self.go(on(self.options[2]), t=0.5)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["choose"])
        self.go(on(stop), t=0.5)
        self.think(THINK["hug_ask"])
        self.gone = (stop, ring, near)

    def b_hug_answer(self):
        f, y = self.field, self.OPTION_Y
        a, c = parabola(1), parabola(0.25)
        self.beat("hug_answer")
        self.until_phrase("Երկրորդը")
        right, yes = self.new(frame(COL + 0.05, 6.72, y[1] - 0.49, y[1] + 0.49)), self.new(check_at(6.42, y[1]))
        self.go(off(*self.gone), on(right, yes), self.draw_in(self.second), t=0.8)
        self.until_phrase("Առաջինը չափազանց")
        gap_1, gap_3 = f.gap(np.cos, a, 1.0), f.gap(np.cos, c, 1.5)
        tag_1, tag_3 = (self.new(plate(n, 0, 0, MUTED), place=f.spot(q, p(q), dx, dy))
                        for n, q, p, dx, dy in ((1, -1.42, a, -0.36, 0.0), (3, -1.75, c, -0.05, 0.40)))
        self.go(self.draw_in(self.first), {gap_1.op: win(1.0, 0.6, 1.0), tag_1.op: win(1.0, 0.6, 1.0)}, t=1.4)
        self.until_phrase("երրորդը՝ չափազանց")
        self.go(self.draw_in(self.third), {gap_3.op: win(1.0, 0.6, 1.0), tag_3.op: win(1.0, 0.6, 1.0)}, t=1.4)

        self.until_phrase("Երբ իքսը մեկ երկրորդ է")
        self.go(off(gap_1, gap_3, tag_1, tag_3, self.ticks["near"], self.question), on(self.ticks["close"]), f.to(CLOSE), t=1.5)
        half, dot = f.guide(0.5, 1.12), f.dot(lambda v: (v.x, math.cos(v.x)), INK, x=0.0)
        value = self.new(left_at(tex(r"\cos\tfrac12\approx0{,}8776", 40, BLUE), COL + 0.1, 2.0))
        self.go({dot.op: win(1.0, 0.0, 0.2), dot.k.x: win(0.5, 0.1, 0.8), half.op: win(1.0, 0.6, 1.0)}, t=0.8)      # the point walks to 1/2
        self.until_phrase("կոսինուսը մոտ")
        self.go({value.op: win(1.0, 0.0, 0.5), self.wave.k.lit: pulse(0.9)}, t=1.2)
        self.until_phrase("հարյուրերորդական")
        self.go(*self.swell(value, s=1.14, left=True), t=0.9)
        numbers = [self.new(left_at(tex(s, 40, k), COL + 2.75, q)) for s, k, q in ((r"0{,}75", INK, y[0]), (r"0{,}875", ORANGE, y[1]), (r"0{,}9375", INK, y[2]))]
        self.until_phrase("Երկրորդ պարաբոլը տալիս է")
        self.go({numbers[1].op: win(1.0, 0.0, 0.5), self.second.k.lit: pulse(0.9)}, t=1.1)
        self.until_phrase("գրեթե նույն թիվը")
        self.go(*self.swell(numbers[1], s=1.15), *self.swell(value, s=1.15, left=True), t=1.0)      # the two numbers together
        self.until_phrase("մյուսները՝ ոչ")
        gaps = f.gap(np.cos, a, 0.5), f.gap(np.cos, c, 0.5)
        self.go(on(numbers[0], numbers[2], *gaps), {dot.op: 0.0}, t=0.6)
        self.go({g.k.lit: pulse(0.8) for g in gaps}, *self.swell(numbers[0], numbers[2], s=1.15), t=0.9)
        self.finish_beat()

    def b_why(self):
        f = self.field
        self.beat("why")
        self.until_phrase("Ինչո՞ւ կեսը")
        self.wipe(self.row_cos.to(2, 2), on(self.ticks["near"]), on(self.first, self.third, a=0.6), f.to(NEAR),
                   keep=(self.wave, self.second, *self.plot), t=1.0)
        half = self.new(around(self.row_cos.t[1].submobjects[0][-1], 0.09, width=3))      # the 2 under the bar
        self.go(on(half), t=0.4)
        self.go(*self.swell(half, s=1.2), t=0.8)

        xs, ys = (3.32, 4.20, 5.20, 6.27), (2.1, 1.28, 0.60, -0.08, -0.76)
        colors = (BLUE, INK, ORANGE, INK)
        head = self.new(*[tex(s, 28, k).move_to([x, ys[0], 0]) for s, k, x in zip((r"\cos x", "1-x^2", r"1-\frac{x^2}{2}", r"1-\frac{x^2}{4}"), colors, xs)])
        names = [self.new(left_at(tex(s, 30, MUTED), 2.12, y)) for s, y in zip(("f(0)", "f'(0)", "f''(0)", "f'''(0)"), ys[1:])]
        cells = [[self.new(tex(s, 36, k).move_to([x, y, 0])) for s, k, x in zip(row, colors, xs)]
                 for row, y in zip((("1",) * 4, ("0",) * 4, ("-1", "-2", "-1", r"-\tfrac12"), ("0",)), ys[1:])]
        self.until_phrase("նույն արժեքը")
        touch = f.dot(lambda v: (0, 1), INK)
        self.go(on(touch, head, names[0], *cells[0]), t=0.7)
        self.until_phrase("հորիզոնական շոշափողը")
        level = f.seg(lambda v: ((-1.25, 1), (1.25, 1)), INK, 3.4, dashed=True)
        self.go(self.draw_in(level), on(names[1], *cells[1]), t=0.9)
        self.until_phrase("երկրորդ ածանցյալը")
        self.go(on(names[2]), t=0.4)
        self.go(*self.swell(names[2], s=1.2), t=0.8)
        self.until_phrase("թե որքան կտրուկ")                                  # sharply, as the cosine, flat: one after the other
        self.go({self.first.op: pulse(1.0, 0.0, 0.45), self.first.k.lit: pulse(1.0, 0.0, 0.45), self.wave.k.lit: pulse(1.0, 0.27, 0.72),
                 self.third.op: pulse(1.0, 0.55, 1.0), self.third.k.lit: pulse(1.0, 0.55, 1.0)}, t=2.4)
        self.until_phrase("Կոսինուսինը")
        self.go({cells[2][0].op: win(1.0, 0.0, 0.4), self.wave.k.lit: pulse(0.9)}, t=1.2)
        self.until_phrase("իսկ իքս քառակուսունը")
        twice = self.new(col(tex("(x^2)''=2", 40), -1.85))
        self.go({twice.op: win(1.0, 0.0, 0.4), self.first.op: pulse(), self.first.k.lit: pulse()}, t=1.2)
        self.until_phrase("բաժանել երկուսի")
        a2 = self.new(col(tex(r"\Rightarrow\ a_2=-\frac{1}{2}", 40, ORANGE), -1.85, dx=2.05))
        yes = self.new(check_at(xs[2], ys[4] + 0.03, 34))
        self.go({m.op: win(1.0, 0.0, 0.5) for m in (*cells[2][1:], a2, yes)}, {self.second.k.lit: pulse(0.9)}, *self.swell(half, s=1.25), t=1.3)
        self.until_phrase("ընտրել էիք առաջինը")
        no = self.new(cross_at(xs[1], ys[4] + 0.03, 0.13, 5))
        self.go(on(no), {self.first.op: 1.0, self.first.k.lit: 0.5}, *self.swell(cells[2][1], s=1.3), t=0.9)
        self.finish_beat()
        self.table = (names[3], cells[3][0], (a2, yes, no, twice, half))

    def b_factorial(self):
        name, value, gone = self.table
        self.beat("factorial")
        self.until_phrase("երրորդ ածանցյալն էլ")
        a3 = self.new(col(tex("a_3=0", 40, ORANGE), -1.85))
        self.go({m.op: win(0.0, 0.0, 0.35) for m in gone}, {self.first.k.lit: 0.0, self.first.op: 0.6}, {name.op: win(1.0, 0.35, 0.7), value.op: win(1.0, 0.35, 0.7), a3.op: win(1.0, 0.65, 1.0)}, t=1.4)
        self.until_phrase("երրորդ աստիճանի անդամ", lead=0.9)
        row, p = self.row_any, self.any
        self.wipe(row.to(2, 3), on(self.ticks["any"]), {self.wave.k.phase: win(ANY, 0.3, 0.9)}, keep=(self.wave, *self.plot), t=1.2)      # now f is any function
        self.go(self.draw_in(p), t=0.7)
        agree = self.new(col(tex("P_3'''(0)=f'''(0)", 44), 0.35))
        self.go({p.k.d: 1.0}, row.to(3, 4), {agree.op: win(1.0, 0.4, 1.0)}, t=1.4, rate=ease_in_out_sine)
        self.go(*self.swell(row.t[3], s=1.25), t=0.7)

        y, steps = 1.15, (("x^3", -5.35), ("3x^2", -2.65), ("6x", 0.0), ("6", 2.2))
        chain = [self.new(tex(s, 56).move_to([x, y, 0])) for s, x in steps]
        arrows = [self.new(path_mob(arrow([a, y], [b, y], 0.2), MUTED, 4), tex(str(i + 1), 28, MUTED).move_to([(a + b) / 2, y + 0.32, 0]))
                  for i, (a, b) in enumerate(((-4.75, -3.45), (-1.9, -0.6), (0.65, 1.75)))]
        self.until_phrase("երեք անգամ", lead=0.6)
        self.wipe(on(chain[0]), on(*arrows, a=0.35), keep=row.all(), t=0.9)
        self.until_phrase("երեք իքս քառակուսի")
        self.go(on(arrows[0], chain[1]), t=0.5)
        self.until_phrase("վեց իքս")
        self.go(on(arrows[1], chain[2]), t=0.45)
        self.until_phrase("վեց։")
        self.go(on(arrows[2], chain[3]), t=0.4)
        self.until_phrase("Վեցը երեք ֆակտորիալն է")
        product = self.new(left_at(tex(r"=3\cdot2\cdot1", 56), 2.5, y))
        three = self.new(left_at(tex("=3!", 56, ORANGE), product.get_right()[0] + 0.24, y))
        self.go({product.op: win(1.0, 0.0, 0.5), three.op: win(1.0, 0.5, 1.0)}, t=1.1)

        self.until_phrase("Մյուս անդամները")
        rest = []
        for x, top, low, color, note in ((-4.4, r"a_0+\dots+a_{k-1}x^{k-1}", "0", INK, W["lower"]), (0.0, "a_kx^k", r"k!\,a_k", ORANGE, None),
                                         (4.4, r"a_{k+1}x^{k+1}+\dots", "0", INK, W["higher"])):
            up = self.new(tex(top, 40, color).move_to([x, -0.45, 0]))
            down = self.new(path_mob(arrow([x, -0.88], [x, -1.62], 0.18), MUTED, 3.5), left_at(tex(r"(\ )^{(k)},\ x=0", 28, MUTED), x + 0.18, -1.24),
                            tex(low, 46, color).move_to([x, -2.02, 0]), *([label(note, 22, MUTED).move_to([x, -2.60, 0])] if note else []))
            rest += [up, down]
        self.go(on(*rest[::2]), t=0.6)
        self.go(on(*rest[1::2]), t=0.8)
        self.until_phrase("ամեն գործակից")
        formula = tex(r"a_k=\frac{f^{(k)}(0)}{k!}", 58, ORANGE).move_to([0, -1.35, 0])
        rule = self.new(formula, around(formula, 0.25))
        self.go({m.op: win(0.0, 0.0, 0.5) for m in rest}, {rule.op: win(1.0, 0.45, 1.0)}, t=1.0)
        self.until_phrase("Թեյլորի բազմանդամն է")
        name = self.new(label(W["taylor"], 32).move_to([0, 2.55, 0]))
        whole = self.new(fit(tex(r"P_n(x)=f(0)+\frac{f'(0)}{1!}\,x+\dots+\frac{f^{(n)}(0)}{n!}\,x^n", 44, ORANGE), 12.0).move_to([0, 1.55, 0]))
        agree = self.new(tex(r"P_n^{(k)}(0)=f^{(k)}(0),\qquad 0\le k\le n", 42).move_to([0, 0.40, 0]))
        self.wipe(on(name, whole, agree), keep=(rule,), t=0.9)
        self.finish_beat(hold=0.6)

    # ================================================================ what "hugs" means

    def b_peano(self):
        f = self.field
        self.beat("peano")
        self.until_phrase("ի՞նչ է նշանակում")
        self.wipe(t=0.4)
        f.jump(CLOSE)
        self.wave.k.phase.set_value(0.0)                                      # the cosine again
        self.go(on(*self.plot, self.ticks["peano"], self.wave, self.second), self.row_cos.to(2, 2), t=0.7)
        self.until_phrase("Սխալանքը բաժանենք")
        probe = f.dot(lambda v: (v.x, math.cos(v.x)), INK, x=0.5)
        q = probe.k.x
        guide = f.seg(lambda v: ((q.get_value(), 0), (q.get_value(), math.cos(q.get_value()))), MUTED, 2.4, dashed=True, watch=(q,))
        rest = self.new(col(parts(("r_2(x)=", RED), (r"\cos x", BLUE), ("-", INK), (r"\left(1-\frac{x^2}{2}\right)", ORANGE), size=36), 2.0))
        ratio = self.new(col(parts((r"\frac{r_2(x)}{x^2}", RED), (r"\approx", INK), size=42), 0.80))
        number = live(lambda: (math.cos(q.get_value()) - 1 + q.get_value() ** 2 / 2) / q.get_value() ** 2, ratio.get_right()[0] + 0.18, 0.80, 4, 42)
        place = self.new(col(tex("x=", 38), -0.15))
        x_now = live(q.get_value, place.get_right()[0] + 0.15, -0.15, 2, 38)
        self.go(on(probe, guide, rest), {ratio.op: win(1.0, 0.4, 1.0), number.op: win(1.0, 0.4, 1.0), place.op: win(1.0, 0.4, 1.0), x_now.op: win(1.0, 0.4, 1.0)}, t=1.1)
        self.until_phrase("իքսը մոտեցնենք զրոյին")
        self.run_to("Միայն երկրորդ", {q: 0.1}, rate=ease_in_out_sine)
        self.until_phrase("Միայն երկրորդ")
        to_zero = self.new(left_at(tex(r"\to 0", 42, ORANGE), ratio.get_right()[0] + 1.75, 0.80))
        self.go(on(to_zero), {self.second.k.lit: 0.9}, t=0.6)
        self.go({self.second.k.lit: 0.0}, *self.swell(to_zero, s=1.2), t=0.9)
        self.until_phrase("մյուս երկուսի")
        others = [self.new(col(tex(s, 36), y)) for s, y in ((r"\frac{\cos x-\left(1-x^2\right)}{x^2}\to\frac{1}{2}", -1.12),
                                                           (r"\frac{\cos x-\left(1-\frac{x^2}{4}\right)}{x^2}\to-\frac{1}{4}", -2.32))]
        self.go(on(*others), t=0.7)
        self.until_phrase("Պեանոյի թեորեմն է")
        head = self.new(col(label(W["peano"], 32), 2.15))
        formula = col(tex(r"\frac{r_n(x)}{x^n}\to0", 52), 1.05, dx=0.2)
        upper, lower = self.new(VGroup(*formula[0][:5])), self.new(VGroup(*formula[0][6:8]))
        law = self.new(VGroup(formula[0][5], *formula[0][8:]), around(formula, 0.2), left_at(tex(r"x\to0", 40), formula.get_right()[0] + 0.5, 1.05))
        fixed = self.new(col(words(W["n_fixed"], 26), -0.20))
        cond = self.new(col(lines(W["peano_if"], 22, MUTED), -0.95))
        self.go(off(rest, ratio, number, place, x_now, to_zero, *others, probe, guide), on(head, law, upper, lower), t=0.8)
        self.go({fixed.op: win(1.0, 0.0, 0.5), cond.op: win(1.0, 0.5, 1.0)}, t=0.7)
        self.until_phrase("աստիճանի դեպքում")
        self.go(*self.swell(fixed, s=1.18), t=0.9)
        self.until_phrase("սխալանքը զրոյի մոտ")                               # the error, while x goes to 0
        q.set_value(1.15)
        error = f.gap(np.cos, parabola(0.5), 1.15)
        self.run_to("քան իքսի էներորդ", {q: 0.12, error.k.x: 0.12, guide.op: win(1.0, 0.0, 0.12), error.op: win(1.0, 0.0, 0.12), error.k.lit: win(0.8, 0.0, 0.12),
                                         self.second.k.lit: pulse(0.8, 0.1, 0.9)},
                    upper.animate(rate_func=squish_rate_func(there_and_back, 0.0, 0.4)).scale(1.25), rate=ease_in_out_sine)
        self.until_phrase("քան իքսի էներորդ")
        self.go({guide.op: win(0.0, 0.0, 0.3), error.op: win(0.0, 0.0, 0.3)}, *self.swell(lower, s=1.35), t=1.1)
        self.until_phrase("կոնկրետ իքսի")
        ask = self.new(col(tex(r"r_n(1)=\ ?", 50, RED), -2.20, dx=0.2))
        gap = f.gap(np.cos, parabola(0.5), 1.0)
        what = self.new(tex("?", 44, RED), place=f.spot(1, 0.54, 0.30, 0.34))
        self.go(on(ask, gap, what), self.ripple(f.at(1, 0.52), RED, 0.6), t=0.7)
        self.finish_beat()

    # ================================================================ the third degree of the sine

    def b_sin_ask(self):
        f = self.field
        self.beat("sin_ask")
        self.until_phrase("Վերադառնանք սինուսին")
        self.go({m.op: 0.0 for m in self.shown() if m not in (self.wave, *self.plot)}, t=0.4)
        self.go(on(self.ticks["half"]), f.to(HALF), {self.wave.k.phase: PI / 2}, t=1.1)
        self.card = self.new(bracket(*CARD))
        ys = (1.85, 1.32, 0.79, 0.26)
        left = [self.new(left_at(tex(s, 36, MUTED), COL + 0.1, y), left_at(tex(g, 38, BLUE), COL + 0.95, y))
                for s, g, y in zip(("f", "f'", "f''", "f'''"), (r"\sin x", r"\cos x", r"-\sin x", r"-\cos x"), ys)]
        at_zero = self.new(tex("x=0", 32, MUTED).move_to([5.75, 2.36, 0]))
        values = [self.new(tex(s, 40).move_to([5.75, y, 0])) for s, y in zip(("0", "1", "0", "-1"), ys)]
        self.go(on(self.card, at_zero, *left), t=0.7)
        self.until_phrase("արժեքը զրո է")
        self.start.k.x.set_value(0.0)
        self.go(on(values[0], self.start), self.ripple(f.at(0, 0)), t=0.7)
        self.until_phrase("առաջին ածանցյալը")
        slope = f.seg(lambda v: ((-0.32, -0.32), (1.2, 1.2)), INK, 3.0, dashed=True)          # slope 1 at 0
        self.go(on(values[1]), self.draw_in(slope), t=0.9)
        self.until_phrase("երկրորդը՝ զրո")
        self.go(on(values[2]), t=0.4)
        self.until_phrase("երրորդը՝ մինուս")
        self.go(on(values[3]), t=0.4)
        self.until_phrase("սկսվում է իքսով")
        eq = left_at(parts(("P_3(x)=x+{}", ORANGE), ("?", INK), (r"{}\cdot x^3", ORANGE), size=42), COL + 0.1, -0.52)
        hole, unknown = self.new(eq[0], eq[2]), self.new(eq[1])
        self.go(on(hole, unknown), t=0.6)
        self.until_phrase("Գտեք իքս խորանարդի")
        self.go(off(slope), *self.swell(unknown, s=1.6), t=1.0)
        self.until_phrase("բազմանդամի արժեքը, երբ")
        ask = self.new(left_at(tex(r"P_3(1)=\ ?", 42), COL + 0.1, -1.33))
        self.go(on(ask), t=0.6)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["compute"])
        self.go(on(stop), t=0.5)
        self.think(THINK["sin_ask"])
        self.ask3 = ((hole, unknown), ask, stop, (at_zero, *left, *values))

    def b_sin_answer(self):
        hole, ask, stop, table = self.ask3
        x = COL + 0.1
        self.beat("sin_answer")
        self.until_phrase("Հինգ վեցերորդ")
        value = self.new(left_at(parts(("P_3(1)=", INK), (r"\frac{5}{6}", ORANGE), size=42), x, -1.50))
        self.go(off(ask, stop), on(value), t=0.6)
        self.until_phrase("Գործակիցը մինուս")
        rule = self.new(left_at(tex(r"a_3=\frac{f'''(0)}{3!}=-\frac{1}{3!}", 40, ORANGE), x, 2.05))
        self.go({m.op: win(0.0, 0.0, 0.5) for m in table}, {rule.op: win(1.0, 0.45, 1.0)}, t=1.0)
        filled = self.new(left_at(tex(r"P_3(x)=x-\frac{1}{6}\,x^3", 42, ORANGE), x, -0.52))
        self.poly.k.d.set_value(1.0)
        self.go(off(*hole), on(filled, self.start), self.row_sin.to(3, 2), self.draw_in(self.poly), t=1.4)
        self.go(on(self.dot_56, self.name_56), t=0.5)
        self.open_lens(1.3)
        self.until_phrase("Եթե ստացաք զրո")
        wrong = [self.new(left_at(tex(s, 36), x, y), cross_at(6.45, y, 0.14)) for s, y in ((r"x-x^3:\quad 1-1=0", 1.25), (r"x-\frac{x^3}{3}:\quad 1-\frac{1}{3}=\frac{2}{3}", 0.48))]
        self.go(on(wrong[0]), t=0.6)
        self.until_phrase("երկու երրորդ")
        self.go(on(wrong[1]), t=0.6)
        self.until_phrase("ոչ թե երեք ֆակտորիալի")
        self.go(*self.swell(rule, s=1.08), t=1.0)
        self.finish_beat(hold=0.3)

    def open_lens(self, t):
        """The glass over 5/6: the gap to the sine can be seen, its size is not known yet."""
        self.lens.k.u.set_value(0.0)
        self.go({self.lens.op: win(1.0, 0.0, 0.1), self.lens.k.u: win(1.0, 0.0, 0.75), self.in_lens.op: win(1.0, 0.7, 1.0), self.unknown.op: win(1.0, 0.7, 1.0)}, t=t)

    # ================================================================ the high point

    def b_sin_run(self):
        f, p, row, flag = self.field, self.poly, self.row_sin, self.flag
        gaps = {i: f.gap(np.sin, SIN[i], FLAGS[i], 7.0) for i in (0, 1, 3, 6)}

        def step(i, t):
            """The next polynomial grows out of the last one, which stays as a ghost; the flag glides."""
            self.go(off(*gaps.values(), self.whole), on(self.ghosts[i - 1], a=0.5), {p.k.d: float(i), flag.k.x: FLAGS[i], self.places.k.k: float(i)},
                    row.to(DEGREES[i], i + 1), {flag.k.num: win(0.0, 0.0, 0.2)}, t=t, rate=ease_in_out_sine)
            flag.k.say.set_value(FLAGS[i])

        self.beat("sin_run")
        self.until_phrase("Շարունակենք")
        self.go({m.op: 0.0 for m in self.shown() if m not in (self.wave, p, self.start, *self.plot, *row.all())}, t=0.3)
        self.go(on(self.ticks["wide"]), f.to(WIDE), {p.k.d: 0.0}, row.to(1, 1), t=1.0)
        self.until_phrase("Առաջին աստիճանը", lead=0.0)
        self.beat_of(p.k.lit, 1.2)
        self.until_phrase("Դրոշակը ցույց է տալիս")
        flag.k.x.set_value(0.0)                                               # it starts at 0 and walks as far as the error is small
        flag.k.num.set_value(0.0)
        flag.k.say.set_value(FLAGS[0])
        gaps[0].k.x.set_value(0.0)
        self.places.k.k.set_value(0.0)
        cloth = path_mob(strokes([[4.17, 2.80]], [[4.17, 3.32]]), INK, 3.4)
        meaning = self.new(cloth, path_mob(corners([[4.17, 3.32], [4.51, 3.19], [4.17, 3.06]]), INK, 3.4), left_at(tex(r"|r_n(x)|<0{,}1", 34), 4.70, 3.07))
        self.go(on(self.places, meaning), {flag.op: win(1.0, 0.0, 0.15), flag.k.up: 1.0}, t=1.1)
        self.until_phrase("մինչև որտեղ է")
        self.run_to("սխալանքը փոքր", {flag.k.x: FLAGS[0], gaps[0].k.x: FLAGS[0], gaps[0].op: win(1.0, 0.0, 0.2)}, rate=ease_in_out_sine)
        self.until_phrase("սխալանքը փոքր")
        self.go({flag.k.num: 1.0}, self.ripple(f.at(FLAGS[0], 0.5 * (FLAGS[0] + math.sin(FLAGS[0]))), RED, 0.6), t=0.8)
        self.until_phrase("մեկ տասներորդից")
        self.go(*self.swell(meaning, s=1.12), t=0.9)
        self.until_phrase("մեկից ձախ է")
        self.beat_of(flag.k.big, 0.9)
        self.until_phrase("Երրորդ աստիճանն արդեն")
        step(1, 1.3)
        self.go(on(gaps[1]), {flag.k.num: 1.0}, t=0.3)
        self.until_time(self.due("Յոթերորդը գրկում է") - 1.05)
        step(2, 1.0)                                                          # degree 5 passes
        self.until_phrase("Յոթերորդը գրկում է")
        step(3, 1.1)
        self.go(on(gaps[3], self.whole), {flag.k.num: 1.0}, t=0.4)
        self.until_time(self.due("տասներեքերորդի դեպքում") - 1.45)
        step(4, 0.7)                                                          # 9 and 11 pass
        step(5, 0.7)
        self.until_phrase("տասներեքերորդի դեպքում")
        step(6, 1.4)
        self.go(on(gaps[6]), {flag.k.num: 1.0}, t=0.4)
        self.finish_beat()
        self.go({p.k.lit: 0.7, flag.k.big: 0.5}, t=2.0, rate=ease_in_out_sine)      # four seconds without words
        self.go({p.k.lit: 0.0, flag.k.big: 0.0}, t=2.0, rate=ease_in_out_sine)

    # ================================================================ a number for the error

    def b_lagrange(self):
        f, p, row = self.field, self.poly, self.row_sin
        self.beat("lagrange")
        self.go({m.op: 0.0 for m in self.shown() if m not in (self.wave, p, self.start, *self.plot, *row.all())}, row.to(3, 2), t=0.4)
        self.go(on(self.ticks["half"]), f.to(HALF), {p.k.d: 1.0}, t=1.0)
        self.until_phrase("մեր հինգ վեցերորդի", lead=0.0)
        self.go(on(self.dot_56, self.name_56), t=0.4)
        self.open_lens(1.0)
        self.until_phrase("մնացորդային անդամ")
        rest = self.new(col(tex("r_n(x)=f(x)-P_n(x)", 42, RED), 2.25), col(label(W["remainder"], 25), 1.76))
        self.go(on(rest), t=0.6)
        self.until_phrase("Լագրանժի տեսքով")
        cond = self.new(col(label(W["lagrange"], 25), 1.20), col(lines(W["lagrange_if"], 22, MUTED), 0.46))
        way = f.seg(lambda v: ((0, 0), (1, 0)), INK, 7.0, 0.4)
        self.go(on(cond), self.draw_in(way), t=0.8)
        self.until_phrase("հաջորդ անդամին")
        form = col(parts(("r_n(x)=", RED), (r"\frac{f^{(n+1)}(c)}{(n+1)!}\,x^{n+1}", INK), size=42), -0.72)
        ghost = self.new(tex(r"\frac{f^{(n+1)}(0)}{(n+1)!}\,x^{n+1}", 42, MUTED).match_height(form[1]).move_to(form[1]))
        self.go(on(ghost), t=0.6)
        self.until_phrase("ինչ-որ ցե կետում")
        law = self.new(form)
        there = self.new(col(words(W["there_is"], 25), -1.52))
        c = f.dot(lambda v: (0.62, 0), INK, 0.085, hollow=True)
        ends = [f.dot(lambda v, q=q: (q, 0), INK, 0.07, hollow=True) for q in (0, 1)]
        name = self.new(tex("c", 36), place=f.spot(0.62, 0, 0.0, -0.32))
        what = self.new(tex("?", 34), place=f.spot(0.62, 0, 0.30, -0.33))
        self.go(off(ghost, self.start), on(law, there, *ends, c, name, what), t=0.7)
        self.until_phrase("չգիտենք")
        self.go(*self.swell(what, s=1.5), t=1.0)
        self.until_phrase("այդ հատվածում")
        most = self.new(col(tex(r"|f^{(n+1)}(t)|\le M", 40), -1.52))
        self.go({there.op: win(0.0, 0.0, 0.4), most.op: win(1.0, 0.4, 1.0), way.k.lit: 1.0}, t=0.9)
        self.until_phrase("սխալանքի վերին եզրը")
        formula = col(tex(r"|r_n(x)|\le\frac{M\,|x|^{n+1}}{(n+1)!}", 42), -2.52, dx=0.2)
        bound = self.new(formula, around(formula, 0.14))
        self.go(on(bound), {way.k.lit: 0.2}, t=0.7)
        self.finish_beat(hold=0.4)

    def b_lagrange_sin(self):
        f, row = self.field, self.row_sin
        self.beat("lagrange_sin")
        self.until_phrase("Սինուսի բոլոր ածանցյալները")
        strip = f.band(1.0)                                                   # every derivative stays inside
        all_ = self.new(col(tex(r"f^{(k)}(x)=\pm\sin x,\ \pm\cos x", 38, BLUE), 2.20))
        self.wipe(on(all_, self.start, strip), row.to(3, 2), keep=(self.wave, self.poly, *self.plot, self.ticks["half"], self.dot_56, self.name_56, self.lens,
                                                                      self.in_lens, self.unknown), t=0.8)
        one = self.new(col(tex(r"|f^{(k)}(t)|\le1,\qquad M=1", 38), 1.55))
        self.run_to("Չորրորդ աստիճանի անդամը", {self.slide.op: win(0.75, 0.0, 0.1), self.slide.k.phase: -PI}, side=[("մեկից մեծ չեն", on(one), 0.6)],
                    rate=ease_in_out_sine)                                    # sin, cos, -sin, -cos: never out of the strip
        self.until_phrase("Չորրորդ աստիճանի անդամը")
        fourth = self.new(left_at(tex(r"+\,0\cdot x^4", 36, ORANGE), row.t[2].get_left()[0], row.equals.get_center()[1] + 0.02))
        self.go(off(self.slide), on(fourth), t=0.6)
        self.until_phrase("զրո է, այսինքն")
        self.go(*self.swell(fourth, s=1.25, left=True), t=0.8)
        self.until_phrase("մեր բազմանդամը")
        self.go({self.poly.k.lit: pulse(0.9)}, t=1.0)
        self.until_phrase("նաև չորրորդ աստիճանինն")
        same = self.new(col(tex(r"P_3=P_4\ \Rightarrow\ r_3=r_4", 40), 0.84))
        self.go({fourth.op: 0.25}, on(same), t=0.7)
        self.until_phrase("Ուրեմն սխալանքում")
        self.go({self.lens.k.lit: pulse()}, *self.swell(self.unknown, s=1.4), t=1.1)
        self.until_phrase("հինգերորդ աստիճանն է")
        fifth = self.new(col(tex(r"|r_4(x)|\le\frac{|x|^5}{5!}", 44), -0.06))
        self.go(off(fourth), on(fifth), t=0.7)
        self.until_phrase("Երբ իքսը մեկ է")
        formula = col(parts((r"|r_4(1)|\le", INK), (r"\frac{1}{5!}", INK), ("=", INK), (r"\frac{1}{120}", INK), size=44), -1.38, dx=0.15)
        bound, by_5, by_120 = self.new(formula[0], formula[2], around(formula, 0.14)), self.new(formula[1]), self.new(formula[3])
        self.go({m.op: win(1.0, 0.0, 0.6) for m in (bound, by_5, by_120)}, {self.dot_56.k.big: pulse()}, t=1.0)
        self.until_phrase("սխալանքը մեծ չէ")
        self.go({self.lens.k.lit: pulse()}, *self.swell(self.unknown, s=1.4), t=1.2)
        self.until_phrase("հինգ ֆակտորիալից")
        self.go(*self.swell(by_5, s=1.16), {self.lens.k.lit: pulse(0.5)}, t=0.9)
        self.until_phrase("մեկ հարյուր քսաներորդից")
        self.go(*self.swell(by_120, s=1.16), {self.lens.k.lit: pulse()}, t=1.1)
        self.finish_beat()
        true = self.new(col(tex(r"\sin1-5/6\approx0{,}0081", 38, RED), -2.34, dx=0.15))                 # only now, after the bound
        size = self.new(col(tex(r"1/120\approx0{,}0083", 38), -2.88, dx=0.15))
        self.go({self.unknown.op: 0.0, self.lens.k.lit: 1.0}, on(true, size), t=0.7)
        self.go({self.lens.k.lit: 0.0}, t=0.9)

    # ================================================================ the degree for a millionth

    def b_degree_ask(self):
        self.beat("degree_ask")
        self.until_phrase("Հիմա դուք ընտրեք")
        case, keys, two, (cx, cy) = calculator(-4.95, -0.15)
        self.shows = self.new(tex(r"\sin 1=\ ?", 42).move_to([cx, cy, 0]))
        self.display = (cx, cy)
        x = COL + 0.1
        self.card = self.new(bracket(*CARD))
        self.bound_n, odd = self.new(left_at(tex(r"|r_n(1)|\le\frac{1}{(n+2)!}", 44), x, 1.92)), self.new(left_at(words(W["odd"], 26), x, 1.08))
        self.wipe(on(case, *two, self.shows, self.card, self.bound_n, odd), {keys.op: 0.18}, t=0.8)      # the bound and "n is odd" always together
        self.until_phrase("մեկ միլիոներորդից")
        need = self.new(left_at(tex(r"\frac{1}{(n+2)!}<\frac{1}{1\,000\,000}", 42), x, 0.12))
        self.go(on(need), t=0.6)
        self.until_phrase("ամենափոքր աստիճանը")
        self.n_ask = self.new(left_at(tex(r"n=\ ?", 52, ORANGE), x, -1.0))
        self.go(on(self.n_ask), t=0.5)
        self.until_phrase("Ֆակտորիալներն")
        self.facts = []
        for (a, b), y in zip((("3!", "6"), ("5!", "120"), ("7!", "5040"), ("9!", r"362\,880"), ("11!", r"39\,916\,800")), (1.15, 0.47, -0.21, -0.89, -1.57)):
            eq = parts((a, INK), ("=", INK), (b, INK), size=40)
            self.facts.append(self.new(eq.shift(np.array([-1.85, y, 0]) - eq[1].get_center())))
        head = self.new(left_at(label(W["factorials"], 24), -2.95, 2.0))
        self.go(on(head, *self.facts), t=0.8)
        self.until_phrase("Դադար տվեք")
        self.stop = self.stop_sign(W["choose"])
        self.go(on(self.stop), t=0.5)
        self.think(THINK["degree_ask"])

    def b_degree_answer(self):
        x = COL + 0.1
        self.beat("degree_answer")
        self.until_phrase("Իններորդը")
        nine = self.new(left_at(tex("n=9", 52, ORANGE), x, -1.0))
        self.go(off(self.stop, self.n_ask), on(nine), t=0.5)
        self.go(*self.swell(nine, s=1.2), t=0.9)
        self.until_phrase("սինուսի ֆակտորիալներից")
        self.go(*self.cascade(*self.facts, s=1.16), t=1.6)
        self.until_phrase("միլիոնից մեծ առաջինը")
        box_11, box_9 = (self.new(around(self.facts[i], 0.12, width=3)) for i in (4, 3))
        self.go(on(box_11), t=0.5)
        self.until_phrase("հաջորդ անդամինն է")
        self.go(*self.swell(self.bound_n, s=1.12, left=True), t=1.1)
        self.until_phrase("երկուսով փոքր է")
        two = self.new(left_at(tex(r"\Leftarrow\ n+2=11", 42), nine.get_right()[0] + 0.3, -1.0))
        self.go({two.op: win(1.0, 0.0, 0.5)}, *self.swell(nine, s=1.2), t=1.0)
        self.until_phrase("Յոթերորդը դա չի")
        seven = self.new(left_at(fit(tex(r"P_7=P_8:\quad\frac{1}{9!}>\frac{1}{1\,000\,000}", 38), 4.35), x, -1.80), left_at(label(W["no_guarantee"], 24, MUTED), x, -2.52))
        self.go(off(box_11), on(box_9, seven), t=0.7)
        self.until_phrase("ինը ֆակտորիալը")
        self.go(*self.swell(self.facts[3], box_9, s=1.16), t=1.0)
        self.until_phrase("Հինգ գումարելի")
        row = self.row_nine
        result = self.new(tex(r"0{,}8414710", 42).move_to([*self.display, 0]))
        self.go(off(box_9, seven), row.to(9, 1), {row.t[i].op: win(1.0, 0.15 * i, 0.15 * i + 0.25) for i in range(1, 5)},
                {self.shows.op: win(0.0, 0.7, 0.85), result.op: win(1.0, 0.8, 1.0)}, t=1.8)
        self.until_phrase("սխալանքի վերին եզրը")
        bound = self.new(left_at(tex(r"\frac{1}{11!}\approx2{,}5\cdot10^{-8}", 42, RED), x, -2.10), check_at(6.35, -2.10))
        self.go(on(bound), t=0.6)
        true = self.new(tex(r"\sin1\approx0{,}8414710", 32, BLUE).move_to([self.display[0], -2.93, 0]))
        self.go(on(true), t=0.6)
        self.finish_beat(hold=0.3)

    # ================================================================ another start point

    def b_shift(self):
        f = self.field
        self.beat("shift")
        self.until_phrase("սինուս երե՞քը")
        self.wipe(t=0.4)
        f.jump(SHIFT)
        self.wave.k.phase.set_value(PI / 2)
        self.start.k.x.set_value(0.0)
        three = f.dot(lambda v: (3, math.sin(3)), INK, 0.075, glow=0.45)
        ask = self.new(left_at(tex(r"\sin3=\ ?", 46, BLUE), COL, 2.05))
        need = self.new(left_at(fit(tex(r"|r_n(3)|<\frac{1}{1000}", 38, RED), 2.25), COL + 2.12, 2.05))
        self.go(on(*self.plot, self.ticks["shift"], self.wave, self.start), t=0.7)
        self.go(on(three, ask), self.ripple(f.at(3, math.sin(3))), t=0.8)
        self.until_phrase("մեկ հազարերորդի")
        self.go(on(need), t=0.6)
        self.until_phrase("միայն տասնմեկերորդ")
        sizes = [self.new(col(tex(s, 38), y, width=3.95), m) for s, y, m in ((r"n=9:\quad\frac{3^{11}}{11!}\approx0{,}0044", 0.92, cross_at(6.55, 0.92, 0.14)),
                                                                            (r"n=11:\quad\frac{3^{13}}{13!}\approx0{,}0003", -0.10, check_at(6.55, -0.10, 38)))]
        self.go({sizes[0].op: win(1.0, 0.0, 0.5), sizes[1].op: win(1.0, 0.5, 1.0)}, t=1.2)
        self.until_phrase("ավելի մոտ կետից")
        general = col(parts((r"P_n(x)=\sum_{k=0}^{n}", ORANGE), (r"\frac{f^{(k)}(x_0)}{k!}", ORANGE), (r"(x-x_0)^k", ORANGE), size=38), -1.28)
        formula = self.new(general)
        self.run_to("պի-ից", {self.start.k.x: PI}, {formula.op: win(1.0, 0.2, 0.7)}, rate=ease_in_out_sine)
        self.until_phrase("պի-ից")
        self.go(self.ripple(f.at(PI, 0)), t=0.7)
        self.until_phrase("ածանցյալները վերցնում ենք")
        frame_1, frame_2 = (self.new(around(general[i], 0.07, width=3)) for i in (1, 2))
        self.allow_overlap(frame_1, frame_2)                                  # frames round parts of one formula
        values = self.new(col(tex(r"x_0=\pi:\quad 0,\ -1,\ 0", 38), -2.25))
        self.go(on(frame_1), {values.op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.until_phrase("իքս հանած պի")
        self.go(off(frame_1), on(frame_2), t=0.5)
        self.until_phrase("բավական է շոշափողը")
        top = self.new(left_at(tex(r"P_1(x)=P_2(x)=-(x-\pi)", 38, ORANGE), -6.5, 3.12))
        self.go(self.draw_in(self.tangent), {top.op: win(1.0, 0.3, 1.0)}, {m.op: win(0.0, 0.0, 0.4) for m in (frame_2, formula, values, *sizes)}, t=0.9)
        bound = self.new(col(tex(r"\frac{|3-\pi|^3}{3!}\approx0{,}0005", 44, RED), 0.75), check_at(6.55, 0.75, 38))
        near = self.new(col(tex(r"-(3-\pi)\approx0{,}1416", 42, ORANGE), -0.50), col(tex(r"\sin3\approx0{,}1411", 42, BLUE), -1.20))
        self.go({bound.op: win(1.0, 0.0, 0.5), near.op: win(1.0, 0.5, 1.0)}, t=1.1)
        self.finish_beat(hold=0.5)

    # ================================================================ find the slip

    def b_slip_ask(self):
        self.beat("slip_ask")
        self.until_phrase("գտեք սխալը")
        head = self.new(left_at(label(W["slip"], 36), -6.5, 2.2))
        self.wipe(on(head), t=0.7)
        self.until_phrase("Լոգարիթմ մեկ գումարած")
        log = self.new(left_at(tex(r"\ln(1+x)", 48, BLUE), -6.5, 1.35), left_at(tex(r"a_k=\pm\frac{(k-1)!}{k!}=\pm\frac{1}{k}", 34, MUTED), -3.3, 1.35))
        self.go(self.row_log.to(4, 4), on(log), t=0.9)
        self.until_phrase("ֆակտորիալներ չկան")
        sine = self.new(left_at(tex(r"\sin x:\quad x-\frac{x^3}{3!}+\frac{x^5}{5!}-\dots", 40, MUTED), -6.5, -0.15))
        self.go(on(sine), t=0.7)
        under = [self.new(around(self.row_log.t[i].submobjects[0][-1], 0.09, width=3)) for i in (1, 2, 3)]
        eq = fit(parts(*[(s, ORANGE) for s in (r"\frac{x}{1}", r"-\frac{x^2}{2}", r"+\frac{x^3}{3}", r"-\frac{x^4}{4}")], size=66), 4.35).move_to([4.42, 0.10, 0])
        below = [self.new(m[-1].set_color(INK)) for m in eq]                  # the denominators
        above = [self.new(VGroup(*m[:-1])) for m in eq]
        self.until_phrase("մեկ, երկու")
        self.go(on(above[0], below[0]), t=0.45)
        self.until_phrase("երկու, երեք")
        self.go(on(above[1], below[1], under[0]), t=0.45)
        self.until_phrase("երեք, չորս")
        self.go(on(above[2], below[2], under[1]), t=0.45)
        self.until_phrase("չորս։")
        self.go(on(above[3], below[3], under[2]), t=0.45)
        self.until_phrase("Ընկերս ասում է")
        bubble = self.new(frame(-6.5, 1.3, -2.75, 0.62, MUTED, 2.6, 0.3), path_mob(strokes([[-5.9, -2.75], [-5.3, -2.75]], [[-6.25, -3.15], [-6.25, -3.15]]), MUTED, 2.6))
        said = [self.new(left_at(label(W["claim_1"], 29), -6.1, 0.05)), self.new(left_at(label(W["claim_2"], 29), -6.1, -0.80)),
                self.new(left_at(fit(label(W["claim_3"], 29), 5.55), -4.50, -1.85))]
        where = self.new(left_at(tex(r"x=\frac32", 42), -6.1, -1.85))
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (sine, *under)}, {bubble.op: win(1.0, 0.4, 1.0)}, t=0.7)
        self.until_phrase("հայտարարներն աճում են")
        self.go(on(said[0]), t=0.4)
        self.go(*self.cascade(*below, s=1.5), t=1.2)
        self.until_phrase("անդամները՝ փոքրանում")
        self.go(on(said[1]), t=0.5)
        self.until_phrase("մեկուկես կետում էլ")
        self.go(on(where), t=0.5)
        self.until_phrase("որքան շատ անդամ")
        self.go(on(said[2]), t=0.5)
        self.until_phrase("համեմատեք չորրորդ անդամը")
        self.card = self.new(bracket(*CARD))
        pair = self.new(tex(r"\frac{(3/2)^4}{4}", 50).move_to([3.25, 1.05, 0]), tex(r"\frac{(3/2)^3}{3}", 50).move_to([5.70, 1.05, 0]),
                        tex("|T_4|", 34, MUTED).move_to([3.25, 0.02, 0]), tex("|T_3|", 34, MUTED).move_to([5.70, 0.02, 0]))
        what = self.new(tex("?", 58).move_to([4.48, 1.05, 0]))
        grown = [m.animate(rate_func=there_and_back).scale(1.18, about_point=eq[i].get_center()) for i in (2, 3) for m in (above[i], below[i])]
        self.go(off(*above[:2], *below[:2]), *grown, t=0.9)                   # the third and the fourth stay
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (*above[2:], *below[2:])}, {m.op: win(1.0, 0.4, 1.0) for m in (self.card, pair, what)}, t=0.9)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["think"])
        self.go(on(stop), t=0.5)
        self.think(THINK["slip_ask"])
        self.claim = (stop, what, said[1], pair, (head, log, bubble, *said, where))

    def b_slip_why(self):
        f = self.field
        stop, what, wrong, pair, left = self.claim
        self.beat("slip_why")
        self.until_phrase("Չորրորդն ավելի մեծ է")
        more = self.new(tex(">", 58).move_to([4.48, 1.05, 0]))
        q = left_at(parts((r"\frac{|T_4|}{|T_3|}=", INK), (r"\frac{3}{2}", INK), (r"\cdot", INK), (r"\frac{3}{4}", INK), (r"=\frac{9}{8}>1", INK), size=42), COL + 0.1, -0.95)
        quotient = self.new(q)
        no = self.new(cross_at(wrong.get_right()[0] + 0.45, wrong.get_center()[1], 0.2))
        self.go(off(stop, what), on(more), {quotient.op: win(1.0, 0.3, 0.8), no.op: win(1.0, 0.6, 1.0)}, t=1.2)
        self.until_phrase("Համարիչը մեծանում է")
        up, down = (self.new(around(q[i], 0.09, width=3)) for i in (1, 3))
        self.allow_overlap(up, down)                                          # frames round parts of one formula
        self.go(on(up), t=0.5)
        self.until_phrase("հայտարարը՝ ավելի քիչ")
        less = self.new(left_at(tex(r"\frac{4}{3}<\frac{3}{2}", 40), COL + 0.1, -2.10))
        self.go(on(down, less), t=0.5)
        self.until_phrase("և այդպես շարունակ")
        bars, xs = growing_bars(TERMS, 3, (-6.2, 1.2, -2.35, 1.9))
        ends = self.new(tex("n=3", 30, MUTED).move_to([xs[0] + 0.12, -2.68, 0]), tex("n=20", 30, MUTED).move_to([xs[-1] - 0.1, -2.68, 0]))
        last = self.new(tex(r"\approx166{,}3", 34).move_to([xs[-1] - 0.35, 2.18, 0]))
        self.go({m.op: win(0.0, 0.0, 0.25) for m in (*left, no)}, {bars.op: win(1.0, 0.15, 0.3), bars.k.m: win(20.0, 0.2, 0.95), ends.op: win(1.0, 0.2, 0.4),
                                                                   last.op: win(1.0, 0.85, 1.0)}, t=1.7)
        self.until_phrase("վերջին անդամը երկու")
        step = self.new(col(tex(r"P_n(x)-P_{n-1}(x)=(-1)^{n-1}\,\frac{x^n}{n}", 38), 1.95))
        self.go({m.op: win(0.0, 0.0, 0.5) for m in (self.card, pair, more, quotient, up, down, less, bars, ends, last)}, {step.op: win(1.0, 0.45, 1.0)}, t=0.9)
        self.last_term = step
        f.jump(JUMPS)                                                         # the values at 1,5 jump round the right one, by the last term each time
        walk = f.walk(VALUES)
        level = f.seg(lambda v: ((0, math.log(2.5)), (13.6, math.log(2.5))), BLUE, 4.5)
        names = self.new(tex("n", 32, MUTED).move_to([1.52, float(f.Y(0)) + 0.27, 0]), tex(r"P_n(\tfrac32)", 34, ORANGE).move_to([-5.35, 2.20, 0]),
                         tex(r"\ln\tfrac52", 34, BLUE).move_to([float(f.X(13.1)), float(f.Y(math.log(2.5))) + 0.40, 0]))
        self.go(on(self.axes_, self.ticks["jumps"], names, walk), self.draw_in(level), t=0.7)
        self.run_to("կձգտեր զրոյի", {walk.k.m: float(len(VALUES))}, rate=linear)
        self.until_phrase("կձգտեր զրոյի")
        zero = self.new(col(tex(r"\frac{x^n}{n}\to0\ ?", 42), 0.85), cross_at(COL + 2.35, 0.85, 0.18))
        self.go(on(zero), t=0.6)
        self.until_phrase("մեկից աջ")
        self.go(off(self.axes_, self.ticks["jumps"], names, walk, level), t=0.35)
        f.jump(LOGS)
        self.wall = wall = f.seg(lambda v: ((1, -2.7), (1, 2.0)), MUTED, 2.4, dashed=True)
        self.logs.k.d.set_value(0.0)
        self.go(on(*self.plot, self.ticks["log"], wall), self.draw_in(self.log), t=0.7)
        self.go(self.row_log.to(5, 5), self.draw_in(self.logs), t=0.7)
        ratio = self.new(col(tex(r"x>1:\quad x\cdot\frac{n}{n+1}\to x", 34, MUTED), -0.15))
        for i, n in ((1, 10), (2, 20)):
            self.go(on(self.log_ghosts[i - 1], a=0.5), {self.logs.k.d: float(i)}, self.row_log.to(n, 5), on(ratio), t=1.0, rate=ease_in_out_sine)
        self.until_phrase("Ճիշտ արժեքը")
        dot = f.dot(lambda v: (1.5, math.log(2.5)), INK)
        value = self.new(col(tex(r"\ln2{,}5\approx0{,}916", 40, BLUE), -1.02))
        self.go(on(dot, value), self.ripple(f.at(1.5, math.log(2.5))), t=0.7)
        self.until_phrase("քսաներորդ աստիճանը")
        rows = []
        for i, (n, v) in enumerate(((5, r"1{,}75"), (10, r"-2{,}40"), (20, r"-96{,}83"))):
            rows.append(self.new(left_at(tex(f"n={n}:", 36, MUTED), COL, -1.62 - 0.52 * i), left_at(tex(v, 36, ORANGE), COL + 1.6, -1.62 - 0.52 * i)))
        self.go({m.op: win(1.0, 0.25 * i, 0.25 * i + 0.4) for i, m in enumerate(rows)}, t=1.2)
        self.finish_beat()

    # ================================================================ all polynomials zero

    def b_flat(self):
        f = self.field
        self.beat("flat")
        self.until_phrase("միայն վերջին անդամին նայելը")
        self.wipe(keep=(self.last_term, *self.plot, self.ticks["log"], self.log, self.logs, *self.log_ghosts, self.wall, *self.row_log.all()), t=0.6)
        self.go(*self.swell(self.last_term, s=1.06), t=1.0)
        self.until_phrase("Վերցնենք")
        law = self.new(col(tex(r"f(x)=\begin{cases}e^{-1/x^2},&x\neq0\\[2pt]0,&x=0\end{cases}", 40, BLUE), 1.85))
        self.wipe(on(law), t=0.8)
        f.jump(FLAT)
        self.go({m.op: win(1.0, 0.0, 0.3) for m in (*self.plot, self.ticks["flat"])}, self.draw_in(self.flat), t=1.6)
        self.until_phrase("նրա բոլոր ածանցյալները")
        any_x = self.new(col(tex(r"x\neq0:\ \ f^{(k)}(x)=Q_k\!\left(\tfrac{1}{x}\right)e^{-1/x^2}", 34), 0.72))
        at_0 = self.new(col(tex(r"f^{(k)}(0)=0", 42), -0.02))
        book = self.new(col(label(W["proof"], 22, MUTED), -0.55))
        self.go({any_x.op: win(1.0, 0.0, 0.5), at_0.op: win(1.0, 0.35, 0.8), book.op: win(1.0, 0.6, 1.0)}, t=1.3)
        self.until_phrase("բոլոր բազմանդամներն էլ")
        self.go(self.draw_in(self.zero), self.row_zero.to("n", 1), t=1.0)
        self.until_phrase("զրոյից դուրս")
        gap = f.gap(flat_f, lambda x: 0.0, 1.0, 7.0)
        gap.k.x.set_value(0.3)
        dots = [f.dot(lambda v, y=y: (1, y), INK) for y in (0.0, math.exp(-1))]
        two = self.new(col(tex(r"P_n(1)=0,\qquad f(1)=\tfrac{1}{e}\approx0{,}368", 36), -1.28))
        self.go({gap.op: win(1.0, 0.0, 0.1), gap.k.x: win(1.0, 0.0, 0.6), self.flat.k.lit: pulse(0.8)}, {m.op: win(1.0, 0.55, 0.8) for m in dots},
                {two.op: win(1.0, 0.5, 1.0)}, t=1.6)
        self.until_phrase("Անդամները զրո են")
        self.go({self.zero.k.lit: pulse()}, *self.swell(*self.row_zero.t, s=1.4), t=1.2)
        self.until_phrase("սխալանքը չի փոխվում")
        for n in (1, 10, 100):                                                # a new degree, the same line, the same gap
            self.go(self.row_zero.to(n, 1), {gap.k.lit: 1.0, self.zero.k.lit: 1.0}, t=0.45)
            self.go({gap.k.lit: 0.0, self.zero.k.lit: 0.0}, t=0.35)
        self.until_phrase("հենց սխալանքը")
        formula = col(tex(r"P_n(x)\to f(x)\iff r_n(x)\to0", 38), -2.12, dx=0.14, width=4.35)
        end = self.new(formula, around(formula, 0.14), col(words(W["x_fixed"], 22, MUTED), -2.76, dx=0.12))
        self.go(on(end), t=0.7)
        self.finish_beat(hold=0.5)

    # ================================================================ the final task

    def b_task_ask(self):
        x = COL + 0.1
        self.beat("task_ask")
        self.until_phrase("Վերջին խնդիրը")
        self.card = self.new(bracket(*CARD))
        head = self.new(left_at(label(W["last"], 36), -6.5, 2.2))
        self.wipe(on(head), t=0.8)
        self.until_phrase("կոսինուս մեկ հինգերորդը")
        cos_ = self.new(left_at(tex(r"\cos\frac15\approx\ ?", 62, BLUE), -5.9, 0.95))
        self.go(on(cos_), t=0.6)
        self.until_phrase("մեկ տասհազարերորդից")
        need = self.new(left_at(side_by_side(label(W["error"], 30), tex(r"<\frac{1}{10\,000}", 46, RED), buff=0.25), -5.9, -0.45))
        self.go(on(need), t=0.6)
        self.until_phrase("ամենափոքր աստիճանը")
        text = left_at(label(W["smallest"], 30), -5.9, -1.80)
        self.n_ask = self.new(left_at(tex(r"n=\ ?", 52, ORANGE), text.get_right()[0] + 0.3, -1.80))
        smallest = self.new(text)
        self.go(on(smallest, self.n_ask), t=0.6)
        self.until_phrase("Տվյալներն")
        xs = [x + 0.25 + 0.74 * i for i in range(6)]
        title = self.new(left_at(fit(label(W["cos_derivatives"], 22, MUTED), 4.25), x, 2.32), *[tex(str(i), 28, MUTED).move_to([q, 1.90, 0]) for i, q in enumerate(xs)])
        self.orders = [self.new(tex(s, 38, BLUE).move_to([q, 1.46, 0])) for s, q in zip(("1", "0", "-1", "0", "1", "0"), xs)]
        at = self.new(left_at(tex(r"x=\tfrac{1}{5}:", 36, MUTED), x, 0.82))
        self.sizes = [self.new(left_at(tex(rf"\frac{{x^{k}}}{{{k}!}}=\frac{{1}}{{{v}}}", 35), a, b)) for k, v, a, b in
                      ((2, "50", x, 0.02), (3, "750", x + 2.22, 0.02), (4, r"15\,000", x, -1.02), (5, r"375\,000", x + 2.22, -1.02))]
        self.go(on(self.card), {title.op: win(1.0, 0.0, 0.5), at.op: win(1.0, 0.4, 0.9)}, {m.op: win(1.0, 0.1, 0.6) for m in self.orders}, {m.op: win(1.0, 0.45, 1.0) for m in self.sizes}, t=1.3)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["choose"])
        self.go(on(stop), t=0.5)
        self.think(THINK["task_ask"])
        self.task = (stop, (head, cos_, need, smallest))

    def b_task_answer(self):
        f = self.field
        stop, left = self.task
        self.beat("task_answer")
        self.until_phrase("Երկրորդը՝ հենց")
        two = self.new(left_at(tex("n=2", 52, ORANGE), self.n_ask.get_left()[0], -1.80))
        self.go(off(stop, self.n_ask), on(two), t=0.5)
        self.go(*self.swell(two, s=1.2), t=0.7)
        f.jump(TASK)
        self.wave.k.phase.set_value(0.0)
        self.go({m.op: win(0.0, 0.0, 0.45) for m in (*left, two)}, {m.op: win(1.0, 0.4, 1.0) for m in (*self.plot, self.ticks["task"], self.wave)}, t=0.9)
        self.go(self.row_cos.to(2, 2), self.draw_in(self.second), t=0.8)
        self.until_phrase("Երրորդ աստիճանի անդամ")
        box_3, box_4 = self.new(around(self.orders[3], 0.13, width=3)), self.new(around(self.sizes[2], 0.10, width=3))
        x, y1, y2 = -6.4, -1.10, -2.15
        same = self.new(left_at(tex(r"P_2=P_3\ \Rightarrow\ r_2=r_3", 40), x, y1))
        self.go(on(box_3), t=0.4)
        self.go(on(same), t=0.6)
        self.until_phrase("չորրորդ աստիճանն է")
        law = self.new(left_at(tex(r"|r_3(x)|\le\frac{x^4}{4!}", 42), x, y2))
        self.go(off(box_3), on(law, box_4), t=0.6)
        self.until_phrase("մեկ տասնհինգհազարերորդից")
        small = self.new(left_at(tex(r"\frac{1}{15\,000}<\frac{1}{10\,000}", 42), -2.55, y2), check_at(1.15, y2))
        self.go(on(small), t=0.6)
        self.until_phrase("Զրոյական և առաջին")
        fail = self.new(left_at(tex("P_0=P_1=1", 40, ORANGE), x, y1), left_at(tex(r"1-\cos\tfrac15\ge\tfrac{1}{50}-\tfrac{1}{15\,000}>\tfrac{1}{10\,000}", 40), x, y2), cross_at(x + 2.9, y1, 0.17))
        flat_line = f.seg(lambda v: ((-2.2, 1), (2.2, 1)), ORANGE, 3.0, 0.3)
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (same, law, small, box_4)}, {fail.op: win(1.0, 0.4, 1.0), flat_line.op: win(0.8, 0.4, 1.0)}, t=1.0)
        self.until_phrase("մեկ հանած մեկ հիսուներորդ")
        formula = left_at(tex(r"\cos\tfrac15\approx1-\frac{1}{50}=0{,}98", 46), x + 0.2, -1.55)
        answer = self.new(formula, around(formula, 0.18))
        dot, guide = f.dot(lambda v: (0.2, math.cos(0.2)), INK), f.guide(0.2, math.cos(0.2))
        self.go({fail.op: win(0.0, 0.0, 0.4), flat_line.op: win(0.0, 0.0, 0.4), answer.op: win(1.0, 0.4, 1.0)}, on(guide, dot), t=1.0)
        self.wait(0.8)
        true = self.new(left_at(tex(r"\cos\tfrac15\approx0{,}98007", 34, BLUE), x + 0.2, -2.62))
        self.go(on(true), t=0.6)
        self.finish_beat(hold=0.3)

    # ================================================================ takeaway and the open question

    def b_takeaway(self):
        x = -4.25
        self.beat("takeaway")
        self.wipe(t=0.5)
        card = self.new(frame(-4.65, 4.65, -3.10, 3.35))
        one = [self.new(left_at(words(W["take_1"], 25), x, 2.90)),
               self.new(left_at(tex(r"P_n^{(k)}(x_0)=f^{(k)}(x_0),\ k\le n;\qquad a_k=\frac{f^{(k)}(x_0)}{k!}", 36, ORANGE), x, 2.12))]
        two = [self.new(left_at(words(W["take_2"], 25), x, 1.05)), self.new(left_at(tex(r"\frac{r_n(x)}{(x-x_0)^n}\to0,\quad x\to x_0", 36), -0.75, 1.05))]
        three = [self.new(left_at(words(W["take_3"], 25), x, 0.12)), self.new(left_at(tex(r"|r_n(x)|\le\frac{M\,|x-x_0|^{n+1}}{(n+1)!}", 36, RED), x, -0.65)),
                 self.new(left_at(tex(r"|f^{(n+1)}(t)|\le M", 30, MUTED), 0.35, -0.65))]
        ask = self.new(left_at(tex(r"n=\ ?", 40, ORANGE), 3.05, -0.65))
        final = [self.new(m) for m in left_at(parts((r"P_n(x)\to f(x)", INK), (r"\iff", INK), (r"r_n(x)\to0", INK), size=40), x + 0.1, -2.42)]
        head, box = self.new(left_at(words(W["take_4"], 25), x + 0.1, -1.78)), self.new(frame(x - 0.12, 4.37, -2.88, -1.42))
        quiet = 0.5                                                           # the lines that are not spoken about
        self.until_phrase("Գործակիցն ածանցյալն է")
        self.go(on(card, *one), t=0.7)
        self.until_phrase("Պեանոն ասում է")
        self.go(on(*one, a=quiet), on(*two), t=0.7)
        self.until_phrase("Լագրանժը տալիս է")
        self.go(on(*two, a=quiet), on(*three), t=0.7)
        self.until_phrase("ընտրում ենք աստիճանը")
        self.go(on(ask), t=0.5)
        self.go(*self.swell(ask, s=1.25), t=0.8)
        self.until_phrase("ֆիքսված իքսի համար")
        self.go(on(*three, ask, a=quiet), on(head, box, *final), t=0.8)
        self.until_phrase("բազմանդամները ձգտում են")
        self.go(*self.swell(final[0], s=1.08), t=1.2)
        self.until_phrase("այն և միայն այն")
        self.go(*self.swell(final[1], s=1.2), t=1.1)
        self.until_phrase("մնացորդային անդամը")
        self.go(*self.swell(final[2], s=1.12, left=True), t=1.2)
        self.go(on(*one, *two, *three, ask), t=0.7)
        self.finish_beat()
        self.takeaway = (card, one, two, three, ask, head, final, box)

    def b_closing(self):
        f = self.field
        self.beat("closing")
        self.until_phrase("Մի հարց տանը մտածելու համար")
        card, one, two, three, best, head, final, box = self.takeaway         # the card stays until the last frame: narrow, but as tall as it can be
        edge = -6.66

        def move(m, s, y, x=edge):
            return m.animate.scale(s).move_to([x + 0.5 * s * m.width, y, 0])

        def reframe(m, x0, x1, y0, y1):
            return m.animate.stretch_to_fit_width(x1 - x0).stretch_to_fit_height(y1 - y0).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])

        line = VGroup(*final)
        old, new = np.array([line.get_left()[0], line.get_center()[1], 0]), np.array([edge + 0.12, -2.62, 0])
        self.go(off(three[2]), t=0.2)
        self.play(reframe(card, -6.90, -0.60, -3.20, 3.35), move(one[0], 0.73, 2.95), move(one[1], 0.77, 2.15), move(two[0], 0.73, 1.15), move(two[1], 0.80, 1.15, -4.25),
                  move(three[0], 0.73, 0.28), move(three[1], 0.88, -0.56), move(best, 0.95, -0.56, -2.45), move(head, 0.76, -2.05, edge + 0.12),
                  *[m.animate.scale(0.95, about_point=old).shift(new - old) for m in final], reframe(box, -6.76, -0.74, -3.04, -1.76), run_time=1.2)
        three[2].move_to([edge + 0.5 * three[2].width, -1.36, 0])             # it does not cross the fraction on its way
        x = -0.35
        home = self.new(left_at(fit(label(W["home"], 31), 7.0), x, 3.05))
        self.go(on(home, three[2]), t=0.6)
        self.until_phrase("Ահա կոտորակ")
        law = self.new(left_at(tex(r"f(x)=\frac{1}{1+x^2}", 48, BLUE), x, 2.05))
        self.go(on(law), t=0.6)
        f.jump(END)
        f.side_x = -0.27
        self.go(on(*self.plot, self.ticks["end"]), self.draw_in(self.bell), t=1.8)
        self.until_phrase("ամենուրեք ողորկ է")
        self.beat_of(self.bell.k.lit, 1.1)
        self.until_phrase("Ո՞ր իքսերի համար")
        ask = [self.new(left_at(words(q, 27), x, y)) for q, y in zip(W["home_q"], (1.10, 0.55))]
        what = self.new(tex("?", 56).move_to([4.15, -2.72, 0]))                             # it stands still, under the graph
        start = self.new(left_at(tex("x_0=0", 32, MUTED), 0.45, -2.72))
        self.go(on(ask[0], what, start), t=0.7)
        self.until_phrase("գրաֆիկն այդ մասին")
        say = self.new(left_at(label(W["comments"], 24, MUTED), x, -3.25))
        self.go(on(ask[1], say), t=0.6)
        self.beat_of(self.bell.k.lit, 1.6)
        self.finish_beat(hold=2.0)
