"""Narrated video 1 of the discrete counting series (plan: discrete/videos/PLAN.md, DECISIONS #42): monotone lattice
paths from O(0,0) to A(7,8) through the checkpoint (3,4), Practice 6 #8 of the site. A path is a word of R and U, a
word is a choice of places (C(a+b, a)); cut at the checkpoint and multiply, 35 * 70 = 2450; the left + below fill as
a second road (x35 past the checkpoint); add versus multiply; Pascal's triangle; find-the-slip; one final task
((3,4) or (5,6): 2450 + 2772 - 1260 = 3962). Two predict cards. Every number is computed here; the plan's numbers
are checked in discrete/videos/check_plan_numbers.py.

Steps (from animations/). The owner said no voice yet (Q5), so the video is checked as a silent draft:
    uv run python tools/non_essential/draft_narration.py narration/lattice_paths.hy.json
    uv run python tools/non_essential/check_anchors.py scenes/lattice_paths_narrated.py narration/lattice_paths.hy.json
    NARRATION_DRAFT=1 uv run python tools/render_check.py scenes/lattice_paths_narrated.py LatticePathsNarrated
Voice later (after the owner's OK): tts_gemini.py beats, soften_breaths.py, level_narration.py as in README.md.
Length follows the narration, about 10 min with the two thinking rings and the final task.
"""
import sys
from math import comb
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DL, DOWN, LEFT, RIGHT, UL, UP, UR, Arrow, Circle, Circumscribe, Create, Cross, FadeIn, FadeOut,
    FadeTransform, Indicate, LaggedStart, Line, Rectangle, SurroundingRectangle, VGroup,
)

from _analysis import line  # noqa: E402
from _discrete import (  # noqa: E402
    BLUE, INK, MUTED, ORANGE, RED, DiscreteNarrated, Grid, all_words, fit, label, pascal_counts, path_mob,
    path_steps, plate, predict_card, right_mark, slots, takeaway_card, tex, title, word_tex,
)
from narration import soft_wiggle  # noqa: E402

A_PT = (7, 8)
CHECK = (3, 4)
SECOND = (5, 6)
PANEL_X = 2.5                      # centre of the right-hand panel
RNG = np.random.default_rng(509)

# every number of the video, computed (the plan's check script brute-forces the same ones)
N_ALL = comb(15, 7)                                    # 6435
N_LEG1 = comb(3 + 4, 3)                                # 35
N_LEG2 = comb(4 + 4, 4)                                # 70
N_THROUGH = N_LEG1 * N_LEG2                            # 2450
N_SECOND = comb(5 + 6, 5) * comb(2 + 2, 2)             # 462 * 6 = 2772
N_BOTH = N_LEG1 * comb(2 + 2, 2) * comb(2 + 2, 2)      # 35 * 6 * 6 = 1260
N_OR = N_THROUGH + N_SECOND - N_BOTH                   # 3962
assert (N_ALL, N_LEG1, N_LEG2, N_THROUGH, N_SECOND, N_BOTH, N_OR) == (6435, 35, 70, 2450, 2772, 1260, 3962)


def rand_word(a, b):
    """A random word with a R's and b U's (seeded)."""
    w = np.array(["R"] * a + ["U"] * b)
    RNG.shuffle(w)
    return "".join(w)


def ring_at(grid, pt, color=ORANGE, r=0.17):
    return Circle(radius=r, color=color, stroke_width=5).move_to(grid.p(*pt))


def spaced(n):
    """A number for MathTex with thin spaces between thousands groups only from 5 digits on (the site writes
    2450, 6435, but 225\\,225)."""
    s = str(n)
    if len(s) <= 4:
        return s
    groups = []
    while s:
        groups.insert(0, s[-3:])
        s = s[:-3]
    return r"\,".join(groups)


