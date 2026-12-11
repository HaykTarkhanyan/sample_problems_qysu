"""Standalone video V1: the 100 prisoners problem (plan: standalone_videos/prisoners_100/PLAN.md, version 2 after the
Fable review, cold-open hook). Narration: narration/prisoners.hy.json (28 beats), voiced by Gemini TTS (batch).

Cold open (100 boxes fly into their loops, 31%), the rules, why guessing gives (1/2)^100, the promise; two prisoners
and two boxes; the loop strategy on the real room and on 8 boxes; why the chain comes back (card); the loops of S8;
the real room's loops; counting loops (100!/100, then 60), the sum, all 24 arrangements of 4, 10 000 games, the floor
1 - ln 2 (bars under 1/x); each prisoner still 1/2 (card); the histograms; two slips; takeaway; the friendly guard's
swap (card, on T8); the malicious guard as a question for the comments.

Steps (from animations/):
    uv run python tools/non_essential/check_anchors.py scenes/prisoners_narrated.py narration/prisoners.hy.json
    uv run python tools/render_check.py scenes/prisoners_narrated.py PrisonersNarrated --frames 24
Length follows the narration: about 15.5 min (14.8 min of speech, 3 rings). A -ql render takes a few minutes here.
"""
import random
import sys
from math import comb, factorial, log
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arc, Arrow, Brace, Circle, Circumscribe, Create, Cross, Dot, FadeIn, FadeOut,
    FadeTransform, Indicate, LaggedStart, Line, MathTex, Polygon, Rectangle, ReplacementTransform, Restore,
    RoundedRectangle, Square, Succession, SurroundingRectangle, Transform, VGroup, VMobject, Wiggle, TAU, normalize,
)

from _discrete import (  # noqa: E402
    BG, BLUE, INK, MUTED, ORANGE, RED, DiscreteNarrated, fit, label, predict_card, right_mark, takeaway_card, tex,
    title,
)
from _prisoners import (  # noqa: E402
    A100, S8, T8, Box, check_mark, coin, cross_mark, cycles, dot_ring, guessing, mini_perm, prisoner,
    ring_arrows, ring_points, row_arrow, self_hook, simulate, straight_arrow, swap_slips, walk,
)
from narration import soft_wiggle  # noqa: E402
from _analysis import line  # noqa: E402

CELL, BOXW, ROOM_C = 0.58, 0.5, (-3.4, -0.3)
ROW_XS = [-5.25 + 1.5 * i for i in range(8)]
ROW_Y = 0.6
RX = 3.45                                         # centre of the right panel

# loops of ARR100, biggest first, and where their rings sit (hook and `real`)
LOOPS = sorted(cycles(A100), key=len, reverse=True)
RINGS = [((-5.15, 1.15), 1.3), ((-2.3, 1.15), 1.25), ((0.45, 1.15), 0.95), ((-5.6, -2.05), 0.5),
         ((-4.1, -2.05), 0.5), ((-2.75, -2.05), 0.35), ((-1.6, -2.05), 0.3), ((-0.6, -2.05), 0.0)]
RING_COL = [BLUE, ORANGE, BLUE, ORANGE, BLUE, INK, INK, INK]
assert [len(c) for c in LOOPS] == [32, 30, 20, 6, 6, 3, 2, 1]

MARKS, FOUND = simulate(100, 10_000, 509)
GUESS = guessing(100, 10_000, 510)
assert MARKS[-1] == 3150 and [MARKS[i - 1] for i in (100, 400, 1000)] == [26, 120, 300]
assert sum(f == 100 for f in FOUND) == 3150 and not any(50 <= f <= 99 for f in FOUND)
P100 = 1 - sum(1 / k for k in range(51, 101))
assert round(P100, 3) == 0.312


def room_pos(i):
    r, c = divmod(i - 1, 10)
    return np.array([ROOM_C[0] + (c - 4.5) * CELL, ROOM_C[1] + (4.5 - r) * CELL, 0.0])


def make_room():
    boxes = {i: Box(i, w=BOXW, h=BOXW, num_size=18).move_to(room_pos(i)) for i in range(1, 101)}
    return boxes, VGroup(*boxes.values())


PAUSE = ("Դադար տվեք", "և մտածեք")                    # owner, draft 2 (N9)
TOK_C, TOK_STEP, TOK_H = (3.9, -0.95), 0.4, 0.37      # owner, draft 2 (N3): bigger prisoners with numbers


def tok_pos(k):
    r, c = divmod(k, 10)
    return np.array([TOK_C[0] + (c - 4.5) * TOK_STEP, TOK_C[1] + (4.5 - r) * TOK_STEP, 0])


def make_tokens():
    g = VGroup(*[prisoner(k + 1, h=TOK_H) for k in range(100)])
    for k, t in enumerate(g):
        t.move_to(tok_pos(k))
    return g


def loop_targets():
    """box -> (centre, size) on the hook's rings, and the ring arrows."""
    pos, arrows = {}, VGroup()
    for loop, (c, r), col in zip(LOOPS, RINGS, RING_COL):
        pts = ring_points(len(loop), c, r) if r > 0 else [np.array([c[0], c[1], 0.0])]
        for b, p in zip(loop, pts):
            pos[b] = (p, col)
        if len(loop) == 1:
            ra = ring_arrows(1, c, 0.0, 0.22, color=col, width=2, tip=0.08)
        else:
            ra = ring_arrows(len(loop), c, r, 0.22, color=col, width=2, tip=0.07)
        arrows.add(ra)
    return pos, arrows


def tag(s, size=26, color=INK):
    return label(s, size, color)


def dim(mob, a):
    """Fill and stroke opacity together (never set_opacity on lines: it fills them)."""
    return mob.animate.set_fill(opacity=a).set_stroke(opacity=a)


