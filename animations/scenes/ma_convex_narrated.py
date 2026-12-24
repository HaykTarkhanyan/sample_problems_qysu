"""Beads on a wire: convex functions and Jensen's inequality, for students who work along (script:
math_analysis/active_videos/convex/PLAN.md, version 2; narration/ma_convex.hy.json, 22 beats, six stops).

Three beads on a bent wire, can their centre of gravity fall below it (stop); how a centre is computed (stop); the weight flows along
the chord, convex; four beads and the walk of the centre; which line proves it (stop), the tangent rolls under the centre; Jensen;
x^3 breaks it (stop); f'' >= 0, and the concave case; the means (stop); the triangle with the largest sum of sines (stop); takeaway;
a question for the comments.

Steps (from animations/; PY = the main checkout's .venv python; everything heavier than these two runs on the bench):
    PY tools/non_essential/check_anchors.py scenes/ma_convex_narrated.py narration/ma_convex.hy.json
    PY tools/non_essential/draft_narration.py narration/ma_convex.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/ma_convex_narrated.py MaConvexNarrated
    NARRATION_DRAFT=1 MA_FROM=many MA_TO=many PY tools/render_check.py scenes/ma_convex_narrated.py MaConvexNarrated
MA_FROM / MA_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations. About 8:40 of
video; the drawing layer is in ma_convex_stage.py.
"""
import os
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_convex_stage import (  # noqa: E402
    BLUE, INK, LEFT, MUTED, ORANGE, RED, ConvexBase, Digits, Drawn, Load, Plot, Rulers, Shown, VGroup, VMobject, around, check_at, corners,
    cross_at, dashes, discs, ease_in_out_sine, emblem, emblem_line, fit, frame, label, left_at, linear, lines, off, on, parts, plate, strokes,
    tex, win, words,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": ("Ուլունքներ", "մետաղալարի վրա"),
    "where": ("Որտե՞ղ է դրանց", "ծանրության կենտրոնը"),
    # stops
    "choose": "Դադար տվեք և ընտրեք", "compute": "Դադար տվեք և հաշվեք", "find": "Դադար տվեք և գտեք", "solve": "Դադար տվեք և լուծեք",
    "below_q": ("Կարո՞ղ է կենտրոնն ընկնել", "մետաղալարից ներքև"),
    "opt_1": ("այո, եթե ամենացածր", "ուլունքը շատ ծանր է"), "opt_2": ("այո, եթե տեղերը", "հարմար ընտրենք"), "opt_3": ("ոչ, երբեք",),
    "example": ("Սա օրինակ է,", "ապացույցն առջևում է"),
    # the centre
    "place": "տեղը", "height": "բարձրությունը", "any_w": "Ցանկացած $w$ կշռի դեպքում",
    "find_centre": "Գտեք կենտրոնը",
    "lam": "$\\lambda$՝ աջ ուլունքի բաժինը", "total": "ընդհանուր կշիռը", "chord": "լար",
    "convex": "ուռուցիկ", "concave": "գոգավոր",
    "def_1": ("$f$-ը $X$ միջակայքում", "ուռուցիկ է, եթե ցանկացած", "$x,y\\in X$,  $0\\le\\lambda\\le 1$ համար"),
    "warn": ("Այլ գրքերում այս բառը կարող է", "հակառակը նշանակել։"),
    "share": "ուլունքի բաժինը",
    # the line
    "line": "ուղիղ՝", "line_mean": ("ուղղի բարձրությունների", "միջինը՝"), "from_line": ("կենտրոնի բարձրությունը", "ուղղից հաշված՝"),
    "which": ("Ո՞րն է ապացուցում, որ", "կենտրոնը գրաֆիկից", "ներքև չէ"),
    "not_enough": "ճիշտ է, բայց քիչ է", "second_heights": ("Երբ $\\bar x=1$, ուլունքների", "բարձրությունը $\\ell_2$ ուղղից՝"),
    "tangent_at": "$x^2$-ու շոշափողը $\\bar x$ կետում՝",
    # Jensen
    "jensen": ("Յենսենի", "անհավասարություն"),
    "cond_x": ("$f$-ն ուռուցիկ է", "$X$ բաց միջակայքում, $x_i\\in X$"),
    "theorem": ("Այդպիսի ուղիղ միշտ", "գոյություն ունի՝ թեորեմ $8.4'$,", "Մուսոյանի գիրքը"),
    # x^3
    "wish": ("Կենտրոնը՝", "գրաֆիկից ներքև"), "your_pair": "Ձեր զույգը ճիշտ է, եթե", "equal_w": "հավասար կշիռներ, $a\\ne b$",
    # the second derivative
    "slope_up": "թեքությունը չի նվազում", "right_of": "աջ կողմում", "left_of": "ձախ կողմում", "between": "$x\\ne\\bar x$, $c$-ն $\\bar x$-ի և $x$-ի միջև է",
    "minus_f": "$-f$-ն ուռուցիկ է՝", "so_f": "ուրեմն $f$-ի համար՝",
    # the means
    "graph_q": ("Ո՞ր գրաֆիկի վրա է բարձրությունը", "կենտրոնի տակ $\\sqrt{2\\cdot 8}=4$"),
    "t_f": "ֆունկցիան", "t_places": "տեղերը", "t_mid": "մեջտեղը", "t_high": "բարձրությունը",
    "geometric": "միջին երկրաչափական", "arithmetic": "միջին թվաբանական", "positive": "Դրական $a_1,\\dots,a_n$ թվեր",
    # the triangle
    "last": "Վերջին խնդիրը", "most": "Ամենաշատը որքա՞ն է",
    "l_f": "ֆունկցիան՝", "l_beads": "ուլունքները՝", "l_side": "կողմը՝", "not_above": "գրաֆիկից վեր չէ", "equal": "հավասար,",
    # takeaway
    "sum_up": "Ամփոփում", "open_x": "$X$-ը բաց միջակայք է,  $x_i\\in X$,  $\\alpha_i>0$,  $\\alpha_1+\\dots+\\alpha_n=1$",
    "take_1": "$f$-ն ուռուցիկ է՝", "take_1b": "կենտրոնը պահում է դրա տակի ուղիղը",
    "take_2": "$f$-ը գոգավոր է՝",
    "take_3": "Եթե $f$-ը կրկնակի դիֆերենցելի է $X$-ում՝", "iff_1": "$f''\\ge 0$  $\\Leftrightarrow$  ուռուցիկ", "iff_2": "$f''\\le 0$  $\\Leftrightarrow$  գոգավոր",
    "take_4": "Ապացույցի համար ընտրեք ֆունկցիան, տեղերը, կշիռները",
    # closing
    "home": ("Մի հարց տանը", "մտածելու համար"),
    "home_1": ("Երեք տարբեր տեղ,", "ուռուցիկ ֆունկցիա։", "Կարո՞ղ է կենտրոնը լինել", "գրաֆիկի վրա"),
    "home_2": ("Ի՞նչ տեսք պետք է", "ունենա այդ գրաֆիկը"),
    "comments": ("Պատասխանը գրեք", "մեկնաբանություններում"),
    "source": "Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1, 4.8",
}

BEATS = ["hook", "predict_ask", "predict_answer", "centre", "compute_ask", "compute_answer", "chord", "convex", "many", "line_ask",
         "line_answer", "jensen", "break_ask", "break_answer", "second", "concave", "means_ask", "means_answer", "task_ask", "task_answer",
         "takeaway", "closing"]
CHAPTERS = ["hook", "centre", "compute_ask", "many", "break_ask", "second", "concave", "means_ask", "task_ask", "takeaway"]
# they start from an empty screen (or build their own first picture)

COL = 2.40                                                 # left edge of the right column
WIDE = 4.40                                                # its width
BOX = (-6.05, 1.30, -2.95, 3.10)                           # the plot of x^2 on the screen
XR, YR = (-3.3, 4.5), (-2.0, 17.0)
X0 = -3.25                                                 # the graph of x^2 begins here
NAME_AT = (0.30, 13.6)                                     # and its formula stands here, inside the bowl

# ---------------------------------------------------------------- numbers: math_analysis/active_videos/convex/check_numbers.py
FOUR = (-2.0, 0.0, 2.0, 4.0)
WALK = [(25, 25, 25, 25), (5, 5, 10, 80), (80, 10, 5, 5), (1, 49, 49, 1), (2, 90, 4, 4), (25, 25, 25, 25)]
ROLL = [(25, 25, 25, 25), (5, 5, 10, 80), (80, 10, 5, 5), (25, 25, 25, 25)]


def square(x):
    return np.asarray(x, float) ** 2


def cube(x):
    return np.asarray(x, float) ** 3


def bowl(x):
    """Any convex function: f'' = 0,7 + 0,27 x > 0 for x > 0."""
    x = np.asarray(x, float)
    return 0.35 * (x - 1.0) ** 2 + 0.045 * x**3 + 0.4


def bowl_d(x):
    return 0.7 * (np.asarray(x, float) - 1.0) + 0.135 * np.asarray(x, float) ** 2


def bowl_c(m, x):
    """The c of Lagrange's theorem between m and x: f'(c) is the slope of the chord."""
    if abs(x - m) < 1e-6:
        return m
    q = (bowl(x) - bowl(m)) / (x - m)
    a, b = min(m, x), max(m, x)
    for _ in range(40):
        c = (a + b) / 2
        a, b = (c, b) if bowl_d(c) < q else (a, c)
    return (a + b) / 2


def route(stations, times):
    """Weights as a smooth function of the time, exactly the given ones at the given times, at rest at both ends."""
    t = np.array([times[0] - 0.5, *times, times[-1] + 0.5])
    y = np.array([stations[0], *stations, stations[-1]], float)
    f = PchipInterpolator(t, y)
    return lambda s: (lambda q: q / q.sum())(f(float(np.clip(s, times[0], times[-1]))))


def mix(a, b, u):
    return a + (b - a) * u


def col(mob, y, dx=0.0, width=None):
    """Into the right column, its left edge on the edge of the column."""
    fit(mob, (width or WIDE) - dx)
    return left_at(mob, COL + dx, y)


def ring_at(pl, place, r=0.13, color=INK, width=3.4):
    """A ring without filling round a data point."""
    def draw(s, v):
        x, y = pl.at(*place(v))
        s["ring"].put(discs(x, y, r), stroke=(color, width, v.a))
    return Drawn(draw, shapes=("ring",))


def le(a, b, size=40, sign=r"\le"):
    """BLUE sign ORANGE."""
    return parts((a, BLUE), (sign, INK), (b, ORANGE), size=size)


