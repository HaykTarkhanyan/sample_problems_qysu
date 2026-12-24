"""An area caught between two sums: Darboux sums and the definite integral (script: math_analysis/active_videos/darboux/PLAN.md, version 2;
narration narration/ma_darboux.hy.json, 22 beats; after Musoyan, part 1, sections 5.2-5.3).

The area under x^2 between a lower and an upper sum; what one more point does (stop 1); any lower sum against any upper one; the red area
for eight parts (stop 2); the red rectangles slide into one column (the high point); how many parts for 0,01 (stop 3); the criterion;
Dirichlet's function (stop 4); one spike against a wrong claim (stop 5); an increasing function with infinitely many jumps, the same slide
again; the area is 1/3; the slide to the right for 1/x (stop 6); takeaway and an open question.

Steps (from animations/; PY = the main checkout's .venv python, every run through tools/non_essential/with_lock.py):
    PY tools/non_essential/check_anchors.py scenes/ma_darboux_narrated.py narration/ma_darboux.hy.json
    PY tools/non_essential/draft_narration.py narration/ma_darboux.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/ma_darboux_narrated.py MaDarbouxNarrated
    NARRATION_DRAFT=1 MA_FROM=gap_ask MA_TO=column PY tools/render_check.py scenes/ma_darboux_narrated.py MaDarbouxNarrated
MA_FROM / MA_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations.
Length follows the narration, at most 9 min with the pauses (THINK) and holds (HOLD) of PLAN.md. The pictures are in ma_darboux_stage.py.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_darboux_stage import (  # noqa: E402
    BLUE, INK, MUTED, NOTHING, ORANGE, RECIP, RED, SCALE_X, SIDE, SQUARE, STAIRS, X0, Y0, PANEL, Board, DarbouxBase, Drawn, Fine, Part,
    Scale, Steps, VGroup, around, boxes, check, climber, clip01, cross, cuts, dashes, dirichlet_lens, dirichlet_levels, discs,
    ease_in_out_sine, equal, fit, ground, join, label, lamps, linear, magnifier, mix, off, on, parts, reduced_fractions, restless, row,
    spike_columns, spike_graph,
    stairs_picture, still, strokes, tex, there_and_back, two_way, uneven_division, win,
)
from manim import DOWN, LEFT  # noqa: E402

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": ("Մակերեսը՝ բռնված", "երկու գումարի միջև"),
    "darboux": "Դարբուի գումարներ",
    "lower": "ստորին գումար", "upper": "վերին գումար",
    "area": "՝ մակերեսը",
    "not_reached": "չի ընդունվում",
    "abc": ("ա)", "բ)", "գ)"),
    "pause": "Դադար տվեք և մտածեք",
    "pause_c": "Դադար տվեք և հաշվեք",
    # stop 1
    "q1": "Եվս մեկ կետ. ի՞նչ կլինի",
    "o1": (("երկուսն էլ կմեծանան",), ("s-ը չի փոքրանա,", "S-ը չի մեծանա"), ("կարող է և", "հակառակը լինել")),
    "o1why": "սյուներն ավելի շատ են",
    # stop 2
    "width": "լայնությունը", "height": "բարձրությունը", "count": "քանակը",
    "q2": "Որքա՞ն կդառնա կարմիր մակերեսը",
    # stop 3 and the criterion
    "yours": "Ձեր տրոհումը",
    "bounded_on": ("-ը սահմանափակ է", "հատվածում"),
    "every": "ցանկացած տրոհման համար",
    "iff": ("Ինտեգրալը գոյություն ունի", "այն և միայն այն դեպքում, երբ"),
    "t22": "Թեորեմ 2.2",
    "riemann": "Ռիմանի գումար",
    "otherwise": ("Հակառակ դեպքում ինտեգրալը", "գոյություն չունի"),
    # stop 4
    "dirichlet": "Դիրիխլեի ֆունկցիան",
    "rational": "ռացիոնալ", "irrational": "իռացիոնալ",
    "dense": ("Ցանկացած մասում կան", "և՛ ռացիոնալ, և՛ իռացիոնալ", "կետեր"),
    "more": ("Իսկ եթե մասերն", "ավելի շատ լինե՞ն"),
    "bounded": "սահմանափակ է", "not_integrable": "ինտեգրելի չէ",
    # stop 5
    "claim_q": "Ճի՞շտ է պնդումը",
    "claim": ("«Դիրիխլեի ֆունկցիան անընդհատ չէ և ինտեգրելի չէ,", "ուրեմն", "խզում ունեցող ոչ մի ֆունկցիա ինտեգրելի չէ»"),
    "s1": ("1. Ամենաշատը քանի՞ մասի", "կարող է պատկանել կետը"),
    "closed": "Մասերը փակ են՝",
    "s2": "2. Հերքո՞ւմ է սա պնդումը",
    "yet": "Խզում կա, բայց ինտեգրելի է",
    # the staircase and the theorem
    "integer_part": "՝ ամբողջ մաս",
    "t34": "Թեորեմ 3.4. հատվածում մոնոտոն ֆունկցիան ինտեգրելի է",
    # stop 6
    "your_turn": "Ձեր հերթն է",
    "no_sums": "Գումարները հաշվել պետք չէ",
    "eleven": "բավական է, բայց ամենաքիչը չէ",
    # cards
    "c2": "Մոնոտոն ֆունկցիա՝ մեկ նեղ սյուն",
    "c3": "Սահմանափակ լինելը բավարար չէ",
    "c4": "Անընդհատ լինելն անհրաժեշտ չէ",
    "home": "Մի հարց տանը մտածելու համար",
    "home_q": "Ինտեգրելի՞ է այս ֆունկցիան",
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
    "credit": "Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1",
}

BEATS = ["hook", "lower", "upper", "point_ask", "point_answer", "any_two", "gap_ask", "slide", "column", "parts_ask", "parts_answer", "criterion",
         "dirichlet_ask", "dirichlet_answer", "slip_ask", "spike", "jumps", "third", "task_ask", "task_answer", "takeaway", "closing"]
CHAPTERS = ["hook", "lower", "dirichlet_ask", "slip_ask", "jumps", "third", "task_ask", "takeaway"]        # they need nothing from before
THINK = {"point_ask": 6, "gap_ask": 7, "parts_ask": 5, "dirichlet_ask": 7, "slip_ask": 7, "task_ask": 7}   # seconds of silence for the viewer
HOLD = {"upper": 1.5, "slide": 3.0, "task_answer": 1.5, "closing": 2.0}                                    # silence for the picture (PLAN.md)

THIRD = 1 / 3
UNEVEN = (0.0, 0.1, 0.22, 0.3, 0.45, 0.75, 1.0)          # the division of the staircase; its longest part is 0,3
NAME = (X0 + SIDE / 2, 3.35)                              # the formula of the function, over the plot


def at_left(mob, x, y, width=4.4):
    fit(mob, width)
    return mob.move_to([x, y, 0], aligned_edge=LEFT)


def at_mid(mob, x, y):
    return mob.move_to([x, y, 0])


def lines(texts, size=26, color=INK, buff=0.12):
    return VGroup(*[label(t, size, color) for t in texts]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def halves(p):
    """A division with every part cut in two."""
    p = np.asarray(p, float)
    return np.sort(np.concatenate([p, (p[:-1] + p[1:]) / 2]))


class MaDarbouxNarrated(DarbouxBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_darboux"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        start = max(BEATS.index(c) for c in CHAPTERS if BEATS.index(c) <= i)
        self.scale, self.board, self.paused, self.card, self.some = Scale(), None, (), [], None
        if start < i:
            self.next_section("before", skip_animations=True)
        for k in range(start, j + 1):
            if k == i and start < i:
                self.next_section("shown", skip_animations=False)
            getattr(self, f"b_{BEATS[k]}")()

    # ---------------------------------------------------------------- small things

    def ready(self, *mobs):
        """They are in the scene from now on; what they show is up to their knobs."""
        for m in mobs:
            m.op.set_value(1.0)
            m.follow()
            self.add(m)

    def swap(self, old, new):
        """`new` looks like `old` at this moment and takes its place at once; a cross-fade would flash."""
        self.ready(new)
        old.op.set_value(0.0)
        old.follow()
        self.remove(old)

    def leave(self, *keep, share=1.0):
        """Everything on the screen fades out, except `keep`, within this share of the play."""
        return {m.op: 0.0 if share == 1 else win(0.0, 0.0, share) for m in self.shown() if m not in keep}

    @staticmethod
    def late(*mobs):
        """They come in the second half of the play, when the old texts are gone."""
        return {m.op: win(1.0, 0.45, 1.0) for m in mobs}

    def sc(self, **values):
        """Targets for the scale."""
        return {getattr(self.scale.k, name): v for name, v in values.items()}

    def quiet(self, **values):
        """The scale without marks, then `values`."""
        return self.sc(**{**dict(sa=0.0, Sa=0.0, red=0.0, ga=0.0, many=0.0, La=0.0, Ua=0.0, onea=0.0, siga=0.0), **values})

    @staticmethod
    def strips(b, points):
        """The parts between neighbouring points, as boxes over the whole height of the plot."""
        return [(float(b.x(p)), float(b.x(q)), Y0, Y0 + SIDE) for p, q in zip(points, points[1:])]

    def gone(self, m):
        m.op.set_value(0.0)
        m.follow()
        self.remove(m)

    def light(self, lamp, *also, t=1.2):
        """The boxes of `lamp` light up one after another."""
        self.ready(lamp)
        self.go({lamp.k.r: (lamp.count + 0.4, 0.0, 1.0, linear)}, *also, t=t)
        self.gone(lamp)

    def blink(self, lamp, *also, t=1.2):
        """All boxes of `lamp` light up together and fade."""
        self.ready(lamp)
        self.go({lamp.k.all: (1.0, 0.0, 1.0, there_and_back)}, *also, t=t)
        self.gone(lamp)

    def climb(self, b, t=1.4):
        """A dot runs along the whole graph: the function grows."""
        dot = climber(b)
        self.ready(dot)
        self.go({dot.k.q: 1.0}, t=t, rate=ease_in_out_sine)
        self.go(off(dot), t=0.4)

    def one_on_another(self, st, levels, t):
        """The rectangles light up from the lowest to the highest; a level runs from the upper edge of each to the next one."""
        box, n = np.array(st.boxes_now()).T, len(st.order())
        run = n + 0.4
        self.light(lamps([box[i] for i in st.order()], RED, 0.45, 1.0, z=2.9),
                   {levels.op: win(1.0, 0.0, 0.05), levels.k.g: (1.0, 0.7 / run, (n - 0.3) / run, linear)}, t=t)

    def panel(self, *items):
        """Rows of the panel as (mobject, y); returns them as things that show and hide."""
        return [self.new(at_left(m, PANEL, y)) for m, y in items]

    def fractions_below(self, board, values):
        """Names of points of division under the axis, as (value, tex)."""
        return self.new(*[at_mid(tex(t, 28, MUTED), float(board.x(q)), Y0 - 0.52) for q, t in values])

    def levels(self, steps):
        """Dashed levels: the upper edge of each rectangle is the lower edge of the next one."""
        idx = steps.order()
        b = steps.b

        def draw(s, v):
            out = []
            for k, (i, j) in enumerate(zip(idx, idx[1:])):
                y, share = float(b.y(steps.hi[i])), float(clip01(v.g * (len(idx) - 1) - k))
                a, c = float(b.x(steps.p[min(i, j)])), float(b.x(steps.p[max(i, j) + 1]))
                if share > 0.02:
                    out.append(dashes((a, y), (mix(a, c, share), y), 0.13))
            s["d"].put(join(*out), stroke=(INK, 2.6, 0.9 * v.a))
        return Drawn(draw, [("shapes", "d")], z=3.6, g=0.0)

    def letters(self):
        """The three letters of a card, in one row at the top of the panel; what is said about them comes at their right."""
        self.letter_x = [PANEL + 0.25 + 1.45 * i for i in range(3)]
        return self.new(*[at_mid(label(t, 26), x, 3.45) for t, x in zip(W["abc"], self.letter_x)])

    # ================================================================ the hook

    def b_hook(self):
        b = self.board = Board(SQUARE, graph=0.02, area=0.0)
        st = Steps(b, equal(8), hi0=np.ones(8), lowg=0.0, mu=0.0)
        s8, S8 = SQUARE.sums(equal(8))
        self.name = self.new(at_mid(tex("f(x)=x^2", 38), *NAME))
        self.title = self.new(at_left(lines(W["title"], 34, INK, 0.18), PANEL, 2.8))
        ask = self.new(at_mid(tex("?", 80), float(b.x(0.80)), float(b.y(0.22))))
        self.ask2 = self.new(at_mid(tex("?", 44), SCALE_X + 0.42, float(b.y((s8 + S8) / 2))))
        self.ready(b, st)
        self.beat("hook")
        self.go({b.k.graph: 1.0}, on(self.name, self.title), t=1.4)
        self.go({b.k.area: 1.0}, t=1.5, rate=ease_in_out_sine)
        self.until_phrase("զրոյից մեկ հատվածում")
        line = ground(b)
        self.ready(line)
        self.go({line.k.u: 1.0}, t=1.1, rate=ease_in_out_sine)
        self.go(off(line), t=0.6)
        self.until_phrase("Բանաձև չունենք")
        self.go(on(ask), t=0.5)
        self.go(*self.pulse(ask, s=1.15), t=0.7)
        self.until_phrase("մակերեսը կարող ենք բռնել")
        self.go({b.k.areaa: (2.0, 0.0, 1.0, there_and_back)}, t=1.3)
        self.until_phrase("երկու թվի միջև")
        self.go(*self.pulse(ask, s=1.25), t=0.9)
        self.until_phrase("ներսից լցնելով")
        self.go(off(ask), {st.k.low: win(1.0, 0.0, 0.1), st.k.lowg: (8.0, 0.0, 1.0, linear)}, t=1.3)
        self.until_phrase("դրսից ծածկելով")
        self.go({st.k.up: win(1.0, 0.0, 0.3), st.k.mu: 1.0}, t=1.3)
        self.until_phrase("Որքա՞ն կարող ենք մոտեցնել")
        for name, v in dict(s=s8, S=S8, val=0.0).items():
            getattr(self.scale.k, name).set_value(v)
        self.go(on(self.scale, self.ask2), self.sc(sa=1.0, Sa=1.0), t=0.8)
        self.until_phrase("այդ երկու թիվը")
        self.go(*self.pulse(self.ask2, s=1.35), self.ripple((SCALE_X, float(b.y(s8))), BLUE, 0.6), self.ripple((SCALE_X, float(b.y(S8))), ORANGE, 0.6), t=1.0)
        self.until_phrase("գոյություն ունի՞ ֆունկցիա")
        self.some = some = restless(b)                                           # the graph comes loose: some function; the marks are its two sums for 8 parts
        self.ready(some)
        b.k.grapha.set_value(0.0)
        b.follow()
        self.scale.source = some.sums
        rest = self._beat_end - self.renderer.time
        self.go({some.k.t: (1.0, 0.0, 1.0, linear)}, {m.op: win(0.0, 0.0, 0.8 / rest) for m in (st, self.name)}, {b.k.areaa: win(0.0, 0.0, 0.8 / rest)}, t=rest)
        self.scale.source = None
        self.finish_beat()

    # ================================================================ the two sums for four parts

    def b_lower(self):
        old = self.leave(self.scale)
        b = self.board = Board(SQUARE, area=1.0)
        st = self.four = Steps(b, equal(4), hi0=np.ones(4), lowg=0.0, mu=0.0)
        self.name = self.new(at_mid(tex("f(x)=x^2", 38), *NAME))
        self.cuts4 = cuts(b, equal(4)[1:-1])
        self.quarters = self.fractions_below(b, ((0.25, r"\frac14"), (0.5, r"\frac12"), (0.75, r"\frac34")))
        s4 = SQUARE.sums(equal(4))[0]

        def dots(s, v):
            u = clip01(v.run - np.arange(4))                         # in each part a dot runs down the graph to the smallest value
            q = equal(4)[:-1] + np.maximum(v.r, 0.5 + 0.5 * np.cos(np.pi * u)) / 4      # at the left ends (r = 0), at the right ends (r = 1)
            keep = u > 0.01
            size = 0.085 * (clip01(6 * u) + 0.5 * np.sin(np.pi * u) + 0.6 * v.big)
            s["d"].put(discs(b.x(q[keep]), b.y(q[keep] ** 2), size[keep]) if keep.any() else NOTHING, fill=(INK, v.a))
        self.ends = Drawn(dots, [("shapes", "d")], z=3.8, r=0.0, run=0.0, big=0.0)
        heights = []
        for q, t in zip(equal(4), ("0", r"\frac1{16}", r"\frac4{16}", r"\frac9{16}")):
            x, y = b.at(q)[:2]
            heights.append(at_mid(tex(t, 28, BLUE), x - 0.27 if q else x + 0.24, y + 0.38 if q else y + 0.26))
        self.heights = self.new(*heights)
        total = parts(("s=", BLUE), (r"\Bigl(", INK), ("0", BLUE), ("+", INK), (r"\frac1{16}", BLUE), ("+", INK), (r"\frac4{16}", BLUE), ("+", INK),
                      (r"\frac9{16}", BLUE), (r"\Bigr)", INK), (r"\cdot\frac14", INK), size=30)
        self.low_rows = self.panel((label(W["lower"], 26, BLUE), 2.95), (total, 2.25), (tex(r"=\frac{14}{64}\approx 0{,}22", 32, BLUE), 1.40))
        self.scale.digits = 2
        if self.some is not None:
            old[self.some.op] = win(0.0, 0.0, 0.4)                   # the wave is gone before the parabola is back
        self.beat("lower")
        self.go(old, on(self.scale, b), {self.name.op: win(1.0, 0.3, 1.0)}, self.quiet(), t=0.8)
        self.scale.k.val.set_value(1.0)
        self.ready(st)
        self.until_phrase("չորս հավասար մասի")
        self.go(on(self.cuts4, self.quarters), t=0.5)
        four = self.strips(b, equal(4))
        self.light(lamps(four), t=self.time_to("Յուրաքանչյուր մասում", 1.0, 1.8))
        self.until_phrase("Յուրաքանչյուր մասում")
        self.ready(self.ends)
        self.light(lamps(four, fill=0.08), {self.ends.k.run: (4.0, 0.0, 4 / 4.4, linear)}, t=self.time_to("և կառուցենք", 3.0, 5.0))
        self.until_phrase("կառուցենք այդ բարձրությամբ սյուն")
        self.go({st.k.low: win(1.0, 0.0, 0.08), st.k.lowg: (4.0, 0.0, 1.0, linear)}, t=2.4)
        self.until_phrase("Մեր ֆունկցիան աճում է")
        self.climb(b, 1.4)
        self.until_phrase("մասի ձախ ծայրում է")
        self.go({self.heights.op: win(1.0, 0.0, 0.5), self.ends.k.big: (1.0, 0.0, 1.0, there_and_back)}, t=1.1)
        self.until_phrase("Սյուների մակերեսների գումարը")
        fly = [h.copy().set_z_index(7) for h in heights]
        self.add(*fly)
        self.temporary += fly
        self.allow_overlap(*fly)
        self.go(on(self.low_rows[0]), {self.low_rows[1].op: win(1.0, 0.65, 1.0)}, *[f.animate.move_to(total[i]) for f, i in zip(fly, (2, 4, 6, 8))], t=1.3)
        self.until_phrase("մոտ զրո ամբողջ")
        self.scale.k.s.set_value(0.0)
        self.go(on(self.low_rows[2]), self.sc(sa=win(1.0, 0.0, 0.3), s=s4), t=1.0)
        self.finish_beat()

    def b_upper(self):
        b, st = self.board, self.four
        S4 = SQUARE.sums(equal(4))[1]
        total = parts(("S=", ORANGE), (r"\Bigl(", INK), (r"\frac1{16}", ORANGE), ("+", INK), (r"\frac4{16}", ORANGE), ("+", INK), (r"\frac9{16}", ORANGE),
                      ("+", INK), (r"\frac{16}{16}", ORANGE), (r"\Bigr)", INK), (r"\cdot\frac14", INK), size=30)
        up = self.panel((label(W["upper"], 26, ORANGE), 0.55), (total, -0.15), (tex(r"=\frac{30}{64}\approx 0{,}47", 32, ORANGE), -1.00))
        between = self.panel((parts((r"\frac{14}{64}", BLUE), ("<A<", INK), (r"\frac{30}{64}", ORANGE), size=36), -2.05))[0]
        area = self.new(at_left(row(tex("A", 32), label(W["area"], 22, MUTED), buff=0.05), PANEL + 2.45, -2.05, 1.9))
        head = self.new(at_left(label(W["darboux"], 28), PANEL, 3.52))
        self.part = part = Part(1.05)
        no = self.new(at_mid(label(W["not_reached"], 22, MUTED), 5.55, 3.58))
        general = self.panel((tex(r"I_i=[x_i,\,x_{i+1}]", 34), 0.10), (tex(r"m_i=\inf_{I_i} f", 34, BLUE), -0.72), (tex(r"s=\sum_i m_i\,\Delta x_i", 34, BLUE), -1.72),
                             (tex(r"S=\sum_i M_i\,\Delta x_i", 34, ORANGE), -2.75))
        sup = self.new(at_left(tex(r"M_i=\sup_{I_i} f", 34, ORANGE), PANEL + 2.25, -0.72, 2.1))
        self.beat("upper")
        self.go(off(self.heights), t=0.4)
        self.until_phrase("ամենամեծ արժեքները")
        self.go({self.ends.k.r: 1.0}, on(up[0]), t=1.2, rate=ease_in_out_sine)
        self.until_phrase("ծածկում են ամբողջ մակերեսը")
        self.go({st.k.up: win(1.0, 0.0, 0.3), st.k.mu: 1.0}, {up[1].op: win(1.0, 0.6, 1.0)}, t=1.3)
        self.until_phrase("մոտ զրո ամբողջ")
        self.scale.k.S.set_value(1.0)
        self.go(on(up[2]), self.sc(Sa=win(1.0, 0.0, 0.3), S=S4), t=1.0)
        self.until_phrase("այս երկու գումարի միջև")
        self.go(on(between, area), {b.k.areaa: (2.6, 0.0, 1.0, there_and_back)}, t=1.2)
        self.until_phrase("Սրանք Դարբուի գումարներն են")
        self.go(on(head), t=0.6)
        self.until_phrase("Ընդհանուր դեպքում")
        self.go(off(head, *self.low_rows, *up, between, area, self.ends), t=0.6)
        self.until_phrase("ամեն մասում")
        self.go(on(part, general[0], no), t=0.7)
        self.until_phrase("ճշգրիտ ստորին")
        self.go({part.k.inf: 1.0}, on(general[1]), t=0.6)
        self.until_phrase("վերին եզրերը")
        self.go({part.k.sup: 1.0}, on(sup), t=0.6)
        self.go(on(general[2]), t=0.6)
        self.go(on(general[3]), t=0.6)
        self.finish_beat(HOLD["upper"])
        self.leftover = [part, no, sup, *general]

    # ================================================================ stop 1: one more point

    def b_point_ask(self):
        b = self.board
        sign = tex("?", 34)

        def wander(s, v):
            x = float(b.x(v.q))
            s["t"].put(strokes([[x, Y0 - 0.46]], [[x, Y0 - 0.16]]), INK, 4.0, v.a, glow=0.7)
            sign.move_to([x, Y0 - 0.74, 0]).set_opacity(v.a)
        w = Drawn(wander, [("glows", "t")], z=4, extra=(sign,), q=0.14)
        head = self.new(at_left(label(W["q1"], 28), PANEL, 3.35))
        rows = []
        looks = ((r"\uparrow", r"\uparrow"), (r"\uparrow", r"\downarrow"), (r"\updownarrow", r"\updownarrow"))
        for i, y in enumerate((2.30, 1.05, -0.20)):
            text = lines(W["o1"][i], 24)
            if i == 0:
                text = VGroup(*text, label(W["o1why"], 22, MUTED)).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            at_left(text, PANEL + 0.52, y, 3.1)
            letter = label(W["abc"][i], 25)
            letter.move_to([PANEL + letter.width / 2, text[0].get_center()[1], 0])
            arrows = [at_mid(tex(t, 40, c), PANEL + 3.92 + 0.28 * k, y) for k, (t, c) in enumerate(zip(looks[i], (BLUE, ORANGE)))]
            rows.append(self.new(letter, text, *arrows))
        self.beat("point_ask")
        self.go(off(*self.leftover, self.quarters), t=0.6)
        self.until_phrase("ևս մեկ կետ")
        self.go(on(w), {w.k.q: 0.62}, t=1.5, rate=ease_in_out_sine)
        self.until_phrase("Ի՞նչ կլինի")
        self.go(on(head), {w.k.q: 0.36}, t=1.2, rate=ease_in_out_sine)
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(rows[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ ստորինը")
        self.go(on(rows[1]), t=0.5)
        self.until_phrase("Երրորդ՝ կարող է")
        self.go(on(rows[2]), {w.k.q: 0.84}, t=1.4, rate=ease_in_out_sine)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause"], THINK["point_ask"])
        self.stop1 = (head, rows, w)

    def b_point_answer(self):
        b, (head, rows, w) = self.board, self.stop1
        yes = self.new(check((PANEL - 0.28, rows[1][0].get_center()[1]), 40))
        letters = self.letters()
        good = self.new(check((self.letter_x[1] + 0.48, 3.45), 36))
        no_c, no_a = (self.new(cross((self.letter_x[i] + 0.48, 3.45), 0.12, 5)) for i in (2, 0))
        one = Steps(b, equal(1), low=1.0, up=1.0)
        two = Steps(b, equal(2), lo0=[0, 0], hi0=[1, 1], low=1.0, up=1.0, ml=0.0, mu=0.0)
        half = cuts(b, [0.5], color=INK)
        half_name = self.fractions_below(b, ((0.5, r"\frac12"),))
        right = self.new(at_mid(tex(r"\frac14", 32, BLUE), float(b.x(0.75)), float(b.y(0.125))))
        left = self.new(at_mid(tex(r"\frac14", 32, ORANGE), float(b.x(0.12)), float(b.y(0.145))))
        s_, S_ = self.panel((parts(("s=", BLUE), (r"\frac12\cdot", INK), (r"\frac14", BLUE), ("=", INK), (r"\frac18", BLUE), size=38), 2.30),
                            (parts(("S=", ORANGE), (r"\frac12\cdot", INK), (r"\frac14", ORANGE), (r"+\frac12\cdot", INK), ("1", ORANGE), ("=", INK), (r"\frac58", ORANGE),
                                   size=38), 1.20))
        part = Part(0.55)
        for name in ("inf", "sup", "cut"):
            getattr(part.k, name).set_value(1.0)
        low, up, wide = self.panel((tex(r"m'\ge m_i,\quad m''\ge m_i", 34, BLUE), -1.08), (tex(r"M'\le M_i,\quad M''\le M_i", 34, ORANGE), -1.70),
                                   (tex(r"\Delta'+\Delta''=\Delta x_i", 34), -2.36))
        self.beat("point_answer")
        self.go(off(*self.paused, w), on(yes), t=0.5)
        self.until_phrase("միայն մեկ մաս")
        self.go(off(head, *rows, yes, self.four, self.cuts4), on(one), {letters.op: win(1.0, 0.4, 1.0), good.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("գումարները զրո և մեկ են")
        self.scale.digits = 3
        self.go(self.sc(s=0.0, S=1.0), t=0.9)
        self.until_phrase("մեջտեղի կետը")
        self.swap(one, two)
        self.go(on(half, half_name), t=0.5)
        self.until_phrase("Աջ կեսում")
        self.go({two.k.ml: 1.0, right.op: win(1.0, 0.6, 1.0)}, t=1.1)
        self.until_phrase("ձախ կեսում")
        self.go({two.k.mu: 1.0, left.op: win(1.0, 0.6, 1.0)}, t=1.1)
        self.until_phrase("Ստորին գումարը դարձավ")
        self.go(on(s_), self.sc(s=1 / 8), t=0.9)
        self.until_phrase("վերինը՝ հինգ ութերորդ")
        self.go(on(S_), self.sc(S=5 / 8), t=0.9)
        self.until_phrase("Որտեղ էլ դնենք կետը")
        self.go(off(s_, S_), {part.op: win(1.0, 0.35, 1.0)}, t=0.9)
        self.until_phrase("ավելի ցածր չի լինի")
        self.go({part.k.m2: 1.0}, on(low), t=0.8)
        self.until_phrase("իսկ ամենամեծը")
        self.go({part.k.M2: 1.0}, on(up), t=0.8)
        self.go(on(no_c), t=0.4)
        self.until_phrase("հին սյան տեղում են")
        self.go({part.k.wide: 1.0}, on(wide), t=0.7)
        self.go(on(no_a), t=0.4)
        self.finish_beat()

    # ================================================================ any lower sum, any upper sum

    def b_any_two(self):
        b = self.board
        three, four = equal(3), equal(4)
        both = np.unique(np.concatenate([three, four]).round(12))
        mid = (both[:-1] + both[1:]) / 2
        lo3, hi4 = SQUARE.bounds(three)[0], SQUARE.bounds(four)[1]
        low3, up4 = Steps(b, three, low=1.0), Steps(b, four, up=1.0, fill=0.3)
        merged = Steps(b, both, lo0=lo3[np.searchsorted(three, mid) - 1], hi0=hi4[np.searchsorted(four, mid) - 1], low=1.0, up=1.0, ml=0.0, mu=0.0)
        r3 = cuts(b, three, y=Y0 - 0.78, color=BLUE, ruler=1.0)
        r4 = cuts(b, four, y=Y0 - 1.12, color=ORANGE, ruler=1.0)
        rulers = self.new(at_mid(tex("s_1", 28, BLUE), X0 + SIDE + 0.32, Y0 - 0.78), at_mid(tex("S_2", 28, ORANGE), X0 + SIDE + 0.34, Y0 - 1.14))
        s1, S2, (s, S) = SQUARE.sums(three)[0], SQUARE.sums(four)[1], SQUARE.sums(both)
        chain = parts(("s_1", BLUE), (r"\le", INK), ("s", BLUE), (r"\le", INK), ("S", ORANGE), (r"\le", INK), ("S_2", ORANGE), size=48)
        at_left(chain, PANEL + 0.1, 1.9)
        first, middle, last = self.new(chain[0], chain[1], chain[2]), self.new(chain[3]), self.new(chain[4], chain[5], chain[6])
        n1, n2 = self.panel((tex(r"s_1\approx 0{,}185\quad s\approx 0{,}243", 32, BLUE), 0.85),
                            (tex(r"S=0{,}4375\quad S_2\approx 0{,}469", 32, ORANGE), 0.20))
        self.beat("any_two")
        self.scale.digits = 3
        self.go(self.leave(self.scale, b, self.name), on(low3, up4, r3, r4, rulers), self.sc(s=s1, S=S2), t=0.7)
        self.until_phrase("ոչ մի ստորին գումար մեծ չէ")
        self.blink(lamps([(float(b.x(p)), float(b.x(q)), Y0, float(b.y(p * p))) for p, q in zip(three[1:], three[2:])], BLUE, 0.45, 0.8, BLUE, z=1.5),
                   self.ripple((SCALE_X, float(b.y(s1))), BLUE, 0.6), t=1.3)
        self.until_phrase("ոչ մի վերինից")
        self.blink(lamps(list(zip(b.x(both[:-1]), b.x(both[1:]), b.y(merged.lo0), b.y(merged.hi0))), ORANGE, 0.40, z=1.5),
                   self.ripple((SCALE_X, float(b.y(S2))), ORANGE, 0.6), t=1.2)
        self.until_phrase("նույնիսկ տարբեր")                          # the two divisions, part by part
        for p, y, color, name in ((three, Y0 - 0.78, BLUE, rulers[0]), (four, Y0 - 1.12, ORANGE, rulers[1])):
            self.light(lamps([(float(b.x(u)) + 0.05, float(b.x(w)) - 0.05, y - 0.08, y + 0.08) for u, w in zip(p, p[1:])], color, 0.95, z=2.5),
                       *self.pulse(name, s=1.3), t=1.3)
        self.until_phrase("Միավորենք")
        self.scale.k.g1.set_value(s1), self.scale.k.g2.set_value(S2)
        self.go({r3.k.fall: 1.0, r4.k.fall: 1.0, rulers.op: win(0.0, 0.0, 0.4)}, t=1.2)
        self.go(off(low3, up4), on(merged), t=0.4)
        self.until_phrase("Ստորինը չի փոքրանա")
        self.go({merged.k.ml: 1.0}, self.sc(ga=win(1.0, 0.0, 0.4), s=s), on(first), t=1.0)
        self.until_phrase("վերինը չի մեծանա")
        self.go({merged.k.mu: 1.0}, self.sc(S=S), on(last), t=1.0)
        self.until_phrase("նույն տրոհման դեպքում")
        self.go(on(middle, n1, n2), t=0.6)
        self.until_phrase("ստորինը վերինից մեծ չէ")
        self.go(*self.pulse(middle, s=1.3), self.ripple((SCALE_X, float(b.y(s))), BLUE, 0.6), self.ripple((SCALE_X, float(b.y(S))), ORANGE, 0.6), t=1.1)
        self.finish_beat()

    # ================================================================ stop 2: the red area for eight parts

    def b_gap_ask(self):
        b = self.board
        self.four = st = Steps(b, equal(4), low=1.0, up=1.0)
        s4, S4 = SQUARE.sums(equal(4))
        self.cuts4, new_cuts = cuts(b, equal(4)[1:-1]), cuts(b, equal(8)[1::2], color=INK, size=0.09)
        eq = self.panel((parts((r"\frac{30}{64}", ORANGE), ("-", INK), (r"\frac{14}{64}", BLUE), ("=", INK), (r"\frac{16}{64}", RED), ("=", INK), (r"\frac14", RED), size=36), 3.10))[0]
        facts = []
        for i, (t, sign) in enumerate(((W["width"], r"\downarrow"), (W["height"], r"\downarrow"), (W["count"], r"\times 2"))):
            y = 2.15 - 0.55 * i
            facts.append(self.new(at_left(label(t, 24), PANEL, y), at_left(tex(sign, 34), PANEL + 2.62, y)))
        question = self.panel((label(W["q2"], 24), 0.30))[0]
        options = []
        for i, t in enumerate((r"\frac14", r"\frac18", r"\frac1{16}")):
            x = PANEL + 1.45 * i
            options.append(self.new(at_left(label(W["abc"][i], 26), x, -0.62), at_left(tex(t, 40), x + 0.52, -0.62)))
        self.option_x = [PANEL + 1.45 * i + 1.02 for i in range(3)]
        q = np.array([0.75, 0.875, 1.0])

        def three(s, v):
            x, y = b.x(q), b.y(q * q)
            s["g"].put(join(*[dashes((float(p), float(h)), (-0.56, float(h)), 0.12) for p, h in zip(x, y)]), stroke=(INK, 2.0, 0.75 * v.a))
            s["d"].put(discs(x, y, 0.085), fill=(INK, v.a))
        self.three = Drawn(three, [("shapes", "g"), ("shapes", "d")], z=3.8)
        self.three_names = self.new(*[at_mid(tex(t, 30), -0.28, float(b.y(p * p))) for p, t in zip(q, (r"\frac{36}{64}", r"\frac{49}{64}", r"\frac{64}{64}"))])
        self.beat("gap_ask")
        self.scale.digits = 2
        self.go(self.leave(self.scale, b, self.name), on(st, self.cuts4), self.sc(s=s4, S=S4, ga=0.0), t=0.8)
        self.go({st.k.red: 1.0}, self.sc(red=1.0), t=0.8)                    # "the difference of the two sums", the first words
        self.until_phrase("ճիշտ մեկ քառորդ")
        self.go(on(eq), t=0.6)
        self.until_phrase("Յուրաքանչյուր մասը կիսենք")
        self.go(on(new_cuts), t=0.6)
        self.until_phrase("ավելի նեղ և ցածր")
        self.go(on(facts[0]), t=0.4)
        self.go(on(facts[1]), t=0.4)
        self.until_phrase("կրկնակի շատ")
        self.go(on(facts[2]), t=0.4)
        self.until_phrase("Կարմիր մակերեսը կմնա")
        self.go(on(question, options[0]), t=0.5)
        self.until_phrase("կդառնա մեկ ութերո՞րդ")
        self.go(on(options[1]), t=0.4)
        self.until_phrase("թե՞ մեկ տասնվեցերորդ")
        self.go(on(options[2]), t=0.4)
        self.until_phrase("Համեմատեք երկու նոր")
        self.go(on(self.three, self.three_names), t=0.7)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause"], THINK["gap_ask"])
        self.stop2 = dict(eq=eq, facts=facts, question=question, options=options, new_cuts=new_cuts)

    # ================================================================ the high point

    def b_slide(self):
        b, T = self.board, self.stop2
        lo4, hi4 = SQUARE.bounds(equal(4))
        self.eight = st = Steps(b, equal(8), lo0=np.repeat(lo4, 2), hi0=np.repeat(hi4, 2), low=1.0, up=1.0, red=1.0, ml=0.0, mu=0.0)
        s8, S8 = SQUARE.sums(equal(8))
        yes = self.new(check((self.option_x[1] + 0.08, -0.62)))
        y = [float(b.y(p * p)) for p in (0.75, 0.875, 1.0)]
        new = self.new(*[at_mid(tex(t, 30, RED), -0.24, (y[i] + y[i + 1]) / 2) for i, t in enumerate((r"\frac{13}{64}", r"\frac{15}{64}"))],
                       still(join(two_way((-0.58, y[0] + 0.03), (-0.58, y[1] - 0.03)), two_way((-0.58, y[1] + 0.03), (-0.58, y[2] - 0.03))), stroke=(RED, 2.8)))
        add = self.panel((tex(r"\frac{13}{64}+\frac{15}{64}=\frac{28}{64}", 36, RED), 2.05))[0]
        eq = self.panel((parts((r"\frac{204}{512}", ORANGE), ("-", INK), (r"\frac{140}{512}", BLUE), ("=", INK), (r"\frac{64}{512}", RED), ("=", INK), (r"\frac18", RED), size=34), 3.10))[0]
        levels = self.levels(st)
        self.beat("slide")
        self.scale.digits = 3
        self.swap(self.four, st)
        self.go(off(*self.paused, *T["facts"]), on(yes), t=0.5)
        self.go(off(self.three_names, T["eq"]), {st.k.ml: 1.0, st.k.mu: 1.0, eq.op: win(1.0, 0.5, 1.0), new.op: win(1.0, 0.5, 1.0)}, self.sc(s=s8, S=S8), t=1.1)
        self.go(on(add), t=0.5)
        self.until_phrase("Ֆունկցիան աճում է")
        self.go(off(new, add, self.three, T["question"], *T["options"], yes, self.cuts4, T["new_cuts"]), {st.k.fill: 0.0, b.k.areaa: 0.0, b.k.grapha: 0.45}, t=0.8)
        self.climb(b, 1.4)
        self.until_phrase("ամեն կարմիր ուղղանկյուն")
        self.one_on_another(st, levels, self.time_to("Սահեցնենք դրանք ձախ", 3.0, 6.5) - 0.4)
        self.until_phrase("Սահեցնենք դրանք ձախ")
        self.blink(lamps([st.column()], fill=0.20), {st.k.rim: win(1.0, 0.0, 0.5), levels.op: win(0.0, 0.0, 0.5)}, t=1.4)      # the place for them
        self.until_phrase("Առաջինն արդեն")
        x0, x1, y0, y1 = (v[0] for v in st.boxes_now())
        self.blink(lamps([(x0, x1, y0, y1)], RED, 0.45, 1.0, z=2.9), self.ripple(((x0 + x1) / 2, (y0 + y1) / 2), INK, 0.8), t=1.2)
        self.until_phrase("Երկրորդը կանգնում է")
        self.slide(st, [1.6])
        self.until_phrase("երրորդը՝ երկրորդի վրա")
        self.slide(st, [1.6], first=1)
        self.until_phrase("և այդպես մինչև վերջինը")
        self.slide(st, [0.85] * 5, first=2)
        self.finish_beat(HOLD["slide"])
        self.slide_eq = eq

    def b_column(self):
        b, st = self.board, self.eight
        x0, x1, y0, y1 = st.column()
        wide = self.new(still(two_way((x0, Y0 - 0.20), (x1, Y0 - 0.20)), stroke=(INK, 2.8)), at_mid(tex(r"\frac18", 32), (x0 + x1) / 2 + 0.05, Y0 - 0.66))
        tall = self.new(still(two_way((X0 - 0.56, y0), (X0 - 0.56, y1)), stroke=(INK, 2.8)), at_mid(tex("1", 32), X0 - 0.80, (y0 + y1) / 2))
        growth = self.panel((tex("f(1)-f(0)=1", 34), 2.95))[0]
        high, base = 1.9, 0.35

        def pair(s, v):
            for name, x, w in (("a", PANEL + 0.35, 0.25), ("b", PANEL + 2.75, mix(0.25, 0.125, v.half))):
                s[name].put(boxes(x, x + w * high, base, base + high), fill=(RED, 0.52 * v.a), stroke=(RED, 2.6, v.a))
        two = Drawn(pair, [("shapes", "a"), ("shapes", "b")], z=3.0, half=0.0)
        n4 = self.new(at_mid(tex(r"\frac14\cdot 1=\frac14", 32), PANEL + 0.75, -0.12))
        n8 = self.new(at_mid(tex(r"\frac18\cdot 1=\frac18", 32), PANEL + 3.05, -0.12))
        wrong = self.new(at_left(tex(r"4\cdot\frac1{64}=\frac1{16}", 34), PANEL, -1.25), cross((PANEL + 2.45, -1.25), 0.14))
        right = self.new(at_left(tex(r"8\cdot\frac1{64}=\frac18", 34), PANEL, -2.15), check((PANEL + 2.45, -2.15)))
        ten = Steps(b, equal(10), low=1.0, up=1.0, red=1.0, fill=0.0)
        s10, S10 = SQUARE.sums(equal(10))
        law = at_left(tex(r"S-s=\frac1n", 46, RED), PANEL + 0.25, 2.55)
        self.law = self.new(law, around(law, 0.2, color=INK, width=2.4))
        self.n10 = self.panel((tex(r"n=10:\quad S-s=\frac1{10}", 34), 1.30))[0]
        self.beat("column")
        self.go({st.k.seam: 0.0}, off(self.slide_eq), t=0.9)
        self.until_phrase("Դրա լայնությունը")
        self.go(on(wide), t=0.5)
        self.go(*self.pulse(wide, s=1.15), t=0.8)
        self.until_phrase("իսկ բարձրությունը")
        self.go(on(tall, growth), t=0.6)
        self.until_phrase("ամբողջ աճը")
        self.climb(b, 1.6)
        self.until_phrase("Մասերը կիսելիս")
        self.go(on(two, n4), t=0.6)
        self.go({two.k.half: 1.0, n8.op: win(1.0, 0.6, 1.0)}, t=1.3)
        self.until_phrase("Մեկ տասնվեցերորդ կլիներ")
        self.go(on(wrong), t=0.5)
        self.go(on(right), t=0.5)
        self.until_phrase("Էն հավասար մասի դեպքում")
        self.go(off(st, wide, tall, growth, two, n4, n8, wrong, right), on(ten), self.sc(s=s10, S=S10), t=0.8)
        self.slide_all(ten, 1.3)
        self.go({ten.k.seam: 0.0}, on(self.law, self.n10), t=0.7)
        self.finish_beat()
        self.ten = ten

    # ================================================================ stop 3: how many parts for 0,01

    def b_parts_ask(self):
        n, less = self.panel((tex(r"n=\ ?", 42), 1.20), (tex(r"S-s<\frac1{100}", 42), 0.10))
        self.beat("parts_ask")
        self.go(off(self.n10), on(self.ten, self.board, self.scale, self.name, a=0.22), t=0.7)
        self.until_phrase("քանի՞ հավասար մաս")
        self.go(on(n), t=0.5)
        self.until_phrase("մեկ հարյուրերորդից փոքր")
        self.go(on(less), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_c"], THINK["parts_ask"])
        self.stop3 = (n, less)

    def b_parts_answer(self):
        b, (n, less) = self.board, self.stop3
        fine = Fine(b, 100)
        s, S = fine.sums()
        answer = self.new(at_left(tex("n=101", 42), PANEL, 1.20))
        a100 = self.panel((tex("n=100", 34), 1.55), (tex(r"s=0{,}32835", 34, BLUE), 1.04), (tex(r"S=0{,}33835", 34, ORANGE), 0.56), (tex(r"S-s=\frac1{100}", 34, RED), -0.12))
        a101 = self.panel((tex(r"n=101:\quad S-s=\frac1{101}<\frac1{100}", 34), -1.52))[0]
        glass = magnifier(b, 101)
        yours = self.new(at_left(label(W["yours"], 24), PANEL, -2.55), at_left(tex(r"\lambda=\frac1{101}", 34), PANEL + 2.55, -2.55, 1.8))
        self.beat("parts_answer")
        self.go(off(*self.paused, n), {answer.op: win(1.0, 0.3, 1.0)}, t=0.5)
        self.until_phrase("Հարյուր մասի դեպքում")
        self.go(off(less, answer, self.ten), on(b, self.scale, self.name, fine, *a100), {b.k.grapha: 0.0}, self.sc(s=s, S=S), t=0.9)
        self.until_phrase("պետք է ավելի փոքր")
        self.go({fine.k.n: 101.0}, on(a101), t=0.7)
        self.until_phrase("Պահենք ձեր տրոհումն")
        self.go({glass.op: win(1.0, 0.0, 0.1), glass.k.g: 1.0}, t=1.0)
        self.go({glass.k.lam: 1.0}, on(yours), t=0.6)
        self.finish_beat()

    # ================================================================ the criterion

    def b_criterion(self):
        c = self.scale.k
        a, z = -6.35, -0.70
        yours = self.new(at_left(label(W["yours"], 22, MUTED), PANEL, 3.50), at_left(tex(r"\lambda=\frac1{101},\quad S-s=\frac1{101}<\frac1{100}", 30), PANEL, 2.85))
        t1, t2 = W["bounded_on"]
        head = self.new(at_left(row(row(tex("f", 34), label(t1, 26), buff=0.03), tex("[a,\\,b]", 32), label(t2, 26), buff=0.14), a, 3.35, 6.0))
        every = self.new(at_left(label(W["every"], 26), a, 2.60, 6.0))
        division = uneven_division(1.00, a + 0.1, z, (0.28, 0.62), (0.84, 0.43, 0.15, 0.74, 0.53))
        formula, words = at_left(tex(r"S-s\to 0,\qquad \lambda\to 0", 44), a + 0.55, -1.95), at_left(lines(W["iff"], 26), a + 0.25, -0.95, 6.0)
        iff = self.new(words, around(VGroup(words, formula), 0.24, color=INK, width=2.4), at_left(label(W["t22"], 22, MUTED), a, -2.85))
        rule = self.new(formula)
        chain = self.new(at_left(parts(("s", BLUE), (r"\le L\le U\le", INK), ("S", ORANGE), size=44), PANEL, 1.55),
                         at_left(tex(r"L=\sup s,\quad U=\inf S", 30, MUTED), PANEL, 0.92))
        riemann = self.new(at_left(row(tex(r"\sigma", 36), label(W["riemann"], 24), buff=0.18), PANEL, 0.05))
        other = self.new(at_left(lines(W["otherwise"], 25), PANEL, -1.45))
        self.beat("criterion")
        self.go(self.leave(self.scale, share=0.5), self.late(yours), self.quiet(), t=0.7)
        self.until_phrase("սահմանափակ ֆունկցիա")
        self.go(on(head), t=0.5)
        self.until_phrase("Ինչպես էլ տրոհենք")
        self.go(on(division, every), t=0.6)
        self.until_phrase("ամենաերկար մասի")
        self.go({division.k.lit: 1.0}, t=0.5)
        self.go({division.k.m: 5.0}, t=self.time_to("գումարների տարբերությունն էլ", 2.5, 4.5), rate=linear)
        self.until_phrase("գումարների տարբերությունն էլ")
        self.go(on(rule), t=0.7)
        self.until_phrase("բոլոր ստորին և վերին գումարների միջև")
        self.go(self.sc(many=1.0), on(chain), t=0.9)
        self.until_phrase("ճիշտ մեկ թիվ")
        self.go(self.sc(onea=1.0), t=0.7)
        self.until_phrase("որոշյալ ինտեգրալը")
        self.go(on(iff), t=0.7)
        self.until_phrase("Ռիմանի գումարները")
        c.sig.set_value(0.42)
        self.go(self.sc(siga=win(1.0, 0.0, 0.5)), on(riemann), t=0.6)
        self.go(self.sc(sig=THIRD), t=1.8, rate=ease_in_out_sine)
        self.until_phrase("Հակառակ դեպքում")
        self.go(on(other), t=0.6)
        self.finish_beat()

    # ================================================================ stop 4: Dirichlet's function

    def b_dirichlet_ask(self):
        old = self.leave(self.scale, share=0.5)
        b = self.board = Board(SQUARE, curve=False)
        self.lv = lv = dirichlet_levels(b)
        head = self.new(at_left(label(W["dirichlet"], 28), PANEL, 3.35))
        one = self.new(at_left(tex(r"\chi(x)=1", 34), PANEL, 2.65), at_left(label(W["rational"], 24), PANEL + 1.85, 2.65))
        zero = self.new(at_left(tex(r"\chi(x)=0", 34), PANEL, 2.05), at_left(label(W["irrational"], 24), PANEL + 1.85, 2.05))
        names = [self.new(at_left(label(W[k], 22, MUTED), X0 + 0.12, float(b.y(v)) + 0.27)) for k, v in (("rational", 1), ("irrational", 0))]
        dense = self.new(at_left(lines(W["dense"], 24, INK, 0.10), PANEL, 0.98))
        comb = self.new(still(boxes(X0, X0 + SIDE, Y0 - 0.16, Y0 - 0.03), fill=(MUTED, 0.55)), at_mid(tex("n=1000", 34), X0 + 1.25, Y0 - 0.58))
        sums = self.new(at_left(tex(r"s=\ ?", 40, BLUE), PANEL, -0.18), at_left(tex(r"S=\ ?", 40, ORANGE), PANEL + 2.0, -0.18))
        more = self.new(at_left(lines(W["more"], 24, INK, 0.10), PANEL, -1.08))
        self.beat("dirichlet_ask")
        self.go(old, on(self.scale), self.late(b, head), self.quiet(), t=0.8)
        self.ready(lv)
        self.until_phrase("ռացիոնալ կետերում մեկ է")
        self.go({lv.k.top: 1.0}, on(one, names[0]), t=0.6)
        self.until_phrase("իռացիոնալ կետերում")
        self.go({lv.k.low: 1.0}, on(zero, names[1]), t=0.6)
        self.until_phrase("Ցանկացած մասում կան")
        self.go(on(dense), t=0.5)
        self.light(lamps([self.strips(b, (q, q + 0.1))[0] for q in (0.32, 0.57, 0.82)]), t=self.time_to("և՛ ռացիոնալ", 0.8, 1.4))      # any part
        self.until_phrase("և՛ ռացիոնալ")
        self.go(*[self.ripple((float(b.x(q)), float(b.y(1))), INK, 0.4) for q in (0.35, 0.60, 0.85)], t=0.8)
        self.until_phrase("և՛ իռացիոնալ")
        self.go(*[self.ripple((float(b.x(q)), float(b.y(0))), INK, 0.4) for q in (0.40, 0.65, 0.90)], t=0.8)
        self.until_phrase("Զրոյից մեկ հատվածը")
        line = ground(b)
        self.ready(line)
        self.go({line.k.u: 1.0}, t=1.2, rate=ease_in_out_sine)
        self.until_phrase("հազար հավասար մասի")
        self.go(on(comb), off(line), t=0.6)
        self.until_phrase("Ինչի՞ են հավասար")
        self.go(on(sums), t=0.5)
        self.until_phrase("եթե ավելի մանրացնե՞նք")
        self.go(on(more), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause"], THINK["dirichlet_ask"])
        self.stop4 = dict(dense=dense, sums=sums, more=more, names=names, comb=comb)

    def b_dirichlet_answer(self):
        b, T, c = self.board, self.stop4, self.scale.k
        zero = self.new(at_left(tex("s=0", 40, BLUE), PANEL, -0.18))
        one = self.new(at_left(tex("S=1", 40, ORANGE), PANEL + 2.0, -0.18))
        lens = dirichlet_lens(b)
        full = self.new(still(boxes(X0, X0 + SIDE, Y0, Y0 + SIDE), fill=(RED, 0.52), stroke=(RED, 3.0)), z=1.0)
        n1, n2 = self.panel((tex(r"1000\cdot\frac1{1000}\cdot 1=1", 34, RED), 1.42), (tex(r"2000\cdot\frac1{2000}\cdot 1=1", 34, RED), 0.55))
        gap = self.panel((tex("S-s=1", 40, RED), -0.95))[0]
        yes = self.new(check((PANEL + 0.18, -1.75), 38), at_left(label(W["bounded"], 26), PANEL + 0.55, -1.75))
        no = self.new(cross((PANEL + 0.18, -2.45), 0.13), at_left(label(W["not_integrable"], 26), PANEL + 0.55, -2.45))
        self.scale.digits = 2
        c.s.set_value(0.0), c.S.set_value(1.0)
        self.beat("dirichlet_answer")
        self.go(off(*self.paused, T["sums"], T["more"], T["dense"]), {zero.op: win(1.0, 0.3, 1.0)}, self.sc(sa=1.0), t=0.6)
        self.until_phrase("վերինը՝ մեկ")
        self.go(on(one), self.sc(Sa=1.0, red=win(1.0, 0.4, 1.0)), t=0.7)
        self.until_phrase("որքան էլ մանրացնենք")
        self.go({lens.op: win(1.0, 0.0, 0.1), lens.k.g: 1.0}, t=0.9)
        self.go({lens.k.pts: 1.0}, on(gap), t=0.4)
        self.until_phrase("Մասերը կիսելիս")
        self.go({lens.k.cut: 1.0}, t=1.7)
        self.until_phrase("բայց չեն ցածրանում")
        self.go(self.ripple((float(b.x(0.6205)) - 0.55, float(b.y(1))), INK, 0.5), self.ripple((float(b.x(0.6205)) + 0.55, float(b.y(1))), INK, 0.5), t=0.8)
        self.until_phrase("լցնում են ամբողջ քառակուսին")
        self.go({lens.k.g: 0.0, lens.op: win(0.0, 0.85, 1.0)}, {full.op: win(1.0, 0.3, 1.0)}, on(n1), off(T["names"][1]), t=0.9)
        self.go(on(n2), t=0.5)
        self.until_phrase("Ֆունկցիան սահմանափակ է")
        self.go(on(yes), t=0.5)
        self.until_phrase("գոյություն չունի")
        self.go(on(no), t=0.5)
        self.finish_beat()

    # ================================================================ stop 5: a claim and one spike

    def b_slip_ask(self):
        old = self.leave(self.scale, share=0.5)
        b = self.board = Board(SQUARE, curve=False)
        self.sp, levels = spike_graph(b), dirichlet_levels(b)
        sp = self.sp
        levels.k.top.set_value(1.0), levels.k.low.set_value(1.0)
        half = self.fractions_below(b, ((0.5, r"\frac12"),))
        name = self.new(at_mid(tex(r"f\!\left(\tfrac12\right)=1", 34), float(b.x(0.5)) + 1.15, float(b.y(1))))
        head = self.new(at_left(label(W["claim_q"], 28), PANEL, 3.42))
        first, so, rest = (label(t, 23) for t in W["claim"])
        at_left(first, -6.45, 3.62, 8.3)
        at_left(row(so, rest, buff=0.14), -6.45, 3.20, 8.3)
        self.claim1, self.so, self.claim2 = self.new(first, around(VGroup(first, so, rest), 0.14, color=MUTED)), self.new(so), self.new(rest)
        self.so_word = so
        q1 = self.new(at_left(lines(W["s1"], 25, INK, 0.12), PANEL, 2.25))
        closed = self.new(at_left(row(label(W["closed"], 22, MUTED), tex(r"[x_i,\,x_{i+1}]", 30, MUTED), buff=0.16), PANEL, 1.42))
        q2 = self.new(at_left(label(W["s2"], 25), PANEL, 0.10))
        self.beat("slip_ask")
        self.go(old, on(self.scale), self.late(b, head, levels, self.claim1), self.quiet(), t=0.8)
        self.until_phrase("ուրեմն խզում")
        self.go(on(self.so), t=0.4)
        self.go(*self.pulse(self.so, s=1.18), on(self.claim2), t=0.8)
        self.until_phrase("Ահա ֆունկցիա")
        self.go({levels.op: win(0.0, 0.0, 0.5)}, self.late(sp, half, name), t=0.9)
        self.until_phrase("Ամենաշատը քանի՞ մասի")
        self.go(on(q1), t=0.5)
        self.go(on(closed), t=0.5)
        self.until_phrase("հերքո՞ւմ է սա")
        self.go(on(q2), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause"], THINK["slip_ask"])
        self.stop5 = dict(half=half, name=name)

    def b_spike(self):
        b, c = self.board, self.scale.k
        ticks = {n: cuts(b, equal(n)[1:-1]) for n in (4, 5, 20)}
        col = {n: spike_columns(b, n) for n in (4, 5, 20, 100)}
        assert [col[n].count for n in (5, 4, 20, 100)] == [1, 2, 2, 2]
        two = tex("2", 40)
        at_mid(two, 6.60, 1.42)
        two = self.new(two, around(two, 0.13, color=INK, width=2.4))
        yes = self.new(check((PANEL + 0.45, -0.45), 44))
        rows = {n: self.new(at_left(tex(t, 36), PANEL, -1.45)) for n, t in ((4, r"n=4:\quad S=\frac24"), (20, r"n=20:\quad S=\frac2{20}"), (100, r"n=100:\quad S=\frac2{100}"))}
        bound = self.panel((tex(r"S-s\le 2\lambda", 36), -2.35))[0]
        limit = self.panel((tex(r"\lambda\to 0:\quad S-s\le 2\lambda\to 0", 36), -1.80))[0]
        yet = self.new(at_mid(label(W["yet"], 26), X0 + SIDE / 2, -3.62))
        w = self.so_word
        strike = self.new(still(strokes([[w.get_left()[0] - 0.08, w.get_center()[1]]], [[w.get_right()[0] + 0.08, w.get_center()[1]]]), stroke=(INK, 5)), z=7)
        self.allow_overlap(strike)                                   # the word is crossed out on purpose
        self.scale.digits = 2
        c.s.set_value(0.0), c.S.set_value(0.0)
        self.beat("spike")
        self.go(off(*self.paused), on(two, ticks[5], col[5]), {col[5].k.lit: 1.0}, t=0.7)
        self.light(lamps(self.strips(b, (0.4, 0.6))), t=self.time_to("դրանց ընդհանուր ծայրն է", 0.7, 1.2))
        self.until_phrase("դրանց ընդհանուր ծայրն է")
        self.go(off(ticks[5], col[5]), on(ticks[4], col[4]), {col[4].k.lit: 1.0}, t=0.6)
        self.light(lamps(self.strips(b, (0.25, 0.5, 0.75))), self.ripple((float(b.x(0.5)), Y0), INK, 0.8), t=1.3)
        self.until_phrase("այո, հերքում է")
        self.go(on(yes), t=0.4)
        claim = self.claim1[1]                                       # the frame of the claim
        self.blink(lamps([(claim.get_left()[0], claim.get_right()[0], claim.get_bottom()[1], claim.get_top()[1])], fill=0.16), *self.pulse(yes, s=1.3), t=0.9)
        self.until_phrase("Ստորին գումարը զրո է")
        line = ground(b, BLUE)                                       # the lower columns have the height zero
        self.ready(line)
        self.go({self.scale.k.sa: win(1.0, 0.0, 0.5), line.k.u: 1.0}, t=1.1, rate=ease_in_out_sine)
        self.until_phrase("միայն այդ մասերի սյուները")
        self.go(off(line), {col[4].k.g: 1.0, col[4].k.lit: 0.0}, on(rows[4], bound), off(self.stop5["name"]), self.sc(Sa=win(1.0, 0.0, 0.2), S=0.5, red=win(1.0, 0.2, 0.5)), t=1.1)
        for n in (20, 100):
            col[n].k.g.set_value(1.0)
        self.until_phrase("դրանք նեղանում են")
        self.go(off(col[4], ticks[4]), {rows[4].op: win(0.0, 0.0, 0.4), rows[20].op: win(1.0, 0.5, 1.0)}, on(col[20], ticks[20]), self.sc(S=0.1), t=0.8)
        self.go(off(col[20], ticks[20]), {rows[20].op: win(0.0, 0.0, 0.4), rows[100].op: win(1.0, 0.5, 1.0)}, on(col[100]), self.sc(S=0.02), t=0.8)
        self.until_phrase("տարբերությունը ձգտում է զրոյի")
        self.go({rows[100].op: win(0.0, 0.0, 0.35), bound.op: win(0.0, 0.0, 0.35), limit.op: win(1.0, 0.35, 0.7)}, off(col[100]), self.sc(S=0.0, val=win(0.0, 0.0, 0.3)), t=1.3)
        self.until_phrase("Խզում կա")
        self.go(on(yet), t=0.5)
        self.until_phrase("Մեկ օրինակից")
        self.go(on(strike), on(self.claim1, self.claim2, a=0.45), t=0.6)
        self.finish_beat()

    # ================================================================ infinitely many jumps, the same slide

    def b_jumps(self):
        old, c = self.leave(self.scale, share=0.5), self.scale.k
        b = self.board = Board(STAIRS, curve=False)
        pic, whole_pic = stairs_picture(b), stairs_picture(b)
        for name, v in dict(g=12.0, tail=1.0, origin=1.0).items():
            getattr(whole_pic.k, name).set_value(v)
        f1, f0, whole = self.panel((tex(r"f(x)=\frac1{[1/x]},\quad 0<x\le 1", 34), 3.20), (tex("f(0)=0", 34), 2.40),
                                   (row(tex(r"[\ \ ]", 32, MUTED), label(W["integer_part"], 22, MUTED), buff=0.05), 1.85))
        marks = self.fractions_below(b, ((0.5, r"\frac12"),)), self.fractions_below(b, ((THIRD, r"\frac13"),))
        half = self.new(at_mid(tex(r"\frac12", 28, MUTED), X0 - 0.30, float(b.y(0.5))))
        st = Steps(b, UNEVEN, red=1.0)
        ticks, levels = cuts(b, UNEVEN[1:-1]), self.levels(st)
        s, S = STAIRS.sums(UNEVEN)
        xa, xb = float(b.x(0.45)), float(b.x(0.75))
        lam = self.new(still(two_way((xa, Y0 - 0.20), (xb, Y0 - 0.20)), stroke=(INK, 2.8)), at_mid(tex(r"\lambda", 34), (xa + xb) / 2, Y0 - 0.54))
        top = float(b.y(1))

        sign = tex(r"\lambda", 34)

        def width(s_, v):
            x0, x1 = float(b.x(0)), float(b.x(v.w))
            s_["a"].put(two_way((x0, top + 0.24), (x1, top + 0.24)), stroke=(INK, 2.8, v.a))
            sign.move_to([(x0 + x1) / 2, top + 0.56, 0]).set_opacity(v.a)
        lam2 = Drawn(width, [("shapes", "a")], z=6, extra=(sign,), w=st.wide)
        bound, numbers = self.panel((parts(("S-s", RED), (r"\le\lambda\,\bigl(f(b)-f(a)\bigr)", INK), size=34), 0.75), (tex(r"0{,}21<0{,}3", 34), 0.05))
        finer = [Steps(b, halves(UNEVEN), red=1.0, rim=1.0, fat=2.0), Steps(b, halves(halves(UNEVEN)), red=1.0, rim=1.0, fat=2.0)]
        for more in finer:
            for i in more.order():
                more.u[i].set_value(1.0)
            more.k.ghost.set_value(0.0)
        self.scale.digits = 2
        self.beat("jumps")
        self.go(old, on(self.scale), self.late(b, pic, f1), {whole_pic.op: win(0.28, 0.45, 1.0)}, self.quiet(), t=0.8)
        c.val.set_value(1.0)
        self.light(lamps([(float(b.x(1 / k)) - 0.03, float(b.x(1 / k)) + 0.03, float(b.y(1 / k)), float(b.y(1 / (k - 1)))) for k in range(2, 9)], fill=0.9, z=3.1),
                   t=self.time_to("մեկ երկրորդից հետո", 1.5, 2.4))                       # the jumps, from the right
        self.until_phrase("մեկ երկրորդից հետո")
        self.go({pic.k.g: 1.0}, on(marks[0]), t=0.8)
        self.until_phrase("մեկ երրորդից հետո")
        self.go({pic.k.g: 2.0}, on(marks[1], half), t=0.8)
        self.until_phrase("և այդպես շարունակ")
        self.go({pic.k.g: (12.0, 0.0, 0.85, linear), pic.k.tail: win(1.0, 0.8, 1.0)}, on(whole), t=1.3)
        self.until_phrase("զրոյում զրո է")
        self.go({pic.k.origin: 1.0}, on(f0), off(whole_pic), self.ripple((X0, Y0)), t=0.7)
        self.until_phrase("Մասերը հավասար չեն")
        c.s.set_value(s), c.S.set_value(S)
        self.go(off(*marks, half), on(ticks, st, lam), self.sc(sa=1.0, Sa=1.0, red=1.0), t=0.6)
        self.light(lamps(self.strips(b, UNEVEN)), t=self.time_to("ամեն ուղղանկյուն", 1.0, 1.6))
        self.until_phrase("ամեն ուղղանկյուն")
        self.one_on_another(st, levels, self.time_to("Սահեցնենք ձախ", 2.0, 5.5) - 0.3)
        self.until_phrase("Սահեցնենք ձախ")
        self.go({st.k.rim: 1.0}, off(levels), on(pic, a=0.25), t=0.4)
        self.slide(st, [1.15] * 4)
        self.until_phrase("սյան մեջ")
        self.go(on(lam2, bound, numbers), t=0.6)
        self.until_phrase("Մանրացնելիս այն")
        self.go(off(ticks, lam, numbers), {st.k.ghost: 0.0}, t=0.3)
        for old_, new_ in ((st, finer[0]), (finer[0], finer[1])):
            s, S = STAIRS.sums(new_.p)
            self.swap(old_, new_)
            self.go({new_.k.fat: 1.0, lam2.k.w: new_.wide}, self.sc(s=s, S=S), t=0.8)
        self.finish_beat()

    # ================================================================ the area is 1/3

    def b_third(self):
        c = self.scale.k
        theorem = self.new(at_mid(label(W["t34"], 24), -1.75, -3.62))
        b = Board(SQUARE, area=1.0)
        name = self.new(at_mid(tex("f(x)=x^2", 38), *NAME))
        fine = Fine(b, 8)
        sum_, to, gap = self.panel((parts(("s_n", BLUE), (r"=\frac{0^2+1^2+\dots+(n-1)^2}{n^3}", INK), size=34), 2.60), (parts(("s_n", BLUE), (r"\to\frac13", INK), size=38), 1.55),
                                   (parts(("S_n-s_n", RED), (r"=\frac1n\to 0", INK), size=38), 0.50))
        ask, found = (self.new(at_mid(tex(t, z), float(b.x(0.80)), float(b.y(0.22)))) for t, z in (("?", 80), (r"\frac13", 64)))
        third = self.new(at_mid(tex(r"\frac13", 32), SCALE_X - 0.50, float(b.y(THIRD))))
        self.beat("third")
        self.until_phrase("աճող ցանկացած ֆունկցիա")
        self.go(on(theorem), t=0.6)
        self.until_phrase("նաև իքս քառակուսին")
        self.go(self.leave(self.scale, theorem, share=0.5), on(self.scale), self.late(b, name, ask), self.quiet(), t=0.8)
        self.board = b
        self.until_phrase("Մասերը շատացնելիս")
        self.scale.digits = 3
        self.scale.source = fine.sums
        self.go(on(fine), {ask.op: 0.0}, self.sc(sa=1.0, Sa=1.0, red=1.0), t=0.6)
        self.go({fine.k.n: 24.0}, t=self.time_to("դրա երկու գումարն էլ", 0.6, 1.5), rate=linear)
        self.until_phrase("դրա երկու գումարն էլ")
        self.go({fine.k.n: 160.0, sum_.op: win(1.0, 0.0, 0.2), to.op: win(1.0, 0.25, 0.45), gap.op: win(1.0, 0.5, 0.7), third.op: win(1.0, 0.75, 0.95)}, t=2.8)
        self.scale.source = None
        self.until_phrase("մեր փնտրած մակերեսը")
        self.go(off(fine), {b.k.areaa: 2.4, found.op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.finish_beat()

    # ================================================================ stop 6: the final task

    def b_task_ask(self):
        old = self.leave(self.scale, share=0.5)
        b = self.board = Board(RECIP, ticks=((1.0, "1"), (2.0, "2")), up=((1.0, "1"),), graph=0.02)
        head = self.new(at_left(label(W["your_turn"], 30), PANEL, 3.35))
        f = self.panel((tex(r"f(x)=\frac1x,\quad x\in[1,\,2]", 36), 2.45))[0]
        ends = self.new(at_mid(tex("f(1)=1", 30), X0 + 0.80, Y0 + SIDE + 0.32), at_mid(tex(r"f(2)=\frac12", 30), X0 + SIDE - 0.50, float(b.y(0.5)) + 0.86))
        n, less = self.panel((tex(r"n=\ ?", 42), 1.40), (tex(r"S-s<\frac1{10}", 42), 0.45))
        note = self.panel((label(W["no_sums"], 22, MUTED), -0.45))[0]
        self.beat("task_ask")
        self.go(old, on(self.scale), self.late(b, head), self.quiet(), t=0.8)
        self.until_phrase("մեկ բաժանած իքս")
        self.go({b.k.graph: 1.0}, on(f), t=1.2)
        self.go({b.k.area: 1.0}, on(ends), t=0.9)
        self.until_phrase("քանի՞ հավասար մաս")
        self.go(on(n), t=0.5)
        self.until_phrase("մեկ տասներորդից փոքր")
        self.go(on(less, note), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause"], THINK["task_ask"])
        self.stop6 = dict(n=n, note=note, ends=ends)

    def b_task_answer(self):
        b, T, c = self.board, self.stop6, self.scale.k
        st = Steps(b, equal(6, 1.0, 2.0), side="right", low=1.0, up=1.0, red=1.0, fill=0.0)
        s, S = RECIP.sums(st.p)
        six = self.new(at_left(tex("n=6", 42), PANEL, 1.40))
        x0, x1, y0, y1 = st.column()
        wide = self.new(still(two_way((x0, Y0 - 0.20), (x1, Y0 - 0.20)), stroke=(INK, 2.8)), at_mid(tex(r"\frac1n", 32), (x0 + x1) / 2 - 0.05, Y0 - 0.66))
        tall = self.new(still(two_way((x1 + 0.26, y0), (x1 + 0.26, y1)), stroke=(INK, 2.8)), at_mid(tex(r"\frac12", 32), x1 + 0.52, (y0 + y1) / 2))
        height, law = self.panel((tex(r"h=1-\frac12=\frac12", 36), -0.58), (parts(("S-s", RED), (r"=\frac1n\cdot\frac12=\frac1{2n}", INK), size=36), -1.45))
        wrong = self.new(at_left(tex("h=1", 36), PANEL, -2.35), cross((PANEL + 1.15, -2.35), 0.13), at_left(tex(r"n=11:\ \frac1{11}<\frac1{10}", 32), PANEL + 1.65, -2.35, 2.7),
                         at_left(label(W["eleven"], 22, MUTED), PANEL, -3.02))
        five, six_ = self.panel((tex(r"n=5:\quad \frac1{2\cdot 5}=\frac1{10}", 34), -2.32), (tex(r"n=6:\quad \frac1{2\cdot 6}=\frac1{12}<\frac1{10}", 34), -3.18))
        self.scale.digits = 3
        c.s.set_value(0.0), c.S.set_value(1.0), c.val.set_value(1.0)
        self.beat("task_answer")
        self.go(off(*self.paused, T["n"], T["note"]), {six.op: win(1.0, 0.3, 1.0)}, t=0.4)
        self.until_phrase("Այս ֆունկցիան նվազում է")
        self.go(on(st), off(T["ends"]), {b.k.areaa: 0.5}, t=0.7)
        self.until_phrase("սահեցնում ենք աջ")
        self.slide_all(st, 1.2)
        self.until_phrase("Սյան լայնությունը")
        self.go(on(wide), t=0.5)
        self.until_phrase("բարձրությունը")
        self.go(on(tall, height), t=0.6)
        self.go(on(law), t=0.6)
        self.until_phrase("Տասնմեկ կստանաք")
        self.go(on(wrong), t=0.6)
        self.until_phrase("Հինգ մասի դեպքում")
        self.go({wrong.op: win(0.0, 0.0, 0.45), five.op: win(1.0, 0.45, 1.0)}, t=0.7)
        self.until_phrase("վեցի դեպքում")
        self.go(on(six_), t=0.6)
        self.until_phrase("Մակերեսը բռնված է")
        self.go({st.k.fill: 0.6, b.k.areaa: 2.0}, self.sc(sa=win(1.0, 0.0, 0.2), Sa=win(1.0, 0.0, 0.2), s=s, S=S, red=win(1.0, 0.5, 1.0)), t=1.3)
        self.finish_beat(HOLD["task_answer"])

    # ================================================================ takeaway and the open question

    def takeaway_rows(self):
        x, xt, w = -4.35, -3.25, 0.62                                # the small pictures, the words, half a picture
        ys = (2.15, 0.20, -1.35, -2.65)

        def closing(s, v):
            """The scale: the marks of s and S come together."""
            y, g = ys[0], mix(0.46, 0.07, v.u)
            s["line"].put(strokes([[x, y - w]], [[x, y + w]]), stroke=(MUTED, 2.6, v.a))
            s["gap"].put(strokes([[x, y - g]], [[x, y + g]]), stroke=(RED, 8, v.a))
            s["low"].put(strokes([[x - 0.2, y - g]], [[x + 0.2, y - g]]), stroke=(BLUE, 5, v.a))
            s["up"].put(strokes([[x - 0.2, y + g]], [[x + 0.2, y + g]]), stroke=(ORANGE, 5, v.a))

        level = np.array([0, 0.16, 0.36, 0.64, 1.0]) * 2 * w + ys[1] - w
        apart = np.array([0.0, 0.32, 0.64, 0.96])

        def sliding(s, v):
            """Four rectangles, one above the other, slide into one column."""
            left = x - w + apart * (1 - clip01(v.u * 4 - np.arange(-1, 3)))
            left = left + mix(0.0, w - 0.16, clip01(v.u * 4 - 3))
            s["r"].put(boxes(left, left + 0.32, level[:-1], level[1:]), fill=(RED, 0.52 * v.a), stroke=(RED, 2.2, v.a))
        self.icons = [Drawn(closing, [("shapes", k) for k in ("line", "gap", "low", "up")], z=6, u=0.0), Drawn(sliding, [("shapes", "r")], z=6, u=0.0)]
        g = 0.07
        icon1 = self.new(still(strokes([[x, ys[0] - w]], [[x, ys[0] + w]]), stroke=(MUTED, 2.6)), still(strokes([[x, ys[0] - g]], [[x, ys[0] + g]]), stroke=(RED, 8)),
                         still(strokes([[x - 0.2, ys[0] - g]], [[x + 0.2, ys[0] - g]]), stroke=(BLUE, 5)), still(strokes([[x - 0.2, ys[0] + g]], [[x + 0.2, ys[0] + g]]), stroke=(ORANGE, 5)))
        icon2 = self.new(still(boxes(x - 0.16, x + 0.16, level[:-1], level[1:]), fill=(RED, 0.52), stroke=(RED, 2.2)))

        def icon3(y):
            q = np.arange(-w + 0.04, w, 0.105)
            return [still(boxes(x - w, x + w, y - 0.42, y + 0.42), fill=(RED, 0.45)), still(join(discs(x + q, y + 0.42, 0.024), discs(x + q, y - 0.42, 0.024)), fill=(INK, 1))]

        def icon4(y):
            return [still(strokes([[x - w, y - 0.36], [x + 0.08, y - 0.36]], [[x - 0.08, y - 0.36], [x + w, y - 0.36]]), stroke=(INK, 4)),
                    still(discs(x, y - 0.36, 0.07), stroke=(INK, 2.6)), still(discs(x, y + 0.36, 0.085), fill=(INK, 1))]
        first = VGroup(lines(W["iff"], 28), parts(("S-s", INK), (r"\to 0", INK), (r",\quad ", INK), (r"\lambda\to 0", INK), size=40)).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        at_left(first, xt, ys[0], 8.0)
        second = VGroup(label(W["c2"], 28), parts(("S-s", RED), (r"\le\lambda\,|f(b)-f(a)|", INK), size=38)).arrange(DOWN, buff=0.20, aligned_edge=LEFT)
        at_left(second, xt, ys[1], 8.0)
        one = self.new(first, around(first, 0.22, color=INK, width=2.4))
        return [icon1, icon2, one, self.new(second), self.new(*icon3(ys[2]), at_left(label(W["c3"], 28), xt, ys[2], 8.0)),
                self.new(*icon4(ys[3]), at_left(label(W["c4"], 28), xt, ys[3], 8.0))]

    def b_takeaway(self):
        old = self.leave()
        self.card = rows = self.takeaway_rows()
        self.beat("takeaway")
        right = max(r.get_right()[0] for r in rows[2:]) + 0.25
        places = [(-5.25, right, y0, y1) for y0, y1 in ((1.06, 3.24), (-0.62, 0.98), (-1.95, -0.75), (-3.25, -2.05))]
        lamp, seal = lamps(places, fill=0.09), lamps([(rows[2].get_left()[0], rows[2].get_right()[0], rows[2].get_bottom()[1], rows[2].get_top()[1])], fill=0.14, edge=1.0)
        gap, to_zero, _, finer = (lamps([(m.get_left()[0] - 0.07, m.get_right()[0] + 0.07, rows[2][0][1].get_bottom()[1] - 0.09, rows[2][0][1].get_top()[1] + 0.09)],
                                        fill=0.30, z=0.07) for m in rows[2][0][1])
        self.go(old, t=0.7)
        self.ready(lamp)                                             # the light goes from line to line with the voice
        self.until_phrase("Եթե տրոհումը")
        self.go(on(rows[2], self.icons[0]), {lamp.k.r: 0.6}, t=0.7)
        self.until_phrase("մանրացնելիս")
        self.blink(finer, t=1.3)
        self.until_phrase("երկու գումարների")
        self.blink(gap, t=1.3)
        self.until_phrase("ձգտում է զրոյի")
        self.blink(to_zero, {self.icons[0].k.u: (1.0, 0.0, 1.0, ease_in_out_sine)}, t=1.4)
        self.swap(self.icons[0], rows[0])
        self.until_phrase("ինտեգրալը գոյություն ունի")
        self.blink(seal, t=1.4)
        self.until_phrase("Մոնոտոն ֆունկցիայի")
        self.go(on(rows[3], self.icons[1]), {lamp.k.r: 1.7}, t=0.7)
        self.go({self.icons[1].k.u: 1.0}, t=self.time_to("Սահմանափակ լինելը", 2.5, 5.0) - 0.8, rate=linear)
        self.swap(self.icons[1], rows[1])
        self.until_phrase("Սահմանափակ լինելը")
        self.go(on(rows[4]), {lamp.k.r: 2.7}, t=0.6)
        self.until_phrase("անընդհատ լինելն")
        self.go(on(rows[5]), {lamp.k.r: 3.7}, t=0.6)
        self.go({lamp.op: win(0.0, 0.55, 1.0)}, t=max(1.0, self._beat_end - self.renderer.time - 0.1))
        self.finish_beat()

    def b_closing(self):
        ax, ay, wide, high = 1.15, -1.75, 5.2, 4.2                     # the small plot of the open question
        pq = reduced_fractions(28)
        px = ax + wide * np.array([p / q for p, q in pq])
        py = ay + high * np.array([1 / q for _, q in pq])
        num = np.array([q for _, q in pq])
        rad = np.clip(0.13 / np.sqrt(num), 0.026, 0.075)
        fx, fy = ax + wide * 2 / 3, ay + high / 3

        def plot(s, v):
            s["axes"].put(strokes([[ax, ay], [ax, ay]], [[ax + wide + 0.25, ay], [ax, ay + high + 0.25]]), stroke=(MUTED, 2.4, v.a))
            s["zero"].put(strokes([[ax, ay]], [[ax + wide, ay]]), INK, 4.0, v.zero * v.a, glow=0.6)
            o = clip01(v.q - num + 1)
            keep = o > 0.02
            grow = 1 + 0.55 * v.beat
            s["dots"].put(discs(px[keep], py[keep], rad[keep] * o[keep] * grow) if keep.any() else NOTHING, fill=(INK, v.a))
            s["ends"].put(discs([ax, ax + wide], [ay + high] * 2, 0.085 * grow), fill=(INK, v.ends * v.a))
            s["guide"].put(join(dashes((fx, ay), (fx, fy), 0.13), dashes((ax, fy), (fx, fy), 0.13)), stroke=(INK, 2.0, 0.8 * v.lit * v.a))
            s["lit"].put(fx, fy, 0.09, INK, v.lit * v.a, glow=0.5)
        pic = Drawn(plot, [("shapes", "axes"), ("glows", "zero"), ("shapes", "guide"), ("shapes", "dots"), ("shapes", "ends"), ("dots", "lit")], z=3.0,
                    zero=0.0, q=0.0, ends=0.0, lit=0.0, beat=0.0)
        x = 0.62
        head = self.new(at_left(label(W["home"], 26), x, 3.45, 6.2))
        numbers = self.new(at_mid(tex("0", 28, MUTED), ax, ay - 0.32), at_mid(tex("1", 28, MUTED), ax + wide, ay - 0.32), at_mid(tex("1", 28, MUTED), ax - 0.28, ay + high))
        f = self.new(at_mid(tex(r"f\!\left(\frac pq\right)=\frac1q,\quad [0,\,1]", 34), ax + wide / 2, ay + 0.80 * high))
        third = self.new(at_mid(tex(r"\frac23", 28), fx, ay - 0.42), at_mid(tex(r"\frac13", 28), ax - 0.28, fy))
        question = self.new(at_left(label(W["home_q"], 28), x, -2.75, 6.2))
        comments = self.new(at_left(label(W["comments"], 22, MUTED), x, -3.25, 6.2))
        credit = self.new(at_left(label(W["credit"], 22, MUTED), -6.70, -3.68, 8.4))
        about = np.array([-4.97, 2.95, 0.0])
        self.beat("closing")
        self.go(*[m.animate.shift([-1.75, 0.0, 0.0]).scale(0.80, about_point=about + np.array([-1.75, 0.0, 0.0])) for m in self.card], t=1.1)
        self.go(on(head), t=0.6)
        self.until_phrase("Ֆունկցիան իռացիոնալ")
        self.go(on(pic, numbers), t=0.6)
        self.until_phrase("իռացիոնալ կետերում զրո է")
        self.go({pic.k.zero: 1.0}, t=0.6)
        self.until_phrase("անկրճատելի կոտորակով")
        self.go(on(f), t=0.6)
        self.until_phrase("համարիչը փոխարինում")
        self.go({pic.k.ends: 1.0}, t=0.4)
        self.go({pic.k.q: 28.0}, t=1.6, rate=linear)
        self.until_phrase("երկու երրորդ կետում")
        self.go({pic.k.lit: 1.0}, on(third), t=0.6)
        self.until_phrase("բոլոր ռացիոնալ կետերում")
        self.go({pic.k.lit: 0.0, pic.k.beat: (1.0, 0.0, 1.0, there_and_back)}, t=1.0)
        self.until_phrase("Ինտեգրելի՞ է")
        self.go(on(question, comments, credit), t=0.7)
        self.go({pic.k.beat: (0.6, 0.0, 1.0, there_and_back)}, t=self._beat_end + HOLD["closing"] - self.renderer.time - 0.3)      # the points breathe once
        self.finish_beat(HOLD["closing"])
