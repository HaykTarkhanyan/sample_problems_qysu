"""Standalone video V20: Penney's game (script: standalone_videos/penney/PLAN.md, version 2 after the Codex review).
Narration: narration/penney.hy.json (34 beats).

The bet (HHT against THH) and twenty games, 16 : 4; the rules (a sliding window); why 3 in 4 (the flip before the
first two heads); the reply to H T H (card) and the recipe, the table of eight replies, the circle of four; Conway and
Gardner's quote; waiting times HH 6 and HT 4 (card), clumps; the fair casino (waiting time = payout), the two teams
(p = 1/4) and why the recipe works; the slip (THTH beats HTHH 9/14 by the teams); takeaway; the two-flip game (card);
a question for the comments (the wait for HTHT).

Steps (from animations/):
    uv run python tools/non_essential/check_anchors.py scenes/penney_narrated.py narration/penney.hy.json
    uv run python tools/non_essential/draft_narration.py narration/penney.hy.json
    NARRATION_DRAFT=1 uv run python tools/non_essential/layout_check.py scenes/penney_narrated.py PenneyNarrated
    NARRATION_DRAFT=1 uv run python tools/render_check.py scenes/penney_narrated.py PenneyNarrated --frames 24
Length follows the narration: about 16.5 min. A -ql render takes several minutes here.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Brace, Circle, Circumscribe, Create, CurvedArrow, DashedLine, DashedVMobject,
    FadeIn, FadeOut, LaggedStart, Line, ReplacementTransform, RoundedRectangle, SurroundingRectangle, Transform,
    VGroup, linear, there_and_back,
)

from _discrete import (  # noqa: E402
    BG, BLUE, INK, MUTED, ORANGE, RED, DiscreteNarrated, fit, label, predict_card, right_mark, takeaway_card, tex,
    title,
)
from _penney import (  # noqa: E402
    COL, Coin, FaceDown, Gambler, NameCard, Strip, dots, empty_slot, first_runs, ghost, money, pattern, reply,
    simulate, stream, window_round,
)
from narration import soft_wiggle  # noqa: E402

PAUSE = ("Դադար տվեք", "և մտածեք")                     # A98
WIN, GAMES = simulate("THH", "HHT", 20)
assert GAMES[:5] == ["THH", "HHT", "TTTHTHTHH", "THTHH", "HHT"] and WIN.count("THH") == 16
assert GAMES[11] == "H" * 11 + "T"
STREAM = stream(100_000)
COUNTS = {p: sum(1 for i in range(len(STREAM) - 2) if STREAM[i:i + 3] == p) for p in
          ("HHH", "HHT", "HTH", "HTT", "THH", "THT", "TTH", "TTT")}
assert COUNTS["HHH"] == 12321 and COUNTS["THT"] == 12716
ALL3 = list(COUNTS)
HH_RUNS = first_runs("HH", 3)
assert HH_RUNS == ["THH", "HH", "TTTTHTHTHH"]

CARD_YOU, CARD_ME = np.array([-5.0, 2.35, 0]), np.array([5.0, 2.35, 0])
STRIP_Y = 0.7
BIG_C = np.array([-2.6, -2.0, 0])


def tag(s, size=24, color=INK):
    return label(s, size, color)


def check_mark(size=34, color=INK):
    return tex(r"\checkmark", size, color)


def who(name, ok=True):
    """'ես ✓' / 'դուք ✓' tag for a window that just won."""
    parts = [tag(name)] + ([check_mark(30)] if ok else [])
    return VGroup(*parts).arrange(RIGHT, buff=0.1)


def pulse(*mobs, s=1.15):
    return [m.animate(rate_func=there_and_back).scale(s) for m in mobs]


def dim(mob, a):
    """Fill and stroke opacity together (never set_opacity on lines: it fills them)."""
    return mob.animate.set_fill(opacity=a).set_stroke(opacity=a)


def note():
    """A 100-dram banknote."""
    body = RoundedRectangle(corner_radius=0.08, width=1.45, height=0.55, color=MUTED, stroke_width=2.5)
    text = VGroup(tex("100", 30, INK), tag("դրամ", 22, MUTED)).arrange(RIGHT, buff=0.1).move_to(body)
    return VGroup(body, text)


def board_left(g):
    """Left end of game g's row of dots on the board: your wins in one column on the left, mine in two columns."""
    k = sum(1 for w in WIN[:g] if w == WIN[g])
    if WIN[g] == "HHT":
        return np.array([-6.6, -0.95 - 0.36 * k, 0])
    return np.array([0.3 + 3.3 * (k // 8), -0.95 - 0.36 * (k % 8), 0])


class PenneyNarrated(DiscreteNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "penney"

    # ---------- small tools

    def turn(self, olds, news, run=0.36):
        """Turn coins over (squeeze to an edge, open on the new face); returns the new coins as a list."""
        olds, news = list(olds), list(news)
        self.play(*[o.animate.stretch(0.05, 0) for o in olds], run_time=run / 2, rate_func=linear)
        for o, n in zip(olds, news):
            n.move_to(o).stretch(0.05, 0)
            self.remove(o)
            self.add(n)
        self.play(*[n.animate.stretch(20, 0) for n in news], run_time=run / 2, rate_func=linear)
        return news

    def set_card(self, card, coins, s, run=0.36):
        """Turn a name card's coins into pattern s (or face down if s is None)."""
        news = card.face_down() if s is None else card.coins_for(s)
        return VGroup(*self.turn(coins, news, run))

    def game_dots(self, g):
        d = dots(GAMES[g])
        return d.move_to(board_left(g) + RIGHT * d.width / 2)

    def construct(self):
        self.head = title("Փեննիի խաղը")
        self.add(self.head)
        self.b_hook()
        self.b_promise()
        self.b_rules()
        self.b_windows()
        self.b_race_proof()
        self.b_race_hh()

    # ---------- the bet

    def b_hook(self):
        self.beat("hook")
        you, me = NameCard("Դուք").move_to(CARD_YOU), NameCard("Ես").move_to(CARD_ME)
        self.you, self.me = you, me
        n_you, n_me = note().move_to([-2.55, 2.35, 0]), note().move_to([2.55, 2.35, 0])
        self.play(FadeIn(you, shift=RIGHT * 0.4), FadeIn(me, shift=LEFT * 0.4), FadeIn(n_you), FadeIn(n_me),
                  run_time=0.8)
        self.until_phrase("ղուշ, ղուշ, գիր")
        self.yc = you.coins_for("HHT")
        for c in self.yc:
            self.play(FadeIn(c, shift=DOWN * 0.25, scale=1.3), run_time=0.3)
        self.until_phrase("Ես ընտրում եմ գիր, ղուշ, ղուշ")
        self.mc = me.coins_for("THH")
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.25, scale=1.3) for c in self.mc], lag_ratio=0.6),
                  run_time=0.9)

        self.until_phrase("Համաչափ մետաղադրամը նետում ենք")
        self.strip = Strip(15, y=STRIP_Y)
        big = Coin("H", 0.6, word=True).move_to(BIG_C)
        self.play(FadeIn(big, scale=0.6), run_time=0.3)
        game1 = VGroup()
        for i, side in enumerate("THH", 1):
            big = VGroup(*self.turn([big], [Coin(side, 0.6, word=True)], run=0.24))[0]
            c = self.strip.coin(side, i)
            self.play(ReplacementTransform(big.copy(), c), run_time=0.3)
            game1.add(c)
        self.until_phrase("ում հաջորդականությունն առաջինը հայտնվի")
        win = self.strip.window(1, 3)
        self.play(Create(win), *pulse(self.mc), run_time=0.5)
        self.until_phrase("նա էլ հաղթում է")
        t1 = who("ես").next_to(win, UP, buff=0.12)
        self.play(FadeIn(t1, shift=UP * 0.1), n_you.animate.move_to(n_me.get_center() + DOWN * 0.12 + LEFT * 0.12),
                  run_time=0.5)
        self.score_board = VGroup()
        d1 = self.game_dots(0)
        self.play(ReplacementTransform(game1, d1), FadeOut(win), FadeOut(t1), run_time=0.45)
        game2 = self.strip.coins("HHT")
        win2 = self.strip.window(1, 3)
        t2 = who("դուք").next_to(win2, UP, buff=0.12)
        self.play(FadeIn(game2), Create(win2), FadeIn(t2), run_time=0.35)
        d2 = self.game_dots(1)
        self.play(ReplacementTransform(game2, d2), FadeOut(win2), FadeOut(t2),
                  n_you.animate.move_to(CARD_YOU + RIGHT * 2.45), run_time=0.45)
        self.board = VGroup(d1, d2)

        self.until_phrase("Արդար է թվում")
        self.play(FadeOut(n_you), FadeOut(n_me), FadeOut(big), run_time=0.4)
        self.until_phrase("նույն հավանականությունը՝ մեկ ութերորդ")
        self.eighths = VGroup(tex(r"\tfrac18", 40).move_to([-2.6, 2.35, 0]), tex(r"\tfrac18", 40).move_to([2.6, 2.35, 0]))
        self.eq = tex("=", 44).move_to([0, 2.35, 0])
        self.play(FadeIn(self.eighths), FadeIn(self.eq), run_time=0.5)

        self.until_phrase("Դիտեք քսան խաղ")
        tally = [0, 0]
        for g in range(2):
            tally[WIN[g] == "THH"] += 1
        score = tex(f"{tally[0]}:{tally[1]}", 48).move_to([0, 2.35, 0])
        self.play(FadeOut(self.eq), FadeIn(score), run_time=0.3)
        for g in range(2, 20):
            coins = self.strip.coins(GAMES[g])
            n = len(GAMES[g])
            win = self.strip.window(n - 2, n)
            self.add(coins, win)
            tally[WIN[g] == "THH"] += 1
            new = tex(f"{tally[0]}:{tally[1]}", 48).move_to(score)
            self.remove(score)
            score = new
            self.add(score)
            d = self.game_dots(g)
            self.play(ReplacementTransform(coins, d), FadeOut(win), run_time=0.15)
            self.board.add(d)
        assert tally == [4, 16]
        self.score = score
        self.until_phrase("Ես հաղթում եմ տասնվեցում")
        mine = VGroup(*[self.board[g] for g in range(20) if WIN[g] == "THH"])
        yours = VGroup(*[self.board[g] for g in range(20) if WIN[g] == "HHT"])
        sixteen = tex("16", 48).move_to(score[0][-2:])
        four = tex("4", 48).move_to(score[0][0])
        self.play(soft_wiggle(score), Indicate_rows(mine), run_time=1.0)
        self.until_phrase("ընդամենը չորսում")
        self.play(Indicate_rows(yours), *pulse(*self.eighths), run_time=1.0)
        self.mine_rows, self.your_rows = mine, yours
        del sixteen, four

    def b_promise(self):
        self.beat("promise")
        self.until_phrase("Քսանից տասնվեցն")
        self.play(*pulse(self.score, s=1.25), run_time=0.7)
        self.until_phrase("պատահական չէ")
        self.play(dim(self.board, 0.3), self.score.animate.set_opacity(0.4), run_time=0.5)
        self.until_phrase("հավանականությունը երեք քառորդ է")
        big = VGroup(tag("Ես", 30), tex(r"\tfrac34", 80)).arrange(RIGHT, buff=0.35).move_to([0, STRIP_Y, 0])
        self.play(FadeIn(big, scale=0.7), run_time=0.6)
        self.until_phrase("ինչ էլ որ ընտրեք")
        self.yc = self.set_card(self.you, self.yc, "HTH")
        self.until_phrase("ես ունեմ պատասխան")
        ticks = VGroup()
        self.mc = self.set_card(self.me, self.mc, None)
        tick = check_mark(36).next_to(self.me, LEFT, buff=0.2)
        self.play(FadeIn(tick, scale=1.4), run_time=0.3)
        for s in ("TTH", "HHH"):
            self.yc = self.set_card(self.you, self.yc, s, run=0.3)
            self.play(*pulse(tick, s=1.3), run_time=0.35)
        self.until_phrase("առնվազն երեք խաղից երկուսում")
        ge = VGroup(tag("Ես", 30), tex(r"\ge\tfrac23", 80)).arrange(RIGHT, buff=0.35).move_to(big)
        self.play(ReplacementTransform(big, ge), FadeOut(tick), run_time=0.6)
        self.yc = self.set_card(self.you, self.yc, "HHT")
        self.mc = self.set_card(self.me, self.mc, "THH")
        del ticks

        self.until_phrase("Մնացեք մինչև վերջ")
        mini = dots("THTHH", r=0.09)
        line1 = VGroup(tag("ինչո՞ւ", 28), VGroup(mini, window_round(mini[2:], buff=0.06))).arrange(RIGHT, buff=0.4)
        line1.move_to([0, -1.1, 0])
        self.play(FadeOut(self.board), FadeOut(self.score), FadeIn(line1, shift=UP * 0.2), run_time=0.6)
        self.until_phrase("ինչպես է կառուցվում պատասխանը")
        three = VGroup(*[FaceDown(0.2) for _ in range(3)]).arrange(RIGHT, buff=0.08)
        arc = CurvedArrow(three.get_left() + UP * 0.3, three.get_right() + UP * 0.3, color=MUTED, angle=-1.2,
                          stroke_width=3, tip_length=0.14)
        line2 = VGroup(tag("պատասխանը", 28), VGroup(three, arc)).arrange(RIGHT, buff=0.4).move_to([0, -2.05, 0])
        self.play(FadeIn(line2, shift=UP * 0.2), run_time=0.5)
        self.until_phrase("արդար կազինոն")
        g = Gambler(1, h=0.5)
        line3 = VGroup(tag("արդար կազինո", 28), g).arrange(RIGHT, buff=0.4).move_to([0, -3.1, 0])
        self.play(FadeIn(line3, shift=UP * 0.2), run_time=0.5)
        for amount in (2, 4):
            new = g.money_to(amount)
            self.play(Transform(g.money, new), run_time=0.3)
        self.finish_beat()
        self.play(FadeOut(VGroup(line1, line2, line3)), FadeOut(ge), FadeOut(self.eighths), run_time=0.5)

    def b_rules(self):
        self.beat("rules")
        x0 = -6.4
        lines = [tag("1. Դուք ընտրում եք առաջինը՝ բարձրաձայն", 26),
                 tag("2. Ես՝ ձեզնից հետո, ուրիշ հաջորդականություն", 26),
                 tag("3. Ամեն նետումից հետո՝ վերջին երեք նետումը", 26),
                 tag("4. Հաղթում է պատուհանն առաջինը լցնողը", 26)]
        for k, ln in enumerate(lines):
            ln.move_to([x0 + ln.width / 2, -1.2 - 0.62 * k, 0])
        self.until_phrase("Դուք ընտրում եք առաջինը")
        self.play(*pulse(self.you), FadeIn(lines[0], shift=RIGHT * 0.2), run_time=0.6)
        self.until_phrase("ես ընտրում եմ ձեզնից հետո")
        arr = DashedLine(self.you.get_right() + RIGHT * 0.15, self.me.get_left() + LEFT * 0.15, color=MUTED,
                         stroke_width=3).add_tip(tip_length=0.18)
        self.play(Create(arr), FadeIn(lines[1], shift=RIGHT * 0.2), run_time=0.6)
        self.until_phrase("երեքական չենք կտրում")
        st = Strip(5, y=STRIP_Y)
        g4 = st.coins(GAMES[3])
        nums = st.numbers(1, 5)
        self.play(FadeIn(g4), FadeIn(nums), run_time=0.5)
        cut = Line(st.pos(3) + RIGHT * 0.39 + UP * 0.45, st.pos(3) + RIGHT * 0.39 + DOWN * 0.45, color=MUTED,
                   stroke_width=4)
        self.play(Create(cut), run_time=0.4)
        x = cross_on(cut)
        self.play(Create(x), run_time=0.4)
        self.play(FadeOut(cut), FadeOut(x), run_time=0.3)
        self.until_phrase("նայում ենք վերջին երեք նետումին")
        win = st.window(1, 3)
        self.play(Create(win), FadeIn(lines[2], shift=RIGHT * 0.2), run_time=0.5)
        self.until_phrase("սահում է")
        for a in (2, 3):
            self.play(win.animate.move_to(st.window(a, a + 2)), run_time=0.45)
        self.until_phrase("Հաղթում է այն հաջորդականությունը")
        self.play(win.animate.set_stroke(width=7), *pulse(self.mc), FadeIn(lines[3], shift=RIGHT * 0.2), run_time=0.6)
        self.until_phrase("հինգերորդ նետումին")
        t = who("ես").next_to(win, UP, buff=0.12)
        self.play(FadeIn(t, shift=UP * 0.1), *pulse(nums[4], s=1.5), run_time=0.6)
        self.finish_beat()
        self.rules_bits = VGroup(*lines, arr, g4, nums, win, t)

    def b_windows(self):
        self.beat("windows")
        self.until_phrase("Ինչո՞ւ է խաղն արդար թվում")
        self.play(FadeOut(self.rules_bits), *pulse(self.yc, self.mc), run_time=0.6)
        self.until_phrase("ութ եղանակով")
        xs = [-4.9 + 1.5 * k for k in range(8)]
        pats = [pattern(p, r=0.16, buff=0.05).move_to([x, STRIP_Y, 0]) for p, x in zip(ALL3, xs)]
        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.2) for p in pats], lag_ratio=0.2), run_time=1.2)
        self.until_phrase("մեկ ութերորդ")
        eighths = VGroup(*[tex(r"\tfrac18", 32).next_to(p, DOWN, buff=0.18) for p in pats])
        self.play(LaggedStart(*[FadeIn(e) for e in eighths], lag_ratio=0.15), run_time=0.8)

        self.until_phrase("երկար շարքում")
        base, top, scale = -2.5, 0.75, 3.25 / 15000
        axis = Line([-5.8, base, 0], [6.1, base, 0], color=MUTED, stroke_width=2.5)
        yax = Line([-5.8, base, 0], [-5.8, top + 0.1, 0], color=MUTED, stroke_width=2.5)
        ticks = VGroup()
        for v in (0, 5000, 10000, 15000):
            y = base + v * scale
            ticks.add(Line([-5.9, y, 0], [-5.8, y, 0], color=MUTED, stroke_width=2.5))
            ticks.add(tex(f"{v // 1000}" + (r"\,000" if v else ""), 28, MUTED).move_to([-6.55, y, 0]))
        self.play(FadeOut(eighths),
                  *[p.animate.move_to([x, base - 0.35, 0]) for p, x in zip(pats, xs)],
                  Create(axis), Create(yax), FadeIn(ticks), run_time=0.8)
        counter = VGroup(tag("նետում՝", 24, MUTED), tex(r"100\,000", 30, MUTED)).arrange(RIGHT, buff=0.15)
        counter.move_to([-3.6, 1.25, 0])
        bars = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.8, height=COUNTS[p] * scale, stroke_width=0)
                        .set_fill(MUTED, 0.75).move_to([x, base + COUNTS[p] * scale / 2, 0]) for p, x in zip(ALL3, xs)])
        self.play(FadeIn(counter), LaggedStart(*[GrowFromBottom(b) for b in bars], lag_ratio=0.08), run_time=1.6)
        self.until_phrase("մոտավորապես նույնքան հաճախ")
        nums = VGroup(*[tex(f"{COUNTS[p] // 1000}" + r"\," + f"{COUNTS[p] % 1000:03d}", 28)
                        .next_to(b, UP, buff=0.1) for p, b in zip(ALL3, bars)])
        y8 = base + 99998 / 8 * scale
        exp = DashedLine([-5.8, y8, 0], [6.1, y8, 0], color=INK, stroke_width=2, dash_length=0.12)
        exp_l = tag("մոտ 12 500", 22, INK).next_to(exp, RIGHT, buff=0.08).shift(LEFT * 1.4 + UP * 0.22)
        self.play(FadeIn(nums), Create(exp), run_time=0.8)
        self.play(FadeIn(exp_l), run_time=0.3)
        self.until_phrase("ով է առաջինը")
        q = tag("ո՞վ է առաջինը", 28).move_to([3.2, 1.25, 0])
        self.play(FadeOut(counter), dim(bars, 0.3), FadeIn(q), run_time=0.5)
        self.play(*pulse(q, s=1.2), run_time=0.5)
        self.until_phrase("ոչ թե որքան հաճախ")
        h = tag("որքան հաճախ՝ նույնը", 26, MUTED).move_to([-3.4, 1.25, 0])
        self.play(FadeIn(h), run_time=0.4)
        self.finish_beat()
        self.chart = VGroup(axis, yax, ticks, bars, nums, exp, exp_l, q, h, *pats)

    # ---------- why 3 in 4

    def b_race_proof(self):
        self.beat("race_proof")
        self.until_phrase("Ղուշ, ղուշ, գիր հավաքելու համար")
        self.board.set_fill(opacity=1).set_stroke(opacity=1)
        self.play(FadeOut(self.chart), FadeIn(self.board), run_time=0.6)
        self.play(dim(self.board, 0.35), run_time=0.3)
        self.until_phrase("երկու ղուշ իրար հետևից")
        br = Brace(self.yc[:2], DOWN, buff=0.05, color=INK)
        self.play(FadeIn(br), *pulse(*self.yc[:2]), run_time=0.6)
        self.until_phrase("Այս խաղում")
        st = Strip(10, y=STRIP_Y)
        g3 = GAMES[2]
        coins = VGroup(*[st.coin(c, i) if i != 7 else FaceDown(0.3).move_to(st.pos(7)) for i, c in enumerate(g3, 1)])
        nums = st.numbers(1, 9)
        src = self.board[2].copy().set_fill(opacity=1)
        self.play(ReplacementTransform(src, coins), FadeIn(nums), run_time=0.7)
        self.until_phrase("ութերորդ և իններորդ նետումներին")
        top = Brace(VGroup(coins[7], coins[8]), UP, buff=0.08, color=INK)
        self.play(FadeIn(top), *pulse(nums[7], nums[8], s=1.4), run_time=0.6)
        self.until_phrase("անմիջապես առաջ")
        self.play(*pulse(coins[6], s=1.3), run_time=0.5)
        self.until_phrase("Ղուշ չէր")
        gh = ghost("H", 0.3).move_to(coins[6])
        red = SurroundingRectangle(VGroup(coins[6], coins[7]), color=RED, buff=0.08, corner_radius=0.1,
                                   stroke_width=4)
        self.play(FadeIn(gh), Create(red), run_time=0.5)
        self.until_phrase("մեկ նետում ավելի շուտ")
        x = cross_on(gh)
        self.play(Create(x), run_time=0.4)
        self.play(FadeOut(VGroup(gh, red, x)), run_time=0.3)
        self.until_phrase("Ուրեմն գիր է")
        c7 = self.turn([coins[6]], [Coin("T", 0.3)])[0]
        coins.submobjects[6] = c7
        self.until_phrase("Գիր, ղուշ, ղուշ")
        win = st.window(7, 9)
        self.play(Create(win), *pulse(self.mc), run_time=0.6)
        self.until_phrase("իմ հաջորդականությունը պատրաստ է")
        t = who("ես").next_to(top, UP, buff=0.08)
        self.play(FadeIn(t, shift=UP * 0.1), run_time=0.4)
        self.until_phrase("ձեզ դեռ մեկ նետում է պետք")
        gT = ghost("T", 0.3).move_to(st.pos(10))
        dash = DashedVMobject(SurroundingRectangle(VGroup(coins[7], coins[8], gT), buff=0.16, corner_radius=0.12,
                                                   color=MUTED, stroke_width=3), num_dashes=40)
        tu = tag("դուք", 24, MUTED).next_to(dash, DOWN, buff=0.1).shift(RIGHT * 0.6)
        self.play(FadeIn(gT), Create(dash), FadeIn(tu), run_time=0.6)
        self.until_phrase("Արդեն ուշ է")
        x = cross_on(dash)
        self.play(Create(x), dim(self.you, 0.4), dim(self.yc, 0.4), run_time=0.5)
        self.finish_beat()
        self.proof_bits = VGroup(br, coins, nums, top, win, t, gT, dash, tu, x)

    def b_race_hh(self):
        self.beat("race_hh")
        self.until_phrase("փրկության մեկ ճանապարհ")
        self.play(FadeOut(self.proof_bits), dim(self.you, 1), dim(self.yc, 1), run_time=0.6)
        st = Strip(13, y=STRIP_Y)
        g12 = GAMES[11]
        pos = lambda i: st.pos(i + 1)  # noqa: E731  (slot 1 is the empty slot before flip 1)
        self.until_phrase("խաղը սկսվում է երկու ղուշով")
        coins = [Coin(c, 0.3).move_to(pos(i)) for i, c in enumerate(g12, 1)]
        first = VGroup(*coins[:2])
        br = Brace(first, DOWN, buff=0.08, color=INK)
        self.play(FadeIn(first, shift=UP * 0.2), FadeIn(br), run_time=0.6)
        self.until_phrase("դրանցից առաջ ոչ մի նետում չկա")
        slot = empty_slot(0.3).move_to(pos(0))
        x0 = cross_on(slot)
        self.play(Create(slot), run_time=0.3)
        self.play(Create(x0), run_time=0.3)
        self.until_phrase("Ղուշը կարող է նորից ու նորից ընկնել")
        for c in coins[2:11]:
            self.play(FadeIn(c, scale=1.3), run_time=0.16)
        self.until_phrase("տասնմեկ անգամ իրար հետևից")
        b11 = Brace(VGroup(*coins[:11]), UP, buff=0.08, color=MUTED)
        n11 = tex("11", 32).next_to(b11, UP, buff=0.06)
        self.play(FadeIn(b11), FadeIn(n11), run_time=0.5)
        self.until_phrase("առաջին գիրն ավարտում է ձեր հաջորդականությունը")
        self.play(FadeIn(coins[11], scale=1.3), run_time=0.3)
        win = st.window(11, 13)
        tw = who("դուք").next_to(win, DOWN, buff=0.12)
        self.play(Create(win), FadeIn(tw), *pulse(self.yc), run_time=0.6)
        self.until_phrase("Իմը չի կարող առաջինը լինել")
        self.play(*pulse(self.mc[0], slot, s=1.35), run_time=0.6)
        self.play(dim(self.me, 0.4), dim(self.mc, 0.4), run_time=0.3)
        self.play(dim(self.me, 1), dim(self.mc, 1), run_time=0.3)
        self.until_phrase("այն և միայն այն դեպքում")
        self.play(*pulse(br, first, s=1.2), run_time=0.6)
        row = VGroup(*coins)
        self.play(FadeOut(VGroup(slot, x0, b11, n11, win, tw, br)),
                  ReplacementTransform(row, self.board[11].copy().set_fill(opacity=1)), run_time=0.6)
        self.remove(*[m for m in self.mobjects if m is not self.board and m not in (self.head, self.you, self.me,
                                                                                     self.yc, self.mc, self.board)])
        self.add(self.board)
        self.until_phrase("մեկ երկրորդը բազմապատկած մեկ երկրորդով")
        f = tex(r"\tfrac12\cdot\tfrac12", 48).move_to([-0.8, STRIP_Y, 0])
        self.play(FadeIn(f), run_time=0.5)
        self.until_phrase("այսինքն՝ մեկ քառորդ")
        f2 = tex(r"=\tfrac14", 48).next_to(f, RIGHT, buff=0.15)
        q_you = tex(r"\tfrac14", 40).move_to([-2.6, 2.35, 0])
        self.play(FadeIn(f2), FadeIn(q_you), run_time=0.5)
        self.until_phrase("Մնացած երեք քառորդն իմն է")
        q_me = tex(r"\tfrac34", 40).move_to([2.6, 2.35, 0])
        sim = tag("սիմուլյացիա՝ 10 000 խաղ, 7447-ը՝ իմը", 22, MUTED).next_to(VGroup(f, f2), DOWN, buff=0.15)
        self.play(FadeIn(q_me), FadeIn(sim), run_time=0.5)
        self.until_phrase("ձեր չորս հաղթանակները")
        self.play(dim(self.board, 1), run_time=0.3)
        yb = VGroup(*[SurroundingRectangle(self.board[g][:2], color=INK, buff=0.04, stroke_width=2.5)
                      for g in range(20) if WIN[g] == "HHT"])
        self.play(LaggedStart(*[Create(b) for b in yb], lag_ratio=0.3), run_time=0.9)
        self.until_phrase("և միայն դրանք")
        mb = VGroup(*[SurroundingRectangle(self.board[g][:2], color=MUTED, buff=0.04, stroke_width=1.5)
                      for g in range(20) if WIN[g] == "THH"])
        self.play(LaggedStart(*[Create(b) for b in mb], lag_ratio=0.08), run_time=1.0)
        self.finish_beat()
        self.hh_bits = VGroup(f, f2, q_you, q_me, sim, yb, mb)


def Indicate_rows(rows):
    """A flash of a set of dot rows: each swells and returns."""
    return LaggedStart(*[r.animate(rate_func=there_and_back).scale(1.25) for r in rows], lag_ratio=0.05)


def cross_on(mob, color=RED, width=5):
    """A RED X over a mobject (manim's Cross with the house colour)."""
    from manim import Cross
    return Cross(mob, stroke_color=color, stroke_width=width, scale_factor=0.8)


def GrowFromBottom(bar):
    from manim import GrowFromEdge
    return GrowFromEdge(bar, DOWN)
