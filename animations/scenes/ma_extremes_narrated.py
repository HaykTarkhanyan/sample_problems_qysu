"""The largest natural number is one: Weierstrass's theorems, for students who work along (script:
math_analysis/active_videos/extremes/PLAN.md, version 2; narration/ma_extremes.hy.json, 21 beats, six stops).

Perron's joke (stop); a box whose largest volume is taken for granted; x on (0; 1) (stop) and the point that climbs and has no place to
arrive; with the ends it lands: the theorem and its three conditions; the student destroys the maximum with one point (stop); the proof,
each step with its condition; the same proof on the broken example (stop); why the values are bounded; the box (stop); a fence on an open
interval (stop); takeaway; a question for the comments.

Steps (from animations/; PY = the main checkout's .venv python; heavy runs go to the cloud bench):
    PY tools/non_essential/check_anchors.py scenes/ma_extremes_narrated.py narration/ma_extremes.hy.json
    PY tools/non_essential/draft_narration.py narration/ma_extremes.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/ma_extremes_narrated.py MaExtremesNarrated
    NARRATION_DRAFT=1 MA_FROM=upper MA_TO=land PY tools/render_check.py scenes/ma_extremes_narrated.py MaExtremesNarrated
MA_FROM / MA_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations and has no sound.
About 9 min of video. The drawing layer is in ma_extremes_stage.py.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_extremes_stage import (  # noqa: E402
    BG, BLUE, DOWN, INK, MUTED, NOTHING, ORANGE, RED, RIGHT, Carton, Chip, Drawn, ExtremesBase, Line, Mark, Plot, Shown, VMobject,
    around, arrow, check_at, corners, cross_at, dashes, discs, ease_in_out_sine, fit, frame, label, left_at, linear, lines, off, on, parts,
    smooth, strokes, tex, win, words,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": "Ամենամեծ բնական թիվը մեկն է",
    # the joke
    "line_1": "$N$՝ ամենամեծ բնական թիվը", "line_3": "Անհնար է. $N$-ն ամենամեծն է",
    "slip": "Գտեք սխալը", "which_line": "Ո՞ր տողում է այն",
    "if_exists": ("Եթե ամենամեծը", "գոյություն ունի,", "ապա այն 1-ն է"),
    "candidate": "թեկնածու", "exists_q": "Գոյություն ունի՞", "claim": "Պնդում՝ ամենամեծ բնական թիվը գոյություն ունի", "perron": "Պերոնի պարադոքսը",
    # stops
    "find": "Դադար տվեք և գտեք սխալը", "reason": "Դադար տվեք և հիմնավորեք", "place": "Դադար տվեք և դրեք կետը", "choose": "Դադար տվեք և ընտրեք",
    "compute": "Դադար տվեք և հաշվեք", "solve": "Դադար տվեք և լուծեք",
    # the box
    "side": "12 սմ", "low": "ցածր", "narrow": "նեղ", "largest_v": "Ո՞րն է ամենամեծ ծավալը", "real": "իրական տուփ",
    # x on (0; 1)
    "largest_q": "Ո՞րն է մեծագույն արժեքը", "opt_a": "ա) $1$", "opt_b": "բ) $0{,}999\\ldots$", "opt_c": "գ) գոյություն չունի", "why": "Ինչո՞ւ",
    "sup": "ճշգրիտ վերին եզր", "finite_nines": "Վերջավոր թվով 9՝ $0{,}9\\ldots 9<1$", "all_nines": "Անվերջ շատ 9՝ $0{,}(9)=1$",
    # the theorem
    "weierstrass": "Վայերշտրասի թեորեմը", "th_if": "Եթե $f$-ն անընդհատ է $[a;b]$-ում,", "th_then": "ապա գոյություն ունեն $c,d\\in[a;b]$՝",
    "every_x": "ցանկացած $x\\in[a;b]$-ի համար",
    "chip_1": "$f$-ն անընդհատ է", "chip_2": "ծայրերը ներառված են", "chip_3": "սահմանափակ է", "segment": "հատված",
    # break it
    "wish": ("Ընտրեք $f(1)$-ն այնպես, որ", "մեծագույն արժեք չլինի"), "gave_up": ("Ո՞ր պայմանից", "հրաժարվեցիք"),
    "case_0": "$f(1)<1$՝ $\\max f$ չկա", "case_1": "$f(1)=1$՝ $\\max f=1$", "case_2": "$f(1)=2$՝ $\\max f=2$",
    # the proof
    "for_now": "Առայժմ՝ արժեքները վերևից սահմանափակ են", "example": "օրինակ", "is_value": "$M$-ն արժե՞ք է",
    "for_n": ("Ցանկացած $n$-ի համար", "գոյություն ունի $x_n$՝"),
    "lemma": "(Բոլցանո-Վայերշտրաս)", "pre_1": "1. հատվածը սահմանափակ է", "pre_2": "2. ծայրերը ներառված են", "pre_3": "3. $f$-ն անընդհատ է $c$ կետում",
    # the broken step
    "rule": "Կետերը և արժեքները՝", "which_step": "Ո՞ր քայլն այստեղ ճիշտ չէ", "same_for": "նույնը՝ $\\frac1x$, $(0;1]$, $0\\notin(0;1]$",
    # bounded
    "not_bounded": "Իսկ եթե արժեքները վերևից սահմանափակ չե՞ն", "contradiction": "Հակասություն", "proved": "Ապացուցված է՝ վերևից սահմանափակ են",
    "for_min": "Փոքրագույն արժեքի համար՝ $-f$", "below": "$-f$-ը վերևից, ուրեմն $f$-ը ներքևից",
    # the box again
    "candidates": "Թեկնածուներ", "everywhere": "$V$-ն ամենուր ունի ածանցյալ", "exists": "Ամենամեծը գոյություն ունի", "answer": "Պատասխան՝ $V=128$ սմ³",
    # the fence
    "last": "Վերջին խնդիրը", "fence": "ցանկապատը՝ 20 մ", "friend": ("«Միջակայքը բաց է, ուրեմն", "ամենամեծ մակերեսը", "գոյություն չունի»"),
    "right_q": "Իրավացի՞ է։ Եթե ոչ՝ $S=\\,?$", "hint": "Հուշում՝ ավելացրեք ծայրերը", "silent": ("Պայմանը խախտված է.", "երաշխիք չկա, արգելք էլ չկա"),
    "m2": "մ²", "cm3": "սմ³", "first_example": "առաջին օրինակը",
    # takeaway
    "sum_up": "Ամփոփում",
    "take_1": ("Հատվածում անընդհատ ֆունկցիան ընդունում է", "իր մեծագույն և փոքրագույն արժեքները"),
    "take_2": ("Պայմաններից մեկը խախտված է՝ երաշխավորված չէ.", "մեծագույն արժեքը կարող է գոյություն ունենալ, կարող է և ոչ"),
    "take_3a": "Նախ՝ գոյություն ունի՞ մեծագույն արժեքը", "take_3b": ("Հետո՝ համեմատում ենք ծայրերը և այն ներքին կետերը,", "որտեղ $f'=0$ կամ $f'$-ը գոյություն չունի"),
    "take_4": "Այլապես ամենամեծ բնական թիվը 1-ն է",
    "source": "Թեորեմներ 2.3 և 2.4՝ Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1",
    # closing
    "home": "Մի հարց տանը մտածելու համար",
    "home_q": ("1 մ երկարությամբ պարզ փակ կորերից", "ո՞րն է պարփակում ամենամեծ մակերեսը"), "plain": "հարթության վրա, առանց ինքնահատումների", "one_m": "1 մ",
    "claim_q": ("«Շրջանագիծը, որովհետև ցանկացած ուրիշ կոր", "կարելի է փոխել այնպես, որ երկարությունը", "մնա նույնը, իսկ մակերեսը մեծանա»"),
    "missing": ("Ի՞նչ է դեռ պակասում", "այս դատողությանը"), "comments": "Պատասխանը գրեք մեկնաբանություններում",
    "small_1": ("Հատվածում անընդհատ", "ֆունկցիան ընդունում է", "իր մեծագույն և", "փոքրագույն արժեքները"), "small_2": ("Պայմանը խախտված է՝", "երաշխավորված չէ"),
}

BEATS = ["hook", "slip_ask", "slip_answer", "box", "open_ask", "climb", "theorem", "break_ask", "break_answer", "upper", "gather", "land", "step_ask",
         "step_answer", "bounded", "box_ask", "box_answer", "task_ask", "task_answer", "takeaway", "closing"]
CHAPTERS = ["hook", "box", "open_ask", "break_ask", "upper", "step_ask", "bounded", "box_ask", "task_ask", "takeaway", "closing"]   # they start from an empty screen
THINK = {"slip_ask": 6, "open_ask": 7, "break_ask": 8, "step_ask": 7, "box_ask": 8, "task_ask": 8}          # seconds, PLAN.md

# ---------------------------------------------------------------- numbers (proved in math_analysis/active_videos/extremes/check_numbers.py)
A, B, Q = 0.3, 3.8, 0.62
XN = [1 - 0.42 * Q ** ((n - 1) // 2) if n % 2 else 3 + 0.3 * Q ** ((n - 2) // 2) for n in range(1, 9)]       # the points of the proof
CHOSEN = [0, 2, 4, 6]                                                          # x_1, x_3, x_5, x_7


def hills(x):
    return 1 - np.cos(np.pi * np.asarray(x, float))


def volume(s):
    return s * (12 - 2 * s) ** 2


def area(x):
    return x * (10 - x)


assert all(hills(x) > 2 - 1 / n for n, x in enumerate(XN, 1)) and volume(2) == 128 and area(5) == 25

COL, WIDE = 2.35, 4.50                                                         # the right column: left edge, width
CHIP_Y = 3.50


def mix(a, b, u):
    return a + (b - a) * u


def col(mob, y, dx=0.0):
    """Into the right column, its left edge on the edge of the column."""
    fit(mob, WIDE - dx)
    return left_at(mob, COL + dx, y)


def stroke(points, color=INK, width=3.0, opacity=1.0):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    m.points = points
    return m


def bump(u):
    """1 at 0, 0 outside (-1, 1): a light that passes."""
    return float(np.clip(1 - abs(u), 0, 1)) ** 1.5


class MaExtremesNarrated(ExtremesBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_extremes"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        self.partial = (i, j) != (0, len(BEATS) - 1)
        self.chips = None
        start = max(BEATS.index(c) for c in CHAPTERS if BEATS.index(c) <= i)
        if start < i:
            self.next_section("before", skip_animations=True)
        for k in range(start, j + 1):
            if k == i and start < i:
                self.next_section("shown", skip_animations=False)
            getattr(self, f"b_{BEATS[k]}")()

    # ================================================================ shared: the three conditions

    def conditions(self):
        """The chips in one row at the top edge; made once."""
        if self.chips is None:
            texts = [words(W[f"chip_{i}"], 23) for i in (1, 2, 3)]
            gap = 0.40
            x = -(sum(m.width + 0.86 for m in texts) + 2 * gap) / 2
            self.chips = []
            for m in texts:
                chip = Chip(m, x, CHIP_Y)
                self.chips.append(chip)
                x = chip.x1 + gap
        return self.chips

    def chip_states(self, *names):
        out = {}
        for chip, name in zip(self.conditions(), names):
            out.update(chip.to(name))
        return out

    def chip_mobs(self):
        return [m for c in self.conditions() for m in c.pair]

    def chip_beat(self, i, name=None, *more, t=0.8):
        """A chip takes a state and glows for a moment."""
        chip = self.conditions()[i]
        self.go({**(chip.to(name) if name else {}), chip.box.k.beat: 1.0}, *more, t=0.45 * t, rate=ease_in_out_sine)
        self.go({chip.box.k.beat: 0.0}, t=0.55 * t, rate=ease_in_out_sine)

    def think(self, text, seconds):
        super().think(W[text], float(seconds))

    # ================================================================ the joke

    def b_hook(self):
        y = -3.0
        pos = lambda n: -5.2 + (n - 1)  # noqa: E731
        self.far, self.square = 1.0, 4.6                                       # where N and N^2 stand

        def rail(s, v):
            s["rail"].put(np.vstack([arrow([-6.3, y], [6.3, y], 0.2), strokes([[pos(n), y - 0.09] for n in (1, 2, 3)], [[pos(n), y + 0.09] for n in (1, 2, 3)])]),
                          stroke=(MUTED, 3, v.a))

            def arc(x0, x1, high, u):
                q = np.linspace(0, np.pi * u, max(2, int(40 * u) + 2))
                p = np.stack([(x0 + x1) / 2 - (x1 - x0) / 2 * np.cos(q), y + 0.10 + high * np.sin(q)], 1)
                pts = [corners(p)] if u > 0.03 else []
                if u > 0.5:
                    d = p[-1] - p[-2]
                    d = d / np.linalg.norm(d)
                    side = np.array([-d[1], d[0]])
                    pts.append(corners([p[-1] - 0.17 * d + 0.08 * side, p[-1], p[-1] - 0.17 * d - 0.08 * side]))
                return pts
            one = arc(self.far, self.square, 0.75, v.jump)
            s["jump"].put(np.vstack(one) if one else NOTHING, stroke=(INK, 3.4, v.a * v.arc))
            s["stop"].put(strokes([[2.55, y + 0.62]], [[3.05, y + 1.08]]), stroke=(INK, 5, v.a * v.stop * v.arc))
            hops = [q for i in range(4) for q in arc(self.far + i, self.far + i + 1, 0.34, float(np.clip(v.hops - i, 0, 1)))]
            s["hops"].put(np.vstack(hops) if hops else NOTHING, stroke=(INK, 3.4, v.a))
            s["dot"].put(discs(v.n, y, 0.10), fill=(INK, v.a * v.mark))
            s["goal"].put(discs(self.square, y, 0.08), fill=(INK, v.a * v.arc * (v.jump > 0.98)))
        self.rail = r = Drawn(rail, shapes=("rail", "jump", "stop", "hops", "goal", "dot"), n=self.far, mark=0.0, jump=0.0, arc=1.0, stop=0.0, hops=0.0)
        self.numbers = self.new(*[tex(str(n), 32, MUTED).move_to([pos(n), y + 0.36, 0]) for n in (1, 2, 3)], tex(r"\ldots", 36, MUTED).move_to([pos(4), y + 0.22, 0]))
        self.n_name = Shown(tex("N", 36), place=lambda: (r.k.n.get_value(), y - 0.38))
        square = self.new(tex("N^2", 36).move_to([self.square, y - 0.34, 0]))
        self.title_ = self.new(label(W["title"], 36).move_to([0, 3.35, 0]))
        for m in (self.title_, r, self.numbers):                              # something is there from the first frame
            m.op.set_value(1.0)
            m.follow()
            self.add(m)
        self.beat("hook")
        self.ys = ys = (2.10, 1.20, 0.30, -0.60)
        rows = [words(W["line_1"], 35), tex(r"N\ne 1\ \Rightarrow\ N^2>N", 48), words(W["line_3"], 35), tex("N=1", 48)]
        self.rows = [self.new(tex(f"{i + 1}.", 38, MUTED).move_to([-5.72, q, 0]), left_at(m, -5.30, q)) for i, (m, q) in enumerate(zip(rows, ys))]
        self.until_phrase("Առաջին տող")
        self.go(on(self.rows[0]), {r.k.mark: 1.0}, on(self.n_name), t=0.7)
        self.until_phrase("Երկրորդ")
        self.go(on(self.rows[1]), {r.k.jump: win(1.0, 0.3, 1.0), square.op: win(1.0, 0.7, 1.0)}, t=1.2)
        self.until_phrase("Երրորդ")
        self.go(on(self.rows[2]), {r.k.stop: win(1.0, 0.3, 1.0)}, t=0.8)
        self.until_phrase("Չորրորդ")
        self.go(on(self.rows[3]), {r.k.arc: win(0.0, 0.0, 0.4)}, {square.op: win(0.0, 0.0, 0.4)}, {r.k.n: win(pos(1), 0.25, 1.0, ease_in_out_sine)}, t=1.7)
        self.finish_beat()

    def b_slip_ask(self):
        self.beat("slip_ask")
        two = self.new(left_at(tex("2>1", 48), -2.60, self.ys[3]))
        self.until_phrase("երկուսը մեկից մեծ է")
        self.go(on(two), t=0.5)
        self.until_phrase("չորս տողից մեկում")
        self.go({m.op: 0.40 for m in self.rows}, t=0.4)
        self.go({m.op: 1.0 for m in self.rows}, t=0.4)
        self.until_phrase("Ո՞ր տողում")
        self.marks = [Mark(-6.40, q) for q in self.ys]
        ask = self.new(col(words(W["slip"], 34), 1.65), col(words(W["which_line"], 28), 0.95))
        self.go(on(*self.marks, ask), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think("find", THINK["slip_ask"])
        self.asked = [ask, two]

    def b_slip_answer(self):
        r, ys = self.rail, self.ys
        self.beat("slip_answer")
        number = self.new(tex("1.", 38, RED).move_to([-5.72, ys[0], 0]))
        red = self.new(left_at(words(W["line_1"], 35, RED), -5.30, ys[0]))
        self.go(self.marks[0].to("bad"), on(red, number), off(self.rows[0], *self.asked), t=0.6)
        self.until_phrase("Մնացած քայլերը ճիշտ են")
        right = 1.70
        brace = self.new(stroke(corners([[right - 0.14, ys[1] + 0.36], [right, ys[1] + 0.36], [right, ys[3] - 0.36], [right - 0.14, ys[3] - 0.36]]), INK, 3))
        for i in (1, 2, 3):
            self.go(self.marks[i].to("ok"), t=0.32)
        text = self.new(col(lines(W["if_exists"], 28), 0.80 + 0.45))
        text[0].move_to([COL + text[0].width / 2, (ys[1] + ys[3]) / 2, 0])
        self.go(on(brace, text), t=0.6)
        self.until_phrase("այն գոյություն չունի")
        plus = [self.new(tex(s, 34).move_to([self.far + i, -3.36, 0])) for i, s in ((1, "N{+}1"), (2, "N{+}2"))]
        self.go({r.k.n: win(self.far, 0.0, 0.4), r.k.hops: win(4.0, 0.35, 1.0, linear), plus[0].op: win(1.0, 0.5, 0.65), plus[1].op: win(1.0, 0.65, 0.8)}, t=1.9)
        self.until_phrase("միակ թեկնածուին")
        box = self.new(frame(-5.46, -3.74, ys[3] - 0.38, ys[3] + 0.38, INK, 2.8))
        cand = self.new(left_at(words(W["candidate"], 28), -3.50, ys[3]))
        self.go(on(box, cand), t=0.5)
        self.until_phrase("չապացուցեց")
        doubt = self.new(left_at(words(W["exists_q"], 28, RED), cand.get_right()[0] + 0.32, ys[3]))
        self.go(on(doubt), t=0.5)
        self.until_phrase("արդեն պնդում է")
        claim = self.new(left_at(fit(words(W["claim"], 28, RED), 8.6), -5.30, ys[0]))
        who = self.new(left_at(words(W["perron"], 24, MUTED), COL, -1.55))
        self.go(off(red), {claim.op: win(1.0, 0.4, 1.0), who.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.finish_beat()

    # ================================================================ the box

    def b_box(self):
        self.clear_all()
        self.beat("box")
        c = Carton((-3.0, -0.30), 0.37, s=2.5)
        half = 6 * 0.37
        sizes = self.new(label(W["side"], 26, MUTED).move_to([-3.0, -0.30 - half - 0.35, 0]), label(W["side"], 26, MUTED).move_to([-3.0 - half - 0.65, -0.30, 0]))
        self.go(on(c, sizes), t=0.7)
        self.until_phrase("կտրում ենք չորս հավասար քառակուսի")
        self.go({c.k.lines: win(1.0, 0.0, 0.35), c.k.cut: win(1.0, 0.35, 1.0)}, t=1.5)
        self.until_phrase("ծալում տուփ")
        self.go(off(sizes), {c.k.tilt: win(1.0, 0.0, 0.7), c.k.fold: win(1.0, 0.25, 1.0)}, t=1.5)
        tags = [Shown(tex("s", 38), place=lambda: c.edge("height")), Shown(tex("12-2s", 36), place=lambda: c.edge("front")), Shown(tex("12-2s", 36), place=lambda: c.edge("side") + [0.35, 0])]
        formula = self.new(col(parts(("V(s)", BLUE), ("=s(12-2s)^2", INK), size=42), 2.35))
        dom = self.new(col(tex("0<s<6", 38), 1.70))
        self.go(on(tags[0], tags[1], formula, dom), t=0.6)
        low, narrow = (self.new(label(W[k], 30).move_to([-3.0, -3.0, 0])) for k in ("low", "narrow"))
        self.until_phrase("տուփը ցածր է")
        self.go({c.k.s: 0.7}, on(low), t=1.0, rate=smooth)
        self.until_phrase("եթե մեծ են՝ նեղ")
        self.go({c.k.s: 4.9, low.op: win(0.0, 0.0, 0.25), narrow.op: win(1.0, 0.5, 0.9)}, t=1.3, rate=smooth)
        self.until_phrase("Ո՞ր տուփի")
        ask = self.new(col(words(W["largest_v"], 30), 0.55))
        self.go(on(ask), off(narrow), {c.k.s: 3.2}, t=1.2)
        self.until_phrase("ածանցյալը հավասարեցնում ենք զրոյի")
        zero = self.new(col(tex("V'(s)=0", 42), -0.65))
        self.go(on(zero), t=0.6)
        self.until_phrase("գտնում թեկնածուին")
        cand = self.new(left_at(words(W["candidate"], 28), zero.get_right()[0] + 0.45, -0.65))
        self.go(on(cand), t=0.5)
        self.until_phrase("որտեղի՞ց գիտենք")
        doubt = self.new(col(words(W["exists_q"], 32, RED), -1.75))
        self.go(on(doubt), t=0.6)
        self.finish_beat()

    # ================================================================ x on (0; 1), the climb

    def b_open_ask(self):
        self.clear_all()
        self.beat("open_ask")
        self.lens = L = Line((0.45, 1.85), 5.6, 4.25)
        x0, y0 = L.corner
        x1, y1 = L.end

        def axes(s, v):
            near = 1 - L.far()
            s["ruler"].put(np.vstack([arrow([x0, y0 - 0.15], [x0, y1 + 0.62], 0.15), strokes([[x0 - 0.08, y1]], [[x0 + 0.08, y1]])]), stroke=(MUTED, 2.6, 0.9 * v.a))
            s["floor"].put(np.vstack([arrow([x0 - 0.15, y0], [x1 + 0.75, y0], 0.15), strokes([[x1, y0 - 0.08]], [[x1, y0 + 0.08]])]), stroke=(MUTED, 2.6, 0.9 * v.a * near))
            s["window"].put(frame(x0, x1 + 0.75, y0, y1 + 0.62, radius=0.05).points, stroke=(MUTED, 2.0, 0.55 * v.a * (1 - near)))
            z = L.z.get_value()
            for i in range(9):                                                  # a net round (1, 1) that is similar to itself, so the growing is seen
                q = 2.0 ** (z - np.floor(z) - i)
                p = np.vstack([strokes([[x1 - q * L.wide, y0]], [[x1 - q * L.wide, y1 + 0.62]]), strokes([[x0, y1 - q * L.high]], [[x1 + 0.75, y1 - q * L.high]])])
                s[f"net{i}"].put(p if q <= 1.0 else NOTHING, stroke=(MUTED, 1.6, 0.42 * v.a * (1 - near) * np.clip(q * 14, 0, 1)))
        self.axes_ = Drawn(axes, shapes=("floor", "window", *[f"net{i}" for i in range(9)], "ruler"))

        def graph(s, v):
            a, b = L.corner, L.end - 0.10 * np.array([L.wide, L.high]) / np.hypot(L.wide, L.high) * (1 - v.shut)
            s["line"].put(strokes([a], [a + v.u * (b - a)]) if v.u > 0.01 else NOTHING, BLUE, 5.0, v.a, glow=0.35)
        self.curve = Drawn(graph, glows=("line",), u=0.0, shut=0.0)

        def ends(s, v):
            near = 1 - L.far()
            s["low"].put(discs(*L.corner, 0.10), fill=(BG, v.a * near * (1 - v.shut0)), stroke=(BLUE, 3.6, v.a * near))
            s["low_in"].put(discs(*L.corner, 0.10), fill=(BLUE, v.a * near * v.shut0))
            r = 0.115 * (1 + 0.45 * v.beat)
            s["top"].put(discs(*L.end, r), fill=(BG, v.a * (1 - v.red)), stroke=(BLUE, 3.8, v.a * (1 - v.red)))
            s["red"].put(discs(*L.end, r), RED, 4.6, v.a * v.red, glow=0.8 + v.beat)
            s["red_in"].put(discs(*L.end, r - 0.03), fill=(BG, v.a * v.red))
        self.rings = Drawn(ends, shapes=("low", "low_in", "top", "red_in"), glows=("red",), shut0=0.0, red=0.0, beat=0.0)
        self.names_ = self.new(tex("0", 32, MUTED).move_to([x0 - 0.28, y0 - 0.30, 0]), tex("1", 32, MUTED).move_to([x1, y0 - 0.36, 0]), tex("x", 34, MUTED).move_to([x1 + 0.98, y0, 0]))
        self.one = self.new(tex("1", 32, MUTED).move_to([x0 - 0.30, y1, 0]))
        self.level = Drawn(lambda s, v: s["line"].put(strokes([[x0, y1]], [[mix(x0, x1 + 0.75, v.u), y1]]) if v.u > 0.01 else NOTHING, ORANGE, 4.0, v.a, glow=0.35),
                           glows=("line",), u=0.0)
        self.point = Drawn(lambda s, v: s["dot"].put(discs(*L.at(L.x.get_value()), 0.095), fill=(INK, v.a), stroke=(BG, 2, v.a)), shapes=("dot",))
        self.guide = Drawn(lambda s, v: s["dash"].put(dashes([x0, L.at(L.x.get_value())[1]], L.at(L.x.get_value()), 0.09, 0.08), stroke=(INK, 2.2, 0.75 * v.a)), shapes=("dash",))
        self.top = Drawn(lambda s, v: s["dot"].put(*L.end, 0.12, INK, v.a, glow=1.0 + 0.8 * v.big), dots=("dot",), big=0.0)
        self.layers(self.axes_, self.level, self.curve, self.guide, self.rings, self.point, self.top)
        self.formula = self.new(col(parts(("f(x)=x", BLUE), (r",\quad 0<x<1", INK), size=40), 2.75))
        self.go(on(self.axes_, self.names_, self.one), t=0.6)
        self.until_phrase("դրա արժեքը հենց իքսն է")
        first = self.new(col(tex("f(x)=x", 40, BLUE), 2.75))
        self.go({self.curve.op: win(1.0, 0.0, 0.1), self.curve.k.u: 1.0}, on(first), t=1.2)
        self.until_phrase("բաց միջակայքում է")
        self.go(on(self.rings, self.formula), {first.op: 0.0}, t=0.6)
        self.until_phrase("Ո՞րն է մեծագույն արժեքը")
        q = self.new(col(words(W["largest_q"], 29), 1.75))
        self.go(on(q), t=0.5)
        opts = [self.new(col(words(W[f"opt_{k}"], 30), y, 0.15)) for k, y in zip("abc", (0.90, 0.20, -0.50))]
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(opts[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ զրո ամբողջ")
        self.go(on(opts[1]), t=0.5)
        self.until_phrase("Երրորդ՝ այն")
        why = self.new(col(words(W["why"], 32), -1.32))
        self.go(on(opts[2]), {why.op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.until_phrase("Դադար տվեք")
        self.think("reason", THINK["open_ask"])
        self.asked = [q, *opts, why]

    def b_climb(self):
        L, end = self.lens, self.lens.end
        x0, y0 = L.corner
        self.beat("climb")
        tick = self.new(check_at(COL + 4.05, -0.50, 46))
        self.go(on(tick), {self.rings.k.red: 1.0}, t=0.5)
        self.until_phrase("միջակայքի ցանկացած իքս")
        L.x.set_value(0.40)
        gen, mid = 0.40, 0.70
        px, pm = L.at(gen), L.at(mid)
        drop = self.new(stroke(dashes(px, [px[0], y0], 0.08, 0.08), MUTED, 2.4), tex("x", 36).move_to([px[0], y0 - 0.36, 0]))
        self.go(off(*self.asked, tick), {self.point.op: win(1.0, 0.4, 1.0), drop.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("միջնակետն ավելի մեծ է")
        h = y0 + 0.30
        steps = self.new(stroke(np.vstack([arrow([px[0] + 0.05, h], [pm[0] - 0.05, h]), arrow([pm[0] + 0.05, h], [end[0] - 0.05, h])]), INK, 3.4))
        half = self.new(stroke(discs(*pm, 0.09), INK, 3.2), stroke(dashes(pm - [0, 0.1], [pm[0], y0], 0.08, 0.08), MUTED, 2.4), tex(r"\tfrac{x+1}{2}", 38).move_to([pm[0], y0 - 0.48, 0]))
        rule = self.new(col(tex(r"x<\frac{x+1}{2}<1", 46), 1.55))
        self.go(on(steps), {half.op: win(1.0, 0.4, 1.0), rule.op: win(1.0, 0.5, 1.0)}, t=1.2)

        values = ("0{,}9", "0{,}95", "0{,}975", "0{,}9875")
        shown = [tex(s, 34) for s in values]
        shown = [Shown(m, place=lambda w=m.width: (x0 - 0.18 - w / 2, L.at(L.x.get_value())[1])) for m in shown]
        near = float(np.log2(2.75 / (0.1 * L.wide)))
        self.until_phrase("Սկսենք զրո ամբողջ")
        self.go(off(steps, half, drop, self.names_), {L.x: win(0.9, 0.0, 0.45), L.z: win(near, 0.30, 1.0, ease_in_out_sine), shown[0].op: win(1.0, 0.75, 1.0), self.guide.op: win(1.0, 0.6, 1.0)}, t=2.3)

        def hop(i, t):
            self.go({L.x: 1 - 0.1 / 2**i, shown[i - 1].op: win(0.0, 0.0, 0.35), shown[i].op: win(1.0, 0.5, 1.0)}, t=t, rate=ease_in_out_sine)
        double = self.new(tex(r"\times 2", 56).move_to([end[0] + 0.12, y0 + 0.55, 0]))
        self.until_phrase("Բարձրանանք միջնակետ")
        hop(1, 0.8)
        self.until_phrase("նկարը խոշորացնենք")
        self.go({L.z: near + 1}, {double.op: win(1.0, 0.0, 0.3)}, t=1.7, rate=ease_in_out_sine)
        self.go(off(double), t=0.3)
        self.until_phrase("մեկը դարձյալ առջևում է")
        self.pulse(self.rings.k.beat, 0.9)
        self.until_phrase("Ավելի մոտ", lead=0.6)
        hop(2, 0.50)
        self.go({L.z: near + 2}, {double.op: win(1.0, 0.0, 0.3)}, t=0.75, rate=ease_in_out_sine)
        double.op.set_value(0.0)
        self.until_phrase("Էլ ավելի մոտ")
        hop(3, 0.60)
        self.go({L.z: near + 3}, {double.op: win(1.0, 0.0, 0.3)}, t=0.90, rate=ease_in_out_sine)
        self.go(off(double), t=0.2)
        self.until_phrase("երբեք չի հասնում")
        self.pulse(self.rings.k.beat, 0.9)
        self.until_phrase("ճշգրիտ վերին եզրն է")
        sup = self.new(col(parts((r"\sup_{(0;1)} f", INK), ("=1", ORANGE), size=44), 0.35))
        name = self.new(left_at(words(W["sup"], 23, MUTED), COL + 0.05, -0.32))
        self.go({self.level.op: win(1.0, 0.0, 0.1), self.level.k.u: 1.0}, on(sup, name), t=0.9)
        self.until_phrase("ինքն արժեք չէ")
        less = self.new(col(tex("f(x)=x<1", 44), -1.10))
        self.go(on(less), t=0.5)
        nines = self.new(col(words(W["finite_nines"], 25), -2.20), col(words(W["all_nines"], 25), -2.75))
        self.go(on(nines), t=0.6)
        self.values, self.after = shown, [rule, sup, name, less, nines]
        self.finish_beat(hold=1.0)

    def b_theorem(self):
        L = self.lens
        x0, y0 = L.corner
        x1, y1 = L.end
        chips = self.conditions()
        self.beat("theorem")
        closed = self.new(col(parts(("f(x)=x", BLUE), (r",\quad 0\le x\le 1", INK), size=40), 2.75))
        z0, start = L.z.get_value(), L.x.get_value()

        def slide(u):
            """The point walks along the line on the screen while the lens goes back (it would leave the picture otherwise)."""
            e = ease_in_out_sine(u)
            x = 1 - mix((1 - start) * 2**z0, 0.65, e) / 2 ** (z0 * (1 - e))
            return (start - x) / (start - 0.35)
        self.go(off(*self.after, self.values[-1], self.guide, self.level), {self.formula.op: win(0.0, 0.0, 0.3), closed.op: win(1.0, 0.6, 1.0), L.z: win(0.0, 0.0, 0.85, ease_in_out_sine),
                L.x: win(0.35, 0.0, 0.85, slide), self.names_.op: win(1.0, 0.75, 1.0), self.rings.k.shut0: win(1.0, 0.8, 1.0), self.rings.k.red: win(0.0, 0.8, 1.0)}, t=1.4)
        self.until_phrase("կետն ունի որտեղ հասնել")
        self.go({L.x: 1.0}, {self.curve.k.shut: win(1.0, 0.85, 1.0), self.top.op: win(1.0, 0.92, 1.0)}, t=1.4, rate=ease_in_out_sine)
        self.go(off(self.point), {self.top.k.big: 1.0}, self.ripple(L.end, size=0.8), t=0.45)
        self.go({self.top.k.big: 0.0, self.level.op: 1.0}, t=0.45)
        self.until_phrase("Վայերշտրասի թեորեմն")
        head = self.new(col(words(W["weierstrass"], 32), 2.35))
        cond = self.new(col(words(W["th_if"], 26), 1.65))
        self.go(off(closed), {head.op: win(1.0, 0.4, 1.0), cond.op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.until_phrase("ընդունում է իր մեծագույն")
        then = self.new(col(words(W["th_then"], 26), 0.98))
        main = self.new(col(parts(("m=f(d)", INK), (r"\le f(x)\le", BLUE), ("f(c)=", INK), ("M", ORANGE), size=40), 0.20))
        every = self.new(col(words(W["every_x"], 26), -0.50))
        c, d = self.new(tex("c=1", 34).move_to([x1, y0 - 0.80, 0])), self.new(tex("d=0", 34).move_to([x0, y0 - 0.80, 0]))
        big, small = self.new(tex("M", 36, ORANGE).move_to([x0 - 0.72, y1, 0])), self.new(tex("m", 36).move_to([x0 - 0.72, y0, 0]))
        self.go(on(then), {main.op: win(1.0, 0.3, 1.0), every.op: win(1.0, 0.5, 1.0)}, on(c, big), t=0.9)
        self.until_phrase("փոքրագույն արժեքները")
        self.go(on(d, small), t=0.5)
        self.until_phrase("ֆունկցիան անընդհատ է")
        self.go(chips[0].to("ok"), t=0.5)
        self.until_phrase("միջակայքը ներառում է")
        self.go(chips[1].to("ok"), t=0.5)
        self.until_phrase("սահմանափակ է")
        a, b, y = chips[1].x0, chips[2].x1, CHIP_Y - 0.36
        brace = self.new(stroke(corners([[a, y], [a, y - 0.13], [b, y - 0.13], [b, y]]), MUTED, 2.8), label(W["segment"], 23, MUTED).move_to([(a + b) / 2, y - 0.37, 0]))
        self.go(chips[2].to("ok"), {brace.op: win(1.0, 0.5, 1.0)}, t=0.8)
        self.finish_beat()

    # ================================================================ the student breaks it

    def b_break_ask(self):
        self.clear_all(keep=self.chip_mobs() if self.chips else ())
        self.beat("break_ask")
        self.pl = pl = Plot((-5.2, 0.45, -2.75, 2.15), (0, 1), (0, 2.2))
        axes = pl.axes(((0, "0", -0.2), 1), (1, 2), over=0.55)
        x1 = float(pl.X(1))
        self.curve = pl.graph(lambda x, v: x, 0, 0.985)
        self.low = pl.bead(lambda v: (0, 0), BLUE, 0.10)

        def ring(s, v):
            p = pl.at(1, 1)
            s["blue"].put(discs(*p, 0.115), fill=(BG, v.a), stroke=(BLUE, 3.8, v.a * (1 - v.red)))
            s["red"].put(discs(*p, 0.115 * (1 + 0.4 * v.beat)), RED, 4.6, v.a * v.red, glow=0.8 + v.beat)
        self.ring = Drawn(ring, shapes=("blue",), glows=("red",), red=0.0, beat=0.0)
        self.guide = pl.seg(lambda v: ((1, 0), (1, 2.2)), MUTED, 3.0, dashed=True)

        def last(s, v):
            s["dot"].put(*pl.at(1, v.y), 0.12, BLUE, v.a, glow=0.0)
            s["top"].put(*pl.at(1, v.y), 0.12, INK, v.a * v.max, glow=1.0)
        self.below = Drawn(lambda s, v: s["bar"].put(strokes([pl.at(1, 0)], [pl.at(1, mix(0.0, 0.95, v.u))]) if v.u > 0.01 else NOTHING, BLUE, 7, v.a, glow=0.5), glows=("bar",), u=0.0)
        self.last = Drawn(last, dots=("dot", "top"), y=1.0, max=0.0)
        self.level = pl.seg(lambda v: ((0, 1), (1, 1)), ORANGE, 4.0)
        self.layers(axes, self.guide, self.level, self.curve, self.below, self.low, self.ring, self.last)
        self.field = axes
        self.go(on(axes), self.chip_states("off", "off", "off"), {self.curve.op: win(1.0, 0.2, 0.3), self.low.op: win(1.0, 0.2, 0.5), self.ring.op: win(1.0, 0.6, 1.0)}, t=0.8)
        rule = self.new(col(parts(("f(x)=x", BLUE), (r",\quad 0\le x<1", INK), size=40), 2.35))
        self.go(on(rule), t=0.4)
        self.until_phrase("աջ ծայրում արժեքը")
        unknown = self.new(col(tex(r"f(1)=\ ?", 40), 1.70), tex("?", 60).move_to([x1 + 0.42, float(pl.Y(1.52)), 0]))
        self.go(on(self.guide, unknown), t=0.6)
        self.until_phrase("մեծագույն արժեք չընդունի")
        wish = self.new(col(lines(W["wish"], 28), 0.60))
        self.go(on(wish), t=0.6)
        self.until_phrase("Ո՞ր պայմանից")
        gave = self.new(col(lines(W["gave_up"], 28), -0.75))
        chips = self.conditions()
        self.go(on(gave), {c.box.k.beat: 1.0 for c in chips}, t=0.5)
        self.go({c.box.k.beat: 0.0 for c in chips}, t=0.4)
        self.until_phrase("Դադար տվեք")
        self.think("place", THINK["break_ask"])
        self.asked = [unknown, wish, gave]
        self.rule = rule

    def b_break_answer(self):
        self.beat("break_answer")
        cases = [self.new(check_at(COL + 0.18, 1.20, 40), left_at(words(W["case_0"], 27), COL + 0.55, 1.20))]
        cases += [self.new(cross_at(COL + 0.18, y, 0.13, 5), left_at(words(W[k], 27), COL + 0.55, y)) for k, y in (("case_1", 0.55), ("case_2", -0.10))]
        self.go({self.below.op: win(1.0, 0.0, 0.1), self.below.k.u: 1.0, cases[0].op: win(1.0, 0.6, 1.0)}, {m.op: win(0.0, 0.0, 0.4) for m in self.asked}, t=1.2)
        self.until_phrase("Մեկը կլրացներ բացը")
        self.go({self.below.op: 0.35, self.last.op: 1.0, self.last.k.max: 1.0}, on(cases[1]), t=0.6)
        self.until_phrase("երկուսն ինքը կլիներ")
        self.go({self.last.k.max: win(0.0, 0.0, 0.2), self.last.k.y: win(2.0, 0.15, 0.8)}, t=0.8)
        self.go({self.last.k.max: 1.0}, on(cases[2]), t=0.4)
        self.until_phrase("Վերցնենք զրո")
        zero = self.new(col(parts(("f(1)=0", BLUE), size=40), 1.70))
        self.go({self.last.k.max: win(0.0, 0.0, 0.2), self.last.k.y: win(0.0, 0.1, 0.9), self.ring.k.red: win(1.0, 0.7, 1.0)}, off(self.below, self.guide, *cases), on(zero), t=1.0)
        self.until_phrase("Արժեքները բարձրանում են")
        self.level.k.u.set_value(0.0)
        image = self.new(col(parts((r"f\big([0;1]\big)=", INK), (r"[0;1)", ORANGE), size=42), 0.55))
        self.go({self.level.op: win(1.0, 0.0, 0.1), self.level.k.u: 1.0}, on(image), t=0.9)
        self.until_phrase("մեկը դարձյալ արժեք չէ")
        self.pulse(self.ring.k.beat, 0.9)
        self.until_phrase("Հրաժարվեցինք անընդհատությունից")
        self.chip_beat(0, "bad", {**self.conditions()[1].to("ok"), **self.conditions()[2].to("ok")}, t=1.0)
        self.finish_beat()

    # ================================================================ the proof

    def b_upper(self):
        self.clear_all(keep=self.chip_mobs() if self.chips else ())
        self.beat("upper")
        self.pl = pl = Plot((-5.6, 1.15, -2.75, 1.95), (A, B), (0, 2.15))
        y0 = float(pl.Y(0))
        self.axis = self.new(stroke(arrow([-6.1, y0], [1.75, y0], 0.15), MUTED, 2.6, 0.9),
                             stroke(strokes([[float(pl.X(q)), y0 - 0.10] for q in (A, B)], [[float(pl.X(q)), y0 + 0.10] for q in (A, B)]), MUTED, 2.8),
                             tex("a", 38, MUTED).move_to([float(pl.X(A)), y0 - 0.36, 0]), tex("b", 38, MUTED).move_to([float(pl.X(B)), y0 - 0.38, 0]))
        self.curve = pl.graph(lambda x, v: hills(x), A, B, n=181)
        self.ends = pl.bead(lambda v: ([A, B], [hills(A), hills(B)]), BLUE, 0.085)
        self.sample = self.new(label(W["example"], 23, MUTED).move_to([float(pl.X(2.0)), -0.95, 0]))
        self.top_line = pl.seg(lambda v: ((A - 0.12, 2), (B + 0.12, 2)), ORANGE, 4.2)
        self.m_name = self.new(tex("M", 40, ORANGE).move_to([-6.25, float(pl.Y(2)), 0]))

        def level(s, v):
            y = float(pl.Y(2 - 1 / max(1.0, v.n)))
            s["dash"].put(dashes([float(pl.X(A)) - 0.1, y], [float(pl.X(B)) + 0.1, y], 0.12, 0.09), stroke=(ORANGE, 2.6, 0.85 * v.a))
        self.rising = Drawn(level, shapes=("dash",), n=1.0)
        self.rising_name = Shown(tex(r"M-\tfrac1n", 32, ORANGE), place=lambda: (-6.30, float(pl.Y(2 - 1 / max(1.0, self.rising.k.n.get_value())))))

        def seq(s, v):
            for i, x in enumerate(XN):
                here = float(np.clip(v.n - i, 0, 1)) * v.a
                kept = i in CHOSEN
                tone = MUTED if (not kept and v.pick > 0.5) else INK
                here *= 1.0 if kept else 1 - 0.65 * v.pick
                big = 1 + 0.9 * (bump(v.light - CHOSEN.index(i)) if kept else 0.0)
                p, q = pl.at(x, hills(x)), pl.at(x, 0)
                s[f"dot{i}"].put(discs(*p, 0.075 * big), fill=(tone, here), stroke=(BG, 1.5, here))
                s[f"foot{i}"].put(discs(*q, 0.062 * big), fill=(tone, here))
                s[f"line{i}"].put(dashes(q, p, 0.07, 0.09), stroke=(tone, 1.7, 0.45 * here))
        self.seq = Drawn(seq, shapes=[f"{k}{i}" for k in ("line", "foot", "dot") for i in range(8)], n=0.0, pick=0.0, light=-2.0)
        self.first_names = self.new(tex("x_1", 34).move_to([float(pl.X(XN[0])), y0 - 0.36, 0]), tex("x_2", 34).move_to([float(pl.X(XN[1])), y0 - 0.36, 0]))
        self.c_dot = pl.spot(lambda v: (1, 2), INK, 0.115)
        self.layers(self.axis, self.rising, self.top_line, self.curve, self.ends, self.seq, self.c_dot)
        self.curve.k.u.set_value(0.0)
        self.go(on(self.axis), self.chip_states("off", "off", "off"), {self.curve.op: win(1.0, 0.1, 0.2), self.curve.k.u: win(1.0, 0.1, 1.0), self.ends.op: win(1.0, 0.8, 1.0), self.sample.op: win(1.0, 0.6, 1.0)}, t=1.4)
        self.until_phrase("Առայժմ ենթադրենք")
        text = left_at(words(W["for_now"], 24), -5.95, 2.75)
        self.tag = self.new(around(text, 0.13, color=ORANGE, width=2.4), text)
        self.go(on(self.tag), t=0.6)
        self.until_phrase("ճշգրիտ վերին եզրը")
        self.top_line.k.u.set_value(0.0)
        sup = self.new(col(parts(("M", ORANGE), (r"=\sup_{[a;b]} f", INK), size=44), 2.45))
        ask = self.new(col(words(W["is_value"], 28), 1.52))
        self.go({self.top_line.op: win(1.0, 0.0, 0.1), self.top_line.k.u: 1.0}, on(self.m_name, sup), t=0.9)
        self.go(on(ask), t=0.4)
        self.until_phrase("Ոչ մի արժեք դրանից մեծ չէ")
        less = self.new(col(parts((r"f(x)\le", INK), ("M", ORANGE), size=44), 0.80))
        self.go(on(less), t=0.5)
        self.until_phrase("յուրաքանչյուր էն-ի համար")
        every = self.new(col(lines(W["for_n"], 26), -0.20))
        self.near = self.new(col(parts((r"f(x_n)>", INK), (r"M-\frac1n", ORANGE), size=46), -1.45))
        self.go(on(every), t=0.5)
        self.go(on(self.near, self.rising, self.rising_name), t=0.6)
        self.until_phrase("Ընտրենք այդպիսի կետեր")
        self.go({self.seq.op: win(1.0, 0.0, 0.05), self.seq.k.n: 4.0, self.rising.k.n: 4.0, self.first_names.op: win(1.0, 0.2, 0.6)}, t=1.7, rate=linear)
        self.old = [sup, ask, less, every]
        self.finish_beat()

    def step(self, i, y, more=()):
        """The premise of step i with its number, and the lines under it."""
        out = [col(words(W[f"pre_{i}"], 25), y)]
        for k, (s, size) in enumerate(more):
            out.append(col(tex(s, size), y - 0.52 - 0.55 * k, 0.40))
        return [self.new(m) for m in out]

    def b_gather(self):
        self.beat("gather")
        under = self.new(parts((r"f(x_n)>", INK), (r"M-\tfrac1n", ORANGE), size=40).move_to([-1.6, -3.48, 0]))
        self.go(off(*self.old, self.near), {under.op: win(1.0, 0.5, 1.0)}, t=0.7)
        self.under = under
        self.until_phrase("կետերը ցատկոտում են")
        self.go({self.seq.k.n: 8.0, self.rising.k.n: 8.0, self.rising_name.op: win(0.0, 0.0, 0.2)}, t=1.8, rate=linear)
        self.until_phrase("սահմանափակ հատվածում են")
        s1 = self.step(1, 2.60, ((r"a\le x_n\le b", 36), (r"x_{n_k}\to c", 40)))
        self.chip_beat(2, "ok", on(s1[0]), t=0.8)
        self.go(on(s1[1]), t=0.4)
        self.until_phrase("ընտրում ենք ենթահաջորդականություն")
        self.go({self.seq.k.pick: 1.0, self.rising.op: 0.0, self.first_names.op: 0.0}, t=0.7)
        self.until_phrase("ձգտում է մի ցե կետի")
        x = float(self.pl.X(1))
        y0 = float(self.pl.Y(0))
        self.c_name = self.new(stroke(strokes([[x, y0 - 0.12]], [[x, y0 + 0.12]]), INK, 3.4), tex("c", 40).move_to([x, y0 - 0.37, 0]))
        lemma = self.new(left_at(fit(words(W["lemma"], 22, MUTED), 2.65), COL + 1.85, 1.53))
        self.go(on(self.c_name, s1[2], lemma), {self.seq.k.light: 4.5}, t=1.4, rate=linear)
        self.until_phrase("հատվածը ներառում է իր ծայրերը")
        s2 = self.step(2, 0.75, ((r"a\le x_{n_k}\le b\ \Rightarrow\ a\le c\le b", 36),))
        self.chip_beat(1, "ok", on(s2[0]), t=0.8)
        self.until_phrase("ցե-ն հատվածում է")
        a, b = self.pl.at(A, 0), self.pl.at(B, 0)
        self.bar = Drawn(lambda s, v: s["bar"].put(strokes([a], [a + v.u * (b - a)]) if v.u > 0.01 else NOTHING, INK, 5, v.a, glow=0.6), glows=("bar",), u=0.0)
        self.go({self.bar.op: win(1.0, 0.0, 0.1), self.bar.k.u: 1.0}, on(s2[1]), t=0.9)
        self.go({self.bar.op: 0.0}, t=0.4)
        self.steps_ = [*s1, *s2]
        self.finish_beat()

    def b_land(self):
        self.beat("land")
        s3 = self.step(3, -0.55, ((r"f(x_{n_k})\to f(c)", 40),))
        self.until_phrase("ցե կետում անընդհատ է")
        self.chip_beat(0, "ok", on(s3[0]), t=0.8)
        self.until_phrase("ընտրված արժեքները ձգտում են")
        self.seq.k.light.set_value(-1.0)
        self.go(on(s3[1]), {self.seq.k.light: 4.5}, t=1.5, rate=linear)
        self.until_phrase("մեր ընտրությամբ")
        squeeze = self.new(col(parts((r"0\le", INK), ("M", ORANGE), (r"-f(x_{n_k})<\tfrac1{n_k}\to 0", INK), size=36), -1.72, 0.40))
        self.go(on(squeeze), t=0.6)
        self.until_phrase("ձգտում են նաև մեծ էմ-ի")
        also = self.new(col(parts((r"f(x_{n_k})\to", INK), ("M", ORANGE), size=40), -2.35, 0.40))
        self.go(on(also), {self.top_line.k.lit: 1.0}, t=0.5)
        self.go({self.top_line.k.lit: 0.0}, t=0.4)
        self.until_phrase("Սահմանը միակն է")
        same = col(parts(("f(c)=", INK), ("M", ORANGE), size=48), -3.20, 0.40)
        same = self.new(around(same, 0.16, width=2.8), same)
        self.go(on(same), t=0.7)
        self.until_phrase("տեղը դատարկ չէ")
        self.go(on(self.c_dot), {self.c_dot.k.big: win(1.0, 0.2, 1.0)}, self.ripple(self.pl.at(1, 2), size=0.9), t=0.8)
        self.go({self.c_dot.k.big: 0.0}, t=0.6)
        self.until_phrase("ընդունվում է ցե կետում")
        self.go(self.ripple(self.pl.at(1, 0), size=0.6), t=0.7)
        self.finish_beat(hold=2.0)

    # ================================================================ the broken step

    def b_step_ask(self):
        self.clear_all(keep=self.chip_mobs() if self.chips else ())
        self.beat("step_ask")
        self.pl = pl = Plot((-5.2, 0.45, -2.15, 2.15), (0, 1), (0, 1.12))
        self.field = pl.axes(((0, "0", -0.2), 1), (1,), over=0.55)
        self.curve = pl.graph(lambda x, v: x, 0, 0.985)
        self.low = pl.bead(lambda v: (0, 0), BLUE, 0.10)
        self.level = pl.seg(lambda v: ((0, 1), (1.1, 1)), ORANGE, 4.0)

        def ring(s, v):
            s["in"].put(discs(*pl.at(1, 1), 0.10), fill=(BG, v.a))
            s["red"].put(discs(*pl.at(1, 1), 0.115 * (1 + 0.45 * v.beat)), RED, 4.6, v.a, glow=0.8 + v.beat)
        self.ring = Drawn(ring, shapes=("in",), glows=("red",), beat=0.0)
        self.last = Drawn(lambda s, v: s["dot"].put(discs(*pl.at(1, 0), 0.11 * (1 + 0.5 * v.beat)), fill=(BLUE, v.a)), shapes=("dot",), beat=0.0)
        self.hole = Drawn(lambda s, v: (s["in"].put(discs(*pl.at(1, 0), 0.10), fill=(BG, v.a)), s["red"].put(discs(*pl.at(1, 0), 0.115 * (1 + 0.45 * v.beat)), RED, 4.6, v.a, glow=0.8 + v.beat)),
                          shapes=("in",), glows=("red",), beat=0.0)
        n = np.arange(1, 9)
        xs = n / (n + 1)

        def seq(s, v):
            for i, x in enumerate(xs):
                here, big = float(np.clip(v.n - i, 0, 1)) * v.a, 1 + 0.9 * bump(v.light - i)
                s[f"dot{i}"].put(discs(*pl.at(x, x), 0.075 * big), fill=(INK, here), stroke=(BG, 1.5, here))
                s[f"foot{i}"].put(discs(*pl.at(x, 0), 0.060 * big), fill=(INK, here))
                s[f"line{i}"].put(dashes(pl.at(x, 0), pl.at(x, x), 0.07, 0.09), stroke=(INK, 1.7, 0.4 * here))
        self.seq = Drawn(seq, shapes=[f"{k}{i}" for k in ("line", "foot", "dot") for i in range(8)], n=0.0, light=-2.0)
        self.layers(self.field, self.level, self.curve, self.low, self.seq, self.ring, self.last, self.hole)
        self.go(on(self.field, self.level, self.curve, self.low, self.ring, self.last), self.chip_states(None, None, None), t=0.7)
        rule = left_at(words(W["rule"], 25), -5.55, -3.28)
        self.rule = self.new(rule, left_at(tex(r"x_n=f(x_n)=\frac{n}{n+1}", 42), rule.get_right()[0] + 0.25, -3.28))
        self.go(on(self.rule), {self.seq.op: win(1.0, 0.0, 0.05), self.seq.k.n: 4.0}, t=1.0, rate=linear)
        self.until_phrase("վերջին կետում արժեքը զրո է")
        self.pulse(self.last.k.beat, 0.8)
        self.until_phrase("Գտեք ցե-ն")
        ys = self.ys = (1.20, 0.36, -0.48)
        find = self.new(col(tex(r"c=\ ?", 44), 2.80))
        self.go(on(find), t=0.4)
        self.until_phrase("որ քայլն այստեղ ճիշտ չէ")
        ask = self.new(col(words(W["which_step"], 27), 2.10))
        forms = (r"x_{n_k}\to c", r"c\in[0;1]", r"f(x_{n_k})\to f(c)")
        self.marks = [Mark(COL + 0.21, q) for q in ys]
        self.rows = [self.new(tex(f"{i + 1}.", 38, MUTED).move_to([COL + 0.72, q, 0]), left_at(tex(s, 42), COL + 1.05, q)) for i, (s, q) in enumerate(zip(forms, ys))]
        self.go(on(ask, *self.marks), {m.op: 0.55 for m in self.rows}, t=0.5)
        for phrase, m in (("Առաջինը", 0), ("Երկրորդը", 1), ("Երրորդը", 2)):
            self.until_time_of(phrase)
            self.go(on(self.rows[m]), t=0.4)
        self.until_phrase("Դադար տվեք")
        self.think("choose", THINK["step_ask"])
        self.asked = [find, ask]

    def until_time_of(self, phrase):
        """until_phrase for a phrase that comes out of a loop (the anchors are checked in PLAN.md)."""
        super().until_phrase(phrase)

    def b_step_answer(self):
        pl = self.pl
        self.beat("step_answer")
        self.go(self.marks[2].to("bad"), off(*self.asked), t=0.6)
        self.until_phrase("Ցե-ն մեկն է")
        y0 = float(pl.Y(0))
        c1 = self.new(col(tex("c=1", 44), 2.35))
        c_name = self.new(tex("=c", 34).move_to([float(pl.X(1)) + 0.40, y0 - 0.37, 0]))
        self.go(on(c1, c_name), self.marks[0].to("ok"), t=0.5)
        self.until_phrase("այն հատվածում է")
        self.go(self.marks[1].to("ok"), t=0.4)
        self.until_phrase("արժեքները ձգտում են մեկի")
        limit = self.new(col(parts((r"\frac{n}{n+1}\to", INK), ("1", ORANGE), (r"\ne", RED), ("0=f(1)", BLUE), size=42), -1.55))
        self.go({self.seq.k.n: win(8.0, 0.0, 0.6), self.seq.k.light: 8.5}, {limit.op: win(1.0, 0.5, 1.0)}, t=1.5, rate=linear)
        self.until_phrase("ցե կետում արժեքը զրո է")
        self.pulse(self.ring.k.beat, 0.7)
        self.pulse(self.last.k.beat, 0.7)
        self.until_phrase("Առանց անընդհատության")
        self.go(self.chip_states("off", "ok", "ok"), t=0.4)
        self.chip_beat(0, "bad", t=0.8)

        # the open interval: the end is gone, and with it the place c
        self.until_phrase("բաց միջակայքը")
        dom = self.new(col(parts((r"0<x<1:\quad", INK), (r"1\notin(0;1)", RED), size=40), 2.35))
        same = self.new(col(words(W["same_for"], 24, MUTED), -1.55))
        second = [self.new(tex("2.", 38, MUTED).move_to([COL + 0.72, self.ys[1], 0]), left_at(tex(s, 42), COL + 1.05, self.ys[1])) for s in (r"c\in(0;1)", r"c\in\mathbb{R}")]
        open0 = pl.bead(lambda v: (0, 0), BLUE, 0.105, hollow=True)
        self.go(off(self.last, limit, c1, self.low), {self.hole.op: win(1.0, 0.4, 1.0), open0.op: win(1.0, 0.3, 0.8), dom.op: win(1.0, 0.4, 1.0)}, self.chip_states("ok", "bad", "ok"),
                self.marks[1].to("bad"), self.marks[2].to("off"), {self.rows[1].op: win(0.0, 0.0, 0.4), second[0].op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.until_phrase("այնտեղ ցե-ն հենց")
        self.go({self.hole.k.beat: 1.0}, on(same), t=0.45)
        self.go({self.hole.k.beat: 0.0}, t=0.45)

        # the arctangent: no c at all
        self.until_phrase("Իսկ արկտանգենսի դեպքում")
        p2 = Plot((-6.2, 1.55, -2.15, 2.15), (-2.6, 9.0), (-1.45, 1.9))
        half = np.pi / 2
        field = p2.axes(tuple((k, str(k)) for k in (1, 2, 3, 4)), (), over=0.10, names=(None, None))
        curve = p2.graph(lambda x, v: np.arctan(x), -2.6, 9.0)
        top = p2.seg(lambda v: ((-2.6, half), (9.0, half)), ORANGE, 4.0)
        name = self.new(tex(r"\tfrac{\pi}{2}", 38, ORANGE).move_to([float(p2.X(0)) - 0.35, float(p2.Y(half)) + 0.33, 0]))
        ns = np.arange(1, 9)

        def run(s, v):
            for i, k in enumerate(ns):
                here, big = float(np.clip(v.n - i, 0, 1)) * v.a, 1 + 0.9 * bump(v.light - i)
                s[f"dot{i}"].put(discs(*p2.at(k, np.arctan(k)), 0.080 * big), fill=(INK, here), stroke=(BG, 1.5, here))
                s[f"foot{i}"].put(discs(*p2.at(k, 0), 0.062 * big), fill=(INK, here))
        seq = Drawn(run, shapes=[f"{k}{i}" for k in ("foot", "dot") for i in range(8)], n=0.0, light=-2.0)
        head = self.new(col(parts(("f(x)=", INK), (r"\arctan x", BLUE), (r"<\tfrac{\pi}{2}", ORANGE), size=40), 2.35))
        old = [m for m in self.shown() if m not in (*self.chip_mobs(), *self.marks, *self.rows)]
        self.allow_overlap(*second)
        curve.k.u.set_value(0.0)
        self.go({m.op: win(0.0, 0.0, 0.3) for m in old}, {field.op: win(1.0, 0.3, 0.6), top.op: win(1.0, 0.4, 0.7), name.op: win(1.0, 0.5, 0.8), curve.op: win(1.0, 0.35, 0.4), curve.k.u: win(1.0, 0.35, 1.0),
                 head.op: win(1.0, 0.4, 0.8), second[1].op: win(1.0, 0.4, 0.8)}, self.marks[0].to("off"), self.marks[1].to("off"), self.chip_states("ok", "ok", "off"), t=1.6)
        self.until_phrase("խախտվում է առաջինը")
        self.go(self.chip_states("ok", "ok", "bad"), self.marks[0].to("bad"), self.marks[1].to("off"), self.marks[2].to("off"), t=0.6)
        self.until_phrase("կետերը գնում են անվերջություն")
        away = self.new(stroke(arrow([0.45, float(p2.Y(0)) - 0.42], [1.45, float(p2.Y(0)) - 0.42], 0.2), INK, 4))
        tail = [self.new(col(tex(r"x_n=n\to+\infty", 40), -1.45)), self.new(col(parts((r"\arctan n\to", INK), (r"\tfrac{\pi}{2}", ORANGE), size=40), -2.20))]
        self.add(seq)
        self.go({seq.op: win(1.0, 0.0, 0.05), seq.k.n: win(8.0, 0.0, 0.8, linear), seq.k.light: win(8.5, 0.1, 1.0, linear), tail[0].op: win(1.0, 0.2, 0.5), tail[1].op: win(1.0, 0.5, 0.8),
                 away.op: win(1.0, 0.7, 1.0)}, t=2.0)
        self.finish_beat()

    # ================================================================ bounded

    def b_bounded(self):
        self.clear_all(keep=self.chip_mobs() if self.chips else ())
        self.beat("bounded")
        pl = Plot((-5.6, 1.15, -2.75, 2.10), (0, 1), (0, 5.6))
        y0 = float(pl.Y(0))
        cx = 0.60
        axis = self.new(stroke(arrow([-6.1, y0], [1.75, y0], 0.15), MUTED, 2.6, 0.9),
                        stroke(strokes([[float(pl.X(q)), y0 - 0.10] for q in (0, 1)], [[float(pl.X(q)), y0 + 0.10] for q in (0, 1)]), MUTED, 2.8),
                        tex("a", 38, MUTED).move_to([float(pl.X(0)), y0 - 0.36, 0]), tex("b", 38, MUTED).move_to([float(pl.X(1)), y0 - 0.38, 0]))
        first, text = (left_at(words(W[k], 24), -5.95, 2.75) for k in ("for_now", "not_bounded"))
        before, tag = (self.new(around(m, 0.13, color=ORANGE, width=2.4), m) for m in (first, text))
        self.go(on(axis, before), self.chip_states("off", "off", "off"), t=0.7)
        self.until_phrase("Եթե արժեքները վերևից")
        self.go({before.op: win(0.0, 0.0, 0.45), tag.op: win(1.0, 0.5, 1.0)}, t=0.8)
        xs = [cx - 0.50 * 0.60**i for i in range(7)]
        hs = [i + 1.45 for i in range(7)]

        def rungs(s, v):
            for i in range(4):
                h = float(np.clip(v.rungs - i, 0, 1)) * v.a
                y = float(pl.Y(i + 1))
                s[f"rung{i}"].put(dashes([float(pl.X(0)) - 0.1, y], [float(pl.X(1)) + 0.1, y], 0.12, 0.10), stroke=(ORANGE, 2.8, 0.9 * h))
            for i in range(7):
                h = float(np.clip(v.n - i, 0, 1)) * v.a
                p = pl.at(xs[i], hs[i])
                h *= float(np.clip((2.5 - p[1]) / 0.3, 0, 1))                    # the high ones have left the picture
                s[f"dot{i}"].put(discs(*p, 0.085), fill=(INK, h), stroke=(BG, 1.5, h))
                s[f"foot{i}"].put(discs(*pl.at(xs[i], 0), 0.060), fill=(INK, h))
                s[f"line{i}"].put(dashes(pl.at(xs[i], 0), p, 0.07, 0.09), stroke=(INK, 1.7, 0.4 * h))
        ladder = Drawn(rungs, shapes=[f"rung{i}" for i in range(4)] + [f"{k}{i}" for k in ("line", "foot", "dot") for i in range(7)], n=0.0, rungs=0.0)
        names = [self.new(tex(str(i + 1), 34, ORANGE).move_to([float(pl.X(0)) - 0.42, float(pl.Y(i + 1)), 0])) for i in range(4)]
        big = self.new(col(tex("f(x_n)>n", 44), 2.45))
        self.until_phrase("կընտրեինք կետեր")
        self.go({ladder.op: win(1.0, 0.0, 0.05), ladder.k.rungs: 4.0, **{m.op: win(1.0, 0.25 * i, 0.25 * i + 0.2) for i, m in enumerate(names)}}, on(big), t=1.2, rate=linear)
        self.until_phrase("մեծ են մեկից, երկուսից")
        self.go({ladder.k.n: 4.0}, t=2.2, rate=linear)
        self.until_phrase("Նույն քայլերով")
        chips = self.conditions()
        self.go(self.chip_states("ok", "ok", "ok"), {c.box.k.beat: 1.0 for c in chips}, t=0.5)
        self.go({c.box.k.beat: 0.0 for c in chips}, t=0.5)
        self.until_phrase("ձգտեին ցե կետի արժեքին")
        x = float(pl.X(cx))
        value = pl.bead(lambda v: (cx, 1.9), BLUE, 0.11)
        c_name = self.new(stroke(strokes([[x, y0 - 0.12]], [[x, y0 + 0.12]]), INK, 3.4), tex("c", 40).move_to([x, y0 - 0.37, 0]),
                          stroke(dashes([x, y0], pl.at(cx, 1.78), 0.08, 0.08), MUTED, 2.2), tex("f(c)", 36, BLUE).move_to([x + 0.62, float(pl.Y(1.9)) - 0.16, 0]))
        must = self.new(col(parts((r"f(x_{n_k})\to", INK), ("f(c)", BLUE), size=42), 1.45))
        self.go(on(c_name, value, must), t=0.7)
        self.until_phrase("դրանք անսահմանափակ աճում են")
        grow = self.new(col(tex(r"f(x_{n_k})>n_k\to+\infty", 42), 0.35))
        self.go({ladder.k.n: 7.0}, on(grow), t=1.2, rate=linear)
        self.until_phrase("Հակասություն")
        clash = self.new(stroke(corners([[COL + 0.1, 0.90], [COL + 1.0, 0.90], [COL + 1.15, 1.05], [COL + 1.35, 0.75], [COL + 1.5, 0.90], [COL + 3.9, 0.90]]), RED, 4.5), col(words(W["contradiction"], 29, RED), -0.45))
        done_text = left_at(words(W["proved"], 24), -5.45, 2.75)
        done = self.new(around(done_text, 0.13, width=2.4), done_text, check_at(-5.86, 2.76, 42))
        self.go(on(clash), {tag.op: win(0.0, 0.2, 0.55), done.op: win(1.0, 0.55, 1.0)}, t=0.9)
        self.until_phrase("փոքրագույն արժեքի համար")
        lower = [self.new(col(words(W["for_min"], 26), -1.30)), self.new(col(words(W["below"], 24, MUTED), -1.86)),
                 self.new(col(tex(r"(-f)(d)=\max(-f)", 38), -2.55), col(tex(r"\Rightarrow\ f(d)=\min f", 38), -3.15, 0.40))]
        self.go(on(lower[0]), t=0.5)
        self.go(on(lower[1]), t=0.5)
        self.go(on(lower[2]), t=0.6)
        self.finish_beat()

    # ================================================================ the box again

    def b_box_ask(self):
        self.clear_all(keep=self.chip_mobs() if self.chips else ())
        self.beat("box_ask")
        self.carton = c = Carton((-2.6, 1.25), 0.29, s=3.4, lines=1.0, cut=1.0, tilt=1.0, fold=1.0)
        self.s_name = Shown(tex("s", 34), place=lambda: c.edge("height") + [0.06, 0])
        formula = self.new(col(parts(("V(s)", BLUE), ("=s(12-2s)^2", INK), size=40), 2.70))
        self.go(on(c, self.s_name, formula), self.chip_states("off", "off", "off"), t=0.7)
        self.pl = pl = Plot((-5.2, 0.35, -2.55, -0.55), (0, 6), (0, 134))
        y0 = float(pl.Y(0))
        axis = self.new(stroke(arrow([-5.75, y0], [1.15, y0], 0.15), MUTED, 2.6, 0.9), tex("0", 34, MUTED).move_to([float(pl.X(0)), y0 - 0.38, 0]), tex("6", 34, MUTED).move_to([float(pl.X(6)), y0 - 0.38, 0]),
                        tex("s", 36, MUTED).move_to([1.42, y0, 0]))

        def ends(s, v):
            for k, q in (("a", 0), ("b", 6)):
                s[k].put(discs(*pl.at(q, 0), 0.105), fill=(BG, v.a), stroke=(BLUE, 3.6, v.a))
                s[k + "in"].put(discs(*pl.at(q, 0), 0.105), fill=(BLUE, v.a * v.shut))
        self.ends = Drawn(ends, shapes=("a", "b", "ain", "bin"), shut=0.0)
        self.curve = pl.graph(lambda x, v: volume(x), 0, 6)
        self.level = pl.seg(lambda v: ((0, 128), (6, 128)), ORANGE, 3.6, dashed=True)
        self.top = pl.spot(lambda v: (2, 128), INK, 0.11)
        self.axis = axis
        self.until_phrase("զրոյի և վեցի միջև է")
        self.layers(self.level, self.curve, axis, self.ends, self.top)
        dom = self.new(tex("0<s<6", 36).move_to([-2.4, y0 - 0.42, 0]))
        self.go(on(axis, self.ends, dom), t=0.6)
        self.until_phrase("Ավելացնենք ծայրերը")
        shut = self.new(tex(r"0\le s\le 6", 36).move_to([-2.4, y0 - 0.42, 0]))
        ys = (0.85, 0.20)
        xs = (COL + 1.05, COL + 2.35, COL + 3.65)
        table = self.new(tex("s", 36, MUTED).move_to([COL + 0.2, ys[0], 0]), tex("V", 36, BLUE).move_to([COL + 0.2, ys[1], 0]))
        side = [self.new(tex(a, 40).move_to([x, ys[0], 0]), tex("0", 40).move_to([x, ys[1], 0])) for a, x in (("0", xs[0]), ("6", xs[2]))]
        self.go({self.ends.k.shut: 1.0, dom.op: win(0.0, 0.0, 0.4), shut.op: win(1.0, 0.5, 1.0)}, t=0.7)
        self.until_phrase("այնտեղ ծավալը զրո է")
        self.go(on(table, *side), t=0.6)
        self.until_phrase("ծավալն անընդհատ է")
        self.go(self.chip_states("ok", "ok", "ok"), t=0.6)
        self.until_phrase("ամենամեծը գոյություն ունի")
        text = words(W["exists"], 27)
        exists = self.new(col(text, 2.10, 0.45), check_at(COL + 0.15, 2.12, 44))
        self.go(on(exists), t=0.6)
        self.until_phrase("կա՛մ ծայրերում է")
        head = self.new(col(words(W["candidates"], 24, MUTED), 1.48))
        self.blank = self.new(frame(xs[1] - 0.42, xs[1] + 0.42, ys[0] - 0.27, ys[0] + 0.27, INK, 2.6), frame(xs[1] - 0.42, xs[1] + 0.42, ys[1] - 0.27, ys[1] + 0.27, INK, 2.6))
        self.go(on(head, self.blank), t=0.6)
        self.until_phrase("որտեղ ածանցյալը զրո է")
        slope = self.new(col(tex("V'(s)=12(6-s)(2-s)", 40), -0.60))
        note = self.new(col(words(W["everywhere"], 23, MUTED), -1.20))
        self.go(on(slope), {note.op: win(1.0, 0.5, 1.0)}, t=0.8)
        self.until_phrase("Գտեք ներքին թեկնածուին")
        self.go({self.blank.op: 0.35}, t=0.35)
        self.go({self.blank.op: 1.0}, t=0.35)
        self.until_phrase("Դադար տվեք")
        self.think("compute", THINK["box_ask"])
        self.asked = [note]
        self.xs, self.ys, self.dom, self.head = xs, ys, shut, head

    def b_box_answer(self):
        c, pl, xs, ys = self.carton, self.pl, self.xs, self.ys
        self.beat("box_answer")
        two = self.new(tex("2", 40).move_to([xs[1], ys[0], 0]))
        self.go(on(two), off(*self.asked), {c.k.s: 2.0}, t=0.8, rate=smooth)
        self.until_phrase("երկու անգամ ութ անգամ ութ")
        edges = [Shown(tex("2", 34), place=lambda: c.edge("height") + [0.06, 0]), Shown(tex("8", 34), place=lambda: c.edge("front")), Shown(tex("8", 34), place=lambda: c.edge("side"))]
        product = self.new(col(parts(("V(2)", BLUE), (r"=2\cdot 8\cdot 8=128", INK), size=40), -1.40))
        self.go(off(self.s_name), {edges[0].op: win(1.0, 0.0, 0.3), edges[1].op: win(1.0, 0.3, 0.6), edges[2].op: win(1.0, 0.5, 0.8), product.op: win(1.0, 0.4, 1.0)}, t=1.3)
        self.until_phrase("հարյուր քսանութ։ Ծայրերում")
        value = self.new(fit(tex("128", 40), 0.74).move_to([xs[1], ys[1], 0]))
        self.go(on(value), t=0.5)
        self.until_phrase("Ծայրերում ծավալը զրո է")
        ruler = self.new(stroke(arrow([float(pl.X(0)), float(pl.Y(0))], [float(pl.X(0)), -0.18], 0.14), MUTED, 2.6, 0.9), tex("128", 32, MUTED).move_to([float(pl.X(0)) - 0.45, float(pl.Y(128)), 0]))
        plain = pl.bead(lambda v: (2, 128), BLUE, 0.10)
        self.go(on(ruler), {plain.op: win(1.0, 0.4, 1.0)}, t=0.7)
        self.until_phrase("ուրեմն ամենամեծը")
        ring = self.new(around(value, 0.13, width=2.8, color=ORANGE))
        inner = col(tex("0<2<6", 38), -2.15)
        real = self.new(inner, left_at(words(W["real"], 26), inner.get_right()[0] + 0.35, -2.15))
        self.layers(self.top)
        self.go(on(self.level, self.top, ring), {self.top.k.big: win(1.0, 0.3, 1.0)}, t=0.7)
        self.go({self.top.k.big: 0.0}, on(real), t=0.5)
        self.until_phrase("ոչ թե թեկնածու է")
        final = left_at(words(W["answer"], 26), COL + 0.10, -3.05)
        final = self.new(around(final, 0.16, width=2.6), final)
        self.curve.k.u.set_value(0.0)
        self.go({c.k.s: 0.02, edges[0].op: 0.0, edges[1].op: 0.0, edges[2].op: 0.0}, on(final), t=0.7, rate=smooth)
        self.go({self.curve.op: win(1.0, 0.0, 0.03), self.curve.k.u: 1.0, c.k.s: 5.98}, t=3.2, rate=ease_in_out_sine)
        self.go({c.k.s: 2.0}, t=0.8, rate=smooth)
        self.finish_beat()

    # ================================================================ the fence

    def b_task_ask(self):
        self.clear_all(keep=self.chip_mobs() if self.chips else ())
        self.beat("task_ask")
        at, unit = np.array([-2.45, 1.40]), 0.38

        def fence(s, v):
            w, h = unit * (10 - v.x), unit * v.x
            p = at + np.array([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2], [-w / 2, -h / 2]])
            s["ground"].put(corners(p), fill=(BLUE, 0.20 * v.a))
            s["rail"].put(corners(p), stroke=(INK, 3.4, v.a))
            q = np.vstack([mix(a, b, t) for a, b in zip(p[:-1], p[1:]) for t in np.linspace(0, 1, max(2, int(round(np.linalg.norm(b - a) / unit)) + 1))[:-1, None]])
            s["posts"].put(strokes(q - [0, 0.08], q + [0, 0.12]), stroke=(INK, 4.2, v.a))
        self.fence = f = Drawn(fence, shapes=("ground", "rail", "posts"), x=2.0)
        left = lambda: at + [unit * (10 - f.k.x.get_value()) / 2 + 0.38, 0]  # noqa: E731
        below = lambda: at - [0, unit * f.k.x.get_value() / 2 + 0.38]  # noqa: E731
        self.sides = [Shown(tex("x", 38), place=left), Shown(tex("10-x", 38), place=below)]
        head = self.new(col(words(W["last"], 30), 2.75))
        self.go(on(head), self.chip_states("off", "off", "off"), t=0.5)
        self.until_phrase("Քսան մետր ցանկապատով")
        long = self.new(left_at(label(W["fence"], 25), -5.95, 2.75))
        self.go(on(f, long), t=0.7)
        self.until_phrase("Կից կողմերի գումարը")
        formula = self.new(col(parts(("S(x)", BLUE), ("=x(10-x)", INK), size=40), 2.05), col(tex("S'(x)=10-2x", 38), 1.45))
        self.go(on(*self.sides), {formula.op: win(1.0, 0.3, 1.0)}, self.conditions()[0].to("ok"), self.conditions()[2].to("ok"), t=0.8)
        self.pl = pl = Plot((-5.2, 0.35, -2.55, -0.45), (0, 10), (0, 26.5))
        y0 = float(pl.Y(0))
        self.axis = self.new(stroke(arrow([-5.75, y0], [1.15, y0], 0.15), MUTED, 2.6, 0.9), tex("0", 34, MUTED).move_to([float(pl.X(0)), y0 - 0.38, 0]), tex("10", 34, MUTED).move_to([float(pl.X(10)), y0 - 0.38, 0]),
                             tex("x", 36, MUTED).move_to([1.42, y0, 0]))

        def ends(s, v):
            for k, q in (("a", 0), ("b", 10)):
                s[k].put(discs(*pl.at(q, 0), 0.105), fill=(BG, v.a), stroke=(BLUE, 3.6, v.a))
                s[k + "in"].put(discs(*pl.at(q, 0), 0.105), fill=(BLUE, v.a * v.shut))
        self.ends = Drawn(ends, shapes=("a", "b", "ain", "bin"), shut=0.0)
        self.curve = pl.graph(lambda x, v: area(x), 0, 10)
        self.level = pl.seg(lambda v: ((0, 25), (10, 25)), ORANGE, 3.6, dashed=True)
        self.top = pl.spot(lambda v: (5, 25), INK, 0.11)
        self.layers(self.level, self.curve, self.axis, self.ends, self.top)
        self.until_phrase("զրոյից տասը բաց միջակայքում է")
        self.dom = self.new(tex("0<x<10", 36).move_to([-2.4, y0 - 0.42, 0]))
        self.go(on(self.axis, self.ends, self.dom), self.conditions()[1].to("bad"), t=0.7)
        self.until_phrase("ամենամեծ մակերեսը գոյություն չունի")
        quote = self.new(col(lines(W["friend"], 26), 0.36))
        self.go(on(quote), t=0.6)
        self.until_phrase("Իրավացի՞ է նա")
        ask = self.new(col(words(W["right_q"], 27), -0.78))
        hint = self.new(col(words(W["hint"], 24, MUTED), -1.34))
        self.go(on(ask), {hint.op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.until_phrase("Դադար տվեք")
        self.think("solve", THINK["task_ask"])
        self.quote, self.asked, self.long = quote, [ask, hint], long

    def b_task_answer(self):
        pl, f = self.pl, self.fence
        y0 = float(pl.Y(0))
        self.beat("task_answer")
        no = self.new(cross_at(COL + 4.15, 0.02, 0.20))
        best = self.new(col(parts(("S=", INK), ("25", ORANGE), size=46), -0.65), label(W["m2"], 27).move_to([COL + 1.75, -0.62, 0]))
        self.go(on(no), off(*self.asked), {best.op: win(1.0, 0.4, 1.0)}, t=0.7)
        self.until_phrase("թեորեմը ոչինչ չի ասում")
        silent = self.new(col(lines(W["silent"], 24), -1.40))
        self.go({self.quote.op: 0.35, no.op: 0.6}, on(silent), t=0.6)
        self.until_phrase("Ավելացնենք ծայրերը")
        shut = self.new(tex(r"0\le x\le 10", 36).move_to([-2.4, y0 - 0.42, 0]))
        ruler = self.new(stroke(arrow([float(pl.X(0)), y0], [float(pl.X(0)), -0.10], 0.14), MUTED, 2.6, 0.9), tex("25", 32, MUTED).move_to([float(pl.X(0)) - 0.38, float(pl.Y(25)), 0]))
        zeros = self.new(tex("S(0)=S(10)=0", 36).move_to([-2.4, y0 - 0.98, 0]))
        self.go({self.ends.k.shut: 1.0, self.dom.op: win(0.0, 0.0, 0.4), shut.op: win(1.0, 0.5, 1.0)}, self.conditions()[1].to("ok"), t=0.7)
        self.go(on(ruler, zeros), t=0.5)
        self.until_phrase("գոյություն ունի և դրական է")
        nine = pl.bead(lambda v: (1, 9), BLUE, 0.085)
        plus = self.new(col(tex("S(1)=9>0", 38), -2.30))
        self.go(on(nine, plus), t=0.6)
        self.until_phrase("միակ թեկնածուն հինգն է")
        root = self.new(col(tex(r"10-2x=0\ \Rightarrow\ x=5", 38), -2.90))
        self.curve.k.u.set_value(0.0)
        self.layers(self.top)
        self.go({self.curve.op: win(1.0, 0.0, 0.05), self.curve.k.u: win(1.0, 0.0, 0.7), self.level.op: win(1.0, 0.6, 0.9), self.top.op: win(1.0, 0.65, 0.9), f.k.x: win(5.0, 0.1, 1.0, smooth)}, on(root), t=1.6)
        five = self.new(tex("5", 34).move_to([float(pl.X(5)), y0 + 0.30, 0]), stroke(strokes([[float(pl.X(5)), y0 - 0.09]], [[float(pl.X(5)), y0 + 0.09]]), INK, 3.2))
        self.go(on(five), t=0.3)
        self.until_phrase("այն մնում է, երբ")
        inside = self.new(tex(r"5\in(0;10)", 36).move_to([-2.4, y0 - 0.42, 0]))
        self.go({self.ends.k.shut: win(0.0, 0.0, 0.6), self.top.k.big: win(1.0, 0.4, 1.0), shut.op: win(0.0, 0.0, 0.4), inside.op: win(1.0, 0.5, 1.0)}, off(zeros), self.conditions()[1].to("bad"), t=0.9)
        self.go({self.top.k.big: 0.0}, t=0.5)

        # the first example: there the largest value was at the added end
        self.until_phrase("Իսկ մեր առաջին օրինակում")
        p = Plot((-3.7, -1.5, 0.35, 2.35), (0, 1), (0, 1))
        small = p.axes(((0, "0", -0.15), 1), (), (None, None), over=0.35)
        ray = p.graph(lambda x, v: x, 0, 1)
        dot = p.spot(lambda v: (1, 1), INK, 0.11)

        def rings(s, v):
            for k, q in (("a", 0), ("b", 1)):
                s[k].put(discs(*p.at(q, q), 0.10), fill=(BG, v.a * v.open), stroke=(BLUE, 3.4, v.a * v.open * (k == "a")))
            s["red"].put(discs(*p.at(1, 1), 0.11), RED, 4.4, v.a * v.open, glow=0.9)
        gone = Drawn(rings, shapes=("a", "b"), glows=("red",), open=0.0)
        name = self.new(left_at(label(W["first_example"], 24, MUTED), -5.95, 2.75))
        self.layers(small, ray, gone, dot)
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (f, *self.sides, self.long)}, {m.op: win(1.0, 0.45, 1.0) for m in (small, ray, dot, name, gone)}, t=1.0)
        self.until_phrase("հենց ավելացրած ծայրում էր")
        self.go({dot.k.big: 1.0}, t=0.4)
        self.go({dot.k.big: 0.0}, t=0.4)
        self.go({dot.op: win(0.0, 0.0, 0.5), gone.k.open: win(1.0, 0.3, 1.0)}, t=0.8)
        self.finish_beat(hold=1.0)

    # ================================================================ the card, the question

    def small_picture(self, kind, x, y, w=1.7, h=1.0):
        """Still pictures for the card: "segment" (reached), "fence" (open, reached), "line" (open, missing)."""
        p = Plot((x - w / 2, x + w / 2, y - h / 2, y + h / 2), (0, 1), (0, 1))
        base = p.at([0, 1], [0, 0])
        out = [stroke(strokes([base[0] - [0.12, 0]], [base[1] + [0.12, 0]]), MUTED, 2.4)]
        t = np.linspace(0, 1, 60)
        f = {"segment": lambda q: 0.25 + 0.62 * np.sin(2.35 * q + 0.35) * (0.9 + 0.1 * q), "fence": lambda q: 3.6 * q * (1 - q), "line": lambda q: 0.95 * q}[kind]
        out.append(stroke(corners(p.at(t, f(t))), BLUE, 4.2))

        def disc(q, color, fill, r=0.075, width=0.0):
            m = VMobject(stroke_color=color, stroke_width=width, fill_color=fill, fill_opacity=1)
            m.points = discs(*p.at(q, f(q)), r)
            return m
        ends = [disc(q, BLUE, BLUE) if kind == "segment" else disc(q, BLUE, BG, 0.075, 3.0) for q in (0.0, 1.0)]
        top = t[np.argmax(f(t))]
        level = stroke(dashes(p.at(-0.04, f(top)), p.at(1.04, f(top)), 0.08, 0.07), ORANGE, 2.8)
        if kind == "line":
            ends[1] = disc(1.0, RED, BG, 0.085, 4.2)
        out += [level, *ends]
        if kind != "line":
            q = 0.5 if kind == "fence" else top
            out += [disc(q, INK, INK, 0.085)]
            for r, o in ((0.21, 0.10), (0.16, 0.14), (0.12, 0.2)):
                m = disc(q, INK, INK, r)
                m.set_fill(opacity=o)
                out.append(m)
        return out

    def b_takeaway(self):
        self.clear_all()
        self.beat("takeaway")
        left, ys = -3.55, (2.20, 0.42, -1.22, -2.80)
        head = self.new(left_at(words(W["sum_up"], 32), -6.50, 3.45))
        self.go(on(head), t=0.5)
        self.until_phrase("Հատվածում անընդհատ ֆունկցիան")
        one = self.new(left_at(fit(lines(W["take_1"], 27), 10.2), left, ys[0] + 0.42),
                       left_at(parts(("m=f(d)", INK), (r"\le f(x)\le", BLUE), ("f(c)=", INK), ("M", ORANGE), (r",\quad x\in[a;b]", INK), size=42), left, ys[0] - 0.50), *self.small_picture("segment", -5.35, ys[0]))
        self.go(on(one), t=0.7)
        self.until_phrase("պայմաններից մեկը խախտված է")
        two = self.new(left_at(fit(lines(W["take_2"], 27), 10.2), left, ys[1]),
                       *self.small_picture("fence", -5.95, ys[1], 1.15, 0.85), *self.small_picture("line", -4.50, ys[1], 1.0, 0.85))
        self.go(on(two), t=0.7)
        self.until_phrase("Նախ ապացուցում ենք")
        three = self.new(left_at(words(W["take_3a"], 30), left, ys[2] + 0.52), frame(-6.75, 6.80, ys[2] - 0.92, ys[2] + 0.90, INK, 2.8), tex("?", 80).move_to([-5.35, ys[2], 0]))
        self.go(on(three), t=0.7)
        self.until_phrase("հետո համեմատում")
        then = self.new(left_at(fit(lines(W["take_3b"], 26), 10.1), left, ys[2] - 0.28))
        self.go(on(then), t=0.6)
        self.until_phrase("Այլապես")
        four = self.new(left_at(words(W["take_4"], 28), left, ys[3]), tex("N=1", 46).move_to([-5.35, ys[3], 0]))
        source = self.new(left_at(words(W["source"], 21, MUTED), left, -3.62))
        self.go(on(four), t=0.6)
        self.go(on(source), t=0.5)
        self.finish_beat()

    def b_closing(self):
        self.clear_all()
        self.beat("closing")
        x0 = -6.75
        rows = lines(W["small_1"], 24)
        left_at(rows, x0 + 0.30, 2.05)
        rows2 = lines(W["small_2"], 24)
        left_at(rows2, x0 + 0.30, 0.35)
        right = x0 + 0.30 + max(rows.width, rows2.width) + 0.25
        card = self.new(frame(x0, right, -0.22, 3.45, INK, 2.4), left_at(words(W["sum_up"], 24, MUTED), x0 + 0.30, 3.10), rows, rows2)
        head = self.new(left_at(words(W["home"], 32), -1.45, 3.10))
        self.go(on(card, head), t=0.8)

        # three curves of the same length
        total = 5.2
        sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], float) * total / 4
        t = np.linspace(0, 2 * np.pi, 121)
        oval = np.stack([3.4 * np.cos(t), np.sin(t)], 1)
        oval *= total / np.linalg.norm(np.diff(oval, axis=0), axis=1).sum()
        dent = np.array([[0, 0], [3, 0], [3, 3], [1.5, 2], [0, 3], [0, 0]], float)
        k = total / np.linalg.norm(np.diff(dent, axis=0), axis=1).sum()
        cy = -2.25
        still = []
        for p, x in ((sq, -5.95), (oval, -3.55)):
            p = p - (p.max(0) + p.min(0)) / 2 + [x, cy]
            still.append(self.new(VMobject(stroke_color=INK, stroke_width=4, fill_color=BLUE, fill_opacity=0.20).set_points(corners(p))))

        def bent(s, v):
            p = dent.copy()
            p[3, 1] = 3 - np.cos(np.pi * v.turn)
            p = (p - [1.5, 1.75]) * k + [-0.95, cy]
            s["area"].put(corners(p), fill=(BLUE, 0.20 * v.a), stroke=(INK, 4, v.a))
            chord = dashes(p[2], p[4], 0.08, 0.07)
            s["chord"].put(chord, stroke=(MUTED, 2.6, v.a * v.fold))
        shape = Drawn(bent, shapes=("area", "chord"), turn=0.0, fold=0.0)
        self.until_phrase("պարզ փակ կորերից")
        ask = self.new(left_at(fit(lines(W["home_q"], 27), 8.2), -1.45, 2.05))
        plain = self.new(left_at(words(W["plain"], 22, MUTED), -1.45, 1.40))
        lengths = self.new(*[label(W["one_m"], 24, MUTED).move_to([x, -3.45, 0]) for x in (-5.95, -3.55, -0.95)])
        self.go(on(*still, shape, ask, lengths), {plain.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("Մի դատողություն պնդում է")
        quote = self.new(left_at(fit(lines(W["claim_q"], 25), 8.2), -1.45, 0.40))
        self.go(on(quote), t=0.6)
        self.until_phrase("կարելի է փոխել այնպես")
        self.go({shape.k.fold: 1.0}, {still[0].op: 0.45, still[1].op: 0.45}, t=0.5)
        self.go({shape.k.turn: 1.0}, t=2.0, rate=ease_in_out_sine)
        self.until_phrase("Ի՞նչ է դեռ պակասում")
        missing = self.new(left_at(lines(W["missing"], 32), 1.35, -1.75))
        foot = self.new(left_at(fit(words(W["comments"], 22, MUTED), 5.3), 1.35, -3.05))
        self.go(on(missing, foot), {shape.k.fold: 0.0, still[0].op: 1.0, still[1].op: 1.0}, t=0.7)
        self.finish_beat(hold=2.0)