class LatticePathsNarrated(DiscreteNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "lattice_paths"

    # ---- building blocks

    def big_grid(self):
        g = Grid(7, 8, unit=0.6).move_to([-4.3, -0.45, 0])
        lo = tex("O", 32).next_to(g.p(0, 0), DL, buff=0.1)
        la = tex("A(7,8)", 30).next_to(g.p(*A_PT), UR, buff=0.08)
        return g, VGroup(lo, la)

    def sub_rect(self, g, x0, y0, x1, y1, color):
        lo, hi = g.p(x0, y0), g.p(x1, y1)
        return Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1], stroke_width=0, fill_color=color,
                         fill_opacity=0.16).move_to((lo + hi) / 2)

    def numbers_on(self, g, counts, offset=(0, 0), size=28, color=INK):
        """Plated numbers on the nodes of g: counts[(x, y)] at node (x - offset[0], y - offset[1])."""
        out = {}
        for (x, y), v in counts.items():
            out[x, y] = plate(tex(str(v), size, color)).move_to(g.p(x - offset[0], y - offset[1]))
        return out

    def right(self, mob, y):
        """Centre mob in the right-hand panel at height y; a mob wider than the panel (x from -1.9 to 6.85) is shrunk
        and pushed left of the frame edge (the first draft's final card ran to x = 7.23)."""
        fit(mob, 8.7)
        mob.move_to([PANEL_X, y, 0])
        if mob.get_right()[0] > 6.85:
            mob.shift(LEFT * (mob.get_right()[0] - 6.85))
        return mob

    # ---- the video

    def construct(self):
        self.head = title("Ցանցային ճանապարհներ՝ բառեր և ստուգակետ")
        self.add(self.head)
        self.hook()
        self.small()
        self.word()
        self.both_ways()
        self.fade_all(keep=[self.head])
        self.positions()
        self.fade_all(keep=[self.head])
        self.general()
        self.split()
        self.leg_one()
        self.leg_two()
        self.multiply()
        self.fade_all(keep=[self.head])
        self.fill_check()
        self.fade_all(keep=[self.head])
        self.add_vs_mult()
        self.fade_all(keep=[self.head])
        self.pascal()
        self.fade_all(keep=[self.head])
        self.mistakes()
        self.fade_all(keep=[self.head])
        self.takeaway()
        self.fade_all(keep=[self.head])
        self.final_task()

    # beat hook: the problem, the grid, a step right and up, the checkpoint, thousands of paths
    def hook(self):
        self.beat("hook")
        g, names = self.big_grid()
        stmt = VGroup(line("Հաշվեք", "$O(0,0)$", "-ից", "$A(7,8)$", "տանող", text_size=26, tex_size=32),
                      label("մոնոտոն ճանապարհները, որոնք անցնում են", 26),
                      line("$(3,4)$", "կետով։", text_size=26, tex_size=32),
                      label("Քայլ՝ մեկ միավոր աջ կամ վեր", 24, MUTED)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        self.right(stmt, 1.75)
        self.play(FadeIn(stmt), Create(g.lines), FadeIn(g.nodes), FadeIn(names), run_time=1.6)
        self.until_phrase("Ամեն քայլով շարժվում ենք")
        o = g.p(0, 0)
        arr = VGroup(Arrow(o, g.p(1, 0), buff=0, color=BLUE, stroke_width=6, max_tip_length_to_length_ratio=0.35),
                     Arrow(o, g.p(0, 1), buff=0, color=BLUE, stroke_width=6, max_tip_length_to_length_ratio=0.35))
        tags = VGroup(label("աջ", 24, BLUE).next_to(arr[0], DOWN, buff=0.12),
                      label("վեր", 24, BLUE).next_to(arr[1], RIGHT, buff=0.1).shift(UP * 0.12))  # left of it is off-frame
        self.play(Create(arr), FadeIn(tags), run_time=1.0)
        self.until_phrase("Պատկերացրեք քաղաքի փողոցներ")
        first = path_mob(g, rand_word(7, 8))
        self.play(FadeOut(arr), FadeOut(tags), Create(first), run_time=2.2)
        self.until_phrase("Քանի՞ այդպիսի ճանապարհ է անցնում երեք, չորս կետով")
        ring = ring_at(g, CHECK)
        cname = tex("(3,4)", 28, ORANGE).next_to(ring, UL, buff=0.02)
        self.play(Create(ring), FadeIn(cname), run_time=0.8)
        self.play(soft_wiggle(VGroup(ring, cname), 1.3), run_time=1.0)
        self.until_phrase("Ճանապարհները հազարավոր են")
        count = tex("1", 40, MUTED).next_to(stmt, DOWN, buff=0.6)
        self.play(FadeOut(first), FadeIn(count), run_time=0.4)
        for i in range(2, 12):
            p = path_mob(g, rand_word(7, 8), width=5)
            new = tex(str(i), 40, MUTED).move_to(count)
            self.play(Create(p), FadeTransform(count, new, stretch=False), run_time=0.35)
            count = new
            self.play(FadeOut(p), run_time=0.15)
        dots = tex(r"\dots\ ?", 40, MUTED).next_to(count, RIGHT, buff=0.2)
        self.play(FadeIn(dots), run_time=0.4)
        self.until_phrase("Պետք է հաշվել առանց նկարելու")
        goal = label("Հաշվել՝ առանց նկարելու", 28, ORANGE).next_to(count, DOWN, buff=0.5).set_x(PANEL_X)
        self.play(FadeIn(goal), run_time=0.7)
        self.finish_beat()
        self.g, self.names, self.ring_mob, self.cname = g, names, ring, cname
        self.play(FadeOut(VGroup(g, names, ring, cname, stmt, count, dots, goal)), run_time=0.6)

    # beat small: the 2 x 2 case, all six paths listed into mini grids
    def small(self):
        self.beat("small")
        sg = Grid(2, 2, unit=1.0).move_to([-4.3, 0.2, 0])
        sn = VGroup(tex("O", 32).next_to(sg.p(0, 0), DL, buff=0.1), tex("(2,2)", 30).next_to(sg.p(2, 2), UR, buff=0.08))
        self.play(FadeIn(sg), FadeIn(sn), run_time=0.8)
        self.words = all_words(2, 2)                       # RRUU, RURU, RUUR, URRU, URUR, UURR
        minis = VGroup(*[Grid(2, 2, unit=0.42) for _ in range(6)]).arrange_in_grid(rows=2, cols=3, buff=(1.0, 1.15))
        minis.move_to([PANEL_X, 0.45, 0])
        nums = VGroup(*[tex(str(i + 1), 26, MUTED).next_to(m, UP, buff=0.12) for i, m in enumerate(minis)])
        self.until_phrase("Այստեղ ճանապարհները կարելի է թվարկել")
        self.play(FadeIn(minis), FadeIn(nums), run_time=0.8)
        mini_paths = VGroup()
        for i, w in enumerate(self.words):
            if i == 0:
                self.until_phrase("Առաջինը՝ երկու քայլ աջ")
            elif i == 1:
                self.until_phrase("Երկրորդը, երրորդը")
            steps = path_steps(sg, w)
            self.play(LaggedStart(*[Create(s) for s in steps], lag_ratio=0.8), run_time=1.4 if i == 0 else 0.7)
            mp = path_mob(minis[i], w, width=5)
            self.play(FadeTransform(steps, mp), run_time=0.45)
            mini_paths.add(mp)
        self.until_phrase("Ընդամենը վեց ճանապարհ")
        six = tex("6", 48, BLUE).next_to(minis, DOWN, buff=0.5)
        self.play(FadeIn(six), LaggedStart(*[Indicate(m, color=BLUE, scale_factor=1.08) for m in mini_paths],
                                           lag_ratio=0.15), run_time=1.4)
        self.until_phrase("Բայց ինչպե՞ս համոզվենք")
        q = tex("?", 60, ORANGE).next_to(six, RIGHT, buff=0.3)
        self.play(FadeIn(q, scale=1.5), run_time=0.6)
        self.finish_beat()
        self.sg, self.sn, self.minis, self.nums, self.mini_paths, self.six, self.q = sg, sn, minis, nums, mini_paths, six, q

    # beat word: steps written as letters; every path to (2,2) has two R and two U
    def word(self):
        self.beat("word")
        sg = self.sg
        letters = word_tex("RRUU", 48).next_to(sg, DOWN, buff=0.55)
        gloss = line(r"$\mathrm{R}$", "՝ աջ քայլ,", r"$\mathrm{U}$", "՝ վեր քայլ", text_size=26, tex_size=34)
        gloss.next_to(letters, DOWN, buff=0.4)
        self.play(FadeOut(self.q), FadeOut(self.six), run_time=0.5)
        self.until_phrase("Աջ քայլն էկրանին նշված է մի տառով")
        self.play(FadeIn(gloss), run_time=0.7)
        self.until_phrase("Առաջին ճանապարհը դառնում է")
        steps = path_steps(sg, "RRUU")
        for i in range(4):
            self.play(Create(steps[i]), FadeIn(letters[i], shift=UP * 0.15), run_time=0.6)
        self.until_phrase("Յուրաքանչյուր ճանապարհ դեպի երկու, երկու կետը")
        mini_words = VGroup(*[word_tex(w, 28).next_to(m, DOWN, buff=0.14) for w, m in zip(self.words, self.minis)])
        self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.1) for w in mini_words], lag_ratio=0.25), run_time=2.0)
        self.until_phrase("Ինչո՞ւ ճիշտ երկու աջ")
        self.play(soft_wiggle(VGroup(letters[0], letters[1]), 1.4), run_time=1.0)
        self.until_phrase("Որովհետև աջ քայլերի թիվը")
        self.play(Circumscribe(self.sn[1], color=ORANGE, buff=0.08, stroke_width=3), run_time=1.2)
        self.finish_beat()
        self.letters, self.steps, self.gloss, self.mini_words = letters, steps, gloss, mini_words

    # beat both_ways: a word draws exactly one path; six words, six paths; the one-to-one matching
    def both_ways(self):
        self.beat("both_ways")
        sg = self.sg
        self.play(FadeOut(self.steps), FadeOut(self.letters), run_time=0.5)
        self.until_phrase("օրինակ՝ վեր, վեր, աջ, աջ")
        w = "UURR"
        letters = word_tex(w, 48).move_to(self.letters)
        self.play(FadeIn(letters), run_time=0.6)
        self.until_phrase("Կարդանք այն տառ առ տառ")
        steps = path_steps(sg, w)
        for i in range(4):
            self.play(Indicate(letters[i], color=BLUE, scale_factor=1.4), Create(steps[i]), run_time=0.6)
        self.until_phrase("Վեց բառ և վեց ճանապարհ")
        self.play(LaggedStart(*[Indicate(VGroup(m, w_), color=BLUE, scale_factor=1.06)
                                for m, w_ in zip(self.mini_paths, self.mini_words)], lag_ratio=0.2), run_time=2.0)
        self.until_phrase("Սա կոչվում է փոխմիարժեք համապատասխանություն")
        pair = VGroup(label("ճանապարհ", 28), tex(r"\longleftrightarrow", 44), label("բառ", 28)).arrange(RIGHT, buff=0.3)
        name = label("փոխմիարժեք համապատասխանություն", 26, ORANGE)
        box = VGroup(pair, name).arrange(DOWN, buff=0.2).next_to(self.minis, DOWN, buff=0.75).set_x(PANEL_X)
        box = VGroup(box, SurroundingRectangle(box, color=ORANGE, buff=0.18, corner_radius=0.1, stroke_width=2.5))
        self.play(FadeIn(box), run_time=0.8)
        self.until_phrase("Ուրեմն ճանապարհներ հաշվելու փոխարեն")
        self.play(soft_wiggle(pair, 1.25), run_time=1.0)
        self.finish_beat()

    # beat positions: a word is a choice of 2 places out of 4
    def positions(self):
        self.beat("positions")
        sl = slots(4, w=0.8, h=0.9).move_to([0, 1.3, 0])
        self.play(FadeIn(sl), run_time=0.7)          # from the first words: the draft opened this beat on an empty screen
        self.until_phrase("Բառն ունի չորս դիրք")
        self.play(LaggedStart(*[Indicate(n, color=ORANGE, scale_factor=1.5) for n in sl[1]], lag_ratio=0.3), run_time=1.0)
        self.until_phrase("Բավական է ընտրել")
        boxes = sl[0]

        def fill(word):
            return VGroup(*[tex(rf"\mathrm{{{c}}}", 48, BLUE if c == "R" else INK).move_to(b)
                            for c, b in zip(word, boxes)])
        cur = fill("RURU")
        r_only = VGroup(cur[0], cur[2])
        u_only = VGroup(cur[1], cur[3])
        self.play(LaggedStart(*[FadeIn(m, scale=1.3) for m in r_only], lag_ratio=0.4), run_time=1.0)
        self.play(FadeIn(u_only), run_time=0.6)
        for w in ("RRUU", "RUUR", "URRU", "URUR", "UURR"):
            nxt = fill(w)
            self.play(FadeOut(cur), FadeIn(nxt), run_time=0.5)
            cur = nxt
            self.wait(0.15)
        self.until_phrase("զուգորդություն չորսից երկուական է")
        f = tex(r"\binom{4}{2}=\frac{4\cdot 3}{2}", 48).next_to(sl, DOWN, buff=0.7)
        self.play(FadeIn(f), run_time=0.8)
        self.until_phrase("Ստանում ենք վեց")
        six = tex("=6", 48, BLUE).next_to(f, RIGHT, buff=0.15)
        self.play(FadeIn(six), run_time=0.5)
        self.play(soft_wiggle(six, 1.4), run_time=0.9)
        self.until_phrase("Էկրանին տեսնում եք նաև դասախոսության նշանակումը")
        lect = line("Դասախոսությունում՝", r"$C_4^2=\binom{4}{2}$", text_size=26, tex_size=38, color=MUTED)
        lect.next_to(VGroup(f, six), DOWN, buff=0.6)
        self.play(FadeIn(lect), run_time=0.8)
        self.finish_beat()

    # beat general: C(a+b, a) = C(a+b, b); O to A: C(15,7) = C(15,8) = 6435
    def general(self):
        self.beat("general")
        g, names = self.big_grid()
        self.g, self.names = g, names
        self.play(Create(g.lines), FadeIn(g.nodes), FadeIn(names), run_time=1.2)
        self.until_phrase("Կետին հասնելու համար")
        r1 = line("Կետ՝", "$(a,b)$", text_size=28, tex_size=36)
        r2 = line("$a$", "աջ և", "$b$", "վեր քայլ, ընդամենը", "$a+b$", text_size=26, tex_size=34)
        rows = VGroup(r1, r2).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        self.right(rows, 2.0)
        self.play(FadeIn(r1), run_time=0.6)
        self.play(FadeIn(r2), run_time=0.8)
        self.until_phrase("Քայլերի ընդհանուր թվից")
        fa = tex(r"\binom{a+b}{a}", 46, BLUE)
        fb = tex(r"=\binom{a+b}{b}", 46)
        fab = VGroup(fa, fb).arrange(RIGHT, buff=0.15).next_to(rows, DOWN, buff=0.45).set_x(PANEL_X)
        self.play(FadeIn(fa), run_time=0.7)
        self.until_phrase("Կարելի էր ընտրել նաև վեր քայլերի դիրքերը")
        self.play(FadeIn(fb), run_time=0.7)
        self.until_phrase("Օ կետից Ա կետ տանում է տասնհինգ քայլ")
        w = rand_word(7, 8)
        sample = path_steps(g, w, width=6)
        wt = fit(word_tex(w, 32), 7.6).next_to(fab, DOWN, buff=0.5).set_x(PANEL_X)
        self.play(LaggedStart(*[Create(s) for s in sample], lag_ratio=0.6), LaggedStart(*[FadeIn(c) for c in wt],
                                                                                       lag_ratio=0.6), run_time=3.0)
        self.until_phrase("Զուգորդություն տասնհինգից յոթական")
        f = tex(r"\binom{15}{7}=\binom{15}{8}", 46).next_to(wt, DOWN, buff=0.45).set_x(PANEL_X - 0.6)
        self.play(FadeIn(f), run_time=0.8)
        self.until_phrase("Դա վեց հազար")
        n = tex(f"={N_ALL}", 46, BLUE).next_to(f, RIGHT, buff=0.15)
        self.play(FadeIn(n), run_time=0.5)
        self.play(soft_wiggle(n, 1.3), run_time=0.9)
        self.finish_beat()
        self.play(FadeOut(VGroup(rows, fab, wt, f, n, sample)), run_time=0.6)

    # beat split: a path through (3,4) cut into two pieces
    def split(self):
        self.beat("split")
        g = self.g
        self.until_phrase("Վերցնենք երեք, չորս կետով անցնող")
        self.ring_mob = ring_at(g, CHECK)
        self.cname = tex("(3,4)", 28, ORANGE).next_to(self.ring_mob, UL, buff=0.02)
        self.leg1_w, self.leg2_w = "RURUURU", "RURRUURU"     # the words drawn on the site's picture
        self.leg1 = path_mob(g, self.leg1_w, color=BLUE)
        self.leg2 = path_mob(g, self.leg2_w, color=INK, start=CHECK)
        self.play(Create(self.ring_mob), FadeIn(self.cname), run_time=0.7)
        self.play(Create(self.leg1), run_time=1.5)
        self.play(Create(self.leg2), run_time=1.5)
        self.until_phrase("կտրենք այն այդ կետում")
        self.play(Indicate(self.ring_mob, color=ORANGE, scale_factor=1.6), run_time=1.0)
        self.play(self.leg2.animate.shift(UR * 0.12), run_time=0.5)
        self.play(self.leg2.animate.shift(-UR * 0.12), run_time=0.5)
        self.until_phrase("Առաջին կտորը Օ կետից")
        k1 = VGroup(Line(LEFT * 0.35, RIGHT * 0.35, color=BLUE, stroke_width=7), label("առաջին կտոր", 26, BLUE))
        k1.arrange(RIGHT, buff=0.2)
        k2 = VGroup(Line(LEFT * 0.35, RIGHT * 0.35, color=INK, stroke_width=7), label("երկրորդ կտոր", 26, INK))
        k2.arrange(RIGHT, buff=0.2)
        self.legend = VGroup(k1, k2).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        self.right(self.legend, 2.2)
        self.play(FadeIn(k1), Indicate(self.leg1, color=BLUE), run_time=1.0)
        self.until_phrase("երկրորդը՝ երեք, չորս կետից Ա կետ")
        self.play(FadeIn(k2), Indicate(self.leg2, color=INK), run_time=1.0)
        self.finish_beat()

    # beat leg1: 3 right, 4 up: C(7,3) = 35
    def leg_one(self):
        self.beat("leg1")
        g = self.g
        self.rect1 = self.sub_rect(g, 0, 0, 3, 4, BLUE)
        r = line("$3$", "աջ,", "$4$", "վեր, ընդամենը", "$7$", "քայլ", text_size=26, tex_size=34)
        r.next_to(self.legend, DOWN, buff=0.5).set_x(PANEL_X)
        self.play(FadeIn(self.rect1), FadeIn(r), run_time=0.9)
        # count the steps on the drawn first piece (the draft held this beat still for 8 s)
        steps = path_steps(g, self.leg1_w, color=BLUE, width=9)
        rights = VGroup(*[s for s, c in zip(steps, self.leg1_w) if c == "R"])
        ups = VGroup(*[s for s, c in zip(steps, self.leg1_w) if c == "U"])
        self.play(LaggedStart(*[Indicate(s, color=ORANGE, scale_factor=1.0) for s in rights], lag_ratio=0.5),
                  Indicate(r[0], color=ORANGE), run_time=1.4)
        self.play(LaggedStart(*[Indicate(s, color=ORANGE, scale_factor=1.0) for s in ups], lag_ratio=0.5),
                  Indicate(r[2], color=ORANGE), run_time=1.6)
        self.until_phrase("զուգորդություն յոթից երեքական")
        self.res1 = tex(r"\binom{7}{3}", 44, BLUE).next_to(r, DOWN, buff=0.4).set_x(PANEL_X - 0.4)
        self.play(FadeIn(self.res1), run_time=0.7)
        self.until_phrase("Դա երեսունհինգ է")
        n = tex(f"={N_LEG1}", 44, BLUE).next_to(self.res1, RIGHT, buff=0.15)
        self.play(FadeIn(n), run_time=0.5)
        self.finish_beat()
        self.res1 = VGroup(self.res1, n)
        self.leg1_row = r

    # beats leg2_ask / leg2_answer: the predict card, then 4 and 4: C(8,4) = 70
    def leg_two(self):
        g = self.g
        self.play(FadeOut(self.leg1_row), self.res1.animate.scale(0.8).move_to([5.6, 2.55, 0]),
                  FadeOut(self.legend), run_time=0.6)
        self.beat("leg2_ask")
        q = line("Քանի՞ աջ և քանի՞ վեր քայլ՝", r"$(3,4)\to A(7,8)$", text_size=26, tex_size=32)
        opts = [line("$4$", "աջ և", "$4$", "վեր", text_size=26, tex_size=34),
                line("$7$", "աջ և", "$8$", "վեր", text_size=26, tex_size=34),
                line("$3$", "աջ և", "$4$", "վեր", text_size=26, tex_size=34)]
        card, rows = predict_card(q, opts)
        self.right(card, -0.2)
        self.until_phrase("Տարբերակներն էկրանին են")
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
        self.finish_beat()
        self.ring(card)

        self.beat("leg2_answer")
        mark = right_mark(rows[0])
        self.play(Create(mark), run_time=0.7)
        self.until_phrase("Աջ քայլերի թիվը յոթ հանած երեք է")
        why = tex(r"7-3,\ \ 8-4", 30, BLUE).next_to(mark, RIGHT, buff=0.25)
        if why.get_right()[0] > 6.8:
            why.next_to(mark, DOWN, buff=0.1)
        self.play(FadeIn(why), run_time=0.6)
        self.until_phrase("Յոթ և ութը Օ կետից")
        t1 = label("Օ կետից", 22, RED).next_to(rows[1], RIGHT, buff=0.3)
        self.play(rows[1].animate.set_opacity(0.45), FadeIn(t1), run_time=0.6)
        self.until_phrase("իսկ երեք և չորսը՝ հենց ստուգակետի")
        t2 = label("ստուգակետի կոորդինատները", 22, RED).next_to(rows[2], RIGHT, buff=0.3)
        self.play(rows[2].animate.set_opacity(0.45), FadeIn(t2), run_time=0.6)
        self.until_phrase("Երկրորդ կտորը նույնպես ճանապարհ է")
        self.rect2 = self.sub_rect(g, 3, 4, 7, 8, INK)
        o2 = g.p(*CHECK)
        axes2 = VGroup(Arrow(o2, g.p(7.6, 4), buff=0, color=MUTED, stroke_width=3, max_tip_length_to_length_ratio=0.06),
                       Arrow(o2, g.p(3, 8.6), buff=0, color=MUTED, stroke_width=3, max_tip_length_to_length_ratio=0.06))
        n4a = tex("4", 28, INK).next_to(g.p(5, 4), DOWN, buff=0.12)
        n4b = tex("4", 28, INK).next_to(g.p(3, 6), LEFT, buff=0.12).shift(RIGHT * 0.02)
        self.play(FadeOut(VGroup(card, mark, why, t1, t2)), FadeIn(self.rect2), Create(axes2), run_time=1.0)
        self.play(FadeIn(n4a), FadeIn(n4b), run_time=0.6)
        # count the second piece's steps on the path (the draft held this still for 9 s)
        steps2 = path_steps(g, self.leg2_w, color=INK, width=9, start=CHECK)
        self.play(LaggedStart(*[Indicate(s, color=ORANGE, scale_factor=1.0) for s, c in zip(steps2, self.leg2_w)
                                if c == "R"], lag_ratio=0.5), Indicate(n4a, color=ORANGE), run_time=1.6)
        self.play(LaggedStart(*[Indicate(s, color=ORANGE, scale_factor=1.0) for s, c in zip(steps2, self.leg2_w)
                                if c == "U"], lag_ratio=0.5), Indicate(n4b, color=ORANGE), run_time=1.6)
        self.until_phrase("զուգորդություն ութից չորսական")
        self.res2 = tex(r"\binom{8}{4}", 44, INK).move_to([PANEL_X - 0.4, 1.2, 0])
        self.play(FadeIn(self.res2), run_time=0.7)
        self.until_phrase("Դա յոթանասուն է")
        n = tex(f"={N_LEG2}", 44, INK).next_to(self.res2, RIGHT, buff=0.15)
        self.play(FadeIn(n), run_time=0.5)
        self.finish_beat()
        self.res2 = VGroup(self.res2, n)
        self.play(FadeOut(VGroup(axes2, n4a, n4b)), self.res2.animate.scale(0.8).next_to(self.res1, DOWN, buff=0.2),
                  run_time=0.6)

    # beats multiply_ask / multiply_answer: 35 * 70 = 2450; 105 adds; 6435 forgets the point
    def multiply(self):
        g = self.g
        self.beat("multiply_ask")
        q = line("Քանի՞ ճանապարհ է անցնում", "$(3,4)$", "կետով։", text_size=26, tex_size=32)
        card, rows = predict_card(q, [tex("105", 36), tex(str(N_THROUGH), 36), tex(str(N_ALL), 36)])
        self.right(card, -0.2)
        self.until_phrase("Տարբերակներն են")
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
        self.finish_beat()
        self.ring(card)

        self.beat("multiply_answer")
        mark = right_mark(rows[1])
        self.play(Create(mark), run_time=0.7)
        self.until_phrase("Ֆիքսենք առաջին կտորը")
        self.play(FadeOut(VGroup(card, mark)), run_time=0.5)
        info = line("երկրորդ կտոր՝", f"${N_LEG2}$", "տարբերակ", text_size=26, tex_size=34)
        self.right(info, 0.9)
        self.play(FadeIn(info), Indicate(self.leg1, color=BLUE), run_time=0.8)
        leg2 = self.leg2
        for _ in range(5):
            nxt = path_mob(g, rand_word(4, 4), color=INK, start=CHECK)
            self.play(FadeOut(leg2), Create(nxt), run_time=0.5)
            leg2 = nxt
        self.until_phrase("Փոխենք առաջին կտորը")
        leg1 = self.leg1
        new1 = path_mob(g, rand_word(3, 4), color=BLUE)
        self.play(FadeOut(leg1), Create(new1), run_time=0.8)
        leg1 = new1
        for _ in range(4):
            nxt = path_mob(g, rand_word(4, 4), color=INK, start=CHECK)
            self.play(FadeOut(leg2), Create(nxt), run_time=0.5)
            leg2 = nxt
        self.leg1, self.leg2 = leg1, leg2
        self.until_phrase("Առաջին կտորի ընտրությունը չի սահմանափակում")
        table = Rectangle(width=3.5, height=1.75, stroke_color=INK, stroke_width=2.5)
        cells = VGroup(*[Line(table.get_corner(UL) + RIGHT * 3.5 * i / 7, table.get_corner(DL) + RIGHT * 3.5 * i / 7,
                              color=MUTED, stroke_width=1) for i in range(1, 7)],
                       *[Line(table.get_corner(UL) + DOWN * 1.75 * j / 5, table.get_corner(UR) + DOWN * 1.75 * j / 5,
                              color=MUTED, stroke_width=1) for j in range(1, 5)])
        tbl = VGroup(table, cells).move_to([PANEL_X, -0.6, 0])
        top = tex(str(N_LEG2), 32, INK).next_to(tbl, UP, buff=0.12)
        side = tex(str(N_LEG1), 32, BLUE).next_to(tbl, LEFT, buff=0.15)
        self.play(FadeOut(info), Create(table), FadeIn(cells), FadeIn(top), FadeIn(side), run_time=1.2)
        self.until_phrase("արտադրյալի կանոնով")
        prod = tex(rf"{N_LEG1}\cdot {N_LEG2}={N_THROUGH}", 44).next_to(tbl, DOWN, buff=0.45)
        box = SurroundingRectangle(prod, color=ORANGE, buff=0.15, corner_radius=0.08, stroke_width=3)
        self.play(FadeIn(prod), run_time=0.8)
        self.play(Create(box), run_time=0.6)
        self.until_phrase("Հարյուր հինգը ստացվում է գումարելիս")
        w1 = VGroup(tex(r"35+70=105", 32, RED), label("կամ մեկ կտոր, կամ մյուսը", 22, RED)).arrange(RIGHT, buff=0.25)
        w1.next_to(prod, DOWN, buff=0.4)
        self.play(FadeIn(w1), run_time=0.7)
        self.until_phrase("Վեց հազար չորս հարյուր երեսունհինգը բոլոր")
        w2 = VGroup(tex(str(N_ALL), 32, RED), label("բոլորը՝ առանց ստուգակետի", 22, RED)).arrange(RIGHT, buff=0.25)
        w2.next_to(w1, DOWN, buff=0.25)
        self.play(FadeIn(w2), run_time=0.7)
        self.finish_beat()

    # beat fill_check: left + below up to (3,4), then x35 past it: A gets 2450
    def fill_check(self):
        self.beat("fill_check")
        b1 = Grid(3, 4, unit=0.85).move_to([-3.6, -0.55, 0])
        self.until_phrase("Յուրաքանչյուր կետի կողքին գրենք")
        self.play(FadeIn(b1), run_time=0.8)
        counts = pascal_counts(3, 4)
        nums = self.numbers_on(b1, counts)
        self.until_phrase("Վերջին քայլը եկել է կամ ձախից")
        tgt = b1.p(2, 3)
        arrows = VGroup(Arrow(b1.p(1, 3), tgt, buff=0.22, color=BLUE, stroke_width=5),
                        Arrow(b1.p(2, 2), tgt, buff=0.22, color=BLUE, stroke_width=5))
        rule = line("թիվ", "$=$", "ձախ", "$+$", "ներքև", text_size=28, tex_size=36)
        self.right(rule, 1.9)
        self.play(Create(arrows), FadeIn(rule), run_time=1.0)
        self.until_phrase("Եզրերին բոլոր թվերը մեկ են")
        edge = [k for k in counts if k[0] == 0 or k[1] == 0]
        self.play(FadeOut(arrows), LaggedStart(*[FadeIn(nums[k]) for k in sorted(edge)], lag_ratio=0.1), run_time=1.4)
        self.until_phrase("Լրացնենք մինչև երեք, չորս կետը")
        for s in range(2, 8):
            diag = [k for k in counts if k[0] > 0 and k[1] > 0 and k[0] + k[1] == s]
            if diag:
                self.play(LaggedStart(*[FadeIn(nums[k], scale=1.2) for k in diag], lag_ratio=0.2), run_time=0.55)
        self.until_phrase("Նորից ստացվեց երեսունհինգ")
        r35 = Circle(radius=0.32, color=ORANGE, stroke_width=4).move_to(b1.p(3, 4))
        self.play(Create(r35), Indicate(nums[3, 4], color=ORANGE, scale_factor=1.3), run_time=1.0)
        self.until_phrase("Իսկ ստուգակետից այն կողմ")
        b2 = Grid(4, 4, unit=0.85).move_to([-3.6, -0.55, 0])
        far = {(x, y): N_LEG1 * comb((x - 3) + (y - 4), x - 3) for x in range(3, 8) for y in range(4, 9)}
        nums2 = self.numbers_on(b2, far, offset=CHECK)
        tags = VGroup(tex("(3,4)", 26, ORANGE).next_to(b2.p(0, 0), DL, buff=0.4),     # clear of the ring
                      tex("A", 30).next_to(b2.p(4, 4), UR, buff=0.38))                 # clear of the 2450 plate
        r2 = Circle(radius=0.36, color=ORANGE, stroke_width=4).move_to(b2.p(0, 0))
        self.play(FadeOut(VGroup(b1, *nums.values(), r35)), FadeIn(b2), FadeIn(tags), run_time=0.9)
        self.play(FadeIn(nums2[3, 4]), Create(r2), run_time=0.6)
        for s in range(1, 9):
            diag = [k for k in far if (k[0] - 3) + (k[1] - 4) == s]
            self.play(LaggedStart(*[FadeIn(nums2[k], scale=1.2) for k in diag], lag_ratio=0.2), run_time=0.45)
        self.until_phrase("Ամեն թիվ ստացվում է")
        small = pascal_counts(4, 4)
        sgrid = Grid(4, 4, unit=0.62).move_to([4.6, -0.8, 0])
        snums = self.numbers_on(sgrid, small, size=28, color=MUTED)
        times = tex(r"\times 35", 40, ORANGE).next_to(sgrid, LEFT, buff=0.35)
        self.play(FadeOut(rule), FadeIn(sgrid), FadeIn(VGroup(*snums.values())), FadeIn(times), run_time=1.0)
        for k in ((4, 5), (5, 6), (6, 7)):
            self.play(Indicate(nums2[k], color=ORANGE), Indicate(snums[k[0] - 3, k[1] - 4], color=ORANGE), run_time=0.7)
        self.until_phrase("և Ա կետում ստանում ենք")
        fin = tex(rf"{N_LEG1}\cdot {N_LEG2}={N_THROUGH}", 40).next_to(sgrid, UP, buff=0.5).set_x(4.2)
        self.play(Indicate(nums2[A_PT], color=ORANGE, scale_factor=1.3), FadeIn(fin), run_time=1.0)
        self.finish_beat()

    # beat add_vs_mult: OR -> add, AND -> multiply; the checkpoint (0,8)
    def add_vs_mult(self):
        self.beat("add_vs_mult")
        left = VGroup(label("Լրացում", 30, BLUE), label("կամ ձախից, կամ ներքևից", 26), tex("+", 64, BLUE))
        left.arrange(DOWN, buff=0.25)
        rightc = VGroup(label("Ստուգակետ", 30, ORANGE), label("և՛ առաջին, և՛ երկրորդ կտոր", 26), tex(r"\times", 64, ORANGE))
        rightc.arrange(DOWN, buff=0.25)
        VGroup(left, rightc).arrange(RIGHT, buff=2.2).move_to([0, 1.25, 0])
        self.play(FadeIn(left[0]), FadeIn(rightc[0]), run_time=0.7)   # the two titles from the first words
        self.until_phrase("Լրացնելիս ճանապարհը կետին հասնում է")
        self.play(FadeIn(left[1]), run_time=0.8)
        self.until_phrase("Դրանք երկու առանձին խմբեր են")
        self.play(FadeIn(left[2], scale=1.4), run_time=0.6)
        self.until_phrase("Ստուգակետում ճանապարհը և՛ առաջին կտոր է")
        self.play(FadeIn(rightc[1]), run_time=0.8)
        self.until_phrase("Ընտրությունները կատարվում են իրար հետևից")
        self.play(FadeIn(rightc[2], scale=1.4), run_time=0.6)
        self.until_phrase("Ստուգեք սա զրո, ութ կետի վրա")
        mg = Grid(7, 8, unit=0.3).move_to([-1.2, -2.15, 0])
        rr = ring_at(mg, (0, 8), r=0.13)
        nm = tex("(0,8)", 26, ORANGE).next_to(rr, LEFT, buff=0.1)
        self.play(FadeIn(mg), Create(rr), FadeIn(nm), run_time=0.8)
        self.until_phrase("Այդ կետով անցնում է միայն մեկ ճանապարհ")
        p = VGroup(path_mob(mg, "UUUUUUUU", color=BLUE, width=5), path_mob(mg, "RRRRRRR", color=INK, width=5, start=(0, 8)))
        ok = tex(r"1\cdot 1=1", 38, BLUE).next_to(mg, RIGHT, buff=0.6).shift(UP * 0.4)
        self.play(Create(p[0]), run_time=0.8)
        self.play(Create(p[1]), FadeIn(ok), run_time=0.8)
        self.until_phrase("Գումարելիս կստանայինք երկու")
        bad = tex(r"1+1=2", 38, RED).next_to(ok, DOWN, buff=0.35)
        self.play(FadeIn(bad), run_time=0.5)
        self.play(Create(Cross(bad, stroke_color=RED, stroke_width=4)), run_time=0.5)
        self.finish_beat()

    # beat pascal: the small table turned so the origin is on top: Pascal's triangle, rows 0..3
    def pascal(self):
        self.beat("pascal")
        b1 = Grid(3, 4, unit=0.85).move_to([-1.0, -0.4, 0])
        counts = pascal_counts(3, 4)
        nums = self.numbers_on(b1, counts)
        self.play(FadeIn(b1), FadeIn(VGroup(*nums.values())), run_time=0.8)
        self.until_phrase("Պտտենք փոքր աղյուսակն")
        o = b1.p(0, 0)
        ang = np.deg2rad(225)
        rot = np.array([[np.cos(ang), -np.sin(ang), 0], [np.sin(ang), np.cos(ang), 0], [0, 0, 1]])
        targets = {k: o + rot @ (b1.p(*k) - o) for k in counts}
        shift = np.array([0.0, 2.3, 0]) - o                 # the apex to the top of the frame, centred
        shift[0] = -o[0]
        self.play(FadeOut(b1), *[nums[k].animate.move_to(targets[k] + shift) for k in counts], run_time=2.0)
        late = VGroup(*[nums[k] for k in counts if sum(k) >= 4])
        self.play(late.animate.set_opacity(0.25), run_time=0.6)
        self.until_phrase("Ստացվում է Պասկալի եռանկյունը")
        name = label("Պասկալի եռանկյուն", 30, ORANGE).move_to([4.3, 2.3, 0])
        self.play(FadeIn(name), run_time=0.6)
        for s in range(4):
            row = VGroup(*[nums[k] for k in counts if sum(k) == s])
            self.play(Indicate(row, color=ORANGE, scale_factor=1.25), run_time=0.7)
        self.until_phrase("յուրաքանչյուր թիվ իրենից վերև գտնվող")
        a = VGroup(Arrow(nums[0, 2].get_center(), nums[1, 2].get_center(), buff=0.28, color=BLUE, stroke_width=5),
                   Arrow(nums[1, 1].get_center(), nums[1, 2].get_center(), buff=0.28, color=BLUE, stroke_width=5))
        eq = tex(r"1+2=3", 40, BLUE).move_to([4.3, 1.3, 0])
        self.play(Create(a), FadeIn(eq), run_time=1.0)
        self.play(Indicate(nums[1, 2], color=BLUE, scale_factor=1.4), run_time=0.8)
        self.finish_beat()

    # beat mistakes: four wrong answers, each with what it forgot
    def mistakes(self):
        self.beat("mistakes")
        headm = label("Գտեք սխալը", 32, ORANGE).move_to([-4.6, 2.3, 0])
        self.play(FadeIn(headm), run_time=0.6)
        wrong = [tex(r"35+70=105", 38), tex(rf"\binom{{15}}{{7}}={N_ALL}", 38),
                 tex(rf"35\cdot\binom{{15}}{{7}}={spaced(N_LEG1 * N_ALL)}", 38), tex(rf"2^{{15}}={spaced(2 ** 15)}", 38)]
        reasons = [label("գումարել է բազմապատկելու փոխարեն", 24, RED),
                   label("մոռացել է ստուգակետը", 24, RED),
                   label("երկրորդ կտորը՝ Օ կետից. ավելի, քան բոլոր ճանապարհները", 24, RED),
                   label("բոլոր 15 տառանի բառերը, ոչ թե միայն 7 աջ ունեցողները", 24, RED)]
        VGroup(*wrong).arrange(DOWN, buff=0.55, aligned_edge=LEFT).next_to(headm, DOWN, buff=0.6).align_to(headm, LEFT)
        for w, r in zip(wrong, reasons):
            r.next_to(w, RIGHT, buff=0.45)
            fit(r, 6.85 - r.get_left()[0])
            r.next_to(w, RIGHT, buff=0.45)
        self.until_phrase("Առաջին սխալ պատասխանը")
        self.play(FadeIn(wrong[0]), run_time=0.6)
        self.until_phrase("Կտորները գումարվել են")
        self.play(FadeIn(reasons[0]), wrong[0].animate.set_color(RED), run_time=0.7)
        self.until_phrase("Երկրորդը՝ վեց հազար")
        self.play(FadeIn(wrong[1]), run_time=0.6)
        self.until_phrase("Ստուգակետը մոռացվել է")
        self.play(FadeIn(reasons[1]), wrong[1].animate.set_color(RED), run_time=0.7)
        self.until_phrase("Երրորդը՝ երեսունհինգ անգամ")
        self.play(FadeIn(wrong[2]), run_time=0.6)
        self.until_phrase("Երկրորդ կտորը նորից Օ կետից")
        self.play(FadeIn(reasons[2]), wrong[2].animate.set_color(RED), run_time=0.7)
        self.until_phrase("Չորրորդը՝ երկուսի տասնհինգերորդ")
        self.play(FadeIn(wrong[3]), run_time=0.6)
        self.until_phrase("Ամեն քայլի համար երկու տարբերակ")
        self.play(FadeIn(reasons[3]), wrong[3].animate.set_color(RED), run_time=0.7)
        self.finish_beat()

    # beat takeaway
    def takeaway(self):
        self.beat("takeaway")
        rows = [line("Ճանապարհ", "$=$", "բառ՝ աջ և վեր քայլերից", text_size=28, tex_size=36),
                line("Ճանապարհների թիվը՝", r"$\binom{a+b}{a}$", text_size=28, tex_size=42),
                label("Կետով անցնող՝ կտրել այդ կետում և բազմապատկել", 28)]
        card = takeaway_card(rows).move_to([0, -0.2, 0])
        frame = card[0]
        self.play(FadeIn(frame), run_time=0.6)
        self.until_phrase("Ճանապարհը բառ է")
        self.play(FadeIn(rows[0]), run_time=0.7)
        self.until_phrase("Բառը որոշվում է")
        self.play(FadeIn(rows[1]), run_time=0.7)
        self.until_phrase("Իսկ եթե ճանապարհը պետք է անցնի")
        self.play(FadeIn(rows[2]), run_time=0.7)
        self.play(Circumscribe(rows[2], color=ORANGE, buff=0.1, stroke_width=3), run_time=1.0)
        self.finish_beat()
        self.wait(1.5)

    # beats final_ask / final_answer: (3,4) or (5,6): 2450 + 2772 - 1260 = 3962
    def final_task(self):
        self.beat("final_ask")
        g, names = self.big_grid()
        self.play(Create(g.lines), FadeIn(g.nodes), FadeIn(names), run_time=1.0)
        self.until_phrase("Քանի՞ ճանապարհ է անցնում երեք, չորս կետով կամ հինգ, վեց կետով")
        r1, r2 = ring_at(g, CHECK), ring_at(g, SECOND)
        n1 = tex("(3,4)", 26, ORANGE).next_to(r1, UL, buff=0.02)
        n2 = tex("(5,6)", 26, ORANGE).next_to(r2, UL, buff=0.02)
        self.play(Create(r1), Create(r2), FadeIn(n1), FadeIn(n2), run_time=0.8)
        self.until_phrase("Տարբերակներն են")
        q = VGroup(label("Քանի՞ ճանապարհ է անցնում", 26),
                   line("$(3,4)$", "կամ", "$(5,6)$", "կետով։", text_size=26, tex_size=32)).arrange(DOWN, buff=0.15)
        card, rows = predict_card(q, [tex(str(N_THROUGH + N_SECOND), 36), tex(str(N_OR), 36), tex(str(N_THROUGH), 36)])
        self.right(card, -0.2)
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
        self.finish_beat()
        self.ring(card)

        self.beat("final_answer")
        self.play(FadeOut(card), run_time=0.5)
        p2 = VGroup(path_mob(g, "RURURUURUUR", color=BLUE, width=5), path_mob(g, "URUR", color=INK, width=5, start=SECOND))
        f1 = tex(rf"\binom{{11}}{{5}}\binom{{4}}{{2}}={comb(11, 5)}\cdot {comb(4, 2)}", 38).move_to([PANEL_X, 2.25, 0])
        self.play(Create(p2), FadeIn(f1), run_time=1.4)
        self.until_phrase("Ստացվում է երկու հազար յոթ հարյուր")
        v1 = tex(f"={N_SECOND}", 38, BLUE).next_to(f1, RIGHT, buff=0.12)
        if v1.get_right()[0] > 6.8:
            VGroup(f1, v1).shift(LEFT * (v1.get_right()[0] - 6.7))
        self.play(FadeIn(v1), run_time=0.5)
        self.until_phrase("Եթե պարզապես գումարենք")
        f2 = tex(rf"{N_THROUGH}+{N_SECOND}={N_THROUGH + N_SECOND}", 38).next_to(VGroup(f1, v1), DOWN, buff=0.4).set_x(PANEL_X)
        self.play(FadeIn(f2), run_time=0.7)
        self.until_phrase("Բայց որոշ ճանապարհներ անցնում են երկու կետով էլ")
        both = path_mob(g, "RURUURU" + "RRUU" + "RURU", color=ORANGE, width=7)
        self.play(FadeOut(p2), Create(both), f2.animate.set_opacity(0.4), run_time=1.6)
        self.until_phrase("Այդպիսիք երեսունհինգ անգամ")
        f3 = tex(rf"35\cdot 6\cdot 6={N_BOTH}", 38, ORANGE).next_to(f2, DOWN, buff=0.4)
        self.play(FadeIn(f3), run_time=0.7)
        self.until_phrase("Հանենք դրանք մեկ անգամ")
        f4 = tex(rf"{N_THROUGH}+{N_SECOND}-{N_BOTH}={N_OR}", 40).next_to(f3, DOWN, buff=0.45)
        self.play(FadeIn(f4), run_time=0.8)
        self.until_phrase("Պատասխանը երեք հազար ինը հարյուր")
        box = SurroundingRectangle(f4, color=ORANGE, buff=0.15, corner_radius=0.08, stroke_width=3)
        self.play(Create(box), run_time=0.6)
        self.until_phrase("Երկու հազար չորս հարյուր հիսունը միայն")
        note = line(f"${N_THROUGH}$", "՝ միայն", "$(3,4)$", "-ով", text_size=24, tex_size=30, color=MUTED)
        note.next_to(box, DOWN, buff=0.3)
        self.play(FadeIn(note), run_time=0.6)
        self.until_phrase("Երկու անգամ հաշվածը հանելը")
        ie = label("կցման-արտաքսման սկզբունք", 28, ORANGE).next_to(note, DOWN, buff=0.35)
        self.play(FadeIn(ie), run_time=0.7)
        self.until_phrase("Իսկ հաջորդ տեսանյութում")
        nxt = label("Հաջորդ տեսանյութը՝ աստղեր և ձողիկներ", 26, MUTED).next_to(ie, DOWN, buff=0.3)
        self.play(FadeIn(nxt), run_time=0.7)
        self.finish_beat()
        self.wait(3.0)
