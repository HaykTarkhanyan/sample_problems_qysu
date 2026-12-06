"""Narrated video 3 of the discrete counting series (plan: discrete/videos/PLAN.md, DECISIONS #42): x1+x2+x3 = 40 with
4 <= x1 <= 15, 9 <= x2 <= 18, 5 <= x3 <= 16 (Practice 7 #12 of the site), 55 solutions. Every solution is a dot of the
triangle of stars-and-bars solutions; a warm-up with a real 3-dot overlap (x1 <= 1, x2 <= 2 on the 28-dot triangle);
the shift of the lower bounds; 276 dots; each broken cap cuts a corner (66, 91, 66); 53 against the 55 counted row by
row, the two dots cut twice; inclusion-exclusion; a second road (z_i = cap - x_i, C(11,2)); find-the-slip; the recipe;
the final task, Galileo's dice (27 against 25). Two predict cards plus the final one.

Steps (from animations/). No voice yet (owner, Q5): a silent draft.
    uv run python tools/non_essential/draft_narration.py narration/bounded_solutions.hy.json
    uv run python tools/non_essential/check_anchors.py scenes/bounded_solutions_narrated.py narration/bounded_solutions.hy.json
    NARRATION_DRAFT=1 uv run python tools/render_check.py scenes/bounded_solutions_narrated.py BoundedSolutionsNarrated
Length follows the narration, about 10-11 min with the rings.
"""
import sys
from itertools import product
from math import comb
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Circle, Circumscribe, Create, FadeIn, FadeOut, Indicate, LaggedStart, VGroup,
)

from _analysis import line  # noqa: E402
from _discrete import (  # noqa: E402
    BLUE, INK, MUTED, ORANGE, RED, DiscreteNarrated, DotTriangle, fit, label, numbered, predict_card, right_mark,
    star_row, takeaway_card, tex, title,
)
from narration import soft_wiggle  # noqa: E402

LO, HI, TOTAL = (4, 9, 5), (15, 18, 16), 40
REST = TOTAL - sum(LO)                                   # 22
CAPS = tuple(h - l for h, l in zip(HI, LO))              # (11, 9, 11)
TRI = [(a, b, REST - a - b) for a in range(REST + 1) for b in range(REST + 1 - a)]
BAD = [{y for y in TRI if y[i] > CAPS[i]} for i in range(3)]
GOOD = [y for y in TRI if all(y[i] <= CAPS[i] for i in range(3))]
assert (REST, CAPS, len(TRI), [len(b) for b in BAD], len(GOOD)) == (22, (11, 9, 11), 276, [66, 91, 66], 55)
assert sorted(BAD[0] & BAD[1]) == [(12, 10, 0)] and sorted(BAD[1] & BAD[2]) == [(0, 10, 12)] and not BAD[0] & BAD[2]
assert sum(HI) - TOTAL == 9 and comb(11, 2) == 55 and comb(15, 2) == 105 and comb(42, 2) == 861
DICE = {t: sum(1 for d in product(range(1, 7), repeat=3) if sum(d) == t) for t in (9, 10)}
assert DICE == {9: 25, 10: 27} and comb(9, 2) - 3 * comb(3, 2) == 27 and comb(8, 2) - 3 == 25
PANEL_X = 3.4


def c3(y, size=30, color=INK, name=None):
    s = rf"({y[0]},{y[1]},{y[2]})"
    return tex(s if name is None else name + "=" + s, size, color)


