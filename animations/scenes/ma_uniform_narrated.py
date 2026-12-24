"""One delta for all points: uniform continuity (script: math_analysis/active_videos/uniform/PLAN.md, version 2; narration
narration/ma_uniform.hy.json, 21 beats; after Musoyan, part 1, section 3.2.4).

The third round of the limits game: a window of fixed width slides along 1/x and breaks near 0; every point has its own largest delta;
is there one for all? (stop 1); beat delta = 0,01 (stop 2); which piece of the definition moves (stop 3); the segment [1/10, 1];
Cantor's theorem in four steps and the step that fails on (0, 1] (stop 4); the root and the slip about its tangent (stop 5); x^2 on three
sets (stop 6); takeaway and an open question.

Steps (from animations/; PY = the main checkout's .venv python, every run through tools/non_essential/with_lock.py):
    PY tools/non_essential/check_anchors.py scenes/ma_uniform_narrated.py narration/ma_uniform.hy.json
    PY tools/non_essential/draft_narration.py narration/ma_uniform.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/ma_uniform_narrated.py MaUniformNarrated
    NARRATION_DRAFT=1 MA_FROM=hook MA_TO=game PY tools/render_check.py scenes/ma_uniform_narrated.py MaUniformNarrated
MA_FROM / MA_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations.
Length follows the narration: 8:54 in the silent draft. The graph with window, band and lens is in ma_uniform_stage.py.
"""
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_uniform_stage import (  # noqa: E402
    BG, BLUE, INK, INV, MUTED, NOTHING, ORANGE, RED, ROOT, SQUARE, Drawn, Glyphs, Live, Plot, Pool, Shown, UniformBase, ValueTracker,
    VGroup, VMobject, around, blend, boxes, check, clip01, corners, cross, dashes, discs, ease_in_out_sine, frame, join, label, linear,
    mix, off, on, own_delta, parts, row, soft, strokes, tex, two_way, win,
)
from manim import DOWN, LEFT, ORIGIN, RIGHT, UP, there_and_back  # noqa: E402

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": ("Մեկ դելտա՝", "բոլոր կետերի համար"),
    "subtitle": ("հավասարաչափ", "անընդհատություն"),
    "round": "Փուլ",
    "one": "մեկ",
    "edge": "տարբերությունը եզրին",
    "you": "Դուք", "we": "Մենք",
    "point": "կետը",
    "largest": "ամենամեծ հարմար",
    # stop 1
    "rule": "Մենք ասում ենք դելտան, հետո դուք ընտրում եք կետը",
    "q1": ("Գոյություն ունի՞ մեկ դելտա,", "որը հարմար է բոլոր կետերին"),
    "o1": ("այո, վերցնենք դելտաներից ամենափոքրը", "այո, քանի որ ֆունկցիան անընդհատ է", "ոչ"),
    "o1s": ("ամենափոքրը", "անընդհատ է", "ոչ"),
    "abc": ("ա)", "բ)", "գ)"),
    "pause": "Դադար տվեք և մտածեք",
    # stop 2
    "your_move": "Ձեր քայլն է",
    "neighbours": "հարևան կետեր",
    "bad": "վատ զույգ",
    "win": "Դուք հաղթում եք",
    # stop 3
    "any": "ցանկացած", "exists": "գոյություն ունի",
    "domain": "որոշման տիրույթը",
    "ask3": "Ո՞ր կտորը տեղափոխել և ո՞ւր",
    "def_a": "անընդհատ է բոլոր կետերում",
    "def_q": "մեկ դելտա՝ բոլոր կետերի համար",
    "def_b": "հավասարաչափ անընդհատ է",
    "yes_b": ("հավասարաչափ", "անընդհատ է"),
    # Cantor
    "theorem": "Թեորեմ 2.6 (Կանտոր)՝ հատվածում անընդհատ ֆունկցիան հավասարաչափ անընդհատ է",
    "fixed": "ֆիքսված է",
    "s1": ("վատ զույգեր՝", "ցանկացած", "-ի համար"),
    "s2": ("ենթահաջորդականությունը", "ձգտում է", "կետի"),
    "s3": "կետը բազմությունից է",
    "s4": ("կետում անընդհատ է՝", "հակասություն"),
    "contradiction": "հակասություն",
    "ask4": "Ո՞ր քայլում է կանգ առնում",
    # stop 5
    "slip": "Գտեք սխալը",
    "claim": ("«Զրոյում շոշափողն", "ուղղաձիգ է, ", "ուրեմն", "մեկ դելտա", "գոյություն չունի»"),
    "ask5": "Ո՞րն է հերքում այս զույգը",
    # stop 6
    "last": "Վերջին խնդիրը",
    "where": "Հավասարաչափ անընդհա՞տ է",
    # cards
    "sum_up": "Ամփոփում",
    "t1": "անընդհատ է բոլոր կետերում",
    "t2": "հավասարաչափ անընդհատ է",
    "t3": ("Հերքել՝ մեկ", "և վատ զույգ", "ցանկացած", "համար"),
    "t4": ("հատվածում անընդհատ է", "հավասարաչափ անընդհատ է"),
    "home": "Մի հարց տանը մտածելու համար",
    "home_q": "Հավասարաչափ անընդհա՞տ է",
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
}

BEATS = ["hook", "game", "at_one", "own_delta", "one_ask", "one_answer", "pair_ask", "pair_answer", "order_ask", "order_answer", "segment",
         "cantor", "gather", "break_ask", "break_answer", "slip_ask", "slip_answer", "task_ask", "task_answer", "takeaway", "closing"]
CHAPTERS = ["hook", "pair_ask", "order_ask", "segment", "cantor", "slip_ask", "task_ask", "takeaway"]       # they start from an empty screen
THINK = {"one_ask": 6, "pair_ask": 8, "order_ask": 5, "break_ask": 5, "slip_ask": 6, "task_ask": 8}      # seconds of silence for the viewer
CLOSING_HOLD = 3.0

PX, PY, WIDE, HIGH = -6.05, -2.30, 7.0, 5.15               # the big plot: the origin, one unit of x, the height
PANEL = 2.20                                              # left edge of everything on the right
STEP_X = 1.98                                              # the numbers of the four steps
LENS_AT, LENS_HALF = (-1.75, 0.95), (2.35, 1.65)


def at_left(mob, x, y):
    return mob.move_to([x, y, 0], aligned_edge=LEFT)


def at_mid(mob, x, y):
    return mob.move_to([x, y, 0])


def lines(texts, size=26, color=INK, buff=0.12, edge=LEFT):
    return VGroup(*[label(t, size, color) for t in texts]).arrange(DOWN, buff=buff, aligned_edge=edge)


class Movable(Shown):
    """A card whose centre follows two trackers."""

    def __init__(self, *mobs, at=(0, 0)):
        self.cx, self.cy = ValueTracker(at[0]), ValueTracker(at[1])
        self.spot = None
        super().__init__(*mobs)
        self.place()
        self.add_updater(Movable.place)

    def follow(self):
        super().follow()
        self.place()

    def place(self):
        new = np.array([self.cx.get_value(), self.cy.get_value(), 0.0])
        if self.spot is None:
            self.move_to(new)
        elif np.abs(new - self.spot).max() > 1e-9:
            self.shift(new - self.spot)
        self.spot = new

    def to(self, x=None, y=None):
        return {t: v for t, v in ((self.cx, x), (self.cy, y)) if v is not None}


