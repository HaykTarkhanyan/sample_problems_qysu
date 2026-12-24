"""How far out does a tower of bricks get? The harmonic series and the integral test, for students who work along (script:
math_analysis/active_videos/harmonic/PLAN.md, version 2; narration/ma_harmonic.hy.json, 22 beats, six stops).

One brick at the edge, a prediction (stop); the rule; two bricks (stop), three, four: the top one is out; the shifts are the harmonic
series; terms that tend to 0 decide nothing (stop); groups of 1/2; how many bricks (stop) and the tower of 31; columns over 1/x, moved
by one; the same for 1/k^2 (stop); the integral test; a race of two points (stop); takeaway; a question for the comments.

Steps (from animations/; PY = the main checkout's .venv python; layout check and renders run on the cloud bench, animations/cloud/bench):
    PY tools/non_essential/check_anchors.py scenes/ma_harmonic_narrated.py narration/ma_harmonic.hy.json
    PY tools/non_essential/draft_narration.py narration/ma_harmonic.hy.json
    NARRATION_DRAFT=1 python tools/non_essential/layout_check.py scenes/ma_harmonic_narrated.py MaHarmonicNarrated
    NARRATION_DRAFT=1 MA_FROM=two_ask MA_TO=tower python tools/render_check.py scenes/ma_harmonic_narrated.py MaHarmonicNarrated
MA_FROM / MA_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations. About 9 min of video.
The drawing layer is in ma_harmonic_stage.py.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_harmonic_stage import (  # noqa: E402
    BLUE, FLAT, HN, INK, MUTED, ORANGE, RED, RIGHT, Counter, Drawn, HarmonicBase, Plot, Shown, ValueTracker, VGroup, VMobject, area, around, arrow, blink, bracket,
    check_at, columns, corners, cross_at, dashed_line, ease_in_out_sine, falling_pair, fit, frame, label, left_at, lines, measure, moving_tiles, off,
    on, parts, pile, pointer, rects, rising, runlight, runner, standing_bars, steps_place, straight, strokes, support, tex, tower, tower_boxes, walker, win, words,
    zoom_tower,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": "Որքա՞ն դուրս կգա աղյուսների աշտարակը",
    "centre": "ծանրության կենտրոն",
    # stops
    "think": "Դադար տվեք և մտածեք", "compute": "Դադար տվեք և հաշվեք", "choose": "Դադար տվեք և ընտրեք", "decide": "Դադար տվեք և որոշեք",
    "overhang": "ելուստ",
    "lean_q": ("Որքա՞ն կարող է լինել", "ելուստը"),
    "lean": ("ա) միշտ 1-ից փոքր", "բ) 1-ից կանցնի, 2-ից՝ ոչ", "գ) որքան ասես մեծ"),
    # the rule
    "support": "հենարան", "limit": "այստեղ՝ սահմանային դիրքում",
    "over": ("Վերևի աղյուսների ընդհանուր", "կենտրոնը հենարանի վերևում է"),
    # two bricks, the tower
    "push_q": ("Որքանո՞վ կարող ենք", "երկուսը միասին հրել աջ"),
    "mass": "թիվը՝ քանի աղյուս",
    "l_n": "$L_n$՝ $n$ աղյուսի ելուստը",
    "forgot": "մոռացվել է վերևի աղյուսը",
    # the series
    "harmonic": "Հարմոնիկ շարք", "partial": "առաջին $n$ անդամի գումարը՝",
    "bounded_q": "Սահմանափա՞կ են", "beyond_q": "թե՞ կանցնեն ցանկացած թվից",
    # the slip
    "friend": ("«Տեղաշարժերը ձգտում են 0-ի,", "ուրեմն", "ելուստը սահմանափակ է»"),
    "terms": "$a_k$՝ շարքի անդամները",
    "slip": (("ա) մասնակի գումարները", "սահմանափակ են"), ("բ) կանցնեն ցանկացած", "թվից"), ("գ) միայն այս պայմաններից", "չենք կարող որոշել")),
    "groups": "$m$ խումբ",
    "any_group": "Ցանկացած խմբում՝",
    # infinite
    "level": "$A$՝ ցանկացած թիվ",
    # the count
    "bricks": "$n$ աղյուս", "sum": "գումարը՝ $H_n$",
    "one_group": ("մեկ խումբ՝", "առնվազն $+\\tfrac12$"),
    "count_q": ("Ո՞ր տողն է առաջինը", "երաշխավորում, որ"),
    "guarantee": "խմբերը երաշխավորում են՝", "really": "իրականում առաջինը՝",
    "thirty_one": "31 աղյուս",
    # columns
    "term_area": "մակերեսը հենց անդամն է", "n_terms": "$n$՝ անդամների թիվը",
    "thousand": "$n=1000$",
    "inverse_squares": "Քառակուսիների հակադարձները",
    "bound_q": ("Ի՞նչ վերին եզր", "կտա նույն տեղաշարժը"),
    "converges": "շարքը զուգամետ է",
    # the test
    "test": "Կոշիի ինտեգրալային հայտանիշ", "theorem": "թեորեմ 2.9",
    "f_cond": ("$f$-ը դրական է և նվազում է", "$[1,+\\infty)$-ում,  $a_k=f(k)$"),
    "both": ("երկուսն էլ աճում են $n$-ի հետ.", "մեկը սահմանափակ է՝ մյուսն էլ"),
    "sum_": "գումար", "area_": "մակերես", "finite": "վերջավոր", "infinite": "անվերջ",
    # the race
    "last": "Վերջին խնդիրը",
    "places": "$x_n,\\ y_n$՝ կետերի տեղը $n$ քայլից հետո",
    "race_q": ("Ո՞րը կանցնի ցանկացած", "հեռավորությունից"), "race_q2": "Ո՞վ կլինի առջևում",
    # takeaway
    "sum_up": "Ամփոփում",
    "take_1": "Եթե $a_k>0$ և $a_k\\to 0$, գումարը կարող է լինել վերջավոր կամ անվերջ",
    "take_2": "Հարմոնիկ շարք՝ անվերջ, բայց դանդաղ",
    "take_3": "Քառակուսիների հակադարձները՝ զուգամետ շարք",
    "source": "Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1, գլուխ 9",
    # closing
    "home": "Մի հարց տանը մտածելու համար",
    "without": "Առանց 9 թվանշանի",
    "home_q": ("Մասնակի գումարները", "սահմանափա՞կ են, թե՞", "կանցնեն ցանկացած թվից"),
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
}

BEATS = ["hook", "lean_ask", "rule", "two_ask", "two_answer", "tower", "series", "slip_ask", "slip_answer", "blocks", "infinite", "count_ask", "count_answer",
         "cover", "fit", "squares_ask", "squares_answer", "test", "task_ask", "task_answer", "takeaway", "closing"]
CHAPTERS = ["hook", "rule", "slip_ask", "count_ask", "cover", "task_ask", "takeaway"]            # they start from an empty screen

EX, TY, B = -1.80, -1.60, 2.7                              # the edge of the table, its height, the length of a brick
HB = FLAT * B
COL, WIDE = 2.40, 4.35                                     # the right column
UNIT = 3.0                                                 # the height of the term 1 in slip_answer and blocks
GROUND = -2.62                                             # their ground line


def col(mob, y, dx=0.0):
    """Into the right column, its left edge on the edge of the column."""
    fit(mob, WIDE - dx)
    return left_at(mob, COL + dx, y)


def group_x(g):
    """The middle of group g (0: the term 1/2) in slip_answer and blocks."""
    return -4.75 + 1.72 * g


class MaHarmonicNarrated(HarmonicBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_harmonic"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        start = max(BEATS.index(c) for c in CHAPTERS if BEATS.index(c) <= i)
        self.card1 = None
        if start < i:
            self.next_section("before", skip_animations=True)
        for k in range(start, j + 1):
            if k == i and start < i:
                self.next_section("shown", skip_animations=False)
            getattr(self, f"b_{BEATS[k]}")()

    # ================================================================ one brick, many bricks

    def b_hook(self):
        d = 2.75                                                              # here the table stands further right, in the middle
        ex = EX + d
        title = self.new(label(W["title"], 36).move_to([0, 3.35, 0]))
        self.tw = tw = tower(EX, TY, B)
        k = tw.k
        for knob, v in ((k.push, -0.62), (k.num, 0.0), (k.c2, 1.0), (k.dx, d)):
            knob.set_value(v)
        name = Shown(label(W["centre"], 26, ORANGE), place=lambda: (ex + B * (k.push.get_value() / 2 - 0.5), TY + HB + 0.55))
        for m in (title, tw):                                                 # something is there from the first frame
            m.op.set_value(1.0)
            m.follow()
            self.add(m)
        self.beat("hook")
        self.go(on(name), t=0.5)
        self.run_to("այդ պահին", {k.push: 1.0}, rate=ease_in_out_sine)
        half = self.new(measure(ex, ex + B / 2, TY - 0.47), tex(r"\tfrac12", 42).move_to([ex + B / 4, TY - 0.98, 0]))
        self.go(on(half), self.ripple([ex, TY + HB / 2], ORANGE), t=0.8)
        self.until_phrase("Եվս մի քիչ")
        self.go({k.push: 1.12}, off(half, name), t=0.4)
        self.run_to("Իսկ եթե աղյուսները", {k.tip: 1.0}, rate=lambda u: u * u * (1.6 - 0.6 * u), least=1.0)
        # a new picture: a straight tower
        self.st = st = straight(EX, TY, B, 5)
        st.k.dx.set_value(d)
        self.go(off(tw), on(st), t=0.3)
        self.run_to("ամեն հարկում մեկը", {st.k.c: 5.0}, rate=lambda u: u, least=2.0)
        self.until_phrase("Որքա՞ն դուրս")
        self.out_arrow()
        self.go(on(self.out), t=0.6)
        self.finish_beat()

    def out_arrow(self):
        """From the edge to the right, over the straight tower: how far? It moves with the tower."""
        y, dx = TY + 5 * HB + 0.60, self.st.k.dx
        x0 = EX + 1.36
        self.out = Shown(pointer([EX + 0.04, y], [EX + 2.35, y]), tex("?", 48).move_to([EX + 2.68, y, 0]), place=lambda: (x0 + dx.get_value(), y))

    def b_lean_ask(self):
        y = TY + 5 * HB + 0.60
        self.beat("lean_ask")
        self.go({m.op: 0.0 for m in self.shown() if m not in (self.st, self.out)}, {self.st.k.dx: 0.0}, t=1.1, rate=ease_in_out_sine)
        name = self.new(left_at(words(W["overhang"] + " $L$", 30), EX + 0.35, y + 0.42))
        self.go(on(name), t=0.5)
        self.until_phrase("սեղանի եզրից")
        foot = VMobject(stroke_color=INK, stroke_width=3)
        foot.points = strokes([[EX, y - 0.17]], [[EX, y + 0.17]])
        ends = self.new(foot)
        self.go(on(ends), self.ripple([EX, y]), t=0.7)
        self.until_phrase("Աղյուսի երկարությունը")
        one = self.new(measure(EX - B, EX, y - 0.28), tex("1", 40).move_to([EX - B / 2, y + 0.06, 0]))
        self.go(on(one), t=0.6)
        self.until_phrase("Որքա՞ն կարող է")
        q = self.new(col(lines(W["lean_q"], 31), 3.05))
        self.go(on(q), t=0.6)
        self.opts = [self.new(col(words(s, 29), yy)) for s, yy in zip(W["lean"], (1.55, 0.70, -0.15))]
        for phrase, o in zip(("Առաջին տարբերակ", "Երկրորդ՝ կարող է", "Երրորդ՝ որքան ասես"), self.opts):
            wait = self.due(phrase) - self.renderer.time
            if wait > 0.05:
                self.wait(wait)
            self.go(on(o), t=0.45)
        self.until_phrase("Դադար տվեք")
        self.think(W["choose"], 6.0)

    # ================================================================ the rule and the tower from below

    def small_card(self):
        """The three options of stop 1, small, in the upper right corner; the last item is the thin frame round them."""
        self.card_y = (3.38, 2.99, 2.60)
        rows = [left_at(words(s, 22), COL + 0.40, y) for s, y in zip(W["lean"], self.card_y)]
        self.card1 = [self.new(r) for r in rows] + [self.new(frame(COL - 0.18, COL + WIDE + 0.03, 2.30, 3.68, MUTED, 2.0))]
        return self.card1

    def b_rule(self):
        self.beat("rule")
        self.clear_all(t=0.5)
        card = self.small_card()
        self.go(on(*card), t=0.6)
        self.until_phrase("ամեն հարկում")
        sp = support(EX, TY, B)
        self.sp = sp
        self.go(on(sp), t=0.5)
        self.until_phrase("վերևի բոլոր աղյուսների")
        self.go({sp.k.pair: 1.0, sp.k.keep: blink(0.0)}, t=0.6)
        self.until_phrase("ընդհանուր ծանրության կենտրոնը")
        over = self.new(col(lines(W["over"], 26), 1.35))
        self.go({sp.k.c: 1.0}, on(over), t=0.7)
        self.until_phrase("հենարանի վերևում")
        arm = Shown(label(W["support"], 26), pointer([0.25, 0.0], [-0.22, 0.0], INK, 3, 0.15).shift([-0.95, 0, 0]),
                    place=lambda: (EX + 1.42, TY + HB))
        arm[0].next_to(arm[1], RIGHT, buff=0.12)
        arm.here = np.array([*arm.get_center()[:2], 0.0])
        self.go({sp.k.touch: 1.0}, on(arm), t=0.6)
        self.until_phrase("Դնենք այն")
        self.run_to("իրական աշտարակը", {sp.k.s: 0.35}, off(arm), rate=ease_in_out_sine, least=1.2)
        lim = self.new(col(words(W["limit"], 24, MUTED), 0.45))
        self.go(on(lim), self.ripple([EX, TY + 2 * HB], ORANGE), t=0.7)
        self.until_phrase("մի քիչ պակաս հրել")
        self.go({sp.k.s: blink(0.28)}, t=1.5)                                 # a real tower would stand a little further in
        # from below: the three go up as they are, a new brick comes under them
        self.until_phrase("Կառուցենք ներքևից")
        self.go({sp.k.rise: 1.0}, off(over, lim), t=1.2, rate=ease_in_out_sine)
        self.until_phrase("նոր աղյուսը դնում")
        self.go({sp.k.under: 1.0}, t=1.7)
        self.until_phrase("վերևում ոչինչ")
        self.go({sp.k.keep: blink()}, self.ripple([EX, TY + 3 * HB], ORANGE), t=1.5)
        self.finish_beat()

    def b_two_ask(self):
        self.tw = tw = tower(EX, TY, B)
        k = tw.k
        k.steps.set_value(1.0)
        self.beat("two_ask")
        self.go(off(self.sp), {tw.op: win(1.0, 0.3, 1.0)}, t=0.7)
        self.until_phrase("դուրս է եկել")
        self.go({k.push: 1.0}, t=1.1, rate=ease_in_out_sine)
        half = self.new(measure(EX, EX + B / 2, TY - 0.47), tex(r"\tfrac12", 40).move_to([EX + B / 4, TY - 0.98, 0]))
        self.go(on(half), t=0.5)
        self.until_phrase("Տակը դնենք")
        for knob, v in ((k.n, 2.0), (k.come, 0.0), (k.join, 0.0), (k.push, 0.0), (k.c1, 0.0), (k.c2, 0.0)):
            knob.set_value(v)
        self.go(off(half), {k.come: 1.0}, t=2.4)
        self.until_phrase("Վերևի աղյուսի կենտրոնը")
        note = self.new(col(words(W["mass"], 24, MUTED), -0.95))
        self.go({k.c1: 1.0}, on(note), self.ripple([EX, TY + 1.5 * HB], ORANGE), t=0.7)
        self.until_phrase("ներքևի աղյուսինը")
        drop = dashed_line([EX - B / 2, TY + HB / 2 - 0.25], [EX - B / 2, TY - 0.60])
        self.dist = self.new(drop, measure(EX - B / 2, EX, TY - 0.47), tex(r"\tfrac12", 40).move_to([EX - B / 4, TY - 0.98, 0]))
        self.go({k.c2: 1.0}, on(self.dist), t=0.8)
        self.until_phrase("Որքանո՞վ կարող ենք")
        self.q = self.new(col(lines(W["push_q"], 28), 1.55))
        y = TY + HB
        self.push_arrow = self.new(pointer([EX + B / 2 + 0.25, y], [EX + B / 2 + 1.25, y]))
        self.push_q = self.new(tex("?", 46).move_to([EX + B / 2 + 0.75, y + 0.42, 0]))
        self.go(on(self.q, self.push_arrow, self.push_q), t=0.6)
        self.note = note
        self.until_phrase("Դադար տվեք")
        self.think(W["compute"], 8.0)

    def b_two_answer(self):
        tw, k = self.tw, self.tw.k
        self.beat("two_answer")
        quarter = self.new(tex(r"\tfrac14", 44, BLUE).move_to([EX + B / 2 + 0.75, TY + HB + 0.48, 0]))
        self.go({self.push_q.op: win(0.0, 0.0, 0.4), quarter.op: win(1.0, 0.4, 1.0)}, t=0.6)
        self.until_phrase("Աղյուսները հավասար են")
        self.go({k.eq: blink()}, t=1.4)                                       # equal bricks: both light up
        self.until_phrase("ընդհանուր կենտրոնը երկու")
        self.go(self.ripple([EX - B / 4, TY + HB], ORANGE, 0.95), t=0.9)
        self.until_phrase("երկու կենտրոնի")
        self.go({k.grow: blink()}, t=0.9)
        self.until_phrase("ճիշտ մեջտեղում")
        self.means = [self.new(col(tex(r"\frac{1\cdot 0-\frac12}{2}=-\frac14", 40), 1.50))]
        at = self.places()
        self.go({k.join: 1.0}, off(self.q, self.dist), on(at), {self.means[0].op: win(1.0, 0.45, 1.0)}, t=1.2)
        self.until_phrase("Հրում ենք")
        self.go({k.push: 1.0}, off(at, self.push_arrow, quarter), t=1.4, rate=ease_in_out_sine)
        self.go(self.ripple([EX, TY + HB], ORANGE), t=0.6)
        self.until_phrase("Ելուստն արդեն")
        self.span = self.new(measure(EX, EX + 0.75 * B, TY - 0.47), tex("L_2", 38).move_to([EX + 0.375 * B, TY - 0.95, 0]))
        self.l2 = self.new(col(tex(r"L_2=\tfrac12+\tfrac14=\tfrac34", 40), 0.42), left_at(words(W["l_n"], 23, MUTED), COL, -0.16))
        self.go(on(self.span, self.l2), off(self.note), t=0.6)
        self.until_phrase("Ով ասաց")
        bad = falling_pair(4.05, -2.75, 1.25)
        why = self.new(col(words(W["forgot"], 22, MUTED), -0.75))
        self.go(on(bad, why), t=0.5)
        self.go({bad.k.u: 1.0}, t=1.1, rate=lambda u: u * u)
        self.finish_beat()
        self.bad = (bad, why)

    def places(self):
        """0 (the edge) and -1/2 (the centre of the new brick) under the table: the numbers of the formulas."""
        m = dashed_line([EX - B / 2, TY + HB / 2 - 0.25], [EX - B / 2, TY - 0.62])
        e = dashed_line([EX, TY], [EX, TY - 0.62])
        return self.new(m, e, tex("0", 38).move_to([EX, TY - 0.92, 0]), tex(r"-\tfrac12", 38).move_to([EX - B / 2 - 0.10, TY - 0.98, 0]))

    def round(self, n):
        """The picture is the same, the knobs are those of the next brick."""
        k = self.tw.k
        for knob, v in ((k.n, float(n)), (k.come, 0.0), (k.join, 0.0), (k.push, 0.0), (k.c1, 1.0), (k.c2, 0.0)):
            knob.set_value(v)

    def b_tower(self):
        tw, k = self.tw, self.tw.k
        self.beat("tower")
        self.round(3)
        self.go({k.come: 1.0}, off(self.span, self.l2, *self.bad), {self.means[0].op: 0.45}, t=2.1)
        self.until_phrase("ընդհանուր կենտրոնը եզրի")
        self.go(self.ripple([EX, TY + 2 * HB], ORANGE), t=0.7)
        self.until_phrase("նորինը՝")
        at = self.places()
        self.go({k.c2: 1.0}, on(at), self.ripple([EX - B / 2, TY + HB / 2], ORANGE), t=0.7)
        self.until_phrase("Բաժանում ենք երեքի")
        self.means.append(self.new(col(tex(r"\frac{2\cdot 0-\frac12}{3}=-\frac16", 40), 0.42)))
        self.go(on(self.means[1]), t=0.6)
        self.run_to("այդքան էլ հրում", {k.join: 1.0}, rate=ease_in_out_sine, least=1.0)
        self.go({k.push: 1.0}, off(at), t=1.3, rate=ease_in_out_sine)
        self.until_phrase("Չորրորդի դեպքում")
        self.round(4)
        self.means.append(self.new(col(tex(r"\frac{3\cdot 0-\frac12}{4}=-\frac18", 40), -0.66)))
        self.go({k.come: 1.0, k.c2: win(1.0, 0.7, 1.0), at.op: win(1.0, 0.7, 1.0), self.means[1].op: 0.45}, t=1.6)
        self.until_phrase("մեկ ութերորդ", lead=0.6)
        self.go({k.join: 1.0}, on(self.means[2]), t=0.7)
        self.go({k.push: 1.0}, off(at), t=0.8, rate=ease_in_out_sine)
        self.until_phrase("Բոլոր տեղաշարժերը")
        self.go({k.drop: 1.0, k.c2: 0.0}, t=1.1, rate=ease_in_out_sine)
        ends = np.cumsum([0, 1 / 8, 1 / 6, 1 / 4, 1 / 2])
        self.names = self.new(*[tex(rf"\tfrac{{1}}{{{d}}}", 38, BLUE).move_to([EX + B * (a + b) / 2, TY - 0.95, 0]) for d, a, b in zip((8, 6, 4, 2), ends, ends[1:])])
        self.go(on(self.names), {k.flash: blink()}, t=0.6)
        self.l4 = self.new(col(tex(r"L_4=\tfrac18+\tfrac16+\tfrac14+\tfrac12", 40), -1.80))
        self.l4b = self.new(left_at(tex(r"=\tfrac{25}{24}>1", 44), COL + 0.50, -2.60))
        self.until_phrase("քսանհինգ քսանչորսերորդ")
        self.go(on(self.l4, self.l4b), t=0.6)
        self.until_phrase("մեկից մեծ")
        self.go(*self.swell(self.l4b, s=1.2, left=True), {k.flash: blink()}, t=1.0)
        self.until_phrase("ամբողջությամբ սեղանից")
        x = EX + B / 24
        self.wall = self.new(dashed_line([x, TY + 4 * HB + 0.25], [x, TY - 0.30], INK, 3.2, 0.09, 0.07))
        self.go({k.lit: 1.0, k.edge: 0.0}, on(self.wall), t=0.6)
        self.until_phrase("Առաջին տարբերակն")
        self.no_a = self.new(cross_at(COL + 0.10, self.card_y[0], 0.13, 5))
        self.go(on(self.no_a), {k.lit: 0.35}, t=0.5)
        self.finish_beat(hold=1.5)

    def b_series(self):
        k = self.tw.k
        ends = np.cumsum([0, 1 / 8, 1 / 6, 1 / 4, 1 / 2])
        span = {d: (EX + B * a, EX + B * b, TY - 0.47) for d, a, b in zip((4, 3, 2, 1), ends, ends[1:])}        # the bar of 1/(2d)
        xs = [-6.05 + 0.80 * i for i in range(9)]
        g, unit, w = -2.35, 3.70, 0.56
        sb = standing_bars([span[d] for d in (1, 2, 3, 4)], [(xs[d - 1], w, g, unit / (2 * d)) for d in (1, 2, 3, 4)])
        self.beat("series")
        sb.op.set_value(1.0)
        sb.follow()
        self.add(sb)
        k.steps.set_value(0.0)
        ground = VMobject(stroke_color=MUTED, stroke_width=2.6)
        ground.points = strokes([[xs[0] - 0.50, g]], [[xs[-1] + 0.55, g]])
        base = self.below(ground)
        gen = self.new(col(tex(r"\frac{(k-1)\cdot 0-\frac12}{k}=-\frac{1}{2k}", 38), 1.52))
        first = self.new(*[tex(rf"\tfrac{{1}}{{{2 * d}}}", 36, BLUE).move_to([xs[d - 1], g - 0.42, 0]) for d in (1, 2, 3, 4)])
        self.go({self.tw.op: win(0.0, 0.0, 0.4), sb.k.u: 1.0, base.op: win(1.0, 0.5, 1.0), first.op: win(1.0, 0.75, 1.0)},
                off(self.names, self.wall, self.l4, self.l4b, *self.means), {gen.op: win(1.0, 0.5, 1.0)}, t=1.9)
        self.until_phrase("դուրս բերենք մեկ", lead=0.0)
        names = self.new(*[(tex("1", 38, BLUE) if d == 1 else tex(rf"\tfrac{{1}}{{{d}}}", 36, BLUE)).move_to([xs[d - 1], g - 0.42, 0]) for d in (1, 2, 3, 4)])
        l_n = self.new(col(parts((r"L_n=", INK), (r"\tfrac12", INK), (r"\cdot H_n", INK), size=42), -0.72))
        front = self.new(col(tex(r"\tfrac12+\tfrac14+\tfrac16+\dots", 40), 0.45),
                         col(parts((r"=\tfrac12\cdot", INK), (r"\left(1+\tfrac12+\tfrac13+\dots\right)", BLUE), size=40), -0.30, dx=0.25))
        self.go({sb.k.d: 1.0, first.op: win(0.0, 0.0, 0.4), names.op: win(1.0, 0.5, 1.0), front.op: win(1.0, 0.2, 0.7)}, t=1.2)
        self.until_phrase("հարմոնիկ շարքը")
        head = self.new(left_at(label(W["harmonic"], 32), xs[0] - 0.28, 2.55))
        self.go(on(head), t=0.5)
        light = runlight([(xs[i] - w / 2, xs[i] + w / 2, g, g + unit / (i + 1)) for i in range(9)], width=0.95)
        light.k.w.set_value(-1.0)
        self.until_phrase("մեկ, գումարած")
        self.go({light.op: win(1.0, 0.0, 0.1), light.k.w: 0.0}, t=0.5)
        self.until_phrase("մեկ երկրորդ, գումարած")
        self.go({light.k.w: 1.0}, t=0.5)
        self.until_phrase("գումարած մեկ երրորդ")
        more = rising([(xs[i] - w / 2, xs[i] + w / 2, g, g + unit / (i + 1)) for i in range(4, 9)])
        more.k.u.set_value(0.0)
        dots = self.new(tex(r"\dots", 40, BLUE).move_to([xs[-1] + 0.62, g + 0.18, 0]))
        self.go(on(more), {more.k.u: 5.0, dots.op: win(1.0, 0.8, 1.0), light.k.w: 10.0}, t=1.8, rate=lambda u: u)
        light.k.w.set_value(-9.0)
        self.until_phrase("Առաջին էն անդամի")
        n = 6
        br = self.new(bracket(xs[0] - w / 2, xs[n - 1] + w / 2, g - 0.92), tex("H_n", 36).move_to([(xs[0] + xs[n - 1]) / 2, g - 1.24, 0]), tex(r"\tfrac1n", 36, BLUE).move_to([xs[n - 1], g - 0.42, 0]))
        h_n = self.new(left_at(words(W["partial"], 22, MUTED), COL, 0.72), col(tex(r"H_n=1+\tfrac12+\tfrac13+\dots+\tfrac1n", 38), 0.20))
        self.go({front.op: win(0.0, 0.0, 0.4), br.op: 1.0, h_n.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.run_to("մասնակի գումարն է", {light.k.upto: float(n)}, rate=lambda u: u, least=0.9)         # the first n columns, one after the other
        self.go(*self.swell(h_n, s=1.07, left=True), t=1.0)
        self.until_phrase("ելուստը դրա կեսն է")
        half = rising([(xs[i] - w / 2, xs[i] + w / 2, g, g + unit / (i + 1) / 2) for i in range(n)], INK, 0.42, 2.0)
        self.go({l_n.op: win(1.0, 0.0, 0.6), light.op: win(0.0, 0.0, 0.6), half.op: win(1.0, 0.2, 0.8)}, t=0.9)      # half of every column
        self.until_phrase("սահմանափա՞կ են")
        self.go(off(half), t=0.3)
        q1 = self.new(col(label(W["bounded_q"], 28), -1.70))
        self.go(on(q1), t=0.5)
        self.until_phrase("կանցնեն ցանկացած թվից")
        q2 = self.new(col(label(W["beyond_q"], 28), -2.25))
        self.go(on(q2), t=0.5)
        self.finish_beat()

    # ================================================================ terms that tend to 0

    def b_slip_ask(self):
        self.beat("slip_ask")
        self.clear_all(t=0.5)
        fr = W["friend"]
        a, so = left_at(label(fr[0], 28), -6.05, 2.85), left_at(label(fr[1], 28), -6.05, 2.25)
        c = left_at(label(fr[2], 28), so.get_right()[0] + 0.30, 2.25)
        self.so_box = around(so, 0.10, color=INK, width=3)
        bubble = VMobject(stroke_color=MUTED, stroke_width=2.6)
        bubble.points = frame(-6.45, 1.05, 1.75, 3.35).points
        self.friend = self.new(bubble, a, so, c)
        box = self.new(self.so_box)
        self.go(on(self.friend), t=0.6)
        self.until_phrase("ուրեմն աշտարակը")
        self.go(on(box), t=0.5)
        self.until_phrase("ի՞նչ է հետևում")
        cond = self.new(left_at(tex(r"a_k>0,\quad a_k\to 0", 46), -6.05, 0.35), left_at(words(W["terms"], 24, MUTED), -6.05, -0.30))
        self.go(on(cond), t=0.6)
        # the terms 1/k as a small example of such terms
        tiny = rising([(-6.0 + 0.44 * i, -5.66 + 0.44 * i, -3.05, -3.05 + 1.9 / (i + 1)) for i in range(15)])
        tiny.k.u.set_value(0.0)
        ground = VMobject(stroke_color=MUTED, stroke_width=2.6)
        ground.points = strokes([[-6.15, -3.05]], [[0.85, -3.05]])
        self.until_phrase("շարքի դրական անդամները")
        q = self.new(pointer([-2.35, 0.35], [-1.25, 0.35], INK, 5), tex("?", 60).move_to([-0.70, 0.37, 0]))
        self.go(on(tiny, self.below(ground), q), {tiny.k.u: 15.0}, t=1.3)
        self.opts = []
        for phrase, s, y in zip(("Առաջին տարբերակ", "Երկրորդ՝ կանցնեն", "Երրորդ՝ միայն"), W["slip"], (2.85, 1.55, 0.25)):
            text = col(lines(s, 27), y)
            if len(self.opts) == 2:                                           # the right one: later it goes down and stays
                cx, cy = text.get_center()[:2]
                self.c_y = ValueTracker(cy)
                o = Shown(text, place=lambda: (cx, self.c_y.get_value()))
            else:
                o = self.new(text)
            self.opts.append(o)
            wait = self.due(phrase) - self.renderer.time
            if wait > 0.05:
                self.wait(wait)
            self.go(on(o), t=0.45)
        self.asked = (cond, q, tiny)
        self.until_phrase("Դադար տվեք")
        self.think(W["think"], 7.0)

    def half_tiles(self, g, x0, x1):
        """The group g of the second series: 2^g tiles of the height 1/2^(g+1), one on the other, together 1/2."""
        n = 2**g
        h = UNIT / 2 / n
        return [(x0, x1, GROUND + h * i, GROUND + h * (i + 1)) for i in range(n)]

    def b_slip_answer(self):
        self.beat("slip_answer")
        box = around(self.opts[2], 0.14, color=INK, width=4)
        cx, cy = box.get_center()[:2]
        ok = Shown(box, place=lambda: (cx, self.c_y.get_value()))
        stroke = VMobject(stroke_color=RED, stroke_width=6)
        b = self.so_box
        stroke.points = strokes([[b.get_left()[0] - 0.05, b.get_bottom()[1] - 0.02]], [[b.get_right()[0] + 0.05, b.get_top()[1] + 0.02]])
        no = self.new(stroke)
        self.allow_overlap(stroke)
        self.go(on(ok, no), t=0.6)
        self.until_phrase("երկուսում էլ")
        # the answer goes down and stays: the two series are its proof
        self.go({m.op: win(0.0, 0.0, 0.7) for m in self.shown() if m not in (self.opts[2], ok)}, {self.c_y: -2.30}, t=0.8, rate=ease_in_out_sine)
        # the upper series: half of what is left
        line = lambda t: -6.1 + 6.6 * t                                       # noqa: E731
        y = 2.05
        ax = VMobject(stroke_color=MUTED, stroke_width=2.8)
        ax.points = np.vstack([strokes([[line(0), y], [line(0), y - 0.12], [line(1), y - 0.12]], [[line(1) + 0.55, y], [line(0), y + 0.12], [line(1), y + 0.12]])])
        axis = self.new(ax, tex("0", 32, MUTED).move_to([line(0), y - 0.42, 0]), tex("1", 32).move_to([line(1), y - 0.42, 0]))
        row1 = [self.new(m) for m in col(parts(*[(s, INK) for s in (r"\tfrac12,\ ", r"\tfrac14,\ ", r"\tfrac18,\ ", r"\tfrac1{16},\ ", r"\dots", r"\to 0")], size=38), 3.05)]
        row2 = [self.new(m) for m in col(parts(*[(s, INK) for s in (r"\tfrac12,\ ", r"\tfrac14,", r"\tfrac14,\ ", *[r"\tfrac18,"] * 3, r"\tfrac18,\ ", r"\dots", r"\to 0")], size=38), 0.30)]
        zero = [*row1, *row2]
        gl = VMobject(stroke_color=MUTED, stroke_width=2.8)
        gl.points = strokes([[-5.45, GROUND]], [[1.55, GROUND]])
        self.ground = self.new(gl)
        self.go(on(axis, self.ground), {m.op: win(1.0, 0.1, 0.6) for m in row1}, {m.op: win(1.0, 0.4, 1.0) for m in row2}, t=0.9)
        self.go(*self.cascade(*row1[:5], s=1.3), *self.cascade(*row2[:8], s=1.3), t=1.0)          # smaller and smaller ...
        self.go(*self.swell(row1[5], row2[8], s=1.35), t=0.6)                 # ... to 0
        ends = 1 - 0.5 ** np.arange(0, 5)
        arcs = [self.arc_points(line(a), line(b), y) for a, b in zip(ends[:3], ends[1:4])]
        dot = walker(arcs)
        self.until_phrase("Առաջինում ամեն")
        self.go(on(dot), self.ripple([line(0), y]), t=0.7)
        self.until_phrase("նախորդի կեսն է")
        self.go(*self.cascade(*row1[:4], s=1.35), t=1.1)
        ups = [self.below(self.arc_step(line(a), line(b), y), tex(rf"\tfrac1{{{2 ** (i + 1)}}}", 34, INK).move_to([(line(a) + line(b)) / 2, y + 0.42 + 0.42 * (line(b) - line(a)) / 3.3 * 1.6, 0]))
               for i, (a, b) in enumerate(zip(ends[:3], ends[1:4]))]
        for phrase, u in zip(("մեկ երկրորդ, մեկ քառորդ", "մեկ քառորդ, մեկ ութերորդ", "մեկ ութերորդ։"), ups):
            wait = self.due(phrase) - self.renderer.time
            if wait > 0.05:
                self.wait(wait)
            self.go({u.op: win(1.0, 0.0, 0.6), dot.k.p: dot.k.p.get_value() + 1}, t=0.7)
        self.until_phrase("Գումարները միշտ")
        near = self.new(tex(r"\cdots", 34).move_to([line(0.955), y + 0.30, 0]))
        below1 = self.new(col(tex(r"\tfrac12+\tfrac14+\dots+\tfrac1{2^n}", 38), 2.35), left_at(tex(r"=1-\tfrac1{2^n}<1", 38), COL + 0.25, 1.62))
        self.go(on(near, below1), self.ripple([line(1), y]), t=0.7)
        # the second series: groups of 1/2
        self.until_phrase("Երկրորդում՝ մեկ")
        self.grey = [rising(self.half_tiles(g, group_x(g) - 0.36, group_x(g) + 0.36), MUTED, 0.30, 2.0) for g in range(4)]
        for r in self.grey:
            r.k.u.set_value(0.0)
        name_parts = [self.new(tex(s, 32).move_to([group_x(g), GROUND - 0.44, 0])) for g, s in enumerate((r"\tfrac12", r"2\cdot\tfrac14", r"4\cdot\tfrac18", r"8\cdot\tfrac1{16}"))]
        for g, phrase in enumerate(("Երկրորդում՝ մեկ", "երկու հատ մեկ քառորդ", "չորս հատ մեկ ութերորդ", "և այդպես շարունակ")):
            wait = self.due(phrase) - self.renderer.time
            if wait > 0.05:
                self.wait(wait)
            self.go(on(self.grey[g], name_parts[g]), {self.grey[g].k.u: float(2**g)}, t=(0.5, 0.9, 1.1, 1.0)[g])
        self.until_phrase("Ամեն խումբ")
        top = GROUND + UNIT / 2
        self.level = self.new(dashed_line([-5.45, top], [1.55, top], INK, 3), left_at(tex(r"\tfrac12", 34), 1.66, top))
        self.go(on(self.level), t=0.5)
        stacks = runlight([(group_x(g) - 0.36, group_x(g) + 0.36, GROUND, top) for g in range(4)], width=1.1)
        stacks.k.w.set_value(-1.2)
        self.until_phrase("ճիշտ մեկ երկրորդ")
        self.go({stacks.op: win(1.0, 0.0, 0.05), stacks.k.w: 4.2}, t=1.7, rate=lambda u: u)      # each of them reaches the line
        self.go(off(stacks), t=0.0)
        self.until_phrase("խմբերն անվերջ")
        dots = self.new(tex(r"\cdots", 44).move_to([group_x(3) + 0.92, GROUND + 0.62, 0]))
        self.go(on(dots), t=0.5)
        self.until_phrase("գումարները կանցնեն")
        inf = self.new(col(tex(r"m\cdot\tfrac12\to+\infty", 42), -0.45), left_at(words(W["groups"], 24, MUTED), COL + 2.75, -0.42))
        self.go(on(inf), t=0.6)
        self.finish_beat()
        self.tail = dots
        self.name_parts = name_parts
        self.upper = [axis, dot, *ups, near, below1, *zero, inf, self.opts[2], ok]

    def arc_points(self, a, b, y):
        """A step from a to b as an arc over the line."""
        t = np.linspace(np.pi, 0, 30)
        r = (b - a) / 2
        p = np.stack([(a + b) / 2 + r * np.cos(t), y + 0.42 * r * np.sin(t)], 1)
        return p

    def arc_step(self, a, b, y):
        m = VMobject(stroke_color=MUTED, stroke_width=5)
        m.points = corners(self.arc_points(a, b, y))
        return m

    # ================================================================ groups of one half

    def b_blocks(self):
        self.beat("blocks")
        y0, w = 0.62, 0.31
        xs = [-5.30 + 0.43 * i for i in range(16)]
        row = [(x - w / 2, x + w / 2, y0, y0 + UNIT / (i + 1)) for i, x in enumerate(xs)]
        grow = rising(row)
        grow.k.u.set_value(0.0)
        self.go(off(*self.upper), {grow.op: win(1.0, 0.3, 0.4), grow.k.u: win(16.0, 0.3, 1.0)}, t=1.1)
        # where the terms stand in the end: beside their group, one on the other, the smallest below
        tiles, inside = [moving_tiles(row[:1], [(-6.45, -5.75, GROUND, GROUND + UNIT)])], {}
        for g in range(4):
            x0, x1 = group_x(g) + 0.42, group_x(g) + 1.10
            ks = list(range(2**g + 1, 2 ** (g + 1) + 1))
            y, places = GROUND, {}
            for k in reversed(ks):
                places[k] = (x0, x1, y, y + UNIT / k)
                y += UNIT / k
            order = list(reversed(ks))
            tiles.append(moving_tiles([row[k - 1] for k in order], [places[k] for k in order], span=1.0 if g == 1 else 1.6))
            inside[g] = self.new(*[tex(rf"1/{k}" if g == 2 else rf"\tfrac1{{{k}}}", {0: 36, 1: 34, 2: 26}[g]).move_to([(x0 + x1) / 2, places[k][2] + UNIT / k / 2, 0]) for k in ks]) if g < 3 else None
        for t in tiles:                                                       # the same picture as the row, now in five movable parts
            t.op.set_value(1.0)
            t.follow()
            self.add(t)
        self.remove(grow)
        small = self.new(*[tex(rf"\tfrac1{{{i + 1}}}", 30, MUTED).move_to([xs[i], y0 - 0.36, 0]) for i in range(1, 8)])
        one = self.new(tex("1", 34, BLUE).move_to([-6.10, GROUND - 0.42, 0]))
        self.until_phrase("Մեկից հետո")
        gl = VMobject(stroke_color=MUTED, stroke_width=2.8)
        gl.points = strokes([[-6.65, GROUND]], [[-5.45, GROUND]])
        more_ground = self.new(gl)
        self.go({tiles[0].k.u: 1.6}, on(more_ground, small), {one.op: win(1.0, 0.6, 1.0)}, t=1.3)
        rows = [self.new(col(tex(s, 38), y)) for s, y in ((r"H_2=1+\tfrac12", 3.05), (r"H_4>1+2\cdot\tfrac12", 2.35), (r"H_8>1+3\cdot\tfrac12", 1.65), (r"H_{16}>1+4\cdot\tfrac12", 0.95))]
        self.until_phrase("Մեկ երկրորդը մենակ է")
        self.go({tiles[1].k.u: 1.6}, {rows[0].op: win(1.0, 0.6, 1.0), inside[0].op: win(1.0, 0.7, 1.0)}, t=1.2)
        self.until_phrase("Մեկ երրորդը մեծ է")
        why = self.new(col(tex(r"\tfrac13>\tfrac14", 40), -0.35))
        self.go(on(why), t=0.5)
        self.go({tiles[2].k.u: 1.0}, t=1.0)
        pair = runlight([row[2], (group_x(1) + 0.42, group_x(1) + 1.10, GROUND, GROUND + UNIT / 4)], width=0.9)
        self.until_phrase("ուրեմն մեկ քառորդի")
        self.go({pair.op: win(1.0, 0.0, 0.05), pair.k.upto: blink(2.0)}, t=1.3)      # the two that go together
        self.go(off(pair), t=0.0)
        self.until_phrase("անցնում է մեկ երկրորդից")
        self.go({tiles[2].k.u: 2.0}, {rows[1].op: win(1.0, 0.6, 1.0), inside[1].op: win(1.0, 0.75, 1.0)}, t=1.4)
        self.until_phrase("Հաջորդ չորսից")
        self.go(off(why), t=0.3)
        self.run_to("միասին նորից", {tiles[3].k.u: 4.6}, rate=lambda u: u, least=2.0)
        self.go(on(rows[2], inside[2]), t=0.6)
        self.until_phrase("Հաջորդ ութը")
        self.go({tiles[4].k.u: 8.6}, off(small, self.tail), {rows[3].op: win(1.0, 0.7, 1.0)}, t=1.8, rate=lambda u: u)
        self.until_phrase("Խմբերն անվերջ")
        self.bound = self.new(b_ := col(tex(r"H_{2^m}\ge 1+m\cdot\tfrac12", 42), 0.05), around(b_, 0.16, color=INK, width=2.8), left_at(words(W["groups"], 24, MUTED), COL + 0.05, -0.62))
        more = self.new(tex(r"\cdots", 44, BLUE).move_to([group_x(3) + 1.62, GROUND + 0.35, 0]))
        self.go(on(self.bound, more), t=0.6)
        self.until_phrase("ոչ մեկը մեկ երկրորդից")
        any_ = self.new(col(words(W["any_group"], 24), -1.35), col(tex(r"\tfrac1{n+1}+\dots+\tfrac1{2n}\ge n\cdot\tfrac1{2n}=\tfrac12", 34), -1.98),
                        left_at(tex(r"n=1,2,4,8,\dots", 30, MUTED), COL, -2.58))
        self.go(on(any_), t=0.7)
        self.finish_beat()

    def b_infinite(self):
        self.beat("infinite")
        self.clear_all(t=0.5, keep=(self.bound,))
        base, x0, x1 = -3.35, -4.6, -3.7
        p, ends = pile(x0, x1, base, 1.12, 10)
        gl = VMobject(stroke_color=MUTED, stroke_width=2.8)
        gl.points = strokes([[-5.6, base]], [[0.6, base]])
        ground = self.new(gl)
        grow = self.new(col(tex(r"H_{n+1}>H_n", 38), -1.10))
        inf = self.new(i_ := col(tex(r"H_n\to+\infty", 46), -1.85))
        size = [Shown(tex(s, 30, c), place=lambda i=i, x=x: (x, base + p.k.unit.get_value() * (ends[i] + ends[i + 1]) / 2)) for i, s, x, c in
                ((0, "1", (x0 + x1) / 2, INK), (1, r"\ge 1/2", x1 + 0.62, INK), (2, r"\ge 1/2", x1 + 0.62, INK))]
        self.go(on(p, ground), {p.k.u: 3.0}, {m.op: win(1.0, 0.6, 1.0) for m in size}, t=0.9)
        self.until_phrase("անվերջ է.")
        self.go(on(grow, inf), t=0.5)
        self.until_phrase("ինչ թիվ էլ ասեք")
        levels = [base + 1.12 * 2.72, base + 0.80 * 5.0]
        self.level_y = ValueTracker(levels[0])
        lv = Shown(dashed_line([-5.6, 0], [0.55, 0], INK, 3.4), place=lambda: (-2.525, self.level_y.get_value()))
        name = Shown(words(W["level"], 28), place=lambda: (-1.25, self.level_y.get_value() + 0.34))
        self.go(on(lv, name), t=0.5)
        self.go({p.k.u: 5.0}, t=0.9, rate=lambda u: u)
        self.go({self.level_y: levels[1], p.k.unit: 0.80}, t=0.7, rate=ease_in_out_sine)
        self.go({p.k.u: 11.0}, t=1.5, rate=lambda u: u)
        self.until_phrase("ելուստը՝ նույնպես")
        two = self.new(col(tex(r"H_n>2A\ \Rightarrow\ L_n>A", 40), -2.65))
        self.go(on(two), t=0.6)
        self.until_phrase("Առաջին հարցում")
        card = self.small_card()
        no_a = self.new(cross_at(COL + 0.10, self.card_y[0], 0.13, 5))
        self.go(on(*card, no_a), t=0.5)
        self.until_phrase("երրորդ տարբերակը")
        no_b = self.new(cross_at(COL + 0.10, self.card_y[1], 0.13, 5))
        ok = self.new(check_at(COL + 0.12, self.card_y[2], 46))
        self.go(on(no_b, ok), {card[0].op: 0.5, card[1].op: 0.5}, t=0.6)
        self.finish_beat()

    # ================================================================ how many bricks

    def b_count_ask(self):
        self.beat("count_ask")
        self.clear_all(t=0.5)
        self.row_y = [2.05 - 0.66 * i for i in range(7)]
        xa, xb = -5.05, -2.85
        rule = VMobject(stroke_color=MUTED, stroke_width=2.6)
        rule.points = strokes([[-6.05, 2.47], [-3.95, 3.15]], [[-1.35, 2.47], [-3.95, self.row_y[-1] - 0.32]])
        head = self.new(rule, words(W["bricks"], 27).move_to([xa, 2.80, 0]), words(W["sum"], 27).move_to([xb + 0.28, 2.80, 0]))
        self.counts = [self.new(tex(str(2 ** (i + 1)), 40).move_to([xa, y, 0])) for i, y in enumerate(self.row_y)]
        self.rel = self.new(col(parts(("L_n=", INK), (r"\tfrac12", INK), (r"\cdot H_n", INK), size=44), 2.95))
        self.go(on(head, *self.counts, self.rel), t=0.8)
        self.until_phrase("Երկու աղյուսի դեպքում")
        self.sums = {2: self.new(tex(r"=\tfrac32", 40).move_to([xb, self.row_y[0], 0]))}
        self.go(on(self.sums[2]), t=0.5)
        self.until_phrase("Չորսի դեպքում")
        self.one_group = self.new(self.loop(0), left_at(lines(W["one_group"], 24), -1.12, (self.row_y[0] + self.row_y[1]) / 2))
        self.go(on(self.one_group), t=0.5)
        self.until_phrase("գումարն արդեն մեծ է")
        self.sums[4] = self.new(tex(">2", 40).move_to([xb, self.row_y[1], 0]))
        self.go(on(self.sums[4]), t=0.5)
        self.until_phrase("Շարունակեք կրկնապատկել")
        self.marks = self.new(*[tex("?", 38, MUTED).move_to([xb, y, 0]) for y in self.row_y[2:]])
        self.go(on(self.marks), t=0.6)
        self.until_phrase("Քանի՞ աղյուսի դեպքում")
        self.q = self.new(col(lines(W["count_q"], 28), 1.45))
        self.want = self.new(left_at(tex("L_n>2", 48), COL, 0.25))
        self.go(on(self.q, self.want), t=0.6)
        self.head = head
        self.until_phrase("Դադար տվեք")
        self.think(W["compute"], 8.0)

    def loop(self, i):
        """From row i of the table to the next one: a group is added."""
        m = VMobject(stroke_color=BLUE, stroke_width=4)
        t = np.linspace(np.pi / 2, -np.pi / 2, 24)
        m.points = corners(np.stack([-1.68 + 0.32 * np.cos(t), (self.row_y[i] + self.row_y[i + 1]) / 2 + 0.27 * np.sin(t)], 1))
        return m

    def b_count_answer(self):
        xb = -2.85
        self.beat("count_answer")
        box = self.new(frame(-6.05, -1.80, self.row_y[5] - 0.31, self.row_y[5] + 0.31, INK, 4))
        loops = []
        self.go(on(box), t=0.5)
        self.until_phrase("Գումարը պետք է")
        self.go(*self.swell(self.want, s=1.18, left=True), t=0.8)
        self.until_phrase("մեծ լինի չորսից")
        need = self.new(col(tex("H_n>4", 48), -0.65))
        lit = self.new(ring := around(self.rel[0][1], 0.10, color=INK, width=4))
        self.allow_overlap(ring)
        self.go(on(need, lit), t=0.5)
        # a light goes down the rows with the voice
        band = Drawn(lambda s, v: s["r"].put(rects(-6.05, -1.80, np.interp(v.r, np.arange(7), self.row_y) - 0.31, np.interp(v.r, np.arange(7), self.row_y) + 0.31),
                                              fill=(BLUE, 0.36 * v.a)), shapes=("r",), r=1.0)
        self.go(off(self.marks), {band.op: win(1.0, 0.3, 1.0)}, t=0.5)
        for i, (phrase, s) in enumerate((("Ութ աղյուսի", r">\tfrac52"), ("տասնվեցի", ">3"), ("երեսուներկուսի", r">\tfrac72"), ("վաթսունչորսի՝ չորսից", ">4"))):
            wait = self.due(phrase) - self.renderer.time
            if wait > 0.05:
                self.wait(wait)
            self.sums[8 * 2**i] = self.new(tex(s, 40).move_to([xb, self.row_y[2 + i], 0]))
            loops.append(self.new(self.loop(1 + i)))
            self.go({band.k.r: win(2.0 + i, 0.0, 0.7), loops[-1].op: win(1.0, 0.0, 0.5), self.sums[8 * 2**i].op: win(1.0, 0.45, 1.0)}, off(lit) if i == 0 else {}, t=0.8)
            if i == 0:
                self.until_phrase("երկուսուկեսից")
                self.go(*self.swell(self.sums[8], s=1.3), t=0.8)
        self.go(off(self.counts[6]), t=0.3)
        self.until_phrase("Իսկ իրականում")
        big = zoom_tower(31, (EX, TY, B), (-3.35, -3.52, 0.86))
        two = [self.new(col(label(W["guarantee"], 26), 1.35), left_at(tex("64", 46), COL, 0.72)),
               self.new(col(label(W["really"], 25), -0.25), left_at(tex("31", 46), COL, -0.88), left_at(tex("L_{30}<2<L_{31}", 40), COL, -1.65))]
        self.go(off(self.head, *self.counts[:6], *self.sums.values(), self.one_group, *loops, box, band, self.q, self.want, need), {big.op: win(1.0, 0.4, 1.0)}, on(two[0]), t=0.8)
        self.run_to("Ահա այդ աշտարակը", {big.k.s: 1.0}, side=[("երեսունմեկը", on(two[1]), 0.6)], rate=ease_in_out_sine, least=2.0)
        ex, ty, b1 = -3.35, -3.52, 0.86
        top = ty + 31 * FLAT * b1
        ruler = VMobject(stroke_color=INK, stroke_width=3)
        ruler.points = strokes([[ex, ty + 0.10], *[[ex + b1 * i, ty + 0.02] for i in (0, 1, 2)]], [[ex + 2.35 * b1, ty + 0.10], *[[ex + b1 * i, ty + 0.18] for i in (0, 1, 2)]])
        end = ex + b1 * HN[31] / 2
        ruler_names = [tex(str(i), 30).move_to([ex + b1 * i + (0.12 if i == 0 else 0), ty + 0.42, 0]) for i in (1, 2)]
        scale = self.new(ruler, *ruler_names)
        fall = self.new(dashed_line([end, top - 0.24], [end, ty + 0.66], MUTED, 2.6))
        name = self.new(left_at(tex(r"L_{31}\approx 2{,}01", 42), end + 0.22, top - 0.95), left_at(label(W["thirty_one"], 26), end + 0.22, top - 0.35))
        self.go(on(scale, fall, name), t=0.7)
        run = runlight(tower_boxes(31, ex, ty, b1), width=4.5)                # up the tower to its end
        run.k.w.set_value(-5.0)
        self.go({run.op: win(1.0, 0.0, 0.02), run.k.w: 36.0}, t=1.9, rate=ease_in_out_sine)
        self.go(off(run), t=0.0)
        self.finish_beat(hold=2.0 - max(0.0, self.renderer.time - self._beat_end))

    # ================================================================ columns over 1/x

    def col_plot(self, f, n=8):
        """The axes for the columns: 1, 2, 3, ..., n, n + 1; f from 1 on; the area to n; columns come from the caller."""
        self.pl = pl = Plot((-6.05, 1.45, -2.45, 2.15), (0, n + 1.25), (0, 1))
        self.axes_ = pl.axes((1, 2, 3, (n, "n"), (n + 1, "n+1")), ((1, "1"),), ("x", None), over=0.25)
        self.dots_ = self.new(tex(r"\cdots", 34, MUTED).move_to([float(pl.X((3 + n) / 2)), float(pl.Y(0)) - 0.36, 0]))
        self.curve = pl.graph(lambda x, v: f(x), 1, n + 1.25, INK, 4.5, 0.25)
        self.area_ = area(pl, f, 1, 1.0)
        return pl

    def b_cover(self):
        self.beat("cover")
        self.clear_all(t=0.5)
        n = 8
        pl = self.col_plot(lambda x: 1 / x, n)
        self.cols = columns(pl, [1 / k for k in range(1, n + 1)])
        self.cols.k.u.set_value(0.0)
        self.layers(self.cols, self.area_, self.curve, self.axes_)
        self.go(on(self.axes_, self.dots_), t=0.7)
        self.until_phrase("Ամեն անդամը պատկերենք")
        names = [self.new((tex("1", 34, BLUE) if k == 1 else tex(rf"\tfrac1{{{k}}}", 32, BLUE)).move_to([float(pl.X(k + 0.5)), float(pl.Y(1 / k)) + 0.32, 0])) for k in (1, 2, 3)]
        note = self.new(col(words(W["term_area"], 24), 3.05), left_at(words(W["n_terms"], 24, MUTED), COL, 2.55))
        self.run_to("Սյուները միասին", {self.cols.op: win(1.0, 0.0, 0.05), self.cols.k.u: float(n)}, on(note), {m.op: win(1.0, 0.3 + 0.1 * i, 0.45 + 0.1 * i) for i, m in enumerate(names)}, rate=lambda u: u)
        self.curve.k.u.set_value(0.0)
        y_name = self.new(tex(r"y=\tfrac1x", 38).move_to([float(pl.X(5.2)), float(pl.Y(0.62)), 0]))
        self.go({self.curve.op: win(1.0, 0.0, 0.1), self.curve.k.u: 1.0}, off(*names), on(y_name), t=1.3)
        self.until_phrase("գրաֆիկի տակի")
        self.go(on(self.area_), {self.area_.k.b: float(n)}, t=1.6)
        self.until_phrase("լոգարիթմ էն է")
        integral = self.new(col(tex(r"\int_1^n\frac{dx}{x}=\ln n", 40), 1.45))
        self.go(on(integral), t=0.6)
        self.until_phrase("դրանից մեծ է")
        above = self.new(col(tex(r"H_n>\ln n", 44), 0.30))
        self.go(on(above), t=0.45)
        more = self.new(col(tex(r"H_n>\ln(n+1)", 40), -0.55))
        self.go({self.area_.k.b: float(n + 1), more.op: win(1.0, 0.3, 1.0)}, t=0.75)
        self.finish_beat()
        self.kept = [note, integral, above, more]
        self.y_name = y_name

    def b_fit(self):
        pl, n = self.pl, 8
        self.beat("fit")
        note, integral, above, more = self.kept
        self.until_phrase("տեղաշարժենք մեկով")
        self.go({self.cols.k.d: 1.0, self.area_.k.b: win(float(n), 0.0, 0.5)}, off(note), t=1.7, rate=ease_in_out_sine)
        self.until_phrase("Բացի առաջինից")
        rest = self.new(tex(r"\tfrac12+\dots+\tfrac1n\le\ln n", 38).move_to([float(pl.X(5.0)), float(pl.Y(0.86)), 0]))
        self.go(off(self.y_name), on(rest), t=0.6)
        light = self.under_graph([1 / k for k in range(1, n + 1)])
        self.until_phrase("բոլորը գրաֆիկի տակ")
        light.k.w.set_value(-1.0)
        self.go({light.op: win(1.0, 0.0, 0.05), light.k.w: 9.0}, t=1.5, rate=lambda u: u)
        light.k.w.set_value(-9.0)
        self.until_phrase("առաջինը մեկ է")
        one = self.new(tex("1", 44).move_to([float(pl.X(0.5)), float(pl.Y(0.5)), 0]))
        self.go({self.cols.k.first: 1.0}, on(one), t=0.5)
        self.until_phrase("Ուրեմն մասնակի")
        self.go({light.k.upto: 7.0}, *self.swell(rest, s=1.08), t=1.2)            # the sum: these ...
        self.until_phrase("ամենաշատը մեկով")
        both = self.new(b_ := col(tex(r"\ln n<H_n\le 1+\ln n", 42), 0.35), around(b_, 0.16, color=INK, width=2.8))
        self.go({above.op: win(0.0, 0.0, 0.4), more.op: win(0.0, 0.0, 0.4), both.op: win(1.0, 0.4, 1.0), light.op: win(0.0, 0.0, 0.5), self.cols.k.first: blink(-0.6)}, t=1.0)      # ... and the 1
        self.until_phrase("Հազար անդամի")
        head = self.new(left_at(words(W["thousand"], 30), COL, -0.70))
        vals = self.new(col(tex(r"\ln 1001<H_{1000}<1+\ln 1000", 34), -1.35))
        m = [vals[0].submobjects[0][a:b].get_center()[0] for a, b in ((0, 6), (7, 12), (13, 21))]
        nums = [self.new(tex(s, 32).move_to([x, -1.95, 0])) for s, x in zip((r"\approx 6{,}909", r"\approx 7{,}485", r"\approx 7{,}908"), (max(m[0], COL + 0.55), m[1] + 0.12, m[2]))]
        self.go(on(head, vals), t=0.6)
        self.until_phrase("վեց ամբողջ ինը")
        self.go(on(nums[0]), t=0.5)
        self.until_phrase("և ութի")
        self.go(on(nums[2]), t=0.4)
        self.until_phrase("միջև է")
        self.go(on(nums[1]), t=0.5)
        self.finish_beat()

    def under_graph(self, values):
        """A light for the columns 2 to n after the shift: they stand on [1, 2], [2, 3], ..."""
        pl = self.pl
        return runlight([(float(pl.X(k - 1)), float(pl.X(k)), float(pl.Y(0)), float(pl.Y(a))) for k, a in enumerate(values, 1) if k > 1], width=1.4)

    # ================================================================ the squares

    def b_squares_ask(self):
        n = 8
        self.beat("squares_ask")
        keep = (self.axes_, self.dots_)
        self.go({m.op: 0.0 for m in self.shown() if m not in keep}, t=0.6)
        for m in (self.cols, self.area_, self.curve):
            m.stays = False
            self.remove(m)
        pl = self.pl
        self.cols = columns(pl, [1 / k**2 for k in range(1, n + 1)], INK, 0.16)
        self.cols.k.u.set_value(0.0)
        self.curve = pl.graph(lambda x, v: 1 / x**2, 1, n + 1.25, INK, 4.5, 0.25)
        self.area_ = area(pl, lambda x: 1 / x**2, 1, 1.0, INK, 0.30)
        self.remove(self.axes_)
        self.layers(self.cols, self.area_, self.curve, self.axes_)
        head = self.new(col(words(W["inverse_squares"], 26), 3.10))
        self.until_phrase("քառակուսիների հակադարձների")
        self.go(on(head), t=0.5)
        names = [self.new((tex("1", 34) if k == 1 else tex(rf"\tfrac1{{{k * k}}}", 32)).move_to([float(pl.X(k + 0.5)), float(pl.Y(1 / k**2)) + 0.36, 0])) for k in (1, 2, 3, 4)]
        self.cols.op.set_value(1.0)
        for i, phrase in enumerate(("մեկ, մեկ քառորդ", "մեկ քառորդ, մեկ իններորդ", "մեկ իններորդ, մեկ", "մեկ տասնվեցերորդ։")):
            wait = self.due(phrase) - self.renderer.time
            if wait > 0.05:
                self.wait(wait)
            self.go({self.cols.k.u: float(i + 1) if i < 3 else float(n)}, on(names[i]), t=0.5)
        q_n = self.new(col(tex(r"Q_n=1+\tfrac14+\dots+\tfrac1{n^2}", 38), 2.40))
        self.go(on(q_n), t=0.4)
        self.until_phrase("Նոր գրաֆիկի տակի")
        self.curve.k.u.set_value(0.0)
        y_name = self.new(tex(r"y=\tfrac1{x^2}", 38).move_to([float(pl.X(4.6)), float(pl.Y(0.55)), 0]))
        self.go({self.curve.op: win(1.0, 0.0, 0.1), self.curve.k.u: 1.0}, on(y_name), t=1.0)
        self.go(on(self.area_), {self.area_.k.b: float(n)}, t=1.2)
        self.until_phrase("մեկից փոքր է")
        integral = self.new(col(tex(r"\int_1^n\frac{dx}{x^2}=1-\frac1n<1", 38), 1.30))
        self.go(on(integral), t=0.6)
        self.until_phrase("Ի՞նչ վերին եզր")
        self.ask = self.new(left_at(tex(r"Q_n\le", 50), COL, 0.10))
        self.mark = self.new(left_at(tex("?", 54), COL + 1.45, 0.10))
        self.go(on(self.ask, self.mark), t=0.5)
        self.until_phrase("նույն տեղաշարժը")
        y = float(pl.Y(0.80))
        self.shift_arrow = self.new(pointer([float(pl.X(5.0)), y], [float(pl.X(4.0)), y], INK, 5), tex("1", 34).move_to([float(pl.X(4.5)), y + 0.30, 0]))
        q = self.new(col(lines(W["bound_q"], 25), -1.10))
        self.go(on(self.shift_arrow, q), t=0.6)
        self.kept = [names, y_name, head, q_n, integral, q]
        self.until_phrase("Դադար տվեք")
        self.think(W["think"], 8.0)

    def b_squares_answer(self):
        pl = self.pl
        names, y_name, head, q_n, integral, q = self.kept
        self.beat("squares_answer")
        two = self.new(left_at(tex("2", 54), COL + 1.45, 0.10))
        self.go({self.mark.op: win(0.0, 0.0, 0.4), two.op: win(1.0, 0.4, 1.0)}, off(q), t=0.6)
        self.until_phrase("Տեղաշարժենք սյուները")
        self.go({self.cols.k.d: 1.0}, off(*names, self.shift_arrow), t=1.4, rate=ease_in_out_sine)
        self.until_phrase("առաջինը մեկ է")
        one = self.new(tex("1", 44).move_to([float(pl.X(0.5)), float(pl.Y(0.5)), 0]))
        self.go({self.cols.k.first: 1.0}, on(one), t=0.5)
        self.until_phrase("մնացածը միասին")
        less = self.new(tex("<1", 44).move_to([float(pl.X(2.35)), float(pl.Y(0.45)), 0]), pointer([float(pl.X(2.15)), float(pl.Y(0.38))], [float(pl.X(1.65)), float(pl.Y(0.16))], INK, 3.4, 0.16))
        light = self.under_graph([1 / k**2 for k in range(1, 9)])
        light.k.w.set_value(-1.0)
        self.go({less.op: win(1.0, 0.0, 0.3), light.op: win(1.0, 0.0, 0.05), light.k.w: 8.5}, t=1.4, rate=lambda u: u)
        light.k.w.set_value(-9.0)
        self.until_phrase("մեկից փոքր")
        self.go(*self.swell(less, s=1.25), *self.swell(integral, s=1.07, left=True), t=1.0)
        self.until_phrase("Մասնակի գումարներն")                              # the first column, then one more and one more
        self.go({self.cols.k.first: blink(0.0)}, t=0.6)
        self.run_to("սահմանափակ են", {light.k.upto: 7.0}, rate=lambda u: u, least=1.0)
        full = self.new(col(tex(r"Q_n\le 1+\left(1-\tfrac1n\right)<2", 42), 0.10))
        self.go({self.ask.op: win(0.0, 0.0, 0.4), two.op: win(0.0, 0.0, 0.4), full.op: win(1.0, 0.4, 1.0)}, t=0.7)
        self.until_phrase("շարքը զուգամետ է")
        conv = self.new(c_ := col(label(W["converges"], 30), -0.95), around(c_, 0.16, color=INK, width=2.8))
        self.go(on(conv), off(light), t=0.7)
        self.finish_beat()

    # ================================================================ the integral test

    def b_test(self):
        n = 8
        self.beat("test")
        keep = (self.axes_, self.dots_)
        self.go({m.op: 0.0 for m in self.shown() if m not in keep}, t=0.5)
        for m in (self.cols, self.area_, self.curve):
            m.stays = False
            self.remove(m)
        self.remove(self.axes_)
        pl = self.pl
        bare = pl.axes((1, 2, 3, (n, "n"), (n + 1, "n+1")), (), ("x", None), over=0.25)
        f = lambda x: 0.12 + 0.80 * np.exp(-(np.asarray(x, float) - 1) / 2.6)          # noqa: E731
        self.cols = columns(pl, [float(f(k)) for k in range(1, n + 1)], MUTED, 0.30)
        self.curve = pl.graph(lambda x, v: f(x), 1, n + 1.25, INK, 5, 0.3)
        self.area_ = area(pl, f, 1, float(n + 1), INK, 0.24)
        self.layers(self.cols, self.area_, self.curve, bare)
        bare.op.set_value(1.0)
        bare.follow()
        self.axes_.op.set_value(0.0)
        self.axes_ = bare
        self.curve.k.u.set_value(0.0)
        cond = self.new(col(lines(W["f_cond"], 25), 3.00))
        name = self.new(tex("y=f(x)", 38).move_to([float(pl.X(5.0)), float(pl.Y(0.72)), 0]))
        self.go({self.curve.op: win(1.0, 0.0, 0.1), self.curve.k.u: 1.0}, on(cond, name), t=1.2)
        s_n = self.new(col(tex(r"S_n=a_1+\dots+a_n", 36), 2.02))
        self.go(on(s_n), t=0.4)
        self.until_phrase("սյուները նախ")
        low = self.new(col(tex(r"\int_1^{n+1}\!f(x)\,dx\le S_n", 38), 1.05))
        self.go(on(self.cols, self.area_, low), t=0.7)
        self.until_phrase("հետո, բացի առաջինից")
        high = self.new(col(tex(r"S_n\le f(1)+\int_1^n\!f(x)\,dx", 38), 0.0))
        self.go({self.cols.k.d: 1.0, self.area_.k.b: float(n), high.op: win(1.0, 0.5, 1.0)}, t=1.5, rate=ease_in_out_sine)
        self.go({self.cols.k.first: 1.0}, t=0.4)
        self.until_phrase("Ուրեմն գումարն")
        both = self.new(col(lines(W["both"], 24), -1.10))
        self.go(on(both), t=0.6)
        # two rows: what we have seen
        x0, y0 = COL, -2.05
        heads = self.new(label(W["sum_"], 22, MUTED).move_to([x0 + 1.60, y0, 0]), label(W["area_"], 22, MUTED).move_to([x0 + 3.50, y0, 0]))
        r1 = self.new(left_at(tex(r"\tfrac1{x^2}", 36), x0 + 0.1, y0 - 0.55), *[label(W["finite"], 24).move_to([x0 + dx, y0 - 0.55, 0]) for dx in (1.60, 3.50)])
        r2 = self.new(left_at(tex(r"\tfrac1x", 36, BLUE), x0 + 0.1, y0 - 1.20), *[label(W["infinite"], 24).move_to([x0 + dx, y0 - 1.20, 0]) for dx in (1.60, 3.50)])
        self.until_phrase("կա՛մ երկուսն էլ վերջավոր")
        self.go(on(heads, r1), t=0.6)
        self.until_phrase("կա՛մ երկուսն էլ անվերջ")
        self.go(on(r2), t=0.6)
        self.until_phrase("Սա Կոշիի")
        title = self.new(t_ := left_at(label(W["test"], 30), -4.75, 3.05), left_at(label(W["theorem"], 24, MUTED), -4.75, 2.58))
        fit(t_, 6.2)
        self.go(on(title), t=0.6)
        self.finish_beat()

    # ================================================================ the race

    def b_task_ask(self):
        self.beat("task_ask")
        self.clear_all(t=0.5)
        line = lambda t: -6.0 + 3.35 * np.asarray(t, float)                    # noqa: E731
        self.line_, ya, yb = line, 1.35, -0.95
        self.yy = (ya, yb)
        head = self.new(left_at(label(W["last"], 32), -6.0, 3.15))
        self.go(on(head), t=0.5)
        self.until_phrase("Երկու կետ")
        axes = []
        for y in (ya, yb):
            m = VMobject(stroke_color=MUTED, stroke_width=2.8)
            m.points = np.vstack([arrow([line(0) - 0.1, y], [line(2.28), y], 0.16), strokes([[line(i), y - 0.10] for i in (0, 1, 2)], [[line(i), y + 0.10] for i in (0, 1, 2)])])
            axes += [m, *[tex(str(i), 32, MUTED).move_to([float(line(i)), y - 0.42, 0]) for i in (0, 1, 2)]]
        self.axes_ = self.new(*axes)
        self.steps_n = Counter(lambda v: 10.0**v.n - 1 + 1e-6, -4.72, -3.05, 40, n=0.0)
        lg = self.steps_n.k.n
        self.lg = lg
        self.runs = [runner(line, y, lambda v, i=i: steps_place(lg.get_value(), i), c) for i, (y, c) in enumerate(((ya, BLUE), (yb, INK)))]
        n_name = self.new(left_at(tex("n=", 40), -5.55, -2.93))
        places = self.new(left_at(words(W["places"], 22, MUTED), -6.0, -2.25))
        tags = self.new(tex("x_n", 36, BLUE).move_to([float(line(0)) - 0.52, ya + 0.02, 0]), tex("y_n", 36).move_to([float(line(0)) - 0.52, yb + 0.02, 0]))
        self.go(on(self.axes_, *self.runs, tags, places, n_name, self.steps_n), t=0.7)
        self.until_phrase("Առաջինի քայլերը")
        x_def = self.new(left_at(tex(r"x_n=\tfrac1{10}\left(1+\tfrac12+\dots+\tfrac1n\right)", 36, BLUE), -5.9, ya + 0.82))
        self.go(on(x_def), t=0.6)
        self.until_phrase("երկրորդինը՝")
        y_def = self.new(left_at(tex(r"y_n=1+\tfrac14+\dots+\tfrac1{n^2}", 36), -5.9, yb + 0.82))
        self.go(on(y_def), t=0.6)
        for i in (1, 2, 3):
            self.go({lg: float(np.log10(i + 1))}, t=0.45)
        self.run_to("առաջինը մեկին էլ", {lg: float(np.log10(1001))}, rate=lambda u: u, least=1.5)
        a = self.new(tex(r"\approx 0{,}75", 36, BLUE).move_to([float(line(0.7485)) - 0.22, ya - 0.48, 0]))
        self.until_phrase("մեկին էլ չի հասել")
        self.go(on(a), {self.runs[0].k.big: 1.0}, t=0.4)
        self.go({self.runs[0].k.big: 0.0}, t=0.3)
        self.until_phrase("անցել է մեկուկեսից")
        b = self.new(tex(r"\approx 1{,}64", 36).move_to([float(line(1.644)) - 0.10, yb - 0.46, 0]))
        self.go(on(b), {self.runs[1].k.big: 1.0}, t=0.4)
        self.go({self.runs[1].k.big: 0.0}, t=0.3)
        self.until_phrase("Ո՞րը կանցնի")
        q1 = self.new(col(lines(W["race_q"], 28), 1.55))
        self.go(on(q1), t=0.6)
        self.until_phrase("ի՞նչ է դա նշանակում")
        q2 = self.new(col(words(W["race_q2"], 28), 0.20))
        self.go(on(q2), t=0.6)
        self.values = (a, b)
        self.race = (q1, q2)
        self.until_phrase("Դադար տվեք")
        self.think(W["decide"], 8.0)

    def b_task_answer(self):
        line, (ya, yb), lg = self.line_, self.yy, self.lg
        q1, q2 = self.race
        self.beat("task_answer")
        ok = self.new(around(self.runs_tag(), 0.12, color=INK, width=4))
        self.go(on(ok), {self.runs[0].k.big: 1.0}, t=0.5)
        self.go({self.runs[0].k.big: 0.0}, t=0.4)
        self.until_phrase("երկուսից այն կողմ")
        walls = VMobject(stroke_color=INK, stroke_width=7)
        walls.points = strokes([[line(2), y - 0.24] for y in (ya, yb)], [[line(2), y + 0.42] for y in (ya, yb)])
        wall = self.new(walls)
        y2 = self.new(col(tex("y_n<2", 48), 1.55))
        self.go(on(wall, y2), off(q1, q2), t=0.6)
        self.until_phrase("մասնակի գումարներն")
        self.go(off(*self.values), t=0.3)
        h20 = self.new(col(tex(r"H_n>20\ \Rightarrow\ x_n>2", 42), 0.55))
        self.run_to("երկուսից աջ է", {lg: float(np.log10(272400601.0))}, side=[("մեծ են քսանից", on(h20), 0.6)], rate=lambda u: u, least=2.5, lead=0.0)
        # it crosses the wall at these words and goes on; the number of the step stays at the wall
        at = self.new(tex(r"n=272\,400\,600", 34).move_to([float(line(2.0)) - 0.55, ya + 0.74, 0]))
        cross = self.new(c_ := col(tex("x_n>2>y_n", 52), -0.55), around(c_, 0.18, color=INK, width=3.4))
        self.go(self.ripple([float(line(2.0)), ya], BLUE, 0.9), {self.runs[0].k.big: 1.0, lg: 8.52}, on(cross, at), t=0.8, rate=lambda u: u)
        self.run_to("երկու հարյուր յոթանասուներեք", {self.runs[0].k.big: win(0.0, 0.0, 0.5), lg: 8.75}, rate=lambda u: u, least=0.4)
        box = self.new(around(at[0], 0.11, color=INK, width=2.6))
        rest = max(1.0, self._beat_end - self.renderer.time)
        self.go({box.op: win(1.0, 0.0, 0.25), lg: 9.0}, t=rest, rate=lambda u: u)
        self.finish_beat()

    def runs_tag(self):
        return tex("x_n", 36, BLUE).move_to([float(self.line_(0)) - 0.52, self.yy[0] + 0.02, 0])

    # ================================================================ takeaway and closing

    def take_card(self, s=1.0, x=0.0, y=0.0):
        """The card, at the size s around (x, y): its frame, its head and its three parts."""
        rows = [
            (left_at(fit(words(W["take_1"], 26), 11.2), -5.6, 1.95),),
            (left_at(words(W["take_2"], 27), -5.6, 0.95), left_at(parts(*[(s, BLUE) for s in (r"\tfrac1{n+1}+\dots+\tfrac1{2n}", r"\ge\tfrac12", r"\ \Rightarrow\ ", r"H_n\to+\infty")], size=36), -5.2, 0.22),
             left_at(tex(r"\ln n<H_n\le 1+\ln n", 36, BLUE), -5.2, -0.42)),
            (left_at(words(W["take_3"], 27), -5.6, -1.30), left_at(tex(r"1+\tfrac14+\dots+\tfrac1{n^2}<2", 38), -5.2, -1.98)),
        ]
        return rows

    def underline(self, mob, gap=0.10):
        """A line under something on the card; it comes and goes with blink()."""
        a, b, y = mob.get_left()[0], mob.get_right()[0], mob.get_bottom()[1] - gap
        m = VMobject(stroke_color=INK, stroke_width=4)
        m.points = strokes([[a, y]], [[b, y]])
        return self.new(m)

    def b_takeaway(self):
        self.beat("takeaway")
        self.clear_all(t=0.35)
        r = self.take_card()
        head = self.new(left_at(label(W["sum_up"], 34), -5.6, 2.85))
        card = self.new(frame(-6.1, 6.1, -2.55, 3.35, MUTED, 2.6, 0.2))
        mini = zoom_tower(31, (EX, TY, B), (4.45, -2.30, 0.41))              # the tower of the first question once more
        mini.k.s.set_value(1.0)
        self.go(on(card, head), {mini.op: win(0.75, 0.3, 1.0)}, t=0.45)
        self.until_phrase("Եթե դրական")
        one = [self.new(m) for m in r[0][0]]                                  # if | a_k > 0 | and | a_k -> 0 | the sum ...
        self.go(on(*one), t=0.5)
        self.until_phrase("դրական անդամները")
        self.go({self.underline(one[1]).op: blink()}, *self.swell(one[1], s=1.06), t=1.1)
        self.until_phrase("ձգտում են զրոյի")
        self.go({self.underline(one[3]).op: blink()}, *self.swell(one[3], s=1.06), t=1.1)
        run = runlight(tower_boxes(31, 4.45, -2.30, 0.41), width=4.5)         # the sum may be infinite: up the tower
        run.k.w.set_value(-5.0)
        self.until_phrase("կարող է անվերջ լինել")
        self.go({run.op: win(1.0, 0.0, 0.02), run.k.w: 36.0}, t=1.8, rate=ease_in_out_sine)
        run.k.w.set_value(-9.0)
        self.until_phrase("ամեն խումբ")
        name, f = r[1][:2]
        two = [self.new(name, f[0], f[2]), self.new(f[1]), self.new(f[3])]
        self.go(on(*two), t=0.6)
        self.until_phrase("առնվազն մեկ երկրորդ")
        self.go({self.underline(two[1]).op: blink()}, *self.swell(two[1], s=1.08), t=1.1)
        self.until_phrase("գումարն անվերջ է")
        self.go({self.underline(two[2]).op: blink()}, *self.swell(two[2], s=1.08), t=1.1)
        self.until_phrase("լոգարիթմի պես")
        slow = self.new(r[1][2])
        run.k.w.set_value(-5.0)
        self.go({slow.op: win(1.0, 0.0, 0.3), run.k.w: 36.0}, t=2.0, rate=lambda u: u)
        self.go(off(run), t=0.0)
        self.until_phrase("Քառակուսիների հակադարձների")
        three = self.new(*r[2])
        self.go(on(three), t=0.6)
        self.until_phrase("երկուսից չի անցնում")
        box = self.new(around(r[2][1], 0.16, color=INK, width=3.4))
        self.go(on(box), t=0.5)
        source = self.new(label(W["source"], 22, MUTED).move_to([0, -3.15, 0]))
        self.go(on(source), t=0.5)
        self.finish_beat()

    def b_closing(self):
        self.beat("closing")
        old = {m.op: win(0.0, 0.0, 0.55) for m in self.shown()}
        # the same card, small, on the left: it stays to the last frame
        small = [left_at(label(W["sum_up"], 26), -6.45, 2.85),
                 left_at(lines(("Եթե $a_k>0$ և $a_k\\to 0$, գումարը", "կարող է լինել վերջավոր կամ անվերջ"), 21), -6.45, 2.02),
                 left_at(words(W["take_2"], 21), -6.45, 0.98), left_at(tex(r"\tfrac1{n+1}+\dots+\tfrac1{2n}\ge\tfrac12,\ H_n\to+\infty", 30, BLUE), -6.45, 0.40),
                 left_at(tex(r"\ln n<H_n\le 1+\ln n", 30, BLUE), -6.45, -0.22),
                 left_at(lines(("Քառակուսիների հակադարձները՝", "զուգամետ շարք"), 21), -6.45, -1.08), left_at(tex(r"1+\tfrac14+\dots+\tfrac1{n^2}<2", 32), -6.45, -1.88)]
        card = self.new(frame(-6.75, -0.75, -2.45, 3.30, MUTED, 2.4, 0.18), *small)
        home = self.new(fit(left_at(label(W["home"], 28), -0.25, 2.95), 6.8))
        self.go(old, {card.op: win(1.0, 0.35, 0.9), home.op: win(1.0, 0.5, 1.0)}, t=1.1)
        c = self.new(left_at(label(W["comments"], 24, MUTED), -0.25, -3.10))
        self.until_phrase("պատասխանը գրեք")
        self.go(on(c), t=0.6)
        self.until_phrase("Հարմոնիկ շարքից")
        # 1 + 1/2 + ... in three short rows
        rows = [[1, 2, 3, 4, 5, 6, 7], [8, 9, 10, 11, 12, 13], [None, 18, 19, 20, None, 91, None]]
        terms, marked = [[], [], []], []
        for r, row in enumerate(rows):
            for c, k in enumerate(row):
                x, y = 0.05 + 0.98 * c, 1.98 - 0.98 * r
                if k is None:
                    m = tex(r"\cdots", 36)
                else:
                    m = tex("1", 38) if k == 1 else tex(rf"\tfrac{{1}}{{{k}}}", 38)
                m.set_color(BLUE)
                m.move_to([x, y, 0])
                (marked if k is not None and "9" in str(k) else terms[r]).append(m)
                if not (r == 2 and c == 6):
                    terms[r].append(tex("+", 30, MUTED).move_to([x + 0.49, y, 0]))
        plain = [self.new(*t) for t in terms]
        nines = [self.new(m) for m in marked]
        self.go({m.op: win(1.0, 0.28 * i, 0.28 * i + 0.4) for i, m in enumerate(plain)}, {m.op: win(1.0, a, a + 0.4) for m, a in zip(nines, (0.28, 0.56, 0.56))}, t=1.6)
        self.until_phrase("որոնց հայտարարում")
        self.go(*self.cascade(*nines, s=1.5), t=1.3)
        self.until_phrase("ինը թվանշանը")
        strikes = self.new(*[self.strike(m) for m in marked])
        self.allow_overlap(*strikes.get_family())
        self.go({m.op: 0.65 for m in nines}, on(strikes), t=0.8)
        self.until_phrase("Մնացած անդամների")
        without = self.new(left_at(label(W["without"], 26), -0.25, -0.68))
        self.go(on(without), t=0.5)
        self.until_phrase("սահմանափա՞կ են")
        q = self.new(left_at(lines(W["home_q"], 28), -0.25, -1.80))
        self.go(on(q), t=0.6)
        self.finish_beat(hold=2.5)

    def strike(self, m):
        x, y = m.get_center()[:2]
        s = VMobject(stroke_color=RED, stroke_width=4)
        s.points = strokes([[x - 0.33, y - 0.22]], [[x + 0.33, y + 0.22]])
        return s