class BoundedSolutionsNarrated(DiscreteNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "bounded_solutions"

    def right(self, mob, y):
        fit(mob, 6.4)
        mob.move_to([PANEL_X, y, 0])
        if mob.get_right()[0] > 6.85:
            mob.shift(LEFT * (mob.get_right()[0] - 6.85))
        return mob

    def corner_names(self, t, names, size=28):
        return VGroup(tex(names[0], size, MUTED).next_to(t.corner(0), UP, buff=0.15),
                      tex(names[1], size, MUTED).next_to(t.corner(1), DOWN + LEFT, buff=0.1),
                      tex(names[2], size, MUTED).next_to(t.corner(2), DOWN + RIGHT, buff=0.1))

    def construct(self):
        self.head = title("Եզրերով լուծումներ և կցում-արտաքսում")
        self.add(self.head)
        self.hook()
        self.fade_all(keep=[self.head])
        self.recall()
        self.warmup()
        self.fade_all(keep=[self.head])
        self.shift()
        self.big_triangle()
        self.corners()
        self.subtract()
        self.overlap()
        self.formula()
        self.flip()
        self.fade_all(keep=[self.head])
        self.mistakes()
        self.fade_all(keep=[self.head])
        self.method()
        self.fade_all(keep=[self.head])
        self.takeaway()
        self.fade_all(keep=[self.head])
        self.final_task()

    # beat hook: the system; the triangle of dots starts to appear
    def hook(self):
        self.beat("hook")
        s1 = tex(r"x_1+x_2+x_3=40", 46)
        s2 = tex(r"4\le x_1\le 15,\quad 9\le x_2\le 18,\quad 5\le x_3\le 16", 38)
        sysm = VGroup(s1, s2).arrange(DOWN, buff=0.3).move_to([0, 1.6, 0])
        self.play(FadeIn(s1), run_time=0.8)
        self.until_phrase("և յուրաքանչյուր փոփոխական ունի")     # the draft showed s1 alone for 9 s
        self.play(FadeIn(s2), run_time=0.9)
        self.until_phrase("Իքս մեկը չորսից տասնհինգ է")
        self.play(Indicate(s2, color=ORANGE, scale_factor=1.05), run_time=1.2)
        self.until_phrase("Քանի՞ ամբողջ լուծում ունի համակարգը")
        self.play(Circumscribe(sysm, color=ORANGE, buff=0.2, stroke_width=3), run_time=1.2)
        self.until_phrase("բայց մի նկարում")
        t = DotTriangle(REST, side=4.2, radius=0.04).move_to([0, -1.6, 0])
        self.play(LaggedStart(*[FadeIn(d) for d in t.dots], lag_ratio=0.01), run_time=2.5)
        self.finish_beat()

    # beat recall: 28 solutions of x1+x2+x3 = 6 as a triangle; reading a dot
    def recall(self):
        self.beat("recall")
        t = DotTriangle(6, side=4.6, radius=0.08).move_to([-3.2, -0.3, 0])
        names = self.corner_names(t, ("(6,0,0)", "(0,6,0)", "(0,0,6)"), 26)
        eq = tex(r"x_1+x_2+x_3=6", 40)
        self.right(eq, 2.0)
        self.play(FadeIn(eq), run_time=0.6)
        self.until_phrase("վեց աստղ, երկու ձողիկ, ութ դիրք")
        row = star_row("**|*|***", 0.5)
        self.right(row, 1.0)
        f = tex(r"\binom{8}{2}=28", 40).next_to(row, DOWN, buff=0.4)
        self.play(FadeIn(row), FadeIn(f), run_time=0.9)
        self.until_phrase("Այս լուծումները կետեր են եռանկյան մեջ")
        self.play(LaggedStart(*[FadeIn(d, scale=1.4) for d in t.dots], lag_ratio=0.04), FadeIn(names), run_time=1.8)
        self.play(Indicate(t.dot((2, 1, 3)), color=ORANGE, scale_factor=2.2), run_time=0.8)
        self.until_phrase("Կետի իքս մեկը նրա տողի համարն է")
        rows = VGroup(*[VGroup(*[t.dot(y) for y in t.coords if y[0] == a]) for a in range(7)])
        for a in range(7):
            self.play(Indicate(rows[a], color=INK, scale_factor=1.25), run_time=0.3)
        lab = tex(r"x_1:\ 0,1,\dots,6", 32, INK)
        self.right(lab, -0.6)
        self.play(FadeIn(lab), run_time=0.5)
        self.until_phrase("Իքս երկուսը և իքս երեքը նույն ձևով")
        for i in (1, 2):
            fam = VGroup(*[VGroup(*[t.dot(y) for y in t.coords if y[i] == v]) for v in range(7)])
            self.play(LaggedStart(*[Indicate(f_, color=INK, scale_factor=1.2) for f_ in fam], lag_ratio=0.15), run_time=1.2)
        self.finish_beat()
        self.t6, self.names6 = t, names
        self.play(FadeOut(VGroup(eq, row, f, lab)), run_time=0.5)

    # beats warmup_caps / warmup_overlap: x1 <= 1, x2 <= 2: corners 15 and 10, 3 dots cut twice, 6 good
    def warmup(self):
        t = self.t6
        self.beat("warmup_caps")
        cond = tex(r"x_1\le 1,\quad x_2\le 2", 40)
        self.right(cond, 2.0)
        self.until_phrase("Ավելացնենք պայմաններ")
        self.play(FadeIn(cond), run_time=0.7)
        self.until_phrase("Իքս մեկը չափազանց մեծ է")
        cut1 = t.cut_line(0, 2)
        a1 = t.where(lambda y: y[0] >= 2)
        self.play(Create(cut1), run_time=0.8)
        self.until_phrase("իքս մեկին նախապես տանք երկու")
        f1 = tex(r"x_1\ge 2:\ \binom{6}{2}=15", 36, RED)
        self.right(f1, 1.0)
        self.play(a1.animate.set_color(RED), FadeIn(f1), run_time=1.0)
        self.until_phrase("Դրանք եռանկյան անկյունն են")
        self.play(Circumscribe(a1, color=RED, buff=0.12, stroke_width=3), run_time=1.2)
        self.until_phrase("Իքս երկուսը չափազանց մեծ է")
        cut2 = t.cut_line(1, 3)
        a2 = t.where(lambda y: y[1] >= 3)
        f2 = tex(r"x_2\ge 3:\ \binom{5}{2}=10", 36, RED).next_to(f1, DOWN, buff=0.3)
        self.play(Create(cut2), run_time=0.8)
        self.play(a2.animate.set_color(RED), FadeIn(f2), run_time=1.0)
        self.finish_beat()

        self.beat("warmup_overlap")
        wrong = tex(r"28-15-10=3\ ?", 38).next_to(f2, DOWN, buff=0.45)
        self.play(FadeIn(wrong), run_time=0.7)
        self.until_phrase("Իքս մեկը կարող է լինել զրո կամ մեկ")
        good = t.where(lambda y: y[0] <= 1 and y[1] <= 2)
        self.play(good.animate.set_color(BLUE).scale(1.3), run_time=0.8)
        self.until_phrase("Ուրեմն լավ կետերը վեցն են")
        six = tex(r"2\cdot 3=6", 38, BLUE).next_to(wrong, DOWN, buff=0.3)
        self.play(FadeIn(six), run_time=0.6)
        self.until_phrase("Երեք կետ գտնվում է երկու անկյունում էլ")
        both = t.where(lambda y: y[0] >= 2 and y[1] >= 3)
        rings = VGroup(*[Circle(radius=0.18, color=ORANGE, stroke_width=4).move_to(d) for d in both])
        self.play(both.animate.set_color(ORANGE), Create(rings), run_time=1.0)
        self.until_phrase("տալիս ենք երկու և երեք")
        f3 = tex(r"x_1\ge 2,\ x_2\ge 3:\ \binom{3}{2}=3", 34, ORANGE).next_to(six, DOWN, buff=0.35)
        self.play(FadeIn(f3), run_time=0.7)
        self.until_phrase("Քսանութ հանած քսանհինգ գումարած երեք")
        fin = tex(r"28-25+3=6", 42, BLUE).next_to(f3, DOWN, buff=0.35)
        self.play(FadeIn(fin), run_time=0.7)
        self.play(soft_wiggle(fin, 1.3), run_time=0.9)
        self.finish_beat()

    # beats shift / shift_caps: hand out 4, 9, 5; y1+y2+y3 = 22; caps 11, 9, 11
    def shift(self):
        self.beat("shift")
        s1 = tex(r"x_1+x_2+x_3=40", 44).move_to([-2.8, 2.0, 0])
        self.play(FadeIn(s1), run_time=0.6)
        self.until_phrase("Իքս մեկին նախապես տանք չորս")
        lows = VGroup(*[VGroup(*[star_row("*" * n, 0.32)], tex(rf"x_{i + 1}:\ {n}", 30, ORANGE)).arrange(RIGHT, buff=0.3)
                        for i, n in enumerate(LO)]).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([-2.8, 0.4, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in lows], lag_ratio=0.4), run_time=1.6)
        self.until_phrase("Օգտագործեցինք տասնութ")
        rest = tex(r"40-18=22", 40, BLUE).next_to(lows, DOWN, buff=0.45)
        self.play(FadeIn(rest), run_time=0.7)
        self.until_phrase("Նշանակենք իգրեկ մեկ")
        defs = VGroup(tex(r"y_1=x_1-4", 36), tex(r"y_2=x_2-9", 36), tex(r"y_3=x_3-5", 36)).arrange(DOWN, buff=0.2)
        self.right(defs, 1.4)
        self.play(FadeIn(defs), run_time=0.9)
        self.until_phrase("Ստանում ենք, որ իգրեկների գումարը")
        ys = tex(r"y_1+y_2+y_3=22,\ \ y_i\ge 0", 40, BLUE).next_to(defs, DOWN, buff=0.5)
        self.play(FadeIn(ys), run_time=0.8)
        self.finish_beat()

        self.beat("shift_caps")
        self.play(FadeOut(VGroup(lows, s1)), rest.animate.move_to([-2.8, 2.0, 0]), run_time=0.6)
        caps = VGroup(tex(r"y_1\le 15-4=11", 36), tex(r"y_2\le 18-9=9", 36), tex(r"y_3\le 16-5=11", 36))
        caps.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([-2.8, 0.4, 0])
        self.until_phrase("Իգրեկ մեկը մեծ չէ")
        self.play(FadeIn(caps[0]), run_time=0.6)
        self.until_phrase("Իգրեկ երկուսը մեծ չէ")
        self.play(FadeIn(caps[1]), run_time=0.6)
        self.until_phrase("Իգրեկ երեքը մեծ չէ")
        self.play(FadeIn(caps[2]), run_time=0.6)
        self.until_phrase("Վերին եզրերը տեղաշարժել մոռանալը")
        warn = label("վերին եզրերը նույնպես տեղաշարժվում են", 24, ORANGE).next_to(caps, DOWN, buff=0.45)
        self.play(FadeIn(warn), run_time=0.6)
        self.finish_beat()
        self.caps_mob = caps
        keep = VGroup(ys, caps)
        self.play(FadeOut(VGroup(rest, defs, warn)), run_time=0.4)
        self.play(keep.animate.arrange(DOWN, buff=0.25, aligned_edge=LEFT).scale(0.85).move_to([PANEL_X, 2.0, 0]),
                  run_time=0.7)
        self.panel_top = keep

    # beat big_triangle: 276 dots; one dot read; the site's right-angled picture
    def big_triangle(self):
        self.beat("big_triangle")
        t = DotTriangle(REST, side=5.6, radius=0.05).move_to([-3.1, -0.45, 0])
        names = self.corner_names(t, ("y_1=22", "y_2=22", "y_3=22"), 28)
        self.t = t
        f = tex(r"\binom{24}{2}=276", 40).next_to(self.panel_top, DOWN, buff=0.45)
        self.play(LaggedStart(*[FadeIn(d) for d in t.dots], lag_ratio=0.005), FadeIn(names), FadeIn(f), run_time=2.6)
        self.until_phrase("Տողերն ունեն քսաներեք")
        bottom = t.where(lambda y: y[0] == 0)
        self.play(Indicate(bottom, color=INK, scale_factor=1.3), run_time=0.8)
        self.until_phrase("Օրինակ՝ այս կետի իգրեկներն են")
        d = t.dot((6, 6, 10))
        ring = Circle(radius=0.16, color=ORANGE, stroke_width=4).move_to(d)
        rd = VGroup(c3((6, 6, 10), 30, ORANGE, "y"), c3((10, 15, 15), 30, ORANGE, "x")).arrange(DOWN, buff=0.15)
        rd.next_to(f, DOWN, buff=0.4)
        self.play(Create(ring), FadeIn(rd), run_time=0.9)
        self.until_phrase("Կայքում նույն կետերը")
        orig = [dd.get_center().copy() for dd in t.dots]
        o = np.array([t.corner(1)[0] + 0.3, t.corner(1)[1], 0])
        s = 4.8 / REST
        targets = [o + s * np.array([y[0], y[1], 0]) for y in t.coords]
        self.play(FadeOut(ring), FadeOut(names), *[dd.animate.move_to(p) for dd, p in zip(t.dots, targets)], run_time=1.6)
        self.wait(1.2)
        self.play(*[dd.animate.move_to(p) for dd, p in zip(t.dots, orig)], run_time=1.4)
        self.play(FadeIn(names), run_time=0.4)
        self.finish_beat()
        self.play(FadeOut(rd), run_time=0.4)
        self.big_f, self.tnames = f, names

    # beats corner1, corner2_ask / corner2_answer: 66, 91 (not 105), 66
    def corners(self):
        t = self.t
        self.beat("corner1")
        # make room in the panel: the shifted system leaves, 276 moves to the top (the draft ran off the bottom)
        self.play(FadeOut(self.panel_top), self.big_f.animate.move_to([PANEL_X, 2.3, 0]), run_time=0.7)
        self.until_phrase("Տասնմեկը թույլատրելի է")
        row11 = t.where(lambda y: y[0] == 11)
        self.play(Indicate(row11, color=BLUE, scale_factor=1.4), run_time=0.9)
        self.until_phrase("Կտրող գիծն անցնում է")
        c1 = t.cut_line(0, 12)
        self.play(Create(c1), run_time=0.9)
        self.until_phrase("Իգրեկ մեկին նախապես տանք տասներկու")
        f1 = tex(r"y_1\ge 12:\ \binom{12}{2}=66", 34, RED).next_to(self.big_f, DOWN, buff=0.3)
        self.play(t.where(lambda y: y[0] >= 12).animate.set_color(RED), FadeIn(f1), run_time=1.0)
        self.until_phrase("Անկյունը մեծ եռանկյան փոքր պատճենն է")
        self.play(Circumscribe(t.where(lambda y: y[0] >= 12), color=RED, buff=0.1, stroke_width=3), run_time=1.0)
        self.finish_beat()

        self.beat("corner2_ask")
        q = line("Քանի՞ կետում է", "$y_2$", "-ը չափազանց մեծ", text_size=26, tex_size=32)
        card, rows = predict_card(q, [tex("91", 36), tex("105", 36), tex("66", 36)])
        self.right(card, -1.2)
        self.until_phrase("Տարբերակներն են")
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
        self.finish_beat()
        self.ring(card)

        self.beat("corner2_answer")
        mark = right_mark(rows[0])
        self.play(Create(mark), run_time=0.6)
        self.until_phrase("Տալիս ենք տասը")
        c2 = t.cut_line(1, 10)
        self.play(FadeOut(card), FadeOut(mark), Create(c2), t.where(lambda y: y[1] >= 10).animate.set_color(RED), run_time=1.0)
        f2 = tex(r"y_2\ge 10:\ \binom{14}{2}=91", 34, RED).next_to(f1, DOWN, buff=0.25)
        self.play(FadeIn(f2), run_time=0.6)
        self.until_phrase("Հարյուր հինգը կտրում է")
        w = tex(r"y_2\ge 9:\ \binom{15}{2}=105", 30, MUTED).next_to(f2, DOWN, buff=0.25)
        row9 = t.where(lambda y: y[1] == 9)
        self.play(FadeIn(w), Indicate(row9, color=BLUE, scale_factor=1.4), run_time=1.0)
        self.until_phrase("Եվ երրորդ անկյունը")
        c3l = t.cut_line(2, 12)
        f3 = tex(r"y_3\ge 12:\ \binom{12}{2}=66", 34, RED).next_to(f2, DOWN, buff=0.25)
        self.play(FadeOut(w), Create(c3l), t.where(lambda y: y[2] >= 12).animate.set_color(RED), FadeIn(f3), run_time=1.1)
        self.finish_beat()
        self.fs = VGroup(f1, f2, f3)
        self.cuts = VGroup(c1, c2, c3l)

    # beat subtract: 276 - 66 - 91 - 66 = 53, but counting the blue dots by rows gives 55
    def subtract(self):
        t = self.t
        self.beat("subtract")
        led = tex(r"276-66-91-66", 36)
        led.next_to(self.fs, DOWN, buff=0.45)
        self.play(FadeIn(led), run_time=0.8)
        self.until_phrase("Ստանում ենք հիսուներեք")
        r53 = tex(r"=53", 40).next_to(led, RIGHT, buff=0.12)
        if r53.get_right()[0] > 6.85:
            VGroup(led, r53).shift(LEFT * (r53.get_right()[0] - 6.8))
        self.play(FadeIn(r53), run_time=0.5)
        self.until_phrase("Իսկ հիմա հաշվենք մնացած կապույտ կետերը")
        good = t.where(lambda y: all(y[i] <= CAPS[i] for i in range(3)))
        self.play(good.animate.scale(1.3), run_time=0.6)
        for a in range(2, 12):
            rw = t.where(lambda y, a=a: y[0] == a and y[1] <= CAPS[1] and y[2] <= CAPS[2])
            self.play(Indicate(rw, color=BLUE, scale_factor=1.4), run_time=0.28)
        self.until_phrase("Ընդամենը հիսունհինգ")
        r55 = tex(r"1+2+\dots+10=55", 36, BLUE).next_to(led, DOWN, buff=0.35).align_to(led, LEFT)
        self.play(FadeIn(r55), run_time=0.7)
        self.until_phrase("Հանելով երկու կետ պակաս ստացանք")
        ne = tex(r"53\neq 55", 40, ORANGE).next_to(r55, DOWN, buff=0.3)
        self.play(FadeIn(ne), run_time=0.6)
        self.play(soft_wiggle(ne, 1.3), run_time=0.9)
        self.finish_beat()
        self.led, self.r53, self.r55, self.ne = led, r53, r55, ne

    # beats overlap_ask / overlap_answer: (12,10,0) and (0,10,12) were cut twice
    def overlap(self):
        t = self.t
        self.beat("overlap_ask")
        self.play(FadeOut(VGroup(self.fs, self.led, self.r53, self.r55, self.ne)), run_time=0.4)
        q = label("Ո՞ր կետերն ենք կորցրել", 26)
        opts = [label("երկու անկյունում միաժամանակ", 24), label("կտրող գծերի վրա", 24), label("մեծ եռանկյան գագաթները", 24)]
        card, rows = predict_card(q, opts)
        self.right(card, -0.6)
        self.until_phrase("Տարբերակներն են")
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
        self.finish_beat()
        self.ring(card)

        self.beat("overlap_answer")
        mark = right_mark(rows[0])
        self.play(Create(mark), run_time=0.6)
        self.until_phrase("Առաջին և երկրորդ անկյունները կիսում են մեկ կետ")
        self.play(FadeOut(card), FadeOut(mark), run_time=0.4)
        d1, d2 = t.dot((12, 10, 0)), t.dot((0, 10, 12))
        r1 = Circle(radius=0.2, color=ORANGE, stroke_width=5).move_to(d1)
        n1 = c3((12, 10, 0), 30, ORANGE).next_to(r1, LEFT, buff=0.15)
        self.play(d1.animate.set_color(ORANGE).scale(1.6), Create(r1), FadeIn(n1), run_time=1.0)
        self.until_phrase("Տասներկուսն ու տասը միասին")
        p1 = tex(r"22-12-10=0:\ \binom{2}{2}=1", 34, ORANGE)
        self.right(p1, 0.0)
        self.play(FadeIn(p1), run_time=0.7)
        self.until_phrase("Երկրորդ և երրորդ անկյունները կիսում են")
        r2 = Circle(radius=0.2, color=ORANGE, stroke_width=5).move_to(d2)
        n2 = c3((0, 10, 12), 30, ORANGE).next_to(r2, RIGHT, buff=0.15)
        self.play(d2.animate.set_color(ORANGE).scale(1.6), Create(r2), FadeIn(n2), run_time=1.0)
        self.until_phrase("Առաջին և երրորդ անկյուններին պետք է քսանչորս")
        p13 = tex(r"12+12=24>22:\ 0", 34, MUTED).next_to(p1, DOWN, buff=0.3)
        self.play(FadeIn(p13), run_time=0.7)
        self.until_phrase("Երեքին միասին պետք է երեսունչորս")
        p123 = tex(r"12+10+12=34>22:\ 0", 34, MUTED).next_to(p13, DOWN, buff=0.3)
        self.play(FadeIn(p123), run_time=0.7)
        self.until_phrase("Յուրաքանչյուր ընդհանուր կետ հանել ենք երկու անգամ")
        tags = VGroup(tex(r"-2,\ +1", 30, ORANGE).next_to(n1, DOWN, buff=0.1), tex(r"-2,\ +1", 30, ORANGE).next_to(n2, DOWN, buff=0.1))
        self.play(FadeIn(tags), run_time=0.7)
        self.until_phrase("Հիսուներեք գումարած երկու")
        s = tex(r"53+2=55", 42, BLUE).next_to(p123, DOWN, buff=0.4)
        self.play(FadeIn(s), run_time=0.7)
        self.until_phrase("Կտրող գծերի վրա կետեր չկան")
        self.play(Indicate(self.cuts, color=RED), run_time=1.0)
        self.finish_beat()
        self.play(FadeOut(VGroup(p1, p13, p123, s, tags, n1, n2, r1, r2)), run_time=0.5)

    # beat formula: |A1 u A2 u A3| = 223 - 2 + 0 = 221; 276 - 221 = 55
    def formula(self):
        self.beat("formula")
        nm = label("կցման-արտաքսման սկզբունք", 28, ORANGE)
        self.right(nm, 0.9)
        self.play(FadeIn(nm), run_time=0.7)
        self.until_phrase("Նշանակենք վատ կետերի երեք բազմությունները")
        sets = line("$A_1,A_2,A_3$", "՝ վատ կետերը", text_size=26, tex_size=34).next_to(nm, DOWN, buff=0.35)
        self.play(FadeIn(sets), run_time=0.7)
        self.until_phrase("Դրանց միավորման մեջ")
        u = tex(r"|A_1\cup A_2\cup A_3|=223-2+0=221", 34).next_to(sets, DOWN, buff=0.35)
        fit(u, 6.2)
        self.play(FadeIn(u), run_time=0.9)
        self.until_phrase("Լավ կետերը երկու հարյուր")
        g = tex(r"276-221=55", 42, BLUE).next_to(u, DOWN, buff=0.35)
        self.play(FadeIn(g), run_time=0.7)
        self.play(Circumscribe(g, color=BLUE, buff=0.12, stroke_width=3), run_time=1.0)
        self.finish_beat()
        self.play(FadeOut(VGroup(nm, sets, u, g)), run_time=0.5)

    # beats flip / flip_count: z_i = cap - x_i: z1+z2+z3 = 9; no cap can break: C(11,2) = 55
    def flip(self):
        t = self.t
        self.beat("flip")
        self.play(FadeOut(self.big_f), run_time=0.5)            # the column below needs the whole panel height
        self.until_phrase("Զետ մեկը տասնհինգ հանած իքս մեկն է")
        zs = VGroup(tex(r"z_1=15-x_1", 34), tex(r"z_2=18-x_2", 34), tex(r"z_3=16-x_3", 34)).arrange(DOWN, buff=0.15)
        self.right(zs, 1.9)
        for z in zs:
            self.play(FadeIn(z, shift=LEFT * 0.2), run_time=0.55)
        self.until_phrase("Զետերի գումարը")
        zsum = tex(r"z_1+z_2+z_3=49-40=9", 36, BLUE).next_to(zs, DOWN, buff=0.35)
        self.play(FadeIn(zsum), run_time=0.7)
        self.until_phrase("Իսկ նախկին ստորին եզրերը դառնում են վերին")
        zc = tex(r"z_1\le 11,\ \ z_2\le 9,\ \ z_3\le 11", 34).next_to(zsum, DOWN, buff=0.3)
        self.play(FadeIn(zc), run_time=0.7)
        self.finish_beat()

        self.beat("flip_count")
        self.play(Indicate(zsum, color=ORANGE), run_time=0.8)
        self.until_phrase("Ուրեմն այս եզրերը երբեք չեն խախտվում")
        ok = tex(r"9\le 9,\ 11,\ 11\ \checkmark", 34, BLUE).next_to(zc, DOWN, buff=0.3)
        self.play(FadeIn(ok), run_time=0.6)
        self.until_phrase("Մնում է սովորական աստղեր և ձողիկներ")
        row = star_row("****|***|**", 0.36).next_to(ok, DOWN, buff=0.35)
        self.play(FadeIn(row), run_time=0.7)
        self.until_phrase("Զուգորդություն տասնմեկից երկուական")
        f = tex(r"\binom{11}{2}=55", 42, BLUE).next_to(row, DOWN, buff=0.3)
        self.play(FadeIn(f), run_time=0.6)
        self.until_phrase("Լավ կետերը հենց ինը աստղի նոր եռանկյունն են")
        good = t.where(lambda y: all(y[i] <= CAPS[i] for i in range(3)))
        self.play(Circumscribe(good, color=BLUE, buff=0.12, stroke_width=3), good.animate.set_color(BLUE), run_time=1.3)
        self.until_phrase("Այս ճանապարհը հարմար է միայն")
        cond = line("միայն եթե", "$9\\le$", "յուրաքանչյուր նոր եզր", text_size=22, tex_size=30, color=MUTED)
        cond.next_to(f, DOWN, buff=0.25)
        self.play(FadeIn(cond), run_time=0.6)
        self.finish_beat()

    # beat mistakes: 105, 53, C(42,2) = 861, caps not shifted
    def mistakes(self):
        self.beat("mistakes")
        headm = label("Գտեք սխալը", 32, ORANGE).move_to([-4.6, 2.3, 0])
        self.play(FadeIn(headm), run_time=0.5)
        wrong = [tex(r"|y_2\ge 9|=\binom{15}{2}=105", 36), tex(r"276-223=53", 36), tex(r"\binom{42}{2}=861", 36),
                 tex(r"y_1\le 15,\ y_2\le 18,\ y_3\le 16", 36)]
        reasons = [label("ինը թույլատրելի է", 24, RED), label("ոչինչ հետ չի ավելացվել", 24, RED),
                   label("40-ը չի դարձել 22", 24, RED), label("վերին եզրերը չեն տեղաշարժվել", 24, RED)]
        VGroup(*wrong).arrange(DOWN, buff=0.45, aligned_edge=LEFT).next_to(headm, DOWN, buff=0.5).align_to(headm, LEFT)
        for w, r in zip(wrong, reasons):
            r.next_to(w, RIGHT, buff=0.5)
        self.until_phrase("Առաջին սխալ պատասխանն օգտագործում է")
        self.play(FadeIn(wrong[0]), run_time=0.6)
        self.until_phrase("Կտրել է իգրեկ երկուսը հավասար ինից")
        self.play(FadeIn(reasons[0]), wrong[0].animate.set_color(RED), run_time=0.7)
        self.until_phrase("Երկրորդը՝ հիսուներեք")
        self.play(FadeIn(wrong[1]), run_time=0.6)
        self.until_phrase("Ոչինչ հետ չի ավելացվել")
        self.play(FadeIn(reasons[1]), wrong[1].animate.set_color(RED), run_time=0.7)
        self.until_phrase("Երրորդը՝ զուգորդություն քառասուներկուսից")
        self.play(FadeIn(wrong[2]), run_time=0.6)
        self.until_phrase("Քառասունը չի դարձել քսաներկու")
        self.play(FadeIn(reasons[2]), wrong[2].animate.set_color(RED), run_time=0.7)
        self.until_phrase("Չորրորդը՝ վերին եզրերը մնացել են")
        self.play(FadeIn(wrong[3]), run_time=0.6)
        self.play(FadeIn(reasons[3]), wrong[3].animate.set_color(RED), run_time=0.7)
        self.finish_beat()

    # beat method: the recipe as numbered steps
    def method(self):
        self.beat("method")
        steps = [label("վերացնել ստորին եզրերը", 28),
                 label("հաշվել աստղերով և ձողիկներով", 28),
                 label("հանել յուրաքանչյուր խախտված եզր՝ նախ տալով եզր + 1", 28),
                 label("հետ ավելացնել զույգերը", 28),
                 label("հանել եռյակները", 28)]
        lst = numbered(steps, buff=0.32).move_to([0, 0.1, 0])
        note = label("բացասական մնացորդ՝ անդամը զրո է", 24, MUTED).next_to(lst, DOWN, buff=0.4)
        self.until_phrase("Առաջին՝ վերացնել")
        self.play(FadeIn(lst[0]), run_time=0.6)
        self.until_phrase("Երկրորդ՝ հաշվել")
        self.play(FadeIn(lst[1]), run_time=0.6)
        self.until_phrase("Երրորդ՝ հանել")
        self.play(FadeIn(lst[2]), run_time=0.6)
        self.until_phrase("Չորրորդ՝ հետ ավելացնել")
        self.play(FadeIn(lst[3]), run_time=0.6)
        self.until_phrase("Հինգերորդ՝ հանել եռյակները")
        self.play(FadeIn(lst[4]), run_time=0.6)
        self.until_phrase("Եթե մնացորդը բացասական է")
        self.play(FadeIn(note), run_time=0.6)
        self.finish_beat()

    # beat takeaway
    def takeaway(self):
        self.beat("takeaway")
        rows = [label("Լուծումները՝ կետեր", 30), label("Խախտված եզրը՝ կտրված անկյուն", 30),
                label("Երկու անգամ կտրվածը՝ հետ ավելացնել", 30)]
        card = takeaway_card(rows).move_to([0, -0.2, 0])
        self.play(FadeIn(card[0]), run_time=0.5)
        self.until_phrase("Լուծումները կետեր են")
        self.play(FadeIn(rows[0]), run_time=0.6)
        self.until_phrase("Խախտված եզրը կտրում է անկյուն")
        self.play(FadeIn(rows[1]), run_time=0.6)
        self.until_phrase("Երկու անգամ կտրված կետերը")
        self.play(FadeIn(rows[2]), run_time=0.6)
        self.finish_beat()
        self.wait(1.5)

    # beats final_ask / final_answer: Galileo's dice: 27 ways to make 10, 25 to make 9
    def final_task(self):
        self.beat("final_ask")
        l9 = tex(r"9:\ 126,\ 135,\ 144,\ 225,\ 234,\ 333", 34)
        l10 = tex(r"10:\ 136,\ 145,\ 226,\ 235,\ 244,\ 334", 34)
        lists = VGroup(l10, l9).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([-3.0, 1.7, 0])
        self.until_phrase("Երեք զառ նետելիս")
        self.play(FadeIn(lists), run_time=0.9)
        self.until_phrase("Բայց տասը հանդիպում է ավելի հաճախ")
        self.play(Indicate(l10, color=ORANGE), run_time=0.8)
        self.until_phrase("Տասի և ինի համար տարբերակներն են")
        q = label("Քանի՞ տարբերակ՝ 10 և 9", 26)
        card, rows = predict_card(q, [tex("27,\\ 25", 36), tex("6,\\ 6", 36), tex("25,\\ 27", 36)])
        card.move_to([2.6, -1.0, 0])
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
        self.finish_beat()
        self.ring(card)

        self.beat("final_answer")
        mark = right_mark(rows[0])
        self.play(Create(mark), run_time=0.6)
        self.until_phrase("Հանենք մեկական")
        sh = tex(r"y_i=x_i-1,\ \ 0\le y_i\le 5", 34).move_to([0, 2.35, 0])
        self.play(FadeOut(card), FadeOut(mark), FadeOut(lists), FadeIn(sh), run_time=0.8)
        self.until_phrase("Տասը գումարի դեպքում մնում է յոթ")
        t10 = DotTriangle(7, side=3.4, radius=0.07).move_to([-3.2, -1.2, 0])
        h10 = tex(r"10:\ \ \binom{9}{2}=36", 32).next_to(t10, UP, buff=0.3)
        self.play(FadeIn(t10), FadeIn(h10), run_time=1.0)
        self.until_phrase("Եզրը խախտվում է, երբ իգրեկը գոնե վեց է")
        cuts = VGroup(*[t10.cut_line(i, 6) for i in range(3)])
        self.play(Create(cuts), t10.where(lambda y: max(y) >= 6).animate.set_color(RED), run_time=1.2)
        self.until_phrase("Երեսունվեց հանած ինը")
        r10 = tex(r"36-9=27", 38, BLUE).next_to(t10, DOWN, buff=0.3)
        self.play(FadeIn(r10), run_time=0.6)
        self.until_phrase("Ինը գումարի դեպքում մնում է վեց")
        t9 = DotTriangle(6, side=3.0, radius=0.07).move_to([3.2, -1.3, 0])
        h9 = tex(r"9:\ \ \binom{8}{2}=28", 32).next_to(t9, UP, buff=0.3)
        cuts9 = VGroup(*[t9.cut_line(i, 6) for i in range(3)])
        self.play(FadeIn(t9), FadeIn(h9), run_time=0.9)
        self.play(Create(cuts9), t9.where(lambda y: max(y) >= 6).animate.set_color(RED), run_time=1.0)
        self.until_phrase("Քսանութ հանած երեք")
        r9 = tex(r"28-3=25", 38, BLUE).next_to(t9, DOWN, buff=0.3)
        self.play(FadeIn(r9), run_time=0.6)
        self.until_phrase("Կարգը կարևոր է")
        gt = tex(r"27>25", 46, ORANGE).move_to([0, -0.3, 0])
        self.play(FadeIn(gt, scale=1.2), run_time=0.7)
        self.until_phrase("Գալիլեյը դա բացատրել է")
        gal = label("Գալիլեյ, մոտ 400 տարի առաջ", 24, MUTED).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(gal), run_time=0.7)
        self.finish_beat()
        self.wait(3.0)
