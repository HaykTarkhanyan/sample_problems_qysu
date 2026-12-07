"""Narrated video 4 of the discrete counting series (plan: discrete/videos/PLAN_4_5.md, written by a Fable agent,
reviewed by Codex, revisions at its end): among 6 people, each pair friends or strangers, there are always 3 mutual
friends or 3 mutual strangers (Practice 5, section 2, problem 10 of the site). Fewer people can avoid it (3, 4, the
pentagon and star of 5, explained at one corner); the sixth person's fifteenth line has no colour left; 2^15
pictures; Dirichlet's principle on P's five lines (predict card); the 8 colourings of the three inside lines
(predict card); the mirror case; the proof run from P and from D on one picture; the 32 choices of a sixth person on
the pentagon and star; why 6 (R(3,3) = 6); find-the-slip; the final task: 10 people, 3 mutual friends or 4 mutual
strangers. Friends ORANGE solid, strangers BLUE dashed, RED only for wrong (plan Q10).

Steps (from animations/). No voice yet (owner, Q5 of the first plan): a silent draft.
    uv run python tools/non_essential/draft_narration.py narration/friends_strangers.hy.json
    uv run python tools/non_essential/check_anchors.py scenes/friends_strangers_narrated.py narration/friends_strangers.hy.json
    NARRATION_DRAFT=1 uv run python tools/render_check.py scenes/friends_strangers_narrated.py FriendsStrangersNarrated
Length follows the narration, about 9.5 min with the rings.
"""
import sys
from itertools import combinations, product
from math import comb
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Circle, Circumscribe, Create, Cross, DashedLine, Dot, FadeIn, FadeOut, FadeTransform,
    Indicate, LaggedStart, Line, Polygon, RoundedRectangle, SurroundingRectangle, Transform, VGroup,
)

from _analysis import line  # noqa: E402
from _discrete import (  # noqa: E402
    BLUE, FRIEND, HIDDEN, INK, INKED, MUTED, OFF, ORANGE, RED, STRANGER, UNKNOWN, DiscreteNarrated,
    PeopleGraph, circle_points, fit, label, mini_star, one_colour_triangles, pentagon_points, plate, predict_card,
    proof_triangle, right_mark, takeaway_card, tex, title,
)
from narration import soft_wiggle  # noqa: E402

NAMES = list("ABCDEP")
PAIRS = [tuple(sorted(p)) for p in combinations(NAMES, 2)]
S1_FRIENDS = {("A", "E"), ("A", "P"), ("B", "D"), ("B", "P"), ("C", "D"), ("C", "E"), ("E", "P")}
S1 = {p: FRIEND if p in S1_FRIENDS else STRANGER for p in PAIRS}
PENT = {}
for i, u in enumerate("ABCDE"):
    PENT[tuple(sorted((u, "ABCDE"[(i + 1) % 5])))] = FRIEND
    PENT[tuple(sorted((u, "ABCDE"[(i + 2) % 5])))] = STRANGER
RX = 3.45                                                  # centre of the right-hand panel
RNG = np.random.default_rng(509)

# the numbers of the video, computed (the plan's check script brute-forces them too)
assert comb(6, 2) == 15 and 2 ** 15 == 32768 and 2 ** 5 == 32 and 2 ** 3 == 8
assert {t[:3] for t in one_colour_triangles(S1, NAMES)} >= {("A", "E", "P"), ("A", "B", "C")}
assert proof_triangle(S1, "P", NAMES)[:2] == (("P", "A", "E"), FRIEND)
assert proof_triangle(S1, "D", NAMES)[:2] == (("A", "E", "P"), FRIEND)
assert not one_colour_triangles(PENT, list("ABCDE"))
FIVE_MONO = sum(bool(one_colour_triangles({p: k for p, k in zip([tuple(sorted(q)) for q in combinations("ABCDE", 2)], bits)},
                                         list("ABCDE"))) for bits in product((FRIEND, STRANGER), repeat=10))
assert FIVE_MONO == 1012


def gray(n=5):
    return [i ^ (i >> 1) for i in range(2 ** n)]


def p_lines(bits):
    """Kinds of P's lines to A..E from 5 bits (1 = friend)."""
    return {tuple(sorted(("P", u))): (FRIEND if b else STRANGER) for u, b in zip("ABCDE", bits)}


def tri_mob(kinds, r=0.32, centre=(0, 0)):
    """A small triangle with sides of the given kinds (top-left, top-right... order: AB, BC, CA)."""
    pts = [np.array([centre[0] + r * np.cos(np.deg2rad(a)), centre[1] + r * np.sin(np.deg2rad(a)), 0])
           for a in (90, 210, 330)]
    g = VGroup()
    for (i, j), k in zip(((0, 1), (1, 2), (2, 0)), kinds):
        g.add(Line(pts[i], pts[j], color=ORANGE, stroke_width=5) if k == FRIEND else
              DashedLine(pts[i], pts[j], color=BLUE, stroke_width=4, dash_length=0.07))
    return g