class MaUniformNarrated(UniformBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_uniform"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        start = max(BEATS.index(c) for c in CHAPTERS if BEATS.index(c) <= i)
        if start < i:
            self.next_section("before", skip_animations=True)
        for k in range(start, j + 1):
            if k == i and start < i:
                self.next_section("shown", skip_animations=False)
            getattr(self, f"b_{BEATS[k]}")()

    # ---------------------------------------------------------------- small things

    def big_plot(self, **start):
        """The graph of 1/x with everything that belongs to it."""
        self.plot = p = Plot(INV, PX, PY, WIDE, HIGH, ticks=((0.5, r"\frac12"), (1.0, "1"), (0.1, r"\frac1{10}")), lens_at=LENS_AT,
                             lens_half=LENS_HALF, **start)
        p.tick(2).set_value(0.0)
        self.fname = self.new(at_mid(tex(r"f(x)=\frac1x", 36, BLUE), -2.6, 3.42))
        return p

    def readouts(self, plot):
        """eps, delta, the point and the difference at the edge of the window, always at the same places."""
        self.r_eps = self.new(at_left(tex(r"\varepsilon=\tfrac12", 40, ORANGE), PANEL, 3.26))
        self.r_d = Live(tex(r"\delta=", 36, BLUE), plot.k.d.get_value, (PANEL, 2.64), color=BLUE)
        self.r_p = Live(tex("x'=", 36, INK), plot.k.p.get_value, (PANEL, 2.08))
        words = label(W["edge"], 22, MUTED)
        self.r_gap = Live(words, plot.gap, (PANEL, 1.54), tint=lambda: blend(INK, RED, plot.badness()), gap=0.2)
        return self.r_eps, self.r_d, self.r_p, self.r_gap

    def mark(self, good, x, y):
        return self.new(check((x, y)) if good else cross((x, y)))

    def think_now(self, words):
        """The pause sign at the spoken words, then the silence (after the clip)."""
        self.paused = self.think(W[words], THINK[self._key])

    # ================================================================ the hook

    def b_hook(self):
        p = self.big_plot(p=0.9, d=0.1, graph=0.02)
        k = p.k
        self.readouts(p)
        title = self.new(at_left(lines(W["title"], 30, INK, 0.16), PANEL, 2.85), at_left(lines(W["subtitle"], 24, MUTED, 0.10), PANEL, 1.85))
        rounds = []
        for i, (what, c) in enumerate(((r"\varepsilon\to N", MUTED), (r"\varepsilon\to\delta", MUTED), (r"\varepsilon\to\delta", INK))):
            y = 0.60 - 0.62 * i
            words = row(label(f"{W['round']} {i + 1}", 24, c), tex(what, 34, c), buff=0.35)
            if i == 2:
                words = row(label(f"{W['round']} 3", 24, INK), parts((r"\varepsilon", ORANGE), (r"\to", INK), size=34), label(W["one"], 24, INK),
                            tex(r"\delta", 34, BLUE), buff=0.2)
            rounds.append(self.new(at_left(words, PANEL, y)))
        p.op.set_value(1.0)                                          # the axes are there from the first frame
        p.follow()
        self.add(p)
        self.beat("hook")
        self.go({k.graph: 1.0}, on(self.fname), {title.op: win(1.0, 0.1, 0.7)}, t=1.5)
        self.go({r.op: win(1.0, 0.12 * i, 0.12 * i + 0.5) for i, r in enumerate(rounds[:2])}, t=0.7)
        self.until_phrase("Հիմա մեկ դելտան")
        self.go(on(rounds[2]), t=0.6)
        self.go(*self.pulse(rounds[2]), t=0.9)
        self.until_phrase("Պատուհանը սահում է", lead=1.3)
        self.go(off(title, *rounds), {k.win: 1.0, k.box: 1.0, k.band: 1.0, k.dot: 1.0, k.ea: 1.0},
                {m.op: win(1.0, 0.45, 1.0) for m in (self.r_eps, self.r_d, self.r_p, self.r_gap)}, t=1.0)
        # the slide: the window breaks at x' = 1/2 exactly when the voice says so
        now, cut = self.renderer.time, self.phrase_time("դուրս է գալիս շերտից", 0.1)
        whole = max(4.0, (cut - now) / ((0.9 - 0.5) / (0.9 - 0.35)))
        self.go({k.p: 0.35, k.da: win(1.0, 0.0, 0.12)}, t=whole, rate=linear)
        self.go(self.ripple(p.at(0.25, 3.75), RED), t=0.7)
        self.until_phrase("ավելի նեղ պատուհան")
        ask = self.new(at_mid(tex("?", 72), float(p.x(0.13)), 0.3))
        self.go({k.d: 0.04}, t=1.0)
        self.go(on(ask), t=0.5)
        self.finish_beat()
        self.ask = ask

    # ================================================================ the rules

    def b_game(self):
        p, k = self.plot, self.plot.k
        chips = []
        for i, (who, what, c) in enumerate(((W["you"], r"\varepsilon", ORANGE), (W["you"], "x'", INK), (W["we"], r"\delta", BLUE))):
            x = PANEL + 0.68 + 1.62 * i
            chips.append(self.new(frame(x - 0.66, x + 0.66, -0.55, 0.60, c, 2.4), at_mid(label(who, 22, MUTED), x, 0.32), at_mid(tex(what, 42, c), x, -0.18)))
        ways = [self.new(at_mid(tex(r"\to", 34, MUTED), PANEL + 0.68 + 1.62 * i + 0.81, 0.02)) for i in (0, 1)]
        near = self.new(at_left(parts(("|x''-x'|<", INK), (r"\delta", BLUE), size=36), PANEL, -1.25))
        far = self.new(at_left(parts((r"\Rightarrow\ |f(x'')-f(x')|<", INK), (r"\varepsilon", ORANGE), size=36), PANEL, -1.95))
        self.beat("game")
        self.go({k.win: 0.0, k.box: 0.0, k.band: 0.0, k.dot: 0.0, k.da: 0.0, k.ea: 0.0}, off(self.ask, self.r_eps, self.r_d, self.r_p, self.r_gap), t=0.7)
        k.p.set_value(0.7), k.d.set_value(0.004)
        self.until_phrase("Դուք ընտրում եք էպսիլոնը")
        self.go(on(chips[0]), t=0.5)
        self.until_phrase("մեկ երկրորդ")
        self.go(on(self.r_eps), t=0.5)
        self.until_phrase("և մի կետ")
        self.go(on(chips[1], ways[0], self.r_p), {k.dot: 1.0}, self.ripple(p.at(0.7)), t=0.7)
        self.until_phrase("Մենք պատասխանում ենք")
        self.go(on(chips[2], ways[1]), t=0.6)
        self.until_phrase("Այդ կետի շուրջը")
        self.go(on(self.r_d), {k.win: win(1.0, 0.0, 0.3), k.da: win(1.0, 0.2, 0.6), k.d: 0.15}, t=1.3)
        self.go(on(near), t=0.5)
        self.until_phrase("արժեքները կետի արժեքից")
        k.run.set_value(0.3)
        self.go({k.runa: 1.0}, on(far), t=0.5)
        self.go({k.run: -0.92}, t=1.3, rate=ease_in_out_sine)
        self.go({k.run: 0.92}, t=1.8, rate=ease_in_out_sine)
        self.until_phrase("Դա նարնջագույն շերտն է")
        self.go({k.band: 1.0, k.ea: 1.0, k.box: 1.0}, t=0.9)
        self.finish_beat()
        self.leftover = [*chips, *ways, near, far]

    # ================================================================ the largest delta at 1

    def delta_rows(self):
        """The list of the largest deltas: header and four rows, each (point, value)."""
        self.head = self.new(at_left(label(W["point"], 22, MUTED), PANEL, 0.98),
                             at_left(row(label(W["largest"], 22, MUTED), tex(r"\delta_{\max}", 32, BLUE), buff=0.15), PANEL + 1.05, 0.96))
        out = []
        for i, (q, v) in enumerate((("1", r"\tfrac13"), (r"\tfrac12", r"\tfrac1{10}=0{,}1"), (r"\tfrac1{10}", r"\tfrac1{210}\approx 0{,}0048"),
                                    (r"\tfrac1{100}", r"\tfrac1{20100}\approx 0{,}00005"))):
            y = 0.28 - 0.75 * i
            out.append(self.new(at_mid(tex(q, 40), PANEL + 0.35, y), at_left(tex(v, 40, BLUE), PANEL + 1.30, y)))
        self.rows = out

    def b_at_one(self):
        p, k = self.plot, self.plot.k
        self.delta_rows()
        domain = self.new(at_mid(tex(r"(0,\,1]", 36), -0.75, 3.42))
        half3 = self.new(at_mid(tex(r"\frac32", 30, ORANGE), PX - 0.42, 0))
        third = self.new(at_mid(tex(r"\frac23", 28), float(p.x(2 / 3)), PY - 0.42))

        def draw(s, v):
            x1, y1, ye, xc = float(p.x(1.0)), float(p.y(1.0)), float(p.y(1.5)), float(p.x(2 / 3))
            s["value"].put(dashes([x1 - 0.1, y1], [mix(x1 - 0.1, PX, v.val), y1], 0.14) if v.val > 0.01 else NOTHING, stroke=(INK, 2.4, 0.9 * v.a * v.vala))
            s["edge"].put(strokes([[x1 + 0.12, ye]], [[mix(x1 + 0.12, PX, v.edge), ye]]) if v.edge > 0.01 else NOTHING, ORANGE, 4.4, v.a * v.edgea, glow=1.0)
            z = np.linspace(1.0, mix(1.0, 2 / 3, v.up), 40)
            s["climb"].put(corners(np.stack([p.x(z), p.y(1 / z)], 1)) if v.up > 0.01 else NOTHING, INK, 5.0, 0.9 * v.a * v.upa, glow=0.7)
            spots = ((mix(x1, PX, v.val), y1, v.val * (1 - v.val)), (mix(x1, PX, v.edge), ye, v.edge * (1 - v.edge)),
                     (float(p.x(z[-1])), float(p.y(1 / z[-1])), v.up * (1 - v.up)), (xc, mix(ye, PY, v.down), v.down * (1 - v.down)))
            x, y, on_ = max(spots, key=lambda q: q[2])
            s["light"].put(x, y, 0.085, INK, v.a * float(clip01(on_ * 14)), glow=1.1)
        trace = Drawn(draw, shapes=("value",), glows=("edge", "climb"), dots=("light",), val=0.0, vala=1.0, edge=0.0, edgea=1.0, up=0.0, upa=1.0, down=0.0)
        c = trace.k
        self.beat("at_one")
        self.go(off(*self.leftover), {k.runa: 0.0}, t=0.6)
        self.until_phrase("զրոյից մեկ միջակայքը")
        self.go(on(domain), t=0.5)
        self.until_phrase("զրոն դուրս է")
        self.go({k.hole: 1.0}, self.ripple([PX, PY]), t=0.7)
        self.until_phrase("մեկը՝ ներսում")
        self.go(self.ripple(p.at(1.0)), t=0.7)
        self.until_phrase("Սկսենք հենց մեկից")
        self.go({k.p: 1.0}, t=1.1)
        self.until_phrase("Արժեքը մեկ է")
        self.go({trace.op: win(1.0, 0.0, 0.1), c.val: 1.0}, t=1.0)
        self.until_phrase("շերտի վերին եզրը")
        half3.move_to([PX - 0.42, float(p.y(1.5)), 0])
        self.go({c.vala: win(0.0, 0.0, 0.4), c.edge: 1.0}, t=1.5)
        self.until_phrase("երեք երկրորդ")
        self.go(on(half3), t=0.5)
        self.until_phrase("Գրաֆիկը դրան հասնում է")
        self.go({c.up: 1.0, k.level: win(1.0, 0.0, 0.3), c.edgea: win(0.3, 0.3, 1.0)}, t=1.8)
        self.until_phrase("երկու երրորդ կետում")
        self.go({c.down: 1.0, k.levelx: 1.0}, {third.op: win(1.0, 0.6, 1.0)}, t=1.1)
        self.until_phrase("ամենամեծ հարմար դելտան")
        self.go({k.d: 1 / 3}, off(trace), t=1.1)
        self.go(on(self.head, self.rows[0]), t=0.6)
        self.finish_beat()
        self.domain, self.leftover = domain, [half3, third]

    # ================================================================ every point has its own largest delta

    def b_own_delta(self):
        p, k = self.plot, self.plot.k
        rule = self.new(at_mid(tex(r"\delta=\frac{\varepsilon\,x'^2}{1+\varepsilon\,x'}", 40, BLUE), -1.50, 1.75))
        why = self.new(at_mid(tex(r"\left|\frac1{x''}-\frac1{x'}\right|=\frac{|x''-x'|}{x'\,x''}<\frac{\delta}{x'(x'-\delta)}=\varepsilon", 34), -1.50, 0.45))
        self.beat("own_delta")
        self.go(off(*self.leftover), {k.level: 0.0, k.levelx: 0.0, k.top: 7.0}, t=0.7)
        self.until_phrase("մեկ երկրորդ կետը")
        self.go({k.p: 0.5}, on(self.r_gap), t=1.3)
        self.until_phrase("Հին դելտան")
        self.go(self.ripple(p.at(1 / 6 + 0.005), RED), t=0.7)
        self.until_phrase("փոքրացնում ենք")
        self.go({k.d: 0.1}, t=2.0)
        self.go(on(self.rows[1]), t=0.5)
        self.until_phrase("մեկ տասներորդ կետում", lead=0.8)
        self.r_d.digits = 4
        p.tick(2).set_value(0.0)
        self.go({k.p: 0.1, k.top: 12.0, k.d: 0.045, k.da: win(0.0, 0.0, 0.4), k.ea: win(0.0, 0.0, 0.4), p.tick(2): win(1.0, 0.6, 1.0)}, t=1.7)
        self.go({k.lens: 1.0}, t=0.9)
        self.go({k.d: 1 / 210}, t=2.0)
        self.until_phrase("հինգ հազարերորդական")
        self.go(on(self.rows[2]), t=0.6)
        self.until_phrase("Դելտա գոյություն ունի")
        self.go({k.lens: 0.0, k.win: 0.0, k.band: 0.0}, {rule.op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.go(on(why), t=0.6)
        self.until_phrase("էպսիլոնի և ցանկացած կետի")
        self.go(*self.pulse(self.r_eps, s=1.2), t=0.8)
        self.until_phrase("կետի համար, ուրեմն")
        p.tie = own_delta                                            # every point gets its own window, always just wide enough
        self.go({k.p: 1.0}, t=2.4, rate=ease_in_out_sine)
        self.until_phrase("Բայց այդ դելտան")
        self.go(*self.pulse(self.rows[0], s=1.12), t=0.6)
        for r, q in ((self.rows[1], 0.5), (self.rows[2], 0.1)):
            self.go({k.p: q}, *self.pulse(r, s=1.12), t=0.85)
        p.tie = None
        self.finish_beat()
        self.leftover = [rule, why]

    # ================================================================ stop 1: one delta for all?

    def b_one_ask(self):
        p = self.plot
        x0 = -6.75
        box = self.new(frame(x0, 1.70, -2.35, 3.55, MUTED, 2.0, 0.14))
        rule = self.new(at_left(label(W["rule"], 22, MUTED), x0 + 0.35, 3.10))
        eps = self.new(at_left(tex(r"\varepsilon=\tfrac12", 42, ORANGE), x0 + 0.35, 2.40))
        q = self.new(at_left(lines(W["q1"], 30, INK, 0.16), x0 + 0.35, 1.25))
        opts = []
        for i, (a, o) in enumerate(zip(W["abc"], W["o1"])):
            y = 0.05 - 0.80 * i
            opts.append(self.new(at_left(label(a, 26, MUTED), x0 + 0.35, y), at_left(label(o, 26), x0 + 0.95, y)))
        self.beat("one_ask")
        self.go(off(*self.leftover, p, self.fname, self.domain, self.r_eps, self.r_d, self.r_p, self.r_gap), {box.op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.go(on(rule, eps), t=0.6)
        self.until_phrase("Գոյություն ունի՞ մեկ դելտա")
        self.go(on(q), t=0.6)
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(opts[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ այո")
        self.go(on(opts[1]), t=0.5)
        self.until_phrase("Երրորդ՝ ոչ")
        self.go(on(opts[2]), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think_now("pause")
        self.card = [box, rule, eps, q, *opts]

    def delta_curve(self):
        """The largest delta over every point: the same x axis as the graph, a hollow dot at 0."""
        high = HIGH / 0.37
        g = Glyphs.of(28)

        def draw(s, v):
            x, y = (lambda q: PX + WIDE * np.asarray(q, float)), (lambda w: PY + high * np.asarray(w, float))
            xr, yt = PX + WIDE + 0.45, PY + HIGH + 0.2
            marks = strokes([[PX - 0.07, y(w)] for w in (0.1, 0.2, 0.3)] + [[x(q), PY - 0.07] for q in (0.5, 1.0)],
                            [[PX + 0.07, y(w)] for w in (0.1, 0.2, 0.3)] + [[x(q), PY + 0.07] for q in (0.5, 1.0)])
            s["axes"].put(join(strokes([[PX - 0.12, PY], [PX, PY - 0.12]], [[xr, PY], [PX, yt]]), marks,
                               strokes([[xr, PY], [xr, PY], [PX, yt], [PX, yt]], [[xr - 0.13, PY + 0.07], [xr - 0.13, PY - 0.07], [PX - 0.07, yt - 0.13], [PX + 0.07, yt - 0.13]])),
                          stroke=(MUTED, 2.2, 0.9 * v.a))
            q = np.linspace(1, 1 - 0.9999 * v.grow, 201) if v.grow > 0.004 else np.array([1.0])
            path = np.stack([x(q), y(own_delta(q))], 1)
            s["curve"].put(corners(path) if len(q) > 1 else NOTHING, BLUE, 4.2, v.a, glow=0.65)
            low = own_delta(q) < v.c
            s["low"].put(corners(path[low]) if v.line > 0.5 and low.sum() > 1 else NOTHING, RED, 6.0, v.a * v.line, glow=1.0)
            s["cand"].put(dashes([PX, y(v.c)], [PX + WIDE + 0.12, y(v.c)]), stroke=(BLUE, 2.8, v.line * v.a))
            s["known"].put(discs(x([1, 0.5, 0.1]), y(own_delta(np.array([1, 0.5, 0.1]))), 0.085), fill=(INK, v.known * v.a))
            s["hole"].put(discs(PX, PY, 0.085), fill=(BG, v.grow * v.a), stroke=(INK, 2.6, float(v.grow > 0.98) * v.a))
            if v.run > 0.004:
                w = 1 - v.run
                s["runner"].put(float(x(w)), float(y(own_delta(w))), 0.09, INK, v.a * float(clip01(max(v.run * 8, v.stem))), glow=0.9)
                s["stem"].put(strokes([[x(w), PY]], [[x(w), y(own_delta(w))]]), BLUE, 5.0, v.a * v.stem, glow=0.9)
            else:
                s["runner"].clear(), s["stem"].clear()
        d = Drawn(draw, shapes=("axes", "cand", "hole", "known"), glows=("curve", "low", "stem"), dots=("runner",), grow=0.0, line=0.0, c=0.28, known=0.0,
                  run=0.0, stem=0.0)
        numbers = Pool(24)
        out = []
        for w in ("0,1", "0,2", "0,3"):
            out += g.text(w, PX - 0.2 - g.width(w), PY + high * float(w.replace(",", ".")) - 0.09, MUTED)[0]
        numbers.draw(out)
        words = self.new(numbers, at_mid(tex(r"\frac12", 28, MUTED), PX + WIDE / 2, PY - 0.42), at_mid(tex("1", 28, MUTED), PX + WIDE, PY - 0.26))
        return d, words, high

    def b_one_answer(self):
        curve, numbers, high = self.delta_curve()
        c = curve.k
        good = self.mark(True, -3.9 - 2.4, -1.55)
        good.move_to([-5.10, -1.55, 0])
        ring = self.new(frame(PANEL - 0.10, 6.75, -1.60, 0.66, INK, 2.2))
        small = []
        for i, (a, o) in enumerate(zip(W["abc"], W["o1s"])):
            y = 3.25 - 0.58 * i
            small.append(self.new(at_left(label(a, 24, MUTED), PANEL, y), at_left(label(o, 24), PANEL + 0.55, y)))
        marks = [self.mark(i == 2, PANEL + 3.1, 3.25 - 0.58 * i) for i in range(3)]
        name = self.new(at_mid(tex(r"\delta_{\max}(x')", 36, BLUE), -0.95, 1.95))
        limit = self.new(at_mid(tex(r"\delta_{\max}(x')\to 0,\quad x'\to 0^+", 38), -3.1, 3.15))
        ours = self.new(at_mid(tex(r"\delta", 36, BLUE), PX + WIDE + 0.42, 0))
        ours.add_updater(lambda m: m.set_y(PY + high * c.c.get_value() + 0.06))
        self.beat("one_answer")
        self.go(off(*self.paused), on(good), t=0.35)
        self.until_phrase("Վերջավոր քանակով")
        self.go(on(ring), t=0.6)
        self.go(*self.pulse(self.rows[2], s=1.12), t=0.9)
        self.until_phrase("Բայց այստեղ կետերն")
        self.go(off(*self.card, good, ring), {x.op: win(1.0, 0.5, 1.0) for x in (*small, marks[2], curve, numbers)}, {c.known: win(1.0, 0.6, 1.0)}, t=1.0)
        self.go({c.grow: 1.0}, {name.op: win(1.0, 0.2, 0.6)}, t=1.6)
        self.until_phrase("և զրոյին մոտենալիս")
        self.go({c.line: 1.0}, on(ours), t=0.5)
        for value in (0.1, 0.035, 0.012):
            self.go({c.c: value}, t=0.8)
        self.until_phrase("ձգտում է զրոյի")
        self.go(on(limit, marks[0]), {c.run: 0.985}, t=1.1)
        self.until_phrase("Մեկ հարյուրերորդ կետում")
        self.go(on(self.rows[3]), t=0.6)
        self.until_phrase("երկրորդ տարբերակից")
        self.go(on(marks[1]), t=0.5)
        self.go(*self.pulse(small[1], s=1.08), t=0.8)
        self.until_phrase("որ ամեն կետի համար")
        self.go({c.run: 0.03, c.stem: win(1.0, 0.0, 0.2)}, t=2.7, rate=ease_in_out_sine)      # over every point stands its own delta
        self.finish_beat()
        self.clear_all()

    # ================================================================ stop 2: beat delta = 0,01

    def pair_picture(self, plot):
        """The pair 1/n, 1/(n + 1) on the graph and in a lens whose picture is scaled by its distance."""
        cx, cy, hw, hh = -1.75, 0.70, 2.55, 1.70
        g = Glyphs.of(30)

        def draw(s, v):
            n, gap = v.n, 1 / (v.n * (v.n + 1))
            q = np.array([1 / v.n, 1 / (v.n + 1)])
            fits = gap < v.d
            color = blend(RED, MUTED, 0.0 if fits else v.lose)
            xs, ys = plot.x(q), plot.y(1 / q)
            s["pts"].put(discs(xs, ys, 0.075), fill=(color, v.a))
            o = v.a * float(soft(v.lens * 1.6))
            c = mix(np.array([xs.mean(), ys.mean()]), np.array([cx, cy]), v.lens)
            half = mix(np.array([0.12, 0.16]), np.array([hw, hh]), v.lens)
            square = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1], [-1, -1]])
            m = np.array([xs.mean(), ys.mean()])
            s["box"].put(corners(square * half + c), fill=(BG, 0.96 * o), stroke=(INK, 2.0, 0.85 * o))
            s["ray"].put(join(corners(square * [0.12, 0.10 + abs(ys[1] - ys[0]) / 2] + m),
                              strokes([m + [0.12, 0.2], m + [0.12, -0.2]], [c + half * [-1, 1], c + half * [-1, -1]])), stroke=(INK, 1.4, 0.45 * o))
            # inside: 1/(n+1) at -0.5, 1/n at +0.5 of the distance; the heights n and n + 1 are always one apart
            ux, uy = half[0] / 1.45, half[1] / 1.32
            mid = q.mean()
            z = np.linspace(-1.35, 1.35, 81)
            arg = mid + z * gap
            h = 1 / arg - n - 0.5
            see = np.abs(h) < 1.25
            top = 0.30                                              # the picture sits a little above the middle: the bars need room below
            s["graph"].put(corners(np.stack([c[0] + z[see] * ux, c[1] + (h[see] * 0.78 + top) * uy], 1)) if see.sum() > 1 else NOTHING, BLUE, 4.4, o, glow=0.5)
            px = c[0] + np.array([0.5, -0.5]) * ux
            py = c[1] + (np.array([-0.5, 0.5]) * 0.78 + top) * uy
            s["ldots"].put(px[0], py[0], 0.09 * (1 + 0.5 * v.g0), color, o, glow=0.8 + 0.8 * v.g0)
            s["ldots2"].put(px[1], py[1], 0.09 * (1 + 0.5 * v.g1), color, o, glow=0.8 + 0.8 * v.g1)
            left = c[0] - half[0] + 0.62
            for name, r_, i in (("light0", v.r0, 0), ("light1", v.r1, 1)):          # from the point to its value
                s[name].put(mix(px[i], left, r_), py[i], 0.075, INK, o * float(clip01(r_ * (1 - r_) * 14)), glow=1.1)
            yb = c[1] - half[1] + 0.52
            s["guides"].put(join(dashes([left, py[0]], [px[0] - 0.1, py[0]], 0.14), dashes([left, py[1]], [px[1] - 0.1, py[1]], 0.14),
                                 dashes([px[0], py[0] - 0.1], [px[0], yb], 0.14), dashes([px[1], py[1] - 0.1], [px[1], yb], 0.14)), stroke=(INK, 1.8, 0.7 * o))
            s["dist"].put(two_way([px[1], yb], [px[0], yb]), stroke=(color, 3.4, o))
            size = ux * v.d / gap
            s["dbar"].put(two_way([px[1], yb - 0.27], [px[1] + size, yb - 0.27]), stroke=(BLUE, 3.4, o * v.bar))
            dname.move_to([px[1] + size + 0.24, yb - 0.25, 0]).set_opacity(o * v.bar)
            xh = c[0] + half[0] - 0.55
            s["high"].put(join(two_way([xh, py[0]], [xh, py[1]]), dashes([px[0] + 0.1, py[0]], [xh, py[0]], 0.14), dashes([px[1] + 0.1, py[1]], [xh, py[1]], 0.14)),
                          stroke=(color, 2.6, o * v.diff))
            out = []
            r = int(round(n))
            for value, y in ((r, py[0]), (r + 1, py[1])):
                t = str(value)
                out += g.text(t, left - 0.12 - g.width(t), y - 0.09, INK, o)[0]
            out += g.text("1", xh + 0.13, (py[0] + py[1]) / 2 - 0.09, color, o * v.diff)[0]
            pool.draw(out)
        d = Drawn(draw, shapes=("ray", "box", "pts", "guides", "dist", "dbar", "high"), glows=("graph",), dots=("ldots", "ldots2", "light0", "light1"),
                  n=10.0, d=0.01, lens=0.0, bar=0.0, diff=0.0, lose=0.0, g0=0.0, g1=0.0, r0=0.0, r1=0.0)
        pool, dname = Pool(14), tex(r"\delta", 32, BLUE).set_opacity(0)
        d.add(pool, dname)
        d.pool = pool
        self.pair_lens = (cx, cy, hw, hh)
        return d

    def b_pair_ask(self):
        p = self.big_plot(top=12.0, hole=1.0, graph=0.02)
        k = p.k
        domain = self.new(at_mid(tex(r"(0,\,1]", 36), -0.75, 3.42))
        head = self.new(at_left(label(W["your_move"], 30), PANEL, 3.25))
        delta = self.new(at_left(tex(r"\delta=0{,}01", 38, BLUE), PANEL, 2.55))
        near = self.new(at_left(parts(("|x''-x'|<", INK), (r"0{,}01", BLUE), size=36), PANEL, 1.75))
        far = self.new(at_left(parts((r"|f(x'')-f(x')|\ge", INK), (r"\tfrac12", ORANGE), size=36), PANEL, 1.05))
        hint = self.new(at_left(label(W["neighbours"], 22, MUTED), PANEL, 0.25))
        dist = self.new(at_left(tex(r"\frac1n-\frac1{n+1}=\frac1{n(n+1)}", 36), PANEL, -0.45))
        which = self.new(at_left(tex(r"n=\ ?", 40), PANEL, -1.40))
        ns = np.arange(1, 9)

        def draw(s, v):
            o = soft((v.u * (len(ns) + 2) - (ns - 1)) / 2.0)
            xs, ys = p.x(1 / ns), p.y(ns)
            s["dots"].put(discs(xs, ys, 0.075 * o + 1e-4), fill=(INK, v.a))
            s["guides"].put(join(*[dashes([a, PY], [a, b - 0.1], 0.14) for a, b, w in zip(xs, ys, o) if w > 0.5]), stroke=(INK, 1.6, 0.5 * v.a))
        dots = Drawn(draw, shapes=("guides", "dots"), u=0.0)
        self.beat("pair_ask")
        self.go(on(p, self.fname, domain, head), {k.graph: 1.0}, t=1.2)
        self.until_phrase("դելտան զրո ամբողջ")
        self.go(on(delta), t=0.5)
        self.until_phrase("Ձեր քայլն է")
        self.go(*self.pulse(head), t=0.8)
        self.until_phrase("դելտայից փոքր է")
        self.go(on(near), t=0.5)
        self.until_phrase("առնվազն մեկ երկրորդով")
        self.go(on(far), t=0.5)
        self.until_phrase("Հուշում՝ վերցրեք")
        self.go(on(hint, dist), {dots.op: win(1.0, 0.0, 0.2), dots.k.u: 1.0}, t=1.8)
        self.go(on(which), t=0.4)
        self.until_phrase("Դադար տվեք")
        self.think_now("pause")
        self.task = dict(head=head, delta=delta, near=near, far=far, hint=hint, dist=dist, which=which, dots=dots, domain=domain)

    def b_pair_answer(self):
        p, k, T = self.plot, self.plot.k, self.task
        pair = self.pair_picture(p)
        v = pair.k
        cx, cy, hw, hh = self.pair_lens
        n10 = self.new(at_left(tex(r"n=10:\quad \frac1{110}<\frac1{100}", 36, INK), PANEL, -1.35))
        n9 = self.new(at_left(tex(r"n=9:\quad \frac1{90}>\frac1{100}", 32, MUTED), PANEL, -2.20))
        ok1, ok2 = self.mark(True, 6.55, 1.75), self.mark(True, 6.55, 1.05)
        yes, no = self.mark(True, 6.55, -1.35), self.new(cross((6.55, -2.20), 0.12, 5))
        bad = self.new(at_mid(label(W["bad"], 28, RED), cx, cy + hh + 0.28))
        d110 = self.new(at_mid(tex(r"\frac1{110}", 28, RED), cx, cy - hh + 0.92))
        live = Live(tex(r"\delta=", 38, BLUE), v.d.get_value, (PANEL, 2.55), size=38, color=BLUE, digits=4)
        limit = self.new(at_left(tex(r"\frac1{n(n+1)}\to 0", 36), PANEL, -1.50))
        same = self.new(at_left(tex(r"(n+1)-n=1", 36), PANEL, -2.35))
        won = self.new(at_left(label(W["win"], 30), PANEL, 3.25))
        rn = Live(tex("n=", 38), v.n.get_value, (PANEL + 2.75, 2.55), size=38, digits=0)
        self.beat("pair_answer")
        self.go(off(*self.paused, T["which"], T["dots"]), on(pair), {v.lens: win(1.0, 0.25, 1.0)}, t=1.3)
        swell = lambda t_: t_.animate(rate_func=there_and_back).set_value(1.0)  # noqa: E731
        self.go(swell(v.g0), t=0.55)
        self.until_phrase("մեկ տասնմեկերորդը")
        self.go(swell(v.g1), t=0.8)
        self.until_phrase("Արժեքներն են")
        self.go({v.r0: 1.0}, t=1.1)
        self.until_phrase("տասնմեկ, իսկ")
        self.go({v.r1: 1.0}, t=0.9)
        self.go({v.diff: 1.0}, on(ok2), t=0.7)
        self.until_phrase("մեկ հարյուր տասներորդ")
        self.go(on(n10, d110), t=0.5)
        self.go({v.bar: 1.0}, on(ok1, yes), t=0.7)
        self.until_phrase("Այսպիսի զույգը կոչենք")
        self.go(on(bad, n9, no), t=0.6)
        self.go(*self.pulse(bad), t=0.8)
        self.until_phrase("Որքան էլ փոքր լինի")
        self.go(off(n9, no, n10, yes, d110, T["delta"], T["hint"], ok1, ok2), {live.op: win(1.0, 0.4, 1.0), rn.op: win(1.0, 0.4, 1.0)},
                {T["near"].op: 0.0}, t=0.6)
        near2 = self.new(at_left(parts(("|x''-x'|<", INK), (r"\delta", BLUE), size=36), PANEL, 1.75))
        for d, n, top in ((0.005, 14.0, 17.0), (0.001, 32.0, 36.0)):
            self.go({v.d: d, v.lose: 1.0}, on(near2), t=0.9)
            self.go({v.n: n, k.top: top}, t=1.3)
            v.lose.set_value(0.0)
        self.go(on(limit, same), t=0.6)
        self.until_phrase("Դուք հաղթում եք")
        self.go({T["head"].op: win(0.0, 0.0, 0.45), won.op: win(1.0, 0.45, 1.0)}, t=0.6)
        self.finish_beat()
        self.clear_all()

    # ================================================================ stop 3: which piece moves

    SLOT = (-4.62, -1.54, 1.54, 4.62)
    ROW_A, ROW_B = 0.42, -1.18

    def cards(self, y):
        """The four pieces of the definition: eps, x', delta, x''."""
        out = []
        for i, (what, word, c) in enumerate(((((r"\forall\,", INK), (r"\varepsilon", ORANGE), (">0", INK)), W["any"], ORANGE),
                                             (((r"\forall\,x'\in X", INK),), W["any"], INK),
                                             (((r"\exists\,", INK), (r"\delta", BLUE), (">0", INK)), W["exists"], BLUE),
                                             (((r"\forall\,x''\in X", INK),), W["any"], INK))):
            f = parts(*what, size=38)
            w = label(word, 22, MUTED)
            body = VGroup(f.move_to([0, 0.17, 0]), w.move_to([0, -0.28, 0]))
            edge = frame(-1.42, 1.42, -0.52, 0.50, c, 2.6 if c != INK else 1.8).set_fill(BG, opacity=1)      # solid: cards pass over each other
            out.append(Movable(edge, body, at=(self.SLOT[i], y)))
        return out

    def b_order_ask(self):
        # some function on some set (not 1/x: for that one the lower definition fails); delta = 0,1 suits all its points for eps = 0,2
        self.mini = m = Plot(SQUARE, -5.95, 1.72, 6.2, 1.80, numbers_y=False, lo_in=True, p=0.30, d=0.1, e=0.2, top=1.2)
        name_f = self.new(at_mid(tex("f", 34, BLUE), 0.80, 3.28))
        k = m.k
        A = self.cards(self.ROW_A)
        self.A = A
        X = self.new(at_left(row(tex("X:", 36), label(W["domain"], 24, MUTED), buff=0.2), PANEL - 0.6, 3.35))
        name_a = self.new(at_left(label(W["def_a"], 22, MUTED), -6.04, 1.22))
        near = self.new(parts(("|x''-x'|<", INK), (r"\delta", BLUE), size=38))
        at_left(near, -6.04, -2.46)
        far = self.new(parts((r"\Rightarrow\quad |f(x'')-f(x')|<", INK), (r"\varepsilon", ORANGE), size=38))
        at_left(far, near.get_right()[0] + 0.35, -2.46)
        slots = self.new(*[self.dashed(x, self.ROW_B) for x in self.SLOT])
        name_q = self.new(at_left(label(W["def_q"], 22, MUTED), -6.04, -0.40))
        q = self.new(at_left(label(W["ask3"], 26), -6.04, -3.20))
        self.beat("order_ask")
        self.go(on(m, name_f), t=0.6)
        self.go(on(name_a, X), t=0.5)
        self.until_phrase("Ցանկացած դրական էպսիլոնի")
        self.go(on(A[0]), t=0.6)
        self.until_phrase("ցանկացած առաջին կետի")
        self.go(on(A[1]), {k.dot: 1.0}, t=0.5)
        self.go({k.p: 0.60}, t=0.8)
        self.until_phrase("գոյություն ունի դրական դելտա")
        k.d.set_value(0.004)
        self.go(on(A[2]), {k.win: win(1.0, 0.0, 0.3), k.d: 0.1}, t=1.0)
        self.until_phrase("երկրորդ կետը")
        k.run.set_value(-0.9)
        self.go(on(A[3], near), {k.runa: 1.0}, t=0.6)
        self.go({k.run: 0.9}, t=1.3, rate=ease_in_out_sine)
        self.until_phrase("ապա արժեքները տարբերվում են")
        self.go(on(far), {k.band: 1.0, k.box: 1.0}, t=0.7)
        self.go({k.run: -0.9}, t=1.4, rate=ease_in_out_sine)
        self.until_phrase("Իսկ մեզ պետք է մեկ դելտա")
        self.go(on(slots, name_q), t=0.6)
        self.until_phrase("Ո՞րը և ո՞ւր")
        self.go(on(q), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think_now("pause")
        self.leftover = [slots, name_q, q]
        self.names = (name_a, name_q)
        self.X = X

    def dashed(self, x, y):
        m = VMobject(stroke_color=MUTED, stroke_width=2.0)
        x0, x1, y0, y1 = x - 1.42, x + 1.42, y - 0.52, y + 0.50
        m.points = join(dashes([x0, y0], [x1, y0]), dashes([x1, y0], [x1, y1]), dashes([x1, y1], [x0, y1]), dashes([x0, y1], [x0, y0]))
        return m

    def b_order_answer(self):
        B = self.cards(self.ROW_A)
        s = self.SLOT
        name_b = self.new(at_left(label(W["def_b"], 24, INK), -6.04, -0.40))
        wrong = self.new(cross((6.55, self.ROW_B), 0.2, 7))
        who = self.new(*[at_mid(label(W[w], 22, c), x, self.ROW_B - 0.72) for w, c, x in zip(("you", "we", "you", "you"), (MUTED, BLUE, MUTED, MUTED), s)])
        ex1 = self.new(at_left(tex(r"f(x)=x,\quad \delta=1,\ \ \varepsilon=\tfrac12", 32), PANEL - 0.6, 2.60))
        ex2 = self.new(at_left(tex(r"x'=0,\ x''=\tfrac34:\quad \tfrac34<1,\ \ \tfrac34>\tfrac12", 32), PANEL - 0.6, 1.95))
        self.beat("order_answer")
        slots, name_q, q = self.leftover
        k = self.mini.k
        self.go(off(*self.paused, q), {slots.op: win(0.0, 0.4, 1.0), k.runa: 0.0}, on(*B), *[c.to(y=self.ROW_B) for c in B], t=1.0)
        self.until_phrase("կտորը տեղափոխում ենք")
        self.go({B[2].cy: self.ROW_B + 0.62}, off(name_q), t=0.7)
        self.go({B[2].cx: s[1], B[1].cx: s[2]}, t=1.3)
        self.go({B[2].cy: self.ROW_B}, t=0.6)
        self.until_phrase("Ցանկացած դրական էպսիլոնի")
        self.go(*self.pulse(B[0], s=1.06), t=0.8)
        self.until_phrase("գոյություն ունի դրական դելտա")
        self.go(*self.pulse(B[2], s=1.06), t=0.8)
        self.until_phrase("որը հարմար է")
        self.go({k.p: 0.0}, *self.pulse(B[1], B[3], s=1.06), t=1.0)      # one window of fixed width for all points
        self.go({k.p: 1.0}, t=max(1.8, self.time_to("Սա հավասարաչափ") - 0.3), rate=ease_in_out_sine)
        self.until_phrase("Սա հավասարաչափ")
        self.go(on(name_b), {who.op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.until_phrase("Եթե տանեինք ամենասկիզբ")
        self.go({B[2].cx: s[0], B[0].cx: s[1], name_b.op: win(0.0, 0.0, 0.35), who.op: win(0.0, 0.0, 0.35)}, t=1.1)
        self.go(on(wrong, ex1), t=0.5)
        self.until_phrase("պետք է հարմար լիներ")
        self.go(on(ex2), t=0.6)
        self.wait(1.2)
        self.go({B[2].cx: s[1], B[0].cx: s[0]}, {wrong.op: win(0.0, 0.0, 0.4), name_b.op: win(1.0, 0.6, 1.0), who.op: win(1.0, 0.6, 1.0)}, t=1.0)
        self.finish_beat()
        self.clear_all()

    # ================================================================ the segment [1/10, 1]

    def b_segment(self):
        p = self.big_plot(top=12.0, hole=1.0, p=1.0, d=1 / 210)
        k = p.k
        self.readouts(p)
        self.r_gap.digits = 3
        rd = self.new(at_left(tex(r"\delta=\frac1{210}", 36, BLUE), PANEL, 2.42))
        self.r_p = Live(tex("x'=", 36, INK), k.p.get_value, (PANEL, 1.72))
        self.r_gap = Live(label(W["edge"], 22, MUTED), p.gap, (PANEL, 1.12), tint=lambda: blend(INK, RED, p.badness()), gap=0.2, digits=3)
        old, new = self.new(at_mid(tex(r"(0,\,1]", 36), -0.75, 3.42)), self.new(at_mid(tex(r"\left[\tfrac1{10},\,1\right]", 36), -0.75, 3.42))
        fits = self.mark(True, PANEL + 2.1, 2.42)
        bound = self.new(at_mid(tex(r"\left|\frac1{x''}-\frac1{x'}\right|=\frac{|x''-x'|}{x'\,x''}\le 100\,|x''-x'|", 34), -1.50, 0.75))
        choose = self.new(at_mid(parts((r"\delta", BLUE), ("=", INK), (r"\frac{\varepsilon}{100}", ORANGE), size=42), -1.50, -0.45))
        choose[0][2][1:].set_color(INK)                              # only eps itself is ORANGE
        good = self.new(at_left(lines(W["yes_b"], 28), PANEL, -0.55), check((PANEL + 3.2, -0.55)))
        ask = self.new(at_left(tex("?", 64), PANEL + 3.75, -0.52))
        self.beat("segment")
        self.go(on(p, self.fname, old), t=0.5)
        self.until_phrase("կտրենք զրոյի մոտ մասը")
        p.lo_in = False
        self.go({k.lo: 0.1, k.ghost: 1.0, k.hole: 0.0, p.tick(2): 1.0}, {old.op: win(0.0, 0.0, 0.45), new.op: win(1.0, 0.45, 1.0)}, t=1.5)
        p.lo_in = True
        self.go(self.ripple(p.at(0.1)), on(self.r_eps, rd, self.r_p, self.r_gap), {k.win: 1.0, k.dot: 1.0}, t=0.7)
        self.go({k.lens: 1.0}, t=0.8)
        self.until_phrase("Պատուհանը սահում է")
        self.go({k.p: 0.1}, t=max(3.0, self.time_to("ծայրում։", lead=0.0)), rate=ease_in_out_sine)
        self.until_phrase("Այդ կետի համար գտած")
        self.go(*self.pulse(rd), t=0.7)
        self.until_phrase("հարմար է հատվածի")
        self.go(k.p.animate(rate_func=there_and_back).set_value(1.0), {fits.op: win(1.0, 0.75, 1.0)}, t=3.0)      # over all points and back
        self.until_phrase("ցանկացած էպսիլոնի դեպքում")
        self.go({k.lens: 0.0}, {bound.op: win(1.0, 0.45, 1.0)}, t=0.9)
        self.go(on(choose), t=0.5)
        self.until_phrase("ֆունկցիան այստեղ հավասարաչափ")
        self.go(on(good), t=0.6)
        self.until_phrase("Պատահակա՞ն է դա")
        self.go(on(ask), t=0.4)
        self.finish_beat()
        self.clear_all()

    # ================================================================ Cantor's theorem

    SEG = (-6.0, -0.95)                                               # the segment [a, b]
    FIRST = np.array([-5.0, -4.05, -1.65, -3.55, -3.28, -4.9, -3.10, -3.04])        # x'_n of the schematic picture
    WAY = np.array([1, 1, -1, -1, 1, 1, -1, 1])                       # on which side x''_n lies
    CHOSEN = np.array([0, 1, 0, 1, 1, 0, 1, 1])
    C = -3.02
    VALUES = np.array([[0.95, -0.55], [1.10, -0.15], [1.45, 0.05]])   # f(x'), f(x'') of the first pairs
    EPS0 = 0.95

    def proof_picture(self):
        a, b = self.SEG
        n = np.arange(1, 9)
        ys = 1.55 - 0.43 * (n - 1)
        x1, x2 = self.FIRST, self.FIRST + self.WAY * 1.05 / n

        def draw(s, v):
            s["line"].put(strokes([[a, 2.2]], [[b, 2.2]]), stroke=(BLUE, 5.0, v.a))
            s["ends"].put(discs([a, b], 2.2, 0.095), fill=(BLUE, v.a))
            seen = clip01(v.count - (n - 1))
            keep = np.where(self.CHOSEN == 1, 1.0, 1 - 0.86 * v.choose) * seen
            for i in range(8):
                o = keep[i] * v.a
                s[f"w{i}"].put(boxes(max(x1[i] - 1.75 / n[i], a), min(x1[i] + 1.75 / n[i], b), ys[i] - 0.13, ys[i] + 0.13), fill=(BLUE, 0.20 * o * (1 - v.choose)))
                s[f"l{i}"].put(strokes([[x1[i], ys[i]]], [[x2[i], ys[i]]]), stroke=(RED, 2.6, o * 0.8))
                s[f"p{i}"].put(discs(x1[i], ys[i], 0.085 + 0.03 * v.first * self.CHOSEN[i]), fill=(RED, o * mix(1.0, 0.55, v.second * (1 - v.first))))
                s[f"q{i}"].put(discs(x2[i], ys[i], 0.085), fill=(BG, o), stroke=(RED, 2.8, o * mix(1.0, 0.35, v.first)))
            s["cline"].put(dashes([self.C, 2.2], [self.C, mix(2.2, ys[-1] - 0.25, v.c)]), stroke=(INK, 2.4, v.a * clip01(v.c * 4)))
            s["cdot"].put(self.C, 2.2, 0.10, INK, v.c * v.a, glow=0.9)
            # the values: two dots and the fixed length eps_0 beside them
            o = v.values * v.a
            xv = 0.55
            s["vaxis"].put(join(strokes([[xv, -1.55]], [[xv, 2.35]]), strokes([[xv, 2.35], [xv, 2.35]], [[xv - 0.07, 2.22], [xv + 0.07, 2.22]])), stroke=(MUTED, 2.2, 0.9 * o))
            i = min(int(v.which), 1)
            top, low = mix(self.VALUES[i], self.VALUES[i + 1], v.which - i)
            fc = 0.35
            top, low = mix(top, fc + 0.02, v.conv), mix(low, fc - 0.02, v.conv)
            self.now_values = (top, low)
            s["v1"].put(xv, top, 0.09, RED, o, glow=0.7)
            s["v2"].put(discs(xv, low, 0.085), fill=(BG, o), stroke=(RED, 3.2, o))
            s["eps"].put(two_way([xv - 0.38, fc - self.EPS0 / 2], [xv - 0.38, fc + self.EPS0 / 2]), ORANGE, 3.6, o * v.eps, glow=0.4 + 0.9 * v.hot)
        names = [f"{c}{i}" for i in range(8) for c in "wlpq"]
        return Drawn(draw, shapes=("line", "ends", *names, "cline", "vaxis", "v2"), glows=("eps",), dots=("cdot", "v1"), count=0.0, choose=0.0,
                     first=0.0, second=0.0, c=0.0, values=0.0, which=0.0, conv=0.0, eps=0.0, hot=0.0)

    def steps_card(self):
        """The four steps with their numbers; texts and numbers show separately."""
        self.step_y = (2.35, 1.15, 0.05, -1.05)
        texts = (VGroup(label(W["s1"][0], 22), row(label(W["s1"][1], 22), row(tex(r"\delta", 32, BLUE), label(W["s1"][2], 22), buff=0.05), buff=0.12)).arrange(DOWN, buff=0.10, aligned_edge=LEFT),
                 VGroup(label(W["s2"][0], 22), row(label(W["s2"][1], 22), tex("c", 34), label(W["s2"][2], 22), buff=0.12)).arrange(DOWN, buff=0.10, aligned_edge=LEFT),
                 row(tex("c", 34), label(W["s3"], 22), buff=0.12),
                 VGroup(row(tex("c", 34), label(W["s4"][0], 22), buff=0.12), label(W["s4"][1], 22)).arrange(DOWN, buff=0.10, aligned_edge=LEFT))
        self.plates, self.steps = [], []
        for i, (t, y) in enumerate(zip(texts, self.step_y)):
            disc = VMobject(stroke_color=INK, stroke_width=2.4, fill_color=BG, fill_opacity=1).set_points(discs(STEP_X, y, 0.27))
            self.plates.append(self.new(disc, at_mid(tex(str(i + 1), 32), STEP_X, y)))
            self.steps.append(self.new(at_left(t, STEP_X + 0.45, y)))
        return self.plates, self.steps

    def b_cantor(self):
        a, b = self.SEG
        pic = self.proof_picture()
        v = pic.k
        plates, steps = self.steps_card()
        theorem = self.new(at_mid(label(W["theorem"], 22), 0, 3.55))
        ends = self.new(at_mid(tex("a", 34, BLUE), a, 2.62), at_mid(tex("b", 34, BLUE), b, 2.62))
        fixed = self.new(at_mid(row(tex(r"\varepsilon_0>0", 34, ORANGE), label(W["fixed"], 22, MUTED), buff=0.2), 0.80, 2.92))
        n1 = self.new(at_left(tex(r"\exists\,\varepsilon_0>0\ \ \ \forall\,\delta>0\ \ \ \exists\,x',x''\in[a,b]:", 36), -6.55, -2.35))
        n2 = self.new(at_left(parts(("|x''-x'|<", INK), (r"\delta", BLUE), (",", INK), size=36), -6.55, -3.10))
        n3 = self.new(at_left(parts((r"|f(x'')-f(x')|\ge", INK), (r"\varepsilon_0", ORANGE), size=36), -3.75, -3.10))
        m1 = self.new(at_left(tex(r"\delta=1,\ \tfrac12,\ \tfrac13,\ \ldots,\ \tfrac1n,\ \ldots", 36, BLUE), -6.55, -2.35))
        m2 = self.new(at_left(parts(("|x''_n-x'_n|<", INK), (r"\tfrac1n", BLUE), (",", INK), size=36), -6.55, -3.10))
        m3 = self.new(at_left(parts((r"|f(x''_n)-f(x'_n)|\ge", INK), (r"\varepsilon_0", ORANGE), size=36), -3.55, -3.10))
        fx1, fx2 = self.new(tex("f(x')", 28, RED)), self.new(tex("f(x'')", 28, RED))
        e0 = self.new(at_mid(tex(r"\varepsilon_0", 32, ORANGE), -0.20, 0.35))
        for m, j in ((fx1, 0), (fx2, 1)):
            m.add_updater(lambda q, j=j: q.move_to([0.75 + q.width / 2, self.now_values[j], 0]))
        self.beat("cantor")
        self.until_phrase("Կանտորի թեորեմն ասում է", lead=0.6)
        self.go(on(theorem), t=0.6)
        self.go(on(pic, ends), t=0.6)
        self.until_phrase("հատվածում անընդհատ")
        self.go(self.ripple([a, 2.2], BLUE), self.ripple([b, 2.2], BLUE), t=0.7)
        self.until_phrase("Առաջին քայլ", lead=1.0)
        self.go({m.op: win(1.0, 0.15 * i, 0.15 * i + 0.5) for i, m in enumerate(plates)}, t=0.8)
        self.until_phrase("Ենթադրենք հակառակը")
        self.go(on(steps[0]), t=0.5)
        self.until_phrase("գոյություն ունի էպսիլոն")
        self.go(on(fixed, n1), t=0.6)
        self.until_phrase("գոյություն ունի վատ զույգ")
        self.go({v.count: 1.0}, t=0.7)
        self.until_phrase("կետերի հեռավորությունը")
        self.go(on(n2), t=0.5)
        self.until_phrase("բայց արժեքները տարբերվում են")
        self.go(on(n3, fx1, fx2, e0), {v.values: 1.0, v.eps: 1.0}, t=0.7)
        self.until_phrase("Վերցնենք դելտան մեկ")
        self.go({n1.op: win(0.0, 0.0, 0.45), n2.op: win(0.0, 0.0, 0.45), n3.op: win(0.0, 0.0, 0.45), m1.op: win(1.0, 0.45, 1.0),
                 m2.op: win(1.0, 0.45, 1.0), m3.op: win(1.0, 0.45, 1.0)}, t=0.7)
        self.until_phrase("մեկ երկրորդ, մեկ երրորդ")
        self.go({v.count: 2.0, v.which: 1.0}, t=0.8)
        self.go({v.count: 3.0, v.which: 2.0}, t=0.8)
        self.go({v.count: 8.0}, t=1.6, rate=linear)
        self.finish_beat()
        self.proof = dict(pic=pic, theorem=theorem, ends=ends, fixed=fixed, m=(m1, m2, m3), fx=(fx1, fx2), e0=e0)

    def b_gather(self):
        P = self.proof
        v = P["pic"].k
        a, b = self.SEG
        c = self.new(at_mid(tex("c", 36), self.C + 0.28, 2.52))
        g1 = self.new(at_left(tex(r"x'_{n_k}\to c", 38), -6.55, -2.35))
        g2 = self.new(at_left(tex(r"|x''_{n_k}-x'_{n_k}|<\tfrac1{n_k}\to 0\quad\Rightarrow\quad x''_{n_k}\to c", 38), -6.55, -3.10))
        g3 = self.new(at_left(tex(r"a\le x'_{n_k}\le b\quad\Rightarrow\quad a\le c\le b", 38), -6.55, -2.70))
        g4 = self.new(at_left(tex(r"f(x''_{n_k})-f(x'_{n_k})\ \to\ f(c)-f(c)=0", 38), -6.55, -2.35))
        g5 = self.new(at_left(parts((r"|f(x''_{n_k})-f(x'_{n_k})|\ge", INK), (r"\varepsilon_0", ORANGE), (">0", INK), size=38), -6.55, -3.10))
        fc = self.new(at_left(tex("f(c)", 28), 0.78, 0.35))
        word = self.new(at_mid(label(W["contradiction"], 30, RED), 3.45, -2.70))
        clash = self.new(cross((1.05, -2.72), 0.2, 7))
        done = [self.mark(True, 6.72, y) for y in self.step_y]
        self.beat("gather")
        self.go(on(done[0], self.steps[1]), off(*P["m"]), t=0.6)
        self.until_phrase("առաջին կետերից")
        self.go({v.first: 1.0}, t=0.6)
        self.until_phrase("ընտրում ենք ենթահաջորդականություն")
        self.go({v.choose: 1.0}, t=1.0)
        self.until_phrase("որը ձգտում է մի ցե կետի")
        self.go({v.c: 1.0}, {c.op: win(1.0, 0.4, 1.0)}, on(g1), t=1.1)
        self.until_phrase("Նույն զույգերի երկրորդ կետերն")
        self.go({v.first: 0.0, v.second: 1.0}, t=0.6)
        self.until_phrase("քանի որ հեռավորությունը")
        self.go(on(g2), t=0.6)
        self.until_phrase("Երրորդ քայլ")
        self.go(on(done[1], self.steps[2]), off(g1, g2), {v.second: 0.0}, t=0.6)
        self.until_phrase("պարունակում է իր ծայրերը")
        self.go(on(g3), self.ripple([a, 2.2], BLUE), self.ripple([b, 2.2], BLUE), t=0.8)
        self.until_phrase("ուստի ցե կետն էլ")
        self.go(*self.pulse(c, s=1.3), self.ripple([self.C, 2.2]), t=0.8)
        self.until_phrase("Չորրորդ քայլ")
        self.go(on(done[2], self.steps[3]), off(g3), t=0.6)
        self.until_phrase("ֆունկցիան անընդհատ է")
        self.go(on(g4), off(*P["fx"]), {v.conv: 1.0}, {fc.op: win(1.0, 0.6, 1.0)}, t=1.5)
        self.until_phrase("Բայց այն միշտ առնվազն")
        self.go(on(g5), {v.hot: 1.0}, t=0.7)
        self.go(*self.pulse(P["e0"], s=1.25), t=0.7)
        self.until_phrase("Հակասություն")
        self.go(on(clash, word, done[3]), t=0.5)
        self.finish_beat()
        self.leftover = [c, g4, g5, fc, word, clash, P["pic"], P["ends"], P["fixed"], P["e0"], P["theorem"]]
        self.done = done

    # ================================================================ stop 4: where does it stop for 1/x?

    def row_picture(self):
        """The pairs 1/n, 1/(n+1) on (0, 1]."""
        a, b = self.SEG
        n = np.arange(1, 26)
        ys = np.where(n <= 8, 1.55 - 0.42 * (n - 1), 1.55 - 0.42 * 7)
        x1, x2 = a + (b - a) / n, a + (b - a) / (n + 1)

        def draw(s, v):
            s["line"].put(strokes([[a, 2.2]], [[b, 2.2]]), stroke=(BLUE, 5.0, v.a))
            s["end"].put(discs(b, 2.2, 0.095), fill=(BLUE, v.a))
            o = clip01(v.count - (n - 1))
            see = (o > 0.02) & (n <= 8)
            s["seg"].put(strokes(np.stack([x1[see], ys[see]], 1), np.stack([x2[see], ys[see]], 1)) if see.any() else NOTHING, stroke=(RED, 2.6, 0.8 * v.a))
            s["p"].put(discs(x1[see], ys[see], 0.075) if see.any() else NOTHING, fill=(RED, v.a))
            s["q"].put(discs(x2[see], ys[see], 0.075) if see.any() else NOTHING, fill=(BG, v.a), stroke=(RED, 2.8, v.a))
            s["cline"].put(dashes([a, 2.1], [a, mix(2.1, -1.7, v.c)]), stroke=(INK, 2.4, v.a * clip01(v.c * 4)))
            s["hole"].put(discs(a, 2.2, 0.105), fill=(BG, v.a), stroke=(RED if v.bad > 0.5 else BLUE, 3.4 + 1.6 * v.bad, v.a))
            s["brace"].put(join(strokes([[a, 1.96]], [[mix(a, b, v.brace), 1.96]])), stroke=(INK, 5.0, 0.9 * v.a * clip01(v.brace * 5)))
        return Drawn(draw, shapes=("line", "brace", "end", "cline", "seg", "p", "q", "hole"), count=0.0, c=0.0, bad=0.0, brace=0.0)

    def b_break_ask(self):
        a, b = self.SEG
        pic = self.row_picture()
        ends = self.new(at_mid(tex("0", 32, BLUE), a, 2.62), at_mid(tex("1", 32, BLUE), b, 2.62))
        name = self.new(at_mid(tex(r"f(x)=\frac1x,\quad (0,\,1]", 36, BLUE), -3.45, 3.35))
        pairs = self.new(at_left(tex(r"x'_n=\frac1n,\qquad x''_n=\frac1{n+1}", 36, RED), -6.3, -2.35))
        ask = self.new(at_left(label(W["ask4"], 26), STEP_X - 0.27, 3.30))
        self.beat("break_ask")
        self.go(off(*self.leftover, *self.done), t=0.6)
        self.until_phrase("մեկ բաժանած իքսի համար")
        self.go(on(pic, ends, name), t=0.6)
        self.until_phrase("Վատ զույգերն արդեն գիտեք")
        self.go({pic.k.count: 8.0}, on(pairs), t=1.4, rate=linear)
        self.until_phrase("Ո՞ր քայլում է")
        self.go(on(ask), t=0.4)
        self.until_phrase("Դադար տվեք")
        self.think_now("pause")
        self.brk = dict(pic=pic, ends=ends, name=name, pairs=pairs, ask=ask)

    def b_break_answer(self):
        T = self.brk
        k = T["pic"].k
        a, b = self.SEG
        marks = [self.mark(i < 2, 6.72, y) for i, y in enumerate(self.step_y[:3])]
        c = self.new(at_left(tex(r"c=0\notin(0,\,1]", 38, RED), -4.1, -0.35))
        ring = self.new(frame(STEP_X - 0.38, 6.98, self.step_y[1] - 0.52, self.step_y[1] + 0.52, INK, 2.2))
        wild = self.new(at_left(tex(r"f(x'_n)=n\to\infty", 36, MUTED), PANEL + 0.55, -2.25))
        tame = self.new(at_left(tex(r"0<x''_n<x'_n\le 1", 36), PANEL + 0.55, -2.95))
        self.beat("break_answer")
        self.go(off(*self.paused, T["ask"]), on(*marks), {self.steps[3].op: 0.3, self.plates[3].op: 0.3}, t=0.6)
        self.until_phrase("Զույգերը ձգտում են զրոյի")
        self.go({k.c: 1.0}, t=1.0)
        self.until_phrase("իսկ զրոն մեր բազմությանը")
        self.go({k.bad: 1.0}, on(c), self.ripple([a, 2.2], RED), t=0.8)
        self.until_phrase("Երկրորդ քայլը ճիշտ է")
        self.go(on(ring), t=0.5)
        self.until_phrase("արժեքներն անսահմանափակ են")
        self.go(on(wild), t=0.5)
        self.until_phrase("կետերի համար")
        self.go(on(tame), {k.brace: 1.0}, t=0.9)
        self.finish_beat()
        self.clear_all()

    # ================================================================ stop 5: the slip about the root

    def b_slip_ask(self):
        self.root = r = Plot(ROOT, PX, PY, WIDE, HIGH, lo_in=True, top=1.12, steps=(1,), graph=0.02, p=0.0, d=0.5,
                             ticks=((1 / 3, r"\frac13"), (1.0, "1"), (0.25, r"\frac14"), (0.5, r"\frac12")))
        r.tick(0).set_value(0.0), r.tick(2).set_value(0.0), r.tick(3).set_value(0.0)
        name = self.new(at_mid(tex(r"f(x)=\sqrt x,\quad [0,\,1]", 36, BLUE), -2.6, 3.42))
        head = self.new(at_left(label(W["slip"], 30), PANEL, 3.30))
        c = W["claim"]
        so = label(c[2], 24)
        text = VGroup(label(c[0], 24), label(c[1].strip(), 24), row(so, label(c[3], 24), buff=0.12), label(c[4], 24)).arrange(DOWN, buff=0.11, aligned_edge=LEFT)
        at_left(text, PANEL + 0.2, 1.98)
        claim = self.new(text, around(text, 0.2, color=MUTED))
        eps = self.new(at_left(tex(r"\varepsilon=\tfrac12", 40, ORANGE), PANEL, 0.42))
        cand = []
        for i, t in enumerate((r"\delta=\frac14", r"\delta=\frac12")):
            x = PANEL + 0.82 + 2.35 * i
            m = at_mid(tex(t, 38, BLUE), x, -0.62)
            cand.append(self.new(m, frame(x - 0.82, x + 0.82, -1.10, -0.14, BLUE, 2.2)))
        pair = self.new(at_left(tex(r"x'=0,\quad x''=\frac13", 36), -2.15, -0.75))
        ask = self.new(at_left(label(W["ask5"], 24), PANEL, -1.45))
        value = self.new(at_left(tex(r"\sqrt{\tfrac13}\approx 0{,}58>\tfrac12", 36), -2.15, -1.55))

        def draw(s, v):
            q = np.array([0, 1 / 3])
            s["tangent"].put(strokes([[PX, PY - 0.05]], [[PX, mix(PY, PY + 2.3, v.tan)]]), INK, 4.0, v.a * clip01(v.tan * 4) * v.tana, glow=0.8)
            color = blend(INK, RED, v.red)
            s["pts"].put(discs(r.x(q), r.y(np.sqrt(q)), 0.095) if v.pair > 0.01 else NOTHING, fill=(color, v.pair * v.a))
            s["guide"].put(dashes([float(r.x(1 / 3)), PY], [float(r.x(1 / 3)), float(r.y(np.sqrt(1 / 3))) - 0.1], 0.14), stroke=(color, 2.0, 0.75 * v.pair * v.a))
            if v.legs > 0.004:                                       # the distance of two points and the difference of their values
                p0 = r.k.p.get_value()
                one, two = r.at(p0 + r.k.run.get_value() * r.k.d.get_value())[:2], r.at(p0)[:2]
                s["legs"].put(strokes([one, [two[0], one[1]]], [[two[0], one[1]], two]), INK, 3.6, v.legs * v.a, glow=0.6)
            else:
                s["legs"].clear()
        marks = Drawn(draw, shapes=("guide", "pts"), glows=("tangent", "legs"), tan=0.0, tana=1.0, pair=0.0, red=0.0, legs=0.0)
        self.beat("slip_ask")
        self.go(on(head), t=0.5)
        self.until_phrase("Վերցնենք քառակուսի արմատը")
        self.go(on(r, name), {r.k.graph: 1.0}, t=1.3)
        self.until_phrase("Ահա մի դատողություն")
        self.go(on(claim), t=0.6)
        self.until_phrase("շոշափողն ուղղաձիգ է")
        self.go({marks.op: win(1.0, 0.0, 0.1), marks.k.tan: 1.0}, t=0.9)
        self.until_phrase("Փորձենք երկու դելտա")
        self.go(on(eps), {marks.k.tana: 0.35}, t=0.5)
        self.go(on(cand[0]), t=0.4)
        self.go(on(cand[1]), t=0.4)
        self.until_phrase("հերքում զրո և մեկ երրորդ")
        self.go(on(pair, value, ask), {marks.k.pair: 1.0, r.tick(0): 1.0}, t=0.7)
        self.until_phrase("Դադար տվեք")
        self.think_now("pause")
        self.slip = dict(name=name, head=head, claim=claim, so=so, eps=eps, cand=cand, pair=pair, value=value, marks=marks, ask=ask)

    def b_slip_answer(self):
        r, T = self.root, self.slip
        k, m = r.k, T["marks"].k
        x = [PANEL + 0.82 + 2.35 * i for i in (0, 1)]
        no, yes = self.new(cross((x[1] + 1.08, -0.62), 0.15)), self.new(check((x[0] + 1.10, -0.62), 40))
        inside = self.new(at_left(tex(r"\frac13<\frac12", 36, RED), x[1] - 0.6, -1.72))
        proof = self.new(at_mid(tex(r"x''\ge x':\quad (\sqrt{x''}-\sqrt{x'})^2\le(\sqrt{x''}-\sqrt{x'})(\sqrt{x''}+\sqrt{x'})=x''-x'", 34), -1.4, -3.42))
        pieces = parts((r"|\sqrt{x''}-\sqrt{x'}|", INK), (r"\le", INK), (r"\sqrt{|x''-x'|}", INK), (r"<\sqrt{\delta}", INK), size=31)
        root_ = self.new(at_left(pieces, PANEL, -1.72))
        line = self.marker()
        square = self.new(at_left(parts((r"\delta", BLUE), ("=", INK), (r"\varepsilon", ORANGE), ("^2", ORANGE), size=42), PANEL, -2.48))
        half = self.new(at_mid(tex(r"\frac12", 30, ORANGE), PX - 0.36, 0))
        half.move_to([PX - 0.36, float(r.y(0.5)), 0])
        so = T["so"]
        strike = VMobject(stroke_color=RED, stroke_width=5)
        strike.points = strokes([[so.get_left()[0] - 0.06, so.get_center()[1]]], [[so.get_right()[0] + 0.06, so.get_center()[1]]])
        strike = self.new(strike)
        self.allow_overlap(strike)
        self.beat("slip_answer")
        self.go(off(*self.paused, T["ask"]), on(no), {m.tana: 0.0}, t=0.6)
        self.until_phrase("Կետերի հեռավորությունը")
        self.go({k.win: 1.0, k.dot: 1.0, r.tick(3): 1.0}, on(inside), t=0.8)
        self.until_phrase("բայց մեկ երրորդի արմատը")
        self.go({k.band: 1.0, k.box: 1.0, m.red: 1.0}, on(half), t=0.8)
        self.until_phrase("Իսկ մեկ քառորդը հարմար է")
        self.go({k.d: 0.25, m.red: 0.0, r.tick(2): win(1.0, 0.5, 1.0), r.tick(3): 0.0}, on(yes), off(inside), t=1.0)
        self.wait(0.3)
        self.go({k.p: 0.92, m.pair: win(0.0, 0.0, 0.25), r.tick(0): win(0.0, 0.0, 0.25), r.tick(2): win(0.0, 0.0, 0.25)}, {q.op: win(0.0, 0.0, 0.2) for q in (half, T["pair"], T["value"])}, t=2.4, rate=ease_in_out_sine)
        self.until_phrase("Արմատների տարբերությունը")
        self.under(line, pieces[0], at_once=True)
        k.run.set_value(-0.96)
        self.go(on(root_, proof), t=0.7)
        self.go({line.op: 1.0, k.runa: 1.0, m.legs: 1.0}, t=0.6)
        self.until_phrase("մեծ չէ հեռավորության")
        self.go({k.run: -0.12}, {t_: win(q_, 0.05, 0.35) for t_, q_ in self.under(line, pieces[2]).items()}, t=2.4, rate=ease_in_out_sine)
        self.until_phrase("բավական է դելտան վերցնել")
        self.go(on(square), self.under(line, pieces[3]), t=0.7)
        self.until_phrase("էպսիլոնի քառակուսին")
        self.go(*self.pulse(square, s=1.15), {line.op: win(0.0, 0.6, 1.0), k.runa: win(0.0, 0.6, 1.0), m.legs: win(0.0, 0.6, 1.0)}, t=1.0)
        self.until_phrase("Սխալը")
        so_red = on(strike)
        self.go(so_red, {m.tana: 1.0}, t=0.6)
        self.go(*self.pulse(T["claim"], s=1.04), t=0.8)
        self.finish_beat()
        self.clear_all()

    # ================================================================ stop 6: one function, three sets

    def b_task_ask(self):
        self.sq = q = Plot(SQUARE, PX, PY, WIDE / 3.7, HIGH, hi=1e6, lo_in=True, right=3.7, top=13.0, graph=0.02, ends=0.0,
                           ticks=((1, "1"), (2, "2"), (3, "3")))
        name = self.new(at_mid(tex("f(x)=x^2", 38, BLUE), -2.6, 3.42))
        head = self.new(at_left(label(W["last"], 30), PANEL, 3.30))
        where = self.new(at_left(label(W["where"], 22), PANEL, 2.66))
        sets, boxes_ = [], []
        for i, t in enumerate((r"[0,\,10]", r"(0,\,1)", r"\mathbb R")):
            y = 1.95 - 0.72 * i
            sets.append(self.new(at_left(tex(t, 40), PANEL + 0.2, y)))
            boxes_.append(self.new(frame(PANEL + 2.65, PANEL + 3.23, y - 0.27, y + 0.27, MUTED, 2.0)))
        bad = self.new(at_left(row(label(W["bad"], 24, RED), tex(r"n,\ \ n+h", 38), buff=0.3), PANEL + 0.0, -0.55))
        h = self.new(at_left(tex(r"h=\ ?", 40), PANEL + 0.2, -1.30))
        self.beat("task_ask")
        self.go(on(head), t=0.5)
        self.go(on(q, name), {q.k.graph: 1.0}, t=1.2)
        self.until_phrase("զրոյից տասը հատվածում")
        self.go(on(sets[0], boxes_[0]), t=0.5)
        self.until_phrase("զրոյից մեկ բաց միջակայքում")
        self.go(on(sets[1], boxes_[1]), t=0.5)
        self.until_phrase("ամբողջ թվային առանցքի վրա")
        self.go(on(sets[2], boxes_[2]), t=0.5)
        self.until_phrase("Որտե՞ղ է այն")
        self.go(on(where), t=0.5)
        self.until_phrase("վատ զույգ կազմեք")
        self.go(on(bad), t=0.5)
        self.until_phrase("ընտրեք հաշը")
        self.go(on(h), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think_now("pause")
        self.last = dict(name=name, head=head, where=where, sets=sets, boxes=boxes_, bad=bad, h=h)

    def b_task_answer(self):
        q, T = self.sq, self.last
        x = PANEL + 2.94
        marks = [self.new(check((x, 1.95 - 0.72 * i), 40) if i < 2 else cross((x, 1.95 - 0.72 * i), 0.15)) for i in range(3)]
        f9 = self.new(at_mid(tex(r"|x''^2-x'^2|=|x''+x'|\cdot|x''-x'|\le 20\,|x''-x'|,\qquad \delta=\frac{\varepsilon}{20}", 36), -2.0, -3.38))
        inside = self.new(at_mid(tex(r"(0,\,1)\subset[0,\,10],\qquad \delta=\frac{\varepsilon}{20}", 38), -2.6, -3.38))
        h = self.new(at_left(parts(("h=", INK), (r"\frac1n", RED), size=40), PANEL + 0.2, -1.30))
        diff = self.new(at_mid(tex(r"\left(n+\tfrac1n\right)^2-n^2=2+\tfrac1{n^2}>2", 38), -3.0, -3.38))
        eps = self.new(at_left(tex(r"\varepsilon=2:\quad \tfrac1n<\delta,\ \ n>\tfrac1\delta", 36), PANEL + 0.2, -2.05))
        y2 = -2.95
        disc = VMobject(stroke_color=INK, stroke_width=2.4, fill_color=BG, fill_opacity=1).set_points(discs(STEP_X, y2, 0.27))
        step2 = self.new(disc, at_mid(tex("2", 32), STEP_X, y2), at_left(VGroup(label(W["s2"][0], 22), row(label(W["s2"][1], 22), tex("c", 34), label(W["s2"][2], 22), buff=0.12))
                                                                             .arrange(DOWN, buff=0.10, aligned_edge=LEFT), STEP_X + 0.45, y2), cross((6.74, y2), 0.17))
        away = self.new(at_left(tex(r"n\to+\infty", 38), PANEL + 0.2, -2.05))
        ns = np.array([1, 2, 3])

        def draw(s, v):
            for i, m in enumerate(ns):
                o = float(clip01(v.u - i)) * v.a
                p0, p1 = q.at(m)[:2], q.at(m + 1 / m)[:2]
                corner = np.array([p1[0], p0[1]])
                s[f"leg{i}"].put(join(dashes(p0, corner, 0.12), strokes([corner], [p1])), stroke=(RED, 3.2, o))
                s[f"dots{i}"].put(discs([p0[0], p1[0]], [p0[1], p1[1]], 0.085), fill=(RED, o * (1 - 0.55 * v.fly)))
            for j, name in enumerate(("fly0", "fly1")):             # one pair after the other leaves the picture along the graph
                z = v.m - 1.3 * j
                w = z + 1 / max(z, 1.0)
                o = v.a * v.fly * float(clip01((z - 1.0) / 0.25)) * float(clip01((q.right - w) / 0.25))
                ends = np.array([q.at(z)[:2], q.at(min(w, q.right))[:2]])
                s[name].put(discs(ends[:, 0], ends[:, 1], 0.105) if o > 0.01 else NOTHING, fill=(RED, o))
                s[name + "g"].put(strokes([ends[0]], [ends[1]]) if o > 0.01 else NOTHING, RED, 4.0, o, glow=1.0)
        pairs = Drawn(draw, shapes=[*[f"{c}{i}" for i in range(3) for c in ("leg", "dots")], "fly0", "fly1"], glows=("fly0g", "fly1g"), u=0.0, m=1.0, fly=0.0)
        line = self.marker(RED, 2.4, 0.25)

        def small(s, v):
            """(0, 1) on the axis and the piece of the graph over it."""
            z = np.linspace(0, 1, 40)
            s["bar"].put(strokes([q.at(0, 0)[:2]], [q.at(1, 0)[:2]]), INK, 5.0, v.a, glow=0.7)
            s["piece"].put(corners(np.stack([q.x(z), q.y(z**2)], 1)), INK, 5.0, v.a, glow=0.5)
            s["holes"].put(discs([q.x(0), q.x(1)], [q.y0, q.y0], 0.085), fill=(BG, v.a), stroke=(INK, 3.0, v.a))
        unit = Drawn(small, shapes=("holes",), glows=("piece", "bar"))
        unit.add(unit.shapes["holes"])                               # on top of the bar
        names = []
        for i, (m, t) in enumerate(((1, "3"), (2, r"2{,}25"), (3, r"\approx 2{,}11"))):
            p0, p1 = q.at(m), q.at(m + 1 / m)
            names.append(self.new(at_left(tex(t, 32, RED), p1[0] + 0.14, (p0[1] + p1[1]) / 2 - 0.05)))
        self.beat("task_answer")
        self.go(off(*self.paused), on(marks[0]), t=0.5)
        self.until_phrase("Կանտորի թեորեմով")
        self.go(on(f9), t=0.6)
        self.until_phrase("Բաց միջակայքում՝ նույնպես")
        self.go(on(marks[1], unit), t=0.6)
        self.until_phrase("նույն հատվածի մասն է")
        self.go({f9.op: win(0.0, 0.0, 0.45), inside.op: win(1.0, 0.45, 1.0)}, t=0.8)
        self.until_phrase("Ամբողջ առանցքի վրա՝ ոչ")
        self.go(on(marks[2]), off(unit, inside), t=0.6)
        self.until_phrase("Վերցնենք հաշը")
        self.go({T["h"].op: win(0.0, 0.0, 0.45), h.op: win(1.0, 0.45, 1.0)}, on(pairs), t=0.7)
        for i in range(3):
            self.go({pairs.k.u: i + 1.0}, {names[i].op: win(1.0, 0.4, 1.0)}, t=0.7)
        self.until_phrase("բայց քառակուսիները")
        self.go(on(diff), t=0.6)
        self.go(on(eps), t=0.5)
        self.until_phrase("Ապացույցը կանգ է առնում")
        self.go(on(step2), t=0.6)
        self.until_phrase("կետերը գնում են անվերջություն")
        self.go({eps.op: win(0.0, 0.0, 0.25), away.op: win(1.0, 0.25, 0.5), pairs.k.fly: win(1.0, 0.0, 0.15), pairs.k.m: win(5.1, 0.0, 1.0, linear)}, t=2.5)
        self.until_phrase("և զուգամետ ենթահաջորդականություն")
        self.under(line, step2[2][0], at_once=True, low=0.03)
        line.k.x1.set_value(line.k.x0.get_value() + 0.05)
        self.go({line.op: win(1.0, 0.0, 0.2), line.k.x1: step2[2][0].get_right()[0]}, t=1.4)
        self.until_phrase("գոյություն չունի")
        self.go(*self.pulse(step2[3], s=1.3), t=0.9)
        self.finish_beat()
        self.clear_all()

    # ================================================================ takeaway and the open question

    def takeaway_rows(self):
        def chip(t, c, x, y):
            return VGroup(frame(x - 0.42, x + 0.42, y - 0.33, y + 0.33, c, 2.2), at_mid(tex(t, 34, c), x, y))
        x0 = -5.15
        ys = (1.75, 0.45, -0.85, -2.25)
        r1 = [chip(r"\varepsilon", ORANGE, x0, ys[0]), chip("x'", INK, x0 + 1.05, ys[0]), chip(r"\delta", BLUE, x0 + 2.10, ys[0])]
        r2 = [chip(r"\varepsilon", ORANGE, x0, ys[1]), chip(r"\delta", BLUE, x0 + 1.05, ys[1]), chip("x'", INK, x0 + 2.10, ys[1]), chip("x''", INK, x0 + 3.15, ys[1])]
        r1.append(chip("x''", INK, x0 + 3.15, ys[0]))
        one, one_ = self.new(*r1), self.new(at_left(label(W["t1"], 28), x0 + 4.05, ys[0]))
        two, two_ = self.new(*r2), self.new(at_left(label(W["t2"], 28), x0 + 4.05, ys[1]))
        implies = self.new(at_mid(tex(r"\Uparrow", 40), x0 + 5.6, (ys[0] + ys[1]) / 2))
        t3 = W["t3"]

        def pair(s, v):
            """A bad pair: the points come closer (w), the difference of the values stays."""
            a, b = np.array([v.x - 0.20 * v.w, v.y - 0.24]), np.array([v.x + 0.20 * v.w, v.y + 0.24])
            s["line"].put(strokes([a], [b]), stroke=(RED, 2.6, v.a))
            s["dots"].put(discs([a[0], b[0]], [a[1], b[1]], 0.085), fill=(RED, v.a))
        icon = Drawn(pair, shapes=("line", "dots"), x=x0 - 0.05, y=ys[2], w=1.0)
        whole = row(row(label(t3[0], 28), tex(r"\varepsilon", 36, ORANGE), label(t3[1], 28), buff=0.14), row(label(t3[2], 28), tex(r"\delta", 36, BLUE), label(t3[3], 28), buff=0.14),
                    buff=0.14)
        at_left(whole, x0 + 0.75, ys[2])
        three, three_ = self.new(whole[0]), self.new(whole[1])
        t4 = W["t4"]
        four_ = VGroup(row(tex("[a,b]", 36), label(t4[0], 28), buff=0.2), row(tex(r"\Rightarrow", 36), label(t4[1], 28), buff=0.2)).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        at_left(four_, x0 - 0.35, ys[3])
        four = self.new(four_, around(four_, 0.18, color=INK, width=2.2))
        head = self.new(at_left(label(W["sum_up"], 30, MUTED), x0 - 0.35, 2.85))
        return SimpleNamespace(head=head, one=one, one_=one_, two=two, two_=two_, implies=implies, icon=icon, three=three, three_=three_, four=four)

    def b_takeaway(self):
        c = self.takeaway_rows()
        self.beat("takeaway")
        self.go(on(c.head), t=0.5)
        self.until_phrase("Անընդհատության դեպքում")
        self.go(on(c.one, c.one_), t=0.7)
        self.until_phrase("կախված լինել կետից")
        self.go(*self.pulse(c.one[1], c.one[2], s=1.14), t=1.0)      # x' stands before delta
        self.until_phrase("հավասարաչափ անընդհատության դեպքում")
        self.go(on(c.two, c.two_), t=0.7)
        self.until_phrase("մեկ դելտան հարմար է")
        self.go(*self.pulse(c.two[1], s=1.14), t=0.7)
        self.until_phrase("բոլոր զույգերին")
        self.go(on(c.implies), *self.pulse(c.two[2], c.two[3], s=1.14), t=0.9)
        self.until_phrase("Հերքելու համար")
        self.go(on(c.icon, c.three, c.three_), t=0.7)
        self.until_phrase("մեկ էպսիլոն")
        self.go(*self.pulse(c.three[0][1], s=1.5), t=0.9)
        self.until_phrase("վատ զույգեր")
        self.go({c.icon.k.w: 0.45}, t=1.0)
        self.until_phrase("ցանկացած դելտայի")
        self.go({c.icon.k.w: 0.12}, *self.pulse(c.three_[0][1], s=1.5), t=1.1)
        self.until_phrase("Իսկ հատվածում բավական է")
        self.go(on(c.four), {c.icon.k.w: 1.0}, t=0.8)
        self.finish_beat()
        self.summary = c

    def b_closing(self):
        c, z = self.summary, 0.92                                    # the card becomes narrow and high: readable on a phone
        places = ((c.head, -6.55, 3.22), (c.one, -6.55, 2.42), (c.one_, -6.55, 1.72), (c.implies, -5.35, 1.20), (c.two, -6.55, 0.62), (c.two_, -6.55, -0.08),
                  (c.three, -5.80, -0.86), (c.three_, -5.80, -1.36), (c.four, -6.60, -2.52))
        words = (c.one_, c.two_, c.implies, c.three, c.three_)       # they go and come back at their new places, the rest glides
        moves = [m.animate.scale(z).move_to([x_ + m.width * z / 2, y_, 0]) for m, x_, y_ in places if m not in words]
        divider = VMobject(stroke_color=MUTED, stroke_width=2.0)
        divider.points = strokes([[0.12, -3.2]], [[0.12, 3.4]])
        divider = self.new(divider)
        x = 0.52
        head = self.new(at_left(label(W["home"], 28), x, 2.55))
        note = self.new(at_left(label(W["comments"], 22, MUTED), x, 1.98))
        f = self.new(at_left(tex(r"f(x)=\sin\left(x^2\right),\quad x\in\mathbb R", 42, BLUE), x, 0.85))
        lim = self.new(at_left(tex(r"-1\le f(x)\le 1", 38), x, -0.05))
        q = self.new(at_left(label(W["home_q"], 30), x, -1.15))
        self.beat("closing")
        self.go(off(*words), t=0.4)
        for m, x_, y_ in places:
            if m in words:
                m.scale(z).move_to([x_ + m.width / 2, y_, 0])
        self.go(*moves, {c.icon.k.x: -6.25, c.icon.k.y: -1.11}, {m.op: win(1.0, 0.6, 1.0) for m in words}, t=1.1)
        self.go(on(divider, head, note), t=0.7)
        self.until_phrase("Իքսի քառակուսու սինուսը")
        self.go(on(f), t=0.7)
        self.until_phrase("սահմանափակ է")
        self.go(on(lim), t=0.6)
        self.until_phrase("Հավասարաչափ անընդհա՞տ")
        self.go(on(q), t=0.6)
        self.finish_beat(hold=CLOSING_HOLD)
