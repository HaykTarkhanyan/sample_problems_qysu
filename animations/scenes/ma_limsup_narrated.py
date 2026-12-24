"""A ceiling that comes down: the upper and the lower limit of a sequence (script: math_analysis/active_videos/limsup/PLAN.md, version 2;
narration narration/ma_limsup.hy.json, 21 beats; after Musoyan, part 1, 2.3.1-2.3.2).

Which number the upper terms approach (stop 1); partial limits, upper and lower limit; a curtain covers the past, a ceiling lies on the
rest (stop 2); the curtain runs, the ceiling sinks and the floor rises (the high point); can a ceiling rise (stop 3); its limit exists; two
students and the right sentence with epsilon (stop 4); how many terms are above 1,1 (stop 5); why the limit of the ceiling is the largest
partial limit; when the limit exists; three groups of terms (stop 6); takeaway and an open question.

Steps (from animations/; PY = the main checkout's .venv python; renders and layout checks run on the cloud bench, not on the laptop):
    PY tools/non_essential/check_anchors.py scenes/ma_limsup_narrated.py narration/ma_limsup.hy.json
    PY tools/non_essential/draft_narration.py narration/ma_limsup.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/ma_limsup_narrated.py MaLimsupNarrated
    NARRATION_DRAFT=1 MA_FROM=curtain MA_TO=curtain PY tools/render_check.py scenes/ma_limsup_narrated.py MaLimsupNarrated
MA_FROM / MA_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations.
Length follows the narration, at most 9 min with the pauses (THINK) and holds (HOLD) of PLAN.md. The pictures are in ma_limsup_stage.py.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_limsup_stage import (  # noqa: E402
    ANY, BLUE, C_UP, END, FIRST, HIGH, INK, LEFT, LOW, MEETING, MUTED, NOTHING_COVERED, ORANGE, PANEL, RED, RISING, THREE, X0, YC, Drawn,
    Level, LimsupBase, Mark, Plot, VGroup, around, arrow, boxes, check, cross, dashes, discs, ease_in_out_sine, fit, frame, join, label, linear,
    lines, mix, off, on, parts, row, smooth, still, strike, strokes, tex, two_way, win,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": ("Իջնող առաստաղ", "հաջորդականության վերին", "և ստորին սահմանները"),
    "abc": ("ա)", "բ)", "գ)"),
    "pause_1": "Դադար տվեք և ընտրեք", "pause_2": "Դադար տվեք և գտեք", "pause": "Դադար տվեք և մտածեք", "pause_5": "Դադար տվեք և հաշվեք",
    "pause_6": "Դադար տվեք և լուծեք",
    # stop 1
    "q1": ("Ո՞ր թվին են մոտենում", "վերևի անդամները"),
    "largest_term": "՝ ամենամեծ անդամը",
    "none": ("այդպիսի թիվ գոյություն", "չունի. բոլորը մեծ են 1-ից"),
    # partial limits
    "sub": "ենթահաջորդականություն", "partial": "մասնակի սահման",
    "upper": "վերին սահման", "lower": "ստորին սահման",
    "t31": "Թեորեմ 3.1",
    "no_other": "Ուրիշ մասնակի սահման գոյություն չունի. ընտրված անդամներից անվերջ թվով՝ նույն խմբից են",
    # ceiling and floor
    "ceiling": "առաստաղ", "floor": "հատակ",
    "sup": "ճշգրիտ վերին եզր", "inf": "ճշգրիտ ստորին եզր",
    "q2": ("Ի՞նչ բարձրության վրա", "է առաստաղը"),
    "covered": "քանի՞ անդամ է ծածկված",
    # stop 3
    "q3": ("Կարո՞ղ է առաստաղը", "բարձրանալ"),
    "no_touch": "ոչ մի անդամ չի հպվում",
    # bounded sequences
    "bounded": ("Հաջորդականությունը", "սահմանափակ է"),
    "bounded_1": "Հաջորդականությունը սահմանափակ է",
    "monotone": ("Մոնոտոն և սահմանափակ,", "ուրեմն զուգամետ"),
    "unbounded": "Եթե վերևից սահմանափակ չէ՝",
    # stop 4
    "first": "Առաջինը՝", "second": "Երկրորդը՝",
    "says": ("ինչ-որ համարից սկսած", "ոչ մի անդամ {}-ից մեծ չէ"),
    "q4": "Ո՞վ է ճիշտ",
    "who": ("առաջինը", "երկրորդը", "երկուսն էլ", "ոչ մեկը"),
    "not_bound": "Վերին սահմանը կարող է վերին եզր չլինել",
    "least_bound": "ամենափոքր վերին եզրը", "the_upper": "վերին սահմանը",
    # stop 5
    "q5": ("Ճիշտ քանի՞ անդամ է", "մեծ 1,1-ից"),
    "even": "n-ը զույգ է",
    "infinitely": "անվերջ թվով", "finitely": "վերջավոր քանակով",
    "odd_low": "Կենտ համարներով անդամները շատ ավելի ցածր են",
    # the proof
    "above": "-ից մեծ՝",
    "t32": "Թեորեմ 3.2", "criterion": ("c-ի ցանկացած շրջակայքում", "անվերջ թվով անդամներ կան"),
    "t33": "Թեորեմ 3.3",
    # the limit
    "when": "Ե՞րբ գոյություն ունի սահմանը",
    "bounded_seq": "Սահմանափակ հաջորդականություն",
    # stop 6
    "task": "Վերջին խնդիրը",
    "first_eight": "Առաջին ութ անդամը",
    "t1": ("1. Գտեք բոլոր մասնակի", "սահմանները"), "t2": ("2. Գտեք վերին և ստորին", "սահմանները"), "t3": ("3. Հատակը հպվո՞ւմ է", "որևէ անդամի"),
    "partials": "մասնակի սահմաններ",
    "touches": "Հպվո՞ւմ է հատակը", "no": "Ոչ",
    # cards
    "c_iff": ("Սահմանը գոյություն ունի այն և միայն", "այն դեպքում, երբ"),
    "home": ("Մի հարց տանը", "մտածելու համար"),
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
    "two_bounded": ("Եթե երկուսն էլ սահմանափակ են,", "ինչպե՞ս են կապված այս երկու թիվը"),
    "credit": "Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1",
}

BEATS = ["hook", "up_ask", "up_answer", "partial", "ceiling", "ceiling_ask", "ceiling_answer", "curtain", "rise_ask", "rise_answer", "limit", "slip_ask",
         "slip_answer", "count_ask", "count_answer", "largest", "meet", "task_ask", "task_answer", "takeaway", "closing"]
CHAPTERS = ["hook", "ceiling", "curtain", "rise_ask", "limit", "slip_ask", "largest", "meet", "task_ask", "takeaway"]   # they need nothing from before
THINK = {"up_ask": 6, "ceiling_ask": 8, "rise_ask": 7, "slip_ask": 7, "count_ask": 8, "task_ask": 10}                   # silence for the viewer
HOLD = {"curtain": 2.0, "largest": 2.5, "meet": 1.5, "task_answer": 1.5, "closing": 2.0}                                # silence for the picture

SIX = ("-2", r"\frac32", r"-\frac43", r"\frac54", r"-\frac65", r"\frac76")
FORMULA = r"x_n=(-1)^n\left(1+\frac1n\right)"
FLAT = r"x_n=(-1)^n\bigl(1+\tfrac1n\bigr)"                 # the same, for one line under the plot
FULL = dict(mid=0.0, lnu=float(np.log(1.4)))               # the whole first sequence
STRIP = dict(mid=1.2, lnu=float(np.log(8.6)))              # the strip from 0,85 to 1,55
Y_DEF = r"y_n=\sup\{x_n,\,x_{n+1},\,\dots\}"
Z_DEF = r"z_n=\inf\{x_n,\,x_{n+1},\,\dots\}"
BOTTOM = -3.66


def at_left(mob, x, y, width=4.4):
    fit(mob, width)
    return mob.move_to([x, y, 0], aligned_edge=LEFT)


def at_mid(mob, x, y):
    return mob.move_to([x, y, 0])


class MaLimsupNarrated(LimsupBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_limsup"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        start = max(BEATS.index(c) for c in CHAPTERS if BEATS.index(c) <= i)
        self.plot, self.paused = None, ()
        if start < i:
            self.next_section("before", skip_animations=True)
        for k in range(start, j + 1):
            if k == i and start < i:
                self.next_section("shown", skip_animations=False)
            getattr(self, f"b_{BEATS[k]}")()

    # ---------------------------------------------------------------- small things

    def panel(self, *items, x=PANEL):
        """Rows of the panel as (mobject, y); returns them as things that show and hide."""
        return [self.new(at_left(m, x, y, PANEL + 4.4 - x)) for m, y in items]

    def first_plot(self, **start):
        """The first sequence; the ticks 1 and -1 are a second set, they come with the answer of stop 1."""
        return Plot(FIRST, ticks=((-2, "-2"), (0, "0"), (2, "2")), later=((1, "1"), (-1, "-1")), **{**FULL, **start})

    def values(self, plot, items, size=28):
        """Values at the dots, above the upper and below the lower ones; one thing for each."""
        out = []
        for n, t in enumerate(items, 1):
            x, y = plot.at(n)[:2]
            m = tex(t, size)
            up = 1 if y > YC or plot.seq is RISING else -1
            gap = 0.26 if plot.seq is RISING else 0.20                # room for the ring round a dot
            out.append(self.new(at_mid(m, x - (0.07 if t.startswith("-") else 0), y + up * (gap + m.height / 2))))
        return out

    def ring(self, at, r=0.17):
        """A thin INK ring that stays round a dot."""
        t = np.linspace(0, 2 * np.pi, 61)
        p = np.column_stack([at[0] + r * np.cos(t), at[1] + r * np.sin(t)])
        return self.new(still(strokes(p[:-1], p[1:]), stroke=(INK, 3.2)), z=5)

    def bottom(self, *mobs, width=13.0):
        """The one line at the bottom."""
        m = row(*mobs) if len(mobs) > 1 else mobs[0]
        fit(m, width)
        return self.new(at_mid(m, 0, BOTTOM))

    def view(self, plot, **v):
        return {getattr(plot.k, name): value for name, value in v.items()}

    def goes_on(self, y):
        """n runs on to the right of the picture."""
        return self.new(still(arrow((END - 0.95, y), (END + 0.05, y)), stroke=(INK, 3.0)), at_mid(tex(r"n\to\infty", 30), END - 0.45, y - 0.30))

    # ================================================================ the hook and stop 1

    def b_hook(self):
        p = self.plot = self.first_plot(shown=0.0)
        head = label(W["title"][0], 40, ORANGE)
        self.title = self.new(at_left(head, PANEL, 2.75), at_left(lines(W["title"][1:], 28, INK, 0.14), PANEL, 1.75))
        lim = self.panel((tex(r"\lim x_n=\ ?", 44), -0.2))[0]
        spots = np.array([p.at(n)[:2] for n in range(1, 7)])

        def jump(s, v):
            """The dot jumps from term to term; behind it a thin MUTED line."""
            i = int(np.clip(np.floor(v.u), 0, 5))
            f = v.u - i
            if i == 0:
                at = np.array([spots[0][0], mix(0.6, spots[0][1], f * f)])
            else:
                a, b = spots[i - 1], spots[min(i, 5)]
                at = np.array([mix(a[0], b[0], f), mix(a[1], b[1], smooth(f))])
            way = np.vstack([spots[:max(i, 1)], at]) if v.u >= 1 else np.vstack([at, at])
            s["way"].put(strokes(way[:-1], way[1:]), stroke=(MUTED, 2.4, 0.55 * v.a))
            s["ball"].put(*at, 0.105, BLUE, v.a * v.ball, 1.0)
        self.ball = ball = Drawn(jump, [("shapes", "way"), ("dots", "ball")], z=3.0, u=0.0, ball=1.0)
        x0 = float(p.x(6.6))
        self.fog = fog = self.new(still(boxes(x0, END, LOW, HIGH), fill=(INK, 0.07)), at_mid(tex("?", 130), (x0 + END) / 2, 1.75), z=0.6)
        p.k.named.set_value(0.0)                                    # no numbers on the axis yet
        self.beat("hook")
        self.go(on(p, self.title), t=0.5)
        self.go(on(ball), t=0.3)
        for i in range(6):
            self.go({ball.k.u: float(i + 1)}, {p.k.shown: win(float(i + 1), 0.82, 1.0)}, t=0.88, rate=linear)
        self.go({ball.k.ball: 0.0}, t=0.4)
        self.until_phrase("Կարծես նրա")
        self.go(on(lim), t=0.6)
        self.until_phrase("Իսկ կարո՞ղ ենք")
        self.go(on(fog), t=0.8)
        self.finish_beat()
        self.hook_lim = lim

    def b_up_ask(self):
        p = self.plot
        self.formula = [self.new(m) for m in at_left(parts(("x_n=", INK), ("(-1)^n", INK), (r"\left(1+\frac1n\right)", INK), size=42), PANEL, 3.15)]
        vals = self.values(p, SIX)
        q = self.panel((lines(W["q1"], 28), 1.95))[0]
        a, b, c = [], [], []
        for letter, y, out in zip(W["abc"], (0.98, 0.25, -0.65), (a, b, c)):
            out.append(at_left(label(letter, 26), PANEL, y))
        a.append(at_left(row(tex(r"\frac32", 34), label(W["largest_term"], 26), buff=0.05), PANEL + 0.55, 0.98))
        b.append(at_left(tex("1", 38), PANEL + 0.55, 0.25))
        c.append(at_left(lines(W["none"], 25, INK, 0.13), PANEL + 0.55, -0.65, 3.75))
        c[0].align_to(c[1][0], LEFT).shift([-0.55, c[1][0].get_center()[1] - c[0].get_center()[1], 0])
        self.options = [self.new(*m) for m in (a, b, c)]
        self.beat("up_ask")
        self.go(off(self.title, self.hook_lim), {self.ball.op: 0.0}, {m.op: win(1.0, 0.4, 1.0) for m in self.formula}, t=0.7)
        self.go(*self.pulse(self.formula[1], s=1.25), t=0.9)
        self.until_phrase("իսկ մոդուլը")
        self.go(*self.pulse(self.formula[2], s=1.18), t=0.9)
        self.until_phrase("Առաջին անդամներն են")
        self.go({p.k.named: 1.0}, t=0.5)
        self.until_phrase("մինուս երկու, երեք")
        self.go(on(vals[0]), self.ripple(p.at(1), BLUE), t=0.6)
        self.until_phrase("երեք երկրորդ, մինուս")
        self.go(on(vals[1]), self.ripple(p.at(2), BLUE), t=0.6)
        self.until_phrase("մինուս չորս երրորդ")
        self.go(on(vals[2]), self.ripple(p.at(3), BLUE), t=0.6)
        self.until_phrase("հինգ քառորդ")
        self.go(on(vals[3]), self.ripple(p.at(4), BLUE), t=0.6)
        self.go(on(vals[4], vals[5]), t=0.5)
        self.until_phrase("Երբ համարն աճում է")
        self.go(on(q), {p.k.s1: 0.25}, on(*vals[0::2], a=0.25), t=0.7)
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(self.options[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ մեկին")
        self.go(on(self.options[1]), t=0.5)
        self.until_phrase("Երրորդ՝ այդպիսի")
        self.go(on(self.options[2]), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_1"], THINK["up_ask"])
        self.question, self.vals = q, vals

    def b_up_answer(self):
        p, (a, b, c) = self.plot, self.options
        yes = self.new(check((PANEL - 0.33, 0.27), 44))
        no_a, no_c = (self.new(cross((PANEL - 0.33, y), 0.13, 5)) for y in (0.98, c[0].get_center()[1]))
        self.one = one = Level(p, 1.0)
        even = np.arange(2, 25, 2)

        def gaps(s, v):
            y1 = float(p.y(1.0))
            k = np.flatnonzero(even <= 24 * v.g + 0.5)
            s["g"].put(join(*[two_way((float(p.x(n)), y1 + 0.02), (float(p.x(n)), p.at(n)[1] - p.R - 0.02), 0.10) for n in even[k]]), stroke=(INK, 2.6, v.a))
        arrows = Drawn(gaps, [("shapes", "g")], z=3.1, g=0.0)
        law, zero = self.panel((tex(r"x_n-1=\frac1n,\quad n=2,4,6,\dots", 32), -1.80), (tex(r"\frac1n\to 0", 34), -2.75))
        circle = self.ring(p.at(2))
        self.beat("up_answer")
        self.go(off(*self.paused, self.fog), on(yes), t=0.5)
        self.go(on(one), off(*self.vals), {p.k.ones: 1.0}, t=0.5)
        self.go({p.k.shown: 24.0}, t=2.8, rate=linear)
        self.until_phrase("տարբերվում են")
        self.go({arrows.op: win(1.0, 0.0, 0.05), arrows.k.g: (1.0, 0.0, 1.0, linear)}, {law.op: win(1.0, 0.0, 0.3)}, t=1.6)
        self.until_phrase("ձգտում է զրոյի")
        self.go(on(zero, no_c), t=0.5)
        self.until_phrase("միայն մեկ անգամ", lead=0.8)
        self.go(on(circle, no_a), t=0.5)
        self.finish_beat()

    # ================================================================ partial limits

    def b_partial(self):
        p, one = self.plot, self.one
        minus = Level(p, -1.0)
        chosen, grow, sub = self.panel((tex(r"x_2,\ x_4,\ x_6,\ \dots", 40), 3.20), (tex(r"x_{n_k},\quad n_1<n_2<n_3<\dots", 34), 2.55), (label(W["sub"], 26, MUTED), 2.00))
        name, even, odd = self.panel((label(W["partial"], 28), 1.05), (tex(r"x_{2k}\to 1", 40), 0.40), (tex(r"x_{2k-1}\to -1", 40), -0.25))
        lim = at_left(tex(r"\lim x_n", 40), PANEL, -1.25)
        no = self.new(lim, strike(lim))
        t31 = self.new(at_left(label(W["t31"], 22, MUTED), PANEL + 1.75, -1.25))
        up = self.new(at_mid(m := row(label(W["upper"], 25), tex(r"\varlimsup x_n=1", 34), buff=0.25), END - m.width / 2 - 0.05, float(p.y(1.0)) - 0.42))
        low = self.new(at_mid(m := row(label(W["lower"], 25), tex(r"\varliminf x_n=-1", 34), buff=0.25), END - m.width / 2 - 0.05, float(p.y(-1.0)) + 0.42))
        only = self.bottom(label(W["no_other"], 22, MUTED))
        self.beat("partial")
        self.go(self.leave(p, one, share=0.6), self.late(chosen, grow), {p.k.s1: 0.18, p.k.l0: 0.55}, t=0.7)
        self.until_phrase("օրինակ՝ միայն զույգերը")
        self.wave(p, 1.5)
        self.until_phrase("Սա ենթահաջորդականություն")
        self.go(on(sub), t=0.5)
        self.until_phrase("կոչվում է մասնակի սահման")
        self.go(on(name), t=0.5)
        self.until_phrase("Այստեղ այն մեկն է")
        self.go(on(even), self.ripple((END, float(p.y(1.0))), INK), t=0.6)
        self.until_phrase("կենտ համարների դեպքում")
        self.go({p.k.s1: 1.0, p.k.l1: 0.55, p.k.l0: 0.0, p.k.s0: 0.3}, on(minus), t=0.6)
        self.go(on(odd), t=0.5)
        self.until_phrase("Դրանք տարբեր են")
        self.go({p.k.s0: 1.0, p.k.l0: 0.35, p.k.l1: 0.35}, on(no), t=0.6)
        self.go(on(t31), t=0.4)
        self.until_phrase("գոյություն չունի։ Մասնակի")
        self.go(on(only), t=0.6)
        self.until_phrase("վերին սահմանն է")
        self.go(on(up), t=0.6)
        self.until_phrase("ստորին սահմանը։ Իսկ")
        self.go(on(low), t=0.6)
        # a sequence without visible groups; it comes back in `limit` and `largest`
        g = Plot(ANY, unit=1.5, mid=0.10, low_numbers=True)
        ask = self.new(at_mid(tex("?", 130), PANEL + 2.1, 0.6))
        self.until_phrase("Իսկ ինչպե՞ս")
        self.go(self.leave(share=0.55), self.late(g), t=0.9)
        self.go(on(ask), t=0.5)
        self.finish_beat()

    # ================================================================ the ceiling and stop 2

    def b_ceiling(self):
        old = self.leave()
        p = self.plot = self.first_plot(ones=1.0)
        name, y5, sup, words = self.panel((label(W["ceiling"], 30, ORANGE), 2.95), (tex(r"y_5=\frac76", 46, ORANGE), 2.05), (tex(Y_DEF, 36), 0.65), (label(W["sup"], 26, MUTED), 0.05))
        far = self.goes_on(-0.62)
        k = p.k
        self.beat("ceiling")
        self.go({k_: win(0.0, 0.0, 0.5) for k_ in old}, self.late(p), t=0.9)
        self.until_phrase("Վարագույրով ծածկենք")
        self.go({k.cloth: win(1.0, 0.0, 0.25), k.e: 4.5}, t=1.7, rate=ease_in_out_sine)
        self.until_phrase("Առաստաղն իջեցնենք")
        k.lift.set_value(HIGH - 0.12 - float(p.y(7 / 6)))
        self.go({k.top: 1.0}, on(name), t=0.5)
        self.go({k.lift: 0.0}, t=self.time_to("Այն կանգ է առնում", 2.5, 6.5, lead=0.1), rate=ease_in_out_sine)
        self.until_phrase("Այն կանգ է առնում")
        self.go(on(y5), self.ripple(p.at(6), ORANGE), t=0.7)
        self.until_phrase("ճշգրիտ վերին եզրն է", lead=1.6)
        self.go(on(sup, words), t=0.6)
        self.wave(p, 1.5)
        self.until_phrase("որոնք նկարում")
        self.go(on(far), t=0.6)
        self.finish_beat()
        self.after_ceiling = [name, y5, sup, words, far]

    def table(self):
        """How many terms are covered, and the height of the ceiling: five columns."""
        xs = [PANEL + 0.32 + 0.90 * i for i in range(5)]
        head = self.panel((label(W["covered"], 23, MUTED), 2.05))[0]
        nums = self.new(*[at_mid(tex(str(i), 34, MUTED), x, 1.55) for i, x in enumerate(xs)],
                        still(strokes([[PANEL - 0.05, 1.22]], [[PANEL + 4.3, 1.22]]), stroke=(MUTED, 2.0)))
        names = self.new(*[at_mid(tex(f"y_{i + 1}", 38, ORANGE), x, 0.85) for i, x in enumerate(xs)])
        return xs, head, nums, names

    def b_ceiling_ask(self):
        p, k = self.plot, self.plot.k
        xs, head, nums, names = self.table()
        q = self.panel((lines(W["q2"], 28), 3.02))[0]
        marks = [self.new(at_mid(tex("?", 40), x, 0.05)) for x in xs[:4]]
        known = self.new(at_mid(tex(r"\frac76", 36, ORANGE), xs[4], 0.05))
        sup = self.panel((tex(Y_DEF, 34), -1.05))[0]
        vals = self.values(p, SIX)
        self.beat("ceiling_ask")
        self.go(off(*self.after_ceiling), {k.top: 0.0, k.cloth: 0.0}, t=0.6)
        k.e.set_value(NOTHING_COVERED)
        self.go(on(*vals), t=0.5)
        self.until_phrase("Ի՞նչ բարձրության վրա")
        self.go(on(q, head, nums, names), t=0.6)
        self.go(on(known, *marks, sup), t=0.5)
        self.until_phrase("դեռ ոչինչ չի ծածկել")
        self.go(*self.pulse(marks[0], s=1.5), t=0.8)
        self.until_phrase("մեկ, երկու, երեք")
        for m in marks[1:]:
            self.go(*self.pulse(m, s=1.5), t=0.55)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_2"], THINK["ceiling_ask"])
        self.stop2 = dict(xs=xs, marks=marks, sup=sup, vals=vals)

    def b_ceiling_answer(self):
        p, k, T = self.plot, self.plot.k, self.stop2
        found = [self.new(at_mid(tex(t, 36, ORANGE), x, 0.05)) for x, t in zip(T["xs"], (r"\frac32", r"\frac32", r"\frac54", r"\frac54"))]
        wrong = self.new(at_mid(tex("-2", 34), T["xs"][0] - 0.02, -1.05), cross((T["xs"][0] + 0.62, -1.05), 0.14))
        self.beat("ceiling_answer")
        vals = T["vals"]
        k.lift.set_value(HIGH - 0.12 - float(p.y(1.5)))
        self.go(off(*self.paused, T["marks"][0], T["sup"], vals[0], *vals[2:]), on(found[0]), {k.top: win(1.0, 0.0, 0.3), k.lift: 0.0, k.cloth: 1.0}, t=0.9)

        def cover(i, **labels):
            """Number i goes behind the curtain, then the next height appears in the table. At a dot only the value stands on which the ceiling lies."""
            self.go({k.e: i + 0.5}, {T["marks"][i].op: win(0.0, 0.5, 0.8), found[i].op: win(1.0, 0.6, 1.0)}, *labels.values(), t=1.1, rate=linear)
        self.until_phrase("նորից երեք")
        cover(1)
        self.until_phrase("հետո հինգ քառորդ")
        cover(2, old={vals[1].op: win(0.0, 0.2, 0.5)}, new={vals[3].op: win(1.0, 0.8, 1.0)})
        self.until_phrase("նորից հինգ")
        cover(3)
        self.until_phrase("բոլոր չծածկված անդամների")
        self.wave(p, 1.5)
        self.until_phrase("միայն ամենամոտի")
        self.go(on(wrong), t=0.5)
        self.finish_beat()

    # ================================================================ the high point

    def b_curtain(self):
        old = self.leave()
        p = self.plot = self.first_plot(ones=1.0, top=1.0)
        k = p.k
        words = self.panel((label(W["ceiling"], 28, ORANGE), 3.05), (label(W["floor"], 28, ORANGE), 1.10))
        ys = self.panel((tex(r"y_1=\frac32", 42, ORANGE), 2.25), (tex(r"y_2=\frac32", 42, ORANGE), 2.25), (tex(r"y_3=\frac54", 42, ORANGE), 2.25))
        zs = self.panel((tex(r"z_1=-2", 42, ORANGE), 0.35), (tex(r"z_2=-\frac43", 42, ORANGE), 0.35), (tex(r"z_3=-\frac43", 42, ORANGE), 0.35))
        inf, inf_words = self.panel((tex(Z_DEF, 36), -0.95), (label(W["inf"], 26, MUTED), -1.55))
        k.sink.set_value(float(p.y(-2)) - LOW + 0.02)
        names = [label(W["ceiling"], 28, ORANGE), label(W["floor"], 28, ORANGE)]

        def beside(s, v):
            """In the run the two words stand at the ends of their lines and move with them."""
            for m, y in zip(names, (p.ceiling_y(), p.floor_y())):
                m.move_to([END + 0.45 + m.width / 2, y, 0]).set_opacity(v.a)
        signs = Drawn(beside, [], extra=names)
        self.beat("curtain")
        self.go(old, {p.op: win(1.0, 0.35, 1.0)}, {m.op: win(1.0, 0.5, 1.0) for m in (words[0], ys[0])}, t=0.8)
        self.until_phrase("բարձրացնենք հատակը")
        self.go({k.bot: win(1.0, 0.0, 0.3), k.sink: 0.0}, on(words[1]), t=1.6, rate=ease_in_out_sine)
        self.go(on(zs[0]), {k.room: 1.0}, t=0.6)
        self.until_phrase("ճշգրիտ ստորին եզրը")
        self.go(on(inf, inf_words), t=0.6)
        self.until_phrase("վարագույրը քաշենք")
        self.go({k.cloth: 1.0}, t=0.8)
        self.until_phrase("կենտ համարով", lead=1.0)
        self.go({k.e: 1.5}, {zs[0].op: win(0.0, 0.55, 0.75), zs[1].op: win(1.0, 0.75, 1.0), ys[0].op: win(0.0, 0.55, 0.75), ys[1].op: win(1.0, 0.75, 1.0)}, t=2.6, rate=linear)
        self.go(*self.pulse(zs[1], s=1.18), t=0.7)
        self.until_phrase("զույգ համարով", lead=1.0)
        self.go({k.e: 2.5}, {zs[1].op: win(0.0, 0.55, 0.75), zs[2].op: win(1.0, 0.75, 1.0), ys[1].op: win(0.0, 0.55, 0.75), ys[2].op: win(1.0, 0.75, 1.0)}, t=2.6, rate=linear)
        self.go(*self.pulse(ys[2], s=1.18), t=0.7)
        self.until_phrase("Անցյալը ջնջվում է", lead=0.6)
        self.go({m.op: win(0.0, 0.0, 0.12) for m in (ys[2], zs[2], inf, inf_words, *words)}, {signs.op: win(1.0, 0.12, 0.24), k.e: (16.5, 0.0, 1.0, linear)}, t=5.2)
        self.finish_beat(HOLD["curtain"])

    # ================================================================ stop 3: can a ceiling rise

    def b_rise_ask(self):
        old = self.plot
        p = Plot(RISING, unit=4.9, mid=0.5, ticks=((0, "0"), (0.5, r"\frac12")), later=((1, "1"),), shown=0.0)
        q, formula, sup, y1, y2 = self.panel((lines(W["q3"], 28), 3.02), (tex(r"x_n=1-\frac1n", 42), 1.95), (tex(Y_DEF, 34), 0.75), (tex(r"y_1=\ ?", 42, ORANGE), -0.05), (tex(r"y_2=\ ?", 42, ORANGE), -0.80))
        vals = self.values(p, ("0", r"\frac12", r"\frac23", r"\frac34"))
        on_ = self.new(at_mid(tex(r"\cdots", 44, BLUE), float(p.x(5.6)), float(p.y(0.80))))
        self.beat("rise_ask")
        if old is not None:
            y = old.ceiling_y()
            up = self.new(still(arrow((0.95, y + 0.14), (0.95, y + 1.05), 0.20), stroke=(ORANGE, 6.0)), at_mid(tex("?", 60, ORANGE), 1.42, y + 0.60))
            self.go(self.leave(old, share=0.6), self.late(q, up), t=0.8)
            self.until_phrase("կարո՞ղ է առաստաղը", lead=-0.4)
            self.go(self.ripple((0.95, y), ORANGE, 0.6), t=0.7)
        else:
            self.go(on(q), t=0.7)
        self.until_phrase("աճող հաջորդականություն", lead=0.8)
        self.go(self.leave(q, share=0.5), self.late(p), t=0.9)
        self.until_phrase("մեկ հանած մեկ")
        self.go(on(formula), t=0.6)
        self.until_phrase("զրո, մեկ")
        self.go({p.k.shown: 1.0}, on(vals[0]), t=0.5)
        self.until_phrase("մեկ երկրորդ, երկու")
        self.go({p.k.shown: 2.0}, on(vals[1]), t=0.5)
        self.until_phrase("երկու երրորդ")
        self.go({p.k.shown: 3.0}, on(vals[2]), t=0.5)
        self.until_phrase("երեք քառորդ")
        self.go({p.k.shown: 4.0}, on(vals[3]), t=0.5)
        self.go(on(on_), t=0.4)
        self.until_phrase("Որտե՞ղ է առաստաղը")
        self.go(on(sup, y1), t=0.6)
        self.until_phrase("ծածկված է առաջին")
        self.go(on(y2), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause"], THINK["rise_ask"])
        self.plot, self.stop3 = p, dict(q=q, formula=formula, sup=sup, y1=y1, y2=y2, vals=vals, on_=on_)


    def b_rise_answer(self):
        p, k, T = self.plot, self.plot.k, self.stop3
        y1, y2 = self.panel((tex("y_1=1", 42, ORANGE), -0.05), (tex("y_2=1", 42, ORANGE), -0.80))
        w1 = self.new(at_mid(tex("0", 36), PANEL + 2.55, -0.05), cross((PANEL + 3.15, -0.05), 0.14))
        w2 = self.new(at_mid(tex(r"\frac12", 34), PANEL + 2.55, -0.80), cross((PANEL + 3.15, -0.80), 0.14))
        rings = [self.ring(p.at(n)) for n in (1, 2)]
        below = self.panel((tex(r"x_n=1-\frac1n<1", 42), 1.95))[0]
        trial = Level(p, 0.9, tex("0{,}9", 30))
        x11 = self.panel((tex(r"x_{11}=\frac{10}{11}>0{,}9", 36), 0.85))[0]

        def gaps(s, v):
            y1_ = float(p.y(1.0)) - 0.06
            s["g"].put(join(*[two_way((float(p.x(n)), p.at(n)[1] + p.R + 0.02), (float(p.x(n)), y1_), 0.09) for n in range(4, 25, 2)]), stroke=(INK, 2.4, v.a))
        arrows = Drawn(gaps, [("shapes", "g")], z=3.1)
        touch = self.new(at_mid(m := label(W["no_touch"], 26), END - m.width / 2 - 0.1, 1.15))
        sets = self.bottom(tex(r"\{x_{n+1},\,x_{n+2},\,\dots\}\subset\{x_n,\,x_{n+1},\,\dots\}", 34))
        never, never_z = self.panel((tex(r"y_{n+1}\le y_n", 44, ORANGE), 0.75), (tex(r"z_{n+1}\ge z_n", 44, ORANGE), -0.20))
        self.beat("rise_answer")
        k.lift.set_value(HIGH - 0.05 - float(p.y(1.0)))
        self.go(off(*self.paused, T["y1"], T["y2"], T["on_"], T["sup"]), self.late(y1, y2), {k.shown: 24.0, k.ones: win(1.0, 0.4, 1.0), k.top: win(1.0, 0.0, 0.3), k.lift: 0.0}, t=1.5)
        self.until_phrase("Ով ասաց")
        self.go(on(w1, w2, *rings), t=0.6)
        self.until_phrase("Բոլոր անդամները մեկից")
        self.go(off(w1, w2, *rings, *T["vals"], y1, y2, T["formula"]), {below.op: win(1.0, 0.5, 1.0)}, t=0.7)
        self.until_phrase("ավելի ցածր առաստաղից", lead=0.6)
        k.level.set_value(0.9)
        self.go(on(trial), {k.top: 0.25}, t=0.6)
        self.go({k.red: 1.0}, on(x11), t=0.6)
        self.until_phrase("Այս առաստաղին")
        self.go(off(trial, x11), {k.red: 0.0, k.top: 1.0}, t=0.6)
        self.until_phrase("ոչ մի անդամ չի հպվում")
        self.go(on(arrows, touch), t=0.6)
        self.until_phrase("Վարագույրը շարժելիս")
        self.go(off(arrows, touch), {k.cloth: 1.0}, on(sets), t=0.5)
        self.go({k.e: 8.5}, t=self.time_to("Ուրեմն ցանկացած", 2.0, 3.6), rate=ease_in_out_sine)
        self.until_phrase("ցանկացած հաջորդականության")
        self.go(on(never), t=0.6)
        self.until_phrase("իսկ հատակը երբեք")
        self.go(on(never_z), t=0.6)
        self.finish_beat()

    # ================================================================ the limits of ceiling and floor

    def b_limit(self):
        old = self.leave()
        g = Plot(ANY, unit=1.5, mid=0.10, low_numbers=True, share=0.0, only=0.0, stairs=1.0)
        head, bound = self.panel((lines(W["bounded"], 28), 3.02), (tex(r"m\le x_n\le M", 38), 2.10))
        falls, over = self.panel((tex(r"y_{n+1}\le y_n", 40, ORANGE), 1.35), (tex(r"y_n\ge z_n\ge z_1", 40, ORANGE), 0.70))
        why = self.panel((lines(W["monotone"], 26), -0.20))[0]
        both = self.panel((tex(r"\exists\,\lim y_n,\quad\exists\,\lim z_n", 38, ORANGE), -1.10))[0]
        small = self.panel((lines((label(W["unbounded"], 23, MUTED), tex(r"y_n=+\infty,\quad\varlimsup x_n=+\infty", 30, MUTED)), buff=0.16), -2.35))[0]
        z1 = Level(g, ANY.inf(1), tex("z_1", 32), dashed=True)
        p = self.first_plot(ones=1.0, stairs=1.0, share=0.0)
        one, minus = Level(p, 1.0), Level(p, -1.0)
        near = self.panel((tex(r"0<y_n-1\le\frac1n", 38, ORANGE), 2.75), (tex(r"y_n\to 1=\varlimsup x_n", 38), 1.90),
                          (tex(r"0<-1-z_n\le\frac1n", 38, ORANGE), 0.45), (tex(r"z_n\to -1=\varliminf x_n", 38), -0.40))
        up = self.new(at_mid(m := label(W["upper"], 25), END - m.width / 2 - 0.05, float(p.y(1.0)) - 0.36))
        low = self.new(at_mid(m := label(W["lower"], 25), END - m.width / 2 - 0.05, float(p.y(-1.0)) + 0.36))
        self.beat("limit")
        self.go(old, self.late(g), t=0.6)
        self.until_phrase("ցանկացած սահմանափակ")
        self.go(on(head, bound), t=0.6)
        self.until_phrase("չի բարձրանում", lead=1.0)
        self.go({g.k.share: 1.0}, {falls.op: win(1.0, 0.3, 0.6)}, t=2.0, rate=linear)
        self.until_phrase("հատակից ցածր")
        self.go({g.k.only: 1.0}, on(over, z1), t=0.8)
        self.until_phrase("միշտ գոյություն ունի", lead=1.2)
        self.go(on(why), t=0.6)
        self.go(on(both), t=0.6)
        self.until_phrase("Հատակի սահմանը")
        self.go(on(small), t=0.6)
        self.until_phrase("Մեր առաջին օրինակում")
        self.go(self.leave(share=0.5), self.late(p), t=0.8)
        self.go({p.k.share: 1.0}, on(*near[0::2]), t=1.4, rate=linear)
        self.until_phrase("մեկն ու մինուս մեկն")
        self.go(on(one, minus, *near[1::2]), t=0.6)
        self.until_phrase("հենց վերին և ստորին")
        self.go(on(up, low), t=0.6)
        self.finish_beat()
        self.plot = p

    # ================================================================ stop 4: two students

    def student(self, name, number, y):
        """A card with what one of them says."""
        said = lines((W["says"][0], W["says"][1].format(number)), 25, INK, 0.12)
        body = VGroup(label(name, 23, MUTED), said).arrange(np.array([0.0, -1.0, 0.0]), buff=0.13, aligned_edge=LEFT)
        at_left(body, PANEL + 0.10, y, 4.0)
        return self.new(body, frame(PANEL - 0.08, PANEL + 4.42, body.get_bottom()[1] - 0.15, body.get_top()[1] + 0.15, color=MUTED))

    def b_slip_ask(self):
        old = self.leave(*([self.plot] if self.plot is not None else []))
        if self.plot is None:
            self.plot = self.first_plot(ones=1.0)
        p = self.plot
        one, two = self.student(W["first"], "1", 2.85), self.student(W["second"], "1,1", 1.33)
        q = self.panel((label(W["q4"], 29), 0.20))[0]
        who = self.new(*[at_left(row(tex(r"\circ", 34, MUTED), label(t, 26), buff=0.12), PANEL + 2.25 * (i % 2), -0.42 - 0.58 * (i // 2)) for i, t in enumerate(W["who"])])
        formula = self.new(at_mid(tex(FLAT, 40), (X0 + END) / 2, -3.48))
        self.beat("slip_ask")
        self.go(old, on(p), {p.k.stairs: 0.0}, t=0.7)
        self.go(on(formula), t=0.4)
        self.until_phrase("Առաջինն ասում է")
        self.go(on(one), t=0.6)
        self.until_phrase("Երկրորդը նույնն")
        self.go(on(two), t=0.6)
        self.until_phrase("Ո՞վ է ճիշտ")
        self.go(on(q, who), t=0.6)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause"], THINK["slip_ask"])
        self.stop4 = dict(one=one, two=two, q=q, who=who, formula=formula)

    def b_slip_answer(self):
        p, k, T = self.plot, self.plot.k, self.stop4
        yes, no = self.new(check((PANEL + 4.02, 1.78), 44)), self.new(cross((PANEL + 4.05, 3.28), 0.15))
        self.one = one = Level(p, 1.0)
        m = Mark(p, 3.0)
        truth = self.new(at_mid(label(W["not_bound"], 27), (X0 + END) / 2, BOTTOM + 0.05))
        half = Level(p, 1.5)
        least = self.new(at_mid(row(label(W["least_bound"], 25), tex(r"\frac32", 32), buff=0.2), -1.2, float(p.y(1.5)) + 0.50))
        upper = self.new(at_mid(row(label(W["the_upper"], 25), tex("1", 34), buff=0.2), -1.2, float(p.y(1.0)) - 0.38))
        right = PANEL + 0.30                                          # room for the name of the level
        say = self.panel((tex(r"\forall\,\varepsilon>0", 42), 3.10), (tex(r"\exists\,N(\varepsilon)", 42), 2.38), (tex(r"\forall\,n>N(\varepsilon)", 42), 1.66), (tex(r"x_n<1+\varepsilon", 42), 0.94), x=right)
        box = self.new(frame(right - 0.18, right + 3.1, 0.55, 3.48, color=INK, width=2.4))
        e4, e7, why = self.panel((tex(r"\varepsilon=\frac14:\quad N=4", 38), -0.98), (tex(r"\varepsilon=\frac17:\quad N=7", 38), -1.90),
                                 (tex(r"n>N\ge\frac1\varepsilon\ \Rightarrow\ \frac1n<\varepsilon", 36), -2.95), x=right)
        self.lift1 = lev = Level(p, 1.25, tex(r"1+\varepsilon", 30))
        self.beat("slip_answer")
        self.go(off(*self.paused, T["q"], T["who"]), on(yes, no), t=0.5)
        self.until_phrase("Որքան էլ հեռու գնանք")
        k.level.set_value(1.0)
        k.after.set_value(3.0)
        self.go(on(one, m), {k.red: 1.0}, t=0.6)
        self.go({m.k.n: 17.0, k.after: 17.0}, t=self.time_to("Ուրեմն վերին սահմանը", 2.5, 4.4), rate=ease_in_out_sine)
        self.until_phrase("Ուրեմն վերին սահմանը")
        self.go(off(m, T["formula"]), {k.red: 0.0}, self.late(truth), t=0.6)
        self.until_phrase("ամենափոքր վերին եզրը")
        self.go(on(half, least), t=0.6)
        self.until_phrase("իսկ վերին սահմանը՝ մեկը")
        self.go(on(upper), t=0.6)
        self.until_phrase("Ճիշտ է այսպես")
        self.go(off(T["one"], T["two"], yes, no, half, least, upper, truth), t=0.4)
        self.go(self.view(p, **STRIP), t=1.1, rate=ease_in_out_sine)
        self.go(on(say[0]), t=0.4)
        self.until_phrase("ցանկացած դրական էպսիլոն")
        self.go(on(lev), t=0.5)
        self.until_phrase("ինչ-որ համարից հետո", lead=0.8)
        m = self.mark = Mark(p, 4.0)
        k.level.set_value(1.25)
        k.after.set_value(4.0)
        self.go(on(m, say[1], e4), t=0.6)
        self.go(on(say[2], say[3], box), {k.red: 1.0}, t=0.5)
        self.until_phrase("բոլոր անդամները փոքր են", lead=0.2)
        self.go({lev.k.v: 1 + 1 / 7, k.level: 1 + 1 / 7}, on(why), t=1.0, rate=ease_in_out_sine)
        self.go(self.ripple(p.at(6), RED), t=0.5)
        self.go({m.k.n: 7.0, k.after: win(7.0, 0.5, 1.0)}, on(e7), t=0.9)
        self.finish_beat()
        self.said = [*say, box, why, e4, e7]

    # ================================================================ stop 5: how many are above 1,1

    def b_count_ask(self):
        p, k = self.plot, self.plot.k
        formula, eps, q = self.panel((tex(FORMULA, 40), 3.10), (tex(r"\varepsilon=\frac1{10},\quad 1+\varepsilon=1{,}1", 36), 2.05), (lines(W["q5"], 29), 0.85))
        new = Level(p, 1.1, tex("1{,}1", 32))
        self.beat("count_ask")
        self.go(off(self.mark, *self.said), {k.dots: 0.0, k.red: 0.0}, t=0.6)
        self.go({self.lift1.k.v: 1.1, self.lift1.k.named: 0.0}, on(formula, eps), t=0.7)
        self.go(on(new), off(self.lift1), t=0.3)
        self.until_phrase("ճիշտ քանի՞ անդամ")
        self.go(on(q), t=0.6)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_5"], THINK["count_ask"])
        self.stop5 = dict(formula=formula, eps=eps, q=q, level=new)

    def b_count_answer(self):
        p, k, T = self.plot, self.plot.k, self.stop5
        rule = self.panel((tex(r"\frac1n>\frac1{10}\ \Rightarrow\ n<10", 36), 2.05))[0]
        even = self.new(at_left(label(W["even"], 26), PANEL, 1.30))
        four = self.panel((tex("n=2,\\ 4,\\ 6,\\ 8", 42, RED), 0.35))[0]
        ten = self.panel((tex(r"x_{10}=1{,}1", 38), -0.60))[0]
        nums = [self.new(at_mid(tex(str(n), 30), p.at(n)[0], p.at(n)[1] + 0.32)) for n in (2, 4, 6, 8, 10)]
        low = Level(p, 0.9, tex("0{,}9", 32))
        inf = self.panel((tex(r"x_n>1-\varepsilon=0{,}9", 36), -1.55), (label(W["infinitely"], 27), -2.15))
        odd = self.bottom(label(W["odd_low"], 22, MUTED), width=8.0)
        odd.move_to([(X0 + END) / 2, BOTTOM - 0.05, 0])
        far = self.goes_on(0.45)
        self.beat("count_answer")
        k.shown.set_value(0.0)
        k.dots.set_value(1.0)
        k.level.set_value(1.1)
        k.after.set_value(0.0)
        k.red.set_value(1.0)
        self.go(off(*self.paused, T["q"], T["eps"]), self.late(rule, even), t=0.6)
        self.until_phrase("երկրորդը, չորրորդը")
        self.go({k.shown: 2.0}, on(nums[0]), t=0.5)
        self.until_phrase("չորրորդը, վեցերորդը")
        self.go({k.shown: 4.0}, on(nums[1]), t=0.5)
        self.until_phrase("վեցերորդը և")
        self.go({k.shown: 6.0}, on(nums[2]), t=0.5)
        self.until_phrase("ութերորդը")
        self.go({k.shown: 8.0}, on(nums[3]), t=0.5)
        self.go(on(four), t=0.4)
        self.until_phrase("Տասներորդը ճիշտ")
        self.go({k.shown: 10.0}, on(nums[4]), t=0.5)
        self.go(on(ten), self.ripple(p.at(10), INK), t=0.6)
        self.until_phrase("զրո ամբողջ ինը")
        self.go(on(low, inf[0]), t=0.6)
        self.go({k.shown: 24.0}, on(odd), t=1.6, rate=linear)
        self.until_phrase("անվերջ թվով")
        self.go(on(inf[1], far), t=0.5)
        self.finish_beat()


    # ================================================================ the largest partial limit

    def b_largest(self):
        old = self.leave()
        E1, E2 = 0.27, 0.11
        g = Plot(ANY, unit=3.6, mid=1.12, only=0.0, stairs=1.0, share=0.0)
        k = g.k
        c = Level(g, C_UP, tex("c", 34))
        hi, lo = Level(g, C_UP + E1, tex(r"c+\varepsilon", 30)), Level(g, C_UP - E1, tex(r"c-\varepsilon", 30))
        m = Mark(g, 8.0)

        def light(s, v):
            y0, y1 = (float(g.y(C_UP + q * v.eps)) for q in (-1, 1))
            s["b"].put(boxes(X0, END, y0, y1), fill=(INK, 0.13 * v.a))
        band = Drawn(light, [("shapes", "b", 0.55)], eps=E1)
        right = PANEL + 0.28                                          # the names of the levels need some air
        head = self.panel((label(W["bounded_1"], 23, MUTED), 3.40), x=right)[0]
        to_c, a1, b1, b2 = self.panel(
            (tex(r"y_n\to c", 42, ORANGE), 2.75), (tex(r"x_n\le y_n<c+\varepsilon,\ \ n>N(\varepsilon)", 34), 1.85),
            (tex(r"y_n\ge c>c-\varepsilon", 34), 0.0), (tex(r"x_k>c-\varepsilon,\ \ k\ge n", 34), -0.65), x=right)
        a2 = self.new(at_left(tex(r"x_n>c+\varepsilon:", 34), right, 1.20), at_left(label(W["finitely"], 26), right + 0.35, 0.72))
        b3 = self.new(at_left(tex(r"x_n>c-\varepsilon:", 34), right, -1.35), at_left(label(W["infinitely"], 26), right + 0.35, -1.83))
        inside = self.panel((tex(r"c-\varepsilon<x_n<c+\varepsilon", 38), 1.90), (label(W["infinitely"], 27), 1.36), x=right)
        t32 = self.panel((label(W["t32"], 22, MUTED), 0.62), (lines(W["criterion"], 25), 0.05), x=right)
        d = Level(g, 1.68, tex("d", 34))
        mid = Level(g, (C_UP + 1.68) / 2, tex(r"\frac{c+d}2", 28), dashed=True)
        t33 = self.panel((label(W["t33"], 22, MUTED), -0.82), (tex(r"\varlimsup x_n=\lim y_n", 42), -1.40), x=right)
        box = self.new(around(t33[1], 0.16, color=INK, width=2.4))
        turned = self.panel((tex(r"\inf\{x_n,\,\dots\}=-\sup\{-x_n,\,\dots\}", 34, ORANGE), -2.35), (tex(r"\varliminf x_n=\lim z_n", 38), -3.00), x=right)
        no = self.new(cross((END + 0.62, float(g.y(1.68))), 0.12))
        few = self.new(at_mid(m_ := label(W["finitely"], 25), END - m_.width / 2 - 0.05, float(g.y(1.34)) + 0.34))
        self.beat("largest")
        self.go(old, self.late(g, head), t=0.8)
        self.go({k.share: 1.0}, t=1.4, rate=linear)
        self.go(on(c, to_c), t=0.6)
        self.until_phrase("ցանկացած դրական էպսիլոն")
        self.go(on(hi, lo), t=0.6)
        self.until_phrase("Ինչ-որ համարից հետո")
        self.go(on(m, a1), t=0.7)
        self.until_phrase("միայն վերջավոր քանակով", lead=0.7)
        k.level.set_value(C_UP + E1)
        self.go({k.red: 1.0}, on(a2), t=0.7)
        self.until_phrase("Իսկ ցե հանած")
        self.go({k.red: 0.0}, on(b1), t=0.6)
        self.until_phrase("անվերջ թվով են")
        self.go(on(b2), t=0.5)
        for n in (12, 17, 22):
            self.go(self.ripple(g.at(n), INK, 0.6), t=0.65)
        self.go(on(b3), t=0.5)
        self.until_phrase("Ուրեմն անվերջ թվով")
        self.go(off(a1, a2, b1, b2, b3), on(band), self.late(*inside), t=0.7)
        self.wave(g, 1.3)
        self.go({hi.k.v: C_UP + E2, lo.k.v: C_UP - E2, band.k.eps: E2, m.k.n: win(14.0, 0.4, 1.0)}, t=1.2, rate=ease_in_out_sine)
        self.until_phrase("մասնակի սահման է", lead=0.8)
        self.go(on(*t32), t=0.6)
        self.until_phrase("հենց ամենամեծը", lead=0.6)
        k.level.set_value((C_UP + 1.68) / 2)
        self.go(off(band, hi, lo, m), on(d, mid), {k.red: 1.0}, t=0.7)
        self.go(on(few, no), t=0.5)
        self.go(on(*t33, box), t=0.5)
        self.until_phrase("Հատակի դեպքում")
        self.go(on(turned[0]), t=0.6)
        self.go(on(turned[1]), t=0.6)
        self.finish_beat(HOLD["largest"])

    # ================================================================ when the limit exists

    def b_meet(self):
        old = self.leave()
        p = Plot(MEETING, unit=3.3, mid=-0.22, ticks=((-1, "-1"), (0, "0"), (0.5, r"\frac12")), low_numbers=True, shown=0.0)
        k = p.k
        zero = Level(p, 0.0, width=4.0)
        q, formula, between, there, back, t31 = self.panel(
            (label(W["when"], 27), 3.30), (tex(r"x_n=\frac{(-1)^n}{n}", 40), 2.45), (tex(r"z_n\le x_n\le y_n", 38), 1.55),
            (tex(r"y_n\to a,\ \ z_n\to a\ \Rightarrow\ x_n\to a", 33), 0.88), (tex(r"x_n\to a\ \Rightarrow\ x_{n_k}\to a", 34), 0.05), (label(W["t31"], 22, MUTED), -0.42))
        head = at_left(label(W["bounded_seq"], 25), PANEL + 0.1, -1.32, 4.1)
        r1, r2 = at_left(tex(r"\lim x_n=a\ \Leftrightarrow", 38), PANEL + 0.1, -1.98), at_left(tex(r"\varlimsup x_n=\varliminf x_n=a", 38), PANEL + 0.1, -2.70, 4.1)
        rule = self.new(head, r1, r2, around(VGroup(head, r1, r2), 0.18, color=INK, width=2.4))
        self.beat("meet")
        self.go(old, self.late(q, p), t=0.8)
        self.until_phrase("Վերցնենք մինուս մեկի")
        self.go(on(formula), t=0.6)
        self.go({k.shown: 24.0}, t=1.8, rate=linear)
        self.until_phrase("Առաստաղն ու հատակը")
        self.go({k.top: 1.0, k.bot: 1.0, k.room: 1.0, k.cloth: 1.0}, t=0.6)
        self.go({k.e: 18.5}, {between.op: win(1.0, 0.5, 0.65), there.op: win(1.0, 0.75, 0.9)}, t=self.time_to("Եվ հակառակը", 4.0, 6.0) - 0.7, rate=linear)
        self.go(on(zero), t=0.5)
        self.until_phrase("Եվ հակառակը")
        self.go(on(back, t31), t=0.6)
        self.until_phrase("այն և միայն այն դեպքում", lead=1.4)
        self.go(on(rule), t=0.7)
        self.finish_beat(HOLD["meet"])

    # ================================================================ stop 6: three groups

    def b_task_ask(self):
        old = self.leave()
        x0, x1 = -6.2, -2.35
        head = self.new(at_left(label(W["task"], 34), x0, 3.10, 8))
        rows = []
        for y, a, b in ((2.05, "x_n=1,", r"n=1,\,5,\,9,\,\dots"), (0.95, r"x_n=\frac1n,", r"n=2,\,4,\,6,\,\dots"), (-0.15, r"x_n=-1+\frac2n,", r"n=3,\,7,\,11,\,\dots")):
            rows.append(self.new(at_left(tex(a, 46, BLUE), x0, y), at_left(tex(b, 42), x1 + 0.4, y)))
        eight = self.new(at_left(label(W["first_eight"], 24, MUTED), x0, -1.45), at_left(tex(r"1;\ \ \frac12;\ -\frac13;\ \ \frac14;\ \ 1;\ \ \frac16;\ -\frac57;\ \ \frac18", 42), x0, -2.25, 7.8))
        q = self.panel((lines(W["t1"], 27), 2.95), (lines(W["t2"], 27), 1.60), (lines(W["t3"], 27), 0.25))
        self.beat("task_ask")
        self.go(old, self.late(head), t=0.8)
        self.until_phrase("Առաջին, հինգերորդ")
        self.go(on(rows[0]), t=0.6)
        self.until_phrase("Զույգ համարով")
        self.go(on(rows[1]), t=0.6)
        self.until_phrase("մնացածը՝ մինուս")
        self.go(on(rows[2]), t=0.6)
        self.go(on(eight), t=0.6)
        self.until_phrase("Գտեք բոլոր")
        self.go(on(q[0]), t=0.6)
        self.until_phrase("հետո՝ վերինն")
        self.go(on(q[1]), t=0.6)
        self.until_phrase("հատակը հպվո՞ւմ է", lead=0.7)
        self.go(on(q[2]), t=0.6)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_6"], THINK["task_ask"])

    def b_task_answer(self):
        old = self.leave()
        p = Plot(THREE, unit=2.45, ticks=((-1, "-1"), (0, "0"), (1, "1")), low_numbers=True, group=lambda n: {1: 1, 3: 2}.get(n % 4, 0))
        k = p.k
        levels = [Level(p, v) for v in (1.0, 0.0, -1.0)]
        three = [self.new(m) for m in at_left(parts((r"1,\quad", INK), (r"0,\quad", INK), ("-1", INK), size=42), PANEL, 2.65)]
        head, up, low = self.panel((label(W["partials"], 27), 3.30), (tex(r"\varlimsup x_n=1", 40), 2.00), (tex(r"\varliminf x_n=-1", 40), 1.35))
        lim = at_left(tex(r"\lim x_n", 40), PANEL + 2.75, 1.68, 1.5)
        no = self.new(lim, strike(lim))
        f1, f2 = self.panel((tex(r"-1+\frac2n>-1", 38), 0.42), (tex(r"-1+\frac2n\to -1", 38), -0.62))
        touch = self.new(at_left(row(label(W["touches"], 26), label(W["no"], 31), buff=0.45), PANEL, -1.72))
        wrong = self.new(at_left(tex(r"-\frac57", 34), PANEL, -2.70), cross((PANEL + 0.95, -2.70), 0.14))
        eleven = self.new(at_left(tex(r"x_{11}=-\frac9{11}<-\frac57", 34), PANEL + 1.50, -2.70, 2.9))
        ring = self.ring(p.at(11))

        def gaps(s, v):
            s["g"].put(join(*[two_way((float(p.x(n)), float(p.y(-1)) + 0.05), (float(p.x(n)), p.at(n)[1] - p.R - 0.02), 0.10) for n in range(3, 25, 4) if n > 9]), stroke=(INK, 2.6, v.a))
        arrows = Drawn(gaps, [("shapes", "g")], z=3.1)
        self.beat("task_answer")
        self.go(old, self.late(p, head), t=0.7)
        for i, name in ((0, "l1"), (1, "l0"), (2, "l2")):
            self.go({getattr(k, name): 1.0}, on(levels[i], three[i]), t=0.6)
            self.go({getattr(k, name): 0.0}, t=0.3)
        self.until_phrase("Ուրեմն վերինը")
        k.lift.set_value(HIGH - 0.05 - float(p.y(1.0)))
        k.sink.set_value(float(p.y(-1.0)) - LOW - 0.05)
        self.go({k.top: win(1.0, 0.0, 0.3), k.lift: 0.0}, on(up), t=1.0, rate=ease_in_out_sine)
        self.until_phrase("ստորինը՝ մինուս մեկը")
        self.go({k.bot: win(1.0, 0.0, 0.3), k.sink: 0.0}, on(low), t=1.0, rate=ease_in_out_sine)
        self.until_phrase("սահմանը գոյություն չունի")
        self.go(on(no), {k.room: 1.0}, off(levels[1]), t=0.6)
        self.until_phrase("Հատակը հենց սկզբից")
        self.go(off(levels[0], levels[2]), {k.cloth: win(1.0, 0.0, 0.2), k.e: 8.5}, t=2.4, rate=ease_in_out_sine)
        self.until_phrase("բոլոր անդամները դրանից")
        self.go(on(f1), t=0.6)
        self.until_phrase("բայց երրորդ խումբը")
        self.go({k.l2: 1.0}, on(f2, arrows), t=0.7)
        self.until_phrase("Ուրեմն հատակը")
        self.go(on(touch), t=0.6)
        self.go(on(wrong), t=0.5)
        self.go(on(eleven, ring), t=0.5)
        self.finish_beat(HOLD["task_answer"])

    # ================================================================ takeaway and the open question

    def b_takeaway(self):
        old = self.leave()
        x = -6.35
        head = at_left(label(W["bounded_1"], 32), x, 3.05, 8)
        w = [at_left(label(W["ceiling"], 29, ORANGE), x, 2.00), at_left(label(W["floor"], 29, ORANGE), x, 1.15)]
        l1 = at_left(tex(r"y_n\to\varlimsup x_n=L", 44), x + 2.35, 2.00, 6)
        l2 = at_left(tex(r"z_n\to\varliminf x_n", 44), x + 2.35, 1.15, 6)
        l3 = at_left(row(tex(r"x_n>L+\varepsilon:", 44), label(W["finitely"], 29), buff=0.3), x, 0.05, 8)
        l4 = at_left(row(tex(r"x_n>L-\varepsilon:", 44), label(W["infinitely"], 29), buff=0.3), x, -0.75, 8)
        a = l3.get_right()[0] + 0.25
        bracket = still(strokes([[a, 0.36], [a + 0.14, 0.36], [a + 0.14, -1.06]], [[a + 0.14, 0.36], [a + 0.14, -1.06], [a, -1.06]]), stroke=(MUTED, 2.6))
        eps = at_left(tex(r"\varepsilon>0", 42), a + 0.36, -0.35, 2)
        iff = at_left(lines(W["c_iff"], 29, INK, 0.16), x + 0.2, -2.02, 8)
        eq = at_left(tex(r"\varlimsup x_n=\varliminf x_n", 46), x + 0.2, -2.98, 8)
        box = around(VGroup(iff, eq), 0.20, color=INK, width=2.6)
        rows = [self.new(head), self.new(w[0], l1), self.new(w[1], l2), self.new(l3, eps, bracket), self.new(l4), self.new(iff, eq, box)]
        room = self.new(*self.small_room(4.55, 1.35))
        self.beat("takeaway")
        self.go(old, self.late(rows[0]), t=0.8)
        self.until_phrase("Սահմանափակ հաջորդականության")
        self.go(on(rows[1], room), t=0.6)
        self.until_phrase("հատակը՝ ստորին")
        self.go(on(rows[2]), t=0.6)
        self.until_phrase("Վերին սահման գումարած")
        self.go(on(rows[3]), t=0.6)
        self.until_phrase("վերին սահման հանած")
        self.go(on(rows[4]), t=0.6)
        self.until_phrase("Եթե այս երկու")
        self.go(on(rows[5]), t=0.7)
        self.finish_beat()
        self.card, self.room = rows, room

    @staticmethod
    def small_room(x, y, w=3.4, h=2.5):
        """The picture of the video in small: terms, curtain, ceiling and floor at number 7."""
        n = np.arange(1, 17)
        sx, sy = w / 16.5, h / 4.2
        px, py = x - w / 2 + sx * n, y + sy * np.array([FIRST(i) for i in n])
        edge, right = x - w / 2 + sx * 6.5, x + w / 2 + 0.1
        dots = [still(discs(a, b, 0.05), fill=(BLUE if i > 6 else MUTED, 1.0)) for i, a, b in zip(n, px, py)]
        return [still(boxes(x - w / 2, edge, y - h / 2, y + h / 2), fill=(MUTED, 0.28)), still(boxes(edge, right, y + sy * FIRST.inf(7), y + sy * FIRST.sup(7)), fill=(ORANGE, 0.12)),
                still(strokes([[x - w / 2, y]], [[right, y]]), stroke=(MUTED, 2.0)),
                still(strokes([[edge, y + sy * FIRST.sup(7)]], [[right, y + sy * FIRST.sup(7)]]), stroke=(ORANGE, 5.0)),
                still(dashes([edge, y + sy * FIRST.inf(7)], [right, y + sy * FIRST.inf(7)], 0.18), stroke=(ORANGE, 4.5)), *dots]

    def b_closing(self):
        S = 0.74
        x = 0.05
        wide = 6.7
        head = self.new(at_left(lines(W["home"], 32), x, 2.95, wide))
        comments = self.new(at_left(label(W["comments"], 26, MUTED), x, 2.05, wide))
        u = self.new(at_left(tex("u_n=(-1)^n", 42), x, 1.05), at_left(tex("v_n=-(-1)^n", 42), x + 3.4, 1.05))
        lu = self.new(at_left(tex(r"\varlimsup u_n=1", 42), x, 0.20), at_left(tex(r"\varlimsup v_n=1", 42), x + 3.4, 0.20))
        two = self.new(at_left(lines(W["two_bounded"], 28), x, -0.85, wide))
        asks = at_left(tex(r"\varlimsup(a_n+b_n)\ \ \mathbf{?}\ \ \varlimsup a_n+\varlimsup b_n", 44), x + 0.22, -2.00, wide - 0.44)
        ask = self.new(asks, around(asks, 0.22, color=INK, width=2.6))
        credit = self.new(at_left(label(W["credit"], 22, MUTED), x, -3.45, wide))
        card = VGroup(*self.card)
        middle = np.array([-7.11 + 0.35 + S * card.width / 2, 0.0, 0.0])
        about = card.get_center()
        self.beat("closing")
        moves = [m.animate(rate_func=smooth).scale(S, about_point=about).shift(middle - about) for m in self.card]
        self.go(off(self.room), *moves, {head.op: win(1.0, 0.6, 1.0)}, t=1.2)
        self.until_phrase("պատասխանը գրեք")
        self.go(on(comments), t=0.5)
        self.until_phrase("մինուս մեկի էներորդ")
        self.go(on(u), t=0.6)
        self.until_phrase("Երկուսի վերին սահմանն")
        self.go(on(lu), t=0.6)
        self.until_phrase("Ինչպե՞ս են կապված")
        self.go(on(two, ask), t=0.7)
        self.go(on(credit), t=0.5)
        self.finish_beat(HOLD["closing"])