class FriendsStrangersNarrated(DiscreteNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "friends_strangers"

    # ---- building blocks

    def graph(self):
        g = PeopleGraph(pentagon_points())
        g.set_kinds({p: HIDDEN for p in PAIRS})
        return g

    def kinds(self, mapping, run_time=0.8, extra=()):
        self.play(*self.g.kind_anims(mapping), *extra, run_time=run_time)

    def legend(self):
        a = VGroup(Line(LEFT * 0.3, RIGHT * 0.3, color=ORANGE, stroke_width=6), label("ընկերներ", 22))
        b = VGroup(DashedLine(LEFT * 0.3, RIGHT * 0.3, color=BLUE, stroke_width=5, dash_length=0.12), label("անծանոթներ", 22))
        for x in (a, b):
            x.arrange(RIGHT, buff=0.15)
        return VGroup(a, b).arrange(RIGHT, buff=0.5).move_to([-3.5, -3.45, 0])

    def mini(self, n, kinds, radius, centre, dot=0.07):
        names = list("ABCDE")[:n]
        g = PeopleGraph(circle_points(names, centre, radius), disc=dot, letters=False, stroke=2)
        g.set_kinds({(u, v): kinds.get((u, v), HIDDEN) for (u, v) in g.all_pairs()})
        return g

    def kite(self, inside, centre):
        """P on top with friend lines to A, B, C; inside = kinds of AB, BC, CA; the proof's triangle filled."""
        cx, cy = centre
        pts = {"P": (cx, cy + 0.5), "A": (cx - 0.48, cy - 0.12), "B": (cx, cy - 0.55), "C": (cx + 0.48, cy - 0.12)}
        g = PeopleGraph(pts, disc=0.06, letters=False, stroke=2)
        m = {("A", "P"): FRIEND, ("B", "P"): FRIEND, ("C", "P"): FRIEND,
             ("A", "B"): inside[0], ("B", "C"): inside[1], ("A", "C"): inside[2]}
        g.set_kinds({k: m[tuple(sorted(k))] for k in g.all_pairs()})   # the kite stores ('P', 'A'), m has ('A', 'P')
        g.discs["P"][0].set_fill(INK, opacity=1)
        for (x, y), k in zip((("A", "B"), ("B", "C"), ("A", "C")), inside):
            if k == FRIEND:
                g.add(g.fill("P", x, y, ORANGE))
                break
        else:
            g.add(g.fill("A", "B", "C", BLUE))
        return g

    def right(self, mob, y):
        fit(mob, 6.3)
        mob.move_to([RX, y, 0])
        if mob.get_right()[0] > 6.85:
            mob.shift(LEFT * (mob.get_right()[0] - 6.85))
        return mob

    def qplate(self, u, v):
        a, b = self.g.pts[u], self.g.pts[v]
        return plate(tex("?", 30, INK)).move_to((a + b) / 2)

    # ---- the video

    def construct(self):
        self.head = title("Վեց մարդ՝ երեք ընկեր կամ երեք անծանոթ")
        self.add(self.head)
        self.hook()
        self.model()
        self.small()
        self.sixth()
        self.too_many()
        self.pigeon()
        self.trio()
        self.cases()
        self.mirror()
        self.machine()
        self.sweep()
        self.why_six()
        self.fade_all(keep=[self.head])
        self.mistakes()
        self.fade_all(keep=[self.head])
        self.takeaway()
        self.fade_all(keep=[self.head])
        self.final_task()

    # beat hook: the sentence, six people, the two kinds of lines
    def hook(self):
        self.beat("hook")
        s1 = VGroup(label("Սենյակում 6 մարդ կա, ցանկացած երկուսը", 24),
                    label("կա՛մ ընկերներ են, կա՛մ անծանոթներ։", 24)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        self.right(s1, 2.3)
        self.play(FadeIn(s1), run_time=0.8)
        self.g = self.graph()
        self.until_phrase("Սենյակում վեց մարդ կա")
        self.add(self.g.line_group)
        self.play(LaggedStart(*[FadeIn(self.g.discs[n], scale=0.5) for n in NAMES], lag_ratio=0.25), run_time=1.5)
        self.until_phrase("նրանցից ցանկացած երկուսը")
        for p in (("A", "D"), ("B", "E"), ("C", "P"), ("B", "C")):
            self.kinds({p: UNKNOWN}, run_time=0.25)
            self.kinds({p: HIDDEN}, run_time=0.25)
        self.until_phrase("Ապացուցեք, որ միշտ")
        s2 = VGroup(label("Ապացուցեք՝ կան 3 զույգ առ զույգ ընկերներ", 24),
                    label("կամ 3 զույգ առ զույգ անծանոթներ։", 24)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        s2.next_to(s1, DOWN, buff=0.35, aligned_edge=LEFT)
        both = VGroup(s1, s2).copy()
        self.right(both, 1.95)                             # fit the two parts together (s2 alone touched the right edge)
        s2.become(both[1])
        self.play(FadeIn(s2), Transform(s1, both[0]), run_time=0.8)   # same text, so no glyph morphing
        self.until_phrase("զույգ առ զույգ ընկերներ են")
        rings = VGroup(*[self.g.ring(n, INK) for n in "AEP"])
        self.play(Create(rings), run_time=0.8)
        self.until_phrase("զույգ առ զույգ անծանոթներ են")
        rings2 = VGroup(*[self.g.ring(n, INK) for n in "ABC"])
        self.play(FadeTransform(rings, rings2), run_time=0.8)
        self.until_phrase("Յուրաքանչյուր մարդ կետ է")
        self.play(FadeOut(rings2), LaggedStart(*[Indicate(self.g.discs[n], color=INK) for n in NAMES], lag_ratio=0.15),
                  run_time=1.2)
        self.lg = self.legend()
        self.until_phrase("երկու ընկերներին միացնում ենք")
        self.kinds({("C", "D"): FRIEND}, extra=[FadeIn(self.lg[0])])
        self.until_phrase("իսկ երկու անծանոթներին")
        self.kinds({("A", "B"): STRANGER}, extra=[FadeIn(self.lg[1])])
        self.finish_beat()
        self.stmt = VGroup(s1, s2)

    # beat model: 15 lines; one-colour triangles; two orange and one blue gives neither
    def model(self):
        g = self.g
        self.beat("model")
        self.until_phrase("Վեց մարդ կազմում են տասնհինգ զույգ")
        rest = [p for p in PAIRS if p not in (("C", "D"), ("A", "B"))]
        self.play(FadeOut(self.stmt), LaggedStart(*[a for p in rest for a in g.kind_anims({p: UNKNOWN})], lag_ratio=0.08),
                  run_time=2.5)
        self.until_phrase("զուգորդություն վեցից երկուական")
        f = tex(r"\binom{6}{2}=\frac{6\cdot 5}{2}=15", 40)
        self.right(f, 2.3)
        self.play(FadeIn(f), run_time=0.8)
        self.until_phrase("Երեք զույգ առ զույգ ընկերները")
        self.kinds(S1, run_time=1.2)
        self.fill_f = g.fill("A", "E", "P", ORANGE)
        r1 = VGroup(tri_mob((FRIEND,) * 3), label("երեք ընկեր", 24)).arrange(RIGHT, buff=0.3)
        self.right(r1, 1.2)
        self.play(FadeIn(self.fill_f), FadeIn(r1), run_time=0.8)
        self.until_phrase("իսկ երեք զույգ առ զույգ անծանոթները")
        self.fill_s = g.fill("A", "B", "C", BLUE)
        r2 = VGroup(tri_mob((STRANGER,) * 3), label("երեք անծանոթ", 24)).arrange(RIGHT, buff=0.3).next_to(r1, DOWN, buff=0.3).align_to(r1, LEFT)
        self.play(FadeIn(self.fill_s), FadeIn(r2), run_time=0.8)
        self.until_phrase("Երկու նարնջագույն և մեկ կապույտ կողմը")
        outline = Polygon(g.pts["A"], g.pts["B"], g.pts["P"], color=INK, stroke_width=4, fill_opacity=0)
        r3 = VGroup(tri_mob((STRANGER, FRIEND, FRIEND)), label("ոչ մեկը", 24, MUTED)).arrange(RIGHT, buff=0.3)
        r3.next_to(r2, DOWN, buff=0.3).align_to(r1, LEFT)
        self.play(Create(outline), FadeIn(r3), run_time=1.0)
        self.wait(1.0)
        self.play(FadeOut(outline), run_time=0.4)
        self.until_phrase("Պնդումն այսպիսին է")
        claim = label("15 գիծ, 2 գույն՝ ինչ-որ եռանկյուն միագույն է", 26)
        claim = VGroup(claim, SurroundingRectangle(claim, color=MUTED, buff=0.15, corner_radius=0.08, stroke_width=2))
        claim.next_to(r3, DOWN, buff=0.45)
        self.right(claim, claim.get_center()[1])
        self.play(VGroup(r1, r2, r3).animate.set_opacity(0.45), FadeIn(claim), run_time=0.8)
        self.until_phrase("ինչ-որ եռանկյուն միագույն կլինի")
        self.play(Indicate(self.fill_f, color=ORANGE), Indicate(self.fill_s, color=BLUE), run_time=1.0)
        self.finish_beat()
        self.model_rp = VGroup(f, r1, r2, r3, claim)

    # beat small: 3, 4 and 5 people can avoid it; the pentagon and star explained at one corner
    def small(self):
        self.beat("small")
        self.play(FadeOut(VGroup(self.g, self.fill_f, self.fill_s, self.model_rp)), run_time=0.7)
        self.until_phrase("Երեքի դեպքում հեշտ է")
        p3 = self.mini(3, {}, 0.95, (-4.7, -0.2))
        l3 = label("3 մարդ", 24).move_to([-4.7, -2.3, 0])
        self.play(FadeIn(p3), FadeIn(l3), run_time=0.6)
        self.until_phrase("երկու կողմ նարնջագույն, մեկը կապույտ")
        for p, k in ((("A", "B"), FRIEND), (("A", "C"), FRIEND), (("B", "C"), STRANGER)):
            self.play(*p3.kind_anims({p: k}), run_time=0.45)
        ok3 = tex(r"\checkmark", 36, BLUE).next_to(l3, RIGHT, buff=0.2)
        self.play(FadeIn(ok3), run_time=0.3)
        self.until_phrase("Չորսի դեպքում նույնպես")
        p4 = self.mini(4, {}, 1.05, (-1.0, -0.2))
        l4 = label("4 մարդ", 24).move_to([-1.0, -2.3, 0])
        self.play(FadeIn(p4), FadeIn(l4), run_time=0.6)
        self.play(*p4.kind_anims({p: FRIEND for p in (("A", "B"), ("B", "C"), ("C", "D"), ("A", "D"))}), run_time=0.7)
        self.play(*p4.kind_anims({("A", "C"): STRANGER, ("B", "D"): STRANGER}), run_time=0.6)
        ok4 = tex(r"\checkmark", 36, BLUE).next_to(l4, RIGHT, buff=0.2)
        self.play(FadeIn(ok4), run_time=0.3)
        self.until_phrase("Նույնիսկ հինգի դեպքում")
        pts5 = pentagon_points(centre=(3.6, -0.2), radius=1.55)
        del pts5["P"]
        p5 = PeopleGraph(pts5, disc=0.08, letters=False, stroke=2)
        p5.set_kinds({p: HIDDEN for p in p5.all_pairs()})
        l5 = label("5 մարդ", 24).move_to([3.6, -2.3, 0])
        self.play(FadeIn(p5), FadeIn(l5), run_time=0.6)
        self.play(*p5.kind_anims({p: k for p, k in PENT.items() if k == FRIEND}), run_time=1.2)
        self.play(*p5.kind_anims({p: k for p, k in PENT.items() if k == STRANGER}), run_time=1.2)
        self.until_phrase("Նայենք մեկ գագաթի")
        rA = p5.ring("A", INK, r=0.25)
        self.play(Create(rA), run_time=0.6)
        self.until_phrase("Նրա երկու հարևանները միացված են կապույտով")
        self.play(Indicate(VGroup(p5.line("A", "B"), p5.line("A", "E")), color=ORANGE), run_time=0.8)
        self.play(Indicate(p5.line("B", "E"), color=BLUE, scale_factor=1.15), run_time=0.8)
        self.until_phrase("իսկ երկու ոչ հարևանները")
        self.play(Indicate(VGroup(p5.line("A", "C"), p5.line("A", "D")), color=BLUE), run_time=0.8)
        self.play(Indicate(p5.line("C", "D"), color=ORANGE, scale_factor=1.15), run_time=0.8)
        self.until_phrase("Նույնը ճիշտ է յուրաքանչյուր գագաթի համար")
        for n in "BCDE":
            self.play(rA.animate.move_to(p5.pts[n]), run_time=0.35)
        self.play(FadeOut(rA), run_time=0.3)
        ok5 = tex(r"\checkmark", 36, BLUE).next_to(l5, RIGHT, buff=0.2)
        self.play(FadeIn(ok5), run_time=0.3)
        self.finish_beat()
        self.small_rest = VGroup(p3, l3, ok3, p4, l4, ok4)
        self.p5, self.p5_lab = p5, VGroup(l5, ok5)

    # beat sixth: the pentagon grows into G, P walks in, the fifteenth line has no colour left
    def sixth(self):
        g = self.g = self.graph()
        self.beat("sixth")
        g.set_kinds(PENT)
        for p in PAIRS:
            if "P" in p:
                g.set_kinds({p: HIDDEN})
        g.discs["P"].set_opacity(0)
        five = VGroup(*[g.discs[n] for n in "ABCDE"], *[g.line(*p) for p in PENT])
        self.play(FadeOut(self.small_rest), FadeOut(self.p5_lab), FadeTransform(self.p5, five), run_time=1.2)
        self.add(g.line_group, *[g.discs[n] for n in "ABCDE"])
        self.until_phrase("ներս է մտնում վեցերորդ մարդը")
        self.mark = g.marker("P")
        self.play(FadeIn(self.mark, scale=0.5), run_time=0.6)
        self.play(soft_wiggle(self.mark, 1.4), run_time=0.8)
        self.until_phrase("Պե-ն պետք է գծով միացվի")
        self.play(LaggedStart(*[a for u in "ABCDE" for a in g.kind_anims({(u, "P"): UNKNOWN})], lag_ratio=0.2), run_time=1.5)
        self.until_phrase("Ընկեր ա-ի և ցե-ի հետ")
        self.kinds({("A", "P"): FRIEND, ("C", "P"): FRIEND})
        self.until_phrase("ա-ն և ցե-ն անծանոթներ են")
        self.play(Indicate(g.line("A", "C"), color=BLUE, scale_factor=1.1), run_time=0.9)
        self.until_phrase("Անծանոթ դե-ի և ե-ի հետ")
        self.kinds({("D", "P"): STRANGER, ("E", "P"): STRANGER})
        self.until_phrase("դե-ն և ե-ն ընկերներ են")
        self.play(Indicate(g.line("D", "E"), color=ORANGE, scale_factor=1.1), run_time=0.9)
        self.until_phrase("Մնաց մեկ գիծ")
        q = self.qplate("B", "P")
        info = label("15-ից 14 գիծ", 26)
        self.right(info, 2.2)
        self.play(FadeIn(q), FadeIn(info), run_time=0.6)
        self.until_phrase("Նարնջագո՞ւյն")
        f1 = g.fill("P", "A", "B", ORANGE)
        t1 = VGroup(line("$P, A, B$", "՝ երեք ընկեր", text_size=24, tex_size=30), tex(r"\times", 40, RED)).arrange(RIGHT, buff=0.3)
        self.right(t1, 1.2)
        self.kinds({("B", "P"): FRIEND}, extra=[FadeOut(q), FadeIn(f1), FadeIn(t1)])
        self.until_phrase("Կապո՞ւյտ")
        f2 = g.fill("P", "B", "D", BLUE)
        t2 = VGroup(line("$P, B, D$", "՝ երեք անծանոթ", text_size=24, tex_size=30), tex(r"\times", 40, RED)).arrange(RIGHT, buff=0.3)
        t2.next_to(t1, DOWN, buff=0.3).align_to(t1, LEFT)
        self.kinds({("B", "P"): STRANGER}, extra=[FadeOut(f1), FadeIn(f2), FadeIn(t2)])
        self.until_phrase("Տասնհինգերորդ գծի համար")
        q2 = self.qplate("B", "P")
        self.kinds({("B", "P"): UNKNOWN}, extra=[FadeOut(f2), FadeIn(q2)])
        self.play(soft_wiggle(q2, 1.5), run_time=0.9)
        self.finish_beat()
        self.play(FadeOut(VGroup(info, t1, t2, q2)), run_time=0.4)

    # beat too_many: random pictures, each with a one-colour triangle; 2^15 = 32 768
    def too_many(self):
        g = self.g
        self.beat("too_many")

        def flicker_until(t_end):
            while self.renderer.time < t_end:
                col = {p: (FRIEND if RNG.random() < 0.5 else STRANGER) for p in PAIRS}
                u, v, w, k = one_colour_triangles(col, NAMES)[0]
                fl = g.fill(u, v, w, ORANGE if k == FRIEND else BLUE)
                self.play(*g.kind_anims(col), FadeIn(fl), run_time=0.25)
                self.wait(0.15)
                self.remove(fl)
        flicker_until(self.phrase_time("երկուսի տասնհինգերորդ աստիճանն է"))
        self.until_phrase("երկուսի տասնհինգերորդ աստիճանն է")
        f = tex(r"2^{15}", 50)
        self.right(f, 1.6)
        self.play(FadeIn(f), run_time=0.5)
        flicker_until(self.phrase_time("երեսուներկու հազար"))
        self.until_phrase("երեսուներկու հազար")
        n = tex(r"=32\,768", 50).next_to(f, RIGHT, buff=0.15)
        self.play(FadeIn(n), run_time=0.5)
        flicker_until(self.phrase_time("Բոլորը ձեռքով փորձելն անհույս է"))
        self.until_phrase("Բոլորը ձեռքով փորձելն անհույս է")
        flicker_until(self.phrase_time("Պետք է մեկ դատողություն"))
        self.until_phrase("Պետք է մեկ դատողություն")
        one = label("մեկ դատողություն բոլոր 32 768-ի համար", 26, ORANGE).next_to(VGroup(f, n), DOWN, buff=0.5)
        self.right(one, one.get_center()[1])
        self.kinds({p: UNKNOWN for p in PAIRS}, run_time=1.0, extra=[FadeIn(one)])
        self.finish_beat()
        self.play(FadeOut(VGroup(f, n, one)), run_time=0.4)

    # beats pigeon_ask / pigeon_answer: Dirichlet's principle on P's five lines
    def pigeon(self):
        g = self.g
        self.beat("pigeon_ask")
        self.until_phrase("նրանում ցանկացած մարդ")
        for n in "AD":
            self.play(self.mark.animate.move_to(g.pts[n]), run_time=0.4)
        self.play(self.mark.animate.move_to(g.pts["P"]), run_time=0.4)
        self.until_phrase("Պե-ն ունի հինգ գիծ")
        five = plate(tex("5", 32, INK)).move_to(g.pts["P"] + np.array([0.55, -0.45, 0]))
        self.kinds({(u, "P"): INKED for u in "ABCDE"}, extra=[FadeIn(five)])
        q = label("Ի՞նչն է հաստատ P-ի 5 գծի մասին", 24)
        opts = [label("գոնե 3-ը նարնջագույն են", 24), label("գոնե 3-ը նույն գույնի են", 24), label("ճիշտ 3-ը և 2-ը", 24)]
        card, rows = predict_card(q, opts, compact=True)
        self.right(card, -0.2)
        for r in rows:
            r.set_opacity(0)
        self.until_phrase("Առաջին տարբերակ")
        self.play(FadeIn(card, shift=UP * 0.2), rows[0].animate.set_opacity(1), run_time=0.7)
        self.until_phrase("Երկրորդ՝ գոնե երեքը")
        self.play(rows[1].animate.set_opacity(1), run_time=0.5)
        self.until_phrase("Երրորդ՝ ճիշտ երեքը")
        self.play(rows[2].animate.set_opacity(1), run_time=0.5)
        self.until_phrase("Կանգնեցրեք տեսանյութը և փորձեք")
        self.play(Indicate(card[1][0], color=ORANGE), run_time=0.8)
        self.finish_beat()
        self.ring(card)

        self.beat("pigeon_answer")
        mark = right_mark(rows[1])
        self.play(Create(mark), run_time=0.6)
        self.until_phrase("Հինգ գիծը բաժանվում է երկու խմբի")
        boxes = VGroup(RoundedRectangle(corner_radius=0.12, width=2.2, height=1.4, stroke_color=ORANGE, stroke_width=3),
                       RoundedRectangle(corner_radius=0.12, width=2.2, height=1.4, stroke_color=BLUE, stroke_width=3))
        boxes.arrange(RIGHT, buff=0.6)
        self.right(boxes, 1.6)
        self.play(FadeOut(card), FadeOut(mark), FadeIn(boxes), run_time=0.7)
        self.until_phrase("Եթե յուրաքանչյուր խմբում լիներ")
        tokens = VGroup(*[Dot(radius=0.1, color=INK) for _ in range(5)])
        spots = [boxes[0].get_center() + LEFT * 0.4, boxes[0].get_center() + RIGHT * 0.4,
                 boxes[1].get_center() + LEFT * 0.4, boxes[1].get_center() + RIGHT * 0.4,
                 (boxes[0].get_center() + boxes[1].get_center()) / 2 + UP * 0.95]
        for t in tokens:
            t.move_to(g.pts["P"])
        self.play(LaggedStart(*[t.animate.move_to(s) for t, s in zip(tokens, spots)], lag_ratio=0.25), run_time=1.6)
        self.until_phrase("ընդամենը կլիներ առավելագույնը չորս")
        f1 = tex(r"2+2=4<5", 40).next_to(boxes, DOWN, buff=0.4)
        self.play(FadeIn(f1), run_time=0.6)
        self.until_phrase("Ուրեմն որևէ խմբում գոնե երեք")
        tag = tex(r"\geq 3", 36, ORANGE).next_to(boxes[0], UP, buff=0.12)
        self.play(tokens[4].animate.move_to(boxes[0].get_center() + DOWN * 0.35), boxes[0].animate.set_stroke(width=7),
                  FadeIn(tag), run_time=0.8)
        self.until_phrase("Սա Դիրիխլեի սկզբունքն է")
        name = VGroup(label("Դիրիխլեի սկզբունք", 28, ORANGE), tex(r"\lceil 5/2\rceil=3", 36)).arrange(DOWN, buff=0.15)
        name.next_to(f1, DOWN, buff=0.35)
        self.play(FadeIn(name), run_time=0.7)
        self.until_phrase("Ահա հինգը բաժանելու բոլոր եղանակները")
        self.play(FadeOut(VGroup(boxes, tokens, f1, tag, name)), run_time=0.5)
        splits = [(5 - s, s) for s in range(6)]
        stars = VGroup(*[mini_star([FRIEND] * a + [STRANGER] * b) for a, b in splits]).arrange(RIGHT, buff=0.3)
        labs = VGroup(*[tex(f"{a}+{b}", 28).next_to(st, DOWN, buff=0.15) for (a, b), st in zip(splits, stars)])
        row = VGroup(stars, labs)
        self.right(row, -0.4)
        for st, lb in zip(stars, labs):
            self.play(FadeIn(st), FadeIn(lb), run_time=0.4)
        self.until_phrase("Ամեն անգամ մի գույն")
        thick = []
        for (a, b), st in zip(splits, stars):
            new = mini_star([FRIEND] * a + [STRANGER] * b, thick=FRIEND if a >= 3 else STRANGER).move_to(st)
            thick.append(new)
            self.play(FadeTransform(st, new), run_time=0.35)
        self.until_phrase("Առաջին տարբերակը մոռանում է")
        self.play(*[Circumscribe(thick[i], color=BLUE, buff=0.08, stroke_width=3) for i in (3, 4, 5)], run_time=1.2)
        self.until_phrase("Երրորդը մոռանում է")
        self.play(soft_wiggle(VGroup(thick[0], thick[1]), 1.3), soft_wiggle(VGroup(thick[4], thick[5]), 1.3), run_time=1.0)
        self.finish_beat()
        self.play(FadeOut(VGroup(*thick, labs, five)), run_time=0.5)

    # beat trio: P's three friends A, B, C; the three lines between them decide
    def trio(self):
        g = self.g
        self.beat("trio")
        self.until_phrase("մեծ խումբը նարնջագույն է")
        for u in "ABC":
            self.kinds({(u, "P"): FRIEND}, run_time=0.45)
        self.until_phrase("Նրանցից երեքին անվանենք")
        self.abc_rings = VGroup(*[g.ring(n, ORANGE) for n in "ABC"])
        self.play(Create(self.abc_rings), run_time=0.7)
        self.until_phrase("Մյուս երկու մարդը")
        off = {p: OFF for p in PAIRS if "D" in p or "E" in p}
        self.kinds(off, extra=[g.discs["D"].animate.set_opacity(0.25), g.discs["E"].animate.set_opacity(0.25)])
        self.until_phrase("միջև եղած երեք գծից")
        self.qs = {p: self.qplate(*p) for p in (("A", "B"), ("B", "C"), ("A", "C"))}
        self.kinds({p: INKED for p in self.qs}, extra=[FadeIn(q) for q in self.qs.values()])
        self.finish_beat()

    # beats cases_ask / cases_answer: in all 8 colourings of the inside lines a one-colour triangle appears
    def cases(self):
        g = self.g
        self.beat("cases_ask")
        self.until_phrase("ութ եղանակով")
        f = tex(r"2\cdot 2\cdot 2=8", 40)
        self.right(f, 2.3)
        self.play(FadeIn(f), run_time=0.6)
        q = VGroup(label("8 ներկումից քանիսո՞ւմ կա միագույն", 24), label("եռանկյուն P, A, B, C-ի մեջ", 24)).arrange(DOWN, buff=0.08)
        card, rows = predict_card(q, [tex("2", 36), tex("7", 36), tex("8", 36)], compact=True)
        self.right(card, -0.5)
        for r in rows:
            r.set_opacity(0)
        self.until_phrase("Դրանցից քանիսո՞ւմ")
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.6)
        self.until_phrase("երկուսո՞ւմ")
        self.play(rows[0].animate.set_opacity(1), run_time=0.4)
        self.until_phrase("յոթո՞ւմ")
        self.play(rows[1].animate.set_opacity(1), run_time=0.4)
        self.until_phrase("թե՞ բոլոր ութում")
        self.play(rows[2].animate.set_opacity(1), run_time=0.4)
        self.until_phrase("Կանգնեցրեք տեսանյութը և փորձեք")
        self.play(Indicate(card[1][0], color=ORANGE), run_time=0.8)
        self.finish_beat()
        self.ring(card)

        self.beat("cases_answer")
        mark = right_mark(rows[2])
        self.play(Create(mark), run_time=0.6)
        self.until_phrase("Եթե ա-ի և բե-ի միջև գիծը նարնջագույն է")
        self.kinds({("A", "B"): FRIEND}, extra=[FadeOut(card), FadeOut(mark), FadeOut(f), FadeOut(self.qs[("A", "B")])])
        self.until_phrase("պե-ից եկող երկու նարնջագույն գծերի հետ")
        self.play(Indicate(VGroup(g.line("A", "P"), g.line("B", "P")), color=ORANGE), run_time=0.9)
        self.until_phrase("այն փակում է նարնջագույն եռանկյուն")
        fab = g.fill("P", "A", "B", ORANGE)
        self.play(FadeIn(fab), run_time=0.6)
        self.until_phrase("Նույնը մյուս երկու գծի համար")
        q_ab = self.qplate("A", "B")
        self.kinds({("A", "B"): INKED}, extra=[FadeOut(fab), FadeIn(q_ab)])
        for (x, y) in (("B", "C"), ("A", "C")):
            fl = g.fill("P", x, y, ORANGE)
            self.kinds({(x, y): FRIEND}, run_time=0.5, extra=[FadeOut(self.qs[(x, y)]), FadeIn(fl)])
            self.wait(0.3)
            self.kinds({(x, y): INKED}, run_time=0.4, extra=[FadeOut(fl), FadeIn(self.qs[(x, y)])])
        self.qs[("A", "B")] = q_ab
        self.until_phrase("ութից յոթ ներկում")
        combos = [c for c in product((FRIEND, STRANGER), repeat=3) if c != (STRANGER,) * 3] + [(STRANGER,) * 3]
        spots = [(x, y) for y in (1.3, -0.8) for x in (0.9, 2.5, 4.1, 5.7)]
        self.kites = VGroup(*[self.kite(c, s) for c, s in zip(combos, spots)])
        for k in self.kites[:7]:
            self.play(FadeIn(k), run_time=0.3)
        tally = tex("7", 38, ORANGE).move_to([RX, -2.25, 0])
        self.play(FadeIn(tally), run_time=0.4)
        self.until_phrase("Վերջինում երեք գիծն էլ կապույտ են")
        box8 = SurroundingRectangle(self.kites[7], color=BLUE, buff=0.12, corner_radius=0.08, stroke_width=3)
        self.kinds({p: STRANGER for p in self.qs}, extra=[FadeIn(self.kites[7]), Create(box8),
                                                          *[FadeOut(q) for q in self.qs.values()]])
        self.until_phrase("իրենք երեք անծանոթներ են")
        fabc = g.fill("A", "B", "C", BLUE)
        t8 = tex("7+1=8", 38, BLUE).move_to(tally)
        self.play(FadeIn(fabc), FadeTransform(tally, t8), run_time=0.8)
        self.until_phrase("Յոթը բաց է թողնում")
        self.play(soft_wiggle(VGroup(self.kites[7], box8), 1.3), run_time=1.0)
        self.until_phrase("Երկուսը նայում է միայն")
        one = [i for i, c in enumerate(combos) if len(set(c)) == 1]
        rings = VGroup(*[Circle(radius=0.62, color=MUTED, stroke_width=3).move_to(self.kites[i]) for i in one])
        two = tex("2", 34, MUTED).next_to(t8, RIGHT, buff=0.6)
        self.play(Create(rings), FadeIn(two), run_time=0.8)
        self.finish_beat()
        self.fabc = fabc
        self.cases_extra = VGroup(box8, t8, rings, two)
        self.combos = combos

    # beat mirror: the big group blue: swap colours and words
    def mirror(self):
        self.beat("mirror")
        keep = [self.kites[0], self.kites[7]]
        others = [k for i, k in enumerate(self.kites) if i not in (0, 7)]
        h1 = label("P-ի 3 ընկեր", 24).move_to([1.6, 2.3, 0])
        h2 = label("P-ի 3 անծանոթ", 24).move_to([5.0, 2.3, 0])
        self.play(FadeOut(VGroup(*others, self.cases_extra)), keep[0].animate.move_to([1.6, 1.1, 0]),
                  keep[1].animate.move_to([1.6, -0.9, 0]), FadeIn(h1), run_time=0.9)
        self.until_phrase("Փոխենք երկու գույները")
        swap = {FRIEND: STRANGER, STRANGER: FRIEND}
        right_kites = VGroup()
        for k, y in zip(keep, (1.1, -0.9)):
            c = k.copy()
            for pair in c.all_pairs():
                solid, dashed = c.line(*pair)
                kind = FRIEND if solid.get_stroke_opacity() > 0.5 and solid.get_color().to_hex().lower() == ORANGE.lower() else \
                    STRANGER if dashed.get_stroke_opacity() > 0.5 else None
                if kind:
                    c.set_kinds({pair: swap[kind]})
            for m in c[2:]:                                  # the fill: swap its colour
                m.set_fill(BLUE if m.get_fill_color().to_hex().lower() == ORANGE.lower() else ORANGE)
            right_kites.add(c.move_to([5.0, y, 0]))
        cur = {**{(u, "P"): FRIEND for u in "ABC"}, **{p: STRANGER for p in (("A", "B"), ("B", "C"), ("A", "C"))}}
        self.kinds({p: swap[k] for p, k in cur.items()}, run_time=1.0,
                   extra=[FadeIn(right_kites, shift=RIGHT * 0.3), FadeIn(h2), self.fabc.animate.set_fill(ORANGE)])
        self.until_phrase("ներսում կապույտ գիծը տալիս է")
        self.play(soft_wiggle(right_kites[0], 1.3), run_time=0.9)
        self.until_phrase("իսկ ներսում կապույտ գծի բացակայությունը")
        self.play(soft_wiggle(right_kites[1], 1.3), run_time=0.9)
        self.until_phrase("պնդումն ապացուցված է")
        done = VGroup(label("ամեն նկարում կա միագույն եռանկյուն", 26), tex(r"\blacksquare", 30, BLUE)).arrange(RIGHT, buff=0.2)
        done = VGroup(done, SurroundingRectangle(done, color=BLUE, buff=0.15, corner_radius=0.08, stroke_width=2.5))
        self.right(done, -2.35)
        self.play(FadeIn(done), run_time=0.7)
        self.play(Circumscribe(done, color=BLUE, buff=0.05, stroke_width=3), run_time=1.0)
        self.finish_beat()
        self.play(FadeOut(VGroup(h1, h2, *keep, right_kites, done, self.fabc, self.abc_rings)), run_time=0.6)

    # beat machine: the proof run from P and from D on picture S1
    def machine(self):
        g = self.g
        self.beat("machine")
        self.kinds(S1, run_time=1.0, extra=[g.discs["D"].animate.set_opacity(1), g.discs["E"].animate.set_opacity(1)])
        self.until_phrase("Սկսենք պե-ից")
        (t, kind, ends, big) = proof_triangle(S1, "P", NAMES)
        rings = VGroup(*[g.ring(n, ORANGE) for n in ends])
        self.play(Indicate(VGroup(*[g.line(n, "P") for n in ends]), color=ORANGE), Create(rings), run_time=1.0)
        self.until_phrase("Ա-ի և ե-ի միջև գիծը նարնջագույն է")
        fl = g.fill(*t, ORANGE)
        r1 = line("$P$", "-ից՝", "$P, A, E$", text_size=26, tex_size=32)
        self.right(r1, 1.6)
        self.play(soft_wiggle(g.line("A", "E"), 1.2), FadeIn(fl), FadeIn(r1), run_time=1.0)
        self.until_phrase("Հիմա սկսենք դե-ից")
        (t2, kind2, ends2, big2) = proof_triangle(S1, "D", NAMES)
        rings2 = VGroup(*[g.ring(n, BLUE) for n in ends2])
        self.play(FadeOut(fl), FadeOut(rings), self.mark.animate.move_to(g.pts["D"]), run_time=0.7)
        self.play(Indicate(VGroup(*[g.line("D", n) for n in ends2]), color=BLUE), Create(rings2), run_time=1.0)
        self.until_phrase("Նրանց միջև կապույտ գիծ կա՞")
        for p in combinations(ends2, 2):
            self.play(Indicate(g.line(*p), color=ORANGE, scale_factor=1.1), run_time=0.45)
        self.until_phrase("Ուրեմն ա-ն, ե-ն և պե-ն երեք ընկերներ են")
        fl2 = g.fill(*t2, ORANGE if kind2 == FRIEND else BLUE)
        r2 = line("$D$", "-ից՝", "$A, E, P$", "(առանց", "$D$", "-ի)", text_size=26, tex_size=32).next_to(r1, DOWN, buff=0.35)
        self.right(r2, r2.get_center()[1])
        self.play(FadeIn(fl2), FadeIn(r2), run_time=0.8)
        self.until_phrase("Սկզբնակետ կարող է լինել ցանկացած մարդ")
        for n in "ABCEP":
            self.play(self.mark.animate.move_to(g.pts[n]), run_time=0.3)
        self.finish_beat()
        self.play(FadeOut(VGroup(fl2, rings2, r1, r2)), run_time=0.5)

    # beat sweep: all 32 choices of a sixth person on the pentagon and star
    def sweep(self):
        g = self.g
        self.beat("sweep")
        self.kinds({**PENT, **{(u, "P"): UNKNOWN for u in "ABCDE"}}, run_time=1.0)
        self.until_phrase("երեսուներկու եղանակով")
        f = tex(r"2^5=32", 44)
        self.right(f, 2.3)
        tal_o = VGroup(tri_mob((FRIEND,) * 3, r=0.22), label("նարնջագույն մեծամասնություն", 22))
        tal_b = VGroup(tri_mob((STRANGER,) * 3, r=0.22), label("կապույտ մեծամասնություն", 22))
        for t_ in (tal_o, tal_b):
            t_.arrange(RIGHT, buff=0.2)
        tal = VGroup(tal_o, tal_b).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        self.right(tal, 0.4)
        cnt = {"o": 0, "b": 0, "k": 0}
        n_o = tex("0", 34, ORANGE).next_to(tal_o, RIGHT, buff=0.3)
        n_b = tex("0", 34, BLUE).next_to(tal_b, RIGHT, buff=0.3)
        n_k = tex("0/32", 34).next_to(f, DOWN, buff=0.35)
        self.play(FadeIn(f), FadeIn(tal), FadeIn(n_o), FadeIn(n_b), FadeIn(n_k), run_time=0.8)
        self.until_phrase("Նայեք բոլորին")
        fl = None
        for i, code in enumerate(gray()):
            bits = [(code >> j) & 1 for j in range(5)]
            col = {**PENT, **p_lines(bits)}
            (t, kind, ends, big) = proof_triangle(col, "P", NAMES)
            new_fl = g.fill(*t, ORANGE if kind == FRIEND else BLUE)
            cnt["o" if big == FRIEND else "b"] += 1
            cnt["k"] = i + 1
            nn_o = tex(str(cnt["o"]), 34, ORANGE).move_to(n_o)
            nn_b = tex(str(cnt["b"]), 34, BLUE).move_to(n_b)
            nn_k = tex(f"{cnt['k']}/32", 34).move_to(n_k)
            anims = g.kind_anims(p_lines(bits)) + [FadeIn(new_fl)]
            if fl is not None:
                anims.append(FadeOut(fl))
            self.play(*anims, run_time=0.18)
            self.remove(n_o, n_b, n_k)
            self.add(nn_o, nn_b, nn_k)
            n_o, n_b, n_k, fl = nn_o, nn_b, nn_k, new_fl
            self.wait(0.07)
        self.until_phrase("Եթե դրանք նարնջագույն են")
        choice = [1, 0, 1, 1, 0]                               # friend lines to A, C, D
        col = {**PENT, **p_lines(choice)}
        (t, kind, ends, big) = proof_triangle(col, "P", NAMES)
        rings = VGroup(*[g.ring(n, ORANGE) for n in ends])
        self.kinds(p_lines(choice), extra=[FadeOut(fl), Create(rings)])
        self.until_phrase("երկու գագաթը հարևան են")
        fl = g.fill(*t, ORANGE)
        self.play(soft_wiggle(g.line(t[1], t[2]), 1.2), FadeIn(fl), run_time=1.0)
        self.until_phrase("Եթե կապույտ են")
        choice = [0, 0, 1, 0, 1]                               # stranger lines to A, B, D
        col = {**PENT, **p_lines(choice)}
        (t, kind, ends, big) = proof_triangle(col, "P", NAMES)
        rings2 = VGroup(*[g.ring(n, BLUE) for n in ends])
        self.kinds(p_lines(choice), extra=[FadeOut(fl), FadeOut(rings), Create(rings2)])
        self.until_phrase("երկուսը հարևան չեն")
        fl = g.fill(*t, BLUE)
        self.play(soft_wiggle(g.line(t[1], t[2]), 1.2), FadeIn(fl), run_time=1.0)
        self.until_phrase("Երեսուներկուսից երեսուներկու")
        res = VGroup(tex(f"{cnt['o']}+{cnt['b']}=32", 40), line("առանց եռանկյան՝", "$0$", "$\\checkmark$", text_size=24,
                                                               tex_size=34, color=BLUE)).arrange(DOWN, buff=0.2)
        res.next_to(tal, DOWN, buff=0.45)
        self.right(res, res.get_center()[1])
        self.play(FadeIn(res), run_time=0.7)
        self.until_phrase("Ապացույցը յուրաքանչյուր նկարում")
        note = label("ապացույցը՝ մեկ եռանկյուն ամեն նկարում", 22, MUTED).next_to(res, DOWN, buff=0.3)
        self.right(note, note.get_center()[1])
        self.play(FadeIn(note), run_time=0.6)
        self.until_phrase("մեր վերջին գիծը շանս չուներ")
        q = self.qplate("B", "P")
        self.kinds({("A", "P"): FRIEND, ("C", "P"): FRIEND, ("D", "P"): STRANGER, ("E", "P"): STRANGER, ("B", "P"): UNKNOWN},
                   extra=[FadeOut(fl), FadeOut(rings2), FadeIn(q)])
        self.play(soft_wiggle(q, 1.5), run_time=0.9)
        self.finish_beat()
        self.play(FadeOut(VGroup(f, tal, n_o, n_b, n_k, res, note, q)), run_time=0.5)

    # beat why_six: 5 > 2 + 2 is the only use of six; with five people 4 = 2 + 2; R(3,3) = 6
    def why_six(self):
        g = self.g
        self.beat("why_six")
        self.kinds({p: UNKNOWN for p in PAIRS}, run_time=0.8)
        self.play(LaggedStart(*[Indicate(g.discs[n], color=INK) for n in NAMES], lag_ratio=0.2), run_time=1.4)
        self.until_phrase("պե-ն ունի հինգ գիծ, իսկ հինգը")
        f1 = tex(r"5>2+2", 44)
        self.right(f1, 1.8)
        self.kinds({(u, "P"): INKED for u in "ABCDE"}, extra=[FadeIn(f1)])
        self.until_phrase("Հինգ մարդու դեպքում")
        f2 = tex(r"4=2+2", 44).next_to(f1, DOWN, buff=0.4)
        self.kinds({**{p: HIDDEN for p in PAIRS if "E" in p}, ("A", "P"): FRIEND, ("B", "P"): FRIEND,
                    ("C", "P"): STRANGER, ("D", "P"): STRANGER}, run_time=1.0,
                   extra=[g.discs["E"].animate.set_opacity(0.15), FadeIn(f2)])
        self.until_phrase("դատողությունը կանգ է առնում")
        tag = tex(r"\geq 3", 34).next_to(f2, RIGHT, buff=0.4)
        cross = Cross(tag, stroke_color=RED, stroke_width=4)
        self.play(FadeIn(tag), run_time=0.4)
        self.play(Create(cross), run_time=0.5)
        self.until_phrase("հնգանկյունն ու հնգաստղը ցույց են տալիս")
        pts5 = pentagon_points(centre=(RX - 1.9, -1.3), radius=0.9)     # at RX - 0.9 the caption ran to x = 7.2
        del pts5["P"]
        p5 = PeopleGraph(pts5, disc=0.06, letters=False, stroke=2)
        p5.set_kinds(PENT)
        cap = VGroup(label("5 մարդ՝", 22), label("միագույն եռանկյուն չկա", 22)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        cap.next_to(p5, RIGHT, buff=0.35)
        self.play(FadeIn(p5), FadeIn(cap), run_time=0.8)
        self.until_phrase("Վեցն ամենափոքր թիվն է")
        r = tex(r"R(3,3)=6", 50, BLUE)
        self.right(r, 1.4)
        self.kinds({p: UNKNOWN for p in PAIRS}, extra=[g.discs["E"].animate.set_opacity(1),
                                                       FadeOut(VGroup(f1, f2, tag, cross)), FadeIn(r)])
        self.until_phrase("Ռամսեյի թիվ")
        rn = label("Ռամսեյի թիվ", 26, MUTED).next_to(r, DOWN, buff=0.25)
        self.play(FadeIn(rn), run_time=0.6)
        self.finish_beat()

    # beat mistakes: examples are not a proof; "mutual" needs all three lines; or three strangers
    def mistakes(self):
        self.beat("mistakes")
        headm = label("Գտեք սխալը", 32, ORANGE).move_to([-4.6, 2.4, 0])
        self.play(FadeIn(headm), run_time=0.5)
        w1 = label("Փորձեցի 10 ներկում, բոլորում կար եռանկյուն, ուրեմն ապացուցված է", 24)
        r1 = label("օրինակներն ապացույց չեն՝ 5 մարդու 1024 ներկումից 1012-ում կա", 22, RED)
        w2 = label("A-B ընկերներ, B-C ընկերներ, ուրեմն A, B, C՝ երեք ընկեր", 24)
        r2 = label("երրորդ գիծը կարող է կապույտ լինել", 22, RED)
        w3 = label("5 գիծ, ուրեմն P-ն ունի 3 ընկեր", 24)
        r3 = label("կամ 3 անծանոթ", 22, RED)
        col = VGroup(w1, r1, w2, r2, w3, r3).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        for r in (r2, r3, r1):
            r.shift(RIGHT * 0.4)
        col.next_to(headm, DOWN, buff=0.45).align_to(headm, LEFT)
        for m in col:
            fit(m, 12.6)
        self.until_phrase("Առաջինը՝ փորձեցի տասը ներկում")
        self.play(FadeIn(w1), run_time=0.6)
        self.until_phrase("Ի՞նչ է մոռացված")
        qm = tex("?", 40, ORANGE).next_to(w1, RIGHT, buff=0.2)
        if qm.get_right()[0] > 6.85:
            qm.next_to(w1, DOWN, buff=0.05).align_to(w1, RIGHT)
        self.play(FadeIn(qm), run_time=0.4)
        self.play(Indicate(qm, color=ORANGE), run_time=1.0)
        self.until_phrase("Օրինակներն ապացույց չեն")
        self.play(FadeOut(qm), w1.animate.set_color(RED), FadeIn(r1), run_time=0.7)
        self.until_phrase("բայց պնդումը սխալ է")
        pts5 = pentagon_points(centre=(5.6, 1.15), radius=0.55)
        del pts5["P"]
        p5 = PeopleGraph(pts5, disc=0.05, letters=False, stroke=2)
        p5.set_kinds(PENT)
        self.play(FadeIn(p5), run_time=0.6)
        self.until_phrase("Երկրորդը՝ ա-ն և բե-ն ընկերներ են")
        tri = tri_mob((FRIEND, FRIEND, STRANGER), r=0.38, centre=(5.6, -0.25))
        self.play(FadeIn(w2), FadeIn(tri[0]), run_time=0.6)
        self.play(FadeIn(tri[1]), run_time=0.5)
        self.until_phrase("ա-ի և ցե-ի միջև գիծը կարող է կապույտ լինել")
        self.play(Create(tri[2]), w2.animate.set_color(RED), FadeIn(r2), run_time=0.8)
        self.until_phrase("Երրորդը՝ հինգ գիծ")
        st = mini_star([FRIEND] + [STRANGER] * 4, centre=np.array([5.6, -1.75, 0]))
        self.play(FadeIn(w3), FadeIn(st), run_time=0.6)
        self.until_phrase("նրանք կարող են անծանոթներ լինել")
        st2 = mini_star([FRIEND] + [STRANGER] * 4, centre=np.array([5.6, -1.75, 0]), thick=STRANGER)
        self.play(FadeTransform(st, st2), w3.animate.set_color(RED), FadeIn(r3), run_time=0.8)
        self.finish_beat()

    # beat takeaway
    def takeaway(self):
        self.beat("takeaway")
        k1 = VGroup(Line(LEFT * 0.25, RIGHT * 0.25, color=ORANGE, stroke_width=6),
                    DashedLine(LEFT * 0.25, RIGHT * 0.25, color=BLUE, stroke_width=5, dash_length=0.1)).arrange(RIGHT, buff=0.15)
        rows = [VGroup(k1, label("մարդիկ՝ կետեր, զույգը՝ երկու գույներից մեկի գիծ", 26)).arrange(RIGHT, buff=0.3),
                VGroup(mini_star([FRIEND] * 3 + [STRANGER] * 2, thick=FRIEND),
                       label("5 գիծ՝ գոնե 3-ը մեկ գույնի (Դիրիխլեի սկզբունք)", 26)).arrange(RIGHT, buff=0.3),
                VGroup(self.kite((FRIEND, STRANGER, STRANGER), (0, 0)).scale(0.8),
                       label("ներսում այդ գույնի գիծ՝ եռանկյուն, չկա՝ մյուս գույնի եռանկյուն", 24)).arrange(RIGHT, buff=0.3),
                line("5-ով չի ստացվում,", "$R(3,3)=6$", text_size=26, tex_size=36)]
        card = takeaway_card(rows).move_to([0, -0.2, 0])
        self.play(FadeIn(card[0]), run_time=0.5)
        self.until_phrase("Մարդիկ կետեր են")
        self.play(FadeIn(rows[0]), run_time=0.6)
        self.until_phrase("Ֆիքսենք մեկ կետ")
        self.play(FadeIn(rows[1]), run_time=0.6)
        self.until_phrase("Նայենք այդ երեքի ներսը")
        self.play(FadeIn(rows[2]), run_time=0.6)
        self.until_phrase("Վեցն ամենափոքր թիվն է, որի համար սա")
        self.play(FadeIn(rows[3]), run_time=0.6)
        self.finish_beat()
        self.wait(1.5)

    # beats final_ask / final_answer: 10 people: 3 mutual friends or 4 mutual strangers
    def final_task(self):
        self.beat("final_ask")
        names = ["P"] + [str(i) for i in range(1, 10)]
        pts = circle_points(names, (-3.5, -0.45), 2.35, start=180)
        g = PeopleGraph(pts, disc=0.2, letters=False, stroke=2.5)
        g.set_kinds({p: HIDDEN for p in g.all_pairs()})
        self.until_phrase("Տասը մարդ, նորից")
        self.add(g.line_group)
        self.play(LaggedStart(*[FadeIn(g.discs[n], scale=0.5) for n in names], lag_ratio=0.12), run_time=1.4)
        t10 = label("10 մարդ", 26)
        self.right(t10, 2.4)
        self.play(FadeIn(t10), run_time=0.4)
        self.until_phrase("Ապացուցեք, որ կան երեք")
        goal = line("Ապացուցեք՝", "3", "ընկեր կամ", "4", "անծանոթ", text_size=24, tex_size=34)
        goal.next_to(t10, DOWN, buff=0.25)
        self.right(goal, goal.get_center()[1])
        self.play(FadeIn(goal), run_time=0.7)
        self.until_phrase("որն ունի ինը գիծ")
        mk = g.marker("P", r=0.2)
        others = names[1:]
        nine = plate(tex("9", 32)).move_to(g.pts["P"] + LEFT * 0.55)
        self.play(FadeIn(mk), *[a for u in others for a in g.kind_anims({g.key("P", u): UNKNOWN})], FadeIn(nine), run_time=1.0)
        self.until_phrase("Եթե նրանցից առավելագույնը երեքն են")
        self.play(*[a for u in others[:3] for a in g.kind_anims({g.key("P", u): FRIEND})], run_time=0.8)
        q = label("առավելագույնը 3 ընկեր՝ գոնե քանի՞ անծանոթ", 24)
        card, rows = predict_card(q, [tex("4", 36), tex("5", 36), tex("6", 36)], compact=True)
        self.right(card, -0.9)
        self.until_phrase("չորս, հինգ, թե՞ վեց")
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
        self.until_phrase("Կանգնեցրեք տեսանյութը և փորձեք")
        self.play(Indicate(card[1][0], color=ORANGE), run_time=0.8)
        self.finish_beat()
        self.ring(card)

        self.beat("final_answer")
        mark = right_mark(rows[2])
        self.play(Create(mark), run_time=0.6)
        self.until_phrase("Վեց՝ ինը հանած երեք")
        f = tex("9-3=6", 40)
        self.right(f, 0.9)
        self.play(FadeOut(card), FadeOut(mark), *[a for u in others[3:] for a in g.kind_anims({g.key("P", u): STRANGER})],
                  FadeIn(f), run_time=0.9)
        self.until_phrase("Հինգն իննի մեծամասնությունն է")
        n5 = VGroup(tex(r"5:\ \lceil 9/2\rceil", 30, MUTED), tex(r"4:\ 4>3", 30, MUTED)).arrange(DOWN, buff=0.15).next_to(f, DOWN, buff=0.3)
        self.play(FadeIn(n5), run_time=0.6)
        self.until_phrase("Ուրեմն երկու դեպք")
        cases = VGroup(line("Դեպք 1՝", "$\\geq 4$", "ընկեր", text_size=24, tex_size=32, color=ORANGE),
                       line("Դեպք 2՝", "$\\geq 6$", "անծանոթ", text_size=24, tex_size=32, color=BLUE)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        self.right(cases, -0.4)
        self.play(FadeOut(VGroup(n5, f, nine)), FadeIn(cases), run_time=0.7)
        self.until_phrase("Առաջին՝ պե-ն ունի գոնե չորս ընկեր")
        four = others[:4]
        self.play(*g.kind_anims({g.key("P", u): (FRIEND if u in four else OFF) for u in others}),
                  Indicate(cases[0], color=ORANGE), run_time=0.9)
        rings = VGroup(*[g.ring(u, ORANGE, r=0.3) for u in four])
        self.play(Create(rings), run_time=0.6)
        self.until_phrase("Եթե նրանցից որևէ երկուսն ընկերներ են")
        fl = g.fill("P", four[0], four[1], ORANGE)
        self.play(*g.kind_anims({g.key(four[0], four[1]): FRIEND}), FadeIn(fl), run_time=0.8)
        self.until_phrase("Եթե ոչ մի երկուսն ընկերներ չեն")
        quad = Polygon(*[g.pts[u] for u in four], stroke_width=0, fill_color=BLUE, fill_opacity=0.25).set_z_index(-1)
        self.play(FadeOut(fl), *g.kind_anims({g.key(a, b): STRANGER for a, b in combinations(four, 2)}), FadeIn(quad),
                  run_time=1.0)
        self.until_phrase("Երկրորդ՝ պե-ն ունի գոնե վեց անծանոթ")
        six = others[3:]
        reset = {g.key(a, b): HIDDEN for a, b in combinations(four, 2)}
        reset.update({g.key("P", u): (STRANGER if u in six else OFF) for u in others})
        self.play(FadeOut(quad), FadeOut(rings), *g.kind_anims(reset), Indicate(cases[1], color=BLUE), run_time=1.0)
        self.until_phrase("այսօրվա թեորեմը տալիս է")
        mapping = dict(zip("ABCDEP", six))
        inner = {g.key(mapping[a], mapping[b]): k for (a, b), k in S1.items()}
        frame = SurroundingRectangle(VGroup(*[g.discs[u] for u in six]), color=MUTED, buff=0.2, corner_radius=0.1)
        thm = label("այսօրվա թեորեմը", 24, MUTED).next_to(frame, UP, buff=0.1)
        self.play(*g.kind_anims(inner), Create(frame), FadeIn(thm), run_time=1.2)
        u, v, w, k = [t for t in one_colour_triangles(S1, NAMES) if t[3] == STRANGER][0]
        tri = [mapping[u], mapping[v], mapping[w]]
        flb = g.fill(*tri, BLUE)
        self.play(FadeIn(flb), run_time=0.6)
        self.until_phrase("պե-ի հետ միասին չորս անծանոթ են")
        quad2 = Polygon(g.pts["P"], *[g.pts[x] for x in tri], stroke_width=0, fill_color=BLUE, fill_opacity=0.2).set_z_index(-1)
        self.play(Indicate(VGroup(*[g.line("P", x) for x in tri]), color=BLUE), FadeIn(quad2), run_time=1.0)
        self.until_phrase("Երկու դեպքում էլ")
        done = line("Երկու դեպքում էլ", "$\\checkmark$", text_size=26, tex_size=36, color=BLUE).next_to(cases, DOWN, buff=0.45)
        self.right(done, done.get_center()[1])
        self.play(FadeIn(done), run_time=0.6)
        self.finish_beat()
        self.wait(3.0)
