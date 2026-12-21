"""Standalone video V20: Penney's game (script: standalone_videos/penney/PLAN.md, version 3 after the review of
2026-12-22). Narration: narration/penney.hy.json (40 beats).

The bet (HHT against THH) and twenty games, 16 : 4; the rules (a sliding window); why 3 in 4 (the flip before the
first two heads); the reply to H T H (card) and the recipe, one pick for the viewer to answer, the table of eight
replies, the circle of four; Conway and Gardner's quote; waiting times HH 6 and HT 4 (card), clumps; the fair casino
(waiting time = payout), the two teams (p = 1/4) and the proof that the recipe beats every pick (my lead at most 4,
yours at least 6); the slip (doubling after every loss) and when a fair game may be stopped; takeaway; the two-flip
game (card); a question for the comments (the wait for HTHT).

Steps (from animations/):
    uv run python tools/non_essential/check_anchors.py scenes/penney_narrated.py narration/penney.hy.json
    uv run python tools/non_essential/draft_narration.py narration/penney.hy.json
    NARRATION_DRAFT=1 uv run python tools/non_essential/layout_check.py scenes/penney_narrated.py PenneyNarrated
    NARRATION_DRAFT=1 uv run python tools/render_check.py scenes/penney_narrated.py PenneyNarrated --frames 24
Length follows the narration: about 18.5 min. A -ql render takes several minutes here.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, ArcBetweenPoints, Arrow, Brace, Circumscribe, Create, CurvedArrow, DashedLine,
    DashedVMobject, Dot, DoubleArrow, FadeIn, FadeOut, LaggedStart, Line, MoveAlongPath, Rectangle,
    ReplacementTransform, Restore, RoundedRectangle, SurroundingRectangle, Transform, Triangle, VGroup, VMobject,
    linear, there_and_back,
)

from _discrete import (  # noqa: E402
    INK, MUTED, RED, DiscreteNarrated, fit, label, pause_icon, predict_card, right_mark, tex, tex_parts, title,
)
from _penney import (  # noqa: E402
    Coin, FaceDown, Gambler, NameCard, Strip, dots, empty_slot, first_runs, ghost, money, pattern, race, reply,
    simulate, stream, window_round,
)
from narration import soft_wiggle  # noqa: E402

PAUSE = ("Դադար տվեք", "և մտածեք")                     # A98
WIN, GAMES = simulate("THH", "HHT", 20)
assert GAMES[:5] == ["THH", "HHT", "TTTHTHTHH", "THTHH", "HHT"] and WIN.count("THH") == 16
assert GAMES[11] == "H" * 11 + "T"
STREAM = stream(100_000)
ALL3 = ["HHH", "HHT", "HTH", "HTT", "THH", "THT", "TTH", "TTT"]
HH_RUNS = first_runs("HH", 3)
assert HH_RUNS == ["THH", "HH", "TTTTHTHTHH"]

BEATS = ["hook", "promise", "rules", "windows", "race_proof", "race_hh", "reply_ask", "reply_answer",
         "reply_opposite", "recipe", "try_ask", "try_answer", "table", "cycle", "conway", "wait_ask", "wait_answer",
         "wait_hh", "clumps", "casino", "casino_play", "casino_pay", "casino_fair", "casino_ht", "casino_rule",
         "casino_all", "back", "teams", "teams_pay", "teams_solve", "teams_any", "teams_front", "teams_table",
         "slip_claim", "slip_why", "slip_cond", "takeaway", "final_ask", "final_answer", "teaser"]

CARD_YOU, CARD_ME = np.array([-5.0, 2.35, 0]), np.array([5.0, 2.35, 0])
FRAC_YOU, FRAC_ME = np.array([-3.25, 2.35, 0]), np.array([3.25, 2.35, 0])     # a fraction beside each card
STRIP_Y = 0.7
BIG_C = np.array([0, -1.9, 0])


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


def shade(mob, k=0.65):
    """Dim a mobject to (1 - k) of its present opacity, part by part (an unfilled frame stays unfilled); undo it with
    Restore(mob). Setting opacities by hand filled the name cards grey (draft of 2026-12-12)."""
    mob.save_state()
    return mob.animate.fade(k)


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
        # PENNEY_FROM / PENNEY_TO run only those beats, for quick checks of a part. A part starts at a beat that begins
        # from an empty screen: hook, conway, clumps, casino_all, back, teams_any, slip_claim, takeaway.
        start, stop = os.environ.get("PENNEY_FROM", BEATS[0]), os.environ.get("PENNEY_TO", BEATS[-1])
        for key in BEATS[BEATS.index(start):BEATS.index(stop) + 1]:
            getattr(self, f"b_{key}")()

    # ---------- the bet

    def b_hook(self):
        self.beat("hook")
        you, me = NameCard("Դուք").move_to(CARD_YOU), NameCard("Ես").move_to(CARD_ME)
        self.you, self.me = you, me
        n_you, n_me = note().move_to([-2.55, 2.35, 0]), note().move_to([2.55, 2.35, 0])
        self.play(FadeIn(you, shift=RIGHT * 0.4), FadeIn(me, shift=LEFT * 0.4), run_time=0.7)
        self.until_phrase("ամեն խաղը հարյուր դրամով")
        self.play(FadeIn(n_you, scale=1.4), FadeIn(n_me, scale=1.4), run_time=0.5)
        self.until_phrase("ղուշ, ղուշ, գիր")
        self.yc = you.coins_for("HHT")
        for c in self.yc:
            self.play(FadeIn(c, shift=DOWN * 0.25, scale=1.3), run_time=0.3)
        self.until_phrase("Ես ընտրում եմ գիր, ղուշ, ղուշ")
        self.mc = me.coins_for("THH")
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.25, scale=1.3) for c in self.mc], lag_ratio=0.6),
                  run_time=0.9)

        # one game tossed slowly, longer than three flips so the window visibly slides (R14); not one of the twenty
        self.until_phrase("Համաչափ մետաղադրամը նետում ենք")
        demo, st = "HTTHH", Strip(5, y=STRIP_Y)
        self.strip = Strip(15, y=STRIP_Y)
        big = Coin("H", 0.95, word=True).move_to(BIG_C)
        self.play(FadeIn(big, scale=0.6), run_time=0.2)
        game, win = VGroup(), st.window(1, 3)
        for i, side in enumerate(demo, 1):
            big = self.turn([big], [Coin(side, 0.95, word=True)], run=0.2)[0]
            c = st.coin(side, i)
            slide = [] if i < 3 else [FadeIn(win)] if i == 3 else [win.animate.move_to(st.window(i - 2, i))]
            self.play(ReplacementTransform(big.copy(), c), *slide, run_time=0.3)
            game.add(c)
        self.until_phrase("ում հաջորդականությունն առաջինը հայտնվի")
        self.play(win.animate.set_stroke(width=7), *pulse(self.mc), run_time=0.5)
        self.until_phrase("նա էլ հաղթում է")
        t1 = who("ես").next_to(win, UP, buff=0.12)
        self.play(FadeIn(t1, shift=UP * 0.1), n_you.animate.move_to(n_me.get_center() + DOWN * 0.68), run_time=0.5)

        self.until_phrase("Արդար է թվում")
        self.play(FadeOut(VGroup(n_you, n_me, big, game, win, t1)), run_time=0.4)
        self.until_phrase("նույն հավանականությունը՝ մեկ ութերորդ")
        f1, f2 = tex(r"\tfrac18", 84), tex(r"\tfrac18", 84)
        left, right, eq = pattern("HHT", r=0.36), pattern("THH", r=0.36), tex("=", 64)
        VGroup(left, f1, eq, f2, right).arrange(RIGHT, buff=0.45).move_to([0, STRIP_Y, 0])
        self.play(ReplacementTransform(self.yc.copy(), left), ReplacementTransform(self.mc.copy(), right),
                  run_time=0.6)
        self.play(FadeIn(f1, scale=1.3), FadeIn(f2, scale=1.3), FadeIn(eq), run_time=0.4)

        def purse(v, x):
            """What a player has won or lost so far, 100 drams a game (R15)."""
            return VGroup(tex(f"{v:+d}" if v else "0", 42), tag("դրամ", 24, MUTED)).arrange(RIGHT, buff=0.15).move_to(
                [x, 1.42, 0])

        self.until_phrase("Դիտեք քսան խաղ")
        tally = [0, 0]
        score = tex("0:0", 56).move_to([0, 2.35, 0])
        p_you, p_me = purse(0, CARD_YOU[0]), purse(0, CARD_ME[0])
        self.eighths = VGroup(tex(r"\tfrac18", 44).move_to(FRAC_YOU), tex(r"\tfrac18", 44).move_to(FRAC_ME))
        self.play(ReplacementTransform(f1, self.eighths[0]), ReplacementTransform(f2, self.eighths[1]),
                  FadeOut(left), FadeOut(right), FadeOut(eq), FadeIn(score), FadeIn(p_you), FadeIn(p_me), run_time=0.3)
        self.board = VGroup()
        for g in range(20):
            n = len(GAMES[g])
            coins, win = self.strip.coins(GAMES[g]), self.strip.window(n - 2, n)
            tally[WIN[g] == "THH"] += 1
            net = 100 * (tally[0] - tally[1])
            self.remove(score, p_you, p_me)
            score = tex(f"{tally[0]}:{tally[1]}", 56).move_to([0, 2.35, 0])
            p_you, p_me = purse(net, CARD_YOU[0]), purse(-net, CARD_ME[0])
            self.add(coins, win, score, p_you, p_me)
            d = self.game_dots(g)
            self.play(ReplacementTransform(coins, d), FadeOut(win), run_time=0.1)
            self.board.add(d)
        assert tally == [4, 16] and net == -1200
        self.score, self.purses = score, VGroup(p_you, p_me)
        self.until_phrase("Ես հաղթում եմ տասնվեցում")
        mine = VGroup(*[self.board[g] for g in range(20) if WIN[g] == "THH"])
        yours = VGroup(*[self.board[g] for g in range(20) if WIN[g] == "HHT"])
        self.play(soft_wiggle(score, 1.3), Indicate_rows(mine), run_time=1.0)
        self.until_phrase("ընդամենը չորսում")
        self.play(Indicate_rows(yours), run_time=0.8)
        self.until_phrase("հազար երկու հարյուր դրամ")
        self.play(soft_wiggle(p_you, 1.5), run_time=1.0)
        self.finish_beat()

    def b_promise(self):
        self.beat("promise")
        self.until_phrase("Քսանից տասնվեցն")
        self.play(*pulse(self.score, s=1.25), run_time=0.7)
        self.until_phrase("պատահական չէ")
        self.play(shade(self.board), shade(self.score, 0.5), FadeOut(self.purses), run_time=0.5)
        self.until_phrase("հավանականությունը երեք քառորդ է")
        big = VGroup(tag("Ես", 30), tex(r"\tfrac34", 80)).arrange(RIGHT, buff=0.35).move_to([0, STRIP_Y, 0])
        self.play(FadeIn(big, scale=0.7), run_time=0.6)
        self.until_phrase("ինչ էլ որ ընտրեք")
        self.yc = self.set_card(self.you, self.yc, "HTH")
        self.until_phrase("ես ունեմ պատասխան")
        self.mc = self.set_card(self.me, self.mc, None)
        tick = check_mark(36).next_to(self.me, DOWN, buff=0.12)
        self.play(FadeIn(tick, scale=1.4), run_time=0.3)
        for s in ("TTH", "HHH"):
            self.yc = self.set_card(self.you, self.yc, s, run=0.3)
            self.play(*pulse(tick, s=1.3), run_time=0.35)
        self.until_phrase("առնվազն երեք խաղից երկուսում")
        ge = VGroup(tag("Ես", 30), tex(r"\ge\tfrac23", 80)).arrange(RIGHT, buff=0.35).move_to(big)
        self.play(ReplacementTransform(big, ge), FadeOut(tick), run_time=0.6)
        self.yc = self.set_card(self.you, self.yc, "HHT")
        self.mc = self.set_card(self.me, self.mc, "THH")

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
                 tag("2. Ես՝ Ձեզնից հետո, ուրիշ հաջորդականություն", 26),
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
        even = VGroup(pattern("HHT", r=0.36), tex("=", 64), tex("?", 64), pattern("THH", r=0.36))
        even.arrange(RIGHT, buff=0.4).move_to([0, STRIP_Y, 0])
        self.play(FadeOut(self.rules_bits), run_time=0.3)
        self.play(ReplacementTransform(self.yc.copy(), even[0]), ReplacementTransform(self.mc.copy(), even[3]),
                  FadeIn(even[1]), FadeIn(even[2]), run_time=0.5)
        self.until_phrase("ութ եղանակով")
        self.play(FadeOut(even), run_time=0.25)
        spot = {p: np.array([-4.8 + 3.2 * (k % 4), 0.45 - 2.05 * (k // 4), 0]) for k, p in enumerate(ALL3)}
        pats = {p: pattern(p, r=0.36, buff=0.1).move_to(spot[p]) for p in ALL3}
        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.2) for p in pats.values()], lag_ratio=0.2), run_time=1.2)
        self.until_phrase("մեկ ութերորդ")
        eighths = {p: tex(r"\tfrac18", 50).next_to(pats[p], DOWN, buff=0.2) for p in ALL3}
        self.play(LaggedStart(*[FadeIn(e) for e in eighths.values()], lag_ratio=0.15), run_time=0.8)
        self.until_phrase("ով է առաջինը")
        q = tag("ո՞վ է առաջինը", 32).move_to([-2.2, -3.35, 0])
        rest = [VGroup(pats[p], eighths[p]) for p in ALL3 if p not in ("HHT", "THH")]
        two = VGroup(*[window_round(pats[p], buff=0.12) for p in ("HHT", "THH")])
        self.play(*[shade(m, 0.7) for m in rest], Create(two), FadeIn(q), run_time=0.6)
        self.until_phrase("ոչ թե որքան հաճախ")
        h = tag("ոչ թե՝ որքան հաճախ", 28, MUTED).move_to([2.7, -3.35, 0])
        self.play(FadeIn(h), run_time=0.4)
        self.finish_beat()
        self.chart = VGroup(*pats.values(), *eighths.values(), two, q, h)

    # ---------- why 3 in 4

    def b_race_proof(self):
        self.beat("race_proof")
        self.until_phrase("Ղուշ, ղուշ, գիր հավաքելու համար")
        self.play(FadeOut(self.chart), run_time=0.4)
        self.board.restore()                                  # full colours, as at the end of the hook
        self.board.save_state()
        self.board.fade(0.65)
        self.play(FadeIn(self.board), run_time=0.4)
        self.until_phrase("երկու ղուշ իրար հետևից")
        br = window_round(VGroup(*self.yc[:2]), buff=0.045, width=3)
        self.play(Create(br), *pulse(*self.yc[:2]), run_time=0.6)
        self.until_phrase("Այս խաղում")
        st = Strip(10, y=STRIP_Y)
        g3 = GAMES[2]
        coins = VGroup(*[st.coin(c, i) if i != 7 else FaceDown(0.3).move_to(st.pos(7)) for i, c in enumerate(g3, 1)])
        nums = st.numbers(1, 9).shift(DOWN * 0.16)            # clear of the dashed frame below (R22)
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
        self.play(FadeOut(top), Create(win), *pulse(self.mc), run_time=0.6)
        self.until_phrase("իմ հաջորդականությունը պատրաստ է")
        t = who("ես").next_to(win, UP, buff=0.12)
        self.play(FadeIn(t, shift=UP * 0.1), run_time=0.4)
        self.until_phrase("ձեզ դեռ մեկ նետում է պետք")
        gT = ghost("T", 0.3).move_to(st.pos(10))
        dash = DashedVMobject(SurroundingRectangle(VGroup(coins[7], coins[8], gT), buff=0.18, corner_radius=0.12,
                                                   color=MUTED, stroke_width=3), num_dashes=40)
        tu = tag("դուք", 24, MUTED).next_to(gT, RIGHT, buff=0.35)
        self.play(FadeIn(gT), Create(dash), FadeIn(tu), run_time=0.6)
        self.until_phrase("Արդեն ուշ է")
        x = cross_on(gT)
        self.play(Create(x), shade(self.you), shade(self.yc), run_time=0.5)
        self.finish_beat()
        self.proof_bits = VGroup(br, coins, nums, win, t, gT, dash, tu, x)

    def b_race_hh(self):
        self.beat("race_hh")
        self.until_phrase("փրկության մեկ ճանապարհ")
        self.play(FadeOut(self.proof_bits), Restore(self.you), Restore(self.yc), run_time=0.6)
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
        self.play(shade(self.me), shade(self.mc), run_time=0.3)
        self.play(Restore(self.me), Restore(self.mc), run_time=0.3)
        self.until_phrase("այն և միայն այն դեպքում")
        self.play(*pulse(br, first, s=1.2), run_time=0.6)
        back = self.board[11].copy()
        self.play(FadeOut(VGroup(slot, x0, b11, n11, win, tw, br)), ReplacementTransform(VGroup(*coins), back),
                  run_time=0.6)
        self.remove(back)
        self.until_phrase("մեկ երկրորդը բազմապատկած մեկ երկրորդով")
        f = tex(r"\tfrac12\cdot\tfrac12", 64).move_to([-0.8, STRIP_Y + 0.15, 0])
        self.play(FadeIn(f), run_time=0.5)
        self.until_phrase("այսինքն՝ մեկ քառորդ")
        f2 = tex(r"=\tfrac14", 64).next_to(f, RIGHT, buff=0.15)
        q_you = tex(r"\tfrac14", 48).move_to(FRAC_YOU)
        self.play(FadeIn(f2), FadeIn(q_you), run_time=0.5)
        self.until_phrase("Մնացած երեք քառորդն իմն է")
        q_me = tex(r"\tfrac34", 48).move_to(FRAC_ME)
        sim = tag("սիմուլյացիա՝ 10 000 խաղ, 7447-ը՝ իմը", 22, MUTED).next_to(VGroup(f, f2), DOWN, buff=0.2)
        self.play(FadeIn(q_me), FadeIn(sim), run_time=0.5)
        self.until_phrase("ձեր չորս հաղթանակները")
        self.play(Restore(self.board), run_time=0.3)
        yb = VGroup(*[SurroundingRectangle(self.board[g][:2], color=INK, buff=0.04, stroke_width=2.5)
                      for g in range(20) if WIN[g] == "HHT"])
        self.play(LaggedStart(*[Create(b) for b in yb], lag_ratio=0.3), run_time=0.9)
        self.until_phrase("և միայն դրանք")
        mb = VGroup(*[SurroundingRectangle(self.board[g][:2], color=MUTED, buff=0.04, stroke_width=1.5)
                      for g in range(20) if WIN[g] == "THH"])
        self.play(LaggedStart(*[Create(b) for b in mb], lag_ratio=0.08), run_time=1.0)
        self.finish_beat()
        self.hh_bits = VGroup(f, f2, q_you, q_me, sim, yb, mb)


    # ---------- the trick

    def b_reply_ask(self):
        self.beat("reply_ask")
        self.until_phrase("հաջորդ անգամ")
        self.play(FadeOut(self.board), FadeOut(self.hh_bits), run_time=0.5)
        self.until_phrase("ղուշ, գիր, ղուշ")
        self.yc = self.set_card(self.you, self.yc, "HTH")
        self.mc = self.set_card(self.me, self.mc, None)
        self.until_phrase("Ես մտքում ունեմ երկու պատասխան")
        r = 0.42
        names = [tag("դուք", 28), tag("ես", 28), tag("կամ", 28)]
        ys = (0.6, -0.9, -2.2)
        big = pattern("HTH", r).move_to([0, ys[0], 0])
        rows = VGroup(*[VGroup(*[FaceDown(r) for _ in range(3)]).arrange(RIGHT, buff=0.12).move_to([0, y, 0])
                        for y in ys[1:]])
        for n, y in zip(names, ys):
            n.move_to([-2.2 - n.width / 2, y, 0])
        self.play(ReplacementTransform(self.yc.copy(), big), FadeIn(names[0]), run_time=0.5)
        self.play(FadeIn(rows, shift=DOWN * 0.2), FadeIn(names[1]), FadeIn(names[2]), run_time=0.5)
        self.until_phrase("ամեն նետումի հակառակը")
        r1 = VGroup(*self.turn(rows[0], [Coin(c, r) for c in "THT"]))
        opp = tag("հակառակը", 26, MUTED).next_to(r1, RIGHT, buff=0.4)
        self.play(FadeIn(opp), run_time=0.3)
        self.until_phrase("կամ ղուշ, ղուշ, գիր")
        r2 = VGroup(*self.turn(rows[1], [Coin(c, r) for c in "HHT"]))
        self.until_phrase("Ո՞րն է ձեր դեմ")
        self.play(FadeOut(VGroup(big, *names, r1, opp, r2)), run_time=0.3)
        q = VGroup(tag("Դուք՝", 26), pattern("HTH", 0.22), tag("Ո՞ր պատասխանն է ավելի հաճախ հաղթում", 26))
        q.arrange(RIGHT, buff=0.22)
        card, opts = predict_card(q, [VGroup(pattern("THT", 0.22), tag("հակառակը", 26)).arrange(RIGHT, buff=0.25),
                                      pattern("HHT", 0.22), tag("երկուսն էլ՝ նույնքան հաճախ", 26)],
                                  pause_lines=PAUSE, color=INK)
        card.move_to([0, -1.2, 0])
        self.show_card(card, opts, run=0.4)
        self.until_phrase("Առաջին տարբերակ")
        self.play(FadeIn(opts[0], shift=RIGHT * 0.2), run_time=0.4)
        self.until_phrase("Երկրորդ՝")
        self.play(FadeIn(opts[1], shift=RIGHT * 0.2), run_time=0.4)
        self.until_phrase("Երրորդ՝")
        self.play(FadeIn(opts[2], shift=RIGHT * 0.2), run_time=0.4)
        self.until_phrase("Դադար տվեք և մտածեք")
        self.play(*pulse(card[1][0]), run_time=0.6)
        self.finish_beat()
        self.ring(card, 6.0, color=INK)
        self.card, self.opts = card, opts

    def show_card(self, card, opts, run=0.6):
        """The predict card with its header and question; the options come one by one as the voice reads them."""
        self.play(FadeIn(VGroup(card[0], card[1][0], card[1][1]), shift=UP * 0.2), run_time=run)

    def drop_card(self, *more, run=0.5):
        self.play(*[FadeOut(m) for m in (self.card[0], self.card[1][0], self.card[1][1], *self.opts, *more)],
                  run_time=run)

    def b_reply_answer(self):
        self.beat("reply_answer")
        mark = right_mark(self.opts[1], color=INK)
        self.play(Create(mark[0]), FadeIn(mark[1]), run_time=0.5)
        self.until_phrase("երեք խաղից երկուսում")
        self.mc = self.set_card(self.me, self.mc, "HHT")
        two3 = tex(r"\tfrac23", 48).move_to(FRAC_ME)
        self.drop_card(mark)
        self.play(FadeIn(two3, scale=1.3), run_time=0.4)

        def edge(a, b, color=MUTED):
            return Arrow(a, b, buff=0.12, color=color, stroke_width=4, max_tip_length_to_length_ratio=0.12)

        self.until_phrase("սպասենք առաջին ղուշին")
        root = Coin("H", 0.32).move_to([-5.9, -1.2, 0])
        root_l = VGroup(tag("առաջին", 22, MUTED), tag("ղուշը", 22, MUTED)).arrange(DOWN, buff=0.07)
        root_l.next_to(root, UP, buff=0.2).shift(LEFT * 0.15)
        self.play(FadeIn(root, scale=1.3), FadeIn(root_l), run_time=0.5)
        self.until_phrase("Եթե հաջորդ նետումը նորից ղուշ է")
        a = pattern("HH", 0.27).move_to([-3.1, 0.1, 0])
        e1 = edge(root.get_right(), a.get_left())
        h1 = tex(r"\tfrac12", 32, MUTED).move_to(e1.get_center() + UP * 0.42 + LEFT * 0.12)
        self.play(Create(e1), FadeIn(h1), FadeIn(a), run_time=0.6)
        self.until_phrase("ղուշը կարող է շարունակել ընկնել")
        a2 = pattern("HHT", 0.27).move_to([0.75, 0.1, 0])
        run = VGroup(*[Coin("H", 0.13) for _ in range(5)]).arrange(RIGHT, buff=0.08)
        run.move_to([(a.get_right()[0] + a2.get_left()[0]) / 2, 0.42, 0])
        e2 = edge(a.get_right(), a2.get_left())
        self.play(Create(e2), LaggedStart(*[FadeIn(c, scale=1.4) for c in run], lag_ratio=0.5), run_time=0.9)
        w1 = who("ես").next_to(a2, RIGHT, buff=0.25)
        self.play(FadeIn(a2), FadeIn(w1), run_time=0.4)
        self.until_phrase("Սա դեպքերի կեսն է")
        p1 = tex(r"\tfrac12", 44).move_to([3.6, 0.1, 0])
        self.play(FadeIn(p1, scale=1.3), run_time=0.4)
        self.until_phrase("Եթե գալիս է գիր, հետո՝ ղուշ")
        b = pattern("HT", 0.27).move_to([-3.1, -1.9, 0])
        e3 = edge(root.get_right(), b.get_left())
        h3 = tex(r"\tfrac12", 32, MUTED).move_to(e3.get_center() + DOWN * 0.38 + LEFT * 0.12)
        c = pattern("HTH", 0.27).move_to([0.75, -1.25, 0])
        e4 = edge(b.get_right(), c.get_left())
        h4 = tex(r"\tfrac12", 32, MUTED).move_to(e4.get_center() + UP * 0.36)
        self.play(Create(e3), FadeIn(h3), FadeIn(b), run_time=0.5)
        self.play(Create(e4), FadeIn(h4), FadeIn(c), run_time=0.5)
        self.until_phrase("հաղթում եք դուք՝ մեկ քառորդ")
        w2 = who("դուք").next_to(c, RIGHT, buff=0.25)
        p2 = tex(r"\tfrac14", 44).move_to([3.6, -1.25, 0])
        self.play(FadeIn(w2), FadeIn(p2, scale=1.3), run_time=0.4)
        self.until_phrase("Իսկ եթե գիրից հետո նորից գիր է")
        d = pattern("HTT", 0.27).move_to([0.75, -2.5, 0])
        e5 = edge(b.get_right(), d.get_left())
        h5 = tex(r"\tfrac12", 32, MUTED).move_to(e5.get_center() + DOWN * 0.4)
        p3 = tex(r"\tfrac14", 44, MUTED).move_to([3.6, -2.5, 0])
        self.play(Create(e5), FadeIn(h5), FadeIn(d), FadeIn(p3), run_time=0.6)
        back = VGroup(Line(d.get_bottom() + DOWN * 0.08, [0.75, -3.2, 0], color=MUTED, stroke_width=4),
                      Line([0.75, -3.2, 0], [-5.9, -3.2, 0], color=MUTED, stroke_width=4),
                      Arrow([-5.9, -3.22, 0], root.get_bottom(), buff=0.08, color=MUTED, stroke_width=4,
                            max_tip_length_to_length_ratio=0.12))
        back_l = tag("սպասում ենք հաջորդ ղուշին", 22, MUTED).move_to([-3.2, -3.48, 0])
        self.play(LaggedStart(*[Create(m) for m in back], lag_ratio=0.8), FadeIn(back_l), run_time=0.9)
        self.until_phrase("ամեն ինչ կրկնվում է նույն հավանականություններով")
        self.play(Circumscribe(back_l, color=INK, buff=0.08), run_time=0.9)
        self.until_phrase("կեսն ընդդեմ քառորդի")
        f1, f2 = window_round(p1, buff=0.14), window_round(p2, buff=0.14)
        self.play(Create(f1), Create(f2), run_time=0.5)
        self.until_phrase("երկուսը մեկի դեմ")
        two1 = tex("2:1", 64).move_to([5.4, -0.55, 0])
        eqs = VGroup(tag("p՝ Ձեր հավանականությունը", 22, MUTED),              # p is the viewer's chance everywhere (R12)
                     tex(r"p=\tfrac14+\tfrac14\,p", 34, MUTED), tex(r"p=\tfrac13", 34, MUTED)).arrange(DOWN, buff=0.18)
        eqs.move_to([5.35, -2.2, 0])
        fit(eqs, 2.7)
        self.play(FadeIn(two1, scale=1.3), FadeIn(eqs), run_time=0.5)
        self.play(*pulse(two3, s=1.35), run_time=0.6)
        self.finish_beat()
        self.two3 = two3
        self.tree = VGroup(root, root_l, a, e1, h1, a2, run, e2, w1, p1, b, e3, h3, c, e4, h4, w2, p2, d, e5, h5, p3,
                           back, back_l, f1, f2, two1, eqs)

    def b_reply_opposite(self):
        self.beat("reply_opposite")
        self.until_phrase("Հակառակ հաջորդականությամբ խաղը հավասար է")
        r = 0.4
        n1, n2 = tag("դուք", 28), tag("հակառակը", 28)
        ya, yb = pattern("HTH", r).move_to([-1.4, 0.1, 0]), pattern("THT", r).move_to([-1.4, -1.1, 0])
        for n, y in ((n1, 0.1), (n2, -1.1)):
            n.move_to([-3.2 - n.width / 2, y, 0])
        self.play(FadeOut(self.tree), run_time=0.4)
        self.play(FadeIn(n1), FadeIn(ya), FadeIn(n2), FadeIn(yb), run_time=0.5)
        self.until_phrase("ղուշ և գիր բառերը փոխեք տեղերով")
        both = self.turn([*ya, *yb], [Coin(c, r) for c in "THT" + "HTH"], run=0.6)
        ya, yb = VGroup(*both[:3]), VGroup(*both[3:])
        self.until_phrase("երկու հաջորդականությունը կփոխվեն տեղերով")
        self.play(ya.animate(path_arc=1.6).move_to([-1.4, -1.1, 0]), yb.animate(path_arc=1.6).move_to([-1.4, 0.1, 0]),
                  run_time=0.8)
        self.until_phrase("խաղերի կեսում")
        half = tex(r"\tfrac12:\tfrac12", 60).move_to([2.9, -0.3, 0])
        even = tag("հավասար մրցավազք", 26, MUTED).next_to(half, DOWN, buff=0.2)
        self.play(FadeIn(half), FadeIn(even), run_time=0.5)
        self.until_phrase("Իսկ ղուշ, ղուշ, գիրը հաղթում է")
        n3 = tag("իմ պատասխանը", 28)
        n3.move_to([-3.2 - n3.width / 2, -2.6, 0])
        yc = pattern("HHT", r).move_to([-1.4, -2.6, 0])
        t3 = tex(r"\tfrac23", 60).move_to([2.9, -2.6, 0])
        self.play(FadeIn(n3), FadeIn(yc), FadeIn(t3), run_time=0.5)
        self.until_phrase("երեքից երկուսում")
        self.play(*pulse(half, t3, s=1.25), run_time=0.7)
        self.finish_beat()
        self.opp_bits = VGroup(n1, n2, n3, ya, yb, yc, half, even, t3)

    def b_recipe(self):
        self.beat("recipe")
        r, step = 0.42, 1.15
        xs, y1, y2 = [-1.15, 0.0, 1.15], 0.35, -1.45
        mx = [x - step for x in xs]
        ny, nm = tag("դուք", 28).move_to([-4.6, y1, 0]), tag("ես", 28).move_to([-4.6, y2, 0])
        discs = [FaceDown(r, mark=str(k + 1)).move_to([x, y1, 0]) for k, x in enumerate(xs)]
        slots = [empty_slot(r).move_to([x, y2, 0]) for x in mx]
        self.play(FadeOut(self.opp_bits), FadeOut(self.two3), run_time=0.4)
        self.play(FadeIn(ny), FadeIn(nm), *[FadeIn(d) for d in discs], *[FadeIn(s) for s in slots], run_time=0.5)
        self.until_phrase("Ձեր առաջին երկու նետումը")
        br = Brace(VGroup(*discs[:2]), UP, buff=0.1, color=INK)
        self.play(FadeIn(br), run_time=0.4)
        self.until_phrase("իմ հաջորդականության վերջում")
        mine = [None] + [discs[k].copy() for k in range(2)]
        self.play(*[mine[k + 1].animate.move_to([mx[k + 1], y2, 0]) for k in range(2)], run_time=0.7)
        self.until_phrase("ձեր երկրորդ նետումի հակառակը")
        self.play(FadeOut(br), *pulse(discs[1], s=1.25), run_time=0.5)
        bar = VGroup(FaceDown(r, mark=""), tex(r"\overline{2}", 46)).move_to([mx[0], y2, 0])
        fly = discs[1].copy()
        self.play(fly.animate.move_to([mx[0], y2, 0]), run_time=0.5)
        mine[0] = self.turn([fly], [bar])[0]
        opp = tag("հակառակը", 22, MUTED).next_to(mine[0], DOWN, buff=0.15)
        self.play(FadeIn(opp), run_time=0.3)
        self.until_phrase("Դուք ասացիք ղուշ, գիր, ղուշ")
        yours = self.turn(discs, [Coin(c, r) for c in "HTH"], run=0.5)
        self.until_phrase("պահում եմ ղուշ, գիր")
        mine[1], mine[2] = self.turn(mine[1:], [Coin(c, r) for c in "HT"], run=0.5)
        self.until_phrase("սկզբում դնում եմ ղուշ")
        mine[0] = self.turn([mine[0]], [Coin("T", r)], run=0.4)[0]
        mine[0] = self.turn([mine[0]], [Coin("H", r)], run=0.4)[0]
        self.play(FadeOut(opp), run_time=0.2)
        self.until_phrase("ավարտվում է այնտեղ, որտեղից սկսվում է ձերը")
        band = RoundedRectangle(corner_radius=0.2, width=step + 2 * r + 0.3, height=y1 - y2 + 2 * r + 0.3,
                                stroke_width=0).set_fill(INK, 0.13).move_to([(xs[0] + xs[1]) / 2, (y1 + y2) / 2, 0])
        band.set_z_index(-1)
        self.play(FadeIn(band), run_time=0.6)
        self.until_phrase("իմը կարող է արդեն պատրաստ լինել")
        win = window_round(VGroup(*mine), buff=0.12)
        ok = VGroup(check_mark(40), tag("մեկ նետում առաջ", 26)).arrange(RIGHT, buff=0.2).move_to([3.4, y2, 0])
        gh = ghost("H", r).move_to(yours[2])
        self.play(Create(win), FadeIn(ok), FadeOut(yours[2]), FadeIn(gh), run_time=0.6)
        self.until_phrase("ինչու է սկզբում հենց հակառակը")
        later = tag("ինչո՞ւ՝ ավելի ուշ", 24, MUTED).next_to(mine[0], DOWN, buff=0.35)
        self.play(*pulse(mine[0], s=1.25), FadeIn(later), run_time=0.8)
        self.finish_beat()
        self.recipe_bits = VGroup(ny, nm, *slots, *yours[:2], gh, *mine, band, win, ok, later)

    def b_try_ask(self):
        """The viewer answers a pick with the recipe (R9)."""
        self.beat("try_ask")
        r = 0.55
        names = [tag("Ընկերը", 34), tag("Դուք", 34)]
        rows = [VGroup(*[empty_slot(r) for _ in range(3)]).arrange(RIGHT, buff=0.2).move_to([0.6, y, 0])
                for y in (1.35, -0.55)]
        for n, row in zip(names, rows):
            n.move_to([-2.6 - n.width / 2, row.get_center()[1], 0])
        self.play(FadeOut(self.recipe_bits), *[FadeOut(m) for m in (self.you, self.yc, self.me, self.mc)], run_time=0.4)
        self.until_phrase("խաղում եք ընկերոջ հետ")
        self.play(FadeIn(names[0]), FadeIn(rows[0]), run_time=0.4)
        self.play(FadeIn(names[1]), FadeIn(rows[1]), run_time=0.4)
        self.until_phrase("գիր, գիր, գիր")
        friend = VGroup(*[Coin("T", r).move_to(s) for s in rows[0]])
        for s, c in zip(rows[0], friend):
            self.play(FadeOut(s), FadeIn(c, shift=DOWN * 0.25, scale=1.3), run_time=0.3)
        self.until_phrase("Ի՞նչ կպատասխանեք")
        hidden = [FaceDown(r).move_to(s) for s in rows[1]]
        self.play(FadeOut(rows[1]), *[FadeIn(h, scale=1.3) for h in hidden], run_time=0.5)
        self.until_phrase("Դադար տվեք և մտածեք")
        stop = VGroup(pause_icon(INK), tag(" ".join(PAUSE), 30)).arrange(RIGHT, buff=0.3).move_to([0, -2.6, 0])
        self.play(FadeIn(stop, shift=UP * 0.2), run_time=0.5)
        self.finish_beat()
        self.ring(stop, 4.0, color=INK)
        self.play(FadeOut(stop), run_time=0.2)
        self.try_names, self.friend, self.hidden = VGroup(*names), friend, hidden

    def b_try_answer(self):
        self.beat("try_answer")
        r = 0.55
        assert reply("TTT") == "HTT" and str(race("HTT", "TTT")) == "7/8"
        mine = VGroup(*self.turn(self.hidden, [Coin(c, r) for c in "HTT"], run=0.6))
        self.until_phrase("Նրա առաջին երկու նետումը՝ վերջում")
        w1, w2 = window_round(self.friend[:2], buff=0.1), window_round(mine[1:], buff=0.1)
        self.play(Create(w1), run_time=0.3)
        self.play(ReplacementTransform(w1.copy(), w2), run_time=0.6)
        self.until_phrase("երկրորդի հակառակը՝ սկզբում")
        opp = tag("հակառակը", 26, MUTED).next_to(mine[0], DOWN, buff=0.25)
        self.play(*pulse(self.friend[1], mine[0], s=1.25), FadeIn(opp), run_time=0.7)
        self.until_phrase("հաղթում եք ութ խաղից յոթում")
        q = tex(r"\tfrac78", 90).next_to(mine, RIGHT, buff=0.9)
        self.play(FadeIn(q, scale=1.4), run_time=0.5)
        self.finish_beat()
        self.try_bits = VGroup(self.try_names, self.friend, mine, w1, w2, opp, q)

    def b_table(self):
        self.beat("table")
        xs = [-4.45 + 1.45 * k for k in range(8)]
        y1, y2 = 2.35, 1.7
        self.play(FadeOut(self.try_bits), run_time=0.4)
        ny, nm = tag("1-ին", 24).move_to([-6.1, y1, 0]), tag("2-րդ", 24).move_to([-6.1, y2, 0])
        picks = [pattern(p, 0.2, 0.05).move_to([x, y1, 0]) for p, x in zip(ALL3, xs)]
        reps = [pattern(reply(p), 0.2, 0.05).move_to([x, y2, 0]) for p, x in zip(ALL3, xs)]
        self.play(FadeIn(ny), LaggedStart(*[FadeIn(p) for p in picks], lag_ratio=0.1), run_time=0.7)
        self.play(FadeIn(nm), LaggedStart(*[FadeIn(p, shift=DOWN * 0.3) for p in reps], lag_ratio=0.15), run_time=1.0)
        base, hh, ax_x = -3.35, 3.7, -5.4
        axis = Line([ax_x, base, 0], [6.6, base, 0], color=MUTED, stroke_width=2.5)
        yax = Line([ax_x, base, 0], [ax_x, base + hh + 0.1, 0], color=MUTED, stroke_width=2.5)
        ticks = VGroup()
        for v, s in ((0, "0"), (0.5, r"\tfrac12"), (1, "1")):
            y = base + v * hh
            ticks.add(Line([ax_x - 0.1, y, 0], [ax_x, y, 0], color=MUTED, stroke_width=2.5),
                      tex(s, 30, MUTED).next_to([ax_x - 0.1, y, 0], LEFT, buff=0.1))
        name = tag("2-րդը հաղթում է", 22, MUTED)
        name.move_to([-6.85 + name.width / 2, base + hh + 0.45, 0])
        half = DashedLine([ax_x, base + hh / 2, 0], [6.6, base + hh / 2, 0], color=MUTED, stroke_width=2)
        half.set_z_index(-1)
        self.play(Create(axis), Create(yax), FadeIn(ticks), FadeIn(name), Create(half), run_time=0.6)
        chance = [race(reply(p), p) for p in ALL3]
        bx = [x - 0.14 for x in xs]                              # bars a little to the left: the other replies' dots
        bars = [Rectangle(width=0.6, height=float(v) * hh, stroke_width=0).set_fill(MUTED, 1)
                .move_to([x, base + float(v) * hh / 2, 0]) for v, x in zip(chance, bx)]
        labs = [tex(rf"\tfrac{{{v.numerator}}}{{{v.denominator}}}", 40).next_to(b, UP, buff=0.08)
                for v, b in zip(chance, bars)]

        def grow(*ks):
            return [a for k in ks for a in (GrowFromBottom(bars[k]), FadeIn(labs[k], shift=UP * 0.2))]

        self.until_phrase("ութ խաղից յոթում")
        self.play(*grow(0, 7), run_time=0.7)
        self.until_phrase("չորսից երեքում")
        self.play(*grow(1, 6), run_time=0.7)
        self.until_phrase("երեքից երկուսում")
        self.play(*grow(2, 3, 4, 5), run_time=0.7)
        self.until_phrase("Մնացած բոլոր պատասխանները ճշգրիտ հաշվել ենք")
        others = VGroup()                                        # dots beside each bar, not lines inside it (R18)
        for p, b, v in zip(ALL3, bars, chance):
            vals = sorted(race(o, p) for o in ALL3 if o not in (p, reply(p)))
            assert len(vals) == 6 and vals[-1] < v
            for i, o in enumerate(vals):
                same = sum(1 for w in vals[:i] if w == o)
                others.add(Dot([b.get_right()[0] + 0.14 + 0.15 * same, base + float(o) * hh, 0], radius=0.06, color=INK))
        others_l = VGroup(Dot(radius=0.06, color=INK), tag("մյուս վեց պատասխանը", 22, MUTED)).arrange(RIGHT, buff=0.15)
        others_l.move_to([(xs[2] + xs[5]) / 2, 0.35, 0])
        self.play(LaggedStart(*[FadeIn(m, scale=1.8) for m in others], lag_ratio=0.03), FadeIn(others_l), run_time=1.4)
        self.until_phrase("միշտ լավագույնն է")
        tops = VGroup(*[Line(b.get_corner(UP + LEFT), b.get_corner(UP + RIGHT), color=INK, stroke_width=6)
                        for b in bars])
        self.play(LaggedStart(*[Create(t) for t in tops], lag_ratio=0.08), run_time=0.8)
        self.until_phrase("լավագույն ընտրություններն այս չորսն են")
        lo, hi, left, right = base - 0.1, y1 + 0.32, xs[2] - 0.66, xs[5] + 0.76
        box = RoundedRectangle(corner_radius=0.15, width=right - left, height=hi - lo, color=INK, stroke_width=4)
        box.move_to([(left + right) / 2, (lo + hi) / 2, 0])
        self.play(Create(box), run_time=0.7)
        self.until_phrase("պարտվում են երեք խաղից երկուսում")
        self.play(*pulse(*labs[2:6], s=1.4), run_time=0.8)
        self.finish_beat()
        self.picks = picks
        self.table_bits = VGroup(ny, nm, *reps, axis, yax, ticks, name, half, *bars, *labs, others, others_l, tops, box)

    def b_cycle(self):
        self.beat("cycle")
        self.until_phrase("ո՞ր հաջորդականությունն է լավագույնը")
        yt, yb = 1.75, -1.75
        spots = {"THH": (-3.2, yt), "HHT": (1.4, yt), "HTT": (1.4, yb), "TTH": (-3.2, yb)}
        four = {p: pattern(p, 0.38, 0.08).move_to([*spots[p], 0]) for p in spots}
        rest = [m for p, m in zip(ALL3, self.picks) if p not in spots]
        qm = tex("?", 100).move_to([-0.9, 0, 0])
        self.play(FadeOut(self.table_bits), *[FadeOut(m) for m in rest],
                  *[ReplacementTransform(self.picks[ALL3.index(p)], four[p]) for p in spots], run_time=0.8)
        self.play(FadeIn(qm, scale=1.5), run_time=0.3)

        def beats(p, q, side):
            a, b = four[p], four[q]
            if side in ("top", "bottom"):
                s, e = (a.get_right(), b.get_left()) if side == "top" else (a.get_left(), b.get_right())
                lab = UP if side == "top" else DOWN
            else:
                s, e = (a.get_bottom(), b.get_top()) if side == "right" else (a.get_top(), b.get_bottom())
                lab = RIGHT if side == "right" else LEFT
            v = race(p, q)
            arr = Arrow(s, e, buff=0.15, color=INK, stroke_width=5, max_tip_length_to_length_ratio=0.12)
            return arr, tex(rf"\tfrac{{{v.numerator}}}{{{v.denominator}}}", 44).next_to(arr, lab, buff=0.1)

        self.until_phrase("Գիր, ղուշ, ղուշը հաղթում է")
        a1 = beats("THH", "HHT", "top")
        self.play(Create(a1[0]), FadeIn(a1[1]), run_time=0.6)
        self.until_phrase("սա հաղթում է ղուշ, գիր, գիրին")
        a2 = beats("HHT", "HTT", "right")
        self.play(Create(a2[0]), FadeIn(a2[1]), run_time=0.6)
        self.until_phrase("սա՝ գիր, գիր, ղուշին")
        a3 = beats("HTT", "TTH", "bottom")
        self.play(Create(a3[0]), FadeIn(a3[1]), run_time=0.6)
        self.until_phrase("իսկ սա նորից հաղթում է")
        a4 = beats("TTH", "THH", "left")
        self.play(Create(a4[0]), FadeIn(a4[1]), run_time=0.6)
        self.until_phrase("ստացվում է շրջան")
        none = VGroup(tag("լավագույնը", 30), tag("չկա", 30)).arrange(DOWN, buff=0.1).move_to(qm)
        rps = VGroup(tag("քար", 26).move_to([5.0, 1.1, 0]), tag("մկրատ", 26).move_to([6.05, -1.0, 0]),
                     tag("թուղթ", 26).move_to([3.95, -1.0, 0]))
        ends = ((rps[0].get_corner(DOWN + RIGHT), rps[1].get_top()), (rps[1].get_left(), rps[2].get_right()),
                (rps[2].get_top(), rps[0].get_corner(DOWN + LEFT)))
        ar = VGroup(*[Arrow(s, e, buff=0.12, color=MUTED, stroke_width=4, max_tip_length_to_length_ratio=0.18)
                      for s, e in ends])
        self.play(FadeOut(qm), FadeIn(none), run_time=0.4)
        self.play(FadeIn(rps), LaggedStart(*[Create(a) for a in ar], lag_ratio=0.4), run_time=0.9)
        self.until_phrase("առաջինն ընտրելը թերություն")
        cap = tag("ինչ էլ ընտրի 1-ինը, 2-րդն ունի ավելի լավը", 28).move_to([0, -3.3, 0])
        self.play(FadeIn(cap, shift=UP * 0.2), run_time=0.6)
        self.finish_beat()
        self.fade_all(keep=[self.head], run_time=0.6)

    # ---------- waiting times

    def b_conway(self):
        self.beat("conway")
        # a time line with the two years, which then shrinks to two plates at the top
        tl = Arrow([-5.6, -0.6, 0], [5.8, -0.6, 0], buff=0, color=MUTED, stroke_width=5,
                   max_tip_length_to_length_ratio=0.025)
        big = []
        for x, year, name, what in ((-2.9, "1969", "Ուոլթեր Փեննի", "խաղը"),
                                    (2.6, "1974", "Մարտին Գարդներ", "Scientific American")):
            big.append(VGroup(Dot([x, -0.6, 0], radius=0.13, color=INK), tex(year, 84).move_to([x, 0.35, 0]),
                              tag(name, 32).move_to([x, -1.35, 0]), tag(what, 26, MUTED).move_to([x, -1.95, 0])))
        self.play(Create(tl), run_time=0.5)
        self.until_phrase("Ուոլթեր Փեննին")
        self.play(FadeIn(big[0], shift=UP * 0.2), run_time=0.6)
        self.until_phrase("Մարտին Գարդներն այն")
        self.play(FadeIn(big[1], shift=UP * 0.2), run_time=0.6)
        p1 = plate(tag("Ու. Փեննի, 1969՝ խաղը", 26)).move_to([-4.1, 2.45, 0])
        p2 = plate(tag("Մ. Գարդներ, Scientific American, 1974", 26)).move_to([2.9, 2.45, 0])
        self.until_phrase("Ջոն Քոնուեյը գտավ մի կանոն")
        self.play(FadeOut(tl), *[FadeOut(b, target_position=p, scale=0.4) for b, p in zip(big, (p1, p2))],
                  FadeIn(p1), FadeIn(p2), run_time=0.6)
        p3 = plate(tag("Ջ. Քոնուեյ՝ կանոնը", 26)).move_to([-4.85, 0.75, 0])
        r, st = 0.3, 0.72
        x0 = -0.72
        top = VGroup(*[Coin(c, r).move_to([x0 + k * st, 1.15, 0]) for k, c in enumerate("THH")])
        bot = VGroup(*[Coin(c, r).move_to([x0 + k * st, 0.35, 0]) for k, c in enumerate("HHT")])
        box = RoundedRectangle(corner_radius=0.15, width=5.4, height=1.9, color=MUTED, stroke_width=3)
        box.move_to([x0 + st, 0.75, 0])
        out = Arrow(box.get_right(), box.get_right() + RIGHT * 1.1, buff=0.1, color=INK, stroke_width=5)
        odds = tex("3:1", 60).next_to(out, RIGHT, buff=0.2)
        self.play(FadeIn(p3, shift=RIGHT * 0.3), Create(box), FadeIn(top), FadeIn(bot), run_time=0.6)
        self.until_phrase("նույն երկարության ցանկացած երկու")
        self.play(Create(out), FadeIn(odds, scale=1.3), run_time=0.5)
        self.until_phrase("որտեղ է մեկի վերջը նաև մյուսի")
        self.play(bot.animate.shift(RIGHT * st), run_time=0.6)            # THH's last two = HHT's first two
        m1 = window_round(VGroup(top[1], top[2], bot[0], bot[1]), buff=0.06)
        self.play(Create(m1), run_time=0.35)
        self.play(FadeOut(m1), bot.animate.shift(LEFT * 3 * st), run_time=0.8)   # HHT's last = THH's first
        m2 = window_round(VGroup(top[0], bot[2]), buff=0.06)
        self.play(Create(m2), run_time=0.35)
        self.until_phrase("Գարդները գրել է")
        quote = VGroup(tag("«Գաղափար չունեմ, թե ինչու է այն գործում։", 28),
                       tag("Այն պարզապես տալիս է պատասխանը, ասես կախարդանքով,", 28),
                       tag("ինչպես Քոնուեյի շատ այլ ալգորիթմներ»։", 28, MUTED),
                       tag("Մարտին Գարդներ", 24, MUTED)).arrange(DOWN, buff=0.17)
        qf = window_round(quote, color=MUTED, width=2.5, buff=0.25)
        VGroup(quote, qf).move_to([0, -1.6, 0])
        self.play(Create(qf), FadeIn(quote[0]), run_time=0.6)
        self.until_phrase("Այն պարզապես տալիս է պատասխանը")
        self.play(FadeIn(quote[1]), run_time=0.5)
        self.until_phrase("ասես կախարդանքով")
        self.play(FadeIn(quote[2]), FadeIn(quote[3]), soft_wiggle(odds, 1.35), run_time=0.9)
        self.until_phrase("Որպեսզի հասկանանք")
        gone = VGroup(p1, p2, p3, box, top, bot, m2, out, odds)
        q_all = VGroup(qf, quote)
        self.play(shade(q_all, 0.6), run_time=0.4)
        self.until_phrase("ավելի պարզ հարցից")
        first = tag("Նախ՝ մեկ հաջորդականություն, մենակ", 28)
        mini = VGroup(*[FaceDown(0.2) for _ in range(5)]).arrange(RIGHT, buff=0.08)
        VGroup(first, mini).arrange(RIGHT, buff=0.5).move_to([0, -3.35, 0])
        self.play(FadeIn(first, shift=UP * 0.2), run_time=0.4)
        self.until_phrase("միջինում որքա՞ն ենք սպասում")
        w = window_round(mini[:2], buff=0.05)
        self.play(FadeIn(mini), Create(w), run_time=0.4)
        for k in range(1, 4):
            self.play(w.animate.move_to(mini[k:k + 2]), run_time=0.35)
        self.finish_beat()
        self.conway_bits = VGroup(gone, q_all, mini, w)
        self.first_line = first

    def target(self, s, at):
        """A framed target pattern (H H or H T) for the waiting beats."""
        p = pattern(s, 0.36)
        return VGroup(window_round(p, color=MUTED, width=2.5, buff=0.15), p).move_to(at)

    def b_wait_ask(self):
        self.beat("wait_ask")
        self.play(FadeOut(self.conway_bits), self.first_line.animate.move_to([0, 2.55, 0]), run_time=0.6)
        self.t_hh, self.t_ht = self.target("HH", [-5.6, 1.15, 0]), self.target("HT", [-5.6, -1.45, 0])
        runs = []
        for phrase_first, t, flips, y in ((True, self.t_hh, "HTTHH", 1.15), (False, self.t_ht, "TTHHT", -1.45)):
            if phrase_first:
                self.until_phrase("մինչև հայտնվի ղուշ, ղուշ")
            else:
                self.until_phrase("Հետո նույնն արեք ղուշ, գիր")
            self.play(FadeIn(t, shift=RIGHT * 0.2), run_time=0.35)
            st = Strip(5, y=y, step=0.68, r=0.28, x_left=-3.95)
            coins = [st.coin(c, i) for i, c in enumerate(flips, 1)]
            w = st.window(1, 2, buff=0.07)
            self.play(FadeIn(coins[0], scale=1.3), run_time=0.16)
            self.play(FadeIn(coins[1], scale=1.3), FadeIn(w), run_time=0.16)
            for k in range(2, 5):
                self.play(FadeIn(coins[k], scale=1.3), w.animate.move_to(st.window(k, k + 1, buff=0.07)), run_time=0.22)
            if phrase_first:
                self.until_phrase("հաշվեք նետումները")
            nums = st.numbers(1, 5, size=22)
            five = tag("5 նետում", 26).move_to([0.3, y, 0])
            self.play(LaggedStart(*[FadeIn(n) for n in nums], lag_ratio=0.3), FadeIn(five), run_time=0.6)
            runs.append(VGroup(*coins, w, nums, five))
        self.until_phrase("մեկ քառորդ")
        q1, q2 = [tex(r"\tfrac14", 44).next_to(t, DOWN, buff=0.15) for t in (self.t_hh, self.t_ht)]
        self.play(FadeIn(q1), FadeIn(q2), run_time=0.4)
        self.until_phrase("Ո՞ր սպասումն է միջինում ավելի երկար")
        q = VGroup(tag("Միջինում ո՞րն ենք", 26), tag("ավելի երկար սպասում", 26)).arrange(DOWN, buff=0.1)
        card, opts = predict_card(q, [tag("նույնքան", 26), pattern("HH", 0.24), pattern("HT", 0.24)], compact=True,
                                  pause_lines=PAUSE, color=INK)
        card.move_to([4.2, -0.5, 0])
        self.show_card(card, opts, run=0.5)
        self.until_phrase("Առաջին տարբերակ")
        self.play(FadeIn(opts[0], shift=RIGHT * 0.2), run_time=0.4)
        self.until_phrase("Երկրորդ՝")
        self.play(FadeIn(opts[1], shift=RIGHT * 0.2), run_time=0.4)
        self.until_phrase("Երրորդ՝")
        self.play(FadeIn(opts[2], shift=RIGHT * 0.2), run_time=0.4)
        self.until_phrase("Դադար տվեք և մտածեք")
        self.play(*pulse(card[1][0]), run_time=0.6)
        self.finish_beat()
        self.ring(card, 6.0, color=INK)
        self.card, self.opts = card, opts
        self.wait_bits = VGroup(*runs, q1, q2, self.first_line)

    # states of a wait: 'start', one step in, done

    def state_row(self, last, y):
        """Boxes 'start' -> H -> H+last with MUTED arrows; returns (boxes, arrows)."""
        boxes = []
        for x, c in ((-2.7, tag("սկիզբ", 26)), (0.55, Coin("H", 0.28)), (3.8, pattern("H" + last, 0.28))):
            f = RoundedRectangle(corner_radius=0.15, width=1.55, height=0.95, color=MUTED, stroke_width=3)
            boxes.append(VGroup(f, c.move_to(f)).move_to([x, y, 0]))
        arrows = [Arrow(a.get_right(), b.get_left(), buff=0.08, color=MUTED, stroke_width=5,
                        max_tip_length_to_length_ratio=0.13) for a, b in zip(boxes, boxes[1:])]
        return boxes, arrows

    def loop_over(self, box, side, color=MUTED):
        """A loop arrow over a state box with the coin that causes it."""
        a = CurvedArrow(box.get_top() + LEFT * 0.35 + UP * 0.05, box.get_top() + RIGHT * 0.35 + UP * 0.05, angle=-3.9,
                        color=color, stroke_width=4, tip_length=0.16)
        return a, Coin(side, 0.19).move_to(a.get_top() + UP * 0.27)

    def b_wait_answer(self):
        self.beat("wait_answer")
        mark = right_mark(self.opts[1], color=INK)
        self.play(Create(mark[0]), FadeIn(mark[1]), run_time=0.5)
        self.until_phrase("միջինում վեց նետում")
        self.drop_card(mark, self.wait_bits, run=0.4)
        self.play(self.t_hh.animate.move_to([-5.7, 1.1, 0]), self.t_ht.animate.move_to([-5.7, -1.75, 0]), run_time=0.4)
        self.n6 = tex("6", 60).next_to(self.t_hh, DOWN, buff=0.2)
        self.n4 = tex("4", 60).next_to(self.t_ht, DOWN, buff=0.2)
        self.play(FadeIn(self.n6, scale=1.4), run_time=0.3)
        self.play(FadeIn(self.n4, scale=1.4), run_time=0.3)
        self.until_phrase("Սկսենք ղուշ, գիր հաջորդականությունից")
        y = -1.75
        bx, ar = self.state_row("T", y)
        self.play(LaggedStart(FadeIn(bx[0]), Create(ar[0]), FadeIn(bx[1]), Create(ar[1]), FadeIn(bx[2]),
                              lag_ratio=0.4), run_time=1.2)
        self.until_phrase("Սկզբում սպասում ենք ղուշի")
        c1 = Coin("H", 0.2).next_to(ar[0], UP, buff=0.12)
        l1, lc1 = self.loop_over(bx[0], "T")
        dot = Dot(radius=0.11, color=INK).move_to(l1.get_start())
        self.play(ar[0].animate.set_color(INK), FadeIn(c1), Create(l1), FadeIn(lc1), FadeIn(dot), run_time=0.6)
        # the first wait from its own equation, built as the voice says it (R5)
        eq = tex_parts(["w", "=", "1", "+", r"\tfrac12 w"], size=64).move_to([0.4, 1.0, 0])
        unknown = tex("?", 64, MUTED).move_to(eq[4])
        leg = tag("w՝ միջին սպասումը", 24, MUTED).next_to(eq, UP, buff=0.35)
        self.until_phrase("Մեկ նետում անում ենք ամեն դեպքում")
        self.play(FadeIn(leg), FadeIn(eq[:4], shift=UP * 0.2), FadeIn(unknown), run_time=0.5)
        self.until_phrase("Դեպքերի կեսում ղուշն արդեն եկավ")
        h = tex(r"\tfrac12", 32).next_to(c1, RIGHT, buff=0.12)
        self.play(FadeIn(h), *pulse(c1, s=1.4), run_time=0.5)
        self.until_phrase("մյուս կեսում ամեն ինչ սկսվում է նորից")
        h0 = tex(r"\tfrac12", 32).next_to(lc1, RIGHT, buff=0.12)
        self.play(FadeIn(h0), MoveAlongPath(dot, l1.copy()), run_time=0.8)
        self.until_phrase("մեկ է՝ գումարած իր կեսը")
        self.play(FadeOut(unknown), FadeIn(eq[4], scale=1.3), run_time=0.5)
        self.until_phrase("այսինքն՝ երկու նետում")
        res = tex("w=2", 64).next_to(eq, RIGHT, buff=0.9)
        t1 = VGroup(tag("միջինում", 22), tag("2 նետում", 22)).arrange(DOWN, buff=0.07).next_to(ar[0], DOWN, buff=0.15)
        self.play(FadeIn(res, shift=LEFT * 0.2), FadeIn(t1),
                  dot.animate.move_to(bx[1].get_corner(UP + LEFT) + RIGHT * 0.2 + DOWN * 0.02), run_time=0.6)
        self.until_phrase("Հետո նույն ձևով սպասում ենք գիրի")
        c2 = Coin("T", 0.2).next_to(ar[1], UP, buff=0.12)
        self.play(ar[1].animate.set_color(INK), FadeIn(c2), run_time=0.5)
        self.until_phrase("ևս երկու նետում")
        t2 = VGroup(tag("միջինում", 22), tag("2 նետում", 22)).arrange(DOWN, buff=0.07).next_to(ar[1], DOWN, buff=0.15)
        self.play(FadeIn(t2), run_time=0.4)
        w = tex(r"w=1+\tfrac12 w,\ \ w=2", 30, MUTED).next_to(t1, DOWN, buff=0.22)
        self.play(FadeOut(leg), ReplacementTransform(VGroup(eq, res), w), run_time=0.6)
        self.until_phrase("եկած ղուշը չի խանգարում")
        l2, lc2 = self.loop_over(bx[1], "H")
        self.play(Create(l2), FadeIn(lc2), dot.animate.move_to(l2.get_start()), run_time=0.5)
        self.play(MoveAlongPath(dot, l2.copy()), run_time=0.7)
        self.until_phrase("մնում ենք մեկ քայլ առաջ")
        self.play(*pulse(bx[1], s=1.2), run_time=0.6)
        self.until_phrase("Երկու գումարած երկու")
        s = tex("2+2=4", 44).move_to([5.8, y, 0])
        self.play(FadeIn(s, shift=LEFT * 0.2), *pulse(self.n4, s=1.4), run_time=0.7)
        self.finish_beat()
        self.low_loop = VGroup(l2, lc2)
        self.low_row = VGroup(*bx, *ar, c1, l1, lc1, h, h0, t1, w, c2, t2, s)
        self.mdot = dot

    def b_wait_hh(self):
        self.beat("wait_hh")
        y = 1.1
        bx, ar = self.state_row("H", y)
        self.play(FadeOut(self.mdot), LaggedStart(FadeIn(bx[0]), Create(ar[0]), FadeIn(bx[1]), Create(ar[1]),
                                                  FadeIn(bx[2]), lag_ratio=0.3), run_time=0.9)
        self.until_phrase("Առաջին ղուշին նորից սպասում ենք")
        c1 = Coin("H", 0.2).next_to(ar[0], UP, buff=0.12)
        l1, lc1 = self.loop_over(bx[0], "T")
        t1 = tag("2 նետում", 22).next_to(ar[0], DOWN, buff=0.12)
        self.play(ar[0].animate.set_color(INK), FadeIn(c1), Create(l1), FadeIn(lc1), FadeIn(t1), run_time=0.7)
        self.until_phrase("հաջորդ նետումը որոշիչ է")
        dot = Dot(radius=0.11, color=INK).move_to(bx[1].get_bottom())
        self.play(FadeIn(dot), *pulse(bx[1], s=1.2), run_time=0.6)
        self.until_phrase("ղուշ, և պատրաստ է")
        c2 = Coin("H", 0.2).next_to(ar[1], UP, buff=0.12)
        t2 = tag("1 նետում", 22).next_to(ar[1], DOWN, buff=0.12)
        self.play(ar[1].animate.set_color(INK), FadeIn(c2), FadeIn(t2), run_time=0.5)
        self.until_phrase("գիր, և վերադառնում ենք սկզբին")
        back = CurvedArrow(bx[1].get_bottom() + DOWN * 0.08, bx[0].get_bottom() + DOWN * 0.08, angle=-1.25, color=RED,
                           stroke_width=6, tip_length=0.2)
        ct = Coin("T", 0.2).move_to(back.get_bottom() + DOWN * 0.02)
        self.play(Create(back), FadeIn(ct), run_time=0.5)
        self.play(MoveAlongPath(dot, back.copy()), *pulse(self.low_loop, s=1.2), run_time=0.8)
        self.until_phrase("մեկ փորձը միջինում արժե երեք նետում")
        br = Brace(Line(ar[0].get_left(), ar[1].get_right()), UP, buff=0.65, color=INK)
        s3 = tex("2+1=3", 40).next_to(br, UP, buff=0.08)
        self.play(FadeIn(br), FadeIn(s3), run_time=0.5)
        self.until_phrase("դեպքերի կեսում ամեն ինչ սկսվում է նորից")
        hr = tex(r"\tfrac12", 34, RED).next_to(ct, DOWN, buff=0.06)
        self.play(FadeIn(hr, scale=1.3), run_time=0.4)
        self.until_phrase("սպասումը երեք է՝ գումարած իր կեսը")
        e1 = tex(r"w=3+\tfrac12 w", 34).move_to([5.8, y + 0.25, 0])
        self.play(FadeIn(e1, shift=LEFT * 0.2), run_time=0.5)
        self.until_phrase("այսինքն՝ վեց նետում")
        e2 = tex("w=6", 48).next_to(e1, DOWN, buff=0.25)
        sim = tag("սիմուլյացիա, 10 000-ական փորձ՝ մոտ 6,04 և 3,98 նետում", 22, MUTED).move_to([2.6, -3.5, 0])
        self.play(FadeIn(e2, scale=1.3), *pulse(self.n6, s=1.4), FadeIn(sim), run_time=0.7)
        self.finish_beat()
        self.fade_all(keep=[self.head], run_time=0.5)

    def b_clumps(self):
        self.beat("clumps")
        s = STREAM[5:29]
        assert s == "TTTTHTHTHHTHTHHHHTTTTTHH"
        st = Strip(24, y=0.0, step=0.54, r=0.235)
        coins = [st.coin(c, i) for i, c in enumerate(s, 1)]

        def bracket(end, up, level=0):
            y = st.y + (0.4 + 0.2 * level) * (1 if up else -1)
            a, b = st.pos(end - 1), st.pos(end)
            d = 0.1 * (-1 if up else 1)
            m = VMobject(color=INK, stroke_width=4)
            m.set_points_as_corners([[a[0] - 0.12, y + d, 0], [a[0] - 0.12, y, 0], [b[0] + 0.12, y, 0],
                                     [b[0] + 0.12, y + d, 0]])
            return m

        hh_e = [i + 2 for i in range(23) if s[i:i + 2] == "HH"]
        ht_e = [i + 2 for i in range(23) if s[i:i + 2] == "HT"]
        assert hh_e == [10, 15, 16, 17, 24] and ht_e == [6, 8, 11, 13, 18]
        ub = {e: bracket(e, True, 1 if e == 16 else 0) for e in hh_e}
        lb = {e: bracket(e, False) for e in ht_e}
        ln = VGroup(pattern("HH", 0.3), tag("5 անգամ", 30)).arrange(RIGHT, buff=0.25).move_to([-4.9, 1.6, 0])
        lt = VGroup(pattern("HT", 0.3), tag("5 անգամ", 30)).arrange(RIGHT, buff=0.25).move_to([-4.9, -1.6, 0])
        self.play(LaggedStart(*[FadeIn(c) for c in coins], lag_ratio=0.05), run_time=0.9)
        self.play(*[Create(b) for b in (*ub.values(), *lb.values())], FadeIn(ln), FadeIn(lt), run_time=0.7)
        self.until_phrase("Ղուշ, ղուշի վերջը կարող է լինել")
        self.play(LaggedStart(*pulse(ub[15], ub[16], ub[17], s=1.35), lag_ratio=0.5), run_time=1.5)
        self.until_phrase("իրար հետևից չորս ղուշի մեջ")
        fr = window_round(VGroup(*coins[13:17]), buff=0.07)
        ft = tag("մեկ խմբում՝ 3", 26).move_to([st.pos(15)[0] + 0.27, st.y + 1.1, 0])
        self.play(Create(fr), FadeIn(ft), run_time=0.6)
        self.until_phrase("այն հայտնվում է խմբերով")
        hulls = VGroup(*[RoundedRectangle(corner_radius=0.2, width=(b - a) * 0.54 + 0.62, height=1.35, stroke_width=0)
                         .set_fill(INK, 0.14).move_to([(st.pos(a)[0] + st.pos(b)[0]) / 2, st.y + 0.1, 0])
                         for a, b in ((9, 10), (14, 17), (23, 24))])
        hulls.set_z_index(-1)
        self.play(FadeIn(hulls), run_time=0.6)
        self.until_phrase("երկար դադարներ")
        gaps = VGroup()
        for a, b, n in ((10, 14, 3), (17, 23, 5)):
            yy = st.y + 0.62
            g = DoubleArrow([st.pos(a)[0] + 0.33, yy, 0], [st.pos(b)[0] - 0.33, yy, 0], buff=0, color=MUTED,
                            stroke_width=4, tip_length=0.16)
            gaps.add(g, tex(str(n), 34).next_to(g, UP, buff=0.1))
        self.play(FadeIn(gaps), run_time=0.6)
        self.until_phrase("Ղուշ, գիրի վերջը երբեք նոր սկիզբ չէ")
        self.play(LaggedStart(*pulse(*[lb[e] for e in ht_e], s=1.5), lag_ratio=0.35), run_time=1.5)
        self.until_phrase("այն հայտնվում է ցրված")
        ticks = VGroup(*[Triangle(color=INK, stroke_width=0).set_fill(INK, 1).scale(0.09)
                         .move_to([st.pos(e)[0], st.y - 0.62, 0]) for e in ht_e])
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in ticks], lag_ratio=0.2), run_time=0.8)

        self.finish_beat()
        self.clump_bits = VGroup(*coins, *ub.values(), *lb.values(), ln, lt, fr, ft, hulls, gaps, ticks)

    # ---------- the fair casino

    def fair_bet(self, size=1.0):
        """1 with a ghost coin, two arrows to 2 and 0, one half each. Parts: stake, up, down."""
        stake = VGroup(tex("1", 50), ghost("H", 0.26)).arrange(RIGHT, buff=0.15)
        two, zero = tex("2", 50), tex("0", 50, RED)
        two.move_to(stake.get_right() + RIGHT * 1.7 + UP * 0.55)
        zero.move_to(stake.get_right() + RIGHT * 1.7 + DOWN * 0.55)
        ups = []
        for t, d in ((two, UP), (zero, DOWN)):
            a = Arrow(stake.get_right(), t.get_left(), buff=0.15, color=MUTED, stroke_width=4,
                      max_tip_length_to_length_ratio=0.14)
            ups.append(VGroup(a, tex(r"\tfrac12", 30, MUTED).move_to(a.get_center() + d * 0.36), t))
        return VGroup(stake, *ups).scale(size)

    def gambler_at(self, st, j, amount=1, h=1.15, size=56, dy=1.45):
        return Gambler(amount, h=h, size=size).move_to(st.pos(j) + UP * dy)

    def set_money(self, g, amount):
        """Animation: the gambler's money changes in place."""
        new = g.money_to(amount)
        return Transform(g.money, new)

    def till(self, name, value, y):
        """One line of the casino's till: a label and a number."""
        n = tag(name, 26)
        v = tex(value, 44)
        row = VGroup(n, v).arrange(RIGHT, buff=0.25)
        return row.move_to([-6.5 + row.width / 2, y, 0])

    def b_casino(self):
        self.beat("casino")
        self.until_phrase("եթե հաջորդականությունն ավելի երկար է")
        longer = VGroup(pattern("HHTHH", 0.5, 0.15), tex(r"=\ ?", 90)).arrange(RIGHT, buff=0.5).move_to([0, -0.4, 0])
        self.play(FadeOut(self.clump_bits), run_time=0.3)
        self.play(FadeIn(longer, scale=1.2), run_time=0.4)
        self.until_phrase("նոր հավասարումներ գրելու փոխարեն")
        many = VGroup(*[tex(rf"w_{i}=1+\tfrac12 w_{a}+\tfrac12 w_{b}", 36, MUTED) for i, a, b in ((0, 1, 0), (1, 2, 0), (2, 2, 3))],
                      tex(r"\cdots", 44, MUTED)).arrange(RIGHT, buff=0.5).move_to([0, -2.3, 0])
        self.play(LaggedStart(*[FadeIn(m) for m in many], lag_ratio=0.4), run_time=1.0)
        self.until_phrase("կազինո, որտեղ ամեն խաղադրույք արդար է")
        self.play(FadeOut(longer), FadeOut(many), run_time=0.3)
        self.c_head = tag("Արդար կազինո", 32).move_to([-4.9, 2.4, 0])
        self.fb = self.fair_bet(2.0).move_to([0, -0.6, 0])
        self.play(FadeIn(self.c_head, shift=RIGHT * 0.3), FadeIn(self.fb), run_time=0.6)
        self.until_phrase("ձեր գումարը կկրկնապատկվի")
        self.play(*pulse(self.fb[1], s=1.25), run_time=0.7)
        self.until_phrase("այն կկորչի")
        self.play(*pulse(self.fb[2], s=1.25), run_time=0.7)
        self.until_phrase("ներս է մտնում նոր խաղացող")
        self.cst = Strip(3, y=-1.55, step=2.1, r=0.5, x_left=-2.6)
        self.c_slots = [empty_slot(0.5).move_to(self.cst.pos(i)) for i in (1, 2, 3)]
        g = self.gambler_at(self.cst, 1)
        g.money.set_opacity(0)
        self.play(self.fb.animate.scale(0.5).move_to([4.6, 1.95, 0]), *[FadeIn(s) for s in self.c_slots],
                  run_time=0.5)
        self.play(FadeIn(g, shift=RIGHT * 2.2), run_time=0.7)
        self.until_phrase("մեկ դրամով")
        self.play(g.money.animate.set_opacity(1), run_time=0.4)
        self.until_phrase("խաղադրույք է անում որևէ հաջորդականության վրա")
        blanks = VGroup(*[FaceDown(0.32) for _ in range(2)]).arrange(RIGHT, buff=0.14)
        self.c_frame = window_round(blanks, color=MUTED, width=2.5, buff=0.16)
        VGroup(self.c_frame, blanks).next_to(self.c_head, DOWN, buff=0.3)
        self.play(Create(self.c_frame), FadeIn(blanks), run_time=0.5)
        self.until_phrase("տառ առ տառ")
        self.play(LaggedStart(*pulse(*blanks, s=1.3), lag_ratio=0.7), run_time=1.0)
        self.until_phrase("ամեն անգամ դնելով իր ամբողջ գումարը")
        self.play(*pulse(g.money, s=1.6), run_time=0.7)
        self.finish_beat()
        self.g1, self.blanks = g, blanks

    def bet_coin(self, g, side):
        """The letter a gambler bets on next: a ghost coin to the right of his money."""
        return ghost(side, 0.3).next_to(g.money, RIGHT, buff=0.14)

    def b_casino_play(self):
        self.beat("casino_play")
        st, g1 = self.cst, self.g1
        self.until_phrase("Վերցնենք ղուշ, ղուշ")
        self.c_pat = VGroup(*self.turn(self.blanks, [Coin("H", 0.32) for _ in range(2)]))
        b1 = self.bet_coin(g1, "H")
        self.until_phrase("Առաջին խաղացողը դնում է ղուշի վրա")
        tin = self.till("կազինոն ստացել է՝", "1", -2.75)
        self.play(FadeIn(b1, scale=1.4), FadeIn(tin), run_time=0.5)
        self.until_phrase("գալիս է գիր")
        f1 = st.coin("T", 1)
        self.play(FadeIn(f1, scale=1.4), FadeOut(self.c_slots[0]), run_time=0.35)
        self.until_phrase("նա դուրս է")
        x1 = cross_on(g1[0])
        self.play(self.set_money(g1, 0), FadeOut(b1), Create(x1), run_time=0.4)
        out1 = VGroup(g1, x1)
        self.play(shade(out1, 0.5), run_time=0.3)

        def count(n):
            new = tex(str(n), 44).move_to(tin[1])
            return Transform(tin[1], new)

        self.until_phrase("Երկրորդը դնում է ղուշի վրա")
        g2 = self.gambler_at(st, 2)
        b2 = self.bet_coin(g2, "H")
        self.play(FadeIn(g2, shift=RIGHT * 1.5), FadeIn(b2, shift=RIGHT * 1.5), count(2), run_time=0.5)
        self.until_phrase("և շահում՝ երկու դրամ")
        f2 = st.coin("H", 2)
        self.play(FadeIn(f2, scale=1.4), FadeOut(self.c_slots[1]), run_time=0.3)
        self.play(self.set_money(g2, 2), FadeOut(b2), run_time=0.4)
        self.until_phrase("ներս է մտնում երրորդ խաղացողը")
        g3 = self.gambler_at(st, 3)
        b3 = self.bet_coin(g3, "H")
        self.play(FadeIn(g3, shift=RIGHT * 1.5), FadeIn(b3, shift=RIGHT * 1.5), count(3), run_time=0.5)
        self.until_phrase("իր երկու դրամը նորից դնում է ղուշի վրա")
        b2 = self.bet_coin(g2, "H")
        self.play(FadeIn(b2, scale=1.4), *pulse(self.c_pat[1], s=1.3), run_time=0.5)
        self.until_phrase("Ղուշ. երկրորդն այժմ ունի չորս")
        f3 = st.coin("H", 3)
        self.play(FadeIn(f3, scale=1.4), FadeOut(self.c_slots[2]), run_time=0.3)
        self.play(self.set_money(g2, 4), FadeOut(b2), run_time=0.4)
        self.until_phrase("իսկ երրորդը՝ երկու")
        self.play(self.set_money(g3, 2), FadeOut(b3), run_time=0.4)
        self.until_phrase("Ղուշ, ղուշը հայտնվեց")
        w = st.window(2, 3, buff=0.12)
        ok = check_mark(44).next_to(w, RIGHT, buff=0.15)
        self.play(Create(w), FadeIn(ok), run_time=0.5)
        self.until_phrase("խաղը կանգ է առնում")
        self.play(*pulse(tin, s=1.15), run_time=0.6)
        self.finish_beat()
        self.tin = tin
        self.g_money = (g2, g3)
        self.game_flips = VGroup(f1, f2, f3)
        self.game_rest = VGroup(out1, w, ok)

    def b_casino_pay(self):
        self.beat("casino_pay")
        self.until_phrase("ամեն նետումի համար վերցրել է մեկ դրամ")
        self.play(LaggedStart(*pulse(*self.game_flips, s=1.25), lag_ratio=0.5), run_time=1.0)
        self.play(*pulse(self.tin[1], s=1.4), run_time=0.5)
        self.until_phrase("Վճարում է չորս գումարած երկու")
        tout = self.till("կազինոն վճարում է՝", "4+2=6", -3.4)
        g2, g3 = self.g_money
        c4, c2 = g2.money.copy(), g3.money.copy()
        self.play(FadeIn(tout[0]), c4.animate.move_to(tout[1][0][0]).scale(0.8), c2.animate.move_to(tout[1][0][2]).scale(0.8),
                  run_time=0.6)
        self.remove(c4, c2)
        self.play(FadeIn(tout[1]), run_time=0.3)
        lx = [3.75, 5.05, 6.3]                                    # ledger columns
        self.l_head = VGroup(tag("նետում", 24, MUTED).move_to([lx[1], 0.2, 0]),
                             tag("վճար", 24, MUTED).move_to([lx[2], 0.2, 0]))
        rows = [VGroup(tag(f"խաղ {k}", 24).move_to([lx[0], 0.2 - 0.55 * k, 0]),
                       tex(str(len(r)), 40).move_to([lx[1], 0.2 - 0.55 * k, 0]),
                       tex("6", 40).move_to([lx[2], 0.2 - 0.55 * k, 0])) for k, r in enumerate(HH_RUNS, 1)]
        self.play(FadeIn(self.l_head), FadeIn(rows[0]), run_time=0.4)
        self.until_phrase("պակասող երեքը տալիս է իր գրպանից")      # where the extra three come from (R11)
        own = tex("3-6=-3", 44, RED).move_to([0.4, -3.4, 0])
        self.play(FadeIn(own, shift=RIGHT * 0.2), run_time=0.4)

        self.until_phrase("ամեն խաղում վճարում է հենց վեց")
        self.play(FadeOut(VGroup(self.game_flips, self.game_rest)), FadeOut(g2), FadeOut(g3),
                  FadeOut(self.tin), FadeOut(tout), FadeOut(own), run_time=0.3)
        for k in (1, 2):
            run = HH_RUNS[k]
            st = Strip(len(run), y=-1.45, step=0.94, r=0.38, x_left=-6.35 if k == 2 else -2.6)
            coins, gs = [], []
            for j, c in enumerate(run, 1):
                g = self.gambler_at(st, j, h=0.85, size=42, dy=1.08)
                f = st.coin(c, j)
                gs.append(g)
                coins.append(f)
                self.add(g, f)
                anims = []
                for i, gg in enumerate(gs, 1):
                    hist = money(run[:j], "HH", i)
                    now = hist[-1]
                    if now != gg.amount:
                        anims.append(self.set_money(gg, now))
                self.play(FadeIn(f, scale=1.2), *anims, run_time=0.2)
            assert [g.amount for g in gs if g.amount] == [4, 2]
            self.play(FadeIn(rows[k], shift=LEFT * 0.2), run_time=0.3)
            if k == 1:
                self.play(*[FadeOut(m) for m in (*coins, *gs)], run_time=0.2)
        self.until_phrase("երկար խաղերում ստանում է ավելին")
        self.play(Circumscribe(rows[2], color=INK, buff=0.1), run_time=0.9)
        self.until_phrase("գումար ունի միայն այն խաղացողը")
        rings = VGroup(*[window_round(gs[i], buff=0.07) for i in (8, 9)])
        self.play(Create(rings), run_time=0.5)
        self.until_phrase("շահել է բոլոր խաղադրույքները")
        zeros = VGroup(*gs[:8])
        self.play(shade(zeros, 0.6), run_time=0.5)
        self.until_phrase("Երկու նետում առաջ եկածը")
        b9 = Brace(VGroup(coins[8], coins[9]), DOWN, buff=0.1, color=INK)
        n9 = tex("4", 44).next_to(b9, DOWN, buff=0.08)
        self.play(FadeIn(b9), *pulse(gs[8], s=1.2), run_time=0.5)
        self.play(FadeIn(n9), run_time=0.3)
        self.until_phrase("Վերջին նետումից առաջ եկածը")
        b10 = Brace(coins[9], DOWN, buff=0.1, color=INK)
        n10 = tex("2", 44).next_to(b10, DOWN, buff=0.08)
        self.play(ReplacementTransform(b9, b10), FadeOut(n9), *pulse(gs[9], s=1.2), run_time=0.5)
        self.play(FadeIn(n10), run_time=0.3)
        self.until_phrase("Ավելի վաղ եկածներից յուրաքանչյուրը պարտվել է")
        hist = VGroup(tex("1", 38), tex(r"\to", 34, MUTED), tex("2", 38), tex(r"\to", 34, MUTED), tex("0", 38, RED))
        hist.arrange(RIGHT, buff=0.12).next_to(gs[4], UP, buff=0.18)
        five = gs[4].copy()
        for part in (five[0][0], five[0][1]):
            part.set_stroke(opacity=1).set_fill(opacity=1)
        five.money.set_opacity(1)
        self.play(FadeOut(VGroup(b10, n10)), FadeIn(five), FadeIn(hist), run_time=0.5)
        self.until_phrase("եթե նա երկու անգամ շահած լիներ")
        gh = ghost("H", 0.38).next_to(coins[5], DOWN, buff=0.16)
        dash = DashedVMobject(window_round(VGroup(coins[4].copy().match_y(gh), gh), color=MUTED, buff=0.07),
                              num_dashes=30)
        f5 = Coin("H", 0.38).match_y(gh).match_x(coins[4])
        self.play(FadeIn(f5), FadeIn(gh), Create(dash), run_time=0.6)
        self.until_phrase("արդեն կանգ կառներ")
        x = cross_on(VGroup(f5, gh))
        self.play(Create(x), run_time=0.5)
        self.finish_beat()
        self.ledger = VGroup(self.l_head, *rows)
        self.ten = VGroup(*coins, *gs, rings, five, hist, gh, dash, f5, x)


    def b_casino_fair(self):
        self.beat("casino_fair")
        pat = VGroup(self.c_frame, self.c_pat)
        self.play(FadeOut(self.ten), pat.animate.move_to([-1.0, 2.4, 0]), run_time=0.5)
        self.until_phrase("Ամեն խաղադրույք արդար է")
        self.play(self.fb.animate.scale(1.5).move_to([-4.5, 0.85, 0]), run_time=0.6)
        self.until_phrase("ոչինչ չի շահում և ոչինչ չի կորցնում")
        zero = tex(r"\tfrac12\cdot(+1)+\tfrac12\cdot(-1)=0", 40).move_to([-4.3, -0.7, 0])
        self.play(FadeIn(zero, shift=UP * 0.2), run_time=0.5)
        self.until_phrase("բոլոր խաղադրույքները միասին")
        many = VGroup(*[self.fair_bet(0.36) for _ in range(4)], tex(r"\cdots", 44)).arrange(RIGHT, buff=0.22)
        many.move_to([3.2, 1.95, 0])
        br = Brace(many, DOWN, buff=0.1, color=MUTED)
        tog = tag("միասին՝ միջինում 0", 26).next_to(br, DOWN, buff=0.1)
        self.play(LaggedStart(*[FadeIn(m) for m in many], lag_ratio=0.25), run_time=0.9)
        self.play(FadeIn(br), FadeIn(tog), run_time=0.4)

        cx, top_y, half = -2.3, -1.45, 1.9

        def scales(a):
            """The casino's till as a balance, tilted by a (positive: the left pan is higher)."""
            p = np.array([cx, top_y, 0])
            d = np.array([np.cos(a), -np.sin(a), 0]) * half
            g = VGroup(Line(p, [cx, -3.3, 0], color=MUTED, stroke_width=6),
                       Line([cx - 0.5, -3.3, 0], [cx + 0.5, -3.3, 0], color=MUTED, stroke_width=6),
                       Line(p - d, p + d, color=INK, stroke_width=6))
            for e in (p - d, p + d):
                g.add(Line(e, e + DOWN * 1.15 + LEFT * 0.85, color=MUTED, stroke_width=2.5),
                      Line(e, e + DOWN * 1.15 + RIGHT * 0.85, color=MUTED, stroke_width=2.5),
                      Line(e + DOWN * 1.15 + LEFT * 0.95, e + DOWN * 1.15 + RIGHT * 0.95, color=INK, stroke_width=5))
            return g

        self.until_phrase("ստանում է ճիշտ այնքան, որքան վճարում է")
        bal = scales(0.0)
        lab_l = tag("ստանում է", 24, MUTED).move_to([cx - half - 1.85, -2.2, 0])      # beside the pans
        lab_r = tag("վճարում է", 24, MUTED).move_to([cx + half + 1.85, -2.2, 0])
        self.play(FadeIn(bal), FadeIn(lab_l), FadeIn(lab_r), run_time=0.4)
        rows = self.ledger[1:]
        for k, a in enumerate((0.13, 0.16, -0.16)):
            self.play(Transform(bal, scales(a)), *pulse(rows[k], s=1.12), run_time=0.42)
        self.play(Transform(bal, scales(0.0)), run_time=0.4)
        self.until_phrase("Այն վճարում է վեց")
        six = tex("6", 54).move_to([cx + half, -3.1, 0])
        self.play(FadeIn(six, shift=DOWN * 0.3), run_time=0.4)
        self.until_phrase("մեկ դրամ ամեն նետումի համար")
        cnt = VGroup(tag("նետումների", 24), tag("քանակը", 24)).arrange(DOWN, buff=0.06)     # two lines, clear of the stand
        cnt.move_to([cx - half, -3.15, 0])
        self.play(FadeIn(cnt, shift=DOWN * 0.3), run_time=0.4)
        self.until_phrase("նետումների միջին քանակը վեց է")
        res = VGroup(tag("նետումների միջին քանակը", 25), tex("=6", 46)).arrange(RIGHT, buff=0.18)
        resf = VGroup(window_round(res, buff=0.16), res)
        resf.move_to([6.75 - resf.width / 2, -2.8, 0])
        y4 = rows[2].get_center()[1] - 0.55
        sim = VGroup(tag("10 000 խաղ", 22, MUTED).move_to([3.55, y4, 0]),
                     tex(r"60\,427", 32, MUTED).move_to([5.2, y4, 0]), tex(r"60\,000", 32, MUTED).move_to([6.33, y4, 0]))
        self.play(FadeIn(resf), FadeIn(sim), run_time=0.6)
        self.until_phrase("մեկ նուրբ պայման")                      # the condition comes with the slip (R4, R10)
        later = tag("նուրբ պայմանը՝ ավելի ուշ", 24, MUTED)
        later.move_to([6.75 - later.width / 2, -3.5, 0])
        self.play(FadeIn(later), run_time=0.4)
        self.finish_beat()
        self.fair_bits = VGroup(self.fb, zero, many, br, tog, bal, lab_l, lab_r, six, cnt, resf, sim, later, self.ledger,
                                self.c_head, pat)

    # ---------- payouts of finished patterns

    def pay_card(self, end, bet, x, y, r=0.36, step=1.0, up=1, figures=True, total=True, k=1.0):
        """The last flips `end` with one gambler per flip who bets on `bet`, and what each holds at the end. Returns
        (coins, gamblers, total). up=-1 puts the gamblers under the flips; k enlarges the whole card."""
        n = len(end)
        hold = [money(end, bet, j)[-1] for j in range(1, n + 1)]
        coins = VGroup(*[Coin(c, r * k).move_to([x + (i - (n - 1) / 2) * step * k, y, 0]) for i, c in enumerate(end)])
        gs = VGroup()
        for c, m in zip(coins, hold):
            g = Gambler(m, h=0.78 * k, size=42 * k) if figures else tex(str(m), 42 * k, RED if m == 0 else INK)
            g.move_to(c.get_center() + UP * up * (1.05 if figures else 0.68) * k)
            gs.add(g)
        left_in = [str(m) for m in hold if m]
        s = "+".join(left_in) + (f"={sum(hold)}" if len(left_in) > 1 else "")
        t = tex(("=" if len(left_in) == 1 else "") + s, 44 * k) if total else VGroup()
        t.next_to(coins, RIGHT, buff=0.35 * k)
        return coins, gs, t

    def copies(self, coins, s, y0=0.72, dy=0.55, r=0.25, link=0.06, k=1.0):
        """Copies of pattern s slid under its own coins by 1, 2, ... places. Where the end of the pattern is also its
        beginning the matching coins are framed; a copy without a match is dim. Returns (copies, links)."""
        n, xs = len(s), [c.get_center()[0] for c in coins]
        step = xs[1] - xs[0]
        out, links = VGroup(), VGroup()
        for j in range(1, n):
            y = coins[0].get_center()[1] - (y0 + dy * (j - 1)) * k
            row = VGroup(*[Coin(c, r * k).move_to([xs[0] + (j + i) * step, y, 0]) for i, c in enumerate(s)])
            ok = s[j:] == s[:n - j]
            for i, c in enumerate(row):
                if not ok or j + i >= n:
                    c.fade(0.72)
            out.add(row)
            if ok:
                links.add(window_round(VGroup(*row[:n - j]), buff=link, width=4))
        return out, links

    def b_casino_ht(self):
        self.beat("casino_ht")
        k, y = 1.45, -0.5                                          # large here (R23); casino_rule moves them up
        hh_c, hh_g, hh_t = self.pay_card("HH", "HH", 1.8, y, k=k)
        ht_c, ht_g, ht_t = self.pay_card("HT", "HT", -4.4, y, k=k)
        for g in ht_g:
            g.keep_money(g.money_to(1))
        self.play(FadeOut(self.fair_bits), run_time=0.4)
        self.play(FadeIn(VGroup(hh_c, hh_g, hh_t)), FadeIn(ht_c), FadeIn(ht_g), run_time=0.5)
        self.until_phrase("երկու նետում առաջ եկած խաղացողն ունի չորս")
        self.play(self.set_money(ht_g[0], 2), run_time=0.35)
        self.play(self.set_money(ht_g[0], 4), run_time=0.35)
        self.until_phrase("դրել էր ղուշի վրա և տեսավ գիր")
        b = self.bet_coin(ht_g[1], "H")
        self.play(FadeIn(b, scale=1.3), run_time=0.35)
        self.play(FadeOut(b), self.set_money(ht_g[1], 0), run_time=0.4)
        self.until_phrase("Վճարը չորս է")
        self.play(FadeIn(ht_t, shift=LEFT * 0.2), run_time=0.4)
        self.until_phrase("միջին սպասումը չորս է")
        w1, w2 = [tag("միջին սպասումը", 28, MUTED).next_to(t, UP, buff=0.3, aligned_edge=LEFT)
                  for t in (ht_t, hh_t)]
        self.play(FadeIn(w1), FadeIn(w2), *pulse(ht_t, hh_t, s=1.2), run_time=0.6)
        self.finish_beat()
        self.ht_pay, self.hh_pay = VGroup(ht_c, ht_g, ht_t, w1), VGroup(hh_c, hh_g, hh_t, w2)
        self.pay_at = (k, y)

    def b_casino_rule(self):
        self.beat("casino_rule")
        k, y = self.pay_at
        self.play(*[m.animate.scale(1 / k, about_point=np.array([x, y, 0])).shift([dx, 0.75 - y, 0])
                    for m, x, dx in ((self.ht_pay, -4.4, 0.3), (self.hh_pay, 1.8, 0.8))], run_time=0.6)
        self.until_phrase("վերջին նետումները նաև նրա առաջին նետումներն են")
        hh_c = self.hh_pay[0]
        c1, _ = self.copies(self.ht_pay[0], "HT")
        c2, _ = self.copies(hh_c, "HH")
        self.play(FadeIn(c1, shift=RIGHT * 1.0), FadeIn(c2, shift=RIGHT * 1.0), run_time=0.8)
        link = window_round(VGroup(hh_c[1], c2[0][0]), buff=0.07, width=4)
        self.play(Create(link), *pulse(self.hh_pay[1][1], s=1.2), run_time=0.7)
        self.until_phrase("մի խաղացող դեռ գումար ունի")
        cols, y1, y2 = [0.9, 2.1, 3.3], -0.62, -1.08
        t1 = tag("համընկնող նետումներ", 24, MUTED)
        t2 = tag("դրամ", 24, MUTED)
        for t, yy in ((t1, y1), (t2, y2)):
            t.move_to([0.2 - t.width / 2, yy, 0])
        line = Line([-3.3, (y1 + y2) / 2, 0], [3.8, (y1 + y2) / 2, 0], color=MUTED, stroke_width=2)
        self.play(FadeIn(t1), FadeIn(t2), Create(line), run_time=0.4)
        cells = [VGroup(tex(a, 40).move_to([x, y1, 0]), tex(b, 40).move_to([x, y2, 0]))
                 for x, a, b in zip(cols, "123", "248")]
        self.until_phrase("երկու դրամ, եթե համընկնում է մեկ նետում")
        self.play(FadeIn(cells[0], scale=1.3), run_time=0.4)
        self.until_phrase("չորս, եթե երկուսը")
        self.play(FadeIn(cells[1], scale=1.3), run_time=0.4)
        self.until_phrase("ութ, եթե երեքը")
        self.play(FadeIn(cells[2], scale=1.3), run_time=0.4)
        for phrase_first, s, x in ((True, "HTH", -4.1), (False, "HHH", 2.2)):
            if phrase_first:
                self.until_phrase("Ղուշ, գիր, ղուշը վճարում է")
            else:
                self.until_phrase("Երեք ղուշը՝")
            c, g, t = self.pay_card(s, s, x, -2.38, r=0.3, step=0.9, figures=False)
            cp, lk = self.copies(c, s, y0=0.58, dy=0.5, r=0.19, link=0.035)
            self.play(FadeIn(c), run_time=0.3)
            self.play(LaggedStart(*[FadeIn(m, scale=1.3) for m in g], lag_ratio=0.4), FadeIn(cp), run_time=0.7)
            if phrase_first:
                self.until_phrase("ութ գումարած երկու՝ տասը")
            else:
                self.until_phrase("տասնչորս")
            self.play(FadeIn(t, shift=LEFT * 0.2), *[Create(m) for m in lk], run_time=0.5)
        self.finish_beat()

    def b_casino_all(self):
        """All eight three-flip waits, read off the payouts (moved here from `clumps`, R7)."""
        self.beat("casino_all")
        self.fade_all(keep=[self.head], run_time=0.4)
        xs, ax_x, base, sc = [-4.45 + 1.45 * k for k in range(8)], -5.4, -2.7, 4.2 / 16
        axis = Line([ax_x, base, 0], [6.45, base, 0], color=MUTED, stroke_width=2.5)
        yax = Line([ax_x, base, 0], [ax_x, base + 16 * sc + 0.1, 0], color=MUTED, stroke_width=2.5)
        tk = VGroup()
        for v in (0, 4, 8, 12, 16):
            yy = base + v * sc
            tk.add(Line([ax_x - 0.1, yy, 0], [ax_x, yy, 0], color=MUTED, stroke_width=2.5),
                   tex(str(v), 30, MUTED).next_to([ax_x - 0.1, yy, 0], LEFT, buff=0.1))
        name = tag("միջինում քանի՞ նետում ենք սպասում", 24, MUTED)
        name.move_to([-6.2 + name.width / 2, base + 16 * sc + 0.5, 0])
        pats = [pattern(p, 0.19, 0.05).move_to([x, base - 0.38, 0]) for p, x in zip(ALL3, xs)]
        waits = [sum(money(p, p, j)[-1] for j in (1, 2, 3)) for p in ALL3]
        assert waits == [14, 8, 10, 8, 8, 10, 8, 14]
        bars = [Rectangle(width=0.8, height=w * sc, stroke_width=0).set_fill(MUTED, 1)
                .move_to([x, base + w * sc / 2, 0]) for w, x in zip(waits, xs)]
        labs = [tex(str(w), 40).next_to(b, UP, buff=0.1) for w, b in zip(waits, bars)]
        self.play(Create(axis), Create(yax), FadeIn(tk), FadeIn(name), *[FadeIn(p) for p in pats], run_time=0.6)

        def grow(v):
            return [a for w, b, lab in zip(waits, bars, labs) if w == v for a in (GrowFromBottom(b), FadeIn(lab))]

        self.until_phrase("վճարը միշտ ութ է")
        self.play(*grow(8), run_time=0.7)
        self.until_phrase("տասնչորս")
        self.play(*grow(14), run_time=0.6)
        self.until_phrase("տասը և ութ")
        self.play(*grow(10), run_time=0.6)
        self.until_phrase("ոչ մի նոր հավասարում պետք չեղավ")
        self.play(*pulse(*labs, s=1.3), run_time=0.8)
        self.finish_beat()
        self.fade_all(keep=[self.head], run_time=0.5)

    # ---------- the race again: two teams

    def b_back(self):
        self.beat("back")
        you, me = NameCard("Դուք").move_to(CARD_YOU), NameCard("Ես").move_to(CARD_ME)
        self.you, self.me = you, me
        self.play(FadeIn(you, shift=DOWN * 0.2), FadeIn(me, shift=DOWN * 0.2), run_time=0.5)
        k = 1.2
        where = {"HHT": (-4.3, -0.75), "THH": (2.6, -0.75)}
        parts = {}
        for s, (x, y) in where.items():
            c, g, t = self.pay_card(s, s, x, y, k=k)
            cp, lk = self.copies(c, s, k=k)
            assert len(lk) == 0 and [m.amount for m in g] == [8, 0, 0]
            parts[s] = (c, g, t, cp)
        big = {s: pattern(s, 0.6, 0.15).move_to([x, -0.4, 0]) for s, x in (("HHT", -3.3), ("THH", 3.3))}
        colon = tex(":", 90).move_to([0, -0.4, 0])
        self.until_phrase("ձեր ղուշ, ղուշ, գիրն")
        self.yc = you.coins_for("HHT")
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.25, scale=1.3) for c in self.yc], lag_ratio=0.5),
                  FadeIn(big["HHT"], shift=RIGHT * 0.4), run_time=0.7)
        self.until_phrase("իմ գիր, ղուշ, ղուշի")
        self.mc = me.coins_for("THH")
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.25, scale=1.3) for c in self.mc], lag_ratio=0.5),
                  FadeIn(big["THH"], shift=LEFT * 0.4), FadeIn(colon), run_time=0.7)
        self.until_phrase("Ոչ մեկի վերջը սկիզբ չէ")
        self.play(FadeOut(colon), *[ReplacementTransform(big[s], parts[s][0]) for s in big], run_time=0.5)
        self.play(*[FadeIn(p[1]) for p in parts.values()], *[FadeIn(p[3], shift=RIGHT * 1.0) for p in parts.values()],
                  run_time=0.7)
        self.until_phrase("երկուսին էլ միջինում սպասում ենք ութ նետում")
        ws = VGroup(*[tag("սպասում ենք 8 նետում", 28).move_to([x, -3.2, 0]) for x, _ in where.values()])
        self.play(*[FadeIn(p[2], shift=LEFT * 0.2) for p in parts.values()], FadeIn(ws), run_time=0.6)
        self.until_phrase("Նույն հավանականություն, նույն սպասում")
        fr = VGroup(tex(r"\tfrac18", 44).move_to(FRAC_YOU), tex(r"\tfrac18", 44).move_to(FRAC_ME))
        eq = tex("=", 60).move_to([0, 2.35, 0])
        self.play(FadeIn(fr), FadeIn(eq), run_time=0.5)
        self.until_phrase("չորս խաղից երեքում")
        s13 = tex("1:3", 64).move_to(eq)
        self.play(FadeOut(eq), FadeIn(s13, scale=1.4), run_time=0.4)
        self.play(soft_wiggle(s13, 1.3), run_time=0.8)
        self.finish_beat()
        self.back_bits = VGroup(*[m for p in parts.values() for m in p], ws, fr, s13)

    def b_teams(self):
        self.beat("teams")
        g4 = GAMES[3]
        st = Strip(5, y=-0.35, step=1.5, r=0.42, x_left=-2.75)
        slots = [empty_slot(0.42).move_to(st.pos(i)) for i in range(1, 6)]
        you, me = VGroup(self.you, self.yc), VGroup(self.me, self.mc)
        self.play(FadeOut(self.back_bits), run_time=0.35)
        self.play(you.animate.scale(0.88).move_to([-5.6, 1.05, 0]), me.animate.scale(0.88).move_to([-5.6, -1.8, 0]),
                  *[FadeIn(s) for s in slots], run_time=0.6)

        def walk_in(j):
            a = Gambler(1, h=0.92, size=46).move_to(st.pos(j) + UP * 1.3)
            b = Gambler(1, h=0.92, size=46).move_to(st.pos(j) + DOWN * 1.35)
            return a, b

        self.until_phrase("երկու թիմ")
        yours, mine = [], []
        a, b = walk_in(1)
        yours.append(a)
        mine.append(b)
        self.play(FadeIn(a, shift=RIGHT * 1.0), FadeIn(b, shift=RIGHT * 1.0), run_time=0.5)
        self.until_phrase("ամեն նետումից առաջ յուրաքանչյուրից մեկ նոր խաղացող")
        nt = tag("ամեն նետումից առաջ՝ մեկական նոր խաղացող", 24, MUTED).move_to([-0.4, 2.45, 0])
        self.play(FadeIn(nt), *pulse(a, b, s=1.15), run_time=0.7)
        self.until_phrase("Ձեր թիմը դնում է ձեր հաջորդականության վրա")
        ba, bb = self.bet_coin(a, "H"), self.bet_coin(b, "T")
        self.play(FadeIn(ba, scale=1.3), *pulse(self.yc, s=1.12), run_time=0.6)
        self.until_phrase("իմը՝ իմի")
        self.play(FadeIn(bb, scale=1.3), *pulse(self.mc, s=1.12), run_time=0.6)
        self.until_phrase("Երկուսն էլ վճարում են նույնքան")
        cs = []
        for y in (0.95, -1.7):
            n = VGroup(tag("դրել է", 24, MUTED), tex("1", 50)).arrange(DOWN, buff=0.12).move_to([5.5, y, 0])
            cs.append(n)
        self.play(FadeIn(cs[0]), FadeIn(cs[1]), FadeOut(ba), FadeOut(bb), run_time=0.3)
        coins = []
        for j, c in enumerate(g4, 1):
            anims = []
            if j > 1:
                a, b = walk_in(j)
                yours.append(a)
                mine.append(b)
                self.play(FadeIn(a, shift=RIGHT * 0.6), FadeIn(b, shift=RIGHT * 0.6),
                          *[Transform(n[1], tex(str(j), 50).move_to(n[1])) for n in cs], run_time=0.2)
            f = st.coin(c, j)
            coins.append(f)
            for team, pat in ((yours, "HHT"), (mine, "THH")):
                for i, g in enumerate(team, 1):
                    now = money(g4[:j], pat, i)[-1]
                    if now != g.amount:
                        anims.append(self.set_money(g, now))
            self.play(FadeIn(f, scale=1.3), FadeOut(slots[j - 1]), *anims, run_time=0.3)
        assert [g.amount for g in yours] == [0, 0, 0, 4, 2] and [g.amount for g in mine] == [0, 0, 8, 0, 0]
        self.until_phrase("ամեն խաղադրույք արդար է")
        fb = self.fair_bet(0.55).move_to([5.6, 2.45, 0])
        self.play(FadeIn(fb), run_time=0.4)
        self.until_phrase("երկու թիմն էլ տանում են նույնքան")
        ln = tag("միջինում՝ Ձեր թիմի վերցրածը = իմ թիմի վերցրածը", 28)
        self.avg = VGroup(window_round(ln, buff=0.16), ln).move_to([0, -3.35, 0])
        self.play(FadeIn(self.avg, shift=UP * 0.2), run_time=0.5)
        self.finish_beat()
        self.team_bits = VGroup(you, me, nt, *cs, *coins, *yours, *mine, fb)

    def side_label(self, name, s, x, y):
        return VGroup(tag(name, 24), pattern(s, 0.17, 0.05)).arrange(DOWN, buff=0.1).move_to([x, y, 0])

    def b_teams_pay(self):
        self.beat("teams_pay")
        yu, ym, yf = 1.0, -1.35, -0.12
        self.play(FadeOut(self.team_bits), run_time=0.5)
        mid = DashedLine([0, 2.5, 0], [0, -2.65, 0], color=MUTED, stroke_width=2)
        end = {}
        for s, x, cap in (("HHT", -3.75, "ավարտում է Ձերը"), ("THH", 3.15, "ավարտում է իմը")):
            yc, yg, yt = self.pay_card(s, "HHT", x, yf)
            _, mg, mt = self.pay_card(s, "THH", x, yf, up=-1)
            yt.set_y(yu)
            mt.set_y(ym)
            end[s] = dict(cap=tag(cap, 28).move_to([x, 2.5, 0]), coins=yc, yg=yg, yt=yt, mg=mg, mt=mt,
                          yl=self.side_label("դուք", "HHT", x - 2.45, yu), ml=self.side_label("ես", "THH", x - 2.45, ym))
        a, b = end["HHT"], end["THH"]
        self.until_phrase("Եթե խաղն ավարտում է ձեր հաջորդականությունը")
        self.play(FadeIn(a["cap"]), FadeIn(a["coins"]), FadeIn(a["yl"]), FadeIn(a["ml"]), Create(mid), run_time=0.6)
        self.until_phrase("ձեր թիմն ունի ութ, իսկ իմը՝ երկու")
        self.play(LaggedStart(*[FadeIn(g) for g in a["yg"]], lag_ratio=0.2), FadeIn(a["yt"]), run_time=0.6)
        self.until_phrase("իսկ իմը՝ երկու")
        self.play(LaggedStart(*[FadeIn(g) for g in a["mg"]], lag_ratio=0.2), FadeIn(a["mt"]), run_time=0.6)
        self.until_phrase("իմ վերջին խաղացողը դրել էր գիրի վրա")
        bet = self.bet_coin(a["mg"][2], "T")
        self.play(FadeIn(bet, scale=1.3), *pulse(a["mg"][2], s=1.25), run_time=0.7)
        self.play(FadeOut(bet), run_time=0.3)
        self.until_phrase("Եթե խաղն ավարտում է իմ հաջորդականությունը")
        self.play(FadeIn(b["cap"]), FadeIn(b["coins"]), FadeIn(b["yl"]), FadeIn(b["ml"]), run_time=0.6)
        self.until_phrase("իմ թիմն ունի ութ")
        self.play(LaggedStart(*[FadeIn(g) for g in b["mg"]], lag_ratio=0.2), FadeIn(b["mt"]), run_time=0.6)
        self.until_phrase("ձերն էլ դատարկաձեռն չէ")
        self.play(LaggedStart(*[FadeIn(g) for g in b["yg"]], lag_ratio=0.2), run_time=0.6)
        self.until_phrase("վերջին երկու նետումը՝ ղուշ, ղուշ")
        w = window_round(VGroup(b["coins"][1], b["coins"][2]), buff=0.08)
        self.play(Create(w), run_time=0.5)
        self.until_phrase("ձեր հաջորդականության սկիզբն է")
        w2 = window_round(VGroup(*b["yl"][1][:2]), buff=0.02, width=3)
        self.play(Create(w2), run_time=0.5)
        self.until_phrase("չորս գումարած երկու՝ վեց")
        self.play(FadeIn(b["yt"], shift=LEFT * 0.2), run_time=0.5)
        self.finish_beat()
        self.end, self.mid, self.hh_w = end, mid, VGroup(w, w2)

    def b_teams_solve(self):
        self.beat("teams_solve")
        y = -2.45

        def lead(name, s, x):
            return VGroup(tag(name, 26), tex(s, 44)).arrange(RIGHT, buff=0.2).move_to([x, y, 0])

        self.until_phrase("ձեր թիմն իմից առաջ է վեց դրամով")
        d1 = lead("Ձերն առաջ է՝", "8-2=6", -3.75)
        self.play(FadeIn(d1, shift=UP * 0.2), run_time=0.5)
        self.until_phrase("իմն առաջ է ընդամենը երկուսով")
        d2 = lead("իմն առաջ է՝", "8-6=2", 3.15)
        self.play(FadeIn(d2, shift=UP * 0.2), run_time=0.5)
        self.until_phrase("Միջինում ոչ մի թիմ առաջ չէ")
        yb = -3.35
        leg = tag("p՝ Ձեր հավանականությունը", 22, MUTED)
        leg.move_to([-6.7 + leg.width / 2, yb, 0])
        e1 = tex(r"6\cdot p=2\cdot(1-p)", 42)
        e1.next_to(leg, RIGHT, buff=0.4)
        self.play(FadeOut(self.avg), FadeIn(leg), FadeIn(e1), run_time=0.6)
        self.until_phrase("երեք անգամ ավելի հաճախ")
        e2 = tex(r"1-p=3p", 42).next_to(e1, RIGHT, buff=0.55)
        self.play(FadeIn(e2, shift=LEFT * 0.2), run_time=0.5)
        self.until_phrase("երեք քառորդ ընդդեմ մեկ քառորդի")
        e3 = tex(r"p=\tfrac14", 46).next_to(e2, RIGHT, buff=0.6)
        f3 = window_round(e3, buff=0.1)
        self.play(FadeIn(e3), Create(f3), run_time=0.5)
        self.until_phrase("ճիշտ ինչպես ապացուցեցինք")
        was = VGroup(pattern("HH", 0.19, 0.05), check_mark(36)).arrange(RIGHT, buff=0.12).move_to([6.2, yb, 0])
        self.play(FadeIn(was, scale=1.4), run_time=0.5)
        self.finish_beat()
        self.d1, self.d2 = d1, d2
        self.solve_bits = VGroup(leg, e1, e2, e3, f3, was)

    def disc(self, mark, r=0.36):
        """A numbered coin of any pattern: '1', '2', '3' = your flips, '-2' = the opposite of your second."""
        if mark == "-2":
            return VGroup(FaceDown(r, mark=""), tex(r"\overline{2}", r * 110))
        return FaceDown(r, mark=mark)

    def stand(self, name, sign, value, x, y):
        """One line of the general proof: whose team, and what it holds at least / at most."""
        t = VGroup(tag(name, 28), tex(sign + value, 50)).arrange(RIGHT, buff=0.25)
        return t.move_to([x + t.width / 2, y, 0])

    def b_teams_any(self):
        """The recipe beats every pick: my lead is at most 4 (R2)."""
        self.beat("teams_any")
        self.fade_all(keep=[self.head], run_time=0.5)
        step, y1, y2 = 0.95, 1.35, 0.25
        xl = -4.7
        yours = [self.disc(m).move_to([xl + (k + 1) * step, y1, 0]) for k, m in enumerate(("1", "2", "3"))]
        mine = [self.disc(m).move_to([xl + k * step, y2, 0]) for k, m in enumerate(("-2", "1", "2"))]
        names = VGroup(tag("Դուք", 28).move_to([-6.2, y1, 0]), tag("Ես", 28).move_to([-6.2, y2, 0]))
        self.play(FadeIn(names[0]), LaggedStart(*[FadeIn(d, scale=1.3) for d in yours], lag_ratio=0.3), run_time=0.7)
        self.until_phrase("կանոնը հաղթում է ցանկացած ընտրության դեմ")
        self.play(FadeIn(names[1]), LaggedStart(*[FadeIn(d, scale=1.3) for d in mine], lag_ratio=0.3), run_time=0.7)
        self.until_phrase("Երբ հաղթում եմ ես")
        cap = tag("հաղթում եմ ես", 28).move_to([-3.4, 2.5, 0])
        win = window_round(VGroup(*mine), buff=0.1)
        self.play(FadeIn(cap), Create(win), run_time=0.5)
        self.until_phrase("իմ վերջին երկու նետումը ձեր առաջին երկուսն են")
        band = RoundedRectangle(corner_radius=0.2, width=step + 1.0, height=y1 - y2 + 1.0, stroke_width=0)
        band.set_fill(INK, 0.14).move_to([xl + 1.5 * step, (y1 + y2) / 2, 0]).set_z_index(-1)
        self.play(FadeIn(band), shade(yours[2], 0.65), run_time=0.6)
        self.until_phrase("ձեր թիմն ունի առնվազն չորս դրամ")
        l1 = self.stand("Ձեր թիմը", r"\ge ", "4", -6.4, -1.3)
        self.play(FadeIn(l1, shift=RIGHT * 0.2), run_time=0.5)
        self.until_phrase("Իմ թիմն ունի ճիշտ ութ")
        l2 = self.stand("իմ թիմը", "=", "8", -6.4, -2.0)
        self.play(FadeIn(l2, shift=RIGHT * 0.2), run_time=0.5)
        self.until_phrase("իմ վերջը երբեք իմ սկիզբը չէ")
        p, q = mine[0].get_bottom() + DOWN * 0.16, mine[2].get_bottom() + DOWN * 0.16
        arc = ArcBetweenPoints(p, q, angle=0.9, color=INK, stroke_width=4)
        ne = tex(r"\ne", 40).next_to(arc, DOWN, buff=0.06)
        self.play(Create(arc), FadeIn(ne), run_time=0.6)
        self.until_phrase("ես առաջ եմ ամենաշատը չորսով")
        l3 = self.stand("առաջ եմ", r"\le ", "4", -3.0, -1.65)
        f3 = window_round(l3, buff=0.16)
        self.play(FadeIn(l3, scale=1.2), Create(f3), run_time=0.6)
        self.finish_beat()
        self.my_lead = VGroup(l3, f3)

    def b_teams_front(self):
        """... and your lead is at least 6: my first flip keeps your end from being my beginning."""
        self.beat("teams_front")
        step, y1, y2 = 0.95, 1.35, 0.25
        xr = 2.2
        mid = DashedLine([0.05, 2.6, 0], [0.05, -2.5, 0], color=MUTED, stroke_width=2)
        yours = [self.disc(m).move_to([xr + k * step, y1, 0]) for k, m in enumerate(("1", "2", "3"))]
        mine = [self.disc(m).move_to([xr + (k + 1) * step, y2, 0]) for k, m in enumerate(("-2", "1", "2"))]
        names = VGroup(tag("Դուք", 28).move_to([1.05, y1, 0]), tag("Ես", 28).move_to([1.05, y2, 0]))
        cap = tag("հաղթում եք Դուք", 28).move_to([3.7, 2.5, 0])
        win = window_round(VGroup(*yours), buff=0.1)
        self.play(Create(mid), FadeIn(cap), FadeIn(names[0]), *[FadeIn(d) for d in yours], Create(win), run_time=0.7)
        self.until_phrase("ձեր թիմն ունի առնվազն ութ դրամ")
        l1 = self.stand("Ձեր թիմը", r"\ge ", "8", 0.6, -1.3)
        self.play(FadeIn(l1, shift=RIGHT * 0.2), run_time=0.5)
        self.until_phrase("Իսկ ի՞մը")
        self.play(FadeIn(names[1]), LaggedStart(*[FadeIn(d, shift=RIGHT * 0.5) for d in mine], lag_ratio=0.2), run_time=0.7)
        self.until_phrase("իմ առաջին նետումը ձեր երկրորդի հակառակը")
        red = SurroundingRectangle(VGroup(yours[1], mine[0]), color=RED, buff=0.08, corner_radius=0.12, stroke_width=5)
        self.allow_overlap(red)                                    # it joins two discs inside the window on purpose
        self.play(Create(red), *pulse(yours[1], mine[0], s=1.2), run_time=0.7)
        self.until_phrase("ձեր վերջին երկուսը չեն կարող իմ սկիզբը լինել")
        x = cross_on(VGroup(mine[0], mine[1]))
        self.allow_overlap(x)
        self.play(Create(x), shade(mine[2], 0.65), run_time=0.5)
        self.until_phrase("իմ թիմն ունի ամենաշատը երկու")
        l2 = self.stand("իմ թիմը", r"\le ", "2", 0.6, -2.0)
        self.play(FadeIn(l2, shift=RIGHT * 0.2), run_time=0.5)
        self.until_phrase("Դուք առաջ եք առնվազն վեցով")
        l3 = self.stand("առաջ եք", r"\ge ", "6", 4.0, -1.65)
        f3 = window_round(l3, buff=0.16)
        self.play(FadeIn(l3, scale=1.2), Create(f3), run_time=0.6)
        self.until_phrase("միջինում ոչ մի թիմ առաջ չէ")
        self.play(*pulse(VGroup(l3, f3), self.my_lead, s=1.12), run_time=0.8)
        self.until_phrase("ես պետք է ավելի հաճախ հաղթեմ")
        end = tag("ուրեմն ես ավելի հաճախ եմ հաղթում՝ ինչ էլ որ ընտրեք", 30).move_to([0, -3.2, 0])
        self.play(FadeIn(end, shift=UP * 0.2), run_time=0.6)
        self.finish_beat()

    def b_teams_table(self):
        """Both leads for all eight picks, and the odds of `table` read off them."""
        self.beat("teams_table")
        self.fade_all(keep=[self.head], run_time=0.4)

        def pay(end, bet):
            return sum(money(end, bet, j)[-1] for j in range(1, len(end) + 1))

        up = [pay(p, p) - pay(p, reply(p)) for p in ALL3]
        down = [pay(reply(p), reply(p)) - pay(reply(p), p) for p in ALL3]
        assert up == [14, 6, 8, 8, 8, 8, 6, 14] and down == [2, 2, 4, 4, 4, 4, 2, 2]
        chance = [race(reply(p), p) for p in ALL3]
        assert all(c.numerator * d == (c.denominator - c.numerator) * u for c, u, d in zip(chance, up, down))
        xs, base, sc, ax_x = [-3.55 + 1.4 * k for k in range(8)], -0.6, 0.155, -4.35
        picks = [pattern(p, 0.175, 0.04).move_to([x, 2.55, 0]) for p, x in zip(ALL3, xs)]
        axis = Line([ax_x, base, 0], [6.8, base, 0], color=MUTED, stroke_width=2.5)
        yax = Line([ax_x, base - 5 * sc, 0], [ax_x, base + 15 * sc, 0], color=MUTED, stroke_width=2.5)
        tk = VGroup()
        for v in (-5, 0, 5, 10, 15):
            yy = base + v * sc
            tk.add(Line([ax_x - 0.1, yy, 0], [ax_x, yy, 0], color=MUTED, stroke_width=2.5),
                   tex(str(abs(v)), 28, MUTED).next_to([ax_x - 0.1, yy, 0], LEFT, buff=0.08))
        unit = tag("դրամ", 22, MUTED).move_to([ax_x, base + 15 * sc + 0.3, 0])
        self.play(LaggedStart(*[FadeIn(p) for p in picks], lag_ratio=0.1), Create(axis), Create(yax), FadeIn(tk),
                  FadeIn(unit), run_time=0.8)
        ub = [Rectangle(width=0.75, height=v * sc, stroke_width=0).set_fill(INK, 0.9).move_to([x, base + v * sc / 2, 0])
              for v, x in zip(up, xs)]
        db = [Rectangle(width=0.75, height=v * sc, stroke_width=0).set_fill(MUTED, 1).move_to([x, base - v * sc / 2, 0])
              for v, x in zip(down, xs)]
        ul = [tex(str(v), 40).next_to(b, UP, buff=0.08) for v, b in zip(up, ub)]
        dl = [tex(str(v), 40).next_to(b, DOWN, buff=0.08) for v, b in zip(down, db)]

        def side(words, y):
            t = VGroup(*[tag(s, 26) for s in words]).arrange(DOWN, buff=0.08)
            return t.move_to([-5.95, y, 0])

        self.until_phrase("վերևում՝ որքանով եք առաջ դուք")
        n1 = side(("Դուք", "առաջ եք"), base + 1.1)
        self.play(FadeIn(n1), LaggedStart(*[a for b, m in zip(ub, ul) for a in (GrowFromBottom(b), FadeIn(m))],
                                          lag_ratio=0.05), run_time=1.0)
        self.until_phrase("ներքևում՝ որքանով եմ առաջ ես")
        n2 = side(("ես", "առաջ եմ"), base - 0.55)
        self.play(FadeIn(n2), LaggedStart(*[a for b, m in zip(db, dl) for a in (GrowFromTop(b), FadeIn(m))],
                                          lag_ratio=0.05), run_time=0.9)
        self.until_phrase("Վերևի թիվը միշտ ավելի մեծ է")
        self.play(LaggedStart(*pulse(*ul, s=1.35), lag_ratio=0.12), run_time=1.0)
        fr = [tex(rf"\tfrac{{{c.numerator}}}{{{c.denominator}}}", 50).move_to([x, -2.45, 0]) for c, x in zip(chance, xs)]
        n3 = side(("ես", "հաղթում եմ"), -2.45)
        for ks, first in (((0, 7), True), ((1, 6), False), ((2, 3, 4, 5), False)):
            if first:
                self.until_phrase("Տասնչորսն ընդդեմ երկուսի")
            elif ks == (1, 6):
                self.until_phrase("վեցն ընդդեմ երկուսի")
            else:
                self.until_phrase("ութն ընդդեմ չորսի")
            self.play(*([FadeIn(n3)] if first else []), *[FadeIn(fr[k], shift=UP * 0.2) for k in ks],
                      *pulse(*[ul[k] for k in ks], *[dl[k] for k in ks], s=1.35), run_time=0.8)
        self.until_phrase("հենց մեր աղյուսակի թվերն են")
        self.play(LaggedStart(*pulse(*fr, s=1.25), lag_ratio=0.1), run_time=0.9)
        self.until_phrase("Նույն երկարության ցանկացած երկու հաջորդականության համար")
        n = tag("նույն երկարության ցանկացած երկու հաջորդականություն", 26)
        c = tag("= Քոնուեյի կանոնը", 26)
        row = VGroup(n, c).arrange(RIGHT, buff=0.25).move_to([0, -3.35, 0])
        self.play(FadeIn(n), run_time=0.5)
        self.until_phrase("ինչ Քոնուեյի կանոնը")
        self.play(FadeIn(c), Create(window_round(row, buff=0.15)), run_time=0.5)
        self.finish_beat()

    # ---------- find the slip

    def b_slip_claim(self):
        """The doubling gambler: a real argument with a wrong step (R6), and the condition of `casino_fair` (R4)."""
        self.beat("slip_claim")
        self.until_phrase("Հիմա գտեք սխալը")
        head = tag("Գտեք սխալը", 34).move_to([-4.9, 2.5, 0])
        self.fade_all(keep=[self.head], run_time=0.4)
        self.play(FadeIn(head, shift=RIGHT * 0.3), run_time=0.3)
        xs, yf, ys, yt = (-1.9, 0.3, 2.5, 4.7), 1.45, 0.45, -0.45
        names = VGroup(*[tag(s, 28, MUTED) for s in ("նետումը", "դնում եմ", "ընդամենը")])
        for n, y in zip(names, (yf, ys, yt)):
            n.move_to([-6.3 + n.width / 2, y, 0])
        flips, stakes, totals = "TTTH", (1, 2, 4, 8), (-1, -3, -7, 1)
        run = 0
        for f, s, t in zip(flips, stakes, totals):
            run += s if f == "H" else -s
            assert run == t
        coins = [Coin(f, 0.42).move_to([x, yf, 0]) for f, x in zip(flips, xs)]
        st = [tex(str(s), 50).move_to([x, ys, 0]) for s, x in zip(stakes, xs)]
        tot = [tex(f"{t:+d}", 50, RED if t < 0 else INK).move_to([x, yt, 0]) for t, x in zip(totals, xs)]
        self.until_phrase("մեկ դրամ եմ դնում ղուշի վրա")
        bet = ghost("H", 0.42).move_to(coins[0])
        self.play(FadeIn(names[0]), FadeIn(names[1]), FadeIn(bet), FadeIn(st[0], scale=1.3), run_time=0.5)
        self.until_phrase("Եթե պարտվում եմ")
        self.play(FadeOut(bet), FadeIn(coins[0], scale=1.3), FadeIn(names[2]), FadeIn(tot[0]), run_time=0.5)
        self.until_phrase("կրկնապատկում եմ խաղադրույքը")
        self.play(FadeIn(st[1], scale=1.5), run_time=0.4)
        self.until_phrase("և այդպես՝ մինչև հաղթեմ")
        self.play(FadeIn(coins[1], scale=1.3), FadeIn(tot[1]), run_time=0.35)
        self.play(FadeIn(st[2], scale=1.3), run_time=0.25)
        self.play(FadeIn(coins[2], scale=1.3), FadeIn(tot[2]), run_time=0.35)
        self.play(FadeIn(st[3], scale=1.3), run_time=0.25)
        self.play(FadeIn(coins[3], scale=1.3), FadeIn(tot[3]), run_time=0.35)
        self.until_phrase("Վերջում միշտ մեկ դրամով առաջ եմ")
        w = window_round(tot[3], buff=0.16)
        self.play(Create(w), *pulse(tot[3], s=1.3), run_time=0.6)
        self.until_phrase("արդար կազինոյին կարելի է միշտ հաղթել")
        txt = tag("Արդար կազինոյին կարելի է միշտ հաղթել", 30)
        self.claim = VGroup(window_round(txt, width=3, buff=0.25), txt).move_to([-0.6, -1.75, 0])
        self.play(Create(self.claim[0]), FadeIn(txt), run_time=0.6)
        self.until_phrase("Որտե՞ղ է սխալը")
        q = tex("?", 100).next_to(self.claim, RIGHT, buff=0.4)
        self.play(FadeIn(q, scale=1.6), run_time=0.4)
        self.until_phrase("Դադար տվեք և մտածեք")
        stop = VGroup(pause_icon(INK), tag(" ".join(PAUSE), 28)).arrange(RIGHT, buff=0.3).move_to([-0.6, -3.05, 0])
        self.play(FadeIn(stop, shift=UP * 0.2), run_time=0.4)
        self.finish_beat()
        self.ring(stop, 5.0, color=INK)
        self.play(FadeOut(q), FadeOut(stop), run_time=0.3)
        self.slip_rows = VGroup(names, *coins, *st, *tot, w)

    def b_slip_why(self):
        self.beat("slip_why")
        self.until_phrase("«մինչև հաղթեմ» բառերի մեջ է")
        self.play(*pulse(self.slip_rows[5], self.slip_rows[6], self.slip_rows[7], self.slip_rows[8], s=1.3), run_time=0.7)
        self.until_phrase("անսահման շատ փող է պետք")
        self.play(FadeOut(self.slip_rows), self.claim.animate.move_to([0, 1.5, 0]), run_time=0.6)
        why = tag("«մինչև հաղթեմ»՝ անսահման շատ փող", 30).move_to([0, 0.4, 0])
        self.play(FadeIn(why, shift=UP * 0.2), run_time=0.4)
        self.until_phrase("ունեմ հազար քսաներեք դրամ")
        assert sum(2 ** i for i in range(10)) == 1023
        ten = tag("10 խաղադրույք՝", 28, MUTED)
        sm = tex(r"1+2+4+\cdots+512=1023", 46)
        VGroup(ten, sm).arrange(RIGHT, buff=0.35).move_to([0, -0.4, 0])
        self.play(FadeIn(sm), run_time=0.5)
        self.until_phrase("տասը խաղադրույքի")
        self.play(FadeIn(ten), run_time=0.4)

        def row(n, what, res, y, col=INK):
            a = VGroup(tex(n, 44), tag("փորձ", 28)).arrange(RIGHT, buff=0.2)
            a.move_to([-6.0 + a.width / 2, y, 0])
            r = tex(res, 46, col)
            r.move_to([6.0 - r.width / 2, y, 0])
            return VGroup(a, what.move_to([0, y, 0]), r)

        self.until_phrase("հազար քսանչորս փորձից մեկում")
        lost = row("1", pattern("T" * 10, 0.17, 0.05), "-1023", -1.4, RED)
        self.play(FadeIn(lost[0]), LaggedStart(*[FadeIn(c, scale=1.4) for c in lost[1]], lag_ratio=0.3), run_time=1.2)
        self.until_phrase("կորցնում ամբողջ հազար քսաներեք դրամը")
        self.play(FadeIn(lost[2], scale=1.3), run_time=0.4)
        self.until_phrase("Մնացած հազար քսաներեք փորձում")
        won = row("1023", VGroup(tag("ամեն մեկում՝", 26, MUTED), tex("+1", 44)).arrange(RIGHT, buff=0.2), "+1023", -2.2)
        self.play(FadeIn(won[0]), run_time=0.4)
        self.until_phrase("շահում եմ մեկական դրամ")
        self.play(FadeIn(won[1]), FadeIn(won[2], scale=1.3), run_time=0.5)
        self.until_phrase("Կորուստն ու շահույթը հավասար են")
        ln = Line([4.0, -2.6, 0], [6.2, -2.6, 0], color=MUTED, stroke_width=3)
        z = tex("0", 56).move_to([6.0 - 0.15, -3.05, 0])
        self.play(Create(ln), *pulse(lost[2], won[2], s=1.2), run_time=0.6)
        self.until_phrase("միջինում՝ ճիշտ զրո")
        self.play(FadeIn(z, scale=1.5), run_time=0.4)
        x = cross_on(self.claim, width=7)
        self.allow_overlap(x)
        self.play(Create(x), self.claim[0].animate.set_stroke(RED), run_time=0.6)
        self.finish_beat()

    def b_slip_cond(self):
        """When a fair game may be stopped at a moment that depends on the flips: both conditions (R4)."""
        self.beat("slip_cond")
        self.fade_all(keep=[self.head], run_time=0.4)
        hd = tag("Կանգ առնելիս միջինը մնում է 0, եթե", 30).move_to([0, 2.5, 0])
        self.play(FadeIn(hd), run_time=0.4)
        c1, c2, y1, y2 = 1.7, 5.0, 0.35, -1.35
        r1 = VGroup(tag("երկար խաղերը", 28), tag("հազվադեպ են", 28)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        r2 = VGroup(tag("մեկ նետումին դրվող", 28), tag("գումարը սահմանափակ է", 28)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        for r, y in ((r1, y1), (r2, y2)):
            r.move_to([-6.4 + r.width / 2, y, 0])
        heads = VGroup(tag("մեր կազինոն", 26, MUTED).move_to([c1, 1.55, 0]),
                       tag("կրկնապատկողը", 26, MUTED).move_to([c2, 1.55, 0]))
        lines = VGroup(Line([-6.4, 1.2, 0], [6.5, 1.2, 0], color=MUTED, stroke_width=2),
                       Line([-6.4, -0.5, 0], [6.5, -0.5, 0], color=MUTED, stroke_width=2))
        self.until_phrase("երկար խաղերը հազվադեպ են")
        self.play(FadeIn(r1, shift=RIGHT * 0.2), Create(lines[0]), run_time=0.5)
        self.until_phrase("մեկ նետումին դրվող գումարը սահմանափակ է")
        self.play(FadeIn(r2, shift=RIGHT * 0.2), Create(lines[1]), run_time=0.5)

        def ok(x, y):
            return check_mark(60).move_to([x, y + 0.2, 0])

        self.until_phrase("Մեր կազինոյում երկուսն էլ ճիշտ են")
        far = tag("m զույգից հետո՝", 22, MUTED)
        bound = tex(r"P\le\left(\tfrac34\right)^m", 32, MUTED)
        n1 = VGroup(far, bound).arrange(RIGHT, buff=0.12).move_to([c1, y1 - 0.42, 0])
        self.play(FadeIn(heads[0]), FadeIn(ok(c1, y1), scale=1.4), FadeIn(ok(c1, y2), scale=1.4), run_time=0.5)
        self.play(FadeIn(n1), run_time=0.4)
        self.until_phrase("ամենաշատը երեք դրամ է դրվում")
        n2 = VGroup(tex(r"2+1=3", 40), tag("դրամ", 24)).arrange(RIGHT, buff=0.15).move_to([c1, y2 - 0.42, 0])
        self.play(FadeIn(n2, scale=1.3), run_time=0.5)
        self.until_phrase("կրկնապատկվող խաղադրույքը սահման չունի")
        bad = tex(r"\times", 72, RED).move_to([c2, y2 + 0.2, 0])
        n3 = tex(r"1,\,2,\,4,\,8,\,\ldots", 40, RED).move_to([c2, y2 - 0.42, 0])
        self.play(FadeIn(heads[1]), FadeIn(ok(c2, y1), scale=1.4), FadeIn(bad, scale=1.4), FadeIn(n3), run_time=0.6)
        src = tag("ապացույցը՝ S.-Y. R. Li, Annals of Probability, 1980", 22, MUTED).move_to([0, -3.1, 0])
        self.play(FadeIn(src), run_time=0.4)
        self.finish_beat()

    # ---------- close

    def b_takeaway(self):
        self.beat("takeaway")
        ys = (1.75, 0.8, -0.15, -1.1)
        self.fade_all(keep=[self.head], run_time=0.4)
        hd = tag("Ամփոփենք", 30, MUTED).move_to([0, 2.72, 0])
        fr = RoundedRectangle(corner_radius=0.2, width=13.2, height=4.0, color=MUTED, stroke_width=3).move_to([0, 0.33, 0])
        self.allow_overlap(fr)                                     # the card's pictures sit inside its frame
        nums = VGroup(*[tex(f"{k}.", 40, MUTED).move_to([-6.2, y, 0]) for k, y in enumerate(ys, 1)])
        self.play(FadeIn(hd), Create(fr), FadeIn(nums), run_time=0.5)      # the four places are there from the start (R23)

        def row(text, y):
            t = tag(text, 27)
            return t.move_to([-5.85 + t.width / 2, y, 0])

        self.until_phrase("նույնքան հաճախ, բայց ոչ նույնքան շուտ")
        t1 = row("Նույնքան հաճախ, բայց ոչ նույնքան շուտ", ys[0])
        p1 = VGroup(pattern("HH", 0.25, 0.06), tex("6", 48), pattern("HT", 0.25, 0.06), tex("4", 48))
        p1.arrange(RIGHT, buff=0.25).move_to([4.6, ys[0], 0])
        self.play(FadeIn(t1), run_time=0.4)
        self.until_phrase("ավելի երկար ենք սպասում")
        self.play(FadeIn(p1, shift=LEFT * 0.2), run_time=0.5)
        self.until_phrase("Մրցավազքում որոշում է")
        t2 = row("Մրցավազքում որոշում է, թե որտեղ է վերջը նաև սկիզբ", ys[1])
        d = 0.36
        a = VGroup(*[Coin(c, 0.15).move_to([k * d, 0.17, 0]) for k, c in enumerate("THH")])
        b = VGroup(*[Coin(c, 0.15).move_to([(k + 1) * d, -0.17, 0]) for k, c in enumerate("HHT")])
        lap = VGroup(a, b, window_round(VGroup(a[1], a[2], b[0], b[1]), buff=0.04, width=3)).move_to([5.3, ys[1], 0])
        self.play(FadeIn(t2), run_time=0.4)
        self.until_phrase("մյուսի կամ հենց իր սկիզբը")
        self.play(FadeIn(lap, shift=LEFT * 0.2), run_time=0.5)
        self.until_phrase("Երեք նետումի լավագույն հաջորդականություն չկա")
        t3 = row("Երեք նետումի լավագույն հաջորդականություն չկա", ys[2])
        spots = [(-0.85, 0.22, "THH"), (0.85, 0.22, "HHT"), (0.85, -0.22, "HTT"), (-0.85, -0.22, "TTH")]
        cyc = VGroup(*[dots(s, 0.08).move_to([x, y, 0]) for x, y, s in spots])
        arr = VGroup(*[Arrow(s, e, buff=0.07, color=INK, stroke_width=3, max_tip_length_to_length_ratio=0.3)
                       for s, e in ((cyc[0].get_right(), cyc[1].get_left()), (cyc[1].get_bottom(), cyc[2].get_top()),
                                    (cyc[2].get_left(), cyc[3].get_right()), (cyc[3].get_top(), cyc[0].get_bottom()))])
        VGroup(cyc, arr).move_to([5.0, ys[2], 0])
        self.play(FadeIn(t3), run_time=0.4)
        self.play(FadeIn(cyc), LaggedStart(*[Create(m) for m in arr], lag_ratio=0.3), run_time=0.8)
        self.until_phrase("Արդար կազինոյում")
        t4 = row("Արդար կազինո՝ նետումների միջին քանակը = վճարը", ys[3])
        self.play(FadeIn(t4), run_time=0.4)
        self.until_phrase("հավասար է կազինոյի վճարին")
        gm = tex("4+2=6", 46).move_to([5.0, ys[3], 0])
        self.play(FadeIn(gm, shift=LEFT * 0.2), run_time=0.5)

        # play it with a friend: the recipe once more, large (R13)
        self.until_phrase("խաղացեք ընկերոջ հետ")
        r, step, y1, y2 = 0.29, 0.72, -2.32, -3.12
        call = VGroup(tag("Խաղացեք", 32), tag("ընկերոջ հետ", 32)).arrange(DOWN, buff=0.12).move_to([-4.6, -2.72, 0])
        n1, n2 = tag("ընկերը", 24, MUTED).move_to([-1.9, y1, 0]), tag("Դուք", 24, MUTED).move_to([-1.9, y2, 0])
        x0 = 0.5
        his = [self.disc(str(k + 1), r).move_to([x0 + k * step, y1, 0]) for k in range(3)]
        self.play(FadeIn(call, shift=RIGHT * 0.2), run_time=0.4)
        self.play(FadeIn(n1), *[FadeIn(m) for m in his], run_time=0.4)
        self.until_phrase("նրա առաջին երկու նետումը դրեք վերջում")
        mine = [m.copy() for m in his[:2]]
        self.play(FadeIn(n2), *[m.animate.shift([0, y2 - y1, 0]) for m in mine], run_time=0.6)
        self.until_phrase("երկրորդի հակառակը՝ սկզբում")
        front = self.disc("-2", r).move_to([x0 - step, y2, 0])
        self.play(FadeIn(front, shift=RIGHT * 0.2, scale=1.3), run_time=0.5)
        self.until_phrase("առնվազն երեք խաղից երկուսում")
        g = tex(r"\ge\tfrac23", 72).move_to([4.6, -2.72, 0])
        self.play(FadeIn(g, scale=1.3), run_time=0.5)
        self.play(*pulse(g, s=1.2), run_time=0.6)
        self.finish_beat()

    def b_final_ask(self):
        self.beat("final_ask")
        self.fade_all(keep=[self.head], run_time=0.4)
        you, me = NameCard("Դուք", k=2).move_to(CARD_YOU), NameCard("Ես", k=2).move_to(CARD_ME)
        self.you, self.me = you, me
        self.yc, self.mc = you.face_down(), me.face_down()
        self.play(FadeIn(VGroup(you, self.yc)), FadeIn(VGroup(me, self.mc)), run_time=0.5)
        self.until_phrase("երկու նետումի հաջորդականություններով")
        for s in ("HH", "HT", "TH", "TT"):
            self.yc = self.set_card(you, self.yc, s, run=0.28)
        self.yc = self.set_card(you, self.yc, None, run=0.28)
        self.until_phrase("Արդյո՞ք ես դեռ ունեմ հաղթող պատասխան")
        q = VGroup(tag("Երկու նետումով՝ ունե՞մ հաղթող պատասխան", 27), tag("ամեն ընտրության դեմ", 27)).arrange(DOWN, buff=0.1)
        only = VGroup(tag("միայն", 26), pattern("HH", 0.22), tag("և", 26), pattern("TT", 0.22), tag("դեմ", 26))
        only.arrange(RIGHT, buff=0.18)
        card, opts = predict_card(q, [tag("այո, միշտ", 26), only, tag("ոչ մի ընտրության դեմ", 26)], pause_lines=PAUSE,
                                  color=INK)
        card.move_to([0, -1.1, 0])
        self.show_card(card, opts, run=0.5)
        self.until_phrase("Առաջին տարբերակ")
        self.play(FadeIn(opts[0], shift=RIGHT * 0.2), run_time=0.4)
        self.until_phrase("Երկրորդ՝")
        self.play(FadeIn(opts[1], shift=RIGHT * 0.2), run_time=0.4)
        self.until_phrase("Երրորդ՝")
        self.play(FadeIn(opts[2], shift=RIGHT * 0.2), run_time=0.4)
        self.until_phrase("Դադար տվեք և մտածեք")
        self.play(*pulse(card[1][0]), run_time=0.6)
        self.finish_beat()
        self.ring(card, 6.0, color=INK)
        self.card, self.opts = card, opts

    def b_final_answer(self):
        self.beat("final_answer")
        mark = right_mark(self.opts[1], color=INK)
        self.play(Create(mark[0]), FadeIn(mark[1]), run_time=0.5)
        self.until_phrase("Ղուշ, ղուշի դեմ ես ընտրում եմ")
        self.drop_card(mark, run=0.4)
        self.yc = self.set_card(self.you, self.yc, "HH")
        self.mc = self.set_card(self.me, self.mc, "TH")
        self.until_phrase("հաղթում չորս խաղից երեքում")
        q_me, q_you = tex(r"\tfrac34", 48).move_to([3.5, 2.35, 0]), tex(r"\tfrac14", 48).move_to([-3.5, 2.35, 0])
        self.play(FadeIn(q_me, scale=1.3), run_time=0.4)
        self.until_phrase("երբ առաջին երկու նետումը ղուշ է")
        hh = pattern("HH", 0.45).move_to([-0.4, 0.2, 0])
        w = window_round(hh, buff=0.12)
        half2 = tex(r"\tfrac12\cdot\tfrac12=\tfrac14", 54).next_to(w, DOWN, buff=0.35)
        wt = who("դուք").next_to(w, RIGHT, buff=0.25)
        self.play(FadeIn(hh), Create(w), FadeIn(wt), FadeIn(half2), FadeIn(q_you), run_time=0.6)

        self.until_phrase("Բայց ղուշ, գիրին հաղթել հնարավոր չէ")
        self.play(FadeOut(VGroup(hh, w, wt, half2, q_me, q_you)), run_time=0.3)
        self.yc = self.set_card(self.you, self.yc, "HT")
        self.mc = self.set_card(self.me, self.mc, None)
        x0, sc, ay = 0.9, 4.8, -2.75
        ys = (0.75, -0.6, -1.95)
        axis = VGroup(Line([x0, ay, 0], [x0 + sc + 0.2, ay, 0], color=MUTED, stroke_width=2.5),
                      *[VGroup(Line([x0 + v * sc, ay, 0], [x0 + v * sc, ay - 0.1, 0], color=MUTED, stroke_width=2.5),
                               tex(s, 32, MUTED).move_to([x0 + v * sc, ay - 0.4, 0]))
                        for v, s in ((0, "0"), (0.5, r"\tfrac12"), (1, "1"))])
        an = tag("իմ հաղթելու հավանականությունը", 22, MUTED).move_to([-1.7, ay - 0.4, 0])
        dl = DashedLine([x0 + sc / 2, ay, 0], [x0 + sc / 2, 1.35, 0], color=MUTED, stroke_width=2.5)
        reps = [pattern(s, 0.32).move_to([-5.7, y, 0]) for s, y in zip(("HH", "TH", "TT"), ys)]
        self.play(FadeIn(axis), FadeIn(an), Create(dl), LaggedStart(*[FadeIn(p) for p in reps], lag_ratio=0.3),
                  run_time=0.7)
        chance = [race(s, "HT") for s in ("HH", "TH", "TT")]
        assert [str(c) for c in chance] == ["1/2", "1/2", "1/4"]

        def bar(k):
            v = float(chance[k])
            b = Rectangle(width=v * sc, height=0.55, stroke_width=0).set_fill(MUTED, 1)
            b.move_to([x0 + v * sc / 2, ys[k], 0])
            return b, tex(rf"\tfrac{{1}}{{{chance[k].denominator}}}", 40).next_to(b, RIGHT, buff=0.18)

        def fork(first, me_side, you_side, y):
            """What decides: the coins seen so far, a face-down coin, and who wins on each side."""
            seen = VGroup(*[Coin(c, 0.28) for c in first], FaceDown(0.28)).arrange(RIGHT, buff=0.1)
            outs = VGroup(*[VGroup(Coin(s, 0.19), tex(r"\to", 30, MUTED), tag(n, 24)).arrange(RIGHT, buff=0.12)
                            for s, n in ((me_side, "ես"), (you_side, "դուք"))]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            return VGroup(seen, outs).arrange(RIGHT, buff=0.35).move_to([-2.2, y, 0])

        self.until_phrase("որոշում է առաջին ղուշից հետո եկող նետումը")
        b1, l1 = bar(0)
        k1 = fork("H", "H", "T", ys[0])
        self.play(FadeIn(k1), GrowFromLeft(b1), FadeIn(l1), run_time=0.7)
        self.until_phrase("գիր, ղուշի դեմ՝ առաջին նետումը")
        b2, l2 = bar(1)
        k2 = fork("", "T", "H", ys[1])
        self.play(FadeIn(k2), GrowFromLeft(b2), FadeIn(l2), run_time=0.7)
        self.until_phrase("իսկ գիր, գիրը պարտվում է նրան")
        b3, l3 = bar(2)
        x3 = cross_on(reps[2])
        self.play(GrowFromLeft(b3), FadeIn(l3), Create(x3), run_time=0.7)
        self.until_phrase("Ուրեմն ընտրեք ղուշ, գիր կամ գիր, ղուշ")
        safe = VGroup(self.target("HT", [0, 0, 0]), tag("կամ", 26), self.target("TH", [0, 0, 0])).arrange(RIGHT, buff=0.3)
        safe.scale(0.85).move_to([0, 2.4, 0])
        self.play(FadeIn(safe, shift=DOWN * 0.2), run_time=0.5)
        self.until_phrase("ոչ մի պատասխան ձեզ չի հաղթի")
        ge = tex(r"\ge\tfrac12", 44).move_to([-3.3, 2.35, 0])
        self.play(FadeIn(ge, scale=1.3), run_time=0.4)
        self.until_phrase("լավագույնի դեմ խաղը հավասար է")
        self.play(*pulse(l1, l2, s=1.5), run_time=0.8)
        self.finish_beat()

    def b_teaser(self):
        self.beat("teaser")
        self.fade_all(keep=[self.head], run_time=0.4)
        a = tag("Մի հարց տանը մտածելու համար", 36).move_to([0, 2.35, 0])
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.until_phrase("պատասխանը գրեք մեկնաբանություններում")
        b = tag("Պատասխանը գրեք մեկնաբանություններում", 28, MUTED).next_to(a, DOWN, buff=0.25)
        self.play(FadeIn(b), run_time=0.4)
        self.until_phrase("Կազինոյի օգնությամբ հաշվեք")
        xs = [-3.9 + 1.7 * k for k in range(4)]
        slots = [FaceDown(0.5).move_to([x, -1.9, 0]) for x in xs]
        gs = [Gambler("?", h=1.15, size=56).move_to([x, -0.35, 0]) for x in xs]
        self.play(LaggedStart(*[FadeIn(VGroup(s, g)) for s, g in zip(slots, gs)], lag_ratio=0.2), run_time=0.8)
        self.until_phrase("ղուշ, գիր, ղուշ, գիր")
        for s, c in zip(slots, "HTHT"):
            self.turn([s], [Coin(c, 0.5)], run=0.3)
        q = tex("=\\ ?", 110).move_to([3.4, -1.75, 0])
        avg = tag("միջինում քանի՞ նետում", 28).next_to(q, DOWN, buff=0.35)
        self.play(FadeIn(q, scale=1.3), FadeIn(avg), run_time=0.6)
        self.finish_beat()
        self.play(*pulse(q, s=1.2), run_time=0.8)
        self.wait(2.5)


def GrowFromLeft(bar):
    from manim import GrowFromEdge
    return GrowFromEdge(bar, LEFT)


def plate(mob):
    """A name plate: text in a MUTED frame."""
    return VGroup(window_round(mob, color=MUTED, width=2.5, buff=0.17), mob)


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


def GrowFromTop(bar):
    from manim import GrowFromEdge
    return GrowFromEdge(bar, UP)
