"""What elimination does to the picture: row operations as turning lines and planes (script:
linear_algebra/elimination/PLAN.md, version 2; narration/elimination.hy.json, 23 beats; examples of V. Mikaelian's book).

The four turns of Example 5.11 as the hook; two lines: R2 + c R1 turns line 2 about the common point (card), why no solution
is lost or added, a letter that disappears, scaling and swapping; the four turns again with the reason for each; the slip (both
additions at once); no solution and infinitely many solutions side by side; takeaway, a task, a question for the comments.

Steps (from animations/; PY = the main checkout's .venv python, every run through tools/non_essential/with_lock.py):
    PY tools/non_essential/check_anchors.py scenes/elimination_narrated.py narration/elimination.hy.json
    PY tools/non_essential/draft_narration.py narration/elimination.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/elimination_narrated.py EliminationNarrated
    NARRATION_DRAFT=1 ELIM_FROM=turn1 ELIM_TO=turn2 PY tools/render_check.py scenes/elimination_narrated.py EliminationNarrated
ELIM_FROM / ELIM_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations.
Length follows the narration: about 10.5 min.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Circle, Dot, Line, MathTex, RoundedRectangle, ValueTracker, VGroup, smooth, squish_rate_func,
)

from _la3d import BLUE, INK, MUTED, ORANGE, RED, Operation, Turn, fit, label, tex  # noqa: E402
from elimination_kit import (  # noqa: E402
    COLORS, LEFT_X, PANEL, R1, X0, YS, YZ, ElimBase, Flat, GrowingCard, Number, P, Row, Stage, System, TwoRows, around, box, c3, check, chevron,
    circle, cross, even, off, on, op_tex, pause_sign, plated, pulse, square, under,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "why_turn": "Ինչո՞ւ կարելի է պտտել",
    "pause": "Դադար տվեք և մտածեք",
    "question": "Ինչպե՞ս է շարժվում 2-րդ ուղիղը",
    "options": ("ա) ինքն իրեն զուգահեռ", "բ) (0, 1) կետի շուրջը", "գ) ընդհանուր կետի շուրջը"),
    "old": "հին համակարգ",
    "new": "նոր համակարգ",
    "any_point": "ցանկացած կետ",
    "same_points": "Հին և նոր համակարգերին բավարարում են ճիշտ նույն կետերը",
    "gone": "Տառն անհետացավ՝ զուգահեռ է այդ տառի առանցքին",               # Q5: «անհետացավ» or «արտաքսվեց»
    "same_picture": "Նկարը չի փոխվում",
    "common_line": "ընդհանուր ուղիղ",
    "slip": "Գտեք սխալը",
    "same_solutions": "Լուծումները ճի՞շտ նույնն են",
    "distance": "հեռավորությունը՝",
    "outside": "Հարթությունը տեսադաշտից դուրս է",
    "none": "Լուծում չունի",
    "many": "Անվերջ շատ լուծումներ",
    "take_turn": ("Գումարել մյուսի բազմապատիկը՝ պտույտ ընդհանուր կետի", "կամ ընդհանուր ուղղի շուրջը (զուգահեռ են՝ պտույտ չկա)"),
    "take_gone": "Տառն անհետացավ՝ զուգահեռ է այդ տառի առանցքին",          # Q5
    "take_scale": ("Տեղերով փոխել, բազմապատկել զրոյից տարբեր թվով՝", "նկարը նույնն է"),
    "take_none": "լուծում չկա",
    "take_extra": "հավասարումն ավելորդ է",
    "take_back": "Յուրաքանչյուր քայլը կարելի է հետ անել՝ լուծումները նույնն են",
    "your_turn": "Ձեր հերթն է",
    "home": "Մի հարց տանը մտածելու համար",
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
    "credit": "Օրինակները՝ Վ. Միքայելյանի գծային հանրահաշվի դասախոսություններից",
}

BEATS = ["hook", "two_lines", "turn_ask", "turn_answer", "why_same", "zero", "finish_2d", "scale_swap", "planes", "turn1",
         "turn2", "turn3", "turn4", "read_off", "slip_ask", "slip_why", "parallel", "run_away", "stays", "takeaway", "task_ask",
         "task_answer", "closing"]
CHAPTERS = ["hook", "two_lines", "planes", "slip_ask", "parallel", "takeaway", "task_ask", "closing"]   # start from any picture

L1, L2, POINT = np.array([1.0, 1, 5]), np.array([-1.0, 1, 1]), (2, 3)              # Example 5.4
CAP_Y = -3.5                                                                       # the caption line


def colored(parts, size=42):
    m = MathTex(*[p for p, _ in parts], font_size=size)
    for piece, (_, c) in zip(m, parts):
        piece.set_color(c)
    return m


def left_at(mob, x, y):
    return mob.move_to((x, y, 0), aligned_edge=LEFT)


def early(tracker, v, a, b):
    """tracker goes to v between the shares a and b of a play."""
    return tracker.animate(rate_func=squish_rate_func(smooth, a, b)).set_value(v)


class EliminationNarrated(ElimBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "elimination"

    def construct(self):
        first, last = os.environ.get("ELIM_FROM", BEATS[0]), os.environ.get("ELIM_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        start = max(BEATS.index(c) for c in CHAPTERS if BEATS.index(c) <= i)
        if start < i:
            self.next_section("before", skip_animations=True)
        for k in range(start, j + 1):
            if k == i and start < i:
                self.next_section("shown", skip_animations=False)
            getattr(self, f"b_{BEATS[k]}")()

    def caption(self, words, size=30, y=CAP_Y, x=0.0):
        return self.new(fit(label(words, size)).move_to((x, y, 0)))

    # ================================================================ the hook

    def b_hook(self):
        st = self.st = Stage(self)
        for tracker, v in st.frame().items():                          # the box is there from the first frame
            tracker.set_value(v)
        self.fly(st.sp, (8.2, {"phi": 69, "theta": 131}), (11.1, {"phi": 76, "theta": 128}), (14.6, {"phi": 78, "theta": 124}),
                 (17.6, {"phi": 53, "theta": 124}), (20.6, {"phi": 53, "theta": 125}), (28.2, {"phi": 63, "theta": 118}),
                 (36.8, {"phi": 67, "theta": 128}))                    # it still drifts while the question stands
        frames = [self.new(box(X0 - 0.06, 6.7, y - 0.24, y + 0.5, color=c)) for y, c in zip(YS, COLORS)]
        self.beat("hook")
        for i in range(3):
            self.go(on(st.rows[i], st.name[i]), t=0.55)
            self.wait(0.15)
        self.until_phrase("Այս հավասարումներից յուրաքանչյուրը")
        for i in range(3):                                             # one plane at a time, with time to read it
            st.p[i].op.set_value(1.0)
            st.p[i].grown.set_value(0.0)
            self.go({st.p[i].grown: 1.0}, pulse(frames[i].op), t=1.1)
            self.wait(0.6)
        self.until_phrase("մեկ ընդհանուր կետ")
        self.go(on(st.dot), {q.op: 0.5 for q in st.pairs.values()}, self.ripple(st.sp, P), t=1.0)

        self.wait(0.35)
        self.go(st.focus(1), t=0.5)
        st.trails[1].now()
        self.until_phrase("Հերթով պտտենք դրանք")                       # all four turns are done when the reading starts
        self.go(st.t[1].run(), self.ripple(st.sp, P), t=1.75)
        self.go(st.rest(), st.focus(2), {st.rows[2].close_by: 1.0}, t=0.4)
        st.trails[2].now()
        self.go(st.t[2].run(), self.ripple(st.sp, P), t=1.75)
        self.go(st.rest(), st.focus(3), t=0.4)
        st.trails[3].now()
        self.go(st.t[3].run(), self.ripple(st.sp, P), t=1.75)
        self.divide(st)
        self.go(st.rest(), st.focus(4), t=0.4)
        st.trails[4].now()
        self.go(st.t[4].run(), self.ripple(st.sp, P), t=1.8)
        self.go(st.bright(), {st.rows[0].close_by: 1.0}, t=0.5)
        self.until_phrase("իքսը երեք է")
        self.go(on(st.walls[2]), t=0.5)
        self.until_phrase("իգրեկը՝ մինուս մեկ")
        self.go(on(st.walls[1]), t=0.5)
        self.until_phrase("զետը՝ երկու")
        self.go(on(st.walls[0]), self.ripple(st.sp, P), t=0.9)

        self.until_phrase("Յուրաքանչյուր պտույտը")
        steps = [self.new(op_tex(parts, y, 34)) for parts, y in (
            ([(r"4.\;", MUTED), ("R_1", BLUE), ("-", INK), ("R_2", ORANGE)], YS[0]),
            ([(r"2.\;", MUTED), ("R_2", ORANGE), ("-", INK), ("2", INK), ("R_3", RED), (r"\qquad 3.\;", MUTED), ("R_2", ORANGE),
              ("-", INK), ("R_1", BLUE)], YS[1]),
            ([(r"1.\;", MUTED), ("R_3", RED), ("+", INK), ("R_1", BLUE)], YS[2]))]
        for s in (steps[2], steps[1], steps[0]):
            self.go(on(s), t=0.4)
        self.until_phrase("Բայց ինչո՞ւ")
        why = self.new(fit(label(W["why_turn"], 40), 5.9).move_to((PANEL, 1.7, 0)))
        rows = {**off(*st.rows, *st.name, *steps, *st.walls)}
        self.go(rows, {q.op: 0.4 for q in st.p}, {q.op: 0.25 for q in st.pairs.values()}, t=0.6)
        self.go(on(why), t=0.6)
        self.until_phrase("լուծում չկա")
        self.go(on(self.new(tex(r"0=1\;?", 64).move_to((PANEL, 0.1, 0)))), t=0.6)
        self.until_phrase("անվերջ շատ")
        self.go(on(self.new(tex(r"0=0\;?", 64).move_to((PANEL, -1.4, 0)))), t=0.6)
        self.finish_beat()

    def divide(self, st):
        """R2 : (-2): only the writing changes; the row comes back as y = -1, already closed up."""
        row = st.rows[1]
        self.go(off(row), t=0.25)
        st.halved = True
        row.close_by.set_value(1.0)
        self.go(on(row), t=0.3)

    # ================================================================ two lines

    def b_two_lines(self):
        self.beat("two_lines")
        self.leave()
        fl = self.fl = Flat(self)
        self.c, self.tz, self.tf = ValueTracker(0.0), Turn(), Turn()
        self.scaled = False
        cz, cf = even(L2[:2], L1[:2], 1.0), even(L1[:2], (0.0, -2.0), 0.5)
        self.c2 = lambda: self.c.get_value() if self.tz.u.get_value() <= 0 else cz(self.tz.s())
        self.c1 = lambda: cf(self.tf.s())
        line2, line1 = (lambda: L2 + self.c2() * L1), (lambda: L1 - self.c1() * np.array([0.0, 2, 6]))
        self.l1, self.l2 = fl.line(line1, BLUE), fl.line(line2, ORANGE)
        self.trail2 = fl.trail(lambda s: L2 + cz(s) * L1, self.tz, ORANGE)
        self.trail1 = fl.trail(lambda s: L1 - cf(s) * np.array([0.0, 2, 6]), self.tf, BLUE)
        self.old2 = fl.line(L2, ORANGE, width=2.0, glow=0.0)
        self.two = TwoRows(self, line1, lambda: line2() * (0.5 if self.scaled else 1.0))
        dots = [fl.sp.dot((x, 5 - x, 0), BLUE, 0.075) for x in (0, 1, 3, 4, 5)]
        self.dot2 = fl.dot(POINT)
        self.arrive(fl.ops())
        self.until_phrase("Առաջին հավասարումն է")
        self.go(self.two.ops(0), t=0.6)
        self.until_phrase("Դրան բավարարող կետերը")
        for d in dots:
            self.go(on(d), t=0.2)
        self.wait(0.3)
        self.go(self.l1.grow(), t=1.1)
        self.go(off(*dots), t=0.3)
        self.until_phrase("Երկրորդը՝ մինուս")
        self.go(self.two.ops(1), t=0.6)
        self.until_phrase("Սա էլ է ուղիղ")
        self.go(self.l2.grow(), t=1.1)
        self.until_phrase("երկու ուղղի վրա էլ կա")
        self.go(on(self.dot2), self.ripple(fl.sp, (*POINT, 0)), t=0.9)
        gx, gy = fl.sp.seg((2, 3, 0), (2, 0, 0), INK, 2.5, dashes=9), fl.sp.seg((2, 3, 0), (0, 3, 0), INK, 2.5, dashes=6)
        self.guides = [gx, gy]
        name = self.point_name = self.new(tex(r"(2,\,3)", 36).move_to(fl.at(2, 3) + 0.62 * UP))
        self.sums = [self.new(VGroup(op_tex([("2+3=5", INK)], y), check(size=36)).arrange(RIGHT, buff=0.25)
                              .move_to(under(y), aligned_edge=LEFT)) for y in YS[:1]]
        self.sums.append(self.new(VGroup(tex("-2+3=1", 36), check(size=36)).arrange(RIGHT, buff=0.25)
                                  .move_to(under(YS[1]), aligned_edge=LEFT)))
        self.until_phrase("իքսը երկու է")
        self.go(gx.grow(), t=0.6)
        self.until_phrase("իգրեկը՝ երեք")
        self.go(gy.grow(), on(name), t=0.5)
        self.go(on(self.sums[0]), t=0.35)
        self.go(on(self.sums[1]), t=0.35)
        self.finish_beat()
        self.wait(0.8)

    # ---------------------------------------------------------------- the question

    def b_turn_ask(self):
        self.beat("turn_ask")
        two, fl = self.two, self.fl
        self.go(off(*self.sums, *self.guides, self.point_name), pulse(two.flash[0].op), t=1.2)
        self.until_phrase("երկրորդին գումարում ենք առաջինը")
        self.op_c = self.new(op_tex([("R_2", ORANGE), ("+", INK), (r"c\,", INK), ("R_1", BLUE)], YS[1]))
        self.go(on(two.cards[1], self.op_c), t=0.7)

        # the two sides are added: every piece comes from its own row
        whole = colored([("(-x+y)", ORANGE), ("+", INK), ("c", INK), ("(x+y)", BLUE), ("=", INK), ("1", ORANGE), ("+", INK),
                         ("5c", BLUE)], 42)
        left_at(whole, X0 + 0.35, -1.12)
        up1, up2 = np.array([0, 2.6, 0]), np.array([0, 1.3, 0])
        self.sum = [self.new(whole[0], slide=up2), self.new(whole[1], whole[2]), self.new(whole[3], slide=up1),
                    self.new(whole[4]), self.new(whole[5], slide=up2), self.new(whole[6]), self.new(whole[7], slide=up1)]
        self.whole = whole
        self.until_phrase("ձախ մասին՝ ձախ մասը")
        self.go(on(*self.sum[:3]), t=0.9)
        self.until_phrase("աջ մասին՝ աջը")
        self.go(on(*self.sum[3:]), t=0.9)
        self.until_phrase("շարժվում է միայն երկրորդ ուղիղը")
        self.go(pulse(self.l2.act), t=1.3)

        # the card with three small pictures; nothing has moved in the big one
        self.until_phrase("Ինչպե՞ս")
        frame = self.new(box(X0 - 0.2, 6.75, -3.72, -0.62, width=2.0, radius=0.14))
        question = self.new(fit(label(W["question"], 28), 5.5).move_to((PANEL - 0.02, -1.0, 0)))
        self.go(off(*self.sum), t=0.35)
        self.go(on(frame, question), t=0.6)
        self.options = []
        for i, words in enumerate(W["options"]):
            y = -1.72 - 0.74 * i
            pic = self.option_picture(i).scale(0.92).move_to((X0 + 0.6, y, 0))
            self.options.append(self.new(pic, left_at(label(words, 23), X0 + 1.4, y)))
        self.card = [frame, question]
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(self.options[0]), t=0.6)
        self.until_phrase("Երկրորդ՝ պտտվում է")
        self.go(on(self.options[1]), t=0.6)
        self.until_phrase("Երրորդ՝ պտտվում է")
        self.go(on(self.options[2]), t=0.6)
        self.pause = self.new(pause_sign(W["pause"]).move_to((LEFT_X, CAP_Y, 0)))
        self.until_phrase("Դադար տվեք")
        self.go(on(self.pause), t=0.5)
        self.think(self.pause, 6.0)

    def option_picture(self, i):
        """Line 2 and two ghosts: shifted, turned a little about its point on the y axis, turned about the common point."""
        def ln(p, slope, color, width, a=1.0):
            d = 0.62 / np.hypot(1, slope) * np.array([1, slope, 0])
            return Line(p - d, p + d, color=color, stroke_width=width).set_stroke(opacity=a)
        o = np.zeros(3)
        g = VGroup()
        if i == 0:
            g.add(*[ln(np.array([-dx, dx, 0]) * 0.13, 0.7, ORANGE, 3, a) for dx, a in ((1, 0.5), (2, 0.28))], ln(o, 0.7, ORANGE, 5))
        else:
            pivot = np.array([-0.22, -0.154, 0]) if i == 1 else o
            if i == 1:
                g.add(Line(pivot + 0.3 * DOWN, pivot + 0.45 * UP, color=MUTED, stroke_width=2.5))
            else:
                g.add(ln(o, -0.7, BLUE, 4))
            for slope, a in ((0.42, 0.5), (0.18, 0.28)):
                u, v = np.array([1, 0.7, 0]) / np.hypot(1, 0.7), np.array([1, slope, 0]) / np.hypot(1, slope)
                back, fore = 0.62 + (pivot @ u), 0.62 - (pivot @ u)
                g.add(Line(pivot - back * v, pivot + fore * v, color=ORANGE, stroke_width=3).set_stroke(opacity=a))
            g.add(ln(o, 0.7, ORANGE, 5), Dot(pivot, 0.065, color=INK))
        return g

    # ---------------------------------------------------------------- the answer

    def b_turn_answer(self):
        self.beat("turn_answer")
        two, fl = self.two, self.fl
        marks = [self.new(box(X0 - 0.06, 6.62, -3.56, -2.86, radius=0.1), check(size=32).move_to((6.42, -3.2, 0))),
                 self.new(cross((6.42, -1.72, 0), 0.12), cross((6.42, -2.46, 0), 0.12))]
        self.go(on(marks[0]), off(self.pause), t=0.4)
        self.go(on(marks[1]), t=0.3)
        self.wait(0.35)
        self.op2 = self.keep(Operation("R_2", "+", lambda: self.c2(), "R_1", under(YS[1]), (ORANGE, BLUE)))
        self.go(off(*marks, *self.options, *self.card, self.op_c), on(self.op2), {self.old2.op: 0.45, self.l2.act: 1.0}, t=0.4)
        self.go({self.c: 0.3}, t=1.0)
        self.go({self.c: 0.0}, t=0.75)

        self.until_phrase("Տեղադրենք այդ կետը")
        digits = colored([("(-2+3)", ORANGE), ("+", INK), ("c", INK), ("(2+3)", BLUE), ("=", INK), ("1", ORANGE), ("+", INK),
                          ("5c", BLUE)], 42)
        digits[0].move_to(self.sum[0].home)                            # home: a hidden piece of the sum is at its own row
        digits[3].move_to(self.sum[2].home)
        put = self.new(digits[0], digits[3])
        for g in self.guides:
            g.grown.set_value(1.0)
        self.go(on(*self.sum, self.point_name, *self.guides), {self.old2.op: 0.0, self.l2.act: 0.0}, t=0.6)
        self.wait(0.6)
        for s in self.sum:
            s.slide = None                                             # from here on they fade where they are
        self.go(off(self.sum[0], self.sum[2]), on(put), t=0.6)
        x, ys = X0 + 0.9, (-1.86, -2.46, -3.18)
        one = self.new(left_at(tex("-2+3=1", 38, ORANGE), x, ys[0]), check((6.2, ys[0], 0), 36))
        five = self.new(left_at(tex("c\\,(2+3)=5c", 38, BLUE), x, ys[1]), check((6.2, ys[1], 0), 36))
        total = self.new(Line((X0 + 0.7, -2.82, 0), (6.45, -2.82, 0), color=INK, stroke_width=2.5),
                         left_at(tex("1+5c=1+5c", 38), x, ys[2]), check((6.2, ys[2], 0), 36))
        self.until_phrase("մեկ հավասար է մեկի")
        self.go(on(one), t=0.5)
        self.until_phrase("հինգ ցե հավասար է հինգ ցեի")
        self.go(on(five), t=0.5)
        self.until_phrase("Երկու ճիշտ հավասարության գումարը")
        self.go(on(total), t=0.6)
        self.go(off(*self.guides), {self.old2.op: 0.45, self.l2.act: 1.0}, t=0.5)
        self.until_phrase("ինչ էլ լինի ցեն")                           # c runs, the point stays on the line
        self.go({self.c: 0.3}, t=0.95)
        self.go({self.c: 0.0, self.old2.op: 0.0, self.l2.act: 0.0}, self.ripple(fl.sp, (*POINT, 0)), t=0.95)

        # a parallel shift would miss the point; so would a turn about (0, 1)
        shift = ValueTracker(0.0)
        ghost = fl.line(lambda: L2 + np.array([0, 0, shift.get_value()]), ORANGE, width=3.5, glow=0.2)
        miss = self.new(cross(fl.at(3.35, 5.55)))
        self.until_phrase("Զուգահեռ տեղաշարժվելիս")
        self.go({ghost.op: 0.8}, t=0.3)
        self.go({shift: 1.7}, t=1.4)
        self.go(on(miss), t=0.3)
        ring = self.new(Circle(radius=0.17, color=INK, stroke_width=4).move_to(fl.at(0, 1)))
        zero = self.new(op_tex([(r"0+1=1\ne 5", INK)], YS[0]))
        self.until_phrase("իգրեկների առանցքի վրայի կետն")
        self.go(off(ghost, miss, self.point_name), on(ring), t=0.6)
        self.until_phrase("առաջին հավասարմանը չի բավարարում")
        self.go(on(zero), t=0.5)
        self.until_phrase("իսկույն հեռանում է")
        self.go({self.c: 0.3, self.old2.op: 0.45, self.l2.act: 1.0}, t=0.9)
        self.finish_beat()
        self.left_over = [*self.sum, put, one, five, total, ring, zero]

    # ---------------------------------------------------------------- both directions

    def main_ops(self, a):
        """Targets for the big flat picture with its rows."""
        out = {**self.fl.ops(a), self.l1.op: a, self.l2.op: a, self.dot2.op: a}
        for i in (0, 1):
            out.update(self.two.ops(i, a))
        return out

    def b_why_same(self):
        self.beat("why_same")
        old = {**off(*self.left_over, self.old2, self.op2, *self.two.cards), **self.main_ops(0), self.l2.act: 0.0}
        new, G = [], {}
        turn = L2 + 0.3 * L1
        for side, x, words in ((0, -3.85, W["old"]), (1, 3.85, W["new"])):
            new.append(self.new(box(x - 2.9, x + 2.9, -2.62, 3.5, color=MUTED, width=2.0, radius=0.14), label(words, 28).move_to((x, 3.1, 0))))
            fl = Flat(self, unit=0.46, middle=(x - 1.1, -0.86), numbers=False, size=20)
            a, b = fl.line(L1, BLUE, 4.0, 0.4), fl.line(turn if side else L2, ORANGE, 4.0, 0.4)
            d = fl.sp.dot((*POINT, 0), INK, 0.085, glow=1.0, top=True)
            r1 = self.keep(Row(lambda: L1, (x - 2.3, 2.15, 0), BLUE, size=36))
            r2 = self.keep(Row(lambda: L2, (x - 2.3, 1.4, 0), ORANGE, size=36)) if not side else None
            names = [self.new(MathTex(f"R_{i + 1}", font_size=34, color=c).move_to((x - 2.5, y + 0.11, 0)))
                     for i, (y, c) in enumerate(((2.15, BLUE), (1.4, ORANGE)))]
            if side:
                r2 = self.new(left_at(colored([("(-x+y)", ORANGE), ("+", INK), ("c", INK), ("(x+y)", BLUE), ("=", INK), ("1", ORANGE),
                                               ("+", INK), ("5c", BLUE)], 36), x - 2.05, 1.52))
            G[side] = dict(fl=fl, a=a, b=b, d=d, r1=r1, r2=r2, names=names, x=x)
        there = self.new(Arrow((-0.85, 1.75, 0), (0.85, 1.75, 0), color=INK, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.16),
                         colored([("+", INK), (r"c\,", INK), ("R_1", BLUE)], 34).move_to((0, 2.12, 0)))
        show = {}
        for g in G.values():
            show.update({**g["fl"].ops(), **on(g["a"], g["b"], g["d"], g["r1"], g["r2"], *g["names"])})
        self.dissolve(old, {**on(*new, there), **show})
        self.c.set_value(0.0)
        ask =self.new(tex("?", 72).move_to((G[1]["x"] + 1.85, 0.2, 0)))
        self.until_phrase("նոր լուծումնե՞ր")
        self.go(on(ask), t=0.5)

        q_new, q_old = square(G[1]["fl"].sp, (*POINT, 0), 0.17), square(G[0]["fl"].sp, (*POINT, 0), 0.17)
        key = self.new(box(-0.1, 0.1, -0.1, 0.1, width=3.2, radius=0.01).move_to((G[1]["x"] + 0.32, -0.62, 0)),
                       left_at(label(W["any_point"], 22), G[1]["x"] + 0.5, -0.62))
        self.until_phrase("Վերցնենք նոր համակարգին")
        self.go(off(ask), on(q_new, key), t=0.6)
        ok1 = self.new(*[check((g["x"] + 2.35, 2.25, 0)) for g in G.values()])
        self.until_phrase("առաջին հավասարմանը")
        self.go(on(ok1), t=0.5)

        # the way back: the only reverse turn of the video
        back = self.new(Arrow((0.85, 0.35, 0), (-0.85, 0.35, 0), color=INK, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.16),
                        colored([("-", INK), (r"c\,", INK), ("R_1", BLUE)], 34).move_to((0, -0.02, 0)))
        k = ValueTracker(0.3)
        copy = G[1]["fl"].line(lambda: L2 + k.get_value() * L1, ORANGE, 4.0, 1.0)
        self.until_phrase("հանենք առաջինի նույն բազմապատիկը")
        copy.now()
        self.go(on(back), {G[1]["b"].op: 0.4}, t=0.5)
        self.go({k: 0.0}, t=1.7)
        ok2 = self.new(check((G[0]["x"] + 2.35, 1.5, 0)))
        self.until_phrase("կստանանք հին երկրորդը")
        self.go(on(ok2, q_old), t=0.6)
        flash = [self.new(around(there, 0.12, radius=0.1)), self.new(around(back, 0.12, radius=0.1))]
        self.until_phrase("քայլը կարելի է հետ անել")
        self.go({G[1]["b"].op: 1.0}, off(copy), *[pulse(f.op) for f in flash], t=1.4)
        words = label(W["same_points"], 32).move_to((0, -3.2, 0))
        self.sentence = self.new(words, around(words, 0.22, radius=0.12))
        self.until_phrase("Հին և նոր համակարգերին")
        self.go(on(self.sentence), t=0.7)
        self.finish_beat()
        self.left_over = [*new, there, back, key, q_new, q_old, ok1, ok2, self.sentence]
        for g in G.values():
            self.left_over += [*g["fl"].axes, g["fl"].names, g["a"], g["b"], g["d"], g["r1"], g["r2"], *g["names"]]

    # ---------------------------------------------------------------- choosing c

    def b_zero(self):
        self.beat("zero")
        two, fl = self.two, self.fl
        form = left_at(colored([("(c-1)", ORANGE), ("x", ORANGE), ("+", ORANGE), ("(c+1)", ORANGE), ("y", ORANGE), ("=", ORANGE),
                                ("1+5c", ORANGE)], 42), X0 + 0.35, -1.12)
        formula = self.new(fit(form, 5.9))
        self.dissolve(off(*self.left_over), {**self.main_ops(1.0), **on(two.cards[1], self.op2, formula)})
        mark, cond = self.new(around(form[0], 0.05)), self.new(tex("c-1=0", 42).move_to((X0 + 1.2, -2.0, 0)))
        self.allow_overlap(mark)                                       # a frame round one part of the formula
        self.until_phrase("իքսի գործակիցը")
        self.go(on(mark), t=0.5)
        self.wait(0.7)
        self.go(on(cond), t=0.5)
        self.until_phrase("Երբ ցեն մեկ է")
        self.trail2.now()
        self.go({self.l2.act: 1.0}, t=0.3)
        self.go(self.tz.run(), t=2.9)
        row = two.rows[1]
        hole = self.new(box(row.letter(0)[0] - 0.42, row.letter(0)[0] + 0.24, YS[1] - 0.2, YS[1] + 0.46, dashed=True))
        self.until_phrase("երկու իգրեկ հավասար է վեցի")
        self.go(off(formula, mark, cond, self.trail2), on(hole), {self.l2.act: 0.0}, t=0.6)     # R2 + 1 R1 stays in its card

        # this row alone: x is free, y is 3
        self.until_phrase("Եթե նայենք միայն այս հավասարմանը")
        self.go({self.l1.op: 0.2, self.dot2.op: 0.12, **two.ops(0, 0.3)}, t=0.6)
        x = ValueTracker(2.0)
        sample = square(fl.sp, lambda: (x.get_value(), 3, 0), 0.12)
        y0 = -1.2
        read = self.new(tex("x=", 42).move_to((X0 + 1.05, y0, 0)), left_at(tex("y=3", 42), X0 + 3.1, y0 - 0.02))
        num = self.keep(Number(x.get_value, (X0 + 1.52, y0 - 0.145), 42, 1))
        self.go(on(sample, read, num), t=0.4)
        self.until_phrase("ցանկացած թիվ")
        self.go({x: 5.6}, t=1.1)
        self.go({x: -0.6}, t=1.5)
        rule = self.rule = self.caption(W["gone"])
        self.marks2 = [chevron(fl.sp, (4.62, 3, 0), RIGHT), chevron(fl.sp, (4.62, 0, 0), RIGHT)]
        self.until_phrase("Հիշեք")
        self.go(off(sample, read, num), self.main_ops(1.0), t=0.5)
        self.go(on(rule, *self.marks2), t=0.7)
        self.finish_beat()
        self.left_over = [hole, self.op2]

    def b_finish_2d(self):
        self.beat("finish_2d")
        two, fl = self.two, self.fl
        self.go(off(*self.left_over, two.cards[1]), t=0.6)
        op = self.op1 = self.keep(Operation("R_1", "-", lambda: self.c1(), "R_2", under(YS[0]), (BLUE, ORANGE), digits=1))
        self.until_phrase("հանում ենք նոր երկրորդի կեսը")
        self.trail1.now()
        self.go(on(op, two.cards[0]), {self.l1.act: 1.0}, t=0.4)
        self.go(self.tf.run(), t=3.6)                                  # y is gone when the voice says so
        self.marks1 = [chevron(fl.sp, (2, 4.62, 0), UP), chevron(fl.sp, (0, 4.62, 0), UP)]
        self.until_phrase("իքսը հավասար է երկուսի")
        self.go(off(self.trail1), {self.l1.act: 0.0, two.rows[0].close_by: 1.0}, on(*self.marks1), t=0.6)
        self.until_phrase("նույն կետի շուրջն էր")
        self.go(self.ripple(fl.sp, (*POINT, 0)), t=1.0)
        self.finish_beat()

    def b_scale_swap(self):
        self.beat("scale_swap")
        two, fl = self.two, self.fl
        same = self.caption(W["same_picture"])
        self.go(off(two.cards[0], self.op1, self.rule, *self.marks1, *self.marks2), t=0.6)
        self.until_phrase("միայն գրառումը")
        self.go(on(same), t=0.6)
        there_back = [Arrow((-0.75, 0.12, 0), (0.75, 0.12, 0), color=INK, buff=0, stroke_width=4.5, max_tip_length_to_length_ratio=0.14),
                      Arrow((0.75, -0.12, 0), (-0.75, -0.12, 0), color=INK, buff=0, stroke_width=4.5, max_tip_length_to_length_ratio=0.14)]
        arrows = VGroup(*there_back, tex(r"\cdot\,k", 36).move_to((0, 0.42, 0)), tex(r":k", 36).move_to((0, -0.42, 0))).move_to((PANEL - 1.0, -1.5, 0))
        ways = self.new(arrows, tex("R_2", 44, ORANGE).move_to((PANEL - 2.25, -1.5, 0)),
                        colored([("k", INK), ("R_2", ORANGE)], 44).move_to((PANEL + 0.35, -1.5, 0)), tex(r"k\neq 0", 44).move_to((PANEL + 2.1, -1.5, 0)))
        self.until_phrase("բազմապատկել կամ բաժանել")
        self.go(on(ways), t=0.7)
        by2 = self.new(op_tex([("R_2", ORANGE), (r":2", INK)], YS[1]))
        self.until_phrase("բաժանենք երկուսի վրա")
        self.go(on(two.cards[1], by2), t=0.6)
        self.wait(0.8)
        self.go(off(two.rows[1]), t=0.3)
        self.scaled = True
        self.go(on(two.rows[1]), t=0.4)
        self.until_phrase("ուղիղը նույնն է")
        self.go(pulse(self.l2.act), t=1.2)

        # times zero: the row stops saying anything, the line is lost
        self.until_phrase("զրոյով բազմապատկելիս")
        everywhere = fl.sp.plane((0, 0, 1, 0), INK, opacity=0.13, edge=0.1)
        times = colored([(r"0\cdot", INK), ("R_2", ORANGE), (r":\quad", INK), ("0=0", INK)], 46).move_to((PANEL - 0.5, -1.5, 0))
        wrong = [self.new(times[:3]), self.new(times[3])]
        self.go(off(ways, by2, two.cards[1], same), t=0.3)
        self.go(on(wrong[0]), t=0.4)
        self.until_phrase("զրո հավասար է զրոյի")
        self.go(on(wrong[1]), {self.l2.op: 0.0, self.dot2.op: 0.0}, t=1.0)
        self.until_phrase("որին ցանկացած կետ է բավարարում")
        no = self.new(cross((PANEL + 1.75, -1.5, 0), 0.2, 7))
        self.go({fl.nums.op: 0.0}, on(everywhere), t=0.8)
        self.go(on(no), t=0.35)
        self.wait(0.6)
        self.go(off(everywhere), on(self.l2, self.dot2, fl.nums), t=0.8)

        self.until_phrase("տեղերով փոխել")
        a, b = two.rows
        d = YS[0] - YS[1]
        self.go(off(*wrong, no), on(same), {a.lift: -d, b.lift: d}, t=1.1)
        self.wait(0.3)
        self.go({a.lift: 0.0, b.lift: 0.0}, self.ripple(fl.sp, (*POINT, 0)), t=1.0)
        frame = self.new(box(X0 - 0.2, 5.6, YS[1] - 0.35, YS[0] + 0.62, radius=0.12))
        self.go(on(frame), t=0.4)
        self.finish_beat()
        self.wait(0.7)

    # ================================================================ three planes again

    def b_planes(self):
        self.beat("planes")
        if hasattr(self, "fl"):                                        # the flat picture tips over and goes
            self.fly(self.fl.sp, (1.5, {"phi": 58, "theta": -112}))
        self.leave()
        st = self.st = Stage(self, phi=66, theta=122)
        self.fly(st.sp, (14.0, {"phi": 70, "theta": 133}), (33.0, {"phi": 68, "theta": 126}))
        self.arrive(st.frame(), t=1.6)
        self.until_phrase("Առաջին և երրորդ հարթությունները")
        for i in (0, 2):
            st.p[i].op.set_value(1.0)
            st.p[i].grown.set_value(0.0)
            self.go({st.p[i].grown: 1.0}, on(st.rows[i], st.name[i]), t=0.9)
        h = st.hinges[1]
        self.until_phrase("հատվում են ուղղով")
        h.op.set_value(1.0)
        h.grown.set_value(0.0)
        self.go({h.grown: 1.0}, t=0.9)
        a = ValueTracker(-1.6)
        walker = square(st.sp, lambda: P + a.get_value() * np.array([0, -1, 1.0]), 0.12)
        oks = [self.new(check((6.62, y + 0.12, 0))) for y in YS]
        self.until_phrase("այդ ուղղի յուրաքանչյուր կետ")
        self.go(on(walker), t=0.3)
        self.go({a: 1.6}, on(oks[0], oks[2]), t=2.6, rate=None)
        self.until_phrase("երբ մեկին գումարում ենք")
        self.go(off(walker, oks[0], oks[2]), on(st.cards[2], st.ops[1]), {st.p[2].act: 1.0}, t=0.6)
        self.until_phrase("ամբողջ ուղիղը մնում է տեղում")
        self.go({st.swing: 0.5}, t=1.9)
        self.go({st.swing: 0.0}, t=1.9)
        words = st.sp.tag(label(W["common_line"], 28), P + np.array([0, -1.95, 1.95]), direction=UP + RIGHT * 0.55, buff=0.24)
        self.until_phrase("ինչպես դուռը")
        self.go({st.swing: 0.25}, on(words), t=1.3)
        self.go({st.swing: 0.0}, t=1.3)
        self.until_phrase("երկրորդ հարթությունն այդ ուղիղը")
        st.p[1].op.set_value(1.0)
        st.p[1].grown.set_value(0.0)
        self.go(off(words, st.cards[2], st.ops[1]), {st.p[2].act: 0.0, st.p[1].grown: 1.0}, on(st.rows[1], st.name[1]), t=1.3)
        self.until_phrase("հատում է մեկ կետում")
        self.go(on(st.dot), self.ripple(st.sp, P), t=0.9)
        self.until_phrase("երեք հարթության վրա էլ կա")
        for k in oks:
            self.go(on(k), t=0.3)
        self.finish_beat()
        self.left_over = oks

    def zero_sum(self, i, s, x=5.2):
        """The sum of the coefficients that has become 0, on the operation line of row i, right of the operation."""
        return self.new(tex(s, 34).move_to((x, YS[i] - 0.42, 0)))

    def b_turn1(self):
        self.beat("turn1")
        st = self.st
        self.fly(st.sp, (5.0, {"phi": 69, "theta": 131}), (11.0, {"phi": 70, "theta": 129}))
        want = st.focus(1, op=False)
        want.update({st.p[2].act: 0.0})
        self.go(off(*self.left_over), want, t=0.7)
        a, b = st.rows[0], st.rows[2]
        ones = self.new(*[box(*(np.array(a.span(i)) + (0.12 if i == 1 else -0.02, 0.1)), YS[0] - 0.2, YS[0] + 0.42) for i in (1, 2)])
        minus = self.new(*[box(*(np.array(b.span(i)) + (-0.1, 0.1)), YS[2] - 0.2, YS[2] + 0.42) for i in (1, 2)])
        self.until_phrase("իգրեկի և զետի գործակիցները")
        self.go(on(ones), t=0.6)
        self.until_phrase("մինուս մեկ")
        self.go(on(minus), t=0.5)
        self.until_phrase("Երրորդին գումարում ենք առաջինը")
        self.go(off(ones, minus), st.focus(1), t=0.5)
        st.trails[1].now()
        self.go(st.t[1].run(), t=4.1)
        sums = [self.zero_sum(2, "-1+1=0")]                            # the same sum for y and for z
        self.go(on(*sums), t=0.5)
        self.until_phrase("իքսը երեք է")
        self.go(off(st.trails[1]), {st.rows[2].close_by: 1.0}, t=0.7)
        lie = [st.sp.arrow(P, P + 1.5 * np.eye(3)[i], INK, 5, tip=0.26, top=True) for i in (1, 2)]
        self.until_phrase("զուգահեռ է և՛ իգրեկների")
        self.go(on(st.axis_lit[1]), lie[0].grow(), t=0.8)
        self.go(on(st.axis_lit[2]), lie[1].grow(), t=0.8)
        self.finish_beat()
        self.left_over = [*sums, *lie, st.axis_lit[1], st.axis_lit[2]]

    def b_turn2(self):
        self.beat("turn2")
        st = self.st
        self.fly(st.sp, (5.0, {"phi": 77, "theta": 127}), (14.0, {"phi": 79, "theta": 125}))
        self.go(off(*self.left_over), t=0.5)
        self.until_phrase("երկրորդ և երրորդ հարթությունների ընդհանուր ուղղի")
        self.go(st.rest(), st.focus(2, op=False), t=1.0)
        self.until_phrase("Երկրորդից հանում ենք")
        self.go(st.start(2), t=0.4)
        st.trails[2].now()
        self.go(st.t[2].run(), t=4.1)
        s = self.zero_sum(1, r"2-2\cdot 1=0")
        self.go(on(s), t=0.5)
        lie = st.sp.arrow(P, P + 1.5 * np.eye(3)[0], INK, 5, tip=0.26, top=True)
        self.until_phrase("Մնում է")
        self.go(off(st.trails[2]), t=0.4)
        self.go(on(st.axis_lit[0]), lie.grow(), t=0.8)
        self.finish_beat()
        self.left_over = [s, lie, st.axis_lit[0]]

    def b_turn3(self):
        self.beat("turn3")
        st = self.st
        self.fly(st.sp, (5.0, {"phi": 79, "theta": 124}), (13.0, {"phi": 78, "theta": 124}), (23.4, {"phi": 53, "theta": 124}))
        self.go(off(*self.left_over), t=0.5)
        self.until_phrase("առաջին և երկրորդ հարթությունների ընդհանուր ուղղի")
        self.go(st.rest(), st.focus(3, op=False), t=1.0)
        s = self.zero_sum(1, "1-1=0")
        self.until_phrase("Երկրորդից հանում ենք")
        self.go(st.start(3), t=0.4)
        st.trails[3].now()
        self.go(st.t[3].run(), early(s.op, 1.0, 0.46, 0.58), t=5.8)    # 1 - 1 = 0 comes with "both have one z"
        self.until_phrase("Բաժանում ենք մինուս երկուսի")
        self.go(off(s, st.ops[3], st.trails[3]), on(st.by_two), t=0.6)
        self.wait(0.6)
        self.divide(st)
        self.until_phrase("հարթությունը տեղից չի շարժվում")
        self.go({st.p[1].act: 0.0}, t=0.5)
        self.go(pulse(st.p[1].act), t=1.2)
        self.finish_beat()

    def b_turn4(self):
        self.beat("turn4")
        st = self.st
        self.go(off(st.by_two), st.focus(4, op=False), t=0.7)
        self.until_phrase("Դրանից հանում ենք երկրորդը")
        self.go(st.start(4), t=0.35)
        st.trails[4].now()
        self.go(st.t[4].run(), t=2.9)
        self.fly(st.sp, (13.0, {"phi": 57, "theta": 132}))             # a slow drift while the two planes are explained
        self.go(off(st.trails[4], st.ops[4], st.cards[0]), {st.rows[0].close_by: 1.0, st.p[0].act: 0.0}, t=0.7)
        self.until_phrase("նույն ուղղի շուրջն էր")
        self.go(pulse(st.glow[3].op, 0.55), t=1.6)
        self.until_phrase("առաջին հարթությունը տեղում էր")
        self.go(pulse(st.p[0].act), t=1.6)
        self.until_phrase("երկրորդը պտտվեց")
        self.go(pulse(st.p[1].act), pulse(st.glow[3].op, 0.55), t=1.8)
        self.finish_beat()

    def b_read_off(self):
        self.beat("read_off")
        st = self.st
        self.fly(st.sp, (8.0, {"phi": 63, "theta": 119}), (18.5, {"phi": 62, "theta": 124}))
        self.go(st.bright(), on(st.walls[2]), t=0.9)
        self.until_phrase("իգրեկը՝ մինուս մեկ")
        self.go(on(st.walls[1]), t=0.6)
        self.until_phrase("զետը՝ երկու")
        self.go(on(st.walls[0]), t=0.6)
        self.until_phrase("Տեղադրենք սկզբնական հավասարումներում")
        old = [self.keep(Row(lambda r=r: np.array(r, float), (X0 + 0.5, y, 0), c))
               for r, y, c in zip(((0, 1, 1, 1), (2, -1, 1, 9), (1, -1, -1, 2)), YS, COLORS)]
        sums = [self.new(VGroup(tex(s, 36), check(size=36)).arrange(RIGHT, buff=0.25).move_to(under(y), aligned_edge=LEFT))
                for s, y in zip(("-1+2=1", "6+1+2=9", "3+1-2=2"), YS)]
        self.dissolve(off(*st.rows), on(*old), t=0.85)
        for s in sums:
            self.go(on(s), t=0.4)
            self.wait(0.5)
        ways = colored([("R_1", BLUE), ("-", INK), ("R_2", ORANGE), (r"\;\;\rightleftarrows\;\;", INK), ("R_1", BLUE), ("+", INK),
                        ("R_2", ORANGE)], 40)
        way = self.new(ways.move_to((PANEL, -2.62, 0)))
        self.until_phrase("յուրաքանչյուր քայլը կարելի է հետ անել")
        self.go(on(way), t=0.6)
        words = label(W["same_points"], 28).move_to((0.35, -3.47, 0))
        sentence = self.new(words, around(words, 0.16, radius=0.1))
        self.until_phrase("Հին և նոր համակարգերին")
        self.go(on(sentence), t=0.7)
        self.until_phrase("այս մեկ կետը")
        self.go(self.ripple(st.sp, P), t=1.1)
        self.finish_beat()

    # ================================================================ the slip

    def b_slip_ask(self):
        self.beat("slip_ask")
        self.leave()
        fl = self.fl = Flat(self)
        self.s, self.u, self.v = Turn(), Turn(), Turn()                # both at once; then line 2 alone, line 1 alone
        cs, cu = even(L1[:2], L2[:2], 1.0), even(L2[:2], L1[:2], 1.0)
        cv = even(L1[:2], (0.0, 2.0), 1.0)
        self.open = ValueTracker(1.0)                                  # 1 -> 0 opens the scissors again
        both = lambda: self.open.get_value()                           # noqa: E731
        self.r1 = lambda: L1 + (cs(self.s.s()) * both()) * L2 + cv(self.v.s()) * np.array([0.0, 2, 6])
        self.r2 = lambda: L2 + (cu(self.s.s()) * both() if self.u.u.get_value() <= 0 else cu(self.u.s())) * L1
        self.l1, self.l2 = fl.line(self.r1, BLUE), fl.line(self.r2, ORANGE)
        self.ts = [fl.trail(lambda s: L1 + cs(s) * L2, self.s, BLUE), fl.trail(lambda s: L2 + cu(s) * L1, self.s, ORANGE)]
        self.tu = fl.trail(lambda s: L2 + cu(s) * L1, self.u, ORANGE)
        self.tv = fl.trail(lambda s: L1 + cv(s) * np.array([0.0, 2, 6]), self.v, BLUE)
        # the rows stay the old ones until the steps are taken one after the other
        self.two = TwoRows(self, lambda: L1 + cv(self.v.s()) * np.array([0.0, 2, 6]), lambda: L2 + cu(self.u.s()) * L1)
        self.dot2 = fl.dot(POINT)
        head = self.new(label(W["slip"], 38).move_to((PANEL, 3.25, 0)))
        self.arrive(on(head), fl.ops(), t=1.1)
        self.until_phrase("Վերադառնանք մեր երկու ուղղին")
        self.go(on(self.l1, self.l2, self.dot2), self.two.ops(0), self.two.ops(1), t=0.8)

        # the new rows on the right, each fed by an arrow from an old row
        x_new = 6.2
        self.new_rows = [self.new(tex("2y=6", 40, c).move_to((x_new, y + 0.1, 0))) for y, c in zip(YS, COLORS[:2])]
        ends = ((4.92, YS[1] + 0.24), (5.42, YS[0] + 0.0)), ((4.92, YS[0] + 0.02), (5.42, YS[1] + 0.26))
        self.arrows = [self.new(Arrow((*a, 0), (*b, 0), color=INK, buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.13))
                       for a, b in ends]
        ops = [self.new(op_tex([("R_1", BLUE), ("+", INK), ("R_2", ORANGE)], YS[0])),
               self.new(op_tex([("R_2", ORANGE), ("+", INK), ("R_1", BLUE)], YS[1]))]
        self.until_phrase("առաջինին գումարենք հին երկրորդը")
        self.go(on(self.arrows[0], ops[0]), t=0.7)
        self.until_phrase("երկրորդին՝ հին առաջինը")
        self.go(on(self.arrows[1], ops[1]), t=0.7)
        self.until_phrase("երկու իգրեկ հավասար է վեցի")
        self.go(on(self.new_rows[0]), t=0.6)
        self.go(on(self.new_rows[1]), t=0.6)
        ask = self.new(fit(label(W["same_solutions"], 34), 6.0).move_to((PANEL, -1.35, 0)))
        self.until_phrase("Արդյո՞ք լուծումները")
        self.go(on(ask), self.ripple(fl.sp, (*POINT, 0)), t=0.8)
        self.pause = self.new(pause_sign(W["pause"]).move_to((LEFT_X, CAP_Y, 0)))
        self.until_phrase("Դադար տվեք")
        self.go(on(self.pause), t=0.5)
        self.think(self.pause, 5.0)
        self.left_over, self.head, self.slip_ops = [ask], head, ops

    def b_slip_why(self):
        self.beat("slip_why")
        fl, two = self.fl, self.two
        self.go(off(self.pause, *self.left_over), t=0.4)
        self.until_phrase("պտտվեցին իրար ընդառաջ")
        for t in self.ts:
            t.now()
        self.go({self.l1.act: 1.0, self.l2.act: 1.0}, t=0.3)
        self.go(self.s.run(), t=2.9)
        self.go(off(*self.ts), {self.l1.act: 0.0, self.l2.act: 0.0}, t=0.4)
        fine = self.new(check(fl.at(2, 3) + np.array([0.0, 0.5, 0]), 46))
        self.until_phrase("դեռ լուծում է")
        self.go(on(fine), self.ripple(fl.sp, (*POINT, 0)), t=0.8)
        lit = fl.line((0, 1, 3), INK, width=5, glow=0.8)
        self.until_phrase("այս ուղղի ցանկացած կետ")
        self.go(lit.grow(), t=1.2)
        extra = [square(fl.sp, (x, 3, 0), 0.12) for x in (0, 1, 3, 4, 5)]
        y0 = -1.3
        new_ok = self.new(tex(r"2\cdot 3=6", 40).move_to((PANEL - 1.8, y0, 0)), check((PANEL - 0.7, y0, 0)))   # the new rows
        old_no = self.new(tex(r"0+3=3\ne 5", 40).move_to((PANEL + 1.2, y0, 0)), cross((PANEL + 2.75, y0, 0)))  # the old row 1
        which = self.new(plated(tex(r"(0,\,3)", 34)).move_to(fl.at(0, 3) + np.array([0.55, 0.42, 0])))
        self.until_phrase("այս մեկը")
        self.go(on(extra[0], which), t=0.5)
        self.go(on(new_ok), t=0.4)
        self.go(on(old_no), t=0.4)
        self.until_phrase("Ավելորդ լուծումներ հայտնվեցին")
        for q in extra[1:]:
            self.go(on(q), t=0.22)
        y_f = (YS[1] - 0.2, YS[0] + 0.48)
        same = self.new(box(5.5, 6.86, *y_f, radius=0.12))
        no_back = self.new(Arrow((6.1, -0.4, 0), (4.2, -0.4, 0), color=INK, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.15),
                           cross((5.2, -0.4, 0), 0.2, 7))
        self.until_phrase("նույն գումարն է")
        self.go(on(same), t=0.5)
        self.until_phrase("հին տողերը չենք վերականգնի")
        self.go(off(new_ok, old_no), on(no_back), t=0.6)

        # the rule: the row that is added stays as it is
        self.until_phrase("այն տողը, որի բազմապատիկը")
        starts = self.new(*[box(X0 - 0.06, 4.95, y - 0.22, y + 0.48, radius=0.1) for y in YS[:2]])
        self.go(off(same, no_back), pulse(starts.op), t=1.6)
        keep = self.new(box(X0 - 0.06, 4.95, YS[0] - 0.22, YS[0] + 0.48, radius=0.1))
        self.until_phrase("այդ քայլում մնում է անփոփոխ")
        self.go(off(self.arrows[0], self.new_rows[0], self.slip_ops[0]), on(keep), t=0.7)
        self.until_phrase("Եթե քայլերն անենք")
        self.go(off(*extra, which, lit, fine, *self.arrows, *self.new_rows, *self.slip_ops), t=0.3)
        self.go({self.open: 0.0}, t=0.7)
        op_u = self.keep(Operation("R_2", "+", lambda: self.c_u(), "R_1", under(YS[1]), (ORANGE, BLUE)))
        op_v = self.keep(Operation("R_1", "+", lambda: self.c_v(), "R_2", under(YS[0]), (BLUE, ORANGE)))
        self.tu.now()
        self.go(on(op_u, two.cards[1]), {self.l2.act: 1.0}, t=0.3)
        self.go(self.u.run(), t=1.8)
        self.until_phrase("արդեն նոր երկրորդը")
        self.tv.now()
        keep2 = self.new(box(X0 - 0.06, 4.95, YS[1] - 0.22, YS[1] + 0.48, radius=0.1))
        self.go(off(keep, self.tu, op_u, two.cards[1]), on(keep2, op_v, two.cards[0]), {self.l2.act: 0.0, self.l1.act: 1.0}, t=0.5)
        self.go(self.v.run(), t=2.9)
        self.go(off(self.tv, keep2), {self.l1.act: 0.0}, t=0.4)
        self.until_phrase("միայն մեր կետում")
        self.go(self.ripple(fl.sp, (*POINT, 0)), t=1.0)
        self.finish_beat()

    def c_u(self):
        return even(L2[:2], L1[:2], 1.0)(self.u.s())

    def c_v(self):
        return even(L1[:2], (0.0, 2.0), 1.0)(self.v.s())

    # ================================================================ two systems

    def b_parallel(self):
        self.beat("parallel")
        if hasattr(self, "fl"):                                        # "not always one point": said over the old point
            self.go(self.ripple(self.fl.sp, (*POINT, 0), 7), t=1.3)
        self.leave()
        # all three planes 45-65 degrees from edge-on at the start and again for the slide; in between the camera glides, and
        # each turning plane passes edge-on once in the middle of its 90-120 degree turn
        view = {"phi": 66, "theta": -16}
        A, B = self.A, self.B = System(self, -3.55, 4, view), System(self, 3.55, 3, view)
        split = self.new(Line((0, 3.6, 0), (0, -2.9, 0), color=MUTED, stroke_width=2))
        self.until_phrase("Ահա երկու համակարգ")
        self.arrive(on(split, A.box, B.box), A.ops(0), B.ops(0), t=1.0)
        for s in (A, B):
            self.fly(s.sp, (7.0, {"theta": -18}), (15.0, {"theta": -40}))
        for i in (1, 2):
            self.go(A.ops(i), B.ops(i), t=0.4)
        for i in range(3):
            for s in (A, B):
                s.p[i].op.set_value(1.0)
                s.p[i].grown.set_value(0.0)
            self.go({A.p[i].grown: 1.0, B.p[i].grown: 1.0}, t=0.7)
        ends = [self.new(box(r.at[0] + 3 * r.step + 0.43, r.at[0] + 3 * r.step + 0.78,s.rows_y[2] - 0.14, s.rows_y[2] + 0.36))
                for s, r in ((A, A.rows[2]), (B, B.rows[2]))]
        self.until_phrase("չորս")
        self.go(on(ends[0]), t=0.35)
        self.until_phrase("երեք։")
        self.go(on(ends[1]), t=0.35)

        # the same two operations in both pictures, one after the other
        y_op = -3.45
        op_a = self.keep(Operation("R_2", "-", lambda: A.c_a(A.a.s()), "R_1", (-0.85, y_op, 0), (ORANGE, BLUE)))
        op_b = self.keep(Operation("R_3", "-", lambda: A.c_b(A.b.s()), "R_1", (-0.85, y_op, 0), (RED, BLUE)))
        lit = {}
        for s in (A, B):
            s.h12.op.set_value(1.0)
            s.h12.grown.set_value(0.0)
            s.t2.now()
            lit.update({s.h12.grown: 1.0, s.p[1].act: 1.0, s.p[2].op: 0.25})
        self.until_phrase("երկրորդից հանում ենք առաջինի կրկնապատիկը")
        self.go(lit, off(*ends), on(op_a), t=0.6)
        self.go(A.a.run(), B.a.run(), t=2.7)
        lit = {}
        for s in (A, B):
            s.h13.op.set_value(1.0)
            s.h13.grown.set_value(0.0)
            s.t3.now()
            lit.update({s.h13.grown: 1.0, s.h12.op: 0.0, s.t2.op: 0.0, s.p[1].act: 0.0, s.p[2].act: 1.0, s.p[2].op: 1.0, s.p[1].op: 0.25})
        self.go(lit, off(op_a), on(op_b), t=0.6)
        self.go(A.b.run(), B.b.run(), t=3.0)
        rest = {}
        for s in (A, B):
            rest.update({s.h13.op: 0.0, s.t3.op: 0.0, s.p[2].act: 0.0, s.p[1].op: 1.0})
        self.go(rest, off(op_b), t=0.6)
        same = []
        for s in (A, B):
            r = s.rows[1]
            for y in s.rows_y[1:]:
                same.append(box(r.span(1, 3)[0] + 0.12, r.at[0] + 3 * r.step + 0.08, y - 0.17, y + 0.35))
        left_sides = self.new(*same)
        self.until_phrase("դառնում են նույնը")
        self.go(on(left_sides), t=0.6)
        self.until_phrase("Տարբերվում է միայն")
        self.go(off(left_sides), t=0.4)
        self.until_phrase("մեկ կամ զրո")
        self.go(on(ends[0]), t=0.3)
        self.go(on(ends[1]), t=0.3)
        self.until_phrase("Հիմա երրորդից հանում ենք")
        shown_c = lambda: max(A.c.get_value(), B.c.get_value()) if max(A.c.get_value(), B.c.get_value()) < 1 else 1.0  # noqa: E731
        self.op_run = self.keep(Operation("R_3", "-", shown_c, "R_2", (-0.85, y_op, 0), (RED, ORANGE)))
        self.go(off(*ends), on(self.op_run), {A.p[0].op: 0.2, B.p[0].op: 0.2}, t=0.7)
        self.finish_beat()

    def b_run_away(self):
        self.beat("run_away")
        A, B, sp = self.A, self.B, self.A.sp
        A.fine()
        B.fine()
        self.go(B.dim(0.22), {B.p[0].op: 0.1}, t=0.7)
        n = np.array([0, 1, -1]) / np.sqrt(2)
        foot = np.array([-0.4, 0.75, 0.75])                            # a point of plane 2
        gap = lambda: 1 / (3 * np.sqrt(2) * max(1 - A.c.get_value(), 1e-9))  # noqa: E731
        tip = lambda: foot + min(gap(), 2.35) * n                      # noqa: E731  (the plane leaves the box, the arrow stays in)
        arrows = [sp.arrow(foot, tip, INK, 4, tip=0.2, top=True), sp.arrow(tip, foot, INK, 4, tip=0.2, top=True)]
        words = self.new(label(W["distance"], 26).move_to((-4.55, -3.45, 0)))
        num = self.keep(Number(gap, (words.get_right()[0] + 0.12, -3.56), 38, 2))
        self.until_phrase("հարթությունները զուգահեռ են")
        self.go(pulse(A.p[1].act), t=1.0)
        self.go(pulse(A.p[2].act), t=1.0)
        self.go(on(*arrows, words, num), t=0.6)
        self.until_phrase("սահում է")
        self.go({A.p[2].act: 1.0}, t=0.3)
        self.go({A.c: 0.5}, t=2.4)
        self.until_phrase("հեռանում է ավելի ու ավելի")
        self.go({A.c: 0.9}, t=2.5)
        gone = self.new(fit(label(W["outside"], 26), 6.0).move_to((-3.55, -2.95, 0)))
        self.until_phrase("տեսադաշտից դուրս է")
        self.go({A.c: 0.99}, on(gone), t=2.0)
        self.until_phrase("ճիշտ մեկ է")
        self.wait(0.6)
        A.c.set_value(1.0)                                             # a click: no plane, no distance, 0 = 1
        for m in (*arrows, words, num):
            m.op.set_value(0.0)
        r = A.rows[2]
        verdict_box = self.new(box(r.at[0] + 3 * r.step - 0.3, r.at[0] + 3 * r.step + 0.8, A.rows_y[2] - 0.16, A.rows_y[2] + 0.38))
        self.go(off(gone), {A.p[2].act: 0.0}, on(verdict_box), t=0.4)
        spots = self.spots = [np.array(q, float) for q in ((0, 0, 2.1), (0.5, 2.0, 1.0), (-0.8, -0.5, 0.2), (1.0, 1.2, -0.9))]
        pts = [square(sp, q, 0.11) for q in spots]
        bad = [self.new(cross(sp.at(q) + np.array([0.3, 0.16, 0]), 0.1, 4.5)) for q in spots]
        self.until_phrase("ոչ մի կետ չի բավարարում")
        for q, b in zip(pts, bad):
            self.go(on(q, b), t=0.4)
        none = self.verdict = self.new(label(W["none"], 32).move_to((-3.55, -3.1, 0)))
        self.until_phrase("Համակարգը լուծում չունի")
        self.go(on(none), t=0.6)
        self.finish_beat()
        self.left_over = [*pts, *bad, verdict_box]

    def b_stays(self):
        self.beat("stays")
        A, B, sp = self.A, self.B, self.B.sp
        self.go(off(*self.left_over), A.dim(0.22), {A.p[0].op: 0.1, self.verdict.op: 0.45}, B.dim(1.0),
                {B.p[0].op: 0.2, B.p[2].op: 0.0}, off(self.op_run), t=0.8)
        corner = np.array([2.5, 2.5, 2.5])
        tag2, tag3 = [sp.tag(MathTex(f"R_{i + 1}", font_size=34, color=COLORS[i]), corner, direction=RIGHT, buff=b)
                      for i, b in ((1, 0.14), (2, 0.66))]
        self.until_phrase("նույն հարթությունն են")
        self.go(on(tag2, tag3), t=0.6)
        op = self.keep(Operation("R_3", "-", B.c.get_value, "R_2", (-0.85, -3.45, 0), (RED, ORANGE)))
        self.until_phrase("երրորդը տեղից չի շարժվում")
        self.go(on(op), t=0.3)
        self.go({B.c: 0.99}, t=2.0)
        self.until_phrase("Երբ ցեն մեկ է")
        self.wait(0.7)
        B.c.set_value(1.0)
        r = B.rows[2]
        zero = self.new(box(r.at[0] + 3 * r.step - 0.3, r.at[0] + 3 * r.step + 0.8, B.rows_y[2] - 0.16, B.rows_y[2] + 0.38))
        self.go(off(tag3), on(zero), t=0.8)
        pts = [square(sp, q, 0.11) for q in self.spots]
        good = [self.new(check(sp.at(q) + np.array([0.32, 0.18, 0]), 30)) for q in self.spots]
        self.until_phrase("բավարարում է ցանկացած կետ")
        for q, g in zip(pts, good):
            self.go(on(q, g), t=0.4)
        self.until_phrase("Մնում են երկու հարթություն")
        self.go(off(*pts, *good, zero, op), {**B.ops(2, 0.35), B.p[0].op: 1.0}, t=0.8)
        B.h12.op.set_value(1.0)
        B.h12.grown.set_value(0.0)
        self.until_phrase("հատվում են ուղղով")
        self.go({B.h12.grown: 1.0}, t=0.9)
        y = -3.0
        steps = colored([("y=z", ORANGE), ("=a", INK), (r"\quad", INK), ("x-a+2a=1", BLUE), (r"\quad", INK), ("x=1-a", INK)], 36)
        fit(steps, 6.2).move_to((3.55, y, 0))
        s = [self.new(steps[0]), self.new(steps[1]), self.new(steps[3]), self.new(steps[5])]
        self.until_phrase("իգրեկը հավասար է զետին")
        self.go(on(s[0]), pulse(B.p[1].act), t=0.9)
        self.until_phrase("նշանակենք ա")
        self.go(on(s[1]), t=0.5)
        self.until_phrase("առաջինից ստանում ենք")
        self.go(on(s[2]), pulse(B.p[0].act), t=0.9)
        self.until_phrase("իքսը մեկ հանած ա է")
        self.go(on(s[3]), t=0.6)
        a = ValueTracker(0.5)
        at = lambda: np.array([1 - a.get_value(), a.get_value(), a.get_value()])  # noqa: E731
        walker = square(sp, at, 0.13)
        names = [sp.tag(plated(tex(t, 30)), q, direction=UP + 1.2 * RIGHT, buff=0.18) for t, q in ((r"(1,\,0,\,0)", (1, 0, 0)), (r"(0,\,1,\,1)", (0, 1, 1)))]
        self.allow_overlap(*names)
        many = self.new(label(W["many"], 32).move_to((3.55, -3.55, 0)))
        self.until_phrase("ցանկացած թիվ")
        self.go(on(walker), t=0.25)
        stay = [square(sp, q, 0.07) for q in ((1, 0, 0), (0, 1, 1))]   # the two named points stay marked
        self.go({a: 0.0}, on(names[0], stay[0]), t=0.7)
        self.go({a: 1.0}, on(names[1], stay[1]), t=0.9)
        self.go({a: 2.0}, on(many), t=0.9)
        self.go({a: -0.7}, t=1.15)
        self.finish_beat()

    # ================================================================ takeaway

    def b_takeaway(self):
        self.beat("takeaway")
        self.leave()
        x_text, x_pic, size = -3.3, -5.05, 24                          # the largest size at which every line fits
        def two_lines(words, y):
            return self.new(*[left_at(label(w, size), x_text, y + dy) for w, dy in zip(words, (0.23, -0.23))])
        ys = (2.4, 0.85, -0.42, -1.65, -2.9)
        edges = (1.55, 0.2, -1.05, -2.2, -3.65)                        # the card's lower edge after each line
        frame = self.keep(GrowingCard(-6.75, 6.75, 3.45, edges[0]))
        # 1: a small flat picture and a small box, both turning
        fl = Flat(self, xr=(-1, 5), yr=(-1, 5), unit=0.2, middle=(-5.8, ys[0]), numbers=False, size=8)
        t2, t3 = Turn(), Turn()
        c = even(L2[:2], L1[:2], 1.0)
        a = fl.line(L1, BLUE, 3.5, 0.12)                               # a wide glow has square ends that show at this size
        b = fl.line(lambda: L2 + c(t2.s()) * L1, ORANGE, 3.5, 0.15)
        d = fl.sp.dot((*POINT, 0), INK, 0.07, glow=0.8, top=True)
        small = self.space(origin=P, unit=0.25, box=2.0, phi=78, theta=124, persp=0.03, sx=-4.2, sy=ys[0], pool=300)
        q1 = small.plane((0, 1, 1, 1), BLUE)
        q2 = small.plane(lambda: YZ - c3(t3.s()) * R1, ORANGE)
        h = small.hinge(q1, q2, width=4, start=P)
        one = two_lines(W["take_turn"], ys[0])
        self.until_phrase("Երբ մի հավասարմանը գումարում ենք")
        self.arrive(on(frame, one, a, b, d, fl.axes[0], fl.axes[1]), t=1.1)
        self.until_phrase("ուղիղը պտտվում է")
        self.go(t2.run(), t=2.2)
        self.go(on(q1, q2, h), t=0.5)
        self.until_phrase("հարթությունը՝ ընդհանուր")
        self.go(t3.run(), t=2.6)

        # 2: a line and the axis it is parallel to
        g = Flat(self, xr=(-1, 5), yr=(-1, 3), unit=0.26, middle=(x_pic, ys[1]), numbers=False, size=8)
        par = [g.line((0, 1, 2), ORANGE, 3.5, 0.15),chevron(g.sp, (3.4, 2, 0), RIGHT, 0.15, width=3.5), chevron(g.sp, (3.4, 0, 0), RIGHT, 0.15, width=3.5)]
        two = self.new(left_at(label(W["take_gone"], size), x_text, ys[1]))
        self.until_phrase("Տառն անհետացավ")
        self.dissolve({frame.bottom: edges[1]}, on(two, g.axes[0], g.axes[1], *par), t=0.9)   # the card makes room first

        # 3: two rows trade places
        k = ValueTracker(0.0)
        bars = VGroup(*[RoundedRectangle(corner_radius=0.06, width=1.15, height=0.24, stroke_width=0).set_fill(cc, 1) for cc in COLORS[:2]])

        def places(m):
            s = k.get_value()
            for bar, sign in zip(m[:2], (1, -1)):
                bar.move_to((x_pic + 0.5 * sign * np.sin(np.pi * s), ys[2] + 0.22 * sign * np.cos(np.pi * s), 0))
        swap = self.new(*bars)
        swap.add_updater(places)
        three = two_lines(W["take_scale"], ys[2])
        self.until_phrase("Տեղերով փոխելը")
        self.dissolve({frame.bottom: edges[2]}, on(three, swap), t=0.9)
        self.go({k: 1.0}, t=1.3)

        # 4: the two endings
        none = self.new(tex("0=1", 42).move_to((x_pic, ys[3], 0)), left_at(label(W["take_none"], size), x_text, ys[3]))
        extra = self.new(tex("0=0", 42).move_to((1.05, ys[3], 0)), left_at(label(W["take_extra"], size), 2.05, ys[3]))
        self.until_phrase("Զրո հավասար է մեկի")
        self.dissolve({frame.bottom: edges[3]}, on(none), t=0.9)
        self.until_phrase("զրո հավասար է զրոյի")
        self.go(on(extra), t=0.6)

        # 5: there and back
        five_text = left_at(label(W["take_back"], size), x_text, ys[4])
        arrows = VGroup(Arrow((-0.6, 0.13, 0), (0.6, 0.13, 0), color=INK, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.2),
                        Arrow((0.6, -0.13, 0), (-0.6, -0.13, 0), color=INK, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.2))
        five = self.new(arrows.move_to((x_pic, ys[4], 0)), five_text)
        around5 = self.new(box(-6.5, 6.55, ys[4] - 0.42, ys[4] + 0.42, radius=0.12))
        self.until_phrase("յուրաքանչյուր քայլը կարելի է հետ անել")
        self.dissolve({frame.bottom: edges[4]}, on(five), t=0.9)
        self.wait(0.4)
        self.go(on(around5), t=0.6)
        self.finish_beat()
        self.wait(1.0)

    # ================================================================ the task

    def b_task_ask(self):
        self.beat("task_ask")
        self.leave()
        self.ta, self.tb, self.third = Turn(), Turn(), False
        m1, m2 = np.array([1.0, -1, 1]), np.array([2.0, 1, 8])
        ca, cb = even(m2[:2], -m1[:2], 2.0), even(m1[:2], (0.0, 1.0), 1.0)
        self.m2, self.m1 = (lambda: m2 - ca(self.ta.s()) * m1), (lambda: m1 + cb(self.tb.s()) * np.array([0.0, 1, 2]))
        fl = self.fl = Flat(self, xr=(-1, 6), yr=(-2, 5), numbers=False)     # no numbers: the picture would give the answer
        self.l1, self.l2 = fl.line(self.m1, BLUE), fl.line(self.m2, ORANGE)
        self.ghosts = [fl.trail(lambda s: m2 - ca(s) * m1, self.ta, ORANGE), fl.trail(lambda s: m1 + cb(s) * np.array([0.0, 1, 2]), self.tb, BLUE)]
        self.two = TwoRows(self, self.m1, lambda: self.m2() / (3 if self.third else 1))
        self.cb = lambda: cb(self.tb.s())
        head = self.new(label(W["your_turn"], 38).move_to((PANEL, 3.25, 0)))
        self.arrive(on(head), fl.ops(), t=1.0)
        self.until_phrase("Իքս հանած իգրեկ")
        self.go(self.two.ops(0), self.l1.grow(), t=0.9)
        self.until_phrase("երկու իքս գումարած իգրեկ")
        self.go(self.two.ops(1), self.l2.grow(), t=0.9)
        flat2 = fl.line((0, 1, 2), ORANGE, width=2.5, glow=0.0)
        self.hole = self.new(op_tex([("R_2", ORANGE), ("+", INK), (r"\,?\,", INK), ("R_1", BLUE)], YS[1]))
        self.until_phrase("ո՞ր բազմապատիկը")
        self.go(on(self.two.cards[1], self.hole), t=0.6)
        self.until_phrase("դառնա հորիզոնական")
        self.go({flat2.op: 0.5}, t=0.6)
        self.xy = self.new(tex(r"x=\,?\qquad y=\,?", 46).move_to((PANEL - 0.4, -1.4, 0)))
        self.until_phrase("լուծեք համակարգը մինչև վերջ")
        self.go(on(self.xy), t=0.6)
        self.pause = self.new(pause_sign(W["pause"]).move_to((LEFT_X, CAP_Y, 0)))
        self.until_phrase("Դադար տվեք")
        self.go(on(self.pause), t=0.5)
        self.think(self.pause, 6.0)
        self.flat2 = flat2

    def b_task_answer(self):
        self.beat("task_answer")
        two, fl = self.two, self.fl
        r = two.rows[1]
        mark = self.new(box(*(np.array(r.span(0, 2)) + (0.14, 0.1)), YS[1] - 0.2, YS[1] + 0.46, dashed=True))
        self.go(off(self.pause, self.xy), t=0.5)
        self.until_phrase("իքս չկա")
        self.go(on(mark), t=0.6)
        op_a = self.new(op_tex([("R_2", ORANGE), ("+", INK), (r"(-2)\,", INK), ("R_1", BLUE)], YS[1]))    # as the voice says it
        self.until_phrase("բազմապատկած մինուս երկուսով")
        self.go(off(self.hole, mark), on(op_a), {self.l2.act: 1.0}, t=0.5)
        self.ghosts[0].now()
        self.go(self.ta.run(), t=2.8)
        by3 = self.new(op_tex([("R_2", ORANGE), (r":3", INK)], YS[1]))
        self.until_phrase("երեք իգրեկ հավասար է վեցի")
        self.go(off(self.ghosts[0], self.flat2), {self.l2.act: 0.0}, t=0.5)
        self.until_phrase("իգրեկը հավասար է երկուսի")
        self.go(off(op_a), on(by3), t=0.3)
        self.go(off(r), t=0.25)
        self.third = True
        self.go(on(r), t=0.3)
        op_b = self.keep(Operation("R_1", "+", self.cb, "R_2", under(YS[0]), (BLUE, ORANGE)))
        self.until_phrase("Այս նոր երկրորդ հավասարումը")
        self.go(off(by3, two.cards[1]), on(two.cards[0], op_b), {self.l1.act: 1.0}, t=0.6)
        self.until_phrase("գումարում ենք առաջինին")
        self.ghosts[1].now()
        self.go(self.tb.run(), t=2.0)
        right = self.new(tex("1+2=3", 32).move_to((5.35, YS[0] - 0.5, 0)))
        self.until_phrase("Իգրեկը կրճատվում է")
        self.go(off(self.ghosts[1]), on(right), {self.l1.act: 0.0}, t=0.5)
        dot = fl.dot((3, 2))
        nums = self.new(*[plated(tex(str(v), 28).move_to(p)) for v, p in ((3, fl.at(3, 0) + 0.28 * DOWN), (2, fl.at(0, 2) + 0.26 * LEFT))])
        self.allow_overlap(nums)
        name = self.new(tex(r"(3,\,2)", 36).move_to(fl.at(3, 2) + np.array([0.68, 0.4, 0])))
        self.until_phrase("իքսը երեք է")
        self.go(on(dot, nums, name), {two.rows[0].close_by: 1.0}, self.ripple(fl.sp, (3, 2, 0)), t=0.7)
        sums = []                                                    # in the given equations, so with their left sides
        for y, c, left, s in ((-1.35, BLUE, "x-y:", "3-2=1"), (-2.1, ORANGE, "2x+y:", r"2\cdot 3+2=8")):
            words = VGroup(tex(left, 40, c).move_to((X0 + 1.75, y, 0), aligned_edge=RIGHT), left_at(tex(s, 40), X0 + 2.1, y))
            sums.append(self.new(words, check((X0 + 4.9, y, 0))))
        self.go(off(op_b, right, two.cards[0]), t=0.25)
        for s in sums:
            self.go(on(s), t=0.35)
        self.finish_beat()
        self.wait(1.5)

    # ================================================================ the question to take home

    def b_closing(self):
        self.beat("closing")
        self.leave()
        sp = self.space(origin=(0.5, 0.5, 0.5), unit=1.02, box=2.0, phi=64, theta=-18, persp=0.04, sx=LEFT_X, sy=0.3)
        frame = sp.frame()
        axes, names = sp.axes(1.7, at=(0, 0, 0), size=36, color=INK)   # so long that the name y is clear of the white line
        n1, n2 = (1, 1, 1, 2), (1, 0, 1, 1)
        p1, p2 = sp.plane(n1, BLUE, opacity=0.40), sp.plane(n2, ORANGE, opacity=0.22)
        two = TwoRows(self, lambda: np.array(n1, float), lambda: np.array(n2, float))
        head = self.new(fit(label(W["home"], 32), 6.0).move_to((PANEL, 3.2, 0)))
        comments = self.new(fit(label(W["comments"], 28), 6.0).move_to((PANEL, -1.4, 0)))
        self.fly(sp, (22.0, {"theta": -30, "phi": 66}))
        self.arrive(on(head, frame), t=1.1)
        self.until_phrase("պատասխանը գրեք մեկնաբանություններում")
        self.go(on(comments), t=0.6)
        self.until_phrase("Առաջին հավասարումն է")
        p1.op.set_value(1.0)
        p1.grown.set_value(0.0)
        self.go(two.ops(0), {p1.grown: 1.0}, t=1.1)
        self.until_phrase("երկրորդը՝ իքս")
        p2.op.set_value(1.0)
        p2.grown.set_value(0.0)
        self.go(two.ops(1), {p2.grown: 1.0}, t=1.1)
        h = sp.hinge(p1, p2, width=6, start=(0.5, 1, 0.5))
        ask = self.new(op_tex([("R_2", ORANGE), ("+", INK), (r"\,?\,", INK), ("R_1", BLUE)], YS[1]))
        self.until_phrase("ո՞ր բազմապատիկը")
        h.op.set_value(1.0)
        h.grown.set_value(0.0)
        self.go(on(ask, two.cards[1]), {h.grown: 1.0}, t=0.9)
        o = [sp.dot((0, 0, 0), INK, 0.085, top=True), circle(sp, (0, 0, 0), 0.24)]
        o_name = sp.tag(tex("O", 38), (0, 0, 0), direction=DOWN + 0.4 * LEFT, buff=0.24)
        self.allow_overlap(o_name, *names)                             # they stand on the see-through planes
        credit =self.new(fit(label(W["credit"], 22, MUTED)).move_to((0, -3.62, 0)))
        self.until_phrase("անցնի սկզբնակետով")
        self.go(on(*o, o_name, *axes, *names), t=0.7)
        self.go(self.ripple(sp, (0, 0, 0)), on(credit), t=0.9)
        self.finish_beat()
        self.wait(2.0)
