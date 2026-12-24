"""The area that draws its own graph: the integral as a function of its upper end and the Newton-Leibniz formula (script:
math_analysis/active_videos/newton_leibniz/PLAN.md, version 2; narration narration/ma_newton_leibniz.hy.json, 22 beats; after Musoyan,
part 1, sections 5.5-5.6). Sequel of ma_darboux_narrated.py.

The right wall of an area moves and the area draws a graph below; where is it highest (stop 1); the sweep under the cosine (the high
point); one narrow strip between two columns (stop 2); the derivative of the area function is the function; a jump (stop 3); any
antiderivative is the same graph shifted, the formula; 1/3 and the sine; the arch of the sine (stop 4); a friend's -2 (stop 5); water in
a tank (stop 6); takeaway and an open question.

Steps (from animations/; heavy ones on the render bench, see the orders of the series):
    python tools/non_essential/check_anchors.py scenes/ma_newton_leibniz_narrated.py narration/ma_newton_leibniz.hy.json
    python tools/non_essential/draft_narration.py narration/ma_newton_leibniz.hy.json
    NARRATION_DRAFT=1 python tools/non_essential/layout_check.py scenes/ma_newton_leibniz_narrated.py MaNewtonLeibnizNarrated
    NARRATION_DRAFT=1 MA_FROM=sweep MA_TO=read python tools/render_check.py scenes/ma_newton_leibniz_narrated.py MaNewtonLeibnizNarrated
MA_FROM / MA_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations.
Length follows the narration, at most 9 min with the pauses (THINK) and holds (HOLD) of PLAN.md. The pictures are in ma_newton_leibniz_stage.py.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_newton_leibniz_stage import (  # noqa: E402
    ARCH, BG, BLUE, COSINE, FLOW, FOOT, INK, LOW1, LOW2, MID, MUTED, ORANGE, PANEL, PARABOLA, STEP, TOP1, WAVE, WIDE, X0,
    AreaBase, Bars, Drawn, Duo, Lens, Live, Runner, Tank, VGroup, around, arrow, at_left, at_mid, boxes, calm, card_picture, check, clip01, corners,
    cross, dashes, discs, ease_in_out_sine, fit, guides, hook_columns, join, label, lines, lit, mix, off, on, parts, poles, row, side_strips, still, strike,
    strokes, tex, tex_groups, there_and_back, win,
)
from manim import DOWN, LEFT  # noqa: E402

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": ("Մակերեսը գծում է", "իր գրաֆիկը"),
    "pause": "Դադար տվեք և մտածեք", "pause_choose": "Դադար տվեք և ընտրեք", "pause_count": "Դադար տվեք և հաշվեք",
    "pause_find": "Դադար տվեք և ստուգեք", "pause_solve": "Դադար տվեք և լուծեք",
    "abc": ("ա)", "բ)", "գ)"),
    # the rule
    "area_fn": "մակերեսի ֆունկցիա",
    "x_is": "պատի տեղը", "t_is": "ինտեգրալի տակի տառը",
    # stop 1
    "q1": ("Որտե՞ղ է մակերեսի", "ֆունկցիան ամենամեծը"),
    "at_point": "կետում",
    "added": "շերտը գումարվում է", "taken": "շերտը հանվում է",
    "sine": "սինո՞ւս",
    "high": "վերևի բարձրությունը", "steep": "ներքևի թեքությունը",
    # stop 2
    "strip_area": "շերտի մակերեսը",
    "q2": "Ո՞ր երկու թվի միջև է",
    "col_areas": "սյուների մակերեսներն են",
        "cond52": ("f-ն ինտեգրելի է", "հատվածում և անընդհատ է x կետում"),
    "t51": "Թեորեմ 5.1", "t52": "Թեորեմ 5.2", "t61": "Թեորեմ 6.1",
    # stop 3
    "q3": ("Ի՞նչ կլինի մակերեսի", "ֆունկցիայի հետ մեջտեղում"),
    "o3": (("թռիչք",), ("անկյուն",), ("ողորկ՝ ո՛չ թռիչք,", "ո՛չ անկյուն")),
    "f_int": "f-ն ինտեգրելի է", "F_cont": "F-ն անընդհատ է ամենուր", "f_cont": "f-ն անընդհատ է x կետում",
    # the formula
    "cond61": ("f-ն անընդհատ է", "հատվածում"),
    "anti": "F-ը f-ի նախնական է", "anti2": ("Φ-ն f-ի նախնական է", "հատվածում"),
    "lagrange": "Լագրանժի թեորեմ",
    "nl": "Նյուտոն-Լայբնիցի բանաձև",
    # stop 4 and 5
    "q4": "Հաշվեք մակերեսը",
    "positive": "դրական մակերես",
    "friend": "Ընկերոջս լուծումը",
    "q5": "Ո՞ր քայլն է սխալ",
    "steps": ("ածանցումը", "հանումը", "բանաձևի կիրառումը"),
    "unbounded": "սահմանափակ չէ", "no_int": "գոյություն չունի", "two_parts": "երկու առանձին կտոր",
    "enough": ("Մեր բանաձևի համար բավական է", "անընդհատությունն ամբողջ", "հատվածում"),
    # stop 6
    "last": "Վերջին խնդիրը",
    "minutes": "րոպե", "rate": "լիտր/րոպե", "litres": "լիտր",
    "in": "լցվում է", "out": "դուրս է հոսում",
    "cont4": ("անընդհատ է", "հատվածում"),
    "q6": ("Ամենաշատը քանի՞ լիտր ջուր", "կլինի տարայում"),
    "no_start": "մոռացվել է սկիզբը", "added_too": "գումարվել է նաև դուրս հոսածը",
    # cards
    "c1": "առանցքից վերև՝ պլյուս, ներքև՝ մինուս",
    "c2": ("Եթե f-ն ինտեգրելի է", "հատվածում", "և անընդհատ է x կետում, ապա"),
    "c3": ("Եթե f-ն անընդհատ է", "հատվածում,", "և Φ-ն նրա նախնականն է, ապա"),
    "home": "Մի հարց տանը մտածելու համար",
    "changed": "փոխված ֆունկցիան",
    "h1": "1. Կփոխվի՞ մակերեսի ֆունկցիան", "h2": "2. Ճի՞շտ է այս հավասարությունը",
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
    "credit": "Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1",
}

BEATS = ["hook", "rule", "predict_ask", "sweep", "read", "strip_ask", "strip_answer", "thinner", "theorem", "jump_ask", "jump_answer", "constant",
         "formula", "harvest", "arch_ask", "arch_answer", "slip_ask", "slip_answer", "task_ask", "task_answer", "takeaway", "closing"]
CHAPTERS = ["hook", "rule", "strip_ask", "theorem", "jump_ask", "constant", "harvest", "arch_ask", "slip_ask", "task_ask", "takeaway"]   # they need nothing before
THINK = {"predict_ask": 7, "strip_ask": 8, "jump_ask": 6, "arch_ask": 7, "slip_ask": 8, "task_ask": 8}     # seconds of silence for the viewer
HOLD = {"sweep": 1.5, "formula": 1.0, "task_answer": 2.0, "closing": 2.0}                                  # silence for the picture (PLAN.md)

PI = np.pi
QUARTERS = ((0.0, "0"), (PI / 2, r"\frac{\pi}2"), (PI, r"\pi"), (3 * PI / 2, r"\frac{3\pi}2"), (2 * PI, r"2\pi"))
STRIP_X, STRIP_H = 1.6, 0.6                               # the strip of the general graph
SHIFT = 1.3                                               # another antiderivative is the same graph so much higher


class MaNewtonLeibnizNarrated(AreaBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_newton_leibniz"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        start = max(BEATS.index(c) for c in CHAPTERS if BEATS.index(c) <= i)
        self.paused, self.card = (), []
        if start < i:
            self.next_section("before", skip_animations=True)
        for k in range(start, j + 1):
            if k == i and start < i:
                self.next_section("shown", skip_animations=False)
            getattr(self, f"b_{BEATS[k]}")()

    # ---------------------------------------------------------------- the plots

    def parabola(self, **start):
        return Duo(PARABOLA, LOW1, 1.68, LOW2, 4.1, ticks=((0.0, "0"), (1.0, "1")), up=((1.0, "1"),), **start)

    def cosine(self, **start):
        return Duo(COSINE, 1.92, 1.25, -1.80, 1.25, ticks=QUARTERS, up=((1.0, "1"), (-1.0, "-1")), **{"grid": 1.0, "low": 1.0, **start})

    def wave(self, **start):
        d = Duo(WAVE, LOW1, 1.45, LOW2, 0.50, ticks=((0.0, "a"), (4.0, "b")), **{"low": 1.0, **start})
        d.link = False
        return d

    def name_F(self, text=r"F(x)=\int_a^x f(t)\,dt", x=X0 + 0.35, y=-0.72, size=32):
        """The name of the lower graph, at its upper left."""
        return self.new(at_left(tex(text, size), x, y))

    def foot(self, before, middle, after=""):
        """The line at the bottom: words, a formula, words."""
        items = [label(before, 24), tex(middle, 30)] + ([label(after, 24)] if after else [])
        return self.new(at_mid(fit(row(*items, buff=0.14), 7.4), X0 + WIDE / 2 + 0.1, FOOT))

    def option(self, i, y, *what, size=26, gap=0.52):
        """One line of a question card: the letter and its text."""
        letter = label(W["abc"][i], size)
        body = VGroup(*what).arrange(DOWN, buff=0.12, aligned_edge=LEFT) if len(what) > 1 else what[0]
        at_left(body, PANEL + gap, y, 3.85)
        letter.move_to([PANEL + letter.width / 2, body[0].get_center()[1] if len(what) > 1 else y, 0])
        return self.new(letter, body)

    # ================================================================ the hook

    def b_hook(self):
        d = self.d = self.parabola(graph=0.02)
        cols = hook_columns(d)
        name = self.new(at_mid(tex("y=t^2", 36), X0 + 1.55, 2.75))
        title = self.new(at_left(lines(W["title"], 34, INK, 0.18), PANEL, 2.8))
        q1 = self.new(at_mid(tex("?", 72), float(d.X(0.52)), float(d.Z(0.17))))
        q2 = self.new(at_mid(tex("?", 48), float(d.X(1.0)) + 0.34, float(d.Z(1 / 3)) + 0.05))
        self.ready(d)
        self.beat("hook")
        self.go({d.k.graph: 1.0}, on(name, title), t=1.2)
        self.go({d.k.area: win(1.0, 0.0, 0.1), d.k.x: 1.0}, t=1.3, rate=ease_in_out_sine)
        self.until_phrase("սյուների երկու գումարի")
        self.go(on(cols), {cols.k.low: (1.0, 0.0, 1.0, calm)}, t=1.3)
        self.go({cols.k.up: 1.0}, t=1.1)
        self.until_phrase("Հիմա շարժենք")
        self.go(off(cols), {d.k.wall: 1.0}, t=0.5)
        self.go({d.k.x: 0.0}, t=self.time_to("և այն ներքևում", 1.5, 3.2), rate=ease_in_out_sine)
        self.until_phrase("և այն ներքևում")
        d.k.trace.set_value(1.0)
        self.go({d.k.low: 1.0, d.k.guide: win(1.0, 0.3, 1.0), d.k.dot: win(1.0, 0.4, 1.0), d.k.new: 1.0}, t=0.7)
        self.go({d.k.x: 1.0}, t=self.time_to("Ի՞նչ ֆունկցիա", 4.0) - 0.4, rate=calm)
        self.until_phrase("Ի՞նչ ֆունկցիա")
        self.go(on(q1), {d.k.new: 0.0}, t=0.6)
        self.go(on(q2), self.ripple(d.on_F(1.0)), t=0.7)
        self.until_phrase("կարո՞ղ ենք այն գտնել")
        run = Runner(d, onF=1.0)
        self.go({run.op: lit(1.0), run.k.q: (1.0, 0.0, 1.0, calm), d.k.lF: lit()}, *self.swell(q1, s=1.25), t=self.time_to("առանց սյուների", 1.0))
        self.until_phrase("առանց սյուների")
        self.go({cols.op: lit(0.75)}, t=self.time_left(1.0, 1.6))                 # the columns for a moment: without them
        self.finish_beat()

    # ================================================================ the rule

    def b_rule(self):
        old = self.leave()
        d = self.d = self.cosine(low=1.0)
        name = self.f_name = self.new(at_mid(tex(r"\cos t", 34), float(d.X(0.76 * PI)), 2.75))
        head, F, span = self.panel((label(W["area_fn"], 28), 3.25), (tex(r"F(x)=\int_0^x\!\cos t\,dt", 42), 2.45), (tex(r"0\le x\le 2\pi", 32, MUTED), 1.70))
        self.F_row = F
        xs = self.new(at_left(row(tex("x", 32), label(W["x_is"], 24, MUTED), buff=0.2), PANEL, 0.85))
        ts = self.new(at_left(row(tex("t", 32), label(W["t_is"], 24, MUTED), buff=0.2), PANEL, 0.30))
        xn = self.new(at_mid(tex("x", 32), float(d.X(0)) + 0.26, d.base1 - 0.26))
        plus = self.new(*[at_mid(tex("+", 52, BLUE), float(d.X(q)), 2.32) for q in (0.62, 2 * PI - 0.62)])
        minus = self.new(at_mid(tex("-", 52, ORANGE), float(d.X(PI)), 1.45))
        self.signs = (plus, minus)
        def arcs(color, *spans):                                     # pieces of the graph light up; no area is filled before the sweep
            path = join(*[corners(np.column_stack([d.X(q), d.Y(np.cos(q))])) for q in (np.linspace(a, b, 60) for a, b in spans)])
            return Drawn(lambda s, v: s["g"].put(path, color, 6.0, v.a, glow=1.6), [("glows", "g")], z=3.0)
        above, below = arcs(BLUE, (0, PI / 2), (3 * PI / 2, 2 * PI)), arcs(ORANGE, (PI / 2, 3 * PI / 2))
        nothing = self.new(at_mid(tex("F(0)=0", 30), X0 + 0.72, d.base2 - 0.34))
        self.beat("rule")
        self.go(old, t=0.4)
        d.k.graph.set_value(0.02)
        self.go(on(d, name), {d.k.graph: win(1.0, 0.2, 1.0)}, t=1.4)
        self.until_phrase("Պատի տեղը")
        self.go({d.k.wall: 1.0}, on(xn), t=0.5)
        self.until_phrase("նշանակենք իքս")
        self.go(*self.swell(xn, s=1.7), t=0.9)
        self.until_phrase("Զրոյից մինչև իքս")
        self.go(on(F), t=0.7)
        self.go(on(span), t=0.4)
        self.until_phrase("կանվանենք մակերեսի")
        self.go({head.op: win(1.0, 0.0, 0.35)}, self.mark(head, a=0.25, down=0.05), t=1.2)
        self.go({xs.op: win(1.0, 0.0, 0.5), ts.op: win(1.0, 0.55, 1.0), d.k.wall: (0.25, 0.0, 0.8, there_and_back)}, t=1.0)       # x: the place of the wall
        self.until_phrase("Առանցքից վերև")
        self.go({above.op: lit(), plus.op: win(1.0, 0.1, 0.5)}, t=1.9)
        self.until_phrase("ներքև՝ մինուս")
        self.go({below.op: lit(), minus.op: win(1.0, 0.1, 0.5)}, t=1.4)
        self.until_phrase("Սկզբում պատը")
        self.go(off(xn), {d.k.guide: 1.0, d.k.dot: 1.0}, t=0.6)
        self.go(self.ripple(d.on_F(0.0), size=0.78), {d.k.wall: (0.25, 0.0, 1.0, there_and_back)}, t=0.9)
        self.until_phrase("մակերեսը զրո է")
        self.go(on(nothing), self.ripple(d.on_F(0.0), size=0.78), t=0.8)
        self.finish_beat()
        self.rule_rows = (head, span, xs, ts, nothing)

    # ================================================================ stop 1: where is it largest

    def b_predict_ask(self):
        d = self.d
        way = self.new(still(arrow((X0, 3.52), (X0 + WIDE, 3.52), 0.15), stroke=(MUTED, 2.6)))
        head = self.new(at_left(lines(W["q1"], 28), PANEL, 3.10))
        spots = (("0", 0.0), (r"\tfrac{\pi}2", PI / 2), (r"2\pi", 2 * PI))
        rows = [self.option(i, y, row(tex(t, 34), label(W["at_point"], 26), buff=0.18)) for i, ((t, _), y) in enumerate(zip(spots, (2.0, 1.25, 0.5)))]
        self.marks_x = [float(d.X(q)) + (0.30 if i < 2 else -0.30) for i, (_, q) in enumerate(spots)]
        marks = [self.new(at_mid(label(W["abc"][i], 24), x, -0.46)) for i, x in enumerate(self.marks_x)]
        self.beat("predict_ask")
        self.go(on(way), off(*self.rule_rows), {d.k.guide: 0.45}, t=0.7)
        self.until_phrase("Որտե՞ղ կլինի")
        self.go(self.F_row.animate.shift(DOWN * 3.05).scale(0.8, about_edge=LEFT), t=0.6)
        self.go(on(head), t=0.5)
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(rows[0], marks[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ պի")
        self.go(on(rows[1], marks[1]), t=0.5)
        self.until_phrase("Երրորդ՝ երկու")
        self.go(on(rows[2], marks[2]), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_choose"], THINK["predict_ask"])
        self.stop1 = (way, head, rows, marks)

    def b_sweep(self):
        d, (way, head, rows, marks) = self.d, self.stop1
        H = PI / 2
        yes = self.new(check((PANEL + 2.6, 1.25), 40))
        bars = self.bars = Bars(d)
        F = self.new(at_left(tex(r"F(x)=\int_0^x\!\cos t\,dt", 42), PANEL + 0.35, 2.55, 4.0))
        add = self.new(at_left(row(tex("+", 44, BLUE), label(W["added"], 26), buff=0.2), PANEL + 0.35, 1.35))
        take = self.new(at_left(row(tex("-", 44, ORANGE), label(W["taken"], 26), buff=0.2), PANEL + 0.35, 0.65))
        top = d.on_F(H)
        level = Drawn(lambda s, v: s["l"].put(dashes((top[0] + 0.12, top[1]), (mix(top[0] + 0.3, X0 + WIDE, v.g), top[1]), 0.15), stroke=(INK, 1.8, v.a)),
                      [("shapes", "l")], z=2.2, g=0.0)
        probe = Runner(d, q=0.55, onf=1.0, wall=1.0)
        flat = self.new(still(strokes([[top[0] - 0.42, top[1]]], [[top[0] + 0.42, top[1]]]), stroke=(INK, 4.5)), z=3.0)
        twin = self.new(still(d.region(0, H, 1), fill=(BLUE, 0.55), stroke=(BLUE, 3.0)), still(d.region(H, PI, -1), fill=(ORANGE, 0.55), stroke=(ORANGE, 3.0)), z=0.6)
        zero = [self.new(at_mid(tex(t, 30), float(d.X(q)) + dx, d.base2 + dy)) for t, q, dx, dy in ((r"F(\pi)=0", PI, 0.68, 0.32), (r"F(2\pi)=0", 2 * PI, -0.72, 0.32))]
        verdict = [self.new(m) for m in (cross((float(d.X(0)) + 0.32, d.base2 - 0.32), 0.13), check((top[0] - 0.55, top[1] + 0.16), 50), cross((float(d.X(2 * PI)) - 0.05, d.base2 - 0.34), 0.13))]
        texts = ("0", r"\tfrac{\pi}2", r"2\pi")
        verdict += [self.new(at_left(label(W["abc"][i], 26), PANEL + 0.35, y), at_mid(tex(texts[i], 36), PANEL + 1.25, y),
                             check((PANEL + 1.95, y), 44) if i == 1 else cross((PANEL + 1.95, y), 0.14)) for i, y in enumerate((-0.55, -1.20, -1.85))]
        self.beat("sweep")
        self.go(off(*self.paused), on(yes), t=0.6)
        self.until_phrase("Շարժենք պատը")
        d.k.area.set_value(1.0), d.k.trace.set_value(1.0)
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (way, head, *rows, yes, *self.signs, self.F_row, *marks)}, on(bars),
                {d.k.new: 1.0, d.k.guide: 1.0, F.op: win(1.0, 0.45, 1.0)}, t=0.9)
        self.go({d.k.x: H, add.op: win(1.0, 0.18, 0.28)}, t=self.time_to("Պի երկրորդ կետում", 5.0), rate=calm)
        self.until_phrase("Պի երկրորդ կետում")
        self.go(on(flat), self.ripple(top, size=1.0), t=0.8)
        self.until_phrase("շերտի բարձրությունը")
        self.go({probe.op: win(1.0, 0.0, 0.12), probe.k.q: (H, 0.0, 1.0, calm)}, t=self.time_to("առայժմ սա", 1.4) - 0.3)     # the height goes to nothing
        self.go(off(probe), t=0.3)
        self.until_phrase("առայժմ սա")
        self.go({level.op: win(1.0, 0.0, 0.1), level.k.g: 1.0, d.k.lF: lit(), bars.k.lit: lit()}, t=1.6)
        self.until_phrase("Հիմա շերտերն")
        self.go(off(flat), {d.k.x: PI, take.op: win(1.0, 0.35, 0.5)}, t=self.time_to("Պի կետում", 3.0), rate=calm)
        self.until_phrase("Պի կետում")
        self.go({twin.op: lit()}, t=1.3)
        self.until_phrase("հավասար են")
        self.go({bars.k.lit: lit()}, t=1.0)
        self.until_phrase("մակերեսը զրո է")
        self.go(on(zero[0]), self.ripple(d.on_F(PI), size=1.0), t=0.8)
        self.until_phrase("Նվազում է մինչև")
        self.go({d.k.x: 3 * H}, t=self.time_to("հետո նորից", 2.0), rate=calm)
        self.until_phrase("հետո նորից")
        self.go({d.k.x: 2 * PI}, t=self.time_to("վերջում մակերեսը", 3.0), rate=calm)
        self.until_phrase("վերջում մակերեսը")
        self.go(on(zero[1]), {d.k.new: 0.0}, t=0.6)
        self.go(on(verdict[0], verdict[2], verdict[3], verdict[5]), t=0.5)
        self.go(on(verdict[1], verdict[4]), t=0.5)
        self.finish_beat(HOLD["sweep"])
        self.swept = (F, add, take, level, *zero, *verdict)

    def b_read(self):
        d = self.d
        guess = self.guess = self.new(at_mid(label(W["sine"], 30), float(d.X(1.42 * PI)), float(d.Z(0.52))))
        high, steep = self.panel((label(W["high"], 26), 2.75), (label(W["steep"], 26), 0.65))
        f = lambda: d.fn.f(d.k.x.get_value())
        up, low = Live(f, PANEL + 0.05, 2.12, 46), Live(f, PANEL + 0.05, 0.02, 46)
        both = VGroup(at_left(label(W["high"], 26), PANEL, 2.75), at_left(label(W["steep"], 26), PANEL, 0.65))
        x1 = both.get_right()[0] + 0.30
        link = still(join(strokes([[x1, 2.75], [x1 + 0.3, 2.75], [x1 + 0.3, 0.65]], [[x1 + 0.3, 2.75], [x1 + 0.3, 0.65], [x1, 0.65]])), stroke=(MUTED, 2.6))
        equal = self.new(link, at_mid(tex("=", 46), x1 + 0.3, 1.70).add_background_rectangle(BG, 1.0, buff=0.1))
        ask = self.new(at_mid(tex("?", 54), x1 + 0.3, 1.18).add_background_rectangle(BG, 1.0, buff=0.08))
        self.allow_overlap(ask, equal)                               # they stand on the bracket
        self.beat("read")
        d.link = False                                               # the lower graph stays when the wall goes back
        d.k.to.set_value(2 * PI)
        self.go(off(*self.swept, self.bars), on(guess), {d.k.grid: 0.4}, t=0.8)
        self.until_phrase("Որտեղ կոսինուսը")
        self.go({d.k.x: PI / 6, d.k.area: 0.45}, t=1.1, rate=ease_in_out_sine)
        self.go(on(high, up), t=0.4)
        self.until_phrase("ներքևի գրաֆիկը կտրուկ")
        self.go({d.k.tan: 1.0}, on(steep, low), t=0.6)
        self.until_phrase("Որտեղ զրո է")
        self.go({d.k.x: PI / 2}, t=1.7, rate=calm)
        self.until_phrase("Կարծես")
        self.go({d.k.x: PI}, on(equal), t=self.time_to("Բայց ճշգրի՞տ", 1.5), rate=calm)
        self.until_phrase("Բայց ճշգրի՞տ")
        self.go(on(ask), t=0.5)
        self.go(*self.pulse(ask, s=1.3), t=0.7)
        self.finish_beat()

    # ================================================================ stop 2: one narrow strip

    def b_strip_ask(self):
        old = self.leave()
        d = self.d = self.parabola(low=1.0, x=1.0, area=1.0, trace=1.0, wall=0.0, guide=0.0, dot=1.0, to=1.0)
        d.link = False
        lens = self.lens = Lens(d, 1.42)
        m, e = lens.mid, lens.HALF
        name = self.pname = self.new(at_mid(tex("t^2", 34), float(d.X(0.55)), float(d.Y(0.55))))
        Fn = self.Fname = self.name_F(r"F(x)=\int_0^x t^2\,dt")
        xn = self.new(at_mid(tex("x=1", 30), float(d.X(1.0)) - 0.62, LOW1 + 0.30))
        self.lens_f = self.new(at_left(tex("f(t)=t^2", 30), PANEL + 0.2, 3.34))
        self.edges = self.new(at_mid(tex("1", 30), m - e, 0.80), at_mid(tex("1{,}1", 30), m + e, 0.80))
        self.spot_l, self.spot_r = (m - e - 0.30, lens.y(1.0) + 0.27), (m + e + 0.42, lens.y(1.21) - 0.36)
        unknown = self.unknown = self.new(at_mid(tex("?", 38), *self.spot_l), at_mid(tex("?", 38), *self.spot_r))
        q = tex(r"?\ <\ \frac{F(1{,}1)-F(1)}{0{,}1}\ <\ ?", 38)
        quotient = self.quotient = self.new(at_left(q, PANEL, -0.58))
        what = self.new(at_mid(label(W["strip_area"], 22, MUTED), q.get_center()[0], 0.16))
        ask = self.new(at_left(label(W["q2"], 27), PANEL, -1.42))
        self.beat("strip_ask")
        self.go(old, t=0.4)
        self.go(on(d, name, Fn), t=0.8)
        self.until_phrase("Իքսը մեկ է")
        self.go({d.k.wall: 1.0, d.k.guide: 1.0}, on(xn), t=0.5)
        self.until_phrase("Պատը տեղաշարժենք")
        d.k.strip.set_value(1.0), d.k.rise.set_value(1.0)
        self.go({d.k.h: 0.1, d.k.to: 1.1}, off(xn), t=1.0)
        self.go({lens.op: win(1.0, 0.0, 0.1), lens.k.g: 1.0}, t=1.0)
        self.go(on(self.lens_f, self.edges), t=0.4)
        self.until_phrase("բռնված է երկու սյան միջև")
        self.go(on(unknown), t=0.5)
        self.go(*self.pulse(unknown[0], unknown[1], s=1.25), t=0.7)
        self.until_phrase("Շերտի մակերեսը բաժանեք")
        self.go(on(quotient, what), t=0.6)
        self.until_phrase("Ո՞ր երկու թվի")
        self.go(on(ask), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_count"], THINK["strip_ask"])
        self.stop2 = (what, ask)

    def b_strip_answer(self):
        d, lens = self.d, self.lens
        self.h_l = self.new(at_mid(tex("1", 34), *self.spot_l))
        self.h_r = self.new(at_mid(tex("1{,}21", 34), *self.spot_r))
        q = self.found = self.new(at_left(tex(r"1\ <\ \frac{F(1{,}1)-F(1)}{0{,}1}\ <\ 1{,}21", 38), PANEL, -0.58))
        f1, f2 = at_left(tex(r"\frac{1\cdot 0{,}1}{0{,}1}=1", 36), PANEL, -1.62), at_left(tex(r"\frac{1{,}21\cdot 0{,}1}{0{,}1}=1{,}21", 36), PANEL + 1.80, -1.62)
        cancel = self.new(f1, f2)
        self.allow_overlap(f1, f2)                                   # crossed out on purpose
        # the glyphs of a fraction come in the order numerator, line, denominator
        strikes = self.new(*[strike(m[0][i:j]) for m, i, j in ((f1, 2, 5), (f1, 6, 9), (f2, 5, 8), (f2, 9, 12))])
        square = self.new(at_left(tex("1{,}1^2=1{,}21", 34), PANEL + 1.80, -2.42))
        wrong = self.new(cross((PANEL + 0.14, -3.05), 0.12, 5), at_left(tex(r"0{,}1\ ;\ \ 0{,}121", 32), PANEL + 0.45, -3.05), at_left(label(W["col_areas"], 21, MUTED), PANEL + 0.45, -3.48))
        self.beat("strip_answer")
        self.go(off(*self.paused, *self.stop2, self.unknown, self.quotient), on(q), {self.h_l.op: win(1.0, 0.3, 1.0), self.h_r.op: win(1.0, 0.3, 1.0)}, t=0.6)
        self.go({lens.k.lo: lit()}, *self.swell(self.h_l, s=1.35), t=1.0)
        self.go({lens.k.hi: lit()}, *self.swell(self.h_r, s=1.25, left=True), t=1.2)
        self.until_phrase("Լայնությունը կրճատվում է")
        self.go({cancel.op: win(1.0, 0.0, 0.5), lens.k.wid: lit()}, t=1.1)
        self.go(on(strikes), t=0.6)
        self.until_phrase("մնում են սյուների")
        self.go({lens.k.hts: lit()}, t=1.6)
        self.until_phrase("պարաբոլի արժեքները")
        self.go({lens.k.runa: lit(), lens.k.run: (1.0, 0.1, 0.9, calm), square.op: win(1.0, 0.7, 1.0)}, t=1.5)
        self.until_phrase("շերտի երկու ծայրում")
        self.go(self.ripple((lens.mid - lens.HALF, lens.y(1.0)), INK, 0.6), self.ripple((lens.mid + lens.HALF, lens.y(1.21)), INK, 0.6), on(wrong), t=0.9)
        self.finish_beat()
        self.rows2 = (cancel, strikes, square, wrong)

    def b_thinner(self):
        d, lens = self.d, self.lens
        m, e = lens.mid, lens.HALF
        edges1 = self.new(at_mid(tex("1", 30), m - e, 0.80), at_mid(tex("1{,}01", 30), m + e, 0.80))
        edges2 = self.new(at_mid(tex("1", 30), m - e, 0.80), at_mid(tex("1+h", 30), m + e, 0.80))
        edges3 = self.new(at_mid(tex("1+h", 30), m - e, 0.80), at_mid(tex("1", 30), m + e, 0.80))
        spot = (self.spot_r[0] + 0.17, lens.y(1.0) - 0.36)
        r1 = self.new(at_mid(tex("1{,}0201", 32), *spot))
        r2 = self.new(at_mid(tex("(1+h)^2", 30), *spot))
        l3 = self.new(at_mid(tex("(1+h)^2", 32), m - e - 0.42, lens.y(1.0) + 0.27), at_mid(tex("1", 34), m + e + 0.26, lens.y(1.0) - 0.30))
        q1 = self.new(at_left(tex(r"1\ <\ \frac{F(1{,}01)-F(1)}{0{,}01}\ <\ 1{,}0201", 38), PANEL, -0.58))
        near = self.new(at_left(tex(r"1{,}0201\approx 1{,}02", 34, MUTED), PANEL, -1.45))
        r, q2 = self.new(at_left(tex("h>0:", 28, MUTED), PANEL, 0.10)), self.new(at_left(tex(r"1\ \le\ \frac{F(1+h)-F(1)}{h}\ \le\ (1+h)^2", 38), PANEL, -0.50))
        l, q3 = self.new(at_left(tex("-1<h<0:", 28, MUTED), PANEL, -1.16)), self.new(at_left(tex(r"(1+h)^2\ \le\ \frac{F(1+h)-F(1)}{h}\ \le\ 1", 38), PANEL, -1.76))
        limits = self.new(at_left(tex(r"h\to 0:\quad (1+h)^2\to 1", 34), PANEL, -1.35))
        r1_, r2_ = at_left(tex(r"\lim_{h\to 0}\frac{F(1+h)-F(1)}{h}=1", 34), PANEL, -2.60), at_left(tex("F'(1)=1=f(1)", 38), PANEL + 0.12, -3.42)
        result = self.new(r1_)
        result2 = self.new(r2_, around(r2_, 0.10, width=2.4))
        self.beat("thinner")
        self.go(off(*self.rows2), t=0.4)
        self.go(off(self.h_r, self.edges, self.found), {d.k.h: 0.01, d.k.to: 1.01, q1.op: win(1.0, 0.75, 1.0), r1.op: win(1.0, 0.75, 1.0), edges1.op: win(1.0, 0.75, 1.0)},
                t=self.time_to("վերին թիվն արդեն", 2.0), rate=ease_in_out_sine)
        self.until_phrase("մոտ մեկ ամբողջ երկու")
        self.go(on(near), t=0.5)
        self.until_phrase("Երբ քայլը ձգտում է")
        self.go({m.op: win(0.0, 0.0, 0.35) for m in (q1, near, r1, edges1)}, {o.op: win(1.0, 0.4, 1.0) for o in (q2, r, r2, edges2)}, {d.k.h: 0.1, d.k.to: 1.1}, t=0.8)
        self.go({d.k.h: 0.0006, d.k.to: 1.0006, limits.op: win(1.0, 0.45, 0.6)}, t=self.time_to("Ուրեմն մեկի է", 2.5) - 0.3, rate=calm)
        self.until_phrase("Ուրեմն մեկի է")
        self.go({d.k.tan: 1.0}, t=0.7)
        self.until_phrase("նաև հարաբերությունը")
        self.go(self.mark(q2), {d.k.lF: lit()}, t=1.3)
        self.until_phrase("Պատը ձախ շարժելիս")
        self.go(off(limits, r2, edges2, self.h_l), {d.k.strip: 0.0, d.k.tan: 0.0}, t=0.35)
        d.k.h.set_value(-0.0006), d.k.to.set_value(1.0)
        self.go({d.k.strip: 1.0, d.k.h: -0.1, q3.op: win(1.0, 0.3, 0.8), l.op: win(1.0, 0.3, 0.8), l3.op: win(1.0, 0.5, 1.0), edges3.op: win(1.0, 0.5, 1.0)}, t=1.1)
        self.until_phrase("Իսկ շերտը")
        self.go({d.k.strip: (0.35, 0.0, 1.0, there_and_back), d.k.rise: (0.35, 0.0, 1.0, there_and_back)}, t=0.9)
        self.until_phrase("այդ սահմանը դրա ածանցյալն")
        self.go({d.k.h: -0.0006, d.k.tan: win(1.0, 0.4, 1.0), result.op: win(1.0, 0.0, 0.5), result2.op: win(1.0, 0.5, 1.0)}, t=1.3)
        self.finish_beat()

    # ================================================================ the general case

    def b_theorem(self):
        old = self.leave()
        x, h = STRIP_X, STRIP_H
        d = self.d = self.wave(x=x, area=1.0, trace=1.0, dot=1.0, wall=1.0, guide=1.0, to=x)
        lens = Lens(d, 1.28)
        m, e = lens.mid, lens.HALF
        fname = self.new(at_mid(tex("f", 34), float(d.X(1.05)), 3.52))
        Fname = self.name_F(x=float(d.X(2.25)), y=-2.68)
        xn = self.new(at_mid(tex("x", 30), float(d.X(x)), MID))
        xh = self.new(at_mid(tex("x+h", 30), float(d.X(x + h)) + 0.12, MID))
        edges = self.new(at_mid(tex("x", 30), m - e, 0.80), at_mid(tex("x+h", 30), m + e, 0.80))
        seg = self.new(still(strokes([[m - e, lens.base]], [[m + e, lens.base]]), stroke=(INK, 6)), at_mid(tex("I_h", 30), m, 0.80))
        growth = parts(("F(x+h)-F(x)", INK), (r"=\int_x^{x+h}\! f(t)\,dt", BLUE), size=34)
        growth = self.new(at_left(growth, PANEL, 0.02))
        where = self.new(at_left(tex(r"h\ne 0,\quad x+h\in[a,\,b]", 28, MUTED), PANEL, -0.60))
        mh = self.new(at_mid(tex("m_h", 30), m + e + 0.72, lens.y(d.fn.f(x + h))))
        Mh = self.new(at_mid(tex("M_h", 30), m + e + 0.75, lens.y(d.fn.f(x))))
        defs = self.new(at_left(tex(r"m_h=\inf_{I_h} f,\quad M_h=\sup_{I_h} f", 32), PANEL, -1.18))
        chain = self.new(at_left(tex(r"m_h\ \le\ \frac{F(x+h)-F(x)}{h}\ \le\ M_h", 36), PANEL, -2.05))
        close = self.new(at_left(tex(r"m_h\to f(x),\quad M_h\to f(x)", 32), PANEL, -1.18))
        cond = self.foot(W["cond52"][0], "[a,\\,b]", W["cond52"][1])
        res = tex("F'(x)=f(x)", 44)
        at_left(res, PANEL + 0.2, 2.85)
        inside = at_left(tex("a<x<b", 28, MUTED), PANEL + 3.16, 2.85)
        result = self.new(res, around(res, 0.2, width=2.6), inside, at_left(label(W["t52"], 22, MUTED), PANEL + 0.05, 2.15))
        words = self.new(at_left(VGroup(row(label(W["high"], 26), tex("=", 36), buff=0.2), label(W["steep"], 26)).arrange(DOWN, buff=0.16, aligned_edge=LEFT), PANEL + 0.05, 1.22))
        minus = self.new(at_left(tex(r"h<0:\quad \frac{-\int_{x+h}^{x} f}{-|h|}=\frac1{|h|}\int_{x+h}^{x}\! f(t)\,dt", 32), PANEL, -3.18))
        self.beat("theorem")
        self.go(old, t=0.4)
        d.k.strip.set_value(1.0), d.k.rise.set_value(1.0)
        self.go(on(d, fname, Fname, xn), t=0.6)
        self.go({d.k.h: h, d.k.to: x + h, xh.op: win(1.0, 0.5, 1.0), growth.op: win(1.0, 0.2, 0.8)}, t=0.9)
        self.go({d.k.strip: (0.3, 0.0, 1.0, there_and_back), d.k.rise: (0.3, 0.0, 1.0, there_and_back)}, t=0.9)
        self.go({lens.op: win(1.0, 0.0, 0.1), lens.k.g: 1.0}, on(where), t=0.9)
        self.go(on(edges), t=0.3)
        self.until_phrase("ճշգրիտ ստորին և վերին եզրերի")
        self.go({lens.k.lev: 1.0}, on(mh, Mh, defs, seg), t=0.7)
        self.go(on(chain), t=0.6)
        self.until_phrase("Եթե ֆունկցիան իքս կետում")
        self.go(on(cond), t=0.6)
        self.until_phrase("երկու եզրն էլ")
        self.go({d.k.sec: 1.0}, t=0.3)
        self.go({m.op: win(0.0, 0.0, 0.28) for m in (mh, Mh, defs, xh, edges, seg)}, {close.op: win(1.0, 0.32, 0.6), d.k.h: 0.004, d.k.to: x + 0.004}, t=self.time_to("Ուրեմն մակերեսի", 1.8, 3.0), rate=ease_in_out_sine)
        self.until_phrase("Ուրեմն մակերեսի")
        self.go({lens.op: win(0.0, 0.0, 0.4), where.op: 0.0, d.k.sec: 0.0, d.k.tan: 1.0, result.op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.until_phrase("այդ կետում ֆունկցիայի արժեքն")
        self.go(on(minus), t=0.6)
        self.until_phrase("Վերևի բարձրությունը")
        self.go(on(words), t=0.6)
        self.go({d.k.wall: (0.3, 0.0, 1.0, there_and_back), d.k.tan: (0.3, 0.0, 1.0, there_and_back)}, t=1.0)
        self.finish_beat()

    # ================================================================ stop 3: a jump

    def b_jump_ask(self):
        old = self.leave()
        d = self.d = Duo(STEP, LOW1, 0.86, LOW2, 0.66, ticks=((0.0, "0"), (1.0, "1"), (2.0, "2")), up=((1.0, "1"), (3.0, "3")), low=1.0, graph=0.0)
        fname = self.new(at_mid(tex("f(t)", 32), float(d.X(0.5)), float(d.Y(1.0)) + 0.40))
        Fname = self.name_F(r"F(x)=\int_0^x f(t)\,dt", x=float(d.X(1.32)), y=-2.68, size=30)
        gd = guides(d, 0.25, [tex("1-h", 28, MUTED), tex("1", 28, MUTED), tex("1+h", 28, MUTED)])
        head = self.new(at_left(lines(W["q3"], 28), PANEL, 3.10))
        rows = [self.option(i, y, *[label(t, 26) for t in W["o3"][i]]) for i, y in enumerate((2.05, 1.40, 0.55))]
        self.beat("jump_ask")
        self.go(old, t=0.4)
        self.go(on(d, Fname), t=0.6)
        self.until_phrase("Հատվածի ձախ կեսում")
        self.go({d.k.graph: 0.4999}, on(fname), t=0.8)
        self.until_phrase("աջում՝ երեք")
        self.go({d.k.graph: 1.0}, t=0.9)
        self.until_phrase("Ի՞նչ կլինի")
        self.go(on(head, gd), t=0.6)
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(rows[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ թռիչք")
        self.go(on(rows[1]), t=0.5)
        self.until_phrase("Երրորդ՝ կմնա")
        self.go(on(rows[2]), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause"], THINK["jump_ask"])
        self.stop3 = (head, rows, gd)

    def b_jump_answer(self):
        d, (head, rows, gd) = self.d, self.stop3
        yes = self.new(check((PANEL + 3.6, 1.40), 40))
        no_a, no_c = self.new(cross((PANEL + 3.6, 2.05), 0.14)), self.new(cross((PANEL + 3.6, 0.72), 0.14))
        strips = side_strips(d)
        bound = self.new(at_left(tex(r"|F(1+h)-F(1)|\ \le\ 3\,|h|", 36), PANEL, -0.50))
        one = self.new(at_mid(tex("1", 34, BLUE), float(d.X(0.55)) - 0.05, float(d.Z(0.55)) + 0.36))
        three = self.new(at_mid(tex("3", 34, BLUE), float(d.X(1.45)) - 0.36, float(d.Z(STEP.F(1.45))) + 0.22))
        slopes = self.new(at_left(tex(r"F'_-(1)=1,\qquad F'_+(1)=3", 34), PANEL, -1.75))
        p, q = d.on_F(1.0)[:2], np.array([float(d.X(1.5)), float(d.Z(1.5))])
        bend = self.new(still(dashes(p, q, 0.15), stroke=(MUTED, 2.6)), still(discs(p[0], p[1], 0.075), fill=(INK, 1.0)), z=3.0)
        # the general statement
        s1 = self.panel((label(W["f_int"], 26), 3.30), (row(tex(r"\Rightarrow", 34), label(W["F_cont"], 26), buff=0.2), 2.80),
                        (tex(r"|F(x+h)-F(x)|\ \le\ K\,|h|", 36), 2.10), (tex(r"K=\sup_{[a,\,b]}|f|", 34), 1.38), (label(W["t51"], 22, MUTED), 0.80))
        res = tex("F'(x)=f(x)", 40)
        at_left(res, PANEL + 0.85, -0.72)
        s2 = self.panel((label(W["f_cont"], 26), 0.02),) + [self.new(at_left(tex(r"\Rightarrow", 32), PANEL + 0.1, -0.72), res, around(res, 0.16, width=2.4))]
        self.beat("jump_answer")
        self.go(off(*self.paused), on(yes), t=0.5)
        self.until_phrase("Մեջտեղի երկու կողմում")
        self.go(on(strips), t=0.5)
        self.go({strips.k.la: lit(1.0, 0.0, 0.52), strips.k.ra: lit(1.0, 0.48, 1.0)}, t=1.6)
        self.until_phrase("մակերեսը փոքր է")
        self.go({strips.k.h: 0.12, gd.k.h: 0.12, gd.k.nm: win(0.0, 0.0, 0.35)}, t=1.3, rate=ease_in_out_sine)
        self.until_phrase("ամենաշատը լայնության")
        self.go(on(bound), t=0.6)
        self.go({strips.k.h: 0.0, gd.k.h: 0.02, gd.op: win(0.0, 0.5, 1.0)}, t=1.5, rate=ease_in_out_sine)
        self.until_phrase("թռիչք չկա")
        self.go(on(no_a), t=0.4)
        self.until_phrase("Բայց ձախից")
        d.k.trace.set_value(1.0), d.k.area.set_value(1.0)
        self.go({d.k.wall: 1.0, d.k.guide: 1.0, d.k.dot: 1.0, d.k.tan: 1.0}, off(strips), t=0.4)
        self.go({d.k.x: 0.9999, one.op: win(1.0, 0.6, 0.9)}, t=self.time_to("աջից՝ երեք", 1.4), rate=calm)
        d.k.x.set_value(1.0)
        self.go({d.k.x: 1.9999, three.op: win(1.0, 0.55, 0.85)}, t=self.time_to("Ինտեգրելի", 1.6, 2.4), rate=calm)
        self.go({d.k.tan: 0.0}, on(slopes, no_c, bend), self.ripple(p, size=0.6), t=0.6)
        self.until_phrase("Ինտեգրելի ֆունկցիայի")
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (head, *rows, yes, no_a, no_c, bound)}, {m.op: win(1.0, 0.45, 1.0) for m in s1}, t=1.0)
        self.until_phrase("մակերեսի ֆունկցիան միշտ")
        run, slope = Runner(d, onF=1.0), Runner(d, gap=1.0, q=0.12, tan=1.0, onF=1.0)
        self.go({run.op: lit(), run.k.q: (2.0, 0.05, 0.95, calm)}, self.mark(s1[1]), t=self.time_to("իսկ ածանցյալը", 1.5))      # no jump on the way
        self.until_phrase("իսկ ածանցյալը")
        self.go(on(*s2), t=0.7)
        self.until_phrase("երաշխավորված է միայն")
        self.go({slope.op: lit(), slope.k.q: (1.9, 0.05, 0.95, calm)}, t=self.time_left(2.0, 3.6))              # a slope everywhere but at the corner
        self.finish_beat()

    # ================================================================ the others are shifted

    def b_constant(self):
        old = self.leave()
        d = self.d = self.wave(x=4.0, area=0.55, trace=1.0, to=4.0, C=SHIFT)
        fname = self.new(at_mid(tex("f", 34), float(d.X(1.05)), 3.52))
        Fn = self.new(at_mid(tex("F", 34), float(d.X(4.0)) + 0.62, float(d.Z(WAVE.F(4.0)))))
        big = tex(r"\Phi", 34)
        Pn = Drawn(lambda s, v: big.move_to([float(d.X(4.0)) + 0.62, float(d.Z(WAVE.F(4.0) + d.k.C.get_value())), 0]).set_opacity(v.a), [], z=5.5, extra=[big])
        ask = self.new(at_mid(tex("?", 38), float(d.X(4.0)) + 0.98, float(d.Z(WAVE.F(4.0) + SHIFT))))
        cond = self.cond = self.foot(W["cond61"][0], "[a,\\,b]", W["cond61"][1])
        r1, r2 = self.panel((tex(r"F'(x)=f(x),\quad a<x<b", 38), 3.20), (tex(r"F'_+(a)=f(a),\quad F'_-(b)=f(b)", 30, MUTED), 2.55))
        anti = self.new(at_left(label(W["anti"], 26), PANEL, 1.92))
        D1, D2 = self.panel((tex(r"D=\Phi-F", 36), 1.05), (tex("D'=f-f=0", 36), 0.45))
        lag = self.new(at_left(label(W["lagrange"], 22, MUTED), PANEL, -0.18))
        D3, xi = self.panel((tex(r"D(v)-D(u)=D'(\xi)\,(v-u)=0", 36), -0.72), (tex(r"u<\xi<v", 30, MUTED), -1.28))
        res = at_left(tex(r"\Phi(x)=F(x)+C", 42), PANEL + 0.2, -2.35)
        result = self.new(res, around(res, 0.18, width=2.4))
        U, V = 1.95, 3.25
        names, C = [tex("u", 30), tex("v", 30)], [tex("C", 30), tex("C", 30)]

        def two(s, v):
            out, g = [], []
            for q, c, n in zip((v.u, v.v), C, names):
                p, r = d.on_F(q), d.on_F(q, d.k.C.get_value())
                n.move_to([p[0], MID, 0]).set_opacity(v.a)
                out.append(arrow(p + [0, 0.06, 0], r - [0, 0.04, 0], 0.12))
                g.append(np.vstack([dashes((p[0], LOW1 - 0.18), (p[0], LOW1), 0.1), dashes((p[0], p[1]), (p[0], MID - 0.33), 0.14)]))
                c.move_to([p[0] + 0.22, (p[1] + r[1]) / 2, 0]).set_opacity(v.c * v.a)
            s["g"].put(join(*g), stroke=(MUTED, 1.6, 0.7 * v.a))
            s["a"].put(join(*out), INK, 3.4, v.a, glow=0.5)
        pair = self.pair = Drawn(two, [("shapes", "g"), ("glows", "a")], z=3.4, extra=[*C, *names], c=0.0, u=U, v=V)
        run = Runner(d)
        self.beat("constant")
        self.go(old, t=0.4)
        self.go(on(d, fname, Fn), t=0.6)
        self.until_phrase("անընդհատ է ամբողջ հատվածում")
        self.go(on(cond), t=0.5)
        run.k.onf.set_value(1.0)
        self.go({run.op: lit(), run.k.q: (4.0, 0.03, 0.97, calm)}, t=self.time_to("Այդ դեպքում", 1.5))                       # over the whole segment
        self.until_phrase("Այդ դեպքում")
        self.go(on(r1), t=0.6)
        self.go(on(r2), t=0.5)
        self.until_phrase("ածանցյալն ամենուր")
        run.k.q.set_value(0.0), run.k.wall.set_value(1.0), run.k.tan.set_value(1.0), run.k.onF.set_value(1.0)
        self.go({run.op: lit(), run.k.q: (4.0, 0.05, 0.95, calm)}, t=self.time_to("Այդպիսի ֆունկցիան", 2.0))                 # height above, slope below, everywhere
        self.until_phrase("կոչվում է նախնական")
        self.go({anti.op: win(1.0, 0.0, 0.5), d.k.lF: lit()}, t=1.3)
        self.until_phrase("Իսկ մյուսնե՞րը")
        self.go({d.k.phi: 1.0}, on(Pn, ask), t=0.7)
        self.until_phrase("Երկու նախնականի")
        self.go({D1.op: win(1.0, 0.0, 0.5), d.k.lF: lit(), d.k.lP: lit()}, t=1.3)
        self.until_phrase("ածանցյալը զրո է")
        for k, v in (("q", 0.5), ("onf", 0.0), ("onF", 0.0), ("wall", 0.0), ("tan", 1.0), ("tan2", 1.0)):
            getattr(run.k, k).set_value(v)
        self.go({D2.op: win(1.0, 0.0, 0.35), run.op: lit(), run.k.q: (3.2, 0.05, 0.95, calm)}, t=self.time_to("ըստ Լագրանժի", 1.3))      # the same slope on both
        self.until_phrase("ըստ Լագրանժի")
        self.go(on(pair, lag), t=0.5)
        self.go(on(D3), t=0.5)
        self.go(on(xi), t=0.4)
        self.until_phrase("ցանկացած երկու կետում")
        for u, v, t in ((0.85, 2.35, 1.1), (2.55, 3.55, 1.1), (U, V, 0.8)):                                            # any two points: the same length
            self.go({pair.k.u: u, pair.k.v: v}, t=t, rate=ease_in_out_sine)
        self.until_phrase("նույն գրաֆիկն են")
        self.go(off(ask), {pair.k.c: 1.0}, on(result), t=0.8)
        self.until_phrase("վեր կամ վար")
        for c, t in ((0.9, 0.7), (1.52, 0.8), (SHIFT, 0.5)):
            self.go({d.k.C: c}, t=t, rate=ease_in_out_sine)
        self.finish_beat()
        self.const_rows = (r1, r2, anti, D1, D2, lag, D3, xi, result)

    def b_formula(self):
        d = self.d
        Fb = WAVE.F(4.0)
        xa, xb = float(d.X(0.0)), float(d.X(4.0))
        z0, zC, zF, zP = (float(d.Z(v)) for v in (0.0, SHIFT, Fb, Fb + SHIFT))
        cl, cr = tex("C", 30), tex("C", 30)

        def bars(s, v):
            lift = (zC - z0) * v.up                                  # the bar stands between the two values of the antiderivative
            s["bar"].put(boxes(xb - 0.11, xb + 0.11, z0 + lift, mix(z0, zF, v.bar) + lift), fill=(BLUE, (0.75 + 0.25 * v.lb) * v.b * v.a),
                         stroke=(BLUE, 2.6 + 5.0 * v.lb, v.b * v.a))
            s["level"].put(dashes((xa, zC), (xb + 0.11, zC), 0.14), stroke=(INK, 2.0, v.up * v.a))
            s["vals"].put(discs([xa, xb], [zC, zP], 0.085), fill=(INK, v.up * v.a))
            s["right"].put(arrow((xb, zF + 0.03), (xb, zP), 0.13), INK, 4.0, v.r * v.a, glow=0.6)
            x, y = mix(xa + 0.02, xb - 0.24, v.u), mix(z0, zF, v.u) + 0.35 * np.sin(PI * v.u)
            s["left"].put(arrow((x, y + 0.03), (x, y + zC - z0), 0.13), INK, 4.0 + 2.0 * v.ll, v.l * v.a, glow=0.6 + 1.6 * v.ll)
            s["points"].put(discs([xa], [z0], 0.075), fill=(INK, v.l * v.a))
            cl.move_to([x + (0.24 if v.u < 0.6 else -0.24), y + (zC - z0) / 2, 0]).set_opacity(v.l * v.a)
            cr.move_to([xb + 0.26, (zF + zP) / 2, 0]).set_opacity(v.r * v.a)
        pic = Drawn(bars, [("shapes", "bar"), ("glows", "right"), ("glows", "left"), ("shapes", "points"), ("shapes", "level"), ("shapes", "vals")], z=3.5, extra=(cl, cr),
                    b=0.0, bar=0.0, r=0.0, l=0.0, u=0.0, up=0.0, lb=0.0, ll=0.0)
        r = self.panel((tex("F(a)=0", 36), 3.20), (tex(r"\Phi(a)=C", 36), 2.60), (parts((r"\Phi(b)=", INK), ("F(b)", BLUE), ("+C", INK), size=36), 1.85),
                       (parts((r"\Phi(b)-\Phi(a)=", INK), ("F(b)", BLUE), size=36), 1.10))
        res = at_left(parts((r"\int_a^b f(t)\,dt", BLUE), (r"=\Phi(b)-\Phi(a)", INK), size=42), PANEL + 0.2, -0.75, 4.0)
        result = self.new(res, around(res, 0.2, width=2.8))
        name = self.new(at_left(label(W["nl"], 27), PANEL + 0.02, 0.18))
        what = self.new(at_left(VGroup(label(W["anti2"][0], 26), row(tex("[a,\\,b]", 32), label(W["anti2"][1], 26), buff=0.14)).arrange(DOWN, buff=0.12, aligned_edge=LEFT), PANEL, -1.98))
        th = self.new(at_left(label(W["t61"], 22, MUTED), PANEL, -2.75))
        self.beat("formula")
        self.go(off(*self.const_rows, self.pair), t=0.7)
        self.until_phrase("որևէ մեկը")
        self.go({d.k.lP: lit()}, t=1.1)
        self.until_phrase("Ձախ ծայրում")
        self.go(on(pic, r[0]), {pic.k.l: win(1.0, 0.3, 1.0)}, self.ripple((xa, z0), size=0.78), t=0.9)
        self.until_phrase("նախնականի արժեքը հենց")
        self.go({r[1].op: win(1.0, 0.0, 0.4), pic.k.ll: lit()}, t=1.4)
        self.until_phrase("Աջ ծայրում")
        self.go({pic.k.b: win(1.0, 0.0, 0.1), pic.k.bar: 1.0}, t=0.9)
        self.go({pic.k.r: 1.0}, on(r[2]), t=0.6)
        self.until_phrase("Աջից հանենք")
        self.go({pic.k.u: 1.0}, on(r[3]), t=1.2, rate=ease_in_out_sine)
        self.go({pic.k.l: 0.0, pic.k.r: 0.0}, t=0.4)
        self.until_phrase("մնում է մակերեսը")
        self.go({pic.k.lb: lit(), d.k.area: lit(1.15)}, t=1.3)
        self.until_phrase("Ուրեմն ինտեգրալը")
        self.go(on(result), t=0.7)
        self.until_phrase("արժեքների տարբերությունն")
        self.go({pic.k.up: 1.0}, t=1.2, rate=ease_in_out_sine)
        self.until_phrase("երկու ծայրում")
        self.go(on(what), self.ripple((xa, zC), size=0.8), self.ripple((xb, zP), size=0.8), t=0.8)
        self.until_phrase("Սա Նյուտոն")
        self.go({pic.k.up: 0.0}, on(name, th), t=0.9)
        self.finish_beat(HOLD["formula"])

    # ================================================================ the harvest

    def b_harvest(self):
        old = self.leave()
        d = self.parabola(low=1.0, x=1.0, area=1.0, wall=1.0, guide=1.0, dot=1.0, trace=1.0)
        d.link = False
        d.k.to.set_value(1.0)
        cols = hook_columns(d)
        cols.k.low.set_value(1.0), cols.k.up.set_value(1.0)
        name = self.new(at_mid(tex("y=t^2", 36), X0 + 1.55, 2.75))
        at1 = (float(d.X(0.52)), float(d.Z(0.17)))
        q1, q2 = self.new(at_mid(tex("?", 72), *at1)), self.new(at_mid(tex("?", 48), float(d.X(1.0)) + 0.34, float(d.Z(1 / 3)) + 0.05))
        f1, f2 = self.new(at_mid(tex(r"F(x)=\frac{x^3}3", 38), at1[0] - 0.35, at1[1] + 0.22)), self.new(at_mid(tex(r"\frac13", 40), float(d.X(1.0)) + 0.36, float(d.Z(1 / 3)) + 0.05))
        r = self.panel((tex(r"\left(\frac{t^3}3\right)'=t^2", 38), 2.90), (tex(r"F(x)=\frac{x^3}3-0=\frac{x^3}3", 38), 1.70), (tex(r"F(1)=\frac13", 38), 0.55))
        c = self.cosine(x=2 * PI, area=1.0, trace=1.0, grid=0.0)
        cname = self.new(at_mid(tex(r"\cos t", 34), float(c.X(0.76 * PI)), 2.75))
        spot = (float(c.X(1.42 * PI)), float(c.Z(0.52)))
        guess, sure = self.new(at_mid(label(W["sine"], 30), *spot)), self.new(at_mid(tex(r"F(x)=\sin x", 38), spot[0] + 0.1, spot[1]))
        tops = self.new(at_mid(tex("1", 34), float(c.X(PI / 2)), float(c.Z(1.0)) - 0.36), at_mid(tex("-1", 34), float(c.X(1.5 * PI)) - 0.05, float(c.Z(-1.0)) + 0.36))
        s = self.panel((tex(r"(\sin t)'=\cos t", 38), 2.90), (tex(r"F(x)=\sin x-\sin 0=\sin x", 38), 1.95),
                       (tex(r"F\!\left(\tfrac{\pi}2\right)=1,\quad F\!\left(\tfrac{3\pi}2\right)=-1", 34), 1.00))
        self.beat("harvest")
        self.go(old, t=0.4)
        self.go(on(d, name, q1, q2), t=0.7)
        self.until_phrase("տե խորանարդը")
        self.go(on(r[0]), t=0.6)
        self.until_phrase("բաժանած երեքի")
        self.go(self.mark(r[0]), t=1.2)
        self.until_phrase("Զրո կետում այն")
        self.go(on(r[1]), {d.k.x: 0.0, d.k.guide: win(0.0, 0.0, 0.15)}, t=1.3, rate=ease_in_out_sine)      # at 0 the area is 0; no guide through the "?"
        self.until_phrase("մակերեսը գծել էր")
        self.go({d.k.x: 1.0, d.k.lF: lit(), d.k.guide: win(1.0, 0.8, 1.0)}, t=self.time_to("հենց այս ֆունկցիան", 1.4), rate=ease_in_out_sine)
        self.until_phrase("հենց այս ֆունկցիան")
        self.go({q1.op: win(0.0, 0.0, 0.5), f1.op: win(1.0, 0.4, 1.0)}, t=0.7)
        self.until_phrase("մակերեսը մեկ երրորդ է")
        self.go({q2.op: win(0.0, 0.0, 0.5), f2.op: win(1.0, 0.4, 1.0)}, on(r[2]), t=0.7)
        self.until_phrase("ոչ մի սյուն")
        self.go({cols.op: lit(0.75)}, t=1.6)                                           # the columns of the hook for a moment: not needed
        self.until_phrase("Իսկ սինուսը")
        self.go(off(d, name, f1, f2, *r), t=0.4)
        self.go(on(c, cname, guess, s[0]), t=0.7)
        self.until_phrase("որը զրո կետում")
        self.go(on(s[1]), self.ripple(c.on_F(0.0), size=0.78), t=0.8)
        self.until_phrase("Ուրեմն ճիշտ էինք")
        self.go({guess.op: win(0.0, 0.0, 0.5), sure.op: win(1.0, 0.4, 1.0)}, on(tops), t=0.7)
        self.go(on(s[2]), t=0.5)
        self.finish_beat()

    # ================================================================ stop 4: the arch

    def b_arch_ask(self):
        old = self.leave()
        d = self.d = Duo(ARCH, -2.05, 3.7, ticks=((0.0, "0"), (PI, r"\pi")), up=((1.0, "1"),), solo=True, tick_y=-2.48, range1=(-2.05, 1.95), x=PI, graph=0.02)
        name = self.new(at_mid(tex(r"\sin t", 36), float(d.X(PI / 2)), 2.10))
        law, ask, anti, vals = self.panel((tex(r"\int_a^b f(t)\,dt=\Phi(b)-\Phi(a)", 34, MUTED), 3.20), (tex(r"\int_0^{\pi}\!\sin t\,dt=\ ?", 42), 2.00),
                                          (tex(r"(-\cos t)'=\sin t", 38), 1.05), (tex(r"\cos 0=1,\qquad \cos\pi=-1", 36), 0.35))
        task = self.new(at_left(label(W["q4"], 27), PANEL, -0.60))
        self.beat("arch_ask")
        self.go(old, t=0.4)
        self.go(on(d, task), t=0.5)
        self.until_phrase("սինուսի մեկ կամարի")
        self.go({d.k.graph: 1.0}, on(name), t=1.0)
        self.go({d.k.area: win(0.75, 0.0, 1.0)}, on(ask), t=0.7)
        self.until_phrase("Սինուսի նախնական է")
        self.go(on(law, anti), t=0.6)
        self.go(on(vals), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_count"], THINK["arch_ask"])
        self.stop4 = (law, ask, anti, vals, task)

    def b_arch_answer(self):
        d = self.d
        cx = float(d.X(PI / 2))
        two = self.new(at_mid(tex("2", 110), cx, -0.55))
        got = self.new(at_left(tex(r"\int_0^{\pi}\!\sin t\,dt=2", 42), PANEL, 2.00))
        a = self.new(at_left(tex(r"-\cos\pi=1", 36), PANEL, -0.45))
        b = self.new(at_left(tex(r"-\cos 0=-1", 36), PANEL + 2.15, -0.45))
        c = self.new(at_left(tex("1", 42), PANEL, -1.25))
        body = at_left(tex_groups(["1", "-", "(-1)", "=", "2"], 42), PANEL, -1.25)
        c = self.new(body)
        lost = body[1]
        ring = self.new(still(discs(lost.get_center()[0], lost.get_center()[1], 0.24), stroke=(INK, 3.0)))
        self.allow_overlap(ring)                                     # it circles the lost minus
        wrong = self.new(cross((PANEL + 0.16, -2.25), 0.14), at_left(tex("1-1=0", 38), PANEL + 0.55, -2.25))
        body = row(tex(r"\checkmark", 34), label(W["positive"], 27), buff=0.18).move_to([cx, -1.62, 0])
        sign = self.sign = self.new(body, around(body, 0.16, width=2.2))
        self.beat("arch_answer")
        self.go(off(*self.paused, self.stop4[1], self.stop4[4]), on(two, got), t=0.7)
        self.until_phrase("Աջ ծայրում")
        self.go(on(a), self.ripple((float(d.X(PI)), d.base1), size=1.1), t=0.9)
        self.go(self.mark(self.stop4[3]), t=1.2)
        self.until_phrase("ձախում՝ մինուս մեկ")
        self.go(on(b), self.ripple((float(d.X(0)), d.base1), size=0.78), t=0.9)
        self.until_phrase("Մեկից հանում ենք")
        self.go(on(c), t=0.6)
        self.until_phrase("Եթե ստացաք զրո")
        self.go(on(wrong), t=0.5)
        self.go(on(ring), t=0.5)
        self.until_phrase("Միշտ ստուգեք նշանը")
        self.go(on(sign), t=0.6)
        self.until_phrase("կամարն առանցքից վերև է")
        self.go({d.k.area: (1.5, 0.0, 1.0, there_and_back)}, t=1.2)
        self.finish_beat()

    # ================================================================ stop 5: a friend's solution

    ROWS5 = (0.55, -0.80, -2.25)                          # heights of the three steps

    def b_slip_ask(self):
        old = self.leave()
        x = -6.25
        head = self.new(at_left(label(W["friend"], 32), x, 3.35, 6))
        f = self.new(at_left(tex(r"\frac1{t^2}>0", 42), x, 2.15))
        whole = at_left(tex_groups([r"\int_{-1}^{1}\frac{dt}{t^2}", "=", r"\Bigl[-\frac1t\Bigr]_{-1}^{1}", "=", "-2"], 50), x + 2.2, 2.15, 6)
        first, rest = self.new(whole[0]), self.new(*whole[1:])
        body = row(label(W["positive"], 27), tex("?", 38), buff=0.18)
        at_left(body, PANEL + 0.2, 2.15)
        sign = self.new(body, around(body, 0.16, width=2.2))
        same = row(tex(r"\checkmark", 34), label(W["positive"], 27), buff=0.18).move_to([X0 + WIDE / 2, -1.62, 0])
        tick, test = self.new(same[0]), self.new(same[1], around(same, 0.16, width=2.2))   # the test of the arch, at its old place
        rows = []
        forms = (r"\left(-\frac1t\right)'=\frac1{t^2}", r"-\frac11-\left(-\frac1{-1}\right)=-1-1=-2", r"\int_{-1}^{1}\frac{dt}{t^2}=\Bigl[-\frac1t\Bigr]_{-1}^{1}")
        for i, (y, t) in enumerate(zip(self.ROWS5, forms)):
            words = at_left(label(f"{W['abc'][i]} {W['steps'][i]}", 26), x, y, 3.7)
            rows.append(self.new(words, at_left(tex(t, 36), x + 3.95, y, 4.4)))
        ask = self.new(at_left(label(W["q5"], 28), PANEL, 0.45))
        self.beat("slip_ask")
        if getattr(self, "sign", None) in self.mobjects:
            self.sign.op.set_value(0.0)
            self.remove(self.sign)
        self.ready(tick, test)
        self.go({k: v for k, v in old.items() if k is not getattr(getattr(self, "sign", None), "op", None)}, off(tick), t=0.4)      # its tick stays there
        self.go(test[0].animate.move_to(body[0]), test[1].animate.stretch_to_fit_width(sign[1].width).move_to(sign[1]), on(head), t=0.9,
                rate=ease_in_out_sine)                                                    # the same test comes along, still open
        self.until_phrase("ընկերոջս լուծումը")
        self.go(self.mark(head), t=1.2)
        self.until_phrase("Մեկ բաժանած տե")
        self.go(on(f), t=0.6)
        self.until_phrase("դրական է")
        self.go(*self.swell(f, s=1.18, left=True), *self.swell(test, s=1.08), t=1.1)
        self.until_phrase("մինուս մեկից մեկ")
        self.go(on(first), t=0.6)
        self.go(self.mark(first), t=1.0)
        self.until_phrase("ստացել է մինուս երկու")
        self.go(on(rest), t=0.6)
        self.go({sign.op: win(1.0, 0.0, 0.6), test.op: win(0.0, 0.6, 1.0)}, t=0.6)            # the "?" comes
        self.until_phrase("Ո՞ր քայլն")
        self.go(on(ask), t=0.4)
        self.until_phrase("ածանցո՞ւմը")
        self.go(on(rows[0]), t=0.4)
        self.until_phrase("հանո՞ւմը")
        self.go(on(rows[1]), t=0.4)
        self.until_phrase("բանաձևի կիրառումը")
        self.go(on(rows[2]), t=0.4)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_find"], THINK["slip_ask"])
        self.stop5 = (head, f, first, rest, sign, rows, ask)

    def b_slip_answer(self):
        head, f, first, rest, sign, rows, ask = self.stop5
        ya, yb, yc = self.ROWS5
        bad = self.new(cross((-6.62, yc), 0.17), around(rows[2], 0.16, width=2.6))
        good = [self.new(check((-6.62, y), 44)) for y in (ya, yb)]
        t0 = self.new(at_mid(tex(r"t\ne 0", 34, MUTED), 0.95, ya))
        # the short version of the three steps on the panel
        short = []
        for i, y in enumerate((3.30, 2.80, 2.30)):
            words = at_left(label(f"{W['abc'][i]} {W['steps'][i]}", 24), PANEL + 0.45, y, 3.7)
            mark = check((PANEL + 0.12, y), 34) if i < 2 else cross((PANEL + 0.12, y), 0.13, 5)
            short.append(self.new(mark, words))
        p = poles()
        up = self.new(at_mid(tex(r"\frac1{t^2}", 34), float(p.X(-0.62)), LOW1 + 1.55))
        tops = [float(p.X(q)) for q in (-0.335, 0.335)]
        un = self.new(at_left(row(tex(r"\frac1{t^2}", 36), label(W["unbounded"], 26), buff=0.22), PANEL + 0.1, 1.55),
                      still(join(*[arrow((x, TOP1 + 0.04), (x, TOP1 + 0.40), 0.14) for x in tops]), stroke=(INK, 3.4)))
        low = self.new(at_mid(tex(r"-\frac1t", 36), float(p.X(-0.80)), p.base2 + 1.05))
        integral = tex(r"\int_{-1}^{1}\frac{dt}{t^2}", 42)
        at_left(integral, PANEL + 0.1, 0.45)
        self.allow_overlap(integral)                                 # crossed out on purpose
        no = self.new(integral, at_left(label(W["no_int"], 26), PANEL + 1.65, 0.45, 2.7),
                      still(strokes([[integral.get_left()[0] - 0.08, integral.get_bottom()[1] - 0.02]], [[integral.get_right()[0] + 0.08, integral.get_top()[1] + 0.02]]), stroke=(INK, 5)))
        two = self.new(at_left(row(tex(r"-\frac1t", 36), label(W["two_parts"], 26), buff=0.22), PANEL + 0.1, -0.72, 4.3),
                       still(join(arrow((float(p.X(-0.252)), -0.36), (float(p.X(-0.252)), -0.04), 0.14),
                                  arrow((float(p.X(0.252)), -3.24), (float(p.X(0.252)), -3.56), 0.14)), stroke=(INK, 3.4)))
        jump = self.new(at_mid(tex("-2", 36), float(p.X(1.0)) + 0.36, p.base2 + 0.28), cross((float(p.X(0.45)), p.base2 + p.unit2), 0.15))
        cond = self.new(at_left(lines(W["enough"], 24, INK, 0.12), PANEL + 0.1, -2.00, 4.3), at_left(row(tex(r"0\in[-1,\,1]", 32), cross((0, 0), 0.13, 5), buff=0.25), PANEL + 0.1, -2.95))
        self.beat("slip_answer")
        self.go(off(*self.paused, ask), on(bad), t=0.6)
        self.until_phrase("ճիշտ են")
        self.go(on(*good, t0), t=0.5)
        self.until_phrase("Բայց զրոյի մոտ")
        self.go(off(head, f, first, rest, sign, *rows, bad, *good, t0), t=0.45)
        self.go(on(p, *short), {p.k.up: win(1.0, 0.2, 1.0)}, t=1.1)
        self.go(on(up, un), t=0.5)
        self.until_phrase("սահմանափակ չէ")
        self.go({p.k.runa: lit(), p.k.run: (1.0, 0.05, 0.9, ease_in_out_sine)}, t=1.7)         # up along both branches, out of the plot
        self.until_phrase("ինտեգրալը գոյություն չունի")
        self.go(on(no), t=0.6)
        self.until_phrase("Գտնված նախնականն էլ")
        self.go({p.k.lowa: win(1.0, 0.0, 0.3), p.k.low: win(1.0, 0.2, 1.0), low.op: win(1.0, 0.6, 1.0)}, t=1.1)
        self.go(on(two), t=0.4)
        self.until_phrase("ծայրերի տարբերությունը")
        self.go({p.k.ends: 1.0}, on(jump), t=0.7)
        self.until_phrase("Նախ ստուգեք")
        self.go(on(cond), t=0.7)
        self.until_phrase("անընդհատ է ամբողջ")
        self.go({p.k.brk: lit()}, self.ripple((float(p.X(0)), LOW1), size=1.0), self.ripple((float(p.X(0)), p.base2), size=1.0), t=1.6)
        self.finish_beat()

    # ================================================================ stop 6: the tank

    def b_task_ask(self):
        old = self.leave()
        d = self.d = Duo(FLOW, 1.55, 0.85, LOW2, 0.5, ticks=[(float(k), str(k)) for k in range(5)], up=((2.0, "2"), (-1.0, "-1")),
                         down=((3.0, "3"), (4.0, "4"), (5.0, "5")), names=("t", "x"), low=0.0, graph=0.0, range1=(0.60, 3.28))
        tank = self.tank = Tank(d)
        unit1 = self.new(at_left(label(W["rate"], 22, MUTED), X0 + 0.12, 3.50))
        unit2 = self.new(at_mid(label(W["minutes"], 22, MUTED), X0 + WIDE + 0.12, 1.98))
        into = self.new(at_mid(label(W["in"], 25, BLUE), float(d.X(2.75)), 2.35))
        out = self.new(at_mid(label(W["out"], 25, ORANGE), float(d.X(1.2)), 0.98))
        head = self.new(at_left(label(W["last"], 30), PANEL, 3.25))
        start = self.new(at_left(row(tex("V(0)=3", 38), label(W["litres"], 26), buff=0.18), PANEL, 2.50))
        peaks = self.new(at_left(tex("f(1)=2,\\quad f(3)=-1", 34), PANEL, 1.85))
        cont = self.new(at_left(row(tex("f", 32, MUTED), label(W["cont4"][0], 23, MUTED), tex("[0,\\,4]", 30, MUTED), label(W["cont4"][1], 23, MUTED), buff=0.12), PANEL, 1.28))
        ask = self.new(at_left(lines(W["q6"], 27), PANEL, 0.30))
        fname = self.new(at_mid(tex("f(t)", 32), float(d.X(1.0)) + 0.62, float(d.Y(2.0)) - 0.05))
        self.beat("task_ask")
        self.go(old, t=0.4)
        self.go(on(head), t=0.5)
        self.until_phrase("երեք լիտր ջուր")
        self.go(on(tank, start), t=0.7)
        self.until_phrase("Գրաֆիկը ցույց է տալիս")
        d.k.low.set_value(1.0)
        self.go(on(d, unit1, unit2), {d.k.dot: 1.0}, t=0.5)
        self.go({d.k.graph: 1.0}, on(fname), t=1.3, rate=calm)
        self.go(on(into, peaks, cont), t=0.5)
        self.until_phrase("առանցքից ներքև")
        self.go(on(out), t=0.5)
        self.until_phrase("Ամենաշատը քանի՞")
        self.go(on(ask), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_solve"], THINK["task_ask"])
        self.stop6 = (into, out, head, start, peaks, cont, ask)

    def b_task_answer(self):
        d, (into, out, head, start, peaks, cont, ask) = self.d, self.stop6
        five = self.new(at_left(row(tex("5", 60), label(W["litres"], 30), buff=0.2), PANEL + 0.35, -0.72))
        Vn = self.new(at_left(tex("V(x)=V(0)+\\int_0^x f(t)\\,dt", 32), X0 + 0.55, -2.55))
        a2 = self.new(at_mid(tex("2", 40, BLUE), float(d.X(1.0)), 2.05))
        a1 = self.new(at_mid(tex("1", 34, ORANGE), float(d.X(3.0)), 1.25))
        q = PANEL + 0.30
        r1 = [self.new(at_left(m, q, y)) for m, y in (
            (parts((r"\frac12\cdot 2\cdot 2=", INK), ("2", BLUE), size=38), 1.35), (parts(("3+", INK), ("2", BLUE), ("=5", INK), size=46), 0.55),
            (parts((r"\frac12\cdot 2\cdot 1=", INK), ("1", ORANGE), size=38), -0.40), (parts(("5-", INK), ("1", ORANGE), ("=4", INK), size=46), -1.20))]
        w1 = self.new(cross((q + 0.14, -2.05), 0.13, 5), at_left(tex("2", 38), q + 0.45, -2.05), at_left(label(W["no_start"], 23, MUTED), q + 0.90, -2.05, 3.2))
        w2 = self.new(cross((q + 0.14, -2.65), 0.13, 5), at_left(tex("3+2+1=6", 38), q + 0.45, -2.65), at_left(label(W["added_too"], 23, MUTED), PANEL + 0.44, -3.15, 3.9))
        self.allow_overlap(a2, a1)                                   # they stand in the coloured triangles
        top = d.on_F(2.0)
        most = self.new(still(dashes((top[0] + 0.12, top[1]), (self.tank.x0 - 0.06, top[1]), 0.15), stroke=(INK, 1.8)), check((top[0] - 0.46, top[1] + 0.20), 44), z=2.2)
        self.beat("task_answer")
        self.go(off(*self.paused), on(five), t=0.4)
        self.until_phrase("Քանի դեռ")
        d.k.trace.set_value(1.0), d.k.area.set_value(1.0)
        self.go({d.k.wall: 1.0, d.k.guide: 1.0, d.k.new: 1.0}, on(Vn), t=0.5)
        self.go({d.k.x: 2.0}, t=self.time_to("Առաջին եռանկյան", 2.5), rate=calm)
        self.until_phrase("Առաջին եռանկյան")
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (five, ask, cont, peaks)}, on(a2), {r1[0].op: win(1.0, 0.45, 1.0)}, t=0.8)
        self.until_phrase("երեք գումարած երկու")
        self.go(on(r1[1], most), self.ripple(top), t=0.7)
        self.until_phrase("Հետո մեկ լիտր")
        self.go({d.k.x: 4.0, a1.op: win(1.0, 0.5, 0.8), r1[2].op: win(1.0, 0.5, 0.8)}, off(out), t=self.time_to("վերջում մնում է", 1.6), rate=calm)
        self.go(on(r1[3]), {d.k.new: 0.0}, t=0.6)
        self.go(on(w1, w2), t=0.5)
        self.finish_beat(HOLD["task_answer"])

    # ================================================================ takeaway and the open question

    CARD_MOVE = (0.79, (-4.10, 0.0, 0.0), (-2.60, 0.10, 0.0))        # the card in `closing`: factor, fixed point (its left end), shift

    def takeaway_rows(self):
        x, xt = -3.30, -2.05                                         # the small pictures, the words
        ab = lambda size=33: tex("[a,\\,b]", size)
        first = VGroup(tex(r"F(x)=\int_a^x f(t)\,dt", 40), label(W["c1"], 27))
        second = VGroup(row(label(W["c2"][0], 27), ab(), label(W["c2"][1], 27), buff=0.13), label(W["c2"][2], 27), tex("F'(x)=f(x),\\quad a<x<b", 42))
        third = VGroup(row(label(W["c3"][0], 27), ab(), label(W["c3"][1], 27), buff=0.13), label(W["c3"][2], 27), tex(r"\int_a^b f(t)\,dt=\Phi(b)-\Phi(a)", 42))
        for block in (first, second, third):
            block.arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        VGroup(first, second, third).arrange(DOWN, buff=0.62, aligned_edge=LEFT).move_to([xt, 0.0, 0], aligned_edge=LEFT)
        self.blocks = (first, second, third)
        self.icons = [card_picture(i + 1, x, m.get_center()[1], self.CARD_MOVE) for i, m in enumerate(self.blocks)]
        return [self.new(first), self.new(second, around(second, 0.2, width=2.4)), self.new(third, around(third, 0.2, width=2.4))]

    def b_takeaway(self):
        old = self.leave()
        self.card = rows = self.takeaway_rows()
        self.beat("takeaway")
        self.go(old, t=0.7)
        (_, second, third), (p1, p2, p3) = self.blocks, self.icons
        self.until_phrase("Շարժվող պատով")
        self.go(on(rows[0], p1), {p1.k.w: (1.0, 0.1, 1.0, calm)}, t=self.time_to("Որտեղ սկզբնական", 2.0))               # the wall moves
        self.until_phrase("Որտեղ սկզբնական")
        self.go(on(rows[1], p2), t=0.7)
        self.until_phrase("ֆունկցիան անընդհատ է")
        self.go(self.mark(second[1], down=0.07), t=1.4)
        self.until_phrase("այնտեղ նորի")
        for q, t in ((0.06, 0.6), (0.95, 1.5), (0.58, 0.7)):                                                    # height above, slope below
            self.go({p2.k.q: q}, *([self.mark(second[2], down=0.07)] if q == 0.95 else []), t=t, rate=ease_in_out_sine)
        self.until_phrase("Իսկ եթե սկզբնականն")
        self.go(on(rows[2], p3), t=0.7)
        self.until_phrase("ամբողջ հատվածում")
        self.go(self.mark(third[0], down=0.07), t=1.4)
        self.until_phrase("ինտեգրալը ցանկացած")
        self.go({p3.k.bar: 1.0}, t=1.1, rate=ease_in_out_sine)
        self.until_phrase("նախնականի արժեքների")
        self.go(self.mark(third[1], down=0.07), t=1.0)
        self.until_phrase("տարբերությունն է երկու")
        self.go({p3.k.up: lit()}, self.mark(third[2], down=0.05, b=0.75), t=self.time_left(1.8, 3.0))              # the bar between the two values
        self.finish_beat()

    def b_closing(self):
        x = 0.95
        ax, ay, wide = x + 0.35, 0.15, 5.0                           # the small plot of the open question
        cq = 0.56
        g = lambda q: 0.95 + 0.42 * np.sin(4.6 * q + 0.4) + 0.35 * q
        X = lambda q: ax + wide * np.asarray(q, float)
        q = np.linspace(0, 1, 120)
        curve = corners(np.column_stack([X(q), ay + g(q)]))
        px, py = float(X(cq)), ay + g(cq)

        def plot(s, v):
            s["axis"].put(join(strokes([[ax - 0.25, ay]], [[ax + wide + 0.25, ay]]), strokes([[X(t), ay - 0.08] for t in (0, cq, 1)], [[X(t), ay + 0.08] for t in (0, cq, 1)])),
                          stroke=(MUTED, 2.4, v.a))
            s["graph"].put(curve, INK, 4.0, v.a, glow=0.45)
            s["guide"].put(dashes((px, ay), (px, py - 0.1), 0.13), stroke=(MUTED, 1.8, 0.8 * v.a))
            s["hole"].put(discs(px, py, 0.09), fill=(BG, v.a * v.up), stroke=(INK, 3.0, v.a * float(clip01(v.up * 6))))
            s["dot"].put(px, py + 0.78 * v.up, 0.095, INK, v.a * v.dot, glow=1.1)
        pic = Drawn(plot, [("shapes", "axis"), ("shapes", "guide"), ("glows", "graph"), ("shapes", "hole"), ("dots", "dot")], z=3.0, up=0.0, dot=0.0)
        head = self.new(at_left(label(W["home"], 27), x, 3.45, 5.9))
        names = self.new(*[at_mid(tex(t, 30, MUTED), float(X(v)), ay - 0.34) for t, v in (("a", 0), ("c", cq), ("b", 1))])
        inside = self.new(at_left(tex("a<c<b", 28, MUTED), ax + wide - 1.0, ay - 0.80))
        gname = self.new(at_left(row(tex("g", 36), label(W["changed"], 24, MUTED), buff=0.2), x, ay - 0.80, 3.6))
        q1 = self.new(at_left(row(label(W["h1"], 24), tex(r"G=F\,?", 32), buff=0.2), x, -2.20, 5.9))
        G = self.new(at_left(tex(r"G(x)=\int_a^x g(t)\,dt", 34), x, -1.42))
        q2 = self.new(at_left(label(W["h2"], 24), x, -2.75, 5.9))
        q3 = self.new(at_left(tex(r"G'(c)=g(c)\ ?", 40), x + 0.42, -3.30))
        comments = self.new(at_left(label(W["comments"], 22, MUTED), x, 2.98, 5.9))
        credit = self.new(at_left(label(W["credit"], 21, MUTED), -6.70, -3.72, 8.4))
        self.beat("closing")
        k, about, shift = self.CARD_MOVE
        self.go(*[m.animate.scale(k, about_point=np.array(about)).shift(shift) for m in self.card], {p.k.move: 1.0 for p in self.icons}, t=1.1)
        self.go(on(head), t=0.6)
        self.until_phrase("պատասխանը գրեք")
        self.go(on(comments), t=0.6)
        self.until_phrase("Անընդհատ ֆունկցիայի արժեքը")
        self.go(on(pic, names, inside), {pic.k.dot: 1.0}, t=0.7)
        self.until_phrase("միայն մեկ կետում")
        self.go({pic.k.up: 1.0}, on(gname), t=1.2, rate=ease_in_out_sine)
        self.until_phrase("Կփոխվի՞ մակերեսի")
        self.go(on(G, q1), t=0.6)
        self.until_phrase("Իսկ դրա ածանցյալն")
        self.go(on(q2, q3), t=0.6)
        self.until_phrase("ֆունկցիայի նոր արժեքին")
        self.go(on(credit), t=0.6)
        self.finish_beat(HOLD["closing"])