class PrisonersNarrated(DiscreteNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "prisoners"

    def rp(self, mob, y, x=RX, width=6.3):
        fit(mob, width)
        mob.move_to([x, y, 0])
        if mob.get_right()[0] > 6.85:
            mob.shift(LEFT * (mob.get_right()[0] - 6.85))
        return mob

    def construct(self):
        self.head = title("Հարյուր բանտարկյալների խնդիրը")      # owner, 2026-12-11 (N27)
        self.add(self.head)
        self.b_hook()
        self.b_rules()
        self.b_random()
        self.b_promise()
        self.b_two()
        self.fade_all(keep=[self.head])
        self.b_strategy()
        self.b_return_ask()
        self.b_return_answer()
        self.b_last_box()
        self.b_groups()
        self.fade_all(keep=[self.head])
        self.b_real()
        self.b_count_all()
        self.b_rotate()
        self.b_count_sixty()
        self.fade_all(keep=[self.head])
        self.b_sum()
        self.b_four()
        self.b_simulate()
        self.b_forever()
        self.b_floor()
        self.fade_all(keep=[self.head])
        self.b_fair_ask()
        self.b_fair_answer()
        self.b_together()
        self.fade_all(keep=[self.head])
        self.b_mistakes()
        self.fade_all(keep=[self.head])
        self.b_takeaway()
        self.b_final_ask()
        self.b_final_answer()
        self.b_final_rule()
        self.b_teaser()

    # ---------------------------------------------------------------- opening

    def b_hook(self):
        """Owner, draft 2: state the problem in the hook (N2), the probability as zeros (N1), a livelier opening,
        bigger numbered prisoners (N3)."""
        self.beat("hook")
        self.boxes, self.room = make_room()
        self.toks = make_tokens()
        rows_t = [VGroup(*self.toks[r * 10:(r + 1) * 10]) for r in range(10)]
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 1.8) for r in rows_t], lag_ratio=0.12), run_time=1.6)
        self.until_phrase("Սենյակում կա հարյուր արկղ")
        rows = [VGroup(*[self.boxes[r * 10 + c + 1] for c in range(10)]) for r in range(10)]
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.5) for r in rows], lag_ratio=0.1), run_time=1.2)
        self.until_phrase("յուրաքանչյուրում մի բանտարկյալի համար է")
        show = [3, 27, 58, 91]
        spots = [np.array([x, 0.1, 0]) for x in (-5.7, -4.15, -2.6, -1.05)]
        for i in show:
            self.boxes[i].save_state()
            self.boxes[i].set_z_index(5)
        self.play(*[self.boxes[i].animate.scale(2.4).move_to(s) for i, s in zip(show, spots)], run_time=0.6)
        slips = [self.boxes[i].slip(A100[i]) for i in show]
        anims = []
        for i, s in zip(show, slips):
            s.set_z_index(6)
            anims += self.boxes[i].open_anims(s)
        self.play(*anims, run_time=0.5)
        self.until_phrase("պատահական կարգով")
        for perm in ((2, 0, 3, 1), (1, 3, 0, 2)):         # two swaps that undo each other
            cur = [s.get_center() for s in slips]
            self.play(*[s.animate.move_to(cur[j]) for s, j in zip(slips, perm)], run_time=0.35)
        anims = []
        for i, s in zip(show, slips):
            anims += self.boxes[i].close_anims(s)
        self.play(*anims, run_time=0.35)
        self.play(*[Restore(self.boxes[i]) for i in show], run_time=0.5)
        for i in show:
            self.boxes[i].set_z_index(0)
        # owner, draft 4 (D1): «արկղ» was swallowed mid-sentence, so the sentence now ends on it
        self.until_phrase("Յուրաքանչյուր բանտարկյալ պետք է գտնի իր համարը")
        walker = prisoner(1, h=0.85).move_to(self.toks[0])
        self.allow_overlap(walker, beat=True)                     # it steps out of the block, over token 1
        self.play(FadeIn(walker, scale=0.5), run_time=0.3)
        self.play(walker.animate.move_to([0.25, -0.3, 0]), run_time=0.6)
        qm = tag("?", 44, ORANGE).next_to(walker, UP, buff=0.12)
        self.play(FadeIn(qm, scale=1.6), Indicate(walker, color=ORANGE, scale_factor=1.15), run_time=0.7)
        self.until_phrase("բացելով միայն հիսուն արկղ")
        half = random.Random(509).sample(range(1, 101), 50)
        t50 = MathTex(r"50\,/\,100", font_size=40, color=MUTED).move_to([RX + 0.4, 2.5, 0])
        self.play(LaggedStart(*[self.boxes[i].flick() for i in sorted(half)], lag_ratio=0.03), FadeIn(t50),
                  run_time=1.3)
        self.until_phrase("Եթե բոլոր հարյուրը գտնեն")
        free = VGroup(tex(r"\checkmark", 40, BLUE), tag("բոլորն ազատ կարձակվեն", 26, BLUE)).arrange(RIGHT, buff=0.15)
        free.move_to([RX + 0.4, 1.6, 0])
        self.play(LaggedStart(*[t.animate.fill_body(BLUE) for t in self.toks], lag_ratio=0.005), FadeIn(free),
                  FadeOut(t50), run_time=1.0)
        self.until_phrase("իսկ եթե գոնե մեկը չգտնի")
        bad = self.toks[36]
        nobody = VGroup(tex(r"\times", 40, RED), tag("ոչ ոք", 26, RED)).arrange(RIGHT, buff=0.15).move_to(free)
        self.play(bad.animate.fill_body(RED).scale(1.6), run_time=0.4)
        self.play(bad.animate.scale(1 / 1.6), run_time=0.3)
        self.play(*[t.animate.fill_body(RED, 0.55) for t in self.toks], ReplacementTransform(free, nobody),
                  run_time=0.6)
        self.until_phrase("Պատահական գուշակելով")
        rng = random.Random(510)
        # layout check, 2026-12-12: coins above the heads covered the numbers of the row above; on the head they don't
        self.coins = VGroup(*[coin(0.07, ORANGE if rng.random() < 0.5 else MUTED).move_to(t[1].get_center())
                              for t in self.toks])
        for c in self.coins:
            c.save_state()
            c.stretch(0.08, 0)
        self.play(FadeOut(VGroup(walker, qm, nobody)), *[t.animate.fill_body(ORANGE, 1.0) for t in self.toks],
                  LaggedStart(*[Restore(c) for c in self.coins], lag_ratio=0.008), run_time=1.5)
        # owner, draft 4 (D3): read like a number, in percent: 2^-100 = 7.89e-31 = 0.(28 zeros)789 %
        self.until_phrase("զրո ամբողջ, զրո, զրո, զրո")
        zeros = MathTex(r"0.", r"\underbrace{00\ldots0}_{28}", r"79\ldots\%", font_size=58, color=RED)
        zeros.move_to([RX + 1.1, 2.25, 0])                          # layout check: at RX it touched the third ring
        self.play(FadeIn(zeros, scale=1.8), dim(VGroup(self.toks, self.coins), 0.22), run_time=0.6)
        self.play(Wiggle(zeros, scale_value=1.12, rotation_angle=0.02 * TAU, n_wiggles=4), run_time=0.6)
        self.until_phrase("Եվ այնուամենայնիվ կա ռազմավարություն")
        targets, self.hook_arrows = loop_targets()
        anims = []
        for i, b in self.boxes.items():
            p, col = targets[i]
            anims.append(b.animate.scale(0.44).move_to(p).set_stroke(color=col))
        self.play(*anims, run_time=1.8)
        self.play(LaggedStart(*[Create(a) for a in self.hook_arrows], lag_ratio=0.12), run_time=1.0)
        self.until_phrase("գրեթե երեք անգամից մեկ")
        good = MathTex(r"31\%", font_size=96, color=BLUE).move_to([RX, 2.25, 0])
        self.play(ReplacementTransform(zeros, good), FadeOut(self.coins), dim(self.toks, 1.0), run_time=0.8)
        self.play(soft_wiggle(good), run_time=0.8)
        self.until_phrase("Մնացեք մինչև վերջ")
        self.play(FadeOut(self.toks), good.animate.scale(0.6).move_to([5.6, 2.75, 0]), run_time=0.7)
        icon1 = ring_arrows(3, (0, 0), 0.22, 0.12, color=ORANGE, width=3, tip=0.08)
        icon2 = tex(r"\checkmark", 40, BLUE)
        xs = np.linspace(1, 3.2, 40)
        icon3 = VMobject(stroke_color=ORANGE, stroke_width=3).set_points_smoothly(
            [np.array([0.18 * (x - 2), 0.42 / x - 0.2, 0]) for x in xs])
        lines = [VGroup(icon1, tag("ռազմավարությունը", 28)), VGroup(icon2, tag("ինչու է այն գործում", 28)),
                 VGroup(icon3, tag("երբեք 30%-ից պակաս", 28))]
        for g, y in zip(lines, (1.5, 0.3, -0.9)):
            g.arrange(RIGHT, buff=0.3)
            fit(g, 4.7)
            g.move_to([3.9, y, 0]).align_to(np.array([2.0, 0, 0]), LEFT)
        self.until_phrase("կտեսնեք այդ ռազմավարությունը")
        self.play(FadeIn(lines[0], shift=LEFT * 0.6), run_time=0.6)
        self.until_phrase("թե ինչու է այն գործում")
        self.play(FadeIn(lines[1], shift=LEFT * 0.6), run_time=0.6)
        self.until_phrase("երբեք չի իջնում երեսուն տոկոսից")
        self.play(FadeIn(lines[2], shift=LEFT * 0.6), run_time=0.6)
        self.until_phrase("նույնիսկ մեկ միլիոն բանտարկյալի դեպքում")
        extra = tag("նույնիսկ 1 000 000 բանտարկյալի դեպքում", 22, MUTED)
        fit(extra, 4.7)
        extra.next_to(lines[2], DOWN, buff=0.22).align_to(lines[2], LEFT)
        self.play(FadeIn(extra, shift=UP * 0.2), run_time=0.5)
        self.play(Indicate(VGroup(lines[2], extra), color=ORANGE, scale_factor=1.05), run_time=0.8)
        self.until(max(0.0, 1 - 1.0 / self._dur))
        self.play(FadeOut(VGroup(*lines, extra, good)), FadeOut(self.hook_arrows),
                  *[b.animate.scale(1 / 0.44).move_to(room_pos(i)).set_stroke(color=MUTED)
                    for i, b in self.boxes.items()], FadeIn(self.toks), run_time=0.9)
        self.finish_beat()

    def b_rules(self):
        """The details the hook leaves out (owner, draft 2: the rules' text no longer runs into the prisoners)."""
        self.beat("rules")
        headr = tag("Մանրամասներ", 28, ORANGE)
        self.rp(headr, 2.95)
        self.play(FadeIn(headr), run_time=0.4)
        self.until_phrase("Արկղերը նույնպես համարակալված են")
        self.play(LaggedStart(*[Indicate(self.boxes[i].num, color=ORANGE, scale_factor=1.6) for i in range(1, 11)],
                              lag_ratio=0.08), run_time=1.0)
        self.until_phrase("յուրաքանչյուր համար գրված է ճիշտ մեկ թղթիկի վրա")
        l1 = self.rp(tag("յուրաքանչյուր համար՝ ճիշտ մեկ թղթիկի վրա", 24), 2.5)
        self.play(FadeIn(l1), LaggedStart(*[self.boxes[i].flick(BLUE, 0.4) for i in range(1, 101)], lag_ratio=0.02),
                  run_time=1.6)
        self.until_phrase("Բանտարկյալները մտնում են մեկ առ մեկ")
        w1 = prisoner(1, h=0.8).move_to(self.toks[0])
        w2 = prisoner(2, h=0.8).move_to(self.toks[1])
        self.play(FadeIn(w1, scale=0.5), run_time=0.3)
        self.play(w1.animate.move_to([0.25, -0.3, 0]), run_time=0.6)
        self.play(FadeOut(w1, shift=UP * 0.3), FadeIn(w2, scale=0.5), run_time=0.4)
        self.play(w2.animate.move_to([0.25, -0.3, 0]), run_time=0.6)
        self.until_phrase("բացված արկղերը նորից փակում են")
        b = self.boxes[45]
        b.save_state()
        b.set_z_index(5)
        self.play(b.animate.scale(2.4), run_time=0.4)
        s = b.slip(A100[45])
        s.set_z_index(6)
        self.play(*b.open_anims(s), run_time=0.4)
        self.play(*b.close_anims(s), run_time=0.4)
        self.play(Restore(b), run_time=0.4)
        b.set_z_index(0)
        l2 = self.rp(tag("բացված արկղերը նորից փակվում են", 24), 2.05)
        self.play(FadeIn(l2), run_time=0.4)
        self.until_phrase("Նախապես նրանք կարող են պայմանավորվել")
        self.play(FadeOut(w2), self.toks.animate.arrange_in_grid(10, 10, buff=0.02).move_to([3.9, -1.1, 0]),
                  run_time=0.9)
        self.until_phrase("խաղը սկսվելուց հետո")
        wall = Line([0.75, 0.9, 0], [0.75, -3.25, 0], color=MUTED, stroke_width=6)
        l3 = self.rp(tag("չի կարելի խոսել կամ նշան թողնել", 24, MUTED), 1.6)
        self.play(Create(wall), FadeIn(l3), run_time=0.7)
        self.rules_bits = VGroup(headr, l1, l2, l3, wall)
        self.finish_beat()

    def b_random(self):
        self.beat("random")
        t1 = prisoner(1, h=0.7).move_to(self.toks[0])
        self.add(t1)
        self.play(FadeOut(self.toks), FadeOut(self.rules_bits), run_time=0.6)
        self.until_phrase("Պատահական հիսուն արկղ բացող")
        self.play(t1.animate.move_to([0.05, -0.3, 0]), run_time=0.5)
        pick = sorted(random.Random(7).sample(range(1, 101), 50))
        self.play(LaggedStart(*[self.boxes[i].flick(ORANGE, 0.3) for i in pick], lag_ratio=0.04), run_time=1.2)
        self.until_phrase("հիսուն հարյուրերորդ")                     # owner, draft 2 (N7): 50/100 = 1/2
        frac = MathTex(r"\tfrac{50}{100}", font_size=48).move_to([1.9, 2.2, 0])
        p1 = prisoner(1, h=0.7).next_to(frac, LEFT, buff=0.25)
        self.play(FadeIn(p1), FadeIn(frac), run_time=0.5)
        self.until_phrase("այսինքն՝ մեկ երկրորդ")
        half = MathTex(r"=\tfrac12", font_size=48).next_to(frac, RIGHT, buff=0.12)
        self.play(FadeIn(half), run_time=0.4)
        self.until_phrase("միմյանց վրա չեն ազդում")
        row = VGroup(*[prisoner(k, h=0.55) for k in (2, 3, 4, 5)]).arrange(RIGHT, buff=0.35)
        row.next_to(half, RIGHT, buff=0.35)
        cs = VGroup(*[coin(0.09, ORANGE if k % 2 else MUTED).next_to(p, UP, buff=0.08) for k, p in enumerate(row)])
        self.play(LaggedStart(*[FadeIn(p, shift=LEFT * 0.2) for p in row], lag_ratio=0.15), run_time=0.6)
        for c in cs:
            c.save_state()
            c.stretch(0.08, 0)
        self.play(LaggedStart(*[Restore(c) for c in cs], lag_ratio=0.3), run_time=0.8)
        self.until_phrase("ուստի բազմապատկում ենք")
        prod = MathTex(r"\tfrac12\cdot\tfrac12\cdot\tfrac12\cdots\tfrac12", font_size=44).move_to([RX, 0.9, 0])
        br = Brace(prod, DOWN, color=MUTED)
        brl = tex("100", 28, MUTED).next_to(br, DOWN, buff=0.08)
        self.play(FadeIn(prod), FadeIn(br), FadeIn(brl), run_time=0.7)
        self.until_phrase("մեկ երկրորդի հարյուրերորդ աստիճանը")
        pw = MathTex(r"\left(\tfrac12\right)^{100}", font_size=56).move_to([RX, 0.7, 0])
        self.play(ReplacementTransform(VGroup(prod, br, brl), pw), run_time=0.7)
        # owner, draft 4 (D5): the zeros are not explained a second time, only "practically impossible"
        self.until_phrase("Սա գործնականում անհնար է")
        dec = VGroup(MathTex(r"\approx0", font_size=46, color=RED),
                     tag("գործնականում անհնար", 28, RED)).arrange(RIGHT, buff=0.3).move_to([RX, -0.6, 0])
        self.play(FadeIn(dec, scale=1.3), run_time=0.6)
        self.play(Circumscribe(dec, color=RED), run_time=0.8)
        self.rand_bits = VGroup(t1, half, frac, p1, row, cs, pw, dec)
        self.finish_beat()

    def b_promise(self):
        self.beat("promise")
        self.play(FadeOut(VGroup(*self.rand_bits[1:])), run_time=0.5)
        big = MathTex(r"31\%", font_size=110, color=BLUE).move_to([RX, 1.2, 0])
        self.play(FadeIn(big, scale=0.5), run_time=0.6)
        self.play(soft_wiggle(big), run_time=0.8)
        self.until_phrase("ավելի քան երեսուն տոկոսում")
        gt = MathTex(r">30\%", font_size=40, color=BLUE).next_to(big, DOWN, buff=0.2)
        self.play(FadeIn(gt, shift=UP * 0.2), run_time=0.5)
        self.until_phrase("Նույնիսկ Պետեր Բրո Միլտերսենը")
        n1 = self.rp(tag("Պ. Բ. Միլտերսեն", 24, MUTED), -0.7)
        self.play(FadeIn(n1), run_time=0.5)
        self.until_phrase("այս խնդիրն առաջադրած")
        n2 = self.rp(tag("Ա. Գալ, Պ. Բ. Միլտերսեն, 2003՝ խնդրի հեղինակները", 22, MUTED), -0.7)
        self.play(ReplacementTransform(n1, n2), run_time=0.6)
        self.until_phrase("մինչև որ գործընկերը նրան ցույց տվեց")
        n3 = self.rp(tag("ռազմավարությունը գտել է նրանց գործընկերը", 22, MUTED), -1.2)
        self.play(FadeIn(n3), run_time=0.5)
        self.until_phrase("հիմա դադար տվեք և մտածեք")
        from _discrete import pause_icon
        pi = VGroup(pause_icon(h=0.5), tag(" ".join(PAUSE), 26, ORANGE)).arrange(RIGHT, buff=0.2)
        pi.move_to([RX + 0.6, -2.7, 0])
        self.play(FadeIn(pi), run_time=0.3)
        self.play(Indicate(pi, color=ORANGE, scale_factor=1.3), run_time=0.8)
        self.prom_bits = VGroup(big, gt, n2, n3, pi, self.rand_bits[0])
        self.finish_beat()

    def b_two(self):
        self.beat("two")
        self.play(FadeOut(self.prom_bits), run_time=0.5)
        self.until_phrase("արկղերի միայն կեսը")
        half = sorted(random.Random(11).sample(range(1, 101), 50))
        self.play(*[self.boxes[i].animate.fill_body(MUTED, 0.6) for i in half], run_time=0.5)
        self.play(*[self.boxes[i].animate.fill_body(BG, 1.0) for i in half], run_time=0.4)
        self.play(FadeOut(self.room), run_time=0.5)
        self.until_phrase("Վերցնենք երկու բանտարկյալ")
        b1 = Box(1, w=1.4, h=1.1).move_to([-4.2, 0.6, 0])
        b2 = Box(2, w=1.4, h=1.1).move_to([-2.4, 0.6, 0])
        p1 = prisoner(1, h=0.9).move_to([-4.2, -1.3, 0])
        p2 = prisoner(2, h=0.9).move_to([-2.4, -1.3, 0])
        self.play(FadeIn(VGroup(b1, b2), shift=DOWN * 0.2), FadeIn(VGroup(p1, p2), shift=UP * 0.2), run_time=0.7)
        self.until_phrase("յուրաքանչյուրը կարող է բացել մեկը")
        one = tag("1 փորձ", 24, MUTED).move_to([-3.3, -2.45, 0])
        self.play(FadeIn(one), run_time=0.4)
        self.until_phrase("Պատահականորեն՝")
        r1 = VGroup(tag("պատահական", 24), MathTex(r"\tfrac12\cdot\tfrac12=\tfrac14", font_size=40))
        r1.arrange(RIGHT, buff=0.3)
        self.rp(r1, 1.8, x=2.3, width=3.8)
        self.play(FadeIn(r1), run_time=0.5)
        self.until_phrase("յուրաքանչյուրը բացում է իր համարով արկղը")
        # layout check, 2026-12-12: centre to centre, the tips ended on the box numbers; now they stop at the boxes
        a1 = Arrow(p1.get_top(), b1.body.get_bottom(), color=ORANGE, stroke_width=4, buff=0.1, tip_length=0.18,
                   max_tip_length_to_length_ratio=0.25)
        a2 = Arrow(p2.get_top(), b2.body.get_bottom(), color=ORANGE, stroke_width=4, buff=0.1, tip_length=0.18,
                   max_tip_length_to_length_ratio=0.25)
        self.play(Create(a1), Create(a2), run_time=0.6)
        self.until_phrase("Եթե թղթիկները դասավորված են")
        s1, s2 = b1.slip(1, BLUE), b2.slip(2, BLUE)
        c1, c2 = check_mark(p1), check_mark(p2)
        self.play(*b1.open_anims(s1), *b2.open_anims(s2), run_time=0.5)
        self.play(FadeIn(c1), FadeIn(c2), run_time=0.3)
        self.until_phrase("իսկ եթե տեղերով փոխված են")
        x1, x2 = cross_mark(p1), cross_mark(p2)
        p_s1, p_s2 = s1.get_center(), s2.get_center()
        self.play(s1.animate.move_to(p_s2), s2.animate.move_to(p_s1), run_time=0.6)
        self.play(s1.animate.fill_paper(RED), s2.animate.fill_paper(RED), ReplacementTransform(c1, x1),
                  ReplacementTransform(c2, x2), run_time=0.4)
        self.until_phrase("Մեկ երկրորդ։")
        r2 = VGroup(tag("յուրաքանչյուրը՝ իր արկղը", 24), MathTex(r"\tfrac12", font_size=40, color=BLUE))
        r2.arrange(RIGHT, buff=0.3)
        self.rp(r2, 0.6, x=2.3, width=3.8)
        self.play(FadeIn(r2), run_time=0.5)
        self.until_phrase("երկուսն էլ բացում են մեկ համարի արկղը")
        self.play(FadeOut(VGroup(x1, x2)), *b1.close_anims(s1), *b2.close_anims(s2), run_time=0.4)
        a2b = straight_arrow(p2, b1, ORANGE)
        self.play(ReplacementTransform(a2, a2b), run_time=0.5)
        s = b1.slip(1, BLUE)
        self.play(*b1.open_anims(s), run_time=0.4)
        k1, k2 = check_mark(p1), cross_mark(p2)
        self.play(FadeIn(k1), FadeIn(k2), run_time=0.3)
        s_alt = b1.slip(2, BLUE).move_to(s)
        k1b, k2b = cross_mark(p1), check_mark(p2)
        self.play(Transform(s, s_alt), ReplacementTransform(k1, k1b), ReplacementTransform(k2, k2b), run_time=0.6)
        self.until_phrase("համարը՝ զրո")
        r3 = VGroup(tag("երկուսն էլ՝ 1-ին արկղը", 24), MathTex("0", font_size=40, color=RED)).arrange(RIGHT, buff=0.3)
        self.rp(r3, -0.6, x=2.3, width=3.8)
        self.play(FadeIn(r3), run_time=0.5)
        self.until_phrase("Երեք ռազմավարություններում էլ")
        h1 = MathTex(r"\tfrac12", font_size=30, color=MUTED).next_to(p1, LEFT, buff=0.15)
        h2 = MathTex(r"\tfrac12", font_size=30, color=MUTED).next_to(p2, LEFT, buff=0.15)
        self.play(FadeIn(h1), FadeIn(h2), run_time=0.5)
        self.until_phrase("թե արդյոք նրանք հաղթում են միասին")
        res = VGroup(tag("առանձին", 22, MUTED), tag("միասին", 22, BLUE), tag("երբեք միասին", 22, RED))
        for r, row in zip(res, (r1, r2, r3)):          # owner, draft 2 (N12): a column of its own, clear of the 0
            fit(r, 2.1)
            r.move_to([0, row.get_y(), 0]).align_to(np.array([4.6, 0, 0]), LEFT)
        self.play(LaggedStart(*[FadeIn(r) for r in res], lag_ratio=0.3), run_time=0.8)
        self.play(Circumscribe(VGroup(r2, res[1]), color=BLUE), run_time=0.9)
        self.finish_beat()

    # ---------------------------------------------------------------- the strategy

    def b_strategy(self):
        self.beat("strategy")
        self.boxes, self.room = make_room()
        tok = prisoner(27, h=0.6).move_to([0.05, 1.6, 0])
        self.play(FadeIn(self.room), FadeIn(tok), run_time=0.6)
        rule = VGroup(tag("1. բացեք Ձեր համարով արկղը", 24), tag("2. հետո՝ թղթիկի համարով արկղը", 24),
                      tag("3. մինչև գտնեք,", 24))
        for r, y in zip(rule, (2.3, 1.8, 1.3)):
            r.move_to([RX, y, 0]).align_to(np.array([1.0, 0, 0]), LEFT)
        path, opened = walk(A100, 27, 50)
        assert path == [27, 59, 38, 57, 33, 97] and opened == 6
        # a strip of the opened boxes in the right panel
        strip = VGroup(*[Box(b, w=0.78, h=0.62, num_size=24) for b in path]).arrange(RIGHT, buff=0.24)
        strip.move_to([RX + 0.25, -1.0, 0])
        self.until_phrase("Բացեք ձեր համարով արկղը")
        self.play(tok.animate.scale(0.6).next_to(self.boxes[27], UP, buff=0.02), FadeIn(rule[0]), run_time=0.6)
        self.play(Indicate(self.boxes[27], color=ORANGE, scale_factor=1.4), FadeIn(strip[0], shift=UP * 0.2),
                  run_time=0.6)
        slips = []
        self.until_phrase("Կարդացեք ներսի թղթիկը")
        s = strip[0].slip(A100[27], ORANGE if A100[27] == 27 else INK)
        slips.append(s)
        self.play(*strip[0].open_anims(s), run_time=0.5)
        self.until_phrase("բացեք այդ համարով արկղը")
        room_arrows = VGroup()
        a = straight_arrow(self.boxes[27], self.boxes[59], ORANGE, width=3, tip=0.14)
        room_arrows.add(a)
        self.play(Create(a), Indicate(self.boxes[59], color=ORANGE, scale_factor=1.4), FadeIn(rule[1]),
                  FadeIn(strip[1], shift=UP * 0.2), run_time=0.7)
        s = strip[1].slip(A100[59])
        slips.append(s)
        self.play(*strip[1].open_anims(s), run_time=0.4)
        self.until_phrase("Շարունակեք, մինչև")
        steps = []
        for k in range(2, 6):
            a = straight_arrow(self.boxes[path[k - 1]], self.boxes[path[k]], ORANGE, width=3, tip=0.14)
            room_arrows.add(a)
            s = strip[k].slip(A100[path[k]], BLUE if A100[path[k]] == 27 else INK)
            slips.append(s)
            steps.append(Succession(Create(a, run_time=0.2), FadeIn(strip[k], run_time=0.15),
                                    *[x for x in strip[k].open_anims(s)][1:2]))
        self.play(LaggedStart(*steps, lag_ratio=0.8), FadeIn(rule[2]), run_time=1.6)
        found = tex(r"\checkmark", 40, BLUE).next_to(strip[5], DOWN, buff=0.1)
        six = tag("6 / 50", 24, BLUE).next_to(strip, DOWN, buff=0.35)
        self.play(FadeIn(found), FadeIn(six), Indicate(slips[-1], color=BLUE), run_time=0.5)
        self.until_phrase("սպառվեն փորձերը")
        r3b = tag("կամ քանի դեռ փորձեր կան", 24).next_to(rule[2], RIGHT, buff=0.15)
        if r3b.get_right()[0] > 6.85:
            r3b.next_to(rule[2], DOWN, buff=0.12).align_to(rule[2], LEFT)
        self.play(FadeIn(r3b), run_time=0.5)
        self.until_phrase("ութ բանտարկյալի և ութ արկղի")
        self.rule_small = VGroup(rule, r3b)
        self.play(FadeOut(VGroup(self.room, tok, room_arrows, strip, *slips, found, six)),
                  self.rule_small.animate.scale(0.6).to_corner(DOWN + RIGHT, buff=0.3), run_time=0.7)
        self.row = {i + 1: Box(i + 1).move_to([ROW_XS[i], ROW_Y, 0]) for i in range(8)}
        self.play(LaggedStart(*[FadeIn(self.row[i], shift=DOWN * 0.2) for i in range(1, 9)], lag_ratio=0.1),
                  run_time=1.0)
        self.until_phrase("յուրաքանչյուրը բացում է չորս արկղ")
        self.tries = tag("4 փորձ", 26, ORANGE).move_to([6.3, -0.4, 0])
        self.play(FadeIn(self.tries), run_time=0.4)
        self.until_phrase("Երկու համարի բանտարկյալը բացում է")
        t2 = prisoner(2, h=0.75).move_to([ROW_XS[1], -2.15, 0])     # owner, draft 2 (N10): below the arrows
        s2 = self.row[2].slip(S8[2])
        self.play(FadeIn(t2, shift=UP * 0.2), run_time=0.4)
        self.play(*self.row[2].open_anims(s2), run_time=0.5)
        self.until_phrase("յոթ համարի արկղում երկուսն է")
        a27 = row_arrow(self.row[2], self.row[7], ORANGE, 4)
        s7 = self.row[7].slip(S8[7], BLUE)
        self.play(Create(a27), run_time=0.5)
        self.play(*self.row[7].open_anims(s7), run_time=0.4)
        c = check_mark(t2)
        cnt = tag("2 / 4", 22, BLUE).next_to(t2, DOWN, buff=0.1)
        self.play(FadeIn(c), FadeIn(cnt), run_time=0.3)
        self.play(*self.row[2].close_anims(s2), *self.row[7].close_anims(s7), FadeOut(VGroup(a27, cnt)), run_time=0.5)
        self.until_phrase("Երեք համարի բանտարկյալը")
        t3 = prisoner(3, h=0.75).move_to([ROW_XS[2], -2.15, 0])
        self.play(FadeOut(VGroup(t2, c)), FadeIn(t3, shift=UP * 0.2), run_time=0.4)
        self.walk_arrows, self.walk_slips = VGroup(), []
        seq = [(None, 3, "երեք համարի արկղում ութ"), (3, 8, "ութում՝ վեց"), (8, 6, "վեցում՝ մեկ"),
               (6, 1, "մեկում՝ հինգ")]
        cnt = tag("1 / 4", 22, ORANGE).next_to(t3, DOWN, buff=0.1)
        for k, (frm, to, cue) in enumerate(seq):
            self.until_phrase(cue)
            anims = []
            if frm is not None:
                ar = row_arrow(self.row[frm], self.row[to], ORANGE, 4)
                self.walk_arrows.add(ar)
                anims.append(Create(ar))
            s = self.row[to].slip(S8[to])
            self.walk_slips.append(s)
            new_cnt = tag(f"{k + 1} / 4", 22, ORANGE).next_to(t3, DOWN, buff=0.1)
            self.play(*anims, run_time=0.4) if anims else None
            self.play(*self.row[to].open_anims(s), Transform(cnt, new_cnt) if k else FadeIn(cnt), run_time=0.4)
        self.t3, self.cnt3 = t3, cnt
        self.until_phrase("Չորս արկղ, և երեքը չկա")
        x3 = cross_mark(t3)
        self.play(FadeIn(x3, scale=1.5), run_time=0.4)
        self.until_phrase("Այն հինգ համարի արկղում էր")
        from manim import DashedVMobject
        last = DashedVMobject(row_arrow(self.row[1], self.row[5], ORANGE, 4), num_dashes=18)
        s5 = self.row[5].slip(S8[5], MUTED)
        self.play(Create(last), run_time=0.5)
        self.play(*self.row[5].open_anims(s5), run_time=0.4)
        far = tag("մեկ քայլ այն կողմ", 22, RED).next_to(self.row[5], DOWN, buff=0.15)
        self.play(Circumscribe(s5, color=RED), FadeIn(far), run_time=0.8)
        self.walk_last, self.s5, self.far, self.x3 = last, s5, far, x3
        self.finish_beat()

    def b_return_ask(self):
        self.beat("return_ask")
        row_all = VGroup(*self.row.values(), self.walk_arrows, *self.walk_slips, self.walk_last, self.s5, self.t3,
                         self.x3, self.tries)
        self.play(FadeOut(VGroup(self.cnt3, self.far, self.rule_small)), run_time=0.4)
        self.play(row_all.animate.scale(0.7).move_to([0, 1.45, 0]), run_time=0.8)
        self.until_phrase("վերադառնում էր դեպի երեք թիվը")
        self.play(Indicate(self.walk_last, color=ORANGE), Indicate(self.s5, color=ORANGE), run_time=0.9)
        self.until_phrase("Պատահակա՞ն է սա")
        q = tag("?", 40, ORANGE).next_to(self.t3, RIGHT, buff=0.2)
        self.play(FadeIn(q, scale=1.5), run_time=0.4)
        self.until_phrase("արդյո՞ք շղթան անպայման կվերադառնա")
        self.play(LaggedStart(*[Indicate(a, color=ORANGE, scale_factor=1.05) for a in self.walk_arrows],
                              lag_ratio=0.4), Indicate(self.walk_last, color=ORANGE), run_time=1.2)
        card, rows = predict_card(tag("Ձեր արկղից թղթիկներին հետևելիս՝", 24),
                                  [tag("պտտվում է այլ արկղերի մեջ", 24),
                                   tag("միշտ վերադառնում է Ձեր համարին", 24),
                                   tag("կանգ է առնում իր համարն ունեցող արկղում", 24)], compact=True,
                                  pause_lines=PAUSE)
        fit(card, 7.2)
        card.move_to([3.15, -1.55, 0])
        if card.get_bottom()[1] < -3.75:
            card.shift(UP * (-3.75 - card.get_bottom()[1]))
        lolli = self.sketch_lollipop().move_to([-4.6, -1.2, 0])
        dead = self.sketch_dead_end().move_to([-4.6, -2.7, 0])
        self.until_phrase("այն կարող է պտտվել այլ արկղերի մեջ")
        self.play(FadeIn(card[0]), FadeIn(card[1][0]), FadeIn(card[1][1]), FadeIn(rows[0]), FadeIn(lolli), run_time=0.7)
        self.until_phrase("Երկրորդ՝ միշտ վերադառնում է")
        self.play(FadeIn(rows[1]), run_time=0.4)
        self.until_phrase("կարող է կանգ առնել մի արկղի վրա")
        self.play(FadeIn(rows[2]), FadeIn(dead), run_time=0.5)
        self.until_phrase("Դադար տվեք և մտածեք")
        self.play(Indicate(card[1][0][0], color=ORANGE, scale_factor=1.3), run_time=0.8)
        self.card, self.rows, self.lolli, self.dead, self.q = card, rows, lolli, dead, q
        self.row_all = row_all
        self.finish_beat()
        self.ring(card)

    def sketch_lollipop(self):
        pts = [np.array([-1.4 + 0.4 * k, 0, 0]) for k in range(4)]
        loop_c = np.array([0.6, 0, 0])
        lp = ring_points(3, (0.6, 0), 0.4, start_deg=180)
        dots = VGroup(*[Dot(p, radius=0.06, color=MUTED) for p in pts + lp])
        lines = VGroup(*[Line(a, b, color=MUTED, stroke_width=2.5, buff=0.07) for a, b in zip(pts, pts[1:])])
        lines.add(Line(pts[-1], lp[0], color=MUTED, stroke_width=2.5, buff=0.07))
        lines.add(Arc(radius=0.4, start_angle=0, angle=TAU, arc_center=loop_c, color=MUTED, stroke_width=2.5))
        return VGroup(lines, dots)

    def sketch_dead_end(self):
        pts = [np.array([-1.0 + 0.45 * k, 0, 0]) for k in range(4)]
        dots = VGroup(*[Dot(p, radius=0.06, color=MUTED) for p in pts])
        lines = VGroup(*[Line(a, b, color=MUTED, stroke_width=2.5, buff=0.07) for a, b in zip(pts, pts[1:])])
        hook = Arc(radius=0.16, start_angle=TAU * 0.15, angle=-TAU * 0.8, arc_center=pts[-1] + DOWN * 0.2,
                   color=MUTED, stroke_width=2.5)
        return VGroup(lines, dots, hook)

    def b_return_answer(self):
        """Owner, draft 2 (N15): the old picture (all 8 arcs, crosses and a note over the row) was overloaded. Now the
        chain from box 3 is laid out on one line, the other boxes aside, and each case is shown on its own."""
        from manim import CurvedArrow, DashedVMobject
        self.beat("return_answer")
        mark = right_mark(self.rows[1])
        self.play(FadeIn(mark), run_time=0.4)
        self.play(FadeOut(VGroup(self.card, mark, self.lolli, self.dead, self.q, self.walk_arrows, self.walk_last,
                                 *self.walk_slips, self.s5, self.x3, self.t3)),
                  *[self.row[i].reset_lid() for i in (1, 3, 5, 6, 8)], run_time=0.5)
        self.play(VGroup(*self.row.values(), self.tries).animate.scale(1 / 0.7).move_to([0, 0.35, 0]), run_time=0.6)
        for i, b in self.row.items():
            b.move_to([ROW_XS[i - 1], ROW_Y, 0])
        self.tries.move_to([5.9, 2.4, 0])
        self.until_phrase("Յուրաքանչյուր արկղից սլաք քաշենք")
        arrows = {i: row_arrow(self.row[i], self.row[S8[i]]) for i in S8}
        self.play(LaggedStart(*[Create(arrows[i]) for i in range(1, 9)], lag_ratio=0.25), run_time=1.6)
        self.until_phrase("դուրս է գալիս ճիշտ մեկ սլաք")
        self.play(Circumscribe(self.row[3], color=ORANGE), arrows[3].animate.set_color(ORANGE), run_time=0.8)
        self.until_phrase("մտնում է ճիշտ մեկ սլաք")
        self.play(arrows[5].animate.set_color(BLUE), Circumscribe(self.row[3], color=BLUE), run_time=0.8)
        self.until_phrase("որովհետև յուրաքանչյուր թիվ գրված է")
        slips = [self.row[i].slip(S8[i]) for i in range(1, 9)]
        self.play(*[a.animate.set_stroke(opacity=0.15) for a in arrows.values()],
                  *[FadeIn(s, shift=UP * 0.2) for s in slips], run_time=0.5)
        self.wait(0.6)
        self.play(*[FadeOut(s) for s in slips], *[a.animate.set_stroke(opacity=1) for a in arrows.values()],
                  run_time=0.5)
        # the chain from box 3 on one line; the other three boxes aside
        self.until_phrase("Հիմա հետևեք սլաքներին ձեր արկղից")
        chain, cx = [3, 8, 6, 1, 5], [-5.5, -3.5, -1.5, 0.5, 2.5]
        side = {2: (3.4, -2.45), 7: (4.7, -2.45), 4: (6.1, -1.1)}
        self.play(*[FadeOut(a) for a in arrows.values()],
                  *[self.row[b].animate.move_to([x, ROW_Y, 0]) for b, x in zip(chain, cx)],
                  *[self.row[b].animate.move_to([p[0], p[1], 0]) for b, p in side.items()], run_time=1.2)
        tok3 = prisoner(3, h=0.7).next_to(self.row[3], DOWN, buff=0.2)
        hook4 = self_hook(self.row[4], MUTED, 3)
        self.play(FadeIn(tok3), FadeIn(hook4), run_time=0.4)
        self.until_phrase("շղթան գրեք մեկ տողով")
        ch = [straight_arrow(self.row[a], self.row[b], ORANGE, 4, buff=0.6) for a, b in zip(chain, chain[1:])]
        self.play(LaggedStart(*[Create(a) for a in ch], lag_ratio=0.6), run_time=1.4)
        self.until_phrase("Շղթան երբեք չի կանգնում")
        st = self.row[5].body.get_right()
        stub = Line(st + RIGHT * 0.06, st + RIGHT * 0.85, color=ORANGE, stroke_width=4).add_tip(tip_length=0.18,
                                                                                                 tip_width=0.18)
        qm = tag("?", 40, ORANGE).next_to(stub, RIGHT, buff=0.1)
        self.play(Create(stub), FadeIn(qm), run_time=0.6)
        self.until_phrase("արկղերի քանակը վերջավոր է")
        n8 = line("$8$", "արկղ", text_size=26, tex_size=36, color=MUTED).move_to([-2.0, 2.2, 0])
        self.play(LaggedStart(*[Indicate(self.row[i], scale_factor=1.08) for i in (3, 8, 6, 1, 5, 2, 7, 4)],
                              lag_ratio=0.1), FadeIn(n8), run_time=1.0)
        self.until_phrase("պետք է հասնի մի արկղի, որտեղ արդեն եղել է")
        cands = {b: DashedVMobject(CurvedArrow(self.row[5].body.get_bottom() + DOWN * 0.06,
                                               self.row[b].body.get_bottom() + DOWN * 0.06, angle=-TAU / 5,
                                               color=MUTED, stroke_width=3, tip_length=0.16), num_dashes=22)
                 for b in (8, 6, 1)}
        self.play(FadeOut(VGroup(stub, qm)), *[Create(c) for c in cands.values()], run_time=0.9)
        self.until_phrase("Կարո՞ղ է դա լինել շղթայի մեջտեղի արկղ")
        self.play(LaggedStart(*[Indicate(self.row[b], color=ORANGE) for b in (8, 6, 1)], lag_ratio=0.3),
                  run_time=1.0)
        self.until_phrase("միակ մտնող սլաքն արդեն կա")
        self.play(*[a.animate.set_color(BLUE).set_stroke(width=6) for a in ch[:3]], run_time=0.8)
        self.until_phrase("երկրորդը չի կարող լինել")
        xs = VGroup(*[tex(r"\times", 40, RED).next_to(self.row[b].body, DOWN, buff=0.12) for b in (8, 6, 1)])
        self.play(*[c.animate.set_color(RED) for c in cands.values()], FadeIn(xs, scale=1.4), run_time=0.6)
        self.until_phrase("Ոչ էլ այն արկղը")
        note = tag("միակ մտնող սլաքը՝ իրենից", 22, BLUE).next_to(self.row[4], LEFT, buff=0.3)
        self.play(Indicate(hook4, color=BLUE, scale_factor=1.3), hook4.animate.set_color(BLUE), FadeIn(note),
                  run_time=0.9)
        self.until_phrase("Միայն ձեր արկղի մեջ դեռ ոչ մի սլաք չի մտել")
        ring3 = Circle(radius=0.62, color=BLUE, stroke_width=5).move_to(self.row[3].body)
        self.play(FadeOut(VGroup(*cands.values(), xs, note, n8)), *[a.animate.set_color(ORANGE).set_stroke(width=4)
                                                                     for a in ch[:3]], Create(ring3), run_time=0.6)
        back = CurvedArrow(self.row[5].body.get_top() + UP * 0.06, self.row[3].body.get_top() + UP * 0.06,
                           angle=TAU / 5, color=ORANGE, stroke_width=5, tip_length=0.2)
        self.play(Create(back), run_time=0.8)
        self.until_phrase("շղթան փակվում է հենց այնտեղ")
        self.to_loops8(fade=[*ch, back, ring3, tok3, hook4])
        self.finish_beat()

    def loops8_pos(self):
        pos = {}
        for b, p in zip((1, 5, 3, 8, 6), ring_points(5, (-3.6, -0.5), 1.6)):
            pos[b] = p
        pos[2], pos[7] = np.array([0.9, -0.5, 0]), np.array([2.5, -0.5, 0])
        pos[4] = np.array([4.9, -0.5, 0])
        return pos

    def to_loops8(self, fade=()):
        pos = self.loops8_pos()
        self.loop_arrows = VGroup(ring_arrows(5, (-3.6, -0.5), 1.6, 0.75, color=ORANGE, width=3.5, tip=0.16),
                                  ring_arrows(2, (1.7, -0.5), 0.8, 0.75, start_deg=180, width=3.5, tip=0.16),
                                  ring_arrows(1, (4.9, -0.5), 0.0, 0.75, width=3.5, tip=0.14))
        self.play(*[FadeOut(e) for e in fade], FadeOut(self.tries),
                  *[b.animate.scale(0.75).move_to(pos[i]) for i, b in self.row.items()], run_time=1.4)
        self.play(LaggedStart(*[Create(a) for a in self.loop_arrows], lag_ratio=0.3), run_time=0.8)

    def b_last_box(self):
        self.beat("last_box")
        cyc = tag("ցիկլ", 30, ORANGE).move_to([-3.6, -0.5, 0])
        self.play(FadeIn(cyc, scale=1.4), run_time=0.6)
        self.until_phrase("Ձեզ ետ ուղարկող թղթիկի վրա ձեր համարն է")
        s = self.row[5].slip(3, ORANGE)
        self.play(*self.row[5].open_anims(s), run_time=0.5)
        t3 = prisoner(3, h=0.55).next_to(self.row[3], RIGHT, buff=0.1)
        self.play(FadeIn(t3), run_time=0.3)
        self.until_phrase("ձեր ցիկլի վերջին արկղում")
        dot = Dot(self.row[3].get_center(), radius=0.11, color=ORANGE)
        self.play(FadeIn(dot), run_time=0.2)
        for b in (8, 6, 1, 5):
            self.play(dot.animate.move_to(self.row[b].get_center()), run_time=0.3)
        lastl = tag("վերջինը", 22, ORANGE).next_to(self.row[5], LEFT, buff=0.15)
        self.play(Indicate(self.row[5], color=ORANGE), FadeIn(lastl), run_time=0.6)
        self.until_phrase("արկղերի քանակը չի գերազանցում փորձերի քանակը")
        rule = line("գտնում եք", r"$\iff$", "ցիկլի երկարությունը", r"$\le$", "փորձերի քանակը",
                    text_size=24, tex_size=32).move_to([0, -3.0, 0])
        fit(rule, 12)
        self.play(FadeIn(rule), FadeOut(dot), run_time=0.6)
        self.play(*self.row[5].close_anims(s), run_time=0.4)
        self.lb_bits = VGroup(cyc, t3, lastl, rule)
        self.finish_beat()

    def b_groups(self):
        self.beat("groups")
        self.play(FadeOut(self.lb_bits), run_time=0.4)
        la = self.loop_arrows
        self.until_phrase("մեկը հինգ երկարության")
        t5 = tex("5", 40, RED).move_to([-3.6, -0.5, 0])
        self.play(la[0].animate.set_color(RED), FadeIn(t5), run_time=0.6)
        self.until_phrase("մեկը՝ երկու")
        t2 = tex("2", 40, BLUE).move_to([1.7, 0.8, 0])          # owner, draft 2 (N16): clear of the arrow
        self.play(la[1].animate.set_color(BLUE), FadeIn(t2), run_time=0.5)
        self.until_phrase("մեկը՝ մեկ")
        t1 = tex("1", 40, BLUE).move_to([4.9, 0.4, 0])
        self.play(la[2].animate.set_color(BLUE), FadeIn(t1), run_time=0.5)
        self.until_phrase("Երկու և յոթ համարի բանտարկյալները")
        pos = self.loops8_pos()
        tk = {i: prisoner(i, h=0.5) for i in range(1, 9)}
        for i in (2, 7, 4):
            tk[i].move_to(pos[i] + DOWN * 0.85)
        for i in (1, 5, 3, 8, 6):
            tk[i].move_to(np.array([-3.6, -0.5, 0]) + (pos[i] - np.array([-3.6, -0.5, 0])) * 0.52)
        self.play(FadeIn(tk[2]), FadeIn(tk[7]), run_time=0.4)
        ck = VGroup(check_mark(tk[2]), check_mark(tk[7]))
        self.play(FadeIn(ck), run_time=0.3)
        self.until_phrase("Չորս համարի բանտարկյալն իր համարը գտնում է միանգամից")
        c4 = check_mark(tk[4])
        self.play(FadeIn(tk[4]), run_time=0.3)
        self.play(FadeIn(c4), run_time=0.3)
        self.until_phrase("երկար ցիկլի վրա գտնվող հինգ բանտարկյալներն")
        self.play(t5.animate.move_to([-3.6, 1.55, 0]), FadeIn(VGroup(*[tk[i] for i in (1, 5, 3, 8, 6)])), run_time=0.5)
        xs = [cross_mark(tk[i], RED) for i in (1, 5, 3, 8, 6)]
        self.play(LaggedStart(*[FadeIn(x, scale=1.4) for x in xs], lag_ratio=0.2), run_time=1.0)
        self.until_phrase("կամ միասին են հաղթում")
        hulls = VGroup(Circle(radius=2.05, color=RED, stroke_width=0).set_fill(RED, opacity=0.12).move_to([-3.6, -0.5, 0]),
                       RoundedRectangle(corner_radius=0.5, width=2.9, height=2.6, stroke_width=0)
                       .set_fill(BLUE, opacity=0.12).move_to([1.7, -0.85, 0]),
                       RoundedRectangle(corner_radius=0.5, width=1.3, height=2.6, stroke_width=0)
                       .set_fill(BLUE, opacity=0.12).move_to([4.9, -0.85, 0]))
        hulls.set_z_index(-2)
        self.play(FadeIn(hulls), run_time=0.7)
        self.until_phrase("ոչ մի ցիկլ արկղերի կեսից երկար չէ")
        rule = line("բոլորը հաղթում են", r"$\iff$", "յուրաքանչյուր ցիկլ", r"$\le$", "կեսը",
                    text_size=28, tex_size=36).move_to([0, -3.15, 0])
        fit(rule, 12)
        gt = MathTex(r">4", font_size=36, color=RED).next_to(t5, RIGHT, buff=0.12)
        self.play(FadeIn(rule), FadeIn(gt), run_time=0.6)
        self.finish_beat()

    # ---------------------------------------------------------------- counting

    def b_real(self):
        self.beat("real")
        self.boxes, self.room = make_room()
        self.play(FadeIn(self.room), run_time=0.6)
        self.until_phrase("Դրանք կազմում են")
        targets, arrows = loop_targets()
        for a in arrows:
            a.set_color(MUTED)
        self.play(*[b.animate.scale(0.44).move_to(targets[i][0]) for i, b in self.boxes.items()], run_time=1.6)
        self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.1), run_time=0.8)
        self.real_arrows = arrows
        tags = []
        for loop, (c, r) in zip(LOOPS, RINGS):
            t = tex(str(len(loop)), 34 if r > 0.6 else 26, INK)
            t.move_to(np.array([c[0], c[1], 0]) if r > 0.6 else np.array([c[0], c[1] + r + 0.45, 0]))
            tags.append(t)
        self.until_phrase("երեսուներկու, երեսուն, քսան")
        self.play(LaggedStart(*[FadeIn(t, scale=1.4) for t in tags[:3]], lag_ratio=0.4), run_time=1.0)
        self.until_phrase("վեց, վեց, երեք, երկու և մեկ")
        self.play(LaggedStart(*[FadeIn(t, scale=1.4) for t in tags[3:]], lag_ratio=0.3), run_time=1.2)
        self.until_phrase("Ամենաերկարն ունի երեսուներկու արկղ")
        le = MathTex(r"32\le 50", font_size=44, color=BLUE).move_to([RX + 0.4, 1.2, 0])
        self.play(Indicate(VGroup(arrows[0], tags[0]), color=BLUE, scale_factor=1.05), FadeIn(le), run_time=0.8)
        self.until_phrase("բոլոր հարյուր բանտարկյալներն ազատ կարձակվեին")
        ok = tex(r"\checkmark", 80, BLUE).move_to([RX + 0.4, -0.4, 0])
        self.play(*[a.animate.set_color(BLUE) for a in arrows], *[b.animate.stroke_body(BLUE)
                                                                   for b in self.boxes.values()],
                  FadeIn(ok, scale=1.5), run_time=0.8)
        self.real_bits = VGroup(*tags, le, ok)
        self.finish_beat()

    def b_count_all(self):
        self.beat("count_all")
        self.play(FadeOut(self.real_bits), FadeOut(self.real_arrows), run_time=0.4)
        self.until_phrase("մեկ ցիկլից, որն անցնում է բոլոր հարյուր արկղերով")
        rp = ring_points(100, (-3.6, -0.3), 2.2)
        order = list(range(1, 101))
        random.Random(3).shuffle(order)
        self.big_order = order
        self.play(*[self.boxes[b].animate.scale(0.5).move_to(p).set_stroke(color=MUTED) for b, p in zip(order, rp)],
                  run_time=1.4)
        self.big_ring = ring_arrows(100, (-3.6, -0.3), 2.2, 0.11, width=1.5, tip=0.06, every=5)
        self.play(Create(self.big_ring), run_time=0.8)
        self.until_phrase("Գրենք այն շարքով")
        first = order[:4]
        row1 = MathTex(*[rf"{b}\to" for b in first], r"\cdots\to", rf"{order[-1]}", font_size=30).move_to([2.9, 2.55, 0])
        marker = Dot(rp[0], radius=0.09, color=ORANGE)
        self.play(FadeIn(marker), run_time=0.2)
        for k in range(4):
            self.play(marker.animate.move_to(rp[k]), FadeIn(row1[k]), run_time=0.35)
        self.play(marker.animate.move_to(rp[-1]), FadeIn(row1[4]), FadeIn(row1[5]), run_time=0.5)
        self.until_phrase("մինչև վերջին թղթիկը տանի առաջին արկղին")
        back = CurvedArrowBetween(row1[5].get_bottom(), row1[0].get_bottom())
        self.play(Create(back), marker.animate.move_to(rp[0]), run_time=0.7)
        self.until_phrase("Հարյուր արկղի ցանկացած շարք")
        row2 = MathTex(r"1\to2\to3\to\cdots\to100", font_size=30).move_to([2.9, 1.3, 0])
        back2 = CurvedArrowBetween(row2.get_right() + LEFT * 0.25 + DOWN * 0.15, row2.get_left() + RIGHT * 0.1 + DOWN * 0.15)
        self.play(FadeIn(row2), Create(back2), run_time=0.7)
        self.until_phrase("առաջին տեղի համար ունենք հարյուր տարբերակ")
        sl = MathTex(r"100", r"\cdot99", r"\cdot98\cdots1", r"=100!", font_size=40).move_to([RX, 0.25, 0])
        self.play(FadeIn(sl[0]), run_time=0.4)
        self.until_phrase("հաջորդի համար՝ իննսունինը")
        self.play(FadeIn(sl[1]), run_time=0.4)
        self.until_phrase("և այդպես շարունակ")
        self.play(FadeIn(sl[2]), run_time=0.4)
        self.until_phrase("ընդամենը հարյուր ֆակտորիալ շարք")
        fr = SurroundingRectangle(sl[3], color=ORANGE, buff=0.1, corner_radius=0.08)
        self.play(FadeIn(sl[3]), Create(fr), run_time=0.6)
        self.ca = dict(row1=row1, back=back, row2=row2, back2=back2, sl=sl, fr=fr, marker=marker, rp=rp)
        self.finish_beat()

    def b_rotate(self):
        self.beat("rotate")
        ca = self.ca
        self.until_phrase("ցիկլն առաջին արկղի գաղափար չունի")
        self.play(ca["marker"].animate.move_to(ca["rp"][1]), run_time=0.5)
        self.until_phrase("Սկսեք այն հաջորդ արկղից")
        o = self.big_order
        row3 = MathTex(*[rf"{b}\to" for b in o[1:4]], r"\cdots\to", rf"{o[-1]}\to", rf"{o[0]}", font_size=30)
        row3.move_to(ca["row2"])
        self.play(FadeOut(VGroup(ca["row2"], ca["back2"])), FadeIn(row3), run_time=0.7)
        self.until_phrase("գրվում է հարյուր անգամ")
        br = Brace(VGroup(ca["row1"], row3), RIGHT, color=MUTED)
        x100 = VGroup(tag("նույն ցիկլը", 22, MUTED), MathTex(r"\times100", font_size=34, color=ORANGE))
        x100.arrange(DOWN, buff=0.08).next_to(br, RIGHT, buff=0.12)
        if x100.get_right()[0] > 6.9:
            VGroup(br, x100).shift(LEFT * (x100.get_right()[0] - 6.9))
        self.play(FadeIn(br), FadeIn(x100), run_time=0.6)
        self.until_phrase("հարյուր ֆակտորիալ բաժանած հարյուր է")
        f1 = MathTex(r"\frac{100!}{100}", font_size=42).move_to([2.4, -1.35, 0])
        self.play(FadeIn(f1), run_time=0.5)
        self.until_phrase("հավասարահնարավոր եղանակների քանակը")
        f2 = MathTex(r"P=\frac{100!/100}{100!}", font_size=42).move_to([RX + 0.2, -1.35, 0])
        self.play(ReplacementTransform(f1, f2), run_time=0.6)
        self.until_phrase("հավանականությունը մեկ հարյուրերորդ է")
        f3 = MathTex(r"=\tfrac{1}{100}", font_size=46, color=BLUE).next_to(f2, RIGHT, buff=0.15)
        if f3.get_right()[0] > 6.8:
            VGroup(f2, f3).shift(LEFT * (f3.get_right()[0] - 6.8))
        box = SurroundingRectangle(VGroup(f2, f3), color=BLUE, buff=0.12, corner_radius=0.08)
        self.play(FadeIn(f3), Create(box), run_time=0.6)
        self.p100 = VGroup(f2, f3, box)
        self.rot_bits = VGroup(ca["row1"], ca["back"], row3, ca["sl"], ca["fr"], ca["marker"], br, x100)
        self.finish_beat()

    def b_count_sixty(self):
        self.beat("count_sixty")
        self.play(FadeOut(self.rot_bits), self.p100.animate.scale(0.6).move_to([5.6, 2.7, 0]), FadeOut(self.big_ring),
                  *[b.animate.scale(BOXW / b.body.width).move_to(room_pos(i)) for i, b in self.boxes.items()],
                  run_time=1.0)
        self.until_phrase("Հիմա վաթսուն երկարության ցիկլ")
        self.play(Indicate(self.room, scale_factor=1.02), run_time=0.6)
        self.until_phrase("Ընտրենք նրա վաթսուն արկղը")
        chosen = sorted(random.Random(60).sample(range(1, 101), 60))
        rest = [i for i in range(1, 101) if i not in chosen]
        self.play(*[self.boxes[i].animate.fill_body(RED, 0.55) for i in chosen], run_time=0.8)
        f = MathTex(r"C_{100}^{60}", r"\cdot\frac{60!}{60}", r"\cdot40!", font_size=40).move_to([RX, 1.6, 0])
        self.play(FadeIn(f[0]), run_time=0.4)
        self.until_phrase("զուգորդություն հարյուրից վաթսունական")
        # owner, draft 2 (N18): the combination also as C_100^60, not only as the binomial
        note = MathTex(r"C_{100}^{60}=\binom{100}{60}=\frac{100!}{60!\,40!}", font_size=32, color=MUTED)
        note.move_to([RX, 0.6, 0])
        self.play(Indicate(f[0], color=ORANGE), FadeIn(note, shift=UP * 0.2), run_time=0.8)
        self.until_phrase("Դարձնենք դրանք ցիկլ")
        # owner, draft 2 (N19): the other forty leave first, so the ring is never drawn under boxes
        rp = ring_points(60, (-4.2, 0.2), 1.6)
        prng = random.Random(40)
        pile_pos = {b: [-1.4 + prng.uniform(-0.9, 0.9), -1.8 + prng.uniform(-0.8, 0.8), 0] for b in rest}
        for b in chosen:
            self.boxes[b].set_z_index(3)
        self.play(*[self.boxes[b].animate.scale(0.5).move_to(pile_pos[b]) for b in rest],
                  *[self.boxes[b].animate.scale(0.36).move_to(p) for b, p in zip(chosen, rp)], run_time=1.2)
        ring60 = ring_arrows(60, (-4.2, 0.2), 1.6, 0.18, color=RED, width=2, tip=0.07, every=4).set_z_index(4)
        self.play(Create(ring60), FadeIn(f[1]), run_time=0.7)
        self.until_phrase("նույն պտույտի փաստարկով")
        mk = Dot(rp[0], radius=0.09, color=ORANGE)
        self.play(FadeIn(mk), run_time=0.2)
        self.play(Rotating(mk, about_point=np.array([-4.2, 0.2, 0])), run_time=1.0)
        self.play(FadeOut(mk), run_time=0.2)
        self.until_phrase("Մնացած քառասուն արկղը լրացնենք")
        pile = VGroup(*[self.boxes[b] for b in rest])
        self.play(Indicate(pile, color=ORANGE, scale_factor=1.04), FadeIn(f[2]), run_time=0.9)
        self.until_phrase("ֆակտորիալները կրճատվում են")
        g = MathTex(r"\frac{100!}{60!\,40!}", r"\cdot\frac{60!}{60}", r"\cdot40!", font_size=40).move_to([RX, 1.6, 0])
        self.play(ReplacementTransform(f, g), FadeOut(note), run_time=0.6)
        strikes = VGroup(Line(g[0].get_corner(DOWN + LEFT), g[0].get_right(), color=RED, stroke_width=3),
                         Line(g[1].get_left(), g[1].get_corner(UP + RIGHT), color=RED, stroke_width=3),
                         Line(g[2].get_corner(DOWN + LEFT), g[2].get_corner(UP + RIGHT), color=RED, stroke_width=3))
        self.play(LaggedStart(*[Create(s) for s in strikes], lag_ratio=0.4), run_time=0.7)
        self.until_phrase("հարյուր ֆակտորիալ բաժանած վաթսուն")
        res = MathTex(r"=\frac{100!}{60}", font_size=44).next_to(g, DOWN, buff=0.35)
        self.play(FadeIn(res), run_time=0.5)
        self.until_phrase("Ոչինչ երկու անգամ չի հաշվված")
        # owner, draft 4 (D8): at (0.9, -2.1) the P box below grew into the crossed ring; now it sits higher, clear of it
        ghost = dot_ring(60, (0.9, -0.55), 0.7, color=RED, r=0.03).set_z_index(6)
        self.play(FadeIn(ghost), run_time=0.5)
        nx = Cross(ghost, stroke_color=RED, stroke_width=5)
        self.play(Create(nx), run_time=0.4)
        self.until_phrase("երկրորդ ցիկլը չէր տեղավորվի")
        ineq = MathTex(r"60+60>100", font_size=36, color=RED).move_to([RX, -0.9, 0])
        self.play(FadeIn(ineq), run_time=0.5)
        # owner, draft 4 (D7): say and show the division by all 100! arrangements, as for the 100-cycle (self.p100)
        self.until_phrase("Հավանականությունը կլինի")
        p60 = MathTex(r"P=\frac{100!/60}{100!}", r"=\frac1{60}", font_size=42, color=BLUE).move_to([RX, -2.15, 0])
        self.play(FadeIn(p60[0]), run_time=0.5)
        self.until_phrase("բաժանած բոլոր դասավորությունների քանակին")
        self.play(Indicate(self.p100, color=BLUE, scale_factor=1.15), run_time=0.8)
        self.until_phrase("այսինքն՝ մեկ վաթսուներորդ")
        fr = SurroundingRectangle(p60, color=BLUE, buff=0.12, corner_radius=0.08)
        self.play(FadeIn(p60[1]), Create(fr), run_time=0.6)
        self.until_phrase("Նույն ձևով հիսունից մեծ ցանկացած երկարության համար")
        gen = MathTex(r"P_L=\tfrac1L,\quad L>50", font_size=44, color=BLUE).move_to([RX, -2.1, 0])
        fr2 = SurroundingRectangle(gen, color=BLUE, buff=0.14, corner_radius=0.08)
        self.play(ReplacementTransform(p60, gen), ReplacementTransform(fr, fr2), run_time=0.7)
        self.gen = VGroup(gen, fr2)
        self.finish_beat()

    # ---------------------------------------------------------------- the sum and the floor

    def bars_axes(self):
        """x: loop length 50..100 over -6.4..0; y: 0..0.025 over 3 units from y0 = -2.6."""
        x0, y0, w, h = -6.4, -2.6, 6.4, 3.0
        X = lambda L: x0 + (L - 50) / 50 * w         # noqa: E731
        Y = lambda v: y0 + v / 0.025 * h            # noqa: E731
        ax = VGroup(Line([x0, y0, 0], [x0 + w + 0.2, y0, 0], color=MUTED, stroke_width=2),
                    Line([x0, y0, 0], [x0, y0 + h + 0.1, 0], color=MUTED, stroke_width=2))
        labs = VGroup(*[tex(str(L), 22, MUTED).next_to([X(L), y0, 0], DOWN, buff=0.08) for L in (50, 75, 100)])
        return X, Y, VGroup(ax, labs)

    def fail_bars(self, X, Y, color=RED):
        return VGroup(*[Polygon([X(k - 1), Y(0), 0], [X(k), Y(0), 0], [X(k), Y(1 / k), 0], [X(k - 1), Y(1 / k), 0],
                                stroke_color=BG, stroke_width=0.6).set_fill(color, opacity=0.75) for k in range(51, 101)])

    def b_sum(self):
        self.beat("sum")
        x0, x1 = -6.4, 3.6
        cellw = (x1 - x0) / 100
        strip = VGroup(*[Rectangle(width=cellw, height=0.3, stroke_color=MUTED, stroke_width=0.6).move_to(
            [x0 + cellw * (k + 0.5), 2.4, 0]) for k in range(100)])
        self.until_phrase("Հիսունից երկար երկու ցիկլի")
        bar1 = Rectangle(width=cellw * 51, height=0.3, stroke_width=0).set_fill(RED, opacity=0.7)
        bar1.move_to([x0 + cellw * 25.5, 2.4, 0])
        self.play(FadeIn(strip), GrowFromEdge(bar1, LEFT), run_time=0.8)
        self.until_phrase("հարյուրից ավելի արկղ")
        bar2 = bar1.copy().set_fill(RED, opacity=0.5).move_to([x0 + cellw * (51 + 25.5), 2.4, 0])
        ineq = MathTex(r"51+51>100", font_size=34, color=RED).move_to([5.3, 2.4, 0])
        self.play(FadeIn(bar2, shift=RIGHT * 0.5), FadeIn(ineq), run_time=0.7)
        self.until_phrase("միաժամանակ տեղի չեն ունենում")
        self.play(Wiggle(bar2, n_wiggles=4), run_time=0.6)
        self.play(FadeOut(bar2, shift=UP * 0.3), run_time=0.4)
        self.until_phrase("կարող ենք դրանք գումարել")
        X, Y, axes = self.bars_axes()
        self.X, self.Y, self.axes = X, Y, axes
        self.bars = self.fail_bars(X, Y)
        pf = VGroup(tag("պարտվելու հավանականություն", 24, RED)).move_to([RX, 1.4, 0])
        self.play(FadeIn(axes), FadeIn(pf), run_time=0.5)
        self.until_phrase("մեկ հիսունմեկերորդ")
        terms = MathTex(r"\tfrac1{51}", r"+\tfrac1{52}", r"+\cdots+\tfrac1{100}", font_size=40).move_to([RX, 0.6, 0])
        self.play(GrowFromEdge(self.bars[0], DOWN), FadeIn(terms[0]), run_time=0.5)
        self.until_phrase("մեկ հիսուներկուերորդ")
        self.play(GrowFromEdge(self.bars[1], DOWN), FadeIn(terms[1]), run_time=0.5)
        self.until_phrase("և այդպես մինչև մեկ հարյուրերորդ")
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in self.bars[2:]], lag_ratio=0.05), FadeIn(terms[2]),
                  run_time=1.2)
        self.until_phrase("մոտավորապես վաթսունինը տոկոս")
        tot = MathTex(r"\approx0.688", font_size=44, color=RED).move_to([RX, -0.3, 0])
        self.play(FadeIn(tot), run_time=0.5)
        self.until_phrase("հաղթում են մոտավորապես երեսունմեկ")
        win = VGroup(tag("հաղթանակ՝", 26, BLUE), MathTex(r"1-0.688\approx0.312", font_size=42, color=BLUE))
        win.arrange(RIGHT, buff=0.2).move_to([RX, -1.3, 0])
        self.winbox = SurroundingRectangle(win, color=BLUE, buff=0.14, corner_radius=0.08)
        self.play(FadeIn(win), Create(self.winbox), run_time=0.6)
        self.until_phrase("ընդամենը երկու բանտարկյալի հաջողելու")
        two = VGroup(prisoner(1, h=0.45), prisoner(2, h=0.45), MathTex(r"\tfrac12\cdot\tfrac12=0.25", font_size=34),
                     MathTex(r"<0.312", font_size=34, color=BLUE)).arrange(RIGHT, buff=0.2).move_to([RX, -2.55, 0])
        self.play(FadeIn(two), run_time=0.6)
        self.win = win
        self.sum_bits = VGroup(strip, bar1, ineq, pf, terms, tot, two)
        self.finish_beat()

    def b_four(self):
        """Owner, draft 2 (N20): "i dont get what is being done ... the 4 box check". One arrangement is built first
        (four boxes, their slips, the arrows, the boxes shrinking to dots), so a small picture means something."""
        self.beat("four")
        self.play(FadeOut(VGroup(self.sum_bits, self.bars, self.axes)),
                  VGroup(self.win, self.winbox).animate.scale(0.6).move_to([4.9, 2.8, 0]), run_time=0.6)
        self.until_phrase("չորս բանտարկյալի վրա")
        t = tag("4 արկղ, 2 փորձ", 26, MUTED).move_to([-4.6, 2.85, 0])
        self.play(FadeIn(t), run_time=0.4)
        from itertools import permutations
        perms = list(permutations(range(4)))
        groups = {1: [], 2: [], 3: [], 4: []}
        for p in perms:
            groups[max(len(c) for c in cycles(list(p)))].append(p)
        win_ps = groups[1] + groups[2]
        assert len(win_ps) == 10 and len(groups[3]) == 8 and len(groups[4]) == 6
        ex_perm = (1, 0, 3, 2)                                  # box 1 <-> 2, box 3 <-> 4: two loops of two
        sq = [np.array(p) for p in ((-4.4, 1.0, 0), (-2.2, 1.0, 0), (-2.2, -1.0, 0), (-4.4, -1.0, 0))]
        ex = [Box(i + 1, w=0.9, h=0.7, num_size=30).move_to(sq[i]) for i in range(4)]
        self.until_phrase("Ահա մեկ դասավորություն")
        self.play(LaggedStart(*[FadeIn(b, scale=0.6) for b in ex], lag_ratio=0.15), run_time=0.7)
        self.until_phrase("չորս արկղ և նրանց թղթիկները")
        slips = [ex[i].slip(ex_perm[i] + 1, size=30) for i in range(4)]
        self.play(*[a for i in range(4) for a in ex[i].open_anims(slips[i])], run_time=0.6)
        self.until_phrase("Սլաքներով այն դառնում է փոքր նկար")
        arr = VGroup(*[Line(sq[a], sq[b], color=MUTED, stroke_width=4, buff=0.62)
                       .add_tip(tip_length=0.18, tip_width=0.18).add_tip(tip_length=0.18, tip_width=0.18, at_start=True)
                       for a, b in ((0, 1), (2, 3))])
        self.play(*[a for i in range(4) for a in ex[i].close_anims(slips[i])], Create(arr), run_time=0.8)
        self.until_phrase("կետերն արկղերն են")
        dots = VGroup(*[Dot(sq[i], radius=0.12, color=INK) for i in range(4)])
        self.play(*[ReplacementTransform(ex[i], dots[i]) for i in range(4)], run_time=0.8)
        self.until_phrase("սլաքը տանում է թղթիկի համարով արկղին")
        self.play(Indicate(arr, color=ORANGE, scale_factor=1.05), run_time=0.8)
        cell = 0.95

        def block(ps, cols, x_left):
            g = VGroup()
            for k, p in enumerate(ps):
                r, c = divmod(k, cols)
                g.add(mini_perm(list(p), size=cell).move_to([x_left + (c + 0.5) * cell, 1.85 - r * cell, 0]))
            return g
        bA = block(win_ps, 5, -6.5)
        bB = block(groups[3], 4, -6.5 + 5 * cell + 0.6)
        bC = block(groups[4], 3, -6.5 + 9 * cell + 1.2)
        labs = VGroup(line("ցիկլ", r"$\le2$", text_size=22, tex_size=30, color=BLUE).next_to(bA, DOWN, buff=0.2),
                      tag("3-ի ցիկլ", 22, RED).next_to(bB, DOWN, buff=0.2),
                      tag("4-ի ցիկլ", 22, RED).next_to(bC, DOWN, buff=0.2))
        self.until_phrase("չորս ֆակտորիալ")                          # owner, draft 4 (D9)
        f24 = MathTex(r"4!=24", font_size=40, color=ORANGE).next_to(t, RIGHT, buff=0.6)
        self.play(FadeIn(f24, scale=1.3), run_time=0.5)
        self.until_phrase("քսանչորս եղանակով, ահա բոլորը")
        idx = win_ps.index(ex_perm)
        example = VGroup(arr, dots)
        self.play(example.animate.scale_to_fit_height(bA[idx].height * 0.8).move_to(bA[idx]), run_time=0.6)
        self.remove(example)
        self.add(bA[idx])
        rest = [m for k, m in enumerate(bA) if k != idx] + list(bB) + list(bC)
        self.play(LaggedStart(*[FadeIn(m, scale=0.7) for m in rest], lag_ratio=0.05), FadeIn(labs), run_time=1.4)
        self.until_phrase("Դրանցից տասում")
        frA = VGroup(*[SurroundingRectangle(m, color=BLUE, buff=0.04, stroke_width=2) for m in bA])
        self.play(LaggedStart(*[Create(f) for f in frA], lag_ratio=0.1), run_time=1.0)
        self.until_phrase("երկու փորձից. դրանք կապույտ են")
        tally = MathTex(r"10/24", font_size=40, color=BLUE).next_to(labs[0], DOWN, buff=0.2)
        okA = tag("բոլորը գտնում են", 22, BLUE).next_to(tally, DOWN, buff=0.1)
        self.play(FadeIn(tally), FadeIn(okA), run_time=0.5)
        self.until_phrase("Մնացած տասնչորսում")
        frR = VGroup(*[SurroundingRectangle(m, color=RED, buff=0.04, stroke_width=2) for m in [*bB, *bC]])
        self.play(LaggedStart(*[Create(f) for f in frR], lag_ratio=0.05), run_time=0.9)
        self.until_phrase("ինչ-որ մեկը չի գտնում. դրանք կարմիր են")
        failR = tag("ինչ-որ մեկը չի գտնում", 22, RED).next_to(VGroup(labs[1], labs[2]), DOWN, buff=0.45)
        self.play(FadeIn(failR), Indicate(VGroup(labs[1], labs[2]), color=RED), run_time=0.6)
        self.until_phrase("Բանաձևը տալիս է")
        fm = MathTex(r"1", r"-\tfrac13", r"-\tfrac14", r"=\tfrac5{12}", r"=\tfrac{10}{24}", font_size=46)
        fm.move_to([1.2, -2.7, 0])
        self.play(FadeIn(fm[0]), run_time=0.3)
        self.until_phrase("հանած մեկ երրորդ")
        self.play(FadeIn(fm[1]), Indicate(bB, color=RED, scale_factor=1.03),
                  FadeIn(tex("8/24", 28, RED).next_to(labs[1], DOWN, buff=0.15)), run_time=0.6)
        self.until_phrase("հանած մեկ չորրորդ")
        self.play(FadeIn(fm[2]), Indicate(bC, color=RED, scale_factor=1.03),
                  FadeIn(tex("6/24", 28, RED).next_to(labs[2], DOWN, buff=0.15)), run_time=0.6)
        self.until_phrase("հինգ տասներկուերորդ")
        self.play(FadeIn(fm[3]), run_time=0.4)
        self.until_phrase("տասը քսանչորսից")
        self.play(FadeIn(fm[4]), run_time=0.4)
        self.until_phrase("ճիշտ ինչպես հաշվեցինք")
        ok = tex(r"\checkmark", 44, BLUE).next_to(tally, RIGHT, buff=0.2)
        self.play(FadeIn(ok), Indicate(VGroup(tally, fm[4]), color=BLUE), run_time=0.7)
        self.finish_beat()

    def b_simulate(self):
        self.beat("simulate")
        self.fade_all(keep=[self.head, self.win, self.winbox], run_time=0.4)
        small = make_room()[1].scale(0.4).move_to([-5.3, 1.95, 0])
        sq = VGroup(*[Square(0.15, stroke_width=0).set_fill(MUTED, opacity=0.25) for _ in range(400)])
        sq.arrange_in_grid(20, 20, buff=0.02).move_to([-3.0, -1.25, 0])
        self.play(FadeIn(small), FadeIn(sq), run_time=0.4)
        # the log axis: games 1..10 000 over x 0.6..6.4; share of games won 0..1 over y -2.4..0.9
        # (owner, draft 4 (D10): the axis used to stop at 0.6 while the curve starts at 1, above it)
        lx = lambda g: 0.6 + np.log10(g) / 4 * 5.8      # noqa: E731
        ly = lambda s: -2.4 + s * 3.3                    # noqa: E731
        ax = VGroup(Line([0.6, -2.4, 0], [6.5, -2.4, 0], color=MUTED, stroke_width=2),
                    Line([0.6, -2.4, 0], [0.6, ly(1) + 0.1, 0], color=MUTED, stroke_width=2),
                    *[Line([0.55, ly(v), 0], [0.65, ly(v), 0], color=MUTED, stroke_width=2) for v in (0.5, 1)],
                    *[tex(s, 20, MUTED).next_to([lx(g), -2.4, 0], DOWN, buff=0.08)
                      for g, s in ((1, "1"), (10, "10"), (100, "100"), (1000, "1000"), (10000, "10\\,000"))],
                    *[tex(s, 20, MUTED).next_to([0.55, ly(v), 0], LEFT, buff=0.08)
                      for v, s in ((0, "0"), (0.5, "0.5"), (1, "1"))],
                    tag("խաղերի քանակը", 20, MUTED).move_to([lx(100), -3.05, 0]),
                    tag("հաղթանակների բաժինը", 20, MUTED).next_to([0.6, ly(1) + 0.1, 0], UP, buff=0.1).align_to(
                        [0.6, 0, 0], LEFT))
        ref = DashedLineX(lx(1), lx(10000), ly(P100))
        self.until_phrase("Համակարգչով արել ենք սիմուլյացիա")
        pts = [np.array([lx(g), ly(MARKS[g - 1] / g), 0]) for g in sorted(set(int(round(10 ** (k / 40))) for k in range(161)))]
        curve = VMobject(stroke_color=ORANGE, stroke_width=3).set_points_as_corners(pts)
        fills = [sq[k].animate.set_fill(BLUE if FOUND[k] == 100 else RED, opacity=0.85) for k in range(400)]
        self.play(FadeIn(ax), Create(ref), run_time=0.5)
        self.play(LaggedStart(*fills, lag_ratio=0.02), Create(curve), run_time=6.0)
        self.until_phrase("ամեն անգամ հարյուր բանտարկյալով")
        t100 = tag("100 բանտարկյալ, 50 փորձ", 20, MUTED).next_to(small, DOWN, buff=0.12)
        self.play(Indicate(small, scale_factor=1.05), FadeIn(t100), run_time=0.6)
        self.until_phrase("երեք հազար հարյուր հիսուն")
        cnt = MathTex(r"3150\,/\,10\,000", font_size=40).move_to([RX + 1.3, 2.2, 0])
        self.play(FadeIn(cnt), run_time=0.5)
        self.until_phrase("երեսունմեկ ու կես տոկոս")
        pc = MathTex(r"=31.5\%", font_size=44, color=BLUE).next_to(cnt, DOWN, buff=0.15)
        self.play(FadeIn(pc), run_time=0.5)
        self.until_phrase("մոտ այն թվին, որը հաշվեցինք")
        self.play(Indicate(ref, color=BLUE), Indicate(self.win, color=BLUE), run_time=0.9)
        self.finish_beat()

    def b_forever(self):
        self.beat("forever")
        self.fade_all(keep=[self.head], run_time=0.5)
        qs = VGroup(*[VGroup(tex(n, 34, MUTED), tex(v, 34, c)).arrange(RIGHT, buff=0.5)
                      for n, v, c in (("100", "0.312", BLUE), (r"1\,000", "?", ORANGE), (r"1\,000\,000", "?", ORANGE))])
        qs.arrange(DOWN, buff=0.3, aligned_edge=RIGHT).move_to([-3.2, 0.4, 0])
        nlab = tag("բանտարկյալ", 22, MUTED).next_to(qs, UP, buff=0.3).align_to(qs, LEFT)
        self.play(FadeIn(nlab), LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in qs], lag_ratio=0.3), run_time=0.9)
        self.until_phrase("բանտարկյալները մեկ միլիոն")
        mil = tex(r"1\,000\,000", 40, ORANGE).move_to([5.0, 2.75, 0])
        self.play(FadeIn(mil, scale=1.4), Indicate(qs[2], color=ORANGE), run_time=0.6)
        self.until_phrase("սկզբում ենթադրել էին")
        guess = VGroup(tag("հեղինակների առաջին ենթադրությունը՝", 20, MUTED), MathTex(r"\to0", font_size=34, color=MUTED))
        guess.arrange(RIGHT, buff=0.15).move_to([RX, 1.9, 0])
        fit(guess, 6.2)
        self.play(FadeIn(guess), run_time=0.6)
        X, Y, axes = self.bars_axes()
        bars = self.fail_bars(X, Y)
        self.until_phrase("Մեր գումարի յուրաքանչյուր գումարելին պատկերենք")
        self.play(FadeOut(VGroup(qs, nlab)), run_time=0.3)
        self.play(FadeIn(axes), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.03), run_time=1.2)
        self.until_phrase("նրա մակերեսը հենց այդ գումարելին է")
        b0 = bars[10]
        # layout check, 2026-12-12: centred on the bar, the label ran over the y axis to the frame edge
        wl = tag("լայնություն 1, բարձրություն 1/k", 20, INK).next_to(b0, UP, buff=0.8).align_to(b0, LEFT)
        ar = Line([b0.get_center()[0], wl.get_bottom()[1], 0], b0.get_top(), color=INK, stroke_width=2, buff=0.05)
        self.play(b0.animate.set_fill(ORANGE, opacity=1), FadeIn(wl), Create(ar), run_time=0.7)
        self.until_phrase("Յուրաքանչյուր սյուն գտնվում է")
        xs = np.linspace(49.0, 100, 120)
        curve = VMobject(stroke_color=ORANGE, stroke_width=4).set_points_smoothly([np.array([X(x), Y(1 / x), 0]) for x in xs])
        self.play(Create(curve), FadeOut(wl), FadeOut(ar), b0.animate.set_fill(RED, opacity=0.75), run_time=1.0)
        # inset: one bar's top right corner on the curve
        k = 60
        inset_c = np.array([-1.6, 1.1, 0])
        frame = Square(1.6, color=INK, stroke_width=2).move_to(inset_c).set_fill(BG, opacity=1)
        zx = lambda x: inset_c[0] + (x - (k - 0.25)) * 0.9             # noqa: E731  x in [k-1.05, k+0.55]
        zy = lambda v: inset_c[1] + 0.2 + (v - 1 / k) / 0.0006           # noqa: E731
        zbar = Polygon([zx(k - 1.0), zy(1 / k - 0.00054), 0], [zx(k), zy(1 / k - 0.00054), 0],
                       [zx(k), zy(1 / k), 0], [zx(k - 1.0), zy(1 / k), 0], stroke_width=0).set_fill(RED, opacity=0.75)
        zc = VMobject(stroke_color=ORANGE, stroke_width=4).set_points_smoothly(
            [np.array([zx(x), zy(1 / x), 0]) for x in np.linspace(k - 1.05, k + 0.55, 30)])
        dotc = Dot([zx(k), zy(1 / k), 0], radius=0.06, color=INK)
        inset = VGroup(frame, zbar, zc, dotc)
        link = Line(bars[k - 51].get_top(), frame.get_bottom(), color=MUTED, stroke_width=1.5)
        self.play(FadeIn(inset), Create(link), run_time=0.7)
        self.until_phrase("հիսունից հարյուր միջակայքում")
        area = Polygon(*[np.array([X(x), Y(1 / x), 0]) for x in np.linspace(50, 100, 60)],
                       np.array([X(100), Y(0), 0]), np.array([X(50), Y(0), 0]), stroke_width=0)
        area.set_fill(ORANGE, opacity=0.25).set_z_index(-1)
        f1 = MathTex(r"\tfrac1{51}+\cdots+\tfrac1{100}<\int_{50}^{100}\frac1x\,dx", font_size=38).move_to([RX + 0.3, 0.2, 0])
        self.play(FadeOut(VGroup(inset, link)), FadeIn(area), FadeIn(f1), run_time=0.8)
        self.until_phrase("բնական լոգարիթմ երկու է")
        f1b = MathTex(r"=\ln2\approx0.693", font_size=40, color=ORANGE).next_to(f1, DOWN, buff=0.25)
        self.play(FadeIn(f1b), run_time=0.4)
        self.play(Circumscribe(f1b, color=ORANGE), run_time=0.8)
        self.fv = dict(X=X, Y=Y, axes=axes, bars=bars, curve=curve, area=area, f1=f1, f1b=f1b, mil=mil, guess=guess)
        self.finish_beat()

    def b_floor(self):
        self.beat("floor")
        fv = self.fv
        labs = fv["axes"][1]
        self.until_phrase("ցանկացած թվից մինչև նրա կրկնապատիկն")
        l2 = VGroup(*[MathTex(s, font_size=30, color=MUTED).move_to(l) for s, l in zip(("n", "1.5n", "2n"), labs)])
        self.play(ReplacementTransform(labs, l2), run_time=0.6)
        l3 = VGroup(*[MathTex(s, font_size=24, color=MUTED).move_to(l) for s, l in
                      zip((r"500\,000", r"750\,000", r"1\,000\,000"), l2)])
        self.play(ReplacementTransform(l2, l3), run_time=0.6)
        f2 = MathTex(r"\int_n^{2n}\frac1x\,dx=\ln2n-\ln n=\ln2", font_size=36).move_to([RX + 0.3, -1.4, 0])
        self.play(FadeIn(f2), run_time=0.5)
        self.until_phrase("բանտարկյալների ցանկացած քանակի դեպքում")
        self.play(Indicate(fv["mil"], color=ORANGE), run_time=0.7)
        self.until_phrase("մեծ է, քան մեկ հանած լոգարիթմ երկու")
        self.play(FadeOut(VGroup(fv["guess"], fv["f1"], fv["f1b"], f2)), run_time=0.3)
        fl = VGroup(tag("հաղթանակ՝", 26, BLUE), MathTex(r">1-\ln2", font_size=46, color=BLUE)).arrange(RIGHT, buff=0.2)
        fl.move_to([RX + 0.3, 1.5, 0])
        fbox = SurroundingRectangle(fl, color=BLUE, buff=0.15, corner_radius=0.08)
        self.play(FadeIn(fl), Create(fbox), run_time=0.6)
        self.until_phrase("երեսուն ամբողջ յոթ տասնորդական տոկոս")
        ap = MathTex(r"\approx0.307", font_size=44, color=BLUE).next_to(fl, RIGHT, buff=0.15)
        grp = VGroup(fl, ap)
        if ap.get_right()[0] > 6.8:
            grp.shift(LEFT * (ap.get_right()[0] - 6.8))
        fbox2 = SurroundingRectangle(grp, color=BLUE, buff=0.15, corner_radius=0.08)
        tab = VGroup(*[VGroup(tex(n, 28, MUTED), tex(v, 28, INK)).arrange(RIGHT, buff=0.4)
                       for n, v in (("8", "0.365"), ("100", "0.312"), (r"1\,000\,000", "0.307"))])
        tab.arrange(DOWN, buff=0.15, aligned_edge=RIGHT).move_to([RX + 0.3, 0.0, 0])
        self.play(FadeIn(ap), ReplacementTransform(fbox, fbox2), LaggedStart(*[FadeIn(r) for r in tab], lag_ratio=0.3),
                  run_time=0.9)
        self.until_phrase("Երկու հազար վեց թվականին")
        cw = tag("Քըրթին, Ուորշաուեր, 2006՝ լավագույնն է", 20, MUTED).next_to(tab, DOWN, buff=0.35)
        fit(cw, 6.2)
        self.play(FadeIn(cw), run_time=0.5)
        self.until_phrase("ոչ մի ռազմավարություն ավելի լավ արդյունք չի տալիս")
        self.play(Indicate(fbox2, color=BLUE, scale_factor=1.04), run_time=0.8)
        self.finish_beat()

    # ---------------------------------------------------------------- each prisoner, together

    def b_fair_ask(self):
        self.beat("fair_ask")
        self.until_phrase("ինչքա՞ն է հավանականությունը")
        card, rows = predict_card(tag("Մեկ համարի բանտարկյալն առանձին՝", 24),
                                  [MathTex(r"31\%", font_size=40), MathTex(r"\tfrac12", font_size=40),
                                   VGroup(MathTex(r">\tfrac12", font_size=40))], compact=True, pause_lines=PAUSE)
        fit(card, 6.2)
        card.move_to([RX, -0.3, 0])
        self.play(FadeIn(card[0]), FadeIn(card[1][0]), FadeIn(card[1][1]), run_time=0.6)
        self.until_phrase("մեկ համարի բանտարկյալը, առանձին վերցրած")
        p1 = prisoner(1, h=1.6).move_to([-3.6, 0.2, 0])
        self.play(FadeIn(p1, shift=UP * 0.3), run_time=0.6)
        self.until_phrase("Առաջին տարբերակ՝ երեսունմեկ տոկոս")
        self.play(FadeIn(rows[0]), run_time=0.4)
        self.until_phrase("Երկրորդ՝ մեկ երկրորդ")
        self.play(FadeIn(rows[1]), run_time=0.4)
        self.until_phrase("մեկ երկրորդից ավելի")
        self.play(FadeIn(rows[2]), run_time=0.4)
        self.until_phrase("Դադար տվեք և մտածեք")
        self.play(Indicate(card[1][0][0], color=ORANGE, scale_factor=1.3), run_time=0.8)
        self.fcard, self.frows, self.p1 = card, rows, p1
        self.finish_beat()
        self.ring(card)

    def b_fair_answer(self):
        self.beat("fair_answer")
        mark = right_mark(self.frows[1])
        self.play(FadeIn(mark), run_time=0.4)
        self.play(FadeOut(VGroup(self.fcard, mark)), self.p1.animate.scale(0.45).move_to([-3.6, 0.6, 0]), run_time=0.5)
        self.until_phrase("ինքը գտնվում է դրա վրա")
        ring = dot_ring(60, (-3.6, 0.6), 1.4, color=RED, r=0.045)
        self.play(LaggedStart(*[FadeIn(d) for d in ring], lag_ratio=0.02), self.p1.animate.move_to(ring[0]), run_time=0.9)
        self.until_phrase("մեկ վաթսուներորդ հավանականությամբ")
        f = MathTex(r"\tfrac1{60}", r"\cdot\tfrac{60}{100}", r"=\tfrac1{100}", font_size=46).move_to([RX, 1.6, 0])
        self.play(FadeIn(f[0]), run_time=0.4)
        self.until_phrase("ընդգրկում է հարյուր բանտարկյալից վաթսունին")
        self.play(FadeIn(f[1]), Indicate(ring, color=RED, scale_factor=1.04), run_time=0.6)
        self.until_phrase("ստացվում է մեկ հարյուրերորդ")
        self.play(FadeIn(f[2]), run_time=0.4)
        self.until_phrase("Նույնը հիսունմեկից մինչև հարյուր")
        X, Y, axes = self.bars_axes()
        bars = self.fail_bars(X, Y)
        self.play(FadeOut(ring), FadeOut(self.p1), FadeIn(axes), FadeIn(bars), run_time=0.6)
        flat = VGroup(*[Polygon([X(k - 1), Y(0), 0], [X(k), Y(0), 0], [X(k), Y(0.01), 0], [X(k - 1), Y(0.01), 0],
                                stroke_color=BG, stroke_width=0.6).set_fill(RED, opacity=0.75) for k in range(51, 101)])
        dl = DashedLineX(X(50), X(100), Y(0.01))
        self.play(*[Transform(b, fb) for b, fb in zip(bars, flat)], Create(dl), run_time=1.5)
        self.until_phrase("հիսուն դեպք")
        s = MathTex(r"50\cdot\tfrac1{100}=\tfrac12", font_size=44).move_to([RX, 0.4, 0])
        self.play(FadeIn(s), run_time=0.5)
        self.until_phrase("պարտվում է մեկ երկրորդ հավանականությամբ")
        fl = tag("պարտվում է", 24, RED).next_to(s, DOWN, buff=0.25)
        self.play(FadeIn(fl), run_time=0.4)
        self.until_phrase("հաղթում է մեկ երկրորդ հավանականությամբ")
        p1 = prisoner(1, h=0.9).move_to([RX - 1.2, -1.5, 0])
        h = VGroup(MathTex(r"\tfrac12", font_size=44, color=BLUE), tag("գտնում է", 24, BLUE)).arrange(RIGHT, buff=0.2)
        h.next_to(p1, RIGHT, buff=0.3)
        self.play(FadeIn(p1), FadeIn(h), run_time=0.5)
        self.until_phrase("Երեսունմեկ տոկոսը բոլորի միասին")
        tog = VGroup(MathTex(r"31\%", font_size=36, color=MUTED), tag("բոլորը միասին", 22, MUTED)).arrange(RIGHT, buff=0.15)
        tog.move_to([RX, -2.7, 0])
        self.play(FadeIn(tog), run_time=0.5)
        self.until_phrase("Ռազմավարությունը ոչ ոքի")
        self.play(Indicate(VGroup(p1, h), color=BLUE), run_time=0.8)
        self.fa_bits = VGroup(f, axes, bars, dl, s, fl, p1, h, tog)
        self.finish_beat()

    def b_together(self):
        self.beat("together")
        self.until_phrase("ինչպես են հաղթանակները համընկնում")
        self.play(FadeOut(self.fa_bits), run_time=0.4)
        row = VGroup(*[prisoner(k, h=0.5) for k in range(1, 11)]).arrange(RIGHT, buff=0.18).move_to([0, 0.3, 0])
        halves = VGroup(*[MathTex(r"\tfrac12", font_size=24, color=MUTED).next_to(p, UP, buff=0.08) for p in row])
        self.play(FadeIn(row), FadeIn(halves), run_time=0.5)
        groups = [(0, 3), (4, 5), (6, 9)]
        threads = VGroup(*[Line(row[a].get_bottom() + DOWN * 0.1, row[b].get_bottom() + DOWN * 0.1, color=ORANGE,
                                stroke_width=5) for a, b in groups])
        self.play(Create(threads), run_time=0.6)
        self.wait(0.4)
        self.play(FadeOut(VGroup(row, halves, threads)), run_time=0.4)
        x0, w = -6.4, 6.4
        X = lambda v: x0 + v / 100 * w      # noqa: E731

        def hist(values, y0, hmax, color, scale):
            counts = [0] * 101
            for v in values:
                counts[v] += 1
            bars = VGroup()
            for v, c in enumerate(counts):
                if c:
                    hh = min(hmax, c / scale * hmax)
                    bars.add(Rectangle(width=w / 101, height=hh, stroke_width=0).set_fill(color, opacity=0.85)
                             .move_to([X(v) + w / 202, y0 + hh / 2, 0]))
            return bars, counts
        top_y, bot_y = 0.55, -2.85
        self.until_phrase("Մեր տասը հազար խաղից յուրաքանչյուրում")
        assert len(GUESS) == len(FOUND) == 10000
        gscale = max(1, max(GUESS.count(v) for v in set(GUESS)))
        axes = VGroup()
        for y, ttl, scale, ticks in ((top_y, "գուշակելով", gscale, (4, 8)), (bot_y, "ցիկլերով", 3150, (10, 20, 30))):
            axes.add(Line([x0, y, 0], [x0 + w + 0.15, y, 0], color=MUTED, stroke_width=2))
            # owner, draft 4 (D12): a y axis, in % of the 10 000 games (a bar of height 1.8 = `scale` games)
            axes.add(Line([x0, y, 0], [x0, y + 1.95, 0], color=MUTED, stroke_width=2))
            for pc in ticks:
                hy = y + pc * 100 / scale * 1.8
                if hy <= y + 1.9:
                    axes.add(Line([x0 - 0.05, hy, 0], [x0 + 0.05, hy, 0], color=MUTED, stroke_width=2))
                    axes.add(tex(f"{pc}\\%", 18, MUTED).next_to([x0 - 0.05, hy, 0], LEFT, buff=0.06))
            axes.add(tag(ttl, 22, MUTED).move_to([x0 + 1.0, y + 2.05, 0]))
            axes.add(VGroup(*[tex(str(v), 18, MUTED).next_to([X(v), y, 0], DOWN, buff=0.06) for v in (0, 50, 100)]))
        self.play(FadeIn(axes), run_time=0.5)
        self.until_phrase("հաշվենք, թե քանի բանտարկյալ գտավ")
        xl = tag("քանի բանտարկյալ գտավ իր համարը", 20, MUTED).move_to([x0 + w / 2, bot_y - 0.55, 0])
        self.play(FadeIn(xl), run_time=0.4)
        self.until_phrase("Պատահական գուշակելիս")
        gb, gc = hist(GUESS, top_y, 1.8, MUTED, gscale)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in gb], lag_ratio=0.03), run_time=1.6)
        self.until_phrase("բոլոր հարյուրը գրեթե երբեք չեն գտնում")
        z = tex("0", 30, RED).move_to([X(100), top_y + 0.3, 0])
        self.play(FadeIn(z, scale=1.4), run_time=0.4)
        self.until_phrase("Ցիկլերով")
        lb, lc = hist(FOUND, bot_y, 1.8, RED, 3150)
        for b in lb:
            if b.get_center()[0] > X(99):
                b.set_fill(BLUE, opacity=0.9)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in lb], lag_ratio=0.02), run_time=1.6)
        self.until_phrase("դեպքերի երեսունմեկ տոկոսում")
        p31 = MathTex(r"31.5\%", font_size=38, color=BLUE).move_to([X(100) + 0.55, bot_y + 2.0, 0])
        self.play(FadeIn(p31), run_time=0.5)
        self.until_phrase("կամ հիսունից պակասը")
        brc = Brace(Line([X(0), bot_y, 0], [X(49), bot_y, 0]), UP, color=RED).shift(UP * 0.75)
        p68 = MathTex(r"68.5\%", font_size=34, color=RED).next_to(brc, UP, buff=0.08)
        never = tag("երբեք", 20, MUTED).move_to([X(75), bot_y + 0.3, 0])
        self.play(FadeIn(brc), FadeIn(p68), FadeIn(never), run_time=0.6)
        self.until_phrase("կամ բոլորը միասին են հաղթում")
        tall = VGroup(*[b for b in lb if b.get_center()[0] > X(99)])
        self.play(Indicate(tall, color=BLUE, scale_factor=1.1), run_time=0.7)
        self.until_phrase("մեծ մասը միասին պարտվում է")
        low = VGroup(*[b for b in lb if b.get_center()[0] < X(50)])
        self.play(Indicate(low, color=RED, scale_factor=1.05), run_time=0.7)
        self.finish_beat()

    # ---------------------------------------------------------------- slips, takeaway

    def b_mistakes(self):
        self.beat("mistakes")
        hd = tag("Գտեք սխալը", 32, ORANGE).move_to([-4.3, 2.75, 0])
        self.play(FadeIn(hd), run_time=0.4)
        self.until_phrase("Առաջինը")
        l1 = tag("1. միևնույն է, թե որ արկղն եմ առաջինը բացում", 24).move_to([-0.6, 1.9, 0]).align_to([-6.6, 0, 0], LEFT)
        self.play(FadeIn(l1), run_time=0.5)
        self.until_phrase("Ի՞նչ է մոռացված")
        qm = tag("?", 36, ORANGE).next_to(l1, RIGHT, buff=0.2)
        self.play(FadeIn(qm, scale=1.8), run_time=0.6)    # not with Indicate(qm): it copies the faded start, "?" stays hidden
        # owner, draft 4 (D13): a small pause after each claim, so the viewer can look for the mistake
        self.finish_beat()
        self.ring(VGroup(l1, qm), seconds=3.0)
        self.beat("mistakes_fix1")
        self.until_phrase("Միայն ձեր սեփական արկղից")
        okl = VGroup(ring_arrows(5, (0, 0), 0.5, 0.18, color=BLUE, width=2.5, tip=0.08), *dot_ring(5, (0, 0), 0.5, INK, 0.07))
        okl.move_to([2.2, 0.75, 0])
        start = Circle(radius=0.15, color=BLUE, stroke_width=3).move_to(ring_points(5, (2.2, 0.75), 0.5)[0])
        self.play(FadeIn(okl), Create(start), run_time=0.6)
        self.until_phrase("իսկ ուրիշ արկղից սկսելով")
        other = VGroup(ring_arrows(3, (0, 0), 0.4, 0.18, color=MUTED, width=2.5, tip=0.08), *dot_ring(3, (0, 0), 0.4, INK, 0.07))
        other.move_to([4.6, 0.75, 0])
        st2 = Circle(radius=0.15, color=RED, stroke_width=3).move_to(ring_points(3, (4.6, 0.75), 0.4)[0])
        myn = Dot(ring_points(5, (2.2, 0.75), 0.5)[2], radius=0.09, color=ORANGE)
        r1 = tag("սկսեք Ձեր արկղից", 22, RED).next_to(l1, DOWN, buff=0.15).align_to(l1, LEFT)
        self.play(FadeIn(other), Create(st2), FadeIn(myn), l1.animate.set_color(RED), FadeIn(r1), run_time=0.8)
        self.finish_beat()
        self.beat("mistakes_two")
        self.until_phrase("Երկրորդը")
        tag30 = tag("2. 30 փորձ", 24).move_to([0, -0.6, 0]).align_to([-6.6, 0, 0], LEFT)
        self.play(FadeIn(tag30), run_time=0.4)
        self.until_phrase("մեկ երեսունմեկերորդ")
        eq = MathTex(r"\tfrac1{31}", r"+\cdots+\tfrac1{100}", font_size=40).next_to(tag30, RIGHT, buff=0.3)
        self.play(FadeIn(eq[0]), run_time=0.4)
        self.until_phrase("մինչև մեկ հարյուրերորդ")
        self.play(FadeIn(eq[1]), run_time=0.4)
        self.until_phrase("մեկ ամբողջ տասնինը հարյուրերորդ")
        big = MathTex(r"=1.19>1", font_size=42, color=RED).next_to(eq, RIGHT, buff=0.2)
        self.play(FadeIn(big, scale=1.3), run_time=0.5)
        self.until_phrase("Որտե՞ղ է սխալը")
        qm2 = tag("?", 36, ORANGE).next_to(big, RIGHT, buff=0.2)
        self.play(FadeIn(qm2, scale=1.8), run_time=0.6)
        self.finish_beat()
        self.ring(VGroup(tag30, eq, big, qm2), seconds=3.0)
        self.beat("mistakes_fix2")
        self.until_phrase("մի քանի ցիկլ կարող են միաժամանակ լինել")
        box = Rectangle(width=3.0, height=1.5, color=MUTED, stroke_width=2).move_to([2.8, -2.2, 0])
        h100 = tex("100", 24, MUTED).next_to(box, UP, buff=0.05).align_to(box, LEFT)
        l40a = dot_ring(40, (2.1, -2.2), 0.5, RED, 0.03)
        l40b = dot_ring(40, (3.5, -2.2), 0.5, RED, 0.03)
        r2 = tag("կեսից ցածր՝ դեպքերը համընկնում են", 22, RED).next_to(tag30, DOWN, buff=0.15).align_to(tag30, LEFT)
        self.play(FadeIn(box), FadeIn(h100), FadeIn(l40a), FadeIn(l40b), tag30.animate.set_color(RED), FadeIn(r2),
                  run_time=0.8)
        self.finish_beat()
        self.wait(1.5)                                            # a breath before the summary (D13)

    def b_takeaway(self):
        self.beat("takeaway")
        rows = [VGroup(ring_arrows(3, (0, 0), 0.25, 0.12, color=ORANGE, width=3, tip=0.07),
                       tag("թղթիկները սլաքներ են. Ձեր արկղից անցնում եք Ձեր ցիկլով", 24)).arrange(RIGHT, buff=0.3),
                line("բոլորը հաղթում են", r"$\iff$", "ոչ մի ցիկլ կեսից երկար չէ", text_size=24, tex_size=32),
                VGroup(MathTex(r"P_L=\tfrac1L\ (L>50);", font_size=36),
                       VGroup(tag("հաղթանակ՝", 24), MathTex(r"\approx0.312", font_size=36)).arrange(RIGHT, buff=0.12),
                       MathTex(r">1-\ln2", font_size=36)).arrange(RIGHT, buff=0.3),
                VGroup(tag("յուրաքանչյուրը՝ դեռ", 24), MathTex(r"\tfrac12", font_size=36),
                       tag(", բայց հաղթում են միասին", 24)).arrange(RIGHT, buff=0.15)]
        card = takeaway_card(rows)
        card.move_to([0, -0.2, 0])
        body = card[1]
        frame = card[0]
        self.add(frame.set_stroke(opacity=0).set_fill(opacity=0))
        self.until_phrase("Թղթիկները դառնում են սլաքներ")
        self.play(FadeIn(body[0]), run_time=0.6)
        self.until_phrase("Բոլորը հաղթում են այն և միայն այն դեպքում")
        self.play(FadeIn(body[1]), run_time=0.5)
        self.until_phrase("հայտնվում է մեկ բաժանած իր երկարությանը")
        self.play(FadeIn(body[2][0]), run_time=0.4)
        self.until_phrase("ռազմավարությունը հաղթում է մոտավորապես երեսունմեկ")
        self.play(FadeIn(body[2][1]), run_time=0.4)
        self.until_phrase("միշտ մեծ է, քան մեկ հանած լոգարիթմ երկու")
        self.play(FadeIn(body[2][2]), run_time=0.4)
        self.until_phrase("Ոչ ոք ավելի բախտավոր չի դառնում")
        self.play(FadeIn(body[3][0]), FadeIn(body[3][1]), run_time=0.5)
        self.until_phrase("հիմա նրանք հաղթում են միասին")
        self.play(FadeIn(body[3][2]), frame.animate.set_stroke(opacity=1).set_fill(BG, opacity=0.96), run_time=0.6)
        self.tk = card
        self.finish_beat()

    # ---------------------------------------------------------------- the final task

    def t8_pos(self):
        order = cycles(T8)[0]
        return {b: p for b, p in zip(order, ring_points(8, (-3.6, 0.1), 2.0))}

    def b_final_ask(self):
        self.beat("final_ask")
        self.play(FadeOut(self.tk), run_time=0.5)
        pos = self.t8_pos()
        self.t8 = {i: Box(i, w=0.8, h=0.64, num_size=26).move_to(pos[i]) for i in range(1, 9)}
        self.t8_arrows = ring_arrows(8, (-3.6, 0.1), 2.0, 0.8, width=3, tip=0.14)
        self.play(LaggedStart(*[FadeIn(b, scale=0.6) for b in self.t8.values()], lag_ratio=0.1), run_time=0.8)
        self.play(Create(self.t8_arrows), run_time=0.6)
        self.until_phrase("յուրաքանչյուր բանտարկյալ կարող է բացել չորսը")
        self.tries8 = tag("4 փորձ", 26, ORANGE).move_to([-3.6, 0.1, 0])
        self.play(FadeIn(self.tries8), self.t8_arrows.animate.set_color(RED), run_time=0.5)
        self.play(self.t8_arrows.animate.set_color(MUTED), run_time=0.4)
        self.until_phrase("բարյացակամ պահակը գաղտնի մտնում է")
        guard = prisoner(None, h=0.9, color=MUTED, show_number=False).move_to([-0.4, 2.3, 0])
        self.play(FadeIn(guard, shift=LEFT * 0.4), run_time=0.5)
        self.until_phrase("նայել բոլոր արկղերի մեջ")
        mid = np.mean([b.get_center() for b in self.t8.values()], axis=0)    # slips outside the ring: above a box
        slips = [b.slip(T8[i], size=30, side=normalize(b.get_center() - mid))  # they sat on the ring's arrows
                 for i, b in self.t8.items()]
        self.play(*[FadeIn(s, shift=UP * 0.15) for s in slips], run_time=0.5)
        self.play(*[FadeOut(s) for s in slips], run_time=0.5)
        self.until_phrase("փոխել երկու արկղի թղթիկները տեղերով")
        blank = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.42, height=0.28, stroke_width=0).set_fill(INK, 1)
                         for _ in range(2)]).arrange(RIGHT, buff=0.55).next_to(guard, RIGHT, buff=0.3)
        sw = MathTex(r"\leftrightarrow", font_size=36, color=ORANGE).move_to(blank)
        self.play(FadeIn(blank), FadeIn(sw), run_time=0.5)
        self.until_phrase("դուրս գալ առանց ոչ մի բան ասելու")
        self.play(FadeOut(VGroup(guard, blank, sw), shift=RIGHT * 0.5), run_time=0.6)
        self.until_phrase("Իսկական խաղում՝ հարյուր բանտարկյալով")
        t100 = tag("100 բանտարկյալ, 50 փորձ", 24, MUTED).move_to([RX, 2.75, 0])
        self.play(FadeIn(t100), run_time=0.4)
        self.until_phrase("կարո՞ղ է պահակը միշտ")
        card, rows = predict_card(tag("Մեկ փոխանակում՝ հաղթանակն ապահովվա՞ծ է", 24),
                                  [tag("ոչ, մնում է 31%", 24), tag("այո, միշտ", 24),
                                   tag("միայն եթե ամենաերկար ցիկլը 51 է", 24)], compact=True, pause_lines=PAUSE)
        fit(card, 6.3)
        card.move_to([RX, -0.5, 0])
        self.play(FadeIn(card[0]), FadeIn(card[1][0]), FadeIn(card[1][1]), run_time=0.5)
        self.until_phrase("ոչ, մնում է")
        self.play(FadeIn(rows[0]), run_time=0.4)
        self.until_phrase("այո, միշտ")
        self.play(FadeIn(rows[1]), run_time=0.4)
        self.until_phrase("միայն այն դեպքում, երբ ամենաերկար")
        self.play(FadeIn(rows[2]), run_time=0.4)
        self.until_phrase("Դադար տվեք և մտածեք")
        self.play(Indicate(card[1][0][0], color=ORANGE, scale_factor=1.3), run_time=0.8)
        self.gcard, self.grows, self.t100 = card, rows, t100
        self.finish_beat()
        self.ring(card)

    def swap_anim(self, a, b, perm):
        """Swap the slips of boxes a and b on the T8 ring: the two slips cross; returns the new permutation."""
        sa, sb = self.t8[a].slip(perm[a], size=30), self.t8[b].slip(perm[b], size=30)
        self.play(FadeIn(sa), FadeIn(sb), run_time=0.3)
        pa, pb = sa.get_center(), sb.get_center()
        self.play(sa.animate.move_to(pb), sb.animate.move_to(pa), run_time=0.9)
        self.play(FadeOut(sa), FadeOut(sb), run_time=0.3)
        return swap_slips(perm, a, b)

    def draw_t8_arrows(self, perm, colors):
        """Arrows of a permutation on the T8 ring layout (chords between ring places), coloured per loop."""
        g = VGroup()
        for loop, col in zip(cycles(perm), colors):
            for x in loop:
                y = perm[x]
                if x == y:
                    g.add(self_hook(self.t8[x], col, 3.5, 0.14))
                else:
                    g.add(straight_arrow(self.t8[x], self.t8[y], col, 3.5, buff=0.42, tip=0.16))
        return g

    def b_final_answer(self):
        self.beat("final_answer")
        mark = right_mark(self.grows[1])
        self.play(FadeIn(mark), run_time=0.4)
        self.play(FadeOut(VGroup(self.gcard, mark)), run_time=0.4)
        self.until_phrase("փոխանակում են իրենց սլաքները")
        p, q = np.array([1.6, 2.2, 0]), np.array([3.4, 2.2, 0])
        a1 = Line(p, p + np.array([0.9, -0.9, 0]), color=MUTED, stroke_width=3).add_tip(tip_length=0.14)
        a2 = Line(q, q + np.array([0.9, -0.9, 0]), color=MUTED, stroke_width=3).add_tip(tip_length=0.14)
        sch = VGroup(Dot(p, color=INK), Dot(q, color=INK), a1, a2)
        self.play(FadeIn(sch), run_time=0.4)
        b1 = Line(p, q + np.array([0.9, -0.9, 0]), color=ORANGE, stroke_width=3).add_tip(tip_length=0.14)
        b2 = Line(q, p + np.array([0.9, -0.9, 0]), color=ORANGE, stroke_width=3).add_tip(tip_length=0.14)
        self.play(Transform(a1, b1), Transform(a2, b2), run_time=0.8)
        self.until_phrase("ցիկլը կտրում է երկու մասի")
        cut = VGroup(Circle(radius=0.45, color=BLUE, stroke_width=3).move_to([5.6, 1.85, 0]),   # under the label
                     Circle(radius=0.3, color=BLUE, stroke_width=3).move_to([6.35, 1.25, 0]))
        self.play(FadeIn(cut), run_time=0.5)
        self.until_phrase("Փոխենք մեկ և հինգ համարի արկղերի թղթիկները")
        self.play(FadeOut(VGroup(sch, cut, self.t100)), run_time=0.3)
        perm = dict(T8)
        perm = self.swap_anim(1, 5, perm)
        self.until_phrase("հինգ համարի արկղում հիմա իր սեփական համարն է")
        arr = self.draw_t8_arrows(perm, [RED, BLUE])
        self.play(FadeOut(self.t8_arrows), FadeIn(arr), run_time=0.7)
        self.until_phrase("մնում է յոթ երկարության ցիկլ")
        t7 = tex("7", 40, RED).move_to([-3.6, 0.6, 0])
        self.play(FadeIn(t7), self.tries8.animate.move_to([-3.6, -0.3, 0]), run_time=0.5)
        self.until_phrase("Դեռ երկար է")
        gt = MathTex(r">4", font_size=36, color=RED).next_to(t7, RIGHT, buff=0.12)
        self.play(FadeIn(gt), run_time=0.4)
        self.until_phrase("մեկ թղթիկ իր տեղը վերադարձնել")
        self.play(Indicate(self.t8[5], color=BLUE, scale_factor=1.2), run_time=0.8)
        self.until_phrase("Չեղարկենք այն")
        perm = self.swap_anim(1, 5, perm)
        self.play(FadeOut(VGroup(arr, t7, gt)), FadeIn(self.t8_arrows), run_time=0.5)
        self.until_phrase("փոխենք մեկ և վեց համարի արկղերը")
        perm = self.swap_anim(1, 6, perm)
        self.until_phrase("չորս քայլ հեռու են")
        mk = Dot(self.t8[1].get_center(), radius=0.12, color=ORANGE)
        self.play(FadeIn(mk), run_time=0.2)
        for b in (5, 3, 8, 6):
            self.play(mk.animate.move_to(self.t8[b].get_center()), run_time=0.3)
        self.play(FadeOut(mk), run_time=0.2)
        self.until_phrase("ցիկլը բաժանվում է չորսի և չորսի")
        arr = self.draw_t8_arrows(perm, [BLUE, BLUE])
        f1, f2 = tex("4", 36, BLUE).move_to([-4.6, 0.9, 0]), tex("4", 36, BLUE).move_to([-2.6, -0.7, 0])
        self.play(FadeOut(self.t8_arrows), FadeIn(arr), FadeIn(f1), FadeIn(f2), run_time=0.8)
        self.until_phrase("բոլոր ութ բանտարկյալները հաղթում են")
        tks = VGroup(*[prisoner(i, h=0.45).next_to(self.t8[i], DOWN if self.t8[i].get_y() < 0.1 else UP, buff=0.05)
                       for i in range(1, 9)])
        cks = VGroup(*[check_mark(t, BLUE, 26) for t in tks])
        self.play(LaggedStart(*[FadeIn(t) for t in tks], lag_ratio=0.1), run_time=0.8)
        self.play(FadeIn(cks), run_time=0.4)
        self.fin_bits = VGroup(arr, f1, f2, tks, cks, self.tries8, *self.t8.values())
        self.finish_beat()

    def b_final_rule(self):
        self.beat("final_rule")
        self.until_phrase("Իսկական խաղում")
        self.play(self.fin_bits.animate.scale(0.55).move_to([-4.4, 0.3, 0]), run_time=0.7)
        rr = dot_ring(70, (2.4, 0.1), 1.9, MUTED, 0.04)
        self.play(FadeIn(rr), run_time=0.5)
        self.until_phrase("Վերցրեք նրա ցանկացած արկղը")
        pts = ring_points(70, (2.4, 0.1), 1.9)
        c0 = Circle(radius=0.14, color=ORANGE, stroke_width=4).move_to(pts[0])
        self.play(Create(c0), run_time=0.4)
        self.until_phrase("հիսուն քայլ առաջ է")
        mk = Dot(pts[0], radius=0.08, color=ORANGE)
        self.play(FadeIn(mk), run_time=0.1)
        path = VMobject().set_points_as_corners(pts[:51])
        from manim import MoveAlongPath
        self.play(MoveAlongPath(mk, path), run_time=1.2)
        c50 = Circle(radius=0.14, color=ORANGE, stroke_width=4).move_to(pts[50])
        self.play(Create(c50), FadeOut(mk), run_time=0.3)
        self.until_phrase("մի մասը կունենա ճիշտ հիսուն արկղ")
        r50 = dot_ring(50, (1.2, -0.1), 1.35, BLUE, 0.04)
        self.play(FadeOut(VGroup(c0, c50)), ReplacementTransform(VGroup(*rr[1:51]), r50), run_time=1.0)
        t50 = tex("50", 34, BLUE).move_to([1.2, -0.1, 0])
        self.play(FadeIn(t50), run_time=0.3)
        self.until_phrase("իսկ մյուսը՝ մնացածը")
        r20 = dot_ring(20, (4.8, 0.6), 0.7, BLUE, 0.04)
        self.play(ReplacementTransform(VGroup(rr[0], *rr[51:]), r20), run_time=0.9)
        t20 = tex("20", 30, BLUE).move_to([4.8, 0.6, 0])
        note = line("յուրաքանչյուրը", r"$\le50$", text_size=26, tex_size=34, color=BLUE).move_to([3.0, -2.4, 0])
        self.play(FadeIn(t20), FadeIn(note), run_time=0.5)
        self.fr_bits = VGroup(r50, r20, t50, t20, note)
        self.finish_beat()

    def b_teaser(self):
        self.beat("teaser")
        self.play(FadeOut(self.fr_bits), run_time=0.4)
        self.until_phrase("մի հարց տանը մտածելու համար")              # owner, draft 2 (N26)
        hq = tag("Մի հարց տանը մտածելու համար", 30, ORANGE).move_to([1.6, 2.75, 0])
        self.play(self.fin_bits.animate.scale(0.8).move_to([-4.9, 0.3, 0]), FadeIn(hq), run_time=0.6)
        self.until_phrase("պատասխանը գրեք մեկնաբանություններում")
        cm = tag("Պատասխանը գրեք մեկնաբանություններում", 26, ORANGE).move_to([2.2, -2.75, 0])
        self.play(FadeIn(cm, shift=UP * 0.2), run_time=0.5)
        self.until_phrase("Իսկ ի՞նչ կլինի, եթե")
        self.play(Indicate(hq, color=ORANGE, scale_factor=1.05), run_time=0.6)
        self.until_phrase("պահակը բարյացակամ չէ")
        guard = prisoner(None, h=1.1, color=MUTED, show_number=False).move_to([-0.6, 0.3, 0])
        gring = Circle(radius=0.75, color=RED, stroke_width=4).move_to(guard)
        self.play(FadeIn(guard), Create(gring), run_time=0.6)
        self.until_phrase("հարյուր երկարության մեկ ցիկլ")
        big = VGroup(*[Square(0.11, stroke_color=RED, stroke_width=1.5).set_fill(BG, 1).move_to(p)
                       for p in ring_points(100, (3.5, 0.5), 1.9)])
        arrs = ring_arrows(100, (3.5, 0.5), 1.9, 0.11, color=RED, width=1.5, tip=0.06, every=5)
        q = tag("?", 72, ORANGE).move_to([3.5, 0.5, 0])
        self.play(LaggedStart(*[FadeIn(s) for s in big], lag_ratio=0.01), Create(arrs), run_time=1.0)
        self.play(FadeIn(q, scale=1.5), Indicate(cm, color=ORANGE), run_time=0.6)
        self.finish_beat()
        self.wait(3.0)


# ---------- small helpers that need the scene's palette

def CurvedArrowBetween(a, b, color=MUTED, angle=-TAU / 10):
    from manim import CurvedArrow
    return CurvedArrow(a + DOWN * 0.05, b + DOWN * 0.05, angle=angle, color=color, stroke_width=2.5, tip_length=0.14)


def DashedLineX(x0, x1, y, color=BLUE):
    from manim import DashedLine
    return DashedLine([x0, y, 0], [x1, y, 0], color=color, stroke_width=2.5, dash_length=0.12)


def GrowFromEdge(mob, edge):
    from manim import GrowFromEdge as G
    return G(mob, edge)


def Rotating(mob, about_point):
    from manim import Rotate
    return Rotate(mob, angle=-TAU, about_point=about_point)