class MaConvexNarrated(ConvexBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_convex"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        start = max(BEATS.index(c) for c in CHAPTERS if BEATS.index(c) <= i)
        if start < i:
            self.next_section("before", skip_animations=True)
        for k in range(start, j + 1):
            if k == i and start < i:
                self.next_section("shown", skip_animations=False)
            getattr(self, f"b_{BEATS[k]}")()

    # ================================================================ the wire

    def wire(self):
        """The plot of x^2, the same place on the screen from the first frame to Jensen's inequality."""
        self.pl = pl = Plot(BOX, XR, YR)
        self.curve = pl.graph(lambda x, v: x**2, X0, np.sqrt(17.0), width=5.5)
        return pl

    def formula(self, pl):
        return self.new(tex("f(x)=x^2", 38, BLUE).move_to([float(pl.X(NAME_AT[0])), float(pl.Y(NAME_AT[1])), 0]))

    def three(self, pl):
        return Load(pl, square, (-2.0, 1.0, 4.0), (1, 1, 1), tags=((-0.24, -0.24), (0.27, -0.24), (0.29, -0.10)), digits=0)

    def b_hook(self):
        pl = self.wire()
        self.load = load = self.three(pl)
        for t in load.x:
            t.set_value(4.10)
        title = self.new(col(lines(W["title"], 36, step=0.62), 2.95))
        self.layers(self.curve, load.beads, load.tags)
        for m in (title, self.curve):                                         # something is there from the first frame
            m.op.set_value(1.0)
            m.follow()
        self.add(title)
        self.beat("hook")
        self.until_phrase("երեք ուլունք", lead=0.5)
        self.go({load.beads.op: win(1.0, 0.0, 0.12), load.x[0]: win(-2.0, 0.05, 0.72, ease_in_out_sine), load.x[1]: win(1.0, 0.25, 0.86, ease_in_out_sine),
                 load.x[2]: win(4.0, 0.80, 1.0)}, t=1.8)
        self.until_phrase("Մետաղալարը կշիռ չունի")
        self.go({self.curve.k.lit: 1.0}, t=0.6)
        self.go({self.curve.k.lit: 0.0}, on(load.tags), t=0.6)
        self.until_phrase("կարող ենք փոխել")
        self.run_to("Որտե՞ղ կլինի", {load.w[0]: win(4.0, 0.0, 0.35), load.w[1]: win(6.0, 0.3, 0.65), load.w[2]: win(3.0, 0.6, 0.95)})
        ask = self.new(col(lines(W["where"], 28), 0.75))
        mark = self.new(tex("?", 96, ORANGE).move_to([COL + 2.0, -0.75, 0]))
        self.go({ask.op: win(1.0, 0.0, 0.6), mark.op: win(1.0, 0.3, 1.0)}, t=0.8)
        self.go({w: 1.0 for w in load.w}, t=1.2)
        self.until_phrase("շատ հայտնի անհավասարություններ")
        a = self.new(col(le(r"\sqrt{ab}", r"\frac{a+b}{2}", 42), -2.05))
        b = self.new(col(tex(r"\sin A+\sin B+\sin C\ \le\ ?", 36), -3.05))
        self.go({mark.op: win(0.0, 0.0, 0.35), a.op: win(1.0, 0.25, 0.7), b.op: win(1.0, 0.55, 1.0)}, t=1.0)
        self.title_, self.ask_ = title, [ask, a, b]
        self.finish_beat()

    def option(self, i, rows, y):
        """An answer to choose: its number and one or two lines."""
        text = lines(rows, 26)
        fit(text, WIDE - 0.65)
        text.move_to([COL + 0.65, y, 0], aligned_edge=LEFT)
        return self.new(plate(i, COL + 0.24, y), text)

    def b_predict_ask(self):
        pl, load = self.pl, self.load
        self.beat("predict_ask")
        x = np.linspace(X0, np.sqrt(17.0), 120)
        edge = np.vstack([pl.at(x, x**2), [[pl.x1, pl.y1], [pl.x1, pl.y0], [pl.x0, pl.y0]], pl.at(x[:1], x[:1] ** 2)])
        self.under = Drawn(lambda s, v: s["area"].put(corners(edge), fill=(MUTED, 0.17 * v.a)), shapes=("area",))
        self.under.stays = True
        self.mobjects.insert(0, self.under)
        question = self.new(col(lines(W["below_q"], 28), 2.90))
        self.go(off(self.title_, *self.ask_), t=0.5)
        self.go(on(question), t=0.5)
        self.until_phrase("այս մետաղալարից ներքև")
        self.go(on(self.under), t=0.8)
        self.opts = [self.option(1, W["opt_1"], 1.60), self.option(2, W["opt_2"], 0.45), self.option(3, W["opt_3"], -0.55)]
        for m, phrase in zip(self.opts, ("Առաջին տարբերակ", "Երկրորդ", "Երրորդ")):
            self.until_word(phrase)
            self.go(on(m), t=0.6)
        self.question = question
        self.until_phrase("Դադար տվեք")
        self.think(W["choose"], 6.0)

    def until_word(self, phrase):
        """until_phrase for a phrase that comes from a list (check_anchors reads only literals; these are listed in PLAN.md)."""
        self.until_phrase(phrase)

    def b_predict_answer(self):
        pl, load = self.pl, self.load
        self.beat("predict_answer")
        self.layers(load.centre)
        good = self.new(check_at(COL + 3.15, -0.52, 52))
        self.go(on(good), t=0.3)
        self.go(on(load.centre), {load.centre.k.big: 1.0, self.opts[0].op: 0.45, self.opts[1].op: 0.45, self.under.op: 0.0}, self.ripple(pl.at(*load.bar()), ORANGE), t=0.6)
        self.go({load.centre.k.big: 0.0}, t=0.4)
        self.until_phrase("Ծանրացնենք ամենացածր")
        self.run_to("մոտենում է այդ ուլունքին", {load.w[1]: 16.0}, rate=ease_in_out_sine,
                    side=[("առաջին տարբերակը", {self.opts[0].op: 1.0}, 0.6)])
        left = pl.arrows(lambda v: [((1.0, load.bar()[1] - 0.36), (1.0, 1.0 + 0.72))], ORANGE, 3.2, 0.10)
        self.go({load.centre.k.big: 1.0}, on(left), t=0.6)
        self.go({load.centre.k.big: 0.0}, t=0.5)
        self.until_phrase("Սա դեռ ապացույց չէ")
        note = self.new(z := col(lines(W["example"], 28), -1.75), around(z, 0.18, color=MUTED))
        self.go(on(note), {self.opts[0].op: 0.45}, off(left), t=0.7)
        self.until_phrase("ցանկացած տեղերի համար")
        self.go({self.opts[1].op: 1.0}, t=0.5)
        self.leave = [note, good, self.question, *self.opts]
        self.finish_beat()

    # ================================================================ how a centre is computed

    def rulers(self, pl, xt=(-2, 0, 2, 4), yt=(0, 4, 8, 12, 16), loose=False):
        return Rulers(pl, xt, yt, tex("x", 34, MUTED), tex("y", 34, MUTED), loose=(("y", 0),) if loose else ())

    def b_centre(self):
        if not hasattr(self, "leave"):                                        # a part starts here
            pl = self.wire()
            self.load = self.three(pl)
            self.layers(self.curve, self.load.beads, self.load.tags, self.load.centre)
            for m in (self.curve, self.load.beads, self.load.tags, self.load.centre):
                m.op.set_value(1.0)
                m.follow()
            self.leave = []
        pl, load = self.pl, self.load
        self.beat("centre")
        self.rul = self.rulers(pl, loose=True)                                # the 0 on the left ruler gives its place to the 1 later
        self.go(off(*self.leave), on(self.rul.mob, *self.rul.loose.values()), {load.w[1]: 1.0}, t=0.9)
        self.until_phrase("ֆունկցիայի գրաֆիկ է")
        self.f_name = self.formula(pl)
        self.go(on(self.f_name), {self.curve.k.lit: 0.9}, t=0.6)
        self.go({self.curve.k.lit: 0.0}, t=0.5)

        self.until_phrase("կենտրոնի տեղն")
        xs, ys = np.array([-2.0, 1.0, 4.0]), np.array([4.0, 1.0, 16.0])
        down = Drawn(lambda s, v: s["d"].put(np.vstack([dashes(pl.at(a, b), pl.at(a, YR[0]), 0.08, 0.08) for a, b in zip(xs, ys)]), stroke=(MUTED, 2.4, 0.9 * v.a)), shapes=("d",))
        one = self.new(tex("1", 30, INK).move_to([float(pl.X(1)), self.rul.y0 - 0.33, 0]))
        self.low(down)
        place = self.new(col(words(W["place"], 26), 3.15))
        mean_x = [self.new(col(parts((r"\bar x=", INK), (a, INK), (b, INK), size=40), 2.35)) for a, b in ((r"\frac{-2+1+4}{3}", "=1"), (r"\frac{-2+2\cdot 1+4}{4}", "=1"))]
        self.go(on(down, one, place), {mean_x[0].op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.go(on(load.foot), t=0.5)
        self.until_phrase("բարձրությունների միջինը")
        side = Drawn(lambda s, v: s["d"].put(np.vstack([dashes(pl.at(a, b), pl.at(XR[0], b), 0.08, 0.08) for a, b in zip(xs, ys)]), stroke=(MUTED, 2.4, 0.9 * v.a)), shapes=("d",))
        low1 = self.new(tex("1", 30, INK).move_to([self.rul.x0 - 0.27, float(pl.Y(1)) + 0.02, 0]))
        self.low(side)
        height = self.new(col(words(W["height"], 26), 1.25))
        mean_y = [self.new(col(parts((r"\bar y=", ORANGE), (a, INK), (b, ORANGE), size=40), 0.45)) for a, b in ((r"\frac{4+1+16}{3}", "=7"), (r"\frac{4+2\cdot 1+16}{4}", "=5{,}5"))]
        self.go(off(down, load.foot, self.rul.loose[("y", 0)]), on(side, low1, height, load.side), {mean_y[0].op: win(1.0, 0.3, 0.9)}, t=0.9)

        self.until_phrase("Երկու անգամ ծանր")
        twice = self.new(tex(r"\times 2", 36, INK).move_to([float(pl.X(1)) + 0.78, float(pl.Y(1)) - 0.22, 0]))
        marks = self.new(*[around(m[1][k], 0.06, color=INK, width=2.6) for m, k in ((mean_x[0][0], 3), (mean_y[0][0], 2))])
        self.allow_overlap(marks)                                             # frames round one digit, on purpose
        self.go(off(side, load.side), on(twice, marks), {load.beads.k.pop: 0.5}, t=0.6)
        self.go({load.beads.k.pop: 0.0}, t=0.5)
        self.until_phrase("ընդհանուր կշռի վրա", lead=0.5)
        self.go(off(twice, marks), {mean_x[0].op: win(0.0, 0.0, 0.4), mean_y[0].op: win(0.0, 0.0, 0.4), mean_x[1].op: win(1.0, 0.4, 1.0), mean_y[1].op: win(1.0, 0.4, 1.0),
                                    load.w[1]: win(2.0, 0.3, 1.0)}, on(load.side), t=1.0)
        self.until_phrase("Որքան էլ ծանրացնենք")
        any_w = self.new(col(words(W["any_w"], 25), -0.85))
        gen = self.new(col(parts((r"\bar y", ORANGE), (r"-1=\frac{18}{w+2}>0", INK), size=40), -1.65))
        self.go(on(any_w, gen), off(load.side), t=0.6)
        self.run_to("վեր է", {load.w[1]: 16.0}, rate=ease_in_out_sine, least=1.5, lead=0.0)
        self.finish_beat()

    def low(self, *mobs):
        """Guides: they come in under everything else."""
        for m in mobs:
            m.low = True

    def b_compute_ask(self):
        self.beat("compute_ask")
        self.clear_all(t=0.4)
        self.pl = pl = self.wire()
        self.rul = self.rulers(pl)
        self.f_name = self.formula(pl)
        self.load = load = Load(pl, square, (0.0, 4.0), (1, 3), tags=((0.0, -0.37), (0.29, -0.08)))
        self.layers(self.rul.mob, self.curve, load.beads, load.tags)
        self.go(on(self.rul.mob, self.curve, self.f_name), t=0.7)
        self.until_phrase("Ուլունքները երկուսն են")
        self.pair = self.new(tex("(0;0)", 30, MUTED).move_to([float(pl.X(0)) - 0.80, float(pl.Y(0)) - 0.10, 0]),
                             tex("(4;16)", 30, MUTED).move_to([float(pl.X(4)) - 0.80, float(pl.Y(16)) + 0.12, 0]))
        self.go({load.beads.op: win(1.0, 0.0, 0.6), self.pair.op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.until_phrase("կշիռը մեկ է")
        self.go(on(load.tags), {load.tags.k.big: 0.6}, t=0.5)
        self.go({load.tags.k.big: 0.0}, t=0.4)
        self.until_phrase("դրվածինը՝ երեք")
        self.go({load.tags.k.big: 0.6}, t=0.4)
        self.go({load.tags.k.big: 0.0}, t=0.4)
        self.until_phrase("Գտեք կենտրոնի տեղը")
        head = self.new(col(words(W["find_centre"], 30), 3.15))
        rx = self.new(col(tex(r"\bar x=\frac{w_1x_1+w_2x_2}{w_1+w_2}=\ ?", 38), 2.25))
        ry = self.new(col(tex(r"\bar y=\frac{w_1f(x_1)+w_2f(x_2)}{w_1+w_2}=\ ?", 38), 1.05))
        more = self.new(col(tex(r"f(\bar x)=\ ?", 34, MUTED), 0.05))
        self.go({head.op: win(1.0, 0.0, 0.4), rx.op: win(1.0, 0.2, 0.7), ry.op: win(1.0, 0.5, 1.0), more.op: win(1.0, 0.7, 1.0)}, t=1.2)
        self.asked = [head, rx, ry, more]
        self.until_phrase("Դադար տվեք")
        self.think(W["compute"], 8.0)

    def b_compute_answer(self):
        pl, load = self.pl, self.load
        self.beat("compute_answer")
        self.layers(load.centre)
        self.low(load.foot, load.side)
        head, rx, ry, more = self.asked
        ax = self.new(col(parts((r"\bar x=", INK), ("3", INK), size=46), 2.25))
        ay = self.new(col(parts((r"\bar y=", ORANGE), ("12", ORANGE), size=46), 1.05))
        self.go({rx.op: win(0.0, 0.0, 0.4), ax.op: win(1.0, 0.4, 1.0)}, on(load.centre, load.foot), t=0.6)
        self.until_phrase("բարձրությունը՝ տասներկու")
        self.go({ry.op: win(0.0, 0.0, 0.4), ay.op: win(1.0, 0.4, 1.0)}, on(load.side), self.ripple(pl.at(3, 12), ORANGE), t=0.7)
        self.until_phrase("Երկու գումարն էլ բաժանում")
        bx = self.new(col(tex(r"\bar x=\frac{1\cdot 0+3\cdot 4}{4}=3", 40), 2.25))
        by = self.new(col(parts((r"\bar y", ORANGE), (r"=\frac{1\cdot 0+3\cdot 16}{4}=", INK), ("12", ORANGE), size=40), 1.05))
        self.go({ax.op: win(0.0, 0.0, 0.4), ay.op: win(0.0, 0.0, 0.4), bx.op: win(1.0, 0.4, 1.0), by.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("երկու և ութ")
        wrong = ring_at(pl, lambda v: (2.0, 8.0), 0.15, MUTED)
        cross = self.new(cross_at(*(pl.at(2, 8)), 0.17, 5))
        at = self.new(tex("(2;8)", 32, MUTED).move_to([float(pl.X(2)) - 0.68, float(pl.Y(8)) + 0.05, 0]))
        self.go(on(wrong, at), {cross.op: win(1.0, 0.5, 1.0)}, t=0.8)
        self.until_phrase("գրաֆիկի բարձրությունն այս")
        self.blue = pl.spot(lambda v: (3.0, 9.0), BLUE, 0.10)
        nine = self.new(col(tex("f(3)=9", 42, BLUE), 0.05))
        self.go({more.op: win(0.0, 0.0, 0.4), nine.op: win(1.0, 0.4, 1.0)}, on(self.blue), off(wrong, cross, at), self.ripple(pl.at(3, 9), BLUE), t=0.7)
        self.until_phrase("երեքով վեր է")
        gap = pl.arrows(lambda v: [((3.0, 9.45), (3.0, 11.55))], INK, 4.0, 0.14)
        gap.k.u.set_value(0.0)
        diff = self.new(col(parts(("12", ORANGE), ("-", INK), ("9", BLUE), ("=3", INK), size=42), -0.75))
        self.go({gap.op: win(1.0, 0.0, 0.1), gap.k.u: 1.0}, on(diff), t=0.8)
        self.leave = [head, bx, by, nine, diff, gap, self.blue, load.foot, load.side]
        self.finish_beat()

    # ================================================================ the chord, convex

    def b_chord(self):
        pl, load = self.pl, self.load
        self.beat("chord")
        lam = load.w[1]
        name = self.new(col(words(W["lam"], 26), 3.10))

        def live(s, v):
            s["n"].put(Digits.text(f"{lam.get_value() / 4:.2f}".replace(".", ","), COL + 0.80, 2.30, 42)[0], fill=(INK, v.a))
        value = Drawn(live, shapes=("n",))
        eq = self.new(left_at(tex(r"\lambda=", 42), COL, 2.42))
        self.go(off(*self.leave), t=0.5)
        self.until_phrase("կշիռը քիչ-քիչ տեղափոխենք")
        way = self.new(self.bow(pl.at(4, 16) + [-0.30, 0.22], pl.at(0, 0) + [-0.16, 0.34], -0.75))
        self.go(on(way, name, eq, value), off(self.pair), t=0.8)
        self.until_phrase("չի փոխվում")
        total = self.new(col(words(W["total"], 26), 1.55), left_at(tex("w_1+w_2=4", 38), COL, 1.00))
        self.go(on(total), t=0.6)
        track = Drawn(lambda s, v: s["t"].put(corners(np.stack([pl.at(3, 12), pl.at(*load.bar())])), ORANGE, 5.0, v.a, glow=0.35), glows=("t",))
        self.mobjects.insert(self.mobjects.index(load.beads), track)
        track.stays = True
        self.until_phrase("Կենտրոնը սահում է")
        track.op.set_value(1.0)
        bar_x = self.new(col(parts((r"\bar x=(1-\lambda)\cdot 0+\lambda\cdot 4", INK), (r"=4\lambda", INK), size=36), 0.05))
        bar_y = self.new(col(parts((r"\bar y", ORANGE), (r"=(1-\lambda)\cdot 0+\lambda\cdot 16", INK), (r"=16\lambda", INK), size=36), -0.65))
        self.run_to("երբ կշռի կեսը", {load.w[1]: 2.2, load.w[0]: 1.8}, {way.op: win(0.0, 0.0, 0.2), bar_x.op: win(1.0, 0.15, 0.35), bar_y.op: win(1.0, 0.3, 0.5)}, rate=ease_in_out_sine)
        half = self.new(tex(r"\lambda=\tfrac12", 36).move_to([float(pl.X(2)) - 0.85, float(pl.Y(8)) + 0.12, 0]))
        ring = ring_at(pl, lambda v: (2.0, 8.0), 0.20, MUTED)
        now = self.renderer.time
        total_t = self.due("Գրաֆիկի երկու կետը") - now
        self.go({load.w[1]: 0.2, load.w[0]: 3.8, half.op: win(1.0, 0.02, 0.15), ring.op: win(1.0, 0.02, 0.15)}, t=max(2.5, total_t), rate=lambda u: ease_in_out_sine(u))
        self.until_phrase("կոչվում է լար")
        self.chord_ = pl.seg(lambda v: ((0, 0), (4, 16)), ORANGE, 3.0, 0.0)
        self.mobjects.insert(self.mobjects.index(track), self.chord_)
        self.chord_.stays = True
        self.chord_.k.u.set_value(0.0)
        word = self.new(label(W["chord"], 30, ORANGE).move_to([float(pl.X(1.0)) - 0.42, float(pl.Y(4)) + 0.42, 0]))
        self.go({self.chord_.op: win(1.0, 0.0, 0.1), self.chord_.k.u: 1.0, word.op: win(1.0, 0.4, 1.0)}, off(half, ring), t=1.0)
        self.leave = [name, eq, value, total, bar_x, bar_y, track]
        self.chord_word = word
        self.finish_beat()

    def bow(self, a, b, bend):
        """A curved arrow from a to b (screen points)."""
        a, b = np.asarray(a, float), np.asarray(b, float)
        d = b - a
        side = np.array([-d[1], d[0]]) / np.linalg.norm(d)
        t = np.linspace(0, 1, 40)[:, None]
        p = a + t * d + 4 * t * (1 - t) * bend * side
        e = (p[-1] - p[-4]) / np.linalg.norm(p[-1] - p[-4])
        n = np.array([-e[1], e[0]])
        m = VMobject(stroke_color=INK, stroke_width=3.4)
        m.points = np.vstack([corners(p), corners([b - 0.18 * e + 0.09 * n, b, b - 0.18 * e - 0.09 * n])])
        return m

    def b_convex(self):
        pl, load = self.pl, self.load
        self.beat("convex")
        xs = np.array([0.8, 1.6, 2.4, 3.2])
        up = pl.arrows(lambda v: [((q, q * q + 0.25), (q, 4 * q - 0.25)) for q in xs], INK, 3.0, 0.11)
        up.k.u.set_value(0.0)
        self.go(off(*self.leave, load.centre), t=0.4)
        self.until_phrase("գրաֆիկից ներքև չէ")
        self.go({up.op: win(1.0, 0.0, 0.1), up.k.u: 1.0}, t=0.9)
        self.until_phrase("ցանկացած երկու կետի համար")
        pairs = [(-2.4, 0.6), (-1.6, 2.8), (0.9, 3.9)]
        more = [pl.seg(lambda v, a=a, b=b: ((a, a * a), (b, b * b)), ORANGE, 3.0, 0.0) for a, b in pairs]
        tips = pl.bead(lambda v: ([q for p in pairs for q in p], [q * q for p in pairs for q in p]), INK, 0.06)
        for m in more:
            m.k.u.set_value(0.0)
        self.go({up.op: win(0.0, 0.0, 0.2), load.beads.op: 0.4, load.tags.op: 0.0, self.chord_word.op: 0.0},
                {k: win(1.0, a, a + 0.02) for k, a in zip((m.op for m in more), (0.0, 0.3, 0.6))},
                {m.k.u: win(1.0, a, a + 0.4) for m, a in zip(more, (0.0, 0.3, 0.6))}, on(tips), t=1.8)
        self.until_phrase("կոչվում է ուռուցիկ")
        sign = self.new(emblem(True, COL + 0.60, 3.00), left_at(label(W["convex"], 34), COL + 1.45, 3.00))
        text = self.new(col(lines(W["def_1"], 27), 1.75))
        eq = self.new(col(tex(r"f((1-\lambda)x+\lambda y)", 38, BLUE), 0.62), col(parts((r"\le", INK), (r"(1-\lambda)f(x)+\lambda f(y)", ORANGE), size=38), 0.02))
        note = self.new(col(lines(W["warn"], 22, MUTED), -0.95))
        self.go({sign.op: win(1.0, 0.0, 0.4), text.op: win(1.0, 0.2, 0.6), eq.op: win(1.0, 0.45, 0.9), note.op: win(1.0, 0.75, 1.0)}, t=1.6)
        self.until_phrase("Իքս քառակուսին այդպիսին")
        why = self.new(col(tex(r"(1-\lambda)x^2+\lambda y^2", 34), -1.92), col(tex(r"-\,((1-\lambda)x+\lambda y)^2", 34), -2.50, dx=0.35), col(tex(r"=\lambda(1-\lambda)(x-y)^2\ge 0", 34), -3.08))
        self.go(on(why), t=0.8)
        self.finish_beat()

    # ================================================================ four beads

    def b_many(self):
        self.beat("many")
        self.clear_all(t=0.4)
        self.pl = pl = self.wire()
        self.rul = self.rulers(pl)
        self.load = load = Load(pl, square, FOUR, (25, 25, 25, 25), mode="%", tags=[(-0.25, -0.27), (0.0, -0.37), (0.29, -0.30), (0.28, 0.10)])
        self.tail = load.tail(2.4)
        self.layers(self.rul.mob, load.hull, self.curve, self.tail, load.beads, load.tags, load.centre)
        self.f_name = self.formula(pl)
        self.go(on(self.rul.mob, self.curve, self.f_name), t=0.6)
        self.until_phrase("ավելի շա՞տ են", lead=0.6)
        self.go({load.beads.op: win(1.0, 0.0, 0.6), load.tags.op: win(1.0, 0.4, 1.0)}, t=0.8)
        share = self.new(col(words(W["share"], 27), 2.95), col(tex(r"\alpha_i=\frac{w_i}{w_1+\dots+w_n}", 40), 2.10))
        self.go(on(share, load.centre), t=0.6)
        total = self.new(col(tex(r"\alpha_1+\alpha_2+\alpha_3+\alpha_4=1", 36), 1.10))
        self.go(on(total), t=0.5)
        t0 = self.due("փոխենք բոլոր կշիռները")
        end = self.due("Ի՞նչն է պահում", 0.1)
        near = self.due("գրեթե մինչև գրաֆիկը", 0.0)
        span = near - t0
        times = [0.0, 0.32 * span, 0.70 * span, near - t0 + 0.2, near - t0 + 0.55 * (end - near), end - t0]
        load.route = route(WALK, times)
        low = min(load.bar(load.route(q))[1] - load.bar(load.route(q))[0] ** 2 for q in np.linspace(0, times[-1], 400))
        assert low > 0.78, low                                                # the clear gap of the script
        self.until_phrase("փոխենք բոլոր կշիռները")
        self.tail.op.set_value(1.0)
        self.run_to("Ի՞նչն է պահում", {load.s: times[-1]}, rate=linear, lead=0.1, side=[("բազմանկյան մեջ", on(load.hull), 0.8)])
        self.go(off(self.tail), {load.centre.k.big: 1.0}, t=0.6)
        self.go({load.centre.k.big: 0.0}, t=0.5)
        self.leave = [share, total]
        load.route = None
        load.s.set_value(0.0)
        self.finish_beat(hold=1.0)

    def b_line_ask(self):
        pl, load = self.pl, self.load
        self.beat("line_ask")
        any_line = pl.ray(lambda v: (0.25, -1.0), INK, 4.0)
        any_line.k.u.set_value(0.0)
        self.go(off(load.hull, load.tags, *self.leave), {any_line.op: win(1.0, 0.3, 0.35), any_line.k.u: win(1.0, 0.3, 1.0)}, t=1.1)
        ell = self.new(tex(r"\ell", 38).move_to([pl.x1 + 0.22, float(pl.Y(0.12)), 0]))
        eq = self.new(col(tex(r"\ell(x)=kx+b", 38), 3.05))
        mean = self.new(col(lines(W["line_mean"], 25), 2.02), col(tex(r"\sum\alpha_i\,\ell(x_i)=k\bar x+b=\ell(\bar x)", 36), 1.02))
        self.go(on(ell, eq), t=0.5)
        self.go(on(mean), t=0.7)
        self.until_phrase("բարձրությունները հաշվենք")
        lift = pl.arrows(lambda v: [((q, 0.25 * q - 1.0), (q, q * q - 0.62)) for q in (-2.0, 2.0, 4.0)] + [((0.0, -1.0), (0.0, -0.45))], INK, 3.2, 0.13)
        mid = pl.arrows(lambda v: [((1.0, -0.75), (1.0, 5.6))], ORANGE, 4.2, 0.15)
        for m in (lift, mid):
            m.k.u.set_value(0.0)
            self.low(m)
        above = self.new(col(lines(W["from_line"], 25), 2.02), col(tex(r"\bar y-\ell(\bar x)=", 38, ORANGE), 1.12), col(tex(r"\sum\alpha_i\,(f(x_i)-\ell(x_i))\ \ge 0", 38), 0.40))
        self.go({mean.op: win(0.0, 0.0, 0.25), above.op: win(1.0, 0.25, 0.6), lift.op: win(1.0, 0.1, 0.12), lift.k.u: win(1.0, 0.1, 0.6), mid.op: win(1.0, 0.5, 0.52), mid.k.u: win(1.0, 0.5, 1.0)},
                t=1.9)
        self.until_phrase("կենտրոնի տեղը մեկն է")
        self.low(load.foot)
        one = self.new(tex("1", 32, INK).move_to([float(pl.X(1)), self.rul.y0 - 0.33, 0]))
        where = self.new(col(tex(r"\alpha_i=\tfrac14", 38), 3.05), left_at(tex(r"\bar x=1", 40), COL + 1.70, 3.05), left_at(tex(r"\bar y=6", 40, ORANGE), COL + 3.10, 3.05))
        self.go(off(any_line, ell, eq, above, lift, mid), on(load.foot, one), {where.op: win(1.0, 0.3, 1.0)}, t=0.8)
        self.until_phrase("Ահա երեք շոշափող")
        self.rays = [pl.ray(lambda v, k=k, b=b: (k, b), INK, 3.2) for k, b in ((0, 0), (2, -1), (4, -4))]
        ends = [(4.5, 0.0), (4.5, 8.0), (4.5, 14.0)]
        self.plates = [self.new(plate(i + 1, float(pl.X(a)) + 0.24, float(pl.Y(b)))) for i, (a, b) in enumerate(ends)]
        self.rows = [self.new(plate(i + 1, COL + 0.24, y), left_at(tex(s, 38), COL + 0.65, y)) for i, (s, y) in enumerate(zip(("y=0", "y=2x-1", "y=4x-4"), (2.25, 1.60, 0.95)))]
        for m in self.rays:
            m.k.u.set_value(0.0)
            m.low = True
        a = (0.0, 0.25, 0.5)
        self.go({m.op: win(1.0, q, q + 0.02) for m, q in zip(self.rays, a)}, {m.k.u: win(1.0, q, q + 0.45) for m, q in zip(self.rays, a)},
                {m.op: win(1.0, q + 0.3, q + 0.5) for m, q in zip(self.plates, a)}, {m.op: win(1.0, q, q + 0.3) for m, q in zip(self.rows, a)}, t=1.8)
        self.until_phrase("Ո՞րն է ապացուցում")
        self.question = self.new(col(lines(W["which"], 28), -0.45))
        self.go(on(self.question), t=0.7)
        self.where, self.one = where, one
        self.until_phrase("Դադար տվեք")
        self.think(W["choose"], 7.0)

    def b_line_answer(self):
        pl, load = self.pl, self.load
        m1, m2, m3 = self.rays
        self.beat("line_answer")
        good = self.new(check_at(COL + 3.05, 1.62, 50))
        self.go({m2.k.thick: 1.0, m2.k.lit: 0.9}, on(good), off(self.question), {m1.op: 0.5, m3.op: 0.5}, t=0.4)
        self.go({m2.k.lit: 0.0}, t=0.4)
        self.until_phrase("ճիշտ կենտրոնի տակ")
        ring = ring_at(pl, lambda v: (load.bar()[0], load.bar()[0] ** 2), 0.12, INK, 4.0)
        at_one = self.new(col(parts((r"\ell_2(1)=1=", INK), ("f(1)", BLUE), size=38), 0.05))
        self.go(on(ring, at_one), self.ripple(pl.at(1, 1), INK), t=0.7)
        self.until_phrase("Մյուս երկուսը")
        touch = [ring_at(pl, lambda v, q=q: (q, q * q), 0.27, INK, 3.0) for q in (0.0, 2.0)]
        zero = pl.bead(lambda v: (1.0, 0.0), INK, 0.08)
        self.go({m1.op: 1.0, m3.op: 1.0}, on(*touch), t=0.7)
        self.until_phrase("կենտրոնի տակ գրաֆիկից ցածր")
        both = self.new(col(tex(r"\ell_1(1)=\ell_3(1)=0", 38), -0.65))
        self.go(on(zero, both), off(*touch), self.ripple(pl.at(1, 0), INK), t=0.7)
        self.until_phrase("կենտրոնը զրոյից ներքև չէ")
        few = self.new(col(words(W["not_enough"], 26, MUTED), -1.20))
        self.go(on(few), {m1.op: 0.45, m3.op: 0.45}, t=0.5)
        self.until_phrase("Հիմա նորից փոխենք")
        gaps = self.new(col(lines(W["second_heights"], 25), 2.95), col(tex(r"9,\ \ 1,\ \ 1,\ \ 9", 38), 2.05), col(parts((r"\frac{9+1+1+9}{4}=", INK), ("5", ORANGE), ("=6-1", INK), size=38), 1.15))
        load.tags_at[1] = (0.0, 0.36)                                          # the tangent passes under this bead
        self.go(off(m1, m3, zero, both, few, at_one, good, self.where, self.one, *self.plates, *self.rows), on(gaps, load.tags), {load.tags.k.big: 0.5}, t=0.7)
        self.go({load.tags.k.big: 0.0}, t=0.5)

        roll = pl.ray(lambda v: (2 * load.bar()[0], -load.bar()[0] ** 2), INK, 5.6)
        roll.low = True
        text = self.new(col(words(W["tangent_at"], 25), -0.10), col(parts(("x^2", BLUE), (r"-(2\bar x x-\bar x^2)=(x-\bar x)^2\ge 0", INK), size=36), -0.78))
        self.until_phrase("Շոշափողը գլորվում է")
        roll.op.set_value(1.0)
        roll.follow()
        self.mobjects.insert(0, roll)
        m2.op.set_value(0.0)
        self.remove(m2)
        t0 = self.renderer.time
        end = self._t0 + self._dur + 0.2 - t0
        load.route = route(ROLL, [0.0, 0.33 * end, 0.76 * end, end])

        def held(s, v):
            x, _ = load.bar()                                                  # only where both ends are in the picture
            q = np.array([p for p in FOUR if 2 * x * p - x * x > YR[0] + 0.05])
            s["a"].put(strokes(pl.at(q, 2 * x * q - x * x), pl.at(q, q * q)) if len(q) else np.zeros((0, 3)), stroke=(INK, 3.2, v.a))
        arrows_ = Drawn(held, shapes=("a",))
        arrows_.low = True
        mid = pl.arrows(lambda v: [((load.bar()[0], load.bar()[0] ** 2 + 0.45), (load.bar()[0], load.bar()[1] - 0.42))], ORANGE, 4.0, 0.14)
        mid.low = True
        when = (self.due("Ոչ մի ուլունք դրանից") - t0) / end
        self.go({load.s: end, text.op: win(1.0, 0.05, 0.15), arrows_.op: win(1.0, when, when + 0.08), mid.op: win(1.0, 0.02, 0.1)}, t=end, rate=linear)
        load.route = None
        load.s.set_value(0.0)
        self.roll, self.ring, self.arrows_, self.mid = roll, ring, arrows_, mid
        self.leave = [gaps, text, arrows_, mid]
        self.finish_beat(hold=2.0)

    def b_jensen(self):
        pl, load = self.pl, self.load
        x, y = load.bar()
        self.beat("jensen")
        self.go(off(*self.leave, load.tags), t=0.7)
        self.until_phrase("տեղերի կշռավորված միջինը")
        nx = self.new(tex(r"\bar x", 38).move_to([float(pl.X(x)), self.rul.y0 - 0.36, 0]))
        sx = self.new(col(tex(r"\bar x=\alpha_1x_1+\dots+\alpha_nx_n", 38), 3.00))
        bt = self.new(col(tex(r"\min x_i\le\bar x\le\max x_i", 32, MUTED), 2.38))
        self.go(on(nx, sx), {bt.op: win(1.0, 0.5, 1.0)}, self.ripple([float(pl.X(x)), self.rul.y0, 0], INK), t=0.9)
        self.until_phrase("ֆունկցիայի արժեքը")
        self.blue = pl.spot(lambda v: (x, x * x), BLUE, 0.09)
        nf = self.new(tex(r"f(\bar x)", 38, BLUE).move_to([float(pl.X(x)) + 0.62, float(pl.Y(x * x)) - 0.08, 0]))
        low = self.new(col(tex(r"f(\bar x)", 48, BLUE), 0.35))
        self.go(on(self.blue, nf, low), t=0.6)
        self.until_phrase("արժեքների միջինից")
        ny = self.new(tex(r"\bar y", 38, ORANGE).move_to([float(pl.X(x)) - 0.36, float(pl.Y(y)) + 0.10, 0]))
        sy = self.new(col(parts((r"\bar y", ORANGE), (r"=\alpha_1f(x_1)+\dots+\alpha_nf(x_n)", INK), size=36), 1.52))
        rest = self.new(left_at(parts((r"\le", INK), (r"\bar y", ORANGE), size=48), low.get_right()[0] + 0.16, 0.35))
        self.go(on(ny, sy, rest), {load.centre.k.big: 0.8}, t=0.6)
        self.go({load.centre.k.big: 0.0}, t=0.5)
        self.until_phrase("Սա Յենսենի անհավասարությունն")
        name = self.new(col(lines(W["jensen"], 32, step=0.52), 2.90))
        full = VGroup(col(tex(r"f(\alpha_1x_1+\dots+\alpha_nx_n)", 38, BLUE), 1.62), col(parts((r"\le", INK), (r"\alpha_1f(x_1)+\dots+\alpha_nf(x_n)", ORANGE), size=38), 0.98))
        card = self.new(full, around(full, 0.17))
        cond = self.new(col(lines(W["cond_x"], 26), -0.02), col(tex(r"\alpha_i>0,\quad \alpha_1+\dots+\alpha_n=1", 34), -0.95))
        self.go({m.op: win(0.0, 0.0, 0.35) for m in (sx, bt, sy, low, rest)}, {name.op: win(1.0, 0.3, 0.7), card.op: win(1.0, 0.35, 0.8), cond.op: win(1.0, 0.6, 1.0)}, t=1.3)
        self.until_phrase("բաց միջակայքի ցանկացած")
        note = self.new(col(lines(W["theorem"], 23, MUTED), -2.25))
        self.go(on(note), {self.roll.k.lit: 1.0}, t=0.7)
        self.go({self.roll.k.lit: 0.0}, t=0.7)
        self.finish_beat()

    # ================================================================ x^3

    def cube_plot(self):
        self.pl = pl = Plot(BOX, (-2.15, 2.15), (-9.2, 8.6))
        self.rul = Rulers(pl, (-2, -1, 0, 1, 2), (-8, -4, 0, 4, 8), tex("x", 34, MUTED), tex("y", 34, MUTED))
        self.curve = pl.graph(lambda x, v: x**3, -2.05, 2.05, width=5.5)
        cross_lines = VMobject(stroke_color=MUTED, stroke_width=1.6, stroke_opacity=0.6)
        cross_lines.points = np.vstack([dashes(pl.at(0, -9.2), pl.at(0, 8.6), 0.06, 0.10), dashes(pl.at(-2.15, 0), pl.at(2.15, 0), 0.06, 0.10)])
        self.zero = self.new(cross_lines)
        self.zero.stays = True
        return pl

    def b_break_ask(self):
        self.beat("break_ask")
        self.clear_all(t=0.4)
        pl = self.cube_plot()
        self.layers(self.rul.mob, self.zero, self.curve)
        self.go(on(self.rul.mob, self.zero), t=0.7)
        self.until_phrase("Ահա իքս խորանարդը")
        self.curve.k.u.set_value(0.0)
        self.f_name = self.new(tex("f(x)=x^3", 38, BLUE).move_to([float(pl.X(0.95)), float(pl.Y(6.3)), 0]))
        self.go({self.curve.op: win(1.0, 0.0, 0.05), self.curve.k.u: 1.0, self.f_name.op: win(1.0, 0.6, 1.0)}, t=1.3)
        self.until_phrase("երկու հավասար կշռով")
        two = VMobject(stroke_width=0, fill_color=INK, fill_opacity=1)
        two.points = discs([COL + 0.35, COL + 2.45], [2.95, 2.95], 0.16)
        beads = self.new(two, tex(r"w_1=1", 34).move_to([COL + 1.15, 2.95, 0]), tex(r"w_2=1", 34).move_to([COL + 3.25, 2.95, 0]))
        places = self.new(left_at(tex(r"a=\ ?", 40), COL + 0.22, 2.20), left_at(tex(r"b=\ ?", 40), COL + 2.32, 2.20))
        self.go(on(beads), {places.op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.until_phrase("կենտրոնը գրաֆիկից ներքև լինի")
        wish = self.new(col(lines(W["wish"], 30), 0.42))
        self.go(on(wish), t=0.6)
        self.asked = [beads, places, wish]
        self.until_phrase("Դադար տվեք")
        self.think(W["find"], 8.0)

    def b_break_answer(self):
        pl = self.pl
        beads, places, wish = self.asked
        self.beat("break_answer")
        self.load = load = Load(pl, cube, (-2.0, 0.0), (1, 1))
        chord = pl.seg(lambda v: tuple((float(q), float(q) ** 3) for q in load.places()), ORANGE, 3.4, 0.2)
        gap = pl.seg(lambda v: ((load.bar()[0], load.bar()[1]), (load.bar()[0], load.bar()[0] ** 3)), RED, 5.0, 0.6)
        blue = pl.spot(lambda v: (load.bar()[0], load.bar()[0] ** 3), BLUE, 0.10)
        self.layers(chord, gap, load.beads, blue, load.centre)
        found = self.new(left_at(tex(r"a=-2", 40), COL + 0.22, 2.20), left_at(tex(r"b=0", 40), COL + 2.32, 2.20))
        self.go({places.op: win(0.0, 0.0, 0.4), found.op: win(1.0, 0.4, 1.0)}, on(load.beads), t=0.5)
        chord.k.u.set_value(0.0)
        self.go({chord.op: win(1.0, 0.0, 0.05), chord.k.u: 1.0}, t=0.6)
        self.until_phrase("Կենտրոնի բարձրությունը")
        bx = self.new(col(tex(r"\bar x=\frac{-2+0}{2}=-1", 38), 1.20))
        by = self.new(col(parts((r"\bar y", ORANGE), (r"=\frac{-8+0}{2}=", INK), ("-4", ORANGE), size=38), 0.12))
        self.go(off(wish), on(load.centre), {bx.op: win(1.0, 0.2, 0.7), by.op: win(1.0, 0.4, 1.0)}, self.ripple(pl.at(-1, -4), ORANGE), t=0.8)
        self.until_phrase("գրաֆիկինը՝ մինուս մեկ")
        fx = self.new(col(tex("f(-1)=-1", 38, BLUE), -0.75))
        self.go(on(blue, fx), t=0.5)
        self.until_phrase("կենտրոնը ներքև է")
        less = self.new(col(parts(("-4", ORANGE), ("<", RED), ("-1", BLUE), size=46), -1.65))
        self.go(on(gap, less), t=0.6)

        self.until_phrase("Եթե ձեր երկու")
        test = self.new(col(words(W["your_pair"], 28), 2.95), col(tex("a+b<0", 50), 2.15), col(words(W["equal_w"], 24, MUTED), 1.45))
        why = self.new(col(tex(r"\frac{a^3+b^3}{2}-\left(\frac{a+b}{2}\right)^3", 36), 0.35), col(tex(r"=\frac{3(a+b)(a-b)^2}{8}", 36), -0.70))
        self.go({m.op: win(0.0, 0.0, 0.35) for m in (found, beads, bx, by, fx, less)}, {test.op: win(1.0, 0.3, 0.7), why.op: win(1.0, 0.6, 1.0)}, t=1.1)

        self.until_phrase("Միայն դրական տեղերով")
        right = Drawn(lambda s, v: s["l"].put(corners(pl.path(cube, 0.0, 2.05)), BLUE, 7.5, v.a, glow=1.4), glows=("l",))
        left = Drawn(lambda s, v: s["l"].put(corners(pl.path(cube, -2.05, 0.0)), BLUE, 7.5, v.a, glow=1.4), glows=("l",))
        at = self.mobjects.index(self.curve) + 1
        for m in (right, left):
            m.stays = True
            self.mobjects.insert(at, m)
        self.go(off(gap, blue), t=0.3)
        self.go({load.x[1]: win(2.0, 0.0, 0.9, ease_in_out_sine), load.x[0]: win(1.0, 0.0, 1.0, ease_in_out_sine)}, t=1.5)
        sign = self.new(emblem(True, COL + 0.60, -2.15), left_at(label(W["convex"], 32), COL + 1.45, -2.15))
        self.go(on(right, sign), t=0.6)
        self.until_phrase("Զրոյից ձախ")
        two = [pl.seg(lambda v, a=a, b=b: ((a, a**3), (b, b**3)), ORANGE, 3.4, 0.2) for a, b in ((-1.95, -0.25), (-1.55, 0.0))]
        for m in two:
            m.k.u.set_value(0.0)
        self.go(off(right, sign, load.beads, load.centre, chord), on(left), t=0.6)
        self.go({two[0].op: win(1.0, 0.0, 0.05), two[0].k.u: win(1.0, 0.0, 0.6), two[1].op: win(1.0, 0.4, 0.45), two[1].k.u: win(1.0, 0.4, 1.0)}, t=1.1)
        self.finish_beat()

    # ================================================================ the second derivative

    def b_second(self):
        self.beat("second")
        self.clear_all(t=0.4)
        M = 1.8
        self.pl = pl = Plot(BOX, (0.0, 4.25), (-1.6, 7.6))
        axis = VMobject(stroke_color=MUTED, stroke_width=2.4, stroke_opacity=0.9)
        axis.points = strokes([pl.at(0, -1.6)], [pl.at(4.25, -1.6)])
        base = self.new(axis)
        curve = pl.graph(lambda x, v: bowl(x), 0.0, 4.22, width=5.5)
        line = pl.ray(lambda v: (float(bowl_d(M)), float(bowl(M) - M * bowl_d(M))), INK, 4.0)
        ring = ring_at(pl, lambda v: (M, float(bowl(M))), 0.12, INK, 4.0)
        drop = pl.guide(lambda v: ((M, float(bowl(M))), (M, -1.6)))
        run = pl.seg(lambda v: self.short_tangent(pl, v.t), ORANGE, 4.5, 0.4, t=0.15)
        self.layers(base, drop, line, curve, run, ring)
        nx = self.new(tex(r"\bar x", 38).move_to([float(pl.X(M)), float(pl.Y(-1.6)) - 0.36, 0]))
        nf = self.new(tex("f", 40, BLUE).move_to([float(pl.X(3.55)) + 0.05, float(pl.Y(6.6)), 0]))
        nl = self.new(tex(r"\ell", 40).move_to([pl.x1 + 0.22, float(pl.Y(bowl(M) + bowl_d(M) * (4.25 - M))), 0]))
        self.go(on(base, curve, nf), t=0.7)
        self.until_phrase("առանց նկարի")
        self.go(on(line, ring, drop, nx, nl), t=0.8)
        self.until_phrase("երկրորդ ածանցյալը բացասական չէ")
        cond = self.new(col(tex(r"f''(x)\ge 0", 46), 2.90))
        self.go(on(cond), t=0.6)
        self.until_phrase("գրաֆիկի թեքությունը")
        grow = self.new(col(words(W["slope_up"], 26), 2.20))
        self.go(on(run), t=0.3)
        self.run_to("Ուրեմն շոշափման", {run.k.t: 3.9}, side=[("չի նվազում", on(grow), 0.6)], rate=ease_in_out_sine)

        # Lagrange on both sides: the difference of graph and tangent as a product
        q = Drawn(lambda s, v: None, shapes=("none",), x=2.0)
        at = q.k.x
        gap = pl.seg(lambda v: ((at.get_value(), float(bowl(M) + bowl_d(M) * (at.get_value() - M))), (at.get_value(), float(bowl(at.get_value())))), BLUE, 5.0, 0.7)
        foot = pl.guide(lambda v: ((at.get_value(), float(bowl(M) + bowl_d(M) * (at.get_value() - M))), (at.get_value(), -1.6)))
        c_dot = pl.bead(lambda v: (bowl_c(M, at.get_value()), -1.6), INK, 0.075)
        name_x = Shown(tex("x", 38), place=lambda: (float(pl.X(at.get_value())), float(pl.Y(-1.6)) - 0.33))
        name_c = Shown(tex("c", 38), place=lambda: (float(pl.X(bowl_c(M, at.get_value()))), float(pl.Y(-1.6)) - 0.33))
        self.low(foot)
        one = self.new(col(tex(r"f(x)-f(\bar x)=f'(c)(x-\bar x)", 36), 1.35), col(words(W["between"], 24, MUTED), 0.80))
        self.go(off(run), on(one), t=0.6)
        f1 = parts((r"f(x)-\ell(x)=", INK), size=38)
        f2 = parts((r"(f'(c)-f'(\bar x))", INK), (r"\,(x-\bar x)", INK), (r"\ \ge 0", INK), size=38)
        two = self.new(col(f1, -0.02), col(f2, -0.68))
        a, b = f2[0].get_center()[0], f2[1].get_center()[0]
        plus = self.new(tex(r"\ge 0", 34, BLUE).move_to([a, -1.28, 0]), tex(r">0", 34, BLUE).move_to([b, -1.28, 0]))
        minus = self.new(tex(r"\le 0", 34, BLUE).move_to([a, -1.28, 0]), tex(r"<0", 34, BLUE).move_to([b, -1.28, 0]))
        side_r = self.new(col(words(W["right_of"], 26), -1.92))
        side_l = self.new(col(words(W["left_of"], 26), -1.92))
        self.until_phrase("ո՛չ աջ")
        at.set_value(2.15)
        self.go(on(gap, foot, c_dot, name_x, name_c), {at: win(3.6, 0.1, 1.0, ease_in_out_sine), two.op: win(1.0, 0.0, 0.3), plus.op: win(1.0, 0.3, 0.55), side_r.op: win(1.0, 0.0, 0.3)}, t=1.9)
        self.go(off(gap, foot, c_dot, name_x, name_c, plus, side_r), t=0.25)
        at.set_value(1.42)
        self.go(on(gap, foot, c_dot, name_x, name_c), {at: win(0.25, 0.1, 1.0, ease_in_out_sine), minus.op: win(1.0, 0.1, 0.35), side_l.op: win(1.0, 0.0, 0.25)}, t=1.8)
        self.until_phrase("ֆունկցիան ուռուցիկ է")
        pair = pl.bead(lambda v: ([0.35, 3.75], bowl([0.35, 3.75])), INK, 0.12)
        chord = pl.seg(lambda v: ((0.35, float(bowl(0.35))), (3.75, float(bowl(3.75)))), ORANGE, 4.0, 0.3)
        chord.k.u.set_value(0.0)
        sign = self.new(emblem(True, COL + 0.60, -2.55), left_at(label(W["convex"], 32), COL + 1.40, -2.55))
        self.add(chord)                                                       # under the two beads
        self.go(off(gap, foot, c_dot, name_x, name_c, minus, side_l), on(pair, sign), {chord.op: win(1.0, 0.3, 0.32), chord.k.u: win(1.0, 0.3, 1.0)}, t=1.1)
        self.finish_beat(hold=1.0)

    def short_tangent(self, pl, t):
        s = float(bowl_d(t))
        d = np.array([pl.sx, s * pl.sy])
        h = 0.75 / np.linalg.norm(d)
        y = float(bowl(t))
        return (t - h, y - h * s), (t + h, y + h * s)

    def b_concave(self):
        self.beat("concave")
        self.clear_all(t=0.4)
        self.pl = pl = Plot(BOX, (-2.35, 0.55), (-9.4, 9.4))
        self.rul = Rulers(pl, (-2, -1, 0), (-8, -4, 0, 4, 8), None, None)
        axis = VMobject(stroke_color=MUTED, stroke_width=2.2, stroke_opacity=0.8)
        axis.points = dashes(pl.at(-2.35, 0), pl.at(0.55, 0), 0.10, 0.08)
        mid = self.new(axis)
        curve = pl.graph(lambda x, v: x**3, -2.06, 0.0, width=5.5)
        mirror = pl.graph(lambda x, v: -(x**3), -2.06, 0.0, width=5.5)
        load = Load(pl, cube, (-2.0, 0.0), (1, 1))
        up = Load(pl, lambda x: -np.asarray(x, float) ** 3, (-2.0, 0.0), (1, 1))
        chord = pl.seg(lambda v: ((-2, -8), (0, 0)), ORANGE, 3.6, 0.2)
        chord_up = pl.seg(lambda v: ((-2, 8), (0, 0)), ORANGE, 3.6, 0.2)
        self.layers(self.rul.mob, mid, chord, chord_up, curve, mirror, load.beads, up.beads, load.centre, up.centre)
        cond = self.new(col(tex(r"f''(x)\le 0", 46), 2.90))
        self.go(on(self.rul.mob, mid), {cond.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("ինչպես իքս խորանարդինը")
        like = self.new(col(tex(r"(x^3)''=6x\le 0,\quad x\le 0", 36), 2.12))
        nf = self.new(tex("f(x)=x^3", 36, BLUE).move_to([float(pl.X(-0.72)), float(pl.Y(-6.9)), 0]))
        curve.k.u.set_value(0.0)
        self.go({curve.op: win(1.0, 0.0, 0.05), curve.k.u: win(1.0, 0.0, 0.7), like.op: win(1.0, 0.2, 0.7), nf.op: win(1.0, 0.4, 0.9)}, t=1.1)
        self.go(on(chord, load.beads, load.centre), t=0.7)
        self.until_phrase("ամեն ինչ շրջվում է")
        self.go({load.centre.k.big: 1.0}, t=0.5)
        self.go({load.centre.k.big: 0.0}, t=0.5)
        self.until_phrase("Ուռուցիկ է մինուս ֆունկցիան")
        ng = self.new(tex("-f", 38, BLUE).move_to([float(pl.X(-1.38)), float(pl.Y(6.9)) + 0.05, 0]))
        first = self.new(col(words(W["minus_f"], 26), 1.10), col(parts((r"-f(\bar x)", BLUE), (r"\le", INK), (r"-\bar y", ORANGE), size=44), 0.42))
        self.go(on(mirror, chord_up, up.beads, up.centre, ng), {curve.op: 0.45, chord.op: 0.45, load.beads.op: 0.45, load.centre.op: 0.45}, {first.op: win(1.0, 0.4, 1.0)}, t=1.1)
        self.until_phrase("կենտրոնը գրաֆիկից վեր չէ")
        second = self.new(col(words(W["so_f"], 26), -0.45), col(parts((r"f(\bar x)", BLUE), (r"\ge", INK), (r"\bar y", ORANGE), size=48), -1.15))
        self.go({curve.op: 1.0, chord.op: 1.0, load.beads.op: 1.0, load.centre.op: 1.0, mirror.op: 0.35, chord_up.op: 0.35, up.beads.op: 0.35, up.centre.op: 0.35, ng.op: 0.5}, on(second), t=0.8)
        self.until_phrase("կոչվում է գոգավոր")
        sign = self.new(emblem(False, COL + 0.60, -2.35), left_at(label(W["concave"], 34), COL + 1.40, -2.35))
        self.go(on(sign), t=0.6)
        self.finish_beat()

    # ================================================================ the means

    def b_means_ask(self):
        self.beat("means_ask")
        self.clear_all(t=0.4)
        self.pl = pl = Plot((-5.75, -4.35, -2.55, 2.55), (0, 1), (0, 9.4))
        post = VMobject(stroke_color=MUTED, stroke_width=2.6)
        post.points = np.vstack([strokes([pl.at(0, 0)], [pl.at(0, 9.6)]), strokes(pl.at([0] * 4, [2, 4, 5, 8]) - [0.07, 0], pl.at([0] * 4, [2, 4, 5, 8]) + [0.07, 0])])
        axis = self.new(post)
        n = {v: tex(str(v), 36, c).move_to([pl.x0 - 0.34, float(pl.Y(v)), 0]) for v, c in ((2, INK), (8, INK), (5, ORANGE), (4, BLUE))}
        level = VMobject(stroke_color=INK, stroke_width=2.6)
        level.points = np.vstack([dashes(pl.at(0, q), pl.at(1.05, q), 0.10, 0.08) for q in (2, 8)])
        two = VMobject(stroke_width=0, fill_color=INK, fill_opacity=1)
        two.points = discs(pl.at([0.30, 0.90], [2, 8])[:, 0], pl.at([0.30, 0.90], [2, 8])[:, 1], 0.15)
        heights = self.new(level, two, n[2], n[8])
        self.until_phrase("երկու հավասար ուլունքի", lead=0.6)
        self.go(on(axis, heights), t=0.8)
        self.until_phrase("կենտրոնինը՝ հինգ")
        mid = VMobject(stroke_color=ORANGE, stroke_width=3.4)
        mid.points = dashes(pl.at(0, 5), pl.at(1.05, 5), 0.10, 0.08)
        five = self.new(mid, n[5])
        dot = pl.spot(lambda v: (0.60, 5.0), ORANGE, 0.10)
        sum_ = self.new(tex(r"\frac{2+8}{2}=5", 38, ORANGE).move_to([-2.35, 2.75, 0]))
        self.go(on(five, dot, sum_), t=0.7)
        self.until_phrase("Ո՞ր գրաֆիկի վրա")
        self.question = self.new(left_at(fit(lines(W["graph_q"], 28), 5.6), 1.10, 2.95))
        self.go(on(self.question), t=0.6)
        self.until_phrase("արտադրյալի արմատը")
        want = VMobject(stroke_color=BLUE, stroke_width=3.4)
        want.points = dashes(pl.at(0, 4), pl.at(1.05, 4), 0.10, 0.08)
        four = self.new(want, n[4])
        self.go(on(four), self.ripple(self.question.get_right() + [-0.35, -0.25, 0], BLUE), t=0.7)

        xs = self.table_x = (-2.95, -2.45, -0.30, 2.15, 4.35)
        ys = self.table_y = (0.85, -0.15, -1.15)
        head = [label(W[k], 23, MUTED) for k in ("t_f", "t_places", "t_mid", "t_high")]
        for m, x in zip(head, (xs[1], xs[2], xs[3], xs[4])):
            left_at(m, x, 1.62)
        rule = VMobject(stroke_color=MUTED, stroke_width=1.6, stroke_opacity=0.7)
        rule.points = strokes([[-3.20, 1.30]], [[6.70, 1.30]])
        self.head = self.new(*head, rule)
        data = (("x^2", r"\sqrt2,\ \ \sqrt8", True), ("e^x", r"\ln 2,\ \ \ln 8", False), (r"\frac1x", r"\frac12,\ \ \frac18", True))
        self.rows = []
        for i, ((f, p, positive), y) in enumerate(zip(data, ys)):
            row = [plate(i + 1, xs[0], y), left_at(tex(f, 42, BLUE), xs[1], y), left_at(tex(p, 40), xs[2], y)]
            if positive:
                row.append(left_at(tex("(x>0)", 28, MUTED), xs[1] + 0.72, y))
            self.rows.append(self.new(*row))
        self.open = [self.new(left_at(tex("?", 40), xs[3] + 0.35, y), left_at(tex("?", 40, BLUE), xs[4] + 0.55, y)) for y in ys]
        for i, phrase in enumerate(("իքս քառակուսո՞ւ", "է-ի իքս աստիճանի՞", "մեկ բաժանած իքսի")):
            self.until_word(phrase)
            self.go(on(self.rows[i], self.open[i]), *([on(self.head)] if i == 0 else []), t=0.6)
        self.left_ = [axis, heights, five, dot, sum_, four]
        self.until_phrase("Դադար տվեք")
        self.think(W["choose"], 8.0)

    def b_means_answer(self):
        xs, ys = self.table_x, self.table_y
        self.beat("means_answer")
        good = self.new(check_at(xs[0] - 0.62, ys[1], 50))
        mids = [r"\frac{3\sqrt2}{2}", r"\ln 4", r"\frac{5}{16}"]
        fill = [self.new(left_at(tex(m, 36), xs[3] + 0.10, y), left_at(tex(h, 42, BLUE), xs[4] + 0.42, y)) for m, h, y in zip(mids, ("4{,}5", "4", "3{,}2"), ys)]
        self.go(on(good), {self.open[1].op: win(0.0, 0.0, 0.4), fill[1].op: win(1.0, 0.4, 1.0)}, t=0.6)
        self.go({self.open[0].op: win(0.0, 0.0, 0.4), self.open[2].op: win(0.0, 0.0, 0.4), fill[0].op: win(1.0, 0.4, 1.0), fill[2].op: win(1.0, 0.4, 1.0)},
                {self.rows[0].op: 0.6, self.rows[2].op: 0.6}, t=0.8)
        self.until_phrase("Տեղերը լոգարիթմ երկու", lead=0.0)
        self.clear_all(t=0.5)
        ln = np.log
        self.pl = pl = Plot(BOX, (-0.15, 2.45), (-0.4, 10.4))
        rul = Rulers(pl, ((ln(2), r"\ln 2"), (ln(8), r"\ln 8")), (0, 2, 4, 5, 8), None, None, loose=(("x", ln(2)), ("x", ln(8))))
        curve = pl.graph(lambda x, v: np.exp(x), -0.15, 2.33, width=5.5)
        self.load = load = Load(pl, np.exp, (ln(2), ln(8)), (1, 1))
        chord = pl.seg(lambda v: ((ln(2), 2), (ln(8), 8)), ORANGE, 3.4, 0.2)
        blue = pl.spot(lambda v: (ln(4), 4.0), BLUE, 0.10)
        self.layers(rul.mob, chord, curve, load.beads, blue, load.centre)
        self.low(load.foot, load.side)
        name = self.new(tex("e^x", 44, BLUE).move_to([float(pl.X(2.02)), float(pl.Y(9.5)), 0]))
        self.go(on(rul.mob, curve, name, load.beads, *rul.loose.values()), t=0.7)
        self.until_phrase("մեջտեղը՝ լոգարիթմ չորս")
        four = self.new(tex(r"\ln 4", 30).move_to([float(pl.X(ln(4))), rul.y0 - 0.33, 0]))
        calc = self.new(col(tex(r"\frac{\ln 2+\ln 8}{2}=\frac{\ln 16}{2}=\ln 4", 36), 2.75))
        self.go(on(chord, load.centre, load.foot, four, calc), t=0.7)
        self.until_phrase("Գրաֆիկն ուռուցիկ է")
        conv = self.new(col(tex(r"(e^x)''=e^x>0", 38), 1.85))
        self.go(on(conv, blue), t=0.6)
        self.until_phrase("չորսը մեծ չէ հինգից")
        five = self.new(col(parts((r"e^{\ln 4}=", BLUE), ("4", BLUE), (r"\le", INK), ("5", ORANGE), size=46), 1.00))
        self.go(on(five, load.side), {load.centre.k.big: 0.8}, t=0.5)
        self.go({load.centre.k.big: 0.0}, t=0.4)

        self.until_phrase("Ցանկացած դրական թվերի")
        a = np.array([1.3, 2.6, 4.7, 9.4])
        many = Load(pl, np.exp, ln(a), (1, 1, 1, 1))
        bar = many.bar()
        drop = pl.spot(lambda v: (bar[0], float(np.exp(bar[0]))), BLUE, 0.10)
        self.layers(many.beads, drop, many.centre)
        self.low(many.foot)
        ticks = self.new(tex(r"\ln a_1", 30).move_to([float(pl.X(ln(a[0]))), rul.y0 - 0.33, 0]), tex(r"\dots", 30).move_to([float(pl.X(ln(3.5))), rul.y0 - 0.33, 0]),
                         tex(r"\ln a_n", 30).move_to([float(pl.X(ln(a[3]))), rul.y0 - 0.33, 0]))
        start = self.new(col(words(W["positive"], 27), 3.10), col(tex(r"x_i=\ln a_i,\qquad \alpha_i=\tfrac1n", 38), 2.42))
        self.go(off(load.beads, load.centre, load.foot, load.side, chord, blue, four, calc, conv, five, *rul.loose.values()), t=0.4)
        self.go(on(many.beads, many.centre, many.foot, drop, start, ticks), t=0.6)
        self.until_phrase("դրանց լոգարիթմները")
        blue_side = self.new(col(tex(r"\bar x=\frac{\ln a_1+\dots+\ln a_n}{n}", 36), 1.52), col(tex(r"e^{\bar x}=\sqrt[n]{a_1\cdots a_n}", 42, BLUE), 0.62))
        self.go(on(blue_side), {drop.k.big: 0.8}, t=0.8)
        self.go({drop.k.big: 0.0}, t=0.4)
        self.until_phrase("միջին երկրաչափականը")
        fin = le(r"\sqrt[n]{a_1\cdots a_n}", r"\frac{a_1+\dots+a_n}{n}", 40)
        left_at(fin, COL + 0.50, -1.00)
        g, le_, h = label(W["geometric"], 26, BLUE), tex(r"\le", 34), label(W["arithmetic"], 26, ORANGE)
        left_at(g, COL + 0.50, -1.92)
        left_at(le_, COL + 0.12, -2.42)
        left_at(h, COL + 0.50, -2.42)
        whole = VGroup(fin, g, le_, h)
        done = self.new(whole, frame(COL - 0.12, COL + 4.44, -2.80, -0.35, INK))
        self.go(on(done), {many.centre.k.big: 0.8}, t=0.8)
        self.go({many.centre.k.big: 0.0}, t=0.5)
        self.finish_beat()

    # ================================================================ the triangle

    def triangle(self, x, y, size, angles):
        """The triangle with the angles angles() at A (left), B (right), C (top), about `size` large, its middle at (x, y).
        Returns the picture and a function for its three corners."""
        def tips():
            A, B, C = np.radians(angles())
            p = np.array([[0.0, 0.0], [np.sin(C), 0.0], [np.sin(B) * np.cos(A), np.sin(B) * np.sin(A)]])
            return (p - (p.min(0) + p.max(0)) / 2) * 1.55 * size + [x, y]

        def draw(s, v):
            p = tips()
            s["side"].put(corners(np.vstack([p, p[:1]])), stroke=(INK, 4.2, v.a), fill=(INK, 0.05 * v.a))
            arcs = []
            for i in range(3):
                a, b = p[(i + 1) % 3] - p[i], p[(i + 2) % 3] - p[i]
                t0, t1 = np.arctan2(a[1], a[0]), np.arctan2(b[1], b[0])
                d = (t1 - t0 + np.pi) % (2 * np.pi) - np.pi
                t = t0 + np.linspace(0, d, 24)
                arcs.append(corners(p[i] + 0.20 * size * np.stack([np.cos(t), np.sin(t)], 1)))
            s["arc"].put(np.vstack(arcs), stroke=(MUTED, 3.0, v.a))
        return Drawn(draw, shapes=("side", "arc")), tips

    def letters(self, tips, size, off_):
        out = []
        for i, s in enumerate("ABC"):
            def place(i=i):
                p = tips()
                d = p[i] - p.mean(0)
                q = p[i] + off_ * d / np.linalg.norm(d)
                return float(q[0]), float(q[1])
            out.append(Shown(tex(s, size), place=place))
        return out

    def b_task_ask(self):
        self.beat("task_ask")
        self.clear_all(t=0.4)
        head = self.new(col(words(W["last"], 34), 3.10))
        self.go(on(head), t=0.5)
        tri, tips = self.triangle(-2.55, 1.35, 2.75, lambda: (30.0, 40.0, 110.0))
        names = self.letters(tips, 38, 0.34)
        self.until_phrase("Եռանկյան անկյունները")
        self.go(on(tri, *names), t=0.8)
        self.until_phrase("գումարը՝ հարյուր ութսուն")
        cond = self.new(tex(r"A+B+C=180^\circ,\qquad A,B,C>0", 38).move_to([-2.55, -0.95, 0]))
        self.go(on(cond), t=0.6)
        self.until_phrase("Ամենաշատը որքա՞ն")
        ask = self.new(col(words(W["most"], 28), 2.30), col(tex(r"\sin A+\sin B+\sin C\ \le\ ?", 38), 1.60))
        sines = tex(r"\sin 30^\circ=\tfrac12\qquad \sin 45^\circ=\tfrac{\sqrt2}{2}", 34), tex(r"\sin 60^\circ=\tfrac{\sqrt3}{2}\qquad \sin 90^\circ=1", 34)
        table = VGroup(left_at(sines[0], -4.75, -2.10), left_at(sines[1], -4.75, -2.80))
        given = self.new(table, around(table, 0.22, color=MUTED))
        self.go(on(ask), {given.op: win(1.0, 0.5, 1.0)}, t=1.0)
        self.until_phrase("Ընտրեք ֆունկցիան")
        ys = (0.35, -0.35, -1.05)
        self.lines_ = []
        for k, y in zip(("l_f", "l_beads", "l_side"), ys):
            w = left_at(words(W[k], 27), COL, y)
            blank = VMobject(stroke_color=MUTED, stroke_width=2.4)
            blank.points = dashes([w.get_right()[0] + 0.18, y - 0.18], [COL + 4.2, y - 0.18], 0.10, 0.08)
            self.lines_.append((self.new(w), self.new(blank), w.get_right()[0] + 0.22, y))
        for (w, blank, _, _), phrase in zip(self.lines_, ("Ընտրեք ֆունկցիան", "դրեք ուլունքները", "ստուգեք՝ կենտրոնը")):
            self.until_word(phrase)
            self.go(on(w, blank), t=0.5)
        self.head, self.ask, self.given, self.cond, self.tri, self.names_ = head, ask, given, cond, tri, names
        self.until_phrase("Դադար տվեք")
        self.think(W["solve"], 8.0)

    def b_task_answer(self):
        self.beat("task_answer")
        answer = self.new(col(tex(r"\sin A+\sin B+\sin C", 38), 3.10), col(tex(r"\le 3\sin 60^\circ=\frac{3\sqrt3}{2}\approx 2{,}598", 38), 2.35))
        self.go({self.ask.op: win(0.0, 0.0, 0.35), self.head.op: win(0.0, 0.0, 0.35), answer.op: win(1.0, 0.35, 1.0)}, t=0.7)
        rows = [(w, blank, x, y) for (w, blank, x, _), y in zip(self.lines_, (1.40, 0.72, -0.72))]

        # the arch below, the triangle small above it
        self.pl = pl = Plot((-6.05, 1.30, -2.95, 0.75), (0, 180), (0, 1.0))
        rul = Rulers(pl, ((0, r"0^\circ"), (60, r"60^\circ"), (90, r"90^\circ"), (180, r"180^\circ")), (0, 1), None, None)
        arch = pl.graph(lambda x, v: np.sin(np.radians(x)), 0, 180, width=5.5)
        sine = lambda x: np.sin(np.radians(x))  # noqa: E731
        self.load = load = Load(pl, sine, (30.0, 40.0, 110.0), (1, 1, 1))
        small, tips = self.triangle(-3.60, 2.25, 1.15, load.places)
        names = self.letters(tips, 32, 0.27)
        self.until_phrase("Սինուսի գրաֆիկի վրա", lead=0.6)
        self.go(off(self.tri, *self.names_, self.given, self.cond), {w.op: 0.0 for w, _, _, _ in self.lines_}, {b.op: 0.0 for _, b, _, _ in self.lines_}, t=0.4)
        axis60 = pl.guide(lambda v: ((60, 0), (60, 1.0)), MUTED, 2.6)
        self.layers(rul.mob, axis60, arch, load.beads, load.centre)
        keys = [self.new(left_at(words(W[k], 27), COL, y)) for k, (_, _, _, y) in zip(("l_f", "l_beads", "l_side"), rows)]
        fill_f = self.new(left_at(tex(r"\sin x", 38, BLUE), rows[0][2], rows[0][3]))
        self.go(on(rul.mob, arch, small, *names, *keys, fill_f), t=0.6)
        self.go(on(load.beads), t=0.4)
        self.until_phrase("Անկյունների գումարը")
        x3 = self.new(left_at(tex("A,\\ B,\\ C", 36), rows[1][2], rows[1][3] + 0.02), left_at(tex(r"\bar x=\frac{A+B+C}{3}=60^\circ", 36), COL + 0.30, 0.00))
        self.go(on(load.centre, axis60), {x3.op: win(1.0, 0.4, 1.0)}, t=0.7)
        self.until_phrase("չի փոխվում")
        now = self.renderer.time
        t = self.due("Այստեղ երկրորդ ածանցյալը") - now
        a, b, c = load.x
        self.go({a: win(20.0, 0.0, 1.0, ease_in_out_sine), b: win(70.0, 0.0, 1.0, ease_in_out_sine), c: win(90.0, 0.0, 1.0, ease_in_out_sine)}, t=0.48 * t)
        self.go({a: win(35.0, 0.0, 1.0, ease_in_out_sine), b: win(50.0, 0.0, 1.0, ease_in_out_sine), c: win(95.0, 0.0, 1.0, ease_in_out_sine)}, t=0.50 * t)
        self.until_phrase("երկրորդ ածանցյալը բացասական է")
        neg = self.new(first := col(tex(r"(\sin x)''=-\sin x<0", 36), -1.50), left_at(tex(r"0<x<\pi", 30, MUTED), first.get_right()[0] + 0.28, -1.50))
        self.go(on(neg), t=0.5)
        self.until_phrase("կենտրոնը գրաֆիկից վեր չէ")
        blue = pl.spot(lambda v: (60, float(sine(60))), BLUE, 0.10)
        side = self.new(left_at(fit(words(W["not_above"], 26), COL + 4.4 - rows[2][2]), rows[2][2], rows[2][3]))
        bound = self.new(col(parts((r"\frac{\sin A+\sin B+\sin C}{3}", ORANGE), (r"\le", INK), (r"\sin 60^\circ", BLUE), size=40), -2.45))
        self.mobjects.insert(self.mobjects.index(load.centre), blue)
        blue.stays = True
        self.go(on(blue, side, bound), t=0.7)
        self.until_phrase("հավասարակողմ եռանկյան")

        def live(s, v):
            q = float(sine(load.places()).sum())
            s["n"].put(Digits.text(f"{q:.3f}".replace(".", ","), -0.42, 1.98, 42)[0], fill=(ORANGE, v.a))
        total = Drawn(live, shapes=("n",))
        word = self.new(left_at(tex(r"\approx", 38), -0.88, 2.10), left_at(tex(r"\sin A+\sin B+\sin C", 34), -1.70, 2.75))
        self.go(on(total, word), t=0.5)
        self.run_to("գումարը հասնում է", {a: 60.0, b: 60.0, c: 60.0}, rate=ease_in_out_sine, least=2.0)
        same = self.new(tex(r"A=B=C=60^\circ", 34).move_to([-0.35, 1.35, 0]))
        self.go(on(same), {load.centre.k.big: 1.0}, self.ripple(pl.at(60, float(sine(60))), ORANGE), t=0.7)
        self.go({load.centre.k.big: 0.0}, t=0.5)
        self.finish_beat(hold=1.0)

    # ================================================================ takeaway and closing

    def b_takeaway(self):
        self.beat("takeaway")
        self.clear_all(t=0.4)
        x0, x1 = -5.75, 5.75
        head = label(W["sum_up"], 34).move_to([0, 3.05, 0])
        cond = fit(words(W["open_x"], 28), x1 - x0 - 0.5).move_to([0, 2.38, 0])
        means = tex(r"\bar x=\sum\alpha_i x_i\,,\qquad \bar y=\sum\alpha_i f(x_i)", 34).move_to([0, 1.72, 0])
        rule = VMobject(stroke_color=MUTED, stroke_width=1.8, stroke_opacity=0.7)
        rule.points = strokes([[x0 + 0.3, 1.28]], [[x1 - 0.3, 1.28]])
        card = frame(x0, x1, -3.45, 3.50, INK, 2.4, 0.16)
        base = self.new(card, head, cond, means, rule)
        self.go(on(base), t=0.5)
        ex, tx = x0 + 1.05, x0 + 1.95

        self.until_phrase("Ուռուցիկ ֆունկցիայի գրաֆիկի")
        one = self.new(emblem(True, ex, 0.72), left_at(words(W["take_1"], 28), tx, 0.86), left_at(le(r"f(\bar x)", r"\bar y", 44), tx + 3.35, 0.88))
        self.go(on(one), t=0.7)
        self.until_phrase("կենտրոնի տակի ուղիղը")
        hold = self.new(emblem_line(ex, 0.72), left_at(words(W["take_1b"], 28), tx, 0.30))
        self.go(on(hold), t=0.6)
        self.until_phrase("Գոգավորի դեպքում")
        two = self.new(emblem(False, ex, -0.42), left_at(words(W["take_2"], 28), tx, -0.42), left_at(le(r"f(\bar x)", r"\bar y", 44, r"\ge"), tx + 3.35, -0.40))
        self.go(on(two), t=0.7)
        self.until_phrase("երկրորդ ածանցյալի նշանով")
        three = self.new(left_at(words(W["take_3"], 28), x0 + 0.55, -1.32), left_at(words(W["iff_1"], 28), x0 + 1.15, -1.95), left_at(words(W["iff_2"], 28), 0.75, -1.95))
        self.go(on(three), t=0.7)
        self.until_phrase("Մնում է ընտրել")
        t4 = fit(words(W["take_4"], 28), x1 - x0 - 0.9).move_to([0, -2.88, 0])
        four = self.new(t4, around(t4, 0.16, color=MUTED))
        self.go(on(four), t=0.7)
        self.finish_beat()
        self.card = [base, one, hold, two, three, four]

    def b_closing(self):
        self.beat("closing")
        k = 0.72                                                              # words of size 28 stay above 20
        to = np.array([-2.62, 0.25, 0])
        self.go(*[m.animate.scale(k, about_point=np.zeros(3)).shift(to) for m in self.card], t=1.1)
        x = 2.00
        home = self.new(left_at(lines(W["home"], 32, step=0.50), x, 3.05))
        self.go(on(home), t=0.5)
        self.until_phrase("Վերջին խնդրում")
        pl = Plot((x + 0.15, x + 4.35, 0.55, 2.10), (0, 180), (0, 1.0))
        arch = VMobject(stroke_color=BLUE, stroke_width=4.5)
        q = np.linspace(0, 180, 90)
        arch.points = corners(pl.at(q, np.sin(np.radians(q))))
        floor = VMobject(stroke_color=MUTED, stroke_width=2.2)
        floor.points = strokes([pl.at(0, 0)], [pl.at(180, 0)])
        picture = self.new(floor, arch)
        sine = lambda v: np.sin(np.radians(v))  # noqa: E731
        load = Load(pl, sine, (45.0, 60.0, 75.0), (1, 1, 1), dot=0.085)
        self.layers(load.beads, load.centre)
        self.go(on(picture, load.beads, load.centre), t=0.6)
        self.run_to("հավաքվեցին մեկ կետում", {load.x[0]: 60.0, load.x[2]: 60.0}, rate=ease_in_out_sine, least=1.0, lead=-0.4)
        self.until_phrase("երեք տարբեր տեղերում")
        line = VMobject(stroke_color=MUTED, stroke_width=2.4)                 # places only: no beads in a row, no graph (that would be half the answer)
        spots = (x + 0.75, x + 1.75, x + 3.55)
        line.points = np.vstack([strokes([[x + 0.15, 1.05]], [[x + 4.35, 1.05]]), strokes([[a, 0.97] for a in spots], [[a, 1.13] for a in spots])])
        apart = self.new(line, *[tex(f"x_{i + 1}", 34).move_to([a, 0.70, 0]) for i, a in enumerate(spots)], tex("f", 40, BLUE).move_to([x + 1.80, 1.80, 0]), tex("?", 46, BLUE).move_to([x + 2.25, 1.80, 0]))
        self.go({picture.op: win(0.0, 0.0, 0.4), load.beads.op: win(0.0, 0.0, 0.4), load.centre.op: win(0.0, 0.0, 0.4), apart.op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.until_phrase("կարո՞ղ է կենտրոնը")
        q1 = self.new(left_at(lines(W["home_1"], 26), x, -0.55))
        self.go(on(q1), t=0.6)
        self.until_phrase("Ի՞նչ տեսք")
        q2 = self.new(left_at(lines(W["home_2"], 26), x, -2.02))
        write = self.new(left_at(lines(W["comments"], 23, MUTED), x, -3.10))
        source = self.new(fit(label(W["source"], 22, MUTED), 8.2).move_to([-2.62, -3.05, 0]))
        self.go({q2.op: win(1.0, 0.0, 0.4), write.op: win(1.0, 0.4, 0.8), source.op: win(1.0, 0.6, 1.0)}, t=1.1)
        self.finish_beat(hold=2.0)


__all__ = ["MaConvexNarrated"]
