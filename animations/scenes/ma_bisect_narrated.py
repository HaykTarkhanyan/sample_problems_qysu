"""A root we can catch without a formula: the Bolzano-Cauchy theorems, for students who work along (script:
math_analysis/active_videos/bisect/PLAN.md, version 2; narration/ma_bisect.hy.json, 22 beats, seven stops).

A hiker up and down one path (stop); x^3 + x - 1 with a covered graph; two halvings by the student (stop); the same halvings through a magnifier; how many
for a thousandth (stop); the proof with nested segments, f(c) from the left ends (stop); theorem 2.1; a graph without a zero (stop) and what halving
catches there; rational numbers only; theorem 2.2; the hiker again: one function out of two (stop); cos x = x (stop); takeaway; an open question.

Steps (from animations/; PY = the main checkout's .venv python; heavy runs on the render bench, animations/cloud/bench/README.md):
    PY tools/non_essential/check_anchors.py scenes/ma_bisect_narrated.py narration/ma_bisect.hy.json
    PY tools/non_essential/draft_narration.py narration/ma_bisect.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/ma_bisect_narrated.py MaBisectNarrated
    NARRATION_DRAFT=1 MA_FROM=zoom MA_TO=zoom PY tools/render_check.py scenes/ma_bisect_narrated.py MaBisectNarrated
MA_FROM / MA_TO show only those beats (without sound); the beats before them run with skipped animations, so every beat finds the picture
it needs. About 9 min of video. The drawing layer is ma_bisect_stage.py.
"""
import math
import os
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_bisect_stage import (  # noqa: E402
    BLUE, INK, MUTED, ORANGE, RED, RIGHT, BisectBase, Magnifier, Plot, Slope, ValueTracker, VGroup, around, arrow, badge, brace, bracket, check_at,
    clock_face, corners, cross_at, dashed_round, day_graph, discs, ease_in_out_sine, fit, frame, gap_arrow, globe, label, left_at, level_at, linear, lines,
    live, off, on, parts, path_mob, plate, polyline, sheet, strokes, tex, win, words,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": "Ինչպե՞ս բռնել արմատն առանց բանաձևի",
    # the stops
    "choose": "Դադար տվեք և ընտրեք", "compute": "Դադար տվեք և հաշվեք", "draw": "Դադար տվեք և գծեք", "think": "Դադար տվեք և մտածեք",
    "decide": "Դադար տվեք և որոշեք",
    # the hiker
    "day_1": "1-ին օր", "day_2": "2-րդ օր",
    "hook_q": ("Գոյություն ունի՞ պահ, երբ", "երկու օրն էլ նույն տեղում է"),
    "always": ("միշտ",), "same_speed": ("միայն նույն", "արագության դեպքում"), "rests": ("նայած որտեղ", "է հանգստացել"),
    "same_speed_1": ("միայն նույն արագության դեպքում",), "rests_1": ("նայած որտեղ է հանգստացել",),
    "tag": "Ձեր պատասխանը՝ ?",
    "distance": "հեռավորությունը գյուղից", "both_cont": "երկուսն էլ անընդհատ են", "one_function": "մեկ ֆունկցիա՝", "sign": "նշանը՝", "cont": "անընդհատ է",
    "here": "այս օրինակում՝",
    # the free graph
    "why": "Ինչո՞ւ", "how": "Ինչպե՞ս գտնել",
    # the example
    "f_props": "$f$-ն անընդհատ է և աճում է", "root_is": "արմատ՝ կետ, որտեղ $f$-ը զրո է", "suppose": ("Ենթադրություն՝", "արմատը $0$-ի և $1$-ի միջև է"),
    "no_root": ("$f$-ն աճում է,", "այստեղ արմատ չկա"), "halving_2": "2-րդ կիսում՝", "halving_3": "3-րդ կիսում՝", "left_right": "ձախ, թե՞ աջ",
    "left": "ձախ", "right": "աջ", "error": "սխալանք", "length": "երկարությունը $n$ կիսումից հետո՝", "approx": "արմատի մոտավոր արժեք",
    "how_many": "Առնվազն քանի՞ կիսում",
    # the proof
    "exists": ("Ենթադրություն՝", "արմատը գոյություն ունի"), "f_cont_ab": "$f$-ն անընդհատ է $[a,b]$-ում", "minus_f": "եթե $f(a)>0>f(b)$, վերցնում ենք $-f$",
    "lemma": "Ներդրված հատվածների լեմմա", "f_cont": "$f$-ն անընդհատ է", "from_left": "Միայն ձախ ծայրերից՝", "nothing": "ոչինչ", "example": "օրինակ՝",
    # the first theorem
    "thm_1": "Թեորեմ 2.1", "thm_1_name": "Բոլցանո-Կոշիի առաջին թեորեմ", "one_c": "գոյություն ունի առնվազն մեկ $c$",
    # breaking it
    "break": "Խախտեք թեորեմը", "defined": ("$f$-ը որոշված է $[-1,1]$-ի", "յուրաքանչյուր կետում"), "no_zero": "ոչ մի կետում զրո չէ", "where": "Որտե՞ղ է խախտվում պայմանը",
    "if_cont": "եթե $f$-ն անընդհատ է $c$-ում", "but": "բայց $f(x)\\neq0$", "not_cont": "$f$-ը $c$-ում անընդհատ չէ", "not_defined": "$0$-ում որոշված չէ",
    # rational numbers only
    "only_q": "միայն ռացիոնալ $x$", "cont_q": ("անընդհատ է յուրաքանչյուր", "ռացիոնալ կետում"), "not_q": "ռացիոնալ չէ",
    "complete": ("Լրիվություն՝", "թվային ուղիղը բացեր չունի"),
    # the second theorem
    "phi_cont": "$\\varphi$-ն անընդհատ է $[a,b]$-ում", "same": "եթե $f(a)>C>f(b)$, նույնն է", "touch": "միայն շոշափում է",
    "thm_2": "Թեորեմ 2.2", "thm_2_name": "Բոլցանո-Կոշիի երկրորդ թեորեմ", "all_values": ("$f$-ն ընդունում է $f(a)$-ի և $f(b)$-ի", "միջև ընկած բոլոր արժեքները"),
    # the final task
    "last": "Վերջին խնդիրը", "radians": "$x$-ը ռադիաններով է", "cos_cont": ("$\\cos x$ և $x$ ֆունկցիաներն", "անընդհատ են $[0,1]$-ում"),
    "which_half": ("Ո՞ր կեսում հաստատ", "գոյություն ունի լուծում"), "ours": "մեր օրինակը", "this": "այս խնդիրը",
    # takeaway and closing
    "take_1": ("$f$-ն անընդհատ է $[a,b]$-ում, $f(a)\\cdot f(b)<0$՝", "գոյություն ունի առնվազն մեկ $c\\in(a,b)$, $f(c)=0$"),
    "take_2": ("Կիսում՝ եթե $f(m)=0$, ապա $c=m$,", "հակառակ դեպքում՝ տարբեր նշաններով կեսը,", "երկարությունը $n$ քայլից հետո՝ $(b-a)/2^n$"),
    "take_3": ("Պետք են՝ ֆունկցիայի անընդհատությունը", "և թվային ուղղի լրիվությունը"),
    "take_4": ("Երկու բան պետք է հանդիպեն՝", "նայեք տարբերության նշանին"),
    "home": ("Մի հարց տանը", "մտածելու համար"), "warm": ("Ջերմաստիճանը հասարակածի", "երկայնքով անընդհատ է"),
    "home_q": ("Այս պահին գոյություն ունի", "տրամագծորեն հակադիր կետերի զույգ՝", "նույն ջերմաստիճանով։"), "home_why": "Ինչո՞ւ",
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
}

BEATS = ["hook", "pen", "equation", "first_half", "halve_ask", "zoom", "count_ask", "count_answer", "nested", "limit_ask", "limit_answer", "theorem",
         "break_ask", "break_answer", "rational", "between", "hiker_ask", "hiker_answer", "task_ask", "task_answer", "takeaway", "closing"]
THINK = {"hook": 6, "halve_ask": 8, "count_ask": 8, "limit_ask": 6, "break_ask": 8, "hiker_ask": 8, "task_ask": 8}      # seconds, PLAN.md
HOLD = {"zoom": 1.0, "count_answer": 1.0, "hiker_answer": 2.0, "closing": 2.0}


# ---------------------------------------------------------------- functions (numbers: math_analysis/active_videos/bisect/check_numbers.py)

def f(x):
    return x**3 + x - 1


def g(x):
    return 0.9 * np.sin(2.2 * np.asarray(x, float)) + (np.asarray(x, float) - 2) / 2


def jump(x):
    return -1.0 if x < 0.3 else 1.0


def halve(fun, a, b, steps):
    """The segments of a halving, exactly: always the half with a minus at the left and a plus at the right end."""
    a, b = Fraction(a), Fraction(b)
    out = [(float(a), float(b))]
    for _ in range(steps):
        m = (a + b) / 2
        a, b = (m, b) if fun(float(m)) < 0 else (a, m)
        out.append((float(a), float(b)))
    return out


SEG = halve(f, 0, 1, 10)
G_SEG = halve(g, 0, 4, 6)
J_SEG = halve(jump, -1, 1, 5)
Q_SEG = halve(lambda x: x * x - 2, 1, 2, 4)
C = level_at(f, 0.0, 0.0, 1.0, 50)
MIDS = [0.5 * (a + b) for a, b in SEG[:-1]]                                    # the midpoints: 1/2, 3/4, 5/8, 11/16, ...
assert [(m, f(m) > 0) for m in MIDS[:4]] == [(0.5, False), (0.75, True), (0.625, False), (0.6875, True)]
assert SEG[10] == (698 / 1024, 699 / 1024)

# the free graph: where it turns, and its zeros on any level
TURN = [level_at(lambda x: 1.98 * math.cos(2.2 * x) + 0.5, 0.0, a, b, 50) for a, b in ((0.2, 1.4), (1.4, 2.6), (2.8, 3.95))]
PIECES = list(zip([0.0, *TURN], [*TURN, 4.0]))
HIGH, LOW = float(g(TURN[0])), float(g(TURN[1]))                              # the two heights that are only touched


def zeros(level):
    out = []
    for a, b in PIECES:
        p, q = float(g(a)) - level, float(g(b)) - level
        if abs(p) < 1e-6:
            out.append(a)
        elif abs(q) >= 1e-6 and (p > 0) != (q > 0):
            out.append(level_at(g, level, a, b))
    return sorted(out)


assert [len(zeros(v)) for v in (-0.95, LOW, -0.3, HIGH, 1.0)] == [1, 2, 3, 2, 1]


def any_f(x):
    """The function of the proof: a value at c that nobody can guess from the left ends."""
    x = np.asarray(x, float)
    return np.tanh(60 * (x - C)) * (0.70 + 0.16 * np.sin(11 * x))


DAY_1 = polyline([(8, 0), (11, 0.6), (12, 0.6), (18, 1)])
DAY_2 = polyline([(8, 1), (10, 0.9), (13, 0.3), (14, 0.3), (18, 0)])
MEET = 11.5
assert abs(DAY_1(MEET) - DAY_2(MEET)) < 1e-12

# ---------------------------------------------------------------- places on the screen
GLASS = (-6.05, 1.15, -2.35, 2.55)                                            # the window of the halving
RULER, RAYS = -3.20, -2.45
FREE_WIDE = (-6.0, 6.0, -2.45, 2.75, 0, 4, -1.35, 2.0)                        # the free graph alone, then beside a column
FREE = (-6.1, 1.2, -1.05, 3.05, 0, 4, -1.35, 2.0)
FREE_MID = (-6.1, 1.2, -2.75, 2.75, 0, 4, -1.35, 2.0)
PROOF_TOP = (-6.05, 1.15, 1.65, 3.55, 0, 1, -1.0, 1.0)                        # only its axis is seen: the bars hang under it
PROOF = (-6.05, 1.15, -2.40, 2.70, 0, 1, -1.0, 1.0)
BREAK = (-6.0, 1.1, -1.45, 2.95, -1, 1, -1.35, 1.35)
RATIO = (-6.0, 1.1, -0.75, 3.05, 1, 2, -1.45, 2.25)
DAYS = (-5.35, 1.25, -3.02, -0.62, 8, 18, 0, 1)
COSINE = (-5.7, 1.1, -2.45, 2.75, 0, 1, 0, 1.08)
SMALL = (2.80, 6.40, -3.10, -1.15)                                            # a second small plot under the column

COL = 2.30                                                                    # left edge of the right column
TASK = (2.05, -2.80)                                                          # the bracket beside every task: x and its low end


def col(mob, y, dx=0.0, width=4.50):
    """Into the right column, its left edge on the edge of the column, never wider than the column."""
    return left_at(fit(mob, width - dx), COL + dx, y)


def row(*mobs, buff=0.2):
    return VGroup(*mobs).arrange(RIGHT, buff=buff)


class MaBisectNarrated(BisectBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_bisect"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        self.partial = (first, last) != (BEATS[0], BEATS[-1])
        self.build()
        for k, name in enumerate(BEATS[:j + 1]):
            if self.partial and k in (0, i):
                self.next_section(name, skip_animations=k < i)
            getattr(self, f"b_{name}")()

    def build(self):
        """The plots that come back in several beats; they stay invisible in the scene until they are needed."""
        # the magnifier over x^3 + x - 1
        m = self.glass = Magnifier(GLASS, SEG, 2.4)
        self.graph = m.signed(lambda x, v: f(x), 7.0)
        self.graph.k.u.set_value(0.0)
        self.sheet = sheet(GLASS)
        self.hidden = self.new(tex("?", 96, MUTED).move_to([-2.45, 1.55, 0]))
        self.axis, self.ruler = m.line(), m.ruler(RULER, RAYS)
        self.rule_names = self.new(tex("0", 28, MUTED).move_to([GLASS[0], RULER - 0.34, 0]), tex("1", 28, MUTED).move_to([GLASS[1], RULER - 0.34, 0]))
        self.veils = [m.veil(n) for n in range(10)]
        names = {0.0: "0", 1.0: "1", 0.5: r"\tfrac12", 0.75: r"\tfrac34", 0.625: r"\tfrac58", 0.6875: r"\tfrac{11}{16}"}
        self.tags, self.nodes = {}, {}
        for x in (0.0, 1.0, *MIDS):
            tag, self.nodes[x] = m.node(x, f, names.get(x), 34 if x in (0.0, 1.0) else 44)
            if tag is not None:
                self.tags[x] = tag
        # the free graph, its axis and the old place of the axis
        p = self.free = Plot(FREE_WIDE)
        self.free_graph = p.signed(lambda x, v: g(x), 7.0)
        self.free_axis, self.old_axis = p.line(color=INK, width=2.8), p.line(0.0, MUTED, 2.0)
        self.free_rings = p.rings(zeros)
        self.free_ends = p.points([0, 4], g, 0.105)
        # the proof
        q = self.proof = Plot(PROOF_TOP)
        self.proof_axis = q.line()
        self.proof_graph = q.signed(lambda x, v: any_f(x), 7.0, n=900)
        self.ring_c = q.dot(lambda v: (C, 0.0), INK, 0.125, hollow=True)
        self.dot_c = q.dot(lambda v: (C, 0.0), INK, 0.115, glow=1.0)
        # the hiker
        self.clock = ValueTracker(8.0)
        s = self.slope = Slope(0.0, -0.30, 9.0)
        self.ground, self.way = s.ground(), s.path()
        self.walk_1, self.walk_2 = s.walker(DAY_1, self.clock), s.walker(DAY_2, self.clock, hollow=True)
        self.dial = clock_face(self.clock, s.spot(0.15, 0.93))
        self.layers(self.graph, self.sheet, self.hidden, *self.veils, self.axis, self.ruler, self.rule_names, *self.nodes.values(), *self.tags.values(),
                    self.old_axis, self.free_axis, self.free_graph, self.free_ends, self.free_rings,
                    self.proof_axis, self.proof_graph, self.ring_c, self.dot_c, self.ground, self.way, self.walk_1, self.walk_2, self.dial)

    def finish_beat(self, hold=None):
        super().finish_beat(HOLD.get(self._key, 0.0) if hold is None else hold)

    def draw_in(self, curve, a=1.0):
        """Targets that draw a curve from its start."""
        curve.k.u.set_value(0.0)
        return {curve.op: win(a, 0.0, 0.08), curve.k.u: 1.0}

    @staticmethod
    def gone_already(mob):
        """Switched off without a play: at this moment nothing of it is inside the window any more."""
        mob.op.set_value(0.0)
        mob.follow()

    def options(self, items, ys, size=27, x=None, r=0.23):
        """Numbered options; an option is a tuple of lines or a formula."""
        x = COL if x is None else x
        out = []
        for i, (item, y) in enumerate(zip(items, ys)):
            body = lines(item, size) if isinstance(item, tuple) else item
            out.append(self.new(plate(i + 1, x + 0.38, y, r=r, size=int(32 * r / 0.23)), left_at(body, x + 0.38 + r + 0.28, y)))
        return out

    def stop(self, words_):
        """The pause: the sign comes now, with the words; the ring starts after the last syllable."""
        sign = self.stop_sign(words_)
        self.go(on(sign), t=0.5)
        self.think(THINK[self._key])
        return sign

    # ================================================================ the hiker, for the first time

    def b_hook(self):
        s = self.slope
        title = self.new(label(W["title"], 38).move_to([0, 3.40, 0]))
        for m in (title, self.ground):
            m.op.set_value(1.0)
            m.follow()
        self.add(title)
        day_1 = self.new(label(W["day_1"], 28), place=s.spot(0.15, 0.82))
        day_2 = self.new(label(W["day_2"], 28), place=s.spot(0.15, 0.82))
        self.beat("hook")
        self.until_phrase("առավոտյան ութին")
        self.go(on(self.dial, day_1, self.walk_1), t=0.5)
        self.run_to("հասնում լեռան տնակ", {self.clock: 18.0}, rate=ease_in_out_sine, lead=-0.5)
        self.wait(0.4)
        self.go(off(self.walk_1, day_1), t=0.4)
        self.until_phrase("Հաջորդ օրը")
        self.clock.set_value(8.0)
        self.go(on(self.walk_2, day_2), t=0.4)
        self.run_to("Գոյություն ունի՞", {self.clock: 18.0}, rate=ease_in_out_sine, lead=0.6)
        self.until_phrase("Գոյություն ունի՞")
        self.go(off(title, self.walk_2, self.dial, day_2), s.move(-2.40, 0.15, 7.7), t=0.9)
        self.until_phrase("օրվա այնպիսի պահ")
        card = self.new(bracket(TASK[0], TASK[1], 3.35))
        question = self.new(col(lines(W["hook_q"], 27), 2.62))
        self.go(on(card, question), t=0.6)
        opts = self.options((W["always"], W["same_speed"], W["rests"]), (1.45, 0.45, -0.75), 25)
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(opts[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ միայն")
        self.go(on(opts[1]), t=0.5)
        self.until_phrase("Երրորդ՝ նայած")
        self.go(on(opts[2]), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.stop(W["choose"])

    def b_pen(self):
        p = self.free
        self.beat("pen")
        self.until_phrase("Պահեք ձեր պատասխանը")
        tag = self.new(around(left_at(label(W["tag"], 26), 3.05, 3.28), 0.17, color=MUTED), left_at(label(W["tag"], 26), 3.05, 3.28))
        self.wipe(on(tag), t=0.9)
        self.until_phrase("Այս գրաֆիկը")
        self.go(on(self.free_axis), t=0.5)
        self.until_phrase("սկսվում է առանցքից")
        pen = p.dot(lambda v: (4 * v.u, float(g(4 * v.u))), INK, 0.10, glow=0.0, u=0.0)
        self.free_graph.k.u.set_value(0.0)
        self.go(on(pen, self.free_graph), t=0.3)
        self.run_to("Թվում է", {pen.k.u: 1.0, self.free_graph.k.u: 1.0}, rate=linear, lead=-0.2)
        self.go(off(pen), t=0.4)
        self.until_phrase("անպայման հատում է")
        self.go(on(self.free_rings), t=0.4)
        self.beat_of(self.free_rings.k.big, 1.0)
        self.until_phrase("Բայց ինչո՞ւ")
        why = self.new(label(W["why"], 32).move_to([-2.6, -3.15, 0]))
        how = self.new(label(W["how"], 32).move_to([1.9, -3.15, 0]))
        self.go(on(why), t=0.5)
        self.until_phrase("ինչպե՞ս գտնել")
        self.go(on(how), t=0.5)
        self.finish_beat()

    # ================================================================ the example under the sheet

    def b_equation(self):
        self.beat("equation")
        self.until_phrase("Վերցնենք իքս խորանարդ")
        self.law = self.new(col(tex(r"f(x)=x^3+x-1", 42), 3.05))
        self.props = self.new(col(words(W["f_props"], 24, MUTED), 2.45))
        self.wipe(on(self.law, self.props, self.sheet, self.hidden, self.axis), t=0.8)
        self.until_phrase("Որտե՞ղ է այն զրո")
        ask = self.new(col(tex(r"f(x)=0", 42), 1.62))
        what = self.new(col(words(W["root_is"], 24, MUTED), 1.05))
        self.go(on(ask, what), t=0.7)
        self.until_phrase("Պարզ բանաձև")
        unknown = self.new(col(tex(r"x=\ ?", 42), 1.62, dx=2.1))
        self.go(on(unknown), t=0.5)
        self.until_phrase("երբ իքսը զրո է")
        self.go(on(self.tags[0.0]), t=0.4)
        self.until_phrase("մինուս մեկ, երբ")
        first = self.new(col(tex(r"f(0)=-1", 40, BLUE), 0.20))
        self.go(on(self.nodes[0.0], first), t=0.5)
        self.until_phrase("երբ իքսը մեկ է")
        self.go(on(self.tags[1.0]), t=0.4)
        self.until_phrase("է՝ մեկ")
        second = self.new(col(tex(r"f(1)=1", 40, ORANGE), 0.20, dx=2.3))
        self.go(on(self.nodes[1.0], second), t=0.5)
        self.until_phrase("Ենթադրենք՝ արմատն")
        text = left_at(fit(lines(W["suppose"], 26), 4.2), COL + 0.1, -1.05)
        self.assumed = self.new(text, dashed_round(text))
        self.go(on(self.assumed), t=0.6)
        self.finish_beat()
        self.old = (ask, what, unknown, first, second)

    def b_first_half(self):
        x0, _, x1 = GLASS[0], None, GLASS[1]
        mid = 0.5 * (x0 + x1)
        self.beat("first_half")
        self.until_phrase("Միջնակետը")
        half = self.new(col(tex(r"\frac{0+1}{2}=\frac12", 40), 1.35))
        self.go(off(*self.old), {half.op: win(1.0, 0.4, 1.0)}, on(self.tags[0.5]), t=0.8)
        self.until_phrase("մինուս երեք ութերորդ")
        value = self.new(col(parts((r"f(\tfrac12)=\tfrac18+\tfrac12-1=", INK), (r"-\tfrac38", BLUE), size=42), 0.30))
        self.go(on(self.nodes[0.5], value), t=0.6)
        self.until_phrase("երկու մինուս է")
        left = self.new(brace(x0 + 0.32, mid - 0.30, 2.18, (-1, -1)))
        none = self.new(left_at(lines(W["no_root"], 24, MUTED), x0, 3.10))
        self.go(on(left), {none.op: win(1.0, 0.5, 1.0)}, t=0.7)
        self.until_phrase("մինուս և պլյուս")
        right = self.new(brace(mid + 0.30, x1 - 0.32, 2.18, (-1, 1)))
        self.go(on(right), t=0.5)
        self.until_phrase("աջը, և ձգում")
        self.go(on(self.veils[0]), {left.op: 0.25, none.op: 0.0}, t=0.5)
        self.until_phrase("ձգում ամբողջ")
        self.go(off(left, right), {self.glass.z: 1.0}, {self.ruler.op: win(1.0, 0.0, 0.4), self.rule_names.op: win(1.0, 0.0, 0.4)}, t=1.7, rate=ease_in_out_sine)
        self.gone_already(self.veils[0])
        self.finish_beat()
        self.old = (half, value)

    TABLE = ((0.625, r"\tfrac58", r"-\tfrac{67}{512}", BLUE, 2.10), (0.75, r"\tfrac34", r"\tfrac{11}{64}", ORANGE, 1.38), (0.875, r"\tfrac78", r"\tfrac{279}{512}", ORANGE, 0.66))

    def b_halve_ask(self):
        self.beat("halve_ask")
        self.until_phrase("երկու անգամ կիսեք")
        card = self.new(bracket(TASK[0], TASK[1], 3.45))
        heads = [self.new(col(label(W[k], 28), y)) for k, y in (("halving_2", -0.20), ("halving_3", -0.85))]
        marks = [self.new(col(tex("?", 40), y, dx=2.35)) for y in (-0.20, -0.85)]
        self.go(off(*self.old, self.assumed, self.props), {m.op: win(1.0, 0.4, 1.0) for m in (card, *heads, *marks)}, t=0.9)
        self.until_phrase("Արժեքներն էկրանին են")
        rows = [self.new(col(tex(rf"f({a})={b}", 44), y, dx=0.1)) for _, a, b, _, y in self.TABLE]
        self.go(on(*rows), t=0.6)
        self.until_phrase("ձա՞խը, թե՞ աջը")
        which = self.new(col(label(W["left_right"], 26, MUTED), -1.42))
        self.go(on(which), t=0.5)
        self.until_phrase("Դադար տվեք")
        sign = self.stop(W["choose"])
        self.task = (card, heads, marks, rows, which, sign)

    # ================================================================ high point 1: the magnifier

    def b_zoom(self):
        m, x0, x1 = self.glass, GLASS[0], GLASS[1]
        mid = 0.5 * (x0 + x1)
        card, heads, marks, rows, which, sign = self.task
        self.beat("zoom")
        self.until_phrase("Ձախը, հետո՝ աջը")
        said = [self.new(col(label(W[k], 28), y, dx=2.35)) for k, y in (("left", -0.20), ("right", -0.85))]
        coloured = [self.new(col(parts((rf"f({a})=", INK), (b, c), size=44), y, dx=0.1)) for _, a, b, c, y in self.TABLE]
        self.go(off(which, sign, marks[0], rows[1]), on(said[0], coloured[1]), t=0.5)
        self.until_phrase("հետո՝ աջը")
        self.go(off(marks[1], rows[0]), on(said[1], coloured[0]), t=0.5)
        self.until_phrase("Ով սկսեց աջից")
        self.go(on(self.tags[0.75], self.nodes[0.75]), t=0.5)
        self.until_phrase("երկու պլյուս")
        wrong = self.new(brace(mid + 0.32, x1 - 0.05, 2.98, (1, 1)), cross_at(0.5 * (mid + x1) + 0.12, 3.42, 0.17))
        self.go(on(wrong), t=0.5)
        self.until_phrase("Հիմա բացենք գրաֆիկը")
        self.go(off(card, *heads, *said, rows[2], *coloured, wrong, self.tags[0.75], self.nodes[0.75]), {m.z: win(0.0, 0.15, 1.0, ease_in_out_sine)}, t=1.5)
        self.go({self.sheet.k.u: 1.0, self.graph.k.u: 1.0, self.graph.op: win(1.0, 0.0, 0.05), self.hidden.op: win(0.0, 0.0, 0.4)}, t=1.6, rate=ease_in_out_sine)
        self.gone_already(self.sheet)
        self.log = []
        self.until_phrase("Մեկ երկրորդում մինուս է")
        self.step(0, r"\tfrac12", 2.02)
        self.until_phrase("Երեք քառորդում")
        self.step(1, r"\tfrac34", 1.20)
        self.until_phrase("Հինգ ութերորդում")
        self.step(2, r"\tfrac58", 0.38)
        self.until_phrase("Եվ ևս մեկ անգամ")
        self.step(3, r"\tfrac{11}{16}", -0.44)
        self.finish_beat()

    def step(self, n, name, y):
        """The halving number n + 1: the sign at the midpoint, the dark half, the kept half grows to the full width; one line in the column."""
        x, m = MIDS[n], self.glass
        plus = f(x) > 0
        color = ORANGE if plus else BLUE
        extra = [left_at(tex(r"f(\tfrac{11}{16})=\tfrac{51}{4096}", 38, color), COL + 0.15, y - 0.90)] if n == 3 else []
        line = [self.new(col(tex(name, 46), y, dx=0.15), *extra), self.new(badge(1 if plus else -1, COL + 1.35, y, 0.22)),
                self.new(left_at(tex(r"\to", 38, MUTED), COL + 1.90, y), left_at(label(W["left" if plus else "right"], 28), COL + 2.65, y))]
        self.go(on(self.tags[x], self.nodes[x], line[0], line[1]), t=0.5)
        self.wait(0.25)
        self.go(on(self.veils[n], line[2]), t=0.45)
        self.go({m.z: n + 1.0}, t=1.55, rate=ease_in_out_sine)
        self.gone_already(self.veils[n])
        self.log += line

    # ================================================================ how many halvings

    def b_count_ask(self):
        m = self.glass
        a, b = SEG[4]
        self.beat("count_ask")
        self.until_phrase("Էն կիսումից հետո")
        card = self.new(bracket(TASK[0], TASK[1], 2.62))
        rule = self.new(col(words(W["length"], 22, MUTED), 2.38), col(tex(r"\ell_n=\frac{1}{2^n}", 42), 1.68))
        self.go(off(*self.log), {m_.op: win(1.0, 0.4, 1.0) for m_ in (card, rule)}, t=0.8)
        self.until_phrase("երկուսի էներորդ աստիճան")
        eight = self.new(col(tex(r"\ell_8=\frac{1}{256}", 38, MUTED), 1.68, dx=2.35))
        self.go(on(eight), t=0.5)
        self.until_phrase("Արմատը ներսում է")
        x = a + 0.24 * (b - a)
        ring = m.dot(lambda v: (C, 0.0), INK, 0.12, hollow=True)
        self.go(on(ring), t=0.4)
        self.until_phrase("սխալանքը փոքր է")
        there = m.dot(lambda v: (x, 0.0), INK, 0.09, glow=0.0)
        y0 = float(m.Y(0.0))
        X, R = float(m.X(x)), float(m.X(C))
        up, mid = y0 + 0.30, 0.5 * (X + R)
        reach = self.new(path_mob(np.vstack([arrow([mid, up], [X + 0.02, up], 0.15), arrow([mid, up], [R - 0.02, up], 0.15)]), INK, 4.0),
                         label(W["error"], 26).move_to([mid + 0.3, up + 0.38, 0]))
        named = self.new(path_mob(strokes([[X, y0 + 0.16]], [[X, y0 + 1.12]]), MUTED, 2.2), left_at(label(W["approx"], 24), X - 0.25, y0 + 1.38))
        small = self.new(col(row(label(W["error"], 26), tex(r"<\ \ell_n", 38)), 0.80))
        self.go(on(there, named), t=0.5)
        self.go(on(reach, small), t=0.6)
        self.until_phrase("Առնվազն քանի՞ կիսում")
        ask = self.new(col(label(W["how_many"], 28), -0.02))
        self.go(on(ask), t=0.5)
        self.until_phrase("մեկ հազարերորդից")
        need = self.new(col(tex(r"\ell_n<\frac{1}{1000}", 42), -0.88))
        n_is = self.new(col(tex(r"n=\ ?", 44), -0.88, dx=2.55))
        self.go(on(need, n_is), t=0.5)
        self.until_phrase("Դադար տվեք")
        sign = self.stop(W["compute"])
        self.task = (card, rule, eight, small, ask, need, n_is, sign, (there, reach, named), ring)

    def b_count_answer(self):
        m = self.glass
        card, rule, eight, small, ask, need, n_is, sign, error, ring = self.task
        self.beat("count_answer")
        self.until_phrase("Տասը։")
        ten = self.new(col(tex("n=10", 44), -0.88, dx=2.55))
        self.go(off(n_is, sign, card, *error), on(ten), t=0.5)
        self.go(*self.swell(ten, s=1.18), t=0.7)
        self.until_phrase("հազար քսանչորս")
        good = self.new(col(tex(r"\frac{1}{2^{10}}=\frac{1}{1024}<\frac{1}{1000}", 36), -2.00), check_at(COL + 4.15, -2.00))
        self.go(on(good), t=0.5)
        self.until_phrase("հինգ հարյուր տասներկու")
        bad = self.new(col(tex(r"\frac{1}{2^9}=\frac{1}{512}>\frac{1}{1000}", 36), -2.95), cross_at(COL + 4.15, -2.95, 0.15))
        self.go(on(bad), t=0.5)
        self.until_phrase("Շարունակենք մինչև")
        depth = lambda: float(round(m.z.get_value()))
        count = live(depth, COL + 1.12, 2.12, 0, 60)
        n_text = self.new(left_at(tex("n=", 60), COL, 2.12))
        ends = [live(lambda i=i: SEG[int(depth())][i], COL + 1.12, y, 5, 42, c) for i, y, c in ((0, 1.22, BLUE), (1, 0.58, ORANGE))]
        about = self.new(left_at(tex(r"a_n\approx", 40, BLUE), COL, 1.22), left_at(tex(r"b_n\approx", 40, ORANGE), COL, 0.58))
        self.go(off(rule, eight, small, ask, need, ten, good, bad, self.tags[0.625], self.tags[0.6875]), {k.op: win(1.0, 0.4, 1.0) for k in (count, n_text, about, *ends)}, t=0.7)
        total = self.due("բռնված է") - self.renderer.time
        for n in range(4, 10):
            self.go(on(self.nodes[MIDS[n]], self.veils[n]), t=0.22 * total / 6)
            self.go({m.z: n + 1.0}, t=0.74 * total / 6, rate=ease_in_out_sine)
            self.gone_already(self.veils[n])
        self.until_phrase("բռնված է")
        glow = m.dot(lambda v: (C, 0.0), INK, 0.115, glow=1.0)
        exact = self.new(col(parts((r"\tfrac{698}{1024}<x<\tfrac{699}{1024}", INK), size=46), -0.35))
        self.go(on(glow, exact), off(ring), t=0.5)
        self.beat_of(glow.k.big, 0.9)
        self.until_phrase("մոտավոր արժեքը")
        value = col(tex(r"x\approx0{,}682", 56), -1.55, dx=0.2)
        answer = self.new(value, around(value, 0.22))
        self.go(on(answer), t=0.6)
        self.finish_beat()

    # ================================================================ the proof

    BAR_Y = [1.85 - 0.62 * k for k in range(7)]

    def b_nested(self):
        q = self.proof
        self.beat("nested")
        self.until_phrase("Մինչև հիմա ենթադրում")
        text = lines(W["exists"], 32).move_to([-2.45, 0.3, 0])
        assumed = self.new(text, dashed_round(text, 0.35))
        self.wipe(on(assumed), t=0.9)
        self.until_phrase("Ապացուցենք")
        names = self.new(tex("a", 36).move_to([float(q.X(0)), 3.02, 0]), tex("b", 36).move_to([float(q.X(1)), 3.02, 0]))
        cont = self.new(col(words(W["f_cont_ab"], 25), 3.20))
        ends = self.new(col(parts((r"f(a)<0", BLUE), (r"<f(b)", ORANGE), size=38), 2.60))
        flip = self.new(col(words(W["minus_f"], 21, MUTED), 2.10))
        bars = q.bars(SEG[:7], self.BAR_Y)
        self.go(off(assumed), {m.op: win(1.0, 0.4, 1.0) for m in (self.proof_axis, names, cont, ends, bars)}, t=0.9)
        self.go(on(flip), t=0.4)
        self.until_phrase("Ամեն կիսումից հետո")
        rules = [self.new(col(tex(s, 35, c), y)) for s, c, y in (
            (r"m=\tfrac{a_n+b_n}{2}", INK, 1.35), (r"f(m)=0\ \Rightarrow\ c=m", INK, 0.75), (r"f(m)<0\ \Rightarrow\ a_{n+1}=m", BLUE, 0.20), (r"f(m)>0\ \Rightarrow\ b_{n+1}=m", ORANGE, -0.35))]
        marks = {}
        for k in (1, 2, 3):
            a, b = SEG[k]
            y = self.BAR_Y[k]
            marks[k] = self.new(tex(f"a_{k}", 28, BLUE).move_to([float(q.X(a)) - 0.36, y, 0]), tex(f"b_{k}", 28, ORANGE).move_to([float(q.X(b)) + 0.36, y, 0]))
        self.go(on(rules[0]), t=0.35)
        self.go(on(*rules[1:]), {bars.k.m: 1.0}, {marks[1].op: win(1.0, 0.7, 1.0)}, t=1.1, rate=ease_in_out_sine)
        self.until_phrase("նշանները տարբեր են մնում")
        kept = col(parts((r"f(a_n)<0", BLUE), (r"<f(b_n)", ORANGE), size=38), -1.12, dx=0.12)
        always = self.new(kept, around(kept, 0.14, color=INK))
        self.go(on(always), {bars.k.m: 2.0}, {marks[2].op: win(1.0, 0.7, 1.0)}, t=1.1, rate=ease_in_out_sine)
        self.until_phrase("Հատվածները մեկը մյուսի մեջ")
        self.go({bars.k.m: 6.0}, {marks[3].op: win(1.0, 0.30, 0.45)}, t=2.4, rate=linear)
        self.until_phrase("երկարությունը ձգտում է")
        length = self.new(col(tex(r"b_n-a_n=\frac{b-a}{2^n}\to0", 35), -1.95))
        self.go(on(length), t=0.6)
        self.until_phrase("Ներդրված հատվածների")
        lemma = self.new(col(label(W["lemma"], 23, MUTED), -2.66))
        self.go(on(lemma), t=0.5)
        self.until_phrase("ճիշտ մեկ ընդհանուր կետ")
        y0 = float(q.Y(0))
        down = q.through(C, y0 - 0.12, -2.25)
        down.k.u.set_value(0.0)
        name = self.new(tex("c", 38), place=q.spot(C, 0.0, 0.0, 0.40))
        self.go(on(down, self.ring_c, name), {down.k.u: 1.0}, t=1.0)
        self.until_phrase("երկու ծայրն էլ")
        run = Runner(q)
        self.add(run.low, run.up)
        both = self.new(col(parts((r"a_n\to c", BLUE), (r"\qquad b_n\to c", ORANGE), size=36), -3.20))
        self.go(on(run.low, run.up, both), t=0.4)
        self.go({run.u: 1.0}, t=1.7, rate=ease_in_out_sine)
        self.finish_beat()

    LEFT_ENDS = (0.0, 0.5, 0.625, 0.65625)
    RIGHT_ENDS = (1.0, 0.75, 0.6875)

    def b_limit_ask(self):
        q = self.proof
        self.beat("limit_ask")
        self.until_phrase("Ձախ ծայրերում արժեքները")
        self.wipe({self.proof_axis.op: 1.0, self.ring_c.op: 1.0, **q.to(PROOF)}, t=1.0)
        self.c_aside = ValueTracker(0.0)                                      # on the sheet the name stands under its ring, later beside the graph
        self.name_c = self.new(tex("c", 38), place=lambda: (float(q.X(C)) - 0.27 * self.c_aside.get_value(), float(q.Y(0)) - 0.36))
        x0, x1 = float(q.X(C - 0.029)), float(q.X(C + 0.029))
        self.strip = sheet((x0, x1, -1.95, 2.25))
        self.dark = self.new(tex("?", 60, MUTED).move_to([0.5 * (x0 + x1), 1.65, 0]))
        self.blue = q.points(self.LEFT_ENDS[:3], any_f, 0.11)
        self.blue.k.k.set_value(0.0)
        self.stems = self.new(*[path_mob(strokes([[float(q.X(a)), float(q.Y(0)) - 0.09]], [[float(q.X(a)), float(q.Y(0)) + 0.09]]), MUTED, 2.6) for a in self.LEFT_ENDS[:3]],
                              *[tex(s, 32, BLUE).move_to([float(q.X(a)) - 0.06, float(q.Y(0)) + 0.38, 0]) for a, s in zip(self.LEFT_ENDS[:3], ("a_0", "a_1", "a_3"))])
        card = self.new(bracket(TASK[0], TASK[1], 3.45))
        first = self.new(col(tex(r"f(a_n)<0", 40, BLUE), 3.02))
        self.add(self.strip)
        self.bring_to_front(self.ring_c)
        self.go(on(self.strip, self.dark, self.name_c, self.stems, card, first, self.blue), t=0.6)
        for k in (1, 2, 3):
            self.go({self.blue.k.k: float(k)}, t=0.25, rate=linear)
        self.until_phrase("Ֆունկցիան անընդհատ է")
        why = self.new(col(words(W["f_cont"], 25), 2.40))
        to = self.new(col(tex(r"f(a_n)\to f(c)", 40), 1.80))
        self.go(on(why), t=0.5)
        path_x = np.array([*self.LEFT_ENDS[:3], C - 0.012])
        path_y = any_f(np.array([*self.LEFT_ENDS[:3], 0.63]))
        walker = q.dot(lambda v: (float(np.interp(v.u, np.linspace(0, 1, 4), path_x)), float(np.interp(v.u, np.linspace(0, 1, 4), path_y))), BLUE, 0.14, glow=0.0, u=0.0)
        self.until_phrase("ձգտում են ցե կետի")
        self.go(on(to, walker), t=0.3)
        self.bring_to_front(self.strip, self.dark, self.ring_c, self.name_c)
        self.go({walker.k.u: 1.0}, t=1.5, rate=ease_in_out_sine)
        self.go(off(walker), t=0.1)
        self.until_phrase("Միայն ձախ ծայրերից")
        ask = self.new(col(row(label(W["from_left"], 25), tex(r"f(c)=\ ?", 38)), 0.98))
        self.go(on(ask), t=0.5)
        opts = self.options((tex(r"f(c)<0", 38), tex(r"f(c)\le0", 38), label(W["nothing"], 27)), (0.28, -0.42, -1.12))
        self.until_phrase("Առաջին՝ այն")
        self.go(on(opts[0]), t=0.4)
        self.until_phrase("Երկրորդ՝ այն")
        self.go(on(opts[1]), t=0.4)
        self.until_phrase("Երրորդ՝ ոչինչ")
        self.go(on(opts[2]), t=0.4)
        self.until_phrase("Դադար տվեք")
        sign = self.stop(W["choose"])
        self.task = (card, first, why, to, ask, opts, sign)

    def b_limit_answer(self):
        q = self.proof
        card, first, why, to, ask, opts, sign = self.task
        x = COL + 2.75
        self.beat("limit_answer")
        self.until_phrase("Երկրորդը։")
        yes = self.new(check_at(x, -0.42))
        self.go(off(sign, card), on(yes), t=0.5)
        self.until_phrase("Եթե այն դրական")
        high = 0.55
        ghost = q.dot(lambda v: (C, high), ORANGE, 0.13, hollow=True)
        near = [q.dot(lambda v, a=a: (a, high - 0.07 * k), ORANGE, 0.085, hollow=True) for k, a in enumerate((0.671875, 0.65625))]
        strip_off = {self.strip.op: win(0.0, 0.0, 0.6), self.dark.op: win(0.0, 0.0, 0.4), self.c_aside: 1.0}
        self.go(strip_off, {ghost.op: win(1.0, 0.4, 1.0)}, t=0.7)
        false = self.new(col(tex(r"f(c)>0\Rightarrow f(a_n)>0,\ n\ge N", 34, ORANGE), -2.00, width=3.95), cross_at(COL + 4.30, -2.00, 0.13), cross_at(x, -1.12, 0.15))
        self.until_phrase("մոտակա ձախ ծայրերում")
        real = q.points((0.65625, 0.671875), lambda a: float(any_f(0.655)), 0.10)
        self.go(on(*near, false), t=0.5)
        self.go(on(real), t=0.4)
        self.go(*self.swell(real, s=1.0), t=0.3)
        self.until_phrase("Զրո լինել կարող է")
        may = self.new(col(row(label(W["example"], 25), tex(r"-\tfrac1n<0,\quad -\tfrac1n\to0", 36)), -2.72), cross_at(x, 0.28, 0.15))
        self.go(on(may), off(ghost, *near, real), t=0.6)
        self.until_phrase("Իսկ աջ ծայրերում")
        left = self.new(col(parts((r"f(a_n)<0", BLUE), (r"\ \Rightarrow\ f(c)\le0", INK), size=38), 2.30))
        self.go({m.op: win(0.0, 0.0, 0.45) for m in (card, first, why, to, ask, *opts, yes, false, may)}, {left.op: win(1.0, 0.45, 1.0)}, t=0.8)
        orange = q.points(self.RIGHT_ENDS, any_f, 0.11)
        orange.k.k.set_value(0.0)
        y0 = float(q.Y(0))
        names = self.new(*[path_mob(strokes([[float(q.X(b)), y0 - 0.09]], [[float(q.X(b)), y0 + 0.09]]), MUTED, 2.6) for b in self.RIGHT_ENDS[:2]],
                         *[tex(s, 32, ORANGE).move_to([float(q.X(b)) + 0.10, y0 - 0.40, 0]) for b, s in zip(self.RIGHT_ENDS[:2], ("b_0", "b_2"))])
        first_r = self.new(col(tex(r"f(b_n)>0,\quad f(b_n)\to f(c)", 38, ORANGE), 1.40))
        self.go(on(names, orange, first_r), t=0.3)
        for k in (1, 2, 3):
            self.go({orange.k.k: float(k)}, t=0.22, rate=linear)
        self.until_phrase("բացասական էլ չէ")
        right = self.new(col(tex(r"\Rightarrow\ f(c)\ge0", 38), 0.70))
        self.go(on(right), t=0.5)
        self.until_phrase("Ո՛չ դրական")
        self.go(*self.swell(left, right, s=1.08), t=0.8)
        self.until_phrase("արժեքը զրո է")
        value = col(tex("f(c)=0", 54), -0.65, dx=0.25)
        end = self.new(value, around(value, 0.22))
        self.bring_to_front(self.dot_c)
        self.go(on(end, self.dot_c), off(self.ring_c), self.draw_in(self.proof_graph), t=1.2)
        self.beat_of(self.dot_c.k.big, 0.9)
        self.finish_beat()

    # ================================================================ the first theorem

    def b_theorem(self):
        p = self.free
        self.beat("theorem")
        self.until_phrase("Սա Բոլցանո-Կոշիի")
        p.jump(FREE)
        p.level.set_value(0.0)
        self.free_graph.k.u.set_value(1.0)
        head = self.new(col(label(W["thm_1"], 32), 3.12), col(label(W["thm_1_name"], 23, MUTED), 2.62, width=4.28))
        self.wipe(on(head, self.free_axis, self.free_graph), t=0.9)
        letters = self.letters(p)
        self.go(on(letters), t=0.4)
        self.until_phrase("անընդհատ է ա, բե")
        one = self.new(col(words(W["f_cont_ab"], 26), 1.95, width=4.28))
        self.go(on(one), t=0.4)
        self.beat_of(self.free_graph.k.lit, 1.0, 0.8)
        self.until_phrase("տարբեր նշանի")
        two = self.new(col(tex(r"f(a)\cdot f(b)<0", 40), 1.32))
        signs = self.new(badge(-1, float(p.X(0)) - 0.42, float(p.Y(g(0)))), badge(1, float(p.X(4)) + 0.42, float(p.Y(g(4)))))
        self.go(on(two, self.free_ends, signs), t=0.5)
        self.until_phrase("առնվազն մեկ ներքին")
        there = self.new(col(words(W["one_c"], 26), 0.55, width=4.28))
        inner = self.new(col(tex("a<c<b", 40), -0.05))
        spots = [p.dot(lambda v, x=x: (x, 0.0), INK, 0.115, glow=1.0) for x in zeros(0.0)]
        self.go(on(there, inner, *spots), t=0.6)
        self.until_phrase("որտեղ այն զրո է")
        zero = self.new(col(tex("f(c)=0", 40), -0.05, dx=2.30))
        card = self.new(frame(COL - 0.25, 6.85, -0.45, 3.50, MUTED))
        self.go(on(zero, card), t=0.5)
        self.go({s.k.big: 1.0 for s in spots}, t=0.45, rate=ease_in_out_sine)
        self.go({s.k.big: 0.0 for s in spots}, t=0.45, rate=ease_in_out_sine)
        self.until_phrase("Կիսումը բռնում է")
        bars = p.bars(G_SEG, [-1.45 - 0.32 * k for k in range(7)], 4.4, 0.075)
        self.go(on(bars), t=0.3)
        down = p.through(zeros(0.0)[2], float(p.Y(0)) - 0.15, -3.42)
        down.k.u.set_value(0.0)
        self.run_to("Իսկ նույն նշաններից", {bars.k.m: 6.0, spots[0].op: win(0.35, 0.3, 0.8), spots[1].op: win(0.35, 0.3, 0.8), down.op: win(1.0, 0.3, 0.4), down.k.u: win(1.0, 0.3, 1.0)}, rate=linear, lead=0.5)
        self.until_phrase("Իսկ նույն նշաններից")
        w = Plot((*SMALL, 0, 1, -0.09, 0.33))
        bowl = w.signed(lambda x, v: (x - 0.5) ** 2 - 1 / 16 + v.h, 5.0, h=0.0)
        axis = w.line(width=2.2)
        plus = self.new(badge(1, 0, 0, 0.17), place=lambda: (SMALL[0] - 0.30, float(w.Y(3 / 16 + bowl.k.h.get_value()))))
        plus_2 = self.new(badge(1, 0, 0, 0.17), place=lambda: (SMALL[1] + 0.27, float(w.Y(3 / 16 + bowl.k.h.get_value()))))
        self.go(on(axis, bowl, plus, plus_2), t=0.5)
        self.wait(0.5)
        self.go({bowl.k.h: 1 / 8}, t=1.0, rate=ease_in_out_sine)
        self.finish_beat()

    def letters(self, p, a="a", b="b"):
        """The names of the ends, on the side of the axis where the graph is not."""
        return self.new(tex(a, 34).move_to([float(p.X(0)), float(p.Y(0)) + 0.34, 0]), tex(b, 34).move_to([float(p.X(4)), float(p.Y(0)) - 0.38, 0]))

    # ================================================================ breaking it

    def b_break_ask(self):
        p = self.torn = Plot(BREAK)
        self.beat("break_ask")
        self.until_phrase("Հիմա փորձեք խախտել")
        card = self.new(bracket(TASK[0], TASK[1], 3.45))
        head = self.new(col(label(W["break"], 31), 3.05))
        axis = p.line()
        ticks = self.new(*[path_mob(strokes([[float(p.X(x)), float(p.Y(0)) - 0.09]], [[float(p.X(x)), float(p.Y(0)) + 0.09]]), MUTED, 2.6) for x in (-1, 0, 1)],
                         tex("-1", 34).move_to([float(p.X(-1)), float(p.Y(0)) + 0.36, 0]), tex("0", 34, MUTED).move_to([float(p.X(0)), float(p.Y(0)) - 0.36, 0]),
                         tex("1", 34).move_to([float(p.X(1)), float(p.Y(0)) - 0.36, 0]))
        everywhere = self.new(col(lines(W["defined"], 25), 1.98))
        self.wipe(on(card, head, axis, ticks), t=0.8)
        self.until_phrase("Մինուս մեկից մեկ")
        self.go(on(everywhere), t=0.6)
        self.until_phrase("արժեքը մինուս մեկ է")
        ends = p.points((-1, 1), jump, 0.115)
        ends.k.k.set_value(1.0)
        low = self.new(badge(-1, float(p.X(-1)) - 0.42, float(p.Y(-1))))
        up = self.new(badge(1, float(p.X(1)) + 0.42, float(p.Y(1))))
        left = self.new(col(tex("f(-1)=-1", 38, BLUE), 0.98))
        right = self.new(col(tex("f(1)=1", 38, ORANGE), 0.98, dx=2.45))
        self.go(on(ends, low, left), t=0.5)
        self.until_phrase("աջում՝ մեկ")
        self.go({ends.k.k: 2.0}, on(up, right), t=0.4, rate=linear)
        self.until_phrase("ոչ մի կետում զրո չէ")
        wish = self.new(col(row(tex(r"f(x)\neq0", 40), label(W["no_zero"], 23, MUTED), buff=0.25), 0.18))
        self.go(on(wish), t=0.5)
        self.until_phrase("որտեղ է խախտվում")
        where = self.new(col(label(W["where"], 25), -0.75))
        self.go(on(where), t=0.5)
        self.until_phrase("Դադար տվեք")
        sign = self.stop(W["draw"])
        self.task = (card, head, everywhere, left, right, where, sign, wish)
        self.torn_parts = (axis, ticks, ends, low, up)

    def b_break_answer(self):
        p = self.torn
        card, head, everywhere, left, right, where, sign, wish = self.task
        axis, ticks, ends, low, up = self.torn_parts
        self.beat("break_answer")
        self.until_phrase("Կիսենք նաև")
        ys = [-1.80 - 0.33 * k for k in range(6)]
        bars = p.bars(J_SEG, ys, 4.4, 0.075)
        self.go(off(card, head, everywhere, left, right, where, sign), on(bars), wish.animate.shift(np.array([0, 1.32, 0])), t=0.7)
        ring = p.dot(lambda v: (0.3, 0.0), INK, 0.125, hollow=True)
        name = self.new(tex("c", 38), place=p.spot(0.3, 0.0, 0.0, 0.42))
        down = p.through(0.3, float(p.Y(0)) - 0.15, ys[-1] - 0.1)
        down.k.u.set_value(0.0)
        self.run_to("Եթե ընդհանուր կետում", {bars.k.m: 5.0, ring.op: win(1.0, 0.5, 0.7), name.op: win(1.0, 0.5, 0.7), down.op: win(1.0, 0.4, 0.5), down.k.u: win(1.0, 0.4, 1.0)}, rate=linear)
        self.until_phrase("ֆունկցիան անընդհատ լիներ")
        if_ = self.new(col(words(W["if_cont"], 26), 2.95))
        then = self.new(col(tex(r"\Rightarrow\ f(c)=0", 40), 2.25))
        self.go(on(if_), t=0.5)
        self.until_phrase("այնտեղ զրո կլիներ")
        self.go(on(then), t=0.5)
        no = self.new(cross_at(COL + 3.15, 2.25, 0.17))
        self.go(on(no), *self.swell(wish, s=1.08), t=0.7)
        self.until_phrase("խզման կետ")
        so = self.new(col(words(W["not_cont"], 27), 0.70))
        torn = p.dot(lambda v: (0.3, 0.0), RED, 0.125, hollow=True)
        self.go(on(so, torn), t=0.5)
        self.until_phrase("օրինակ՝ այս թռիչքը")
        first = p.seg(lambda v: ((-1, -1), (0.3 - 0.018, -1)), BLUE, 7.0, 0.35)
        second = p.seg(lambda v: ((0.3, 1), (1, 1)), ORANGE, 7.0, 0.35)
        first.k.u.set_value(0.0)
        second.k.u.set_value(0.0)
        open_ = p.dot(lambda v: (0.3, -1), BLUE, 0.12, hollow=True)
        full = p.dot(lambda v: (0.3, 1), ORANGE, 0.115, glow=0.0)
        self.go({first.op: win(1.0, 0, 0.05), first.k.u: win(1.0, 0, 0.6, linear), open_.op: win(1.0, 0.55, 0.65), full.op: win(1.0, 0.6, 0.7), second.op: win(1.0, 0.6, 0.65), second.k.u: win(1.0, 0.6, 1.0, linear)}, t=1.4)
        self.until_phrase("միշտ մինուս մեկ է")
        a_n = self.new(col(tex("f(a_n)=-1", 38, BLUE), -0.30))
        self.go(on(a_n), t=0.4)
        self.until_phrase("աջում՝ մեկ")
        b_n = self.new(col(tex("f(b_n)=1", 38, ORANGE), -0.30, dx=2.45))
        self.go(on(b_n), t=0.4)
        self.until_phrase("Մեկ բաժանած իքսն")
        w = Plot((SMALL[0], SMALL[1], -3.25, -1.25, -1, 1, -3.6, 3.6))
        thin = w.line(width=2.2)
        wings = [w.signed(lambda x, v: 1 / x, 5.0, lo=lo, hi=hi) for lo, hi in ((-1, -0.02), (0.02, 1))]
        law = self.new(left_at(tex(r"\tfrac1x,\ \ x\neq0", 34), SMALL[0] - 0.35, -1.50))
        marks = w.points((-1, 1), lambda x: 1 / x, 0.075)
        self.go(on(thin, law), self.draw_in(wings[0]), self.draw_in(wings[1]), t=1.0)
        self.go(on(marks), t=0.4)
        self.until_phrase("զրոյում որոշված չէ")
        hole = w.dot(lambda v: (0.0, 0.0), RED, 0.10, hollow=True)
        bar = w.seg(lambda v: ((0, -3.5), (0, 3.5)), RED, 2.6, dashed=True)
        word = self.new(left_at(fit(words(W["not_defined"], 22, RED), 2.0), float(w.X(0)) + 0.22, -2.85))
        self.go(on(bar, hole, word), t=0.5)
        self.finish_beat()

    # ================================================================ only rational numbers

    def b_rational(self):
        p = Plot(RATIO)
        h = lambda x: x * x - 2
        root = math.sqrt(2)
        self.beat("rational")
        self.until_phrase("Կա ևս մեկ պայման")
        axis, pale = p.line(color=INK, width=3.4), p.line(color=MUTED, width=2.0)
        ends = self.new(*[path_mob(strokes([[float(p.X(x)), float(p.Y(0)) - 0.09]], [[float(p.X(x)), float(p.Y(0)) + 0.09]]), INK, 2.6) for x in (1, 2)],
                        tex("1", 34).move_to([float(p.X(1)), float(p.Y(0)) + 0.36, 0]), tex("2", 34).move_to([float(p.X(2)), float(p.Y(0)) - 0.38, 0]))
        self.wipe(on(axis, ends), t=0.9)
        self.until_phrase("միայն ռացիոնալ թվերը")
        only = self.new(col(words(W["only_q"], 28), 3.10))
        self.go({axis.op: 0.0, pale.op: 1.0}, on(only), t=0.8)
        self.until_phrase("Իքս քառակուսի հանած երկու")
        law = self.new(col(tex(r"f(x)=x^2-2", 42), 2.35))
        why = self.new(col(lines(W["cont_q"], 24, MUTED), 1.52))
        ghost = p.curve(lambda x, v: h(x), MUTED, 3.0, 0.0)
        self.go(on(law), self.draw_in(ghost, 0.75), {why.op: win(1.0, 0.5, 1.0)}, t=1.2)
        self.until_phrase("փոխում է նշանը")
        two = p.points((1, 2), h, 0.115)
        signs = self.new(badge(-1, float(p.X(1)) - 0.42, float(p.Y(-1))), badge(1, float(p.X(2)) + 0.42, float(p.Y(2))))
        values = self.new(col(parts((r"f(1)=-1,", BLUE), (r"\quad f(2)=2", ORANGE), size=38), 0.62))
        self.go(on(two, signs, values), t=0.5)
        self.until_phrase("Կիսելիս բոլոր")
        ys = [-1.22 - 0.50 * k for k in range(5)]
        bars = p.bars(Q_SEG, ys, 4.6, 0.085)
        self.go(on(bars), t=0.3)
        new = [(1, 1.5, r"\tfrac32", 1), (2, 1.25, r"\tfrac54", -1), (3, 1.375, r"\tfrac{11}{8}", -1), (4, 1.4375, r"\tfrac{23}{16}", 1)]
        names = [self.new(tex(s, 40, ORANGE if side > 0 else BLUE).move_to([float(p.X(x)) + 0.42 * side, ys[k], 0])) for k, x, s, side in new]
        spots = p.points([x for _, x, _, _ in new], h, 0.10)
        spots.k.k.set_value(0.0)
        spots.op.set_value(1.0)
        self.add(spots)
        self.run_to("ընդհանուր ռացիոնալ կետ", {bars.k.m: 4.0, spots.k.k: 4.0}, {m.op: win(1.0, 0.25 * i + 0.17, 0.25 * i + 0.25) for i, m in enumerate(names)}, rate=linear)
        self.until_phrase("ընդհանուր ռացիոնալ կետ")
        empty = self.new(col(tex(r"\bigcap_n\,\big([a_n,b_n]\cap\mathbb{Q}\big)=\varnothing", 36), -0.40))
        down = p.through(root, float(p.Y(0)) - 0.15, ys[-1] - 0.15, RED)
        down.k.u.set_value(0.0)
        hole = p.dot(lambda v: (root, 0.0), RED, 0.13, hollow=True)
        self.go(on(empty), t=0.5)
        self.go(on(down, hole), {down.k.u: 1.0}, t=0.7)
        self.until_phrase("արմատ երկուսը")
        name = self.new(tex(r"\sqrt2", 38, RED), place=p.spot(root, 0.0, -0.05, 0.48))
        not_q = self.new(col(row(tex(r"\sqrt2", 38, RED), label(W["not_q"], 26)), -1.35))
        self.go(on(name, not_q), t=0.5)
        self.until_phrase("լրիվությունը")
        full = p.dot(lambda v: (root, 0.0), INK, 0.115, glow=1.0)
        name_2 = self.new(tex(r"\sqrt2", 38, INK), place=p.spot(root, 0.0, -0.05, 0.48))
        text = left_at(fit(lines(W["complete"], 26), 4.1), COL + 0.12, -2.55)
        law_2 = self.new(text, around(text, 0.18))
        self.go({pale.op: 0.0, axis.op: 1.0, full.op: win(1.0, 0.3, 0.8), hole.op: win(0.0, 0.3, 0.8), down.op: win(0.0, 0.3, 0.8), name.op: win(0.0, 0.3, 0.8), name_2.op: win(1.0, 0.3, 0.8)}, on(law_2), t=1.0)
        self.finish_beat()

    # ================================================================ the second theorem

    def b_between(self):
        p, C0 = self.free, 0.62
        self.beat("between")
        self.until_phrase("Իսկ զրոն ինչո՞վ")
        p.jump(FREE_MID)
        p.level.set_value(0.0)
        self.free_graph.k.u.set_value(1.0)
        letters = self.letters(p)
        zero = self.new(tex("0", 34, INK).move_to([float(p.X(0)) - 0.42, float(p.Y(0)), 0]))
        self.wipe(on(self.free_axis, self.free_graph, letters, self.free_ends, zero), t=0.9)
        self.until_phrase("առանձնահատուկ")
        self.beat_of(self.free_axis.k.lit, 0.9)
        values = self.new(tex("f(a)", 32, MUTED).move_to([float(p.X(0)) + 0.62, float(p.Y(g(0))) - 0.12, 0]), tex("f(b)", 32, MUTED).move_to([float(p.X(4)) + 0.12, float(p.Y(g(4))) + 0.50, 0]))
        self.until_phrase("ծայրերի արժեքների միջև ցանկացած")
        self.go(on(values), t=0.5)
        self.go(*self.swell(values, s=1.12), t=0.7)
        self.until_phrase("ցանկացած թիվ")
        height = p.line(C0, MUTED, 2.4)
        name = self.new(tex("C", 36, INK).move_to([float(p.X(0)) - 0.42, float(p.Y(C0)), 0]))
        order = self.new(col(tex("f(a)<C<f(b)", 38), 3.10))
        self.go(on(height, name, order), t=0.6)
        self.until_phrase("հանենք ֆունկցիայից")
        phi = self.new(col(tex(r"\varphi(x)=f(x)-C", 40), 2.35))
        cont = self.new(col(words(W["phi_cont"], 24, MUTED), 1.80))
        self.go(on(phi), {cont.op: win(1.0, 0.5, 1.0)}, t=0.7)
        self.until_phrase("առանցքը տեղափոխենք")
        self.go(on(self.old_axis), off(letters), {p.level: C0}, t=1.5, rate=ease_in_out_sine)
        self.until_phrase("դարձյալ տարբեր են")
        signs = self.new(badge(-1, 0, 0), place=lambda: (float(p.X(0)) - 0.42, float(p.Y(g(0)))))
        signs_2 = self.new(badge(1, 0, 0), place=lambda: (float(p.X(4)) + 0.42, float(p.Y(g(4)))))
        order_2 = self.new(col(parts((r"\varphi(a)<0", BLUE), (r"<\varphi(b)", ORANGE), size=40), 1.12))
        self.go(on(signs, signs_2, order_2), t=0.5)
        self.until_phrase("ինչ-որ կետում զրո է")
        self.free_rings.k.big.set_value(0.0)
        result = self.new(col(tex(r"\varphi(c)=0\ \Rightarrow\ f(c)=C", 40), 0.42))
        same = self.new(col(words(W["same"], 21, MUTED), -0.12))
        self.go(on(self.free_rings, result), {same.op: win(1.0, 0.5, 1.0)}, t=0.6)
        self.until_phrase("Սա երկրորդ թեորեմն է")
        head = self.new(col(label(W["thm_2"], 30), -0.98), col(label(W["thm_2_name"], 22, MUTED), -1.45))
        self.go(on(head), off(height, name, zero), {p.level: float(g(0)) + 0.03}, t=0.9, rate=ease_in_out_sine)
        rest = 0.85
        total = max(3.0, self._beat_end - 0.4 - self.renderer.time - 2 * rest)
        text = left_at(fit(lines(W["all_values"], 24), 4.35), COL + 0.05, -2.45)
        card = self.new(text, around(text, 0.17))
        touch = self.new(label(W["touch"], 24, INK), place=lambda: (float(p.X(TURN[1])) + 0.1, float(p.Y(LOW)) - 0.42))
        touch_2 = self.new(label(W["touch"], 24, INK), place=lambda: (float(p.X(TURN[0])) + 0.2, float(p.Y(HIGH)) + 0.42))
        big = self.free_rings.k.big
        self.go({p.level: LOW, touch.op: win(1.0, 0.3, 1.0)}, t=0.12 * total, rate=ease_in_out_sine)
        self.go({big: 0.7}, t=rest / 2, rate=ease_in_out_sine)
        self.go({big: 0.0}, t=rest / 2, rate=ease_in_out_sine)
        self.go({p.level: HIGH, touch.op: win(0.0, 0.0, 0.2), touch_2.op: win(1.0, 0.86, 1.0)}, t=0.42 * total, rate=ease_in_out_sine)
        self.go({big: 0.7}, t=rest / 2, rate=ease_in_out_sine)
        self.go({big: 0.0}, t=rest / 2, rate=ease_in_out_sine)
        self.go({p.level: float(g(4)) - 0.04, touch_2.op: win(0.0, 0.0, 0.2), card.op: win(1.0, 0.1, 0.35)}, t=0.46 * total, rate=ease_in_out_sine)
        self.finish_beat()

    # ================================================================ the hiker again

    OPT_Y = (-1.95, -2.60, -3.25)

    def b_hiker_ask(self):
        s = self.slope
        self.beat("hiker_ask")
        self.until_phrase("Վերադառնանք ճամփորդին")
        for t, v in s.move(-2.45, 0.98, 6.7).items():
            t.set_value(v)
        self.opts = self.options((W["always"], W["same_speed_1"], W["rests_1"]), self.OPT_Y, 24, x=-6.2, r=0.20)
        self.wipe(on(self.ground, *self.opts), t=0.9)
        self.until_phrase("Չափենք նրա հեռավորությունը")
        card = self.new(bracket(TASK[0], TASK[1], 3.45))
        what = self.new(col(label(W["distance"], 25), 3.10))
        self.way.k.u.set_value(0.0)
        name = self.new(tex("L", 40), place=s.spot(0.44, 0.60))
        self.go(on(card, what, self.way), {self.way.k.u: 1.0}, {name.op: win(1.0, 0.7, 1.0)}, t=1.6, rate=ease_in_out_sine)
        self.until_phrase("Առաջին օրն ութին")
        x1, x2 = COL + 2.62, COL + 3.85
        times = self.new(tex("8{:}00", 32, MUTED).move_to([x1, 2.52, 0]), tex("18{:}00", 32, MUTED).move_to([x2, 2.52, 0]))
        rows = [self.new(left_at(row(label(W[k], 25), tex(n, 36), buff=0.18), COL, y)) for k, n, y in (("day_1", "s_1", 1.90), ("day_2", "s_2", 1.25))]
        cells = [[self.new(tex(v, 40).move_to([x, y, 0])) for v, x in zip(vs, (x1, x2))] for vs, y in ((("0", "L"), 1.90), (("L", "0"), 1.25))]
        self.go(on(times, rows[0], cells[0][0]), t=0.5)
        self.until_phrase("վեցին՝ ամբողջ արահետը")
        self.go(on(cells[0][1]), t=0.4)
        self.until_phrase("երկրորդ օրը՝ հակառակը")
        self.go(on(rows[1], *cells[1]), t=0.5)
        both = self.new(col(label(W["both_cont"], 24, MUTED), 0.62))
        self.go(on(both), t=0.4)
        self.until_phrase("մեկ ֆունկցիա է պետք")
        head = self.new(col(label(W["one_function"], 28), -0.18))
        mark = self.new(left_at(tex("?", 42), COL + 2.75, -0.18))
        self.go(on(head, mark), t=0.5)
        self.until_phrase("ի՞նչ նշան")
        signs = self.new(col(label(W["sign"], 26), -1.05), left_at(tex(r"8{:}00\ \ ?", 38), COL + 1.35, -1.05), left_at(tex(r"18{:}00\ \ ?", 38), COL + 2.95, -1.05))
        self.go(on(signs), t=0.5)
        self.until_phrase("Դադար տվեք")
        sign = self.stop(W["think"])
        self.task = (card, what, times, rows, cells, both, head, mark, signs, sign, name)

    def b_hiker_answer(self):
        s = self.slope
        card, what, times, rows, cells, both, head, mark, signs, sign, name = self.task
        self.beat("hiker_answer")
        self.until_phrase("Տարբերությունը։")
        d = self.new(col(tex("d(t)=s_1(t)-s_2(t)", 40), -0.18))
        cont = self.new(col(row(tex("d", 34, MUTED), label(W["cont"], 23, MUTED), buff=0.12), -0.72))
        self.go(off(head, mark, signs, sign, card), {d.op: win(1.0, 0.4, 1.0), cont.op: win(1.0, 0.6, 1.0)}, t=0.7)
        self.until_phrase("ութին այն բացասական է")
        low = self.new(col(tex("d(8)=0-L<0", 40, BLUE), -1.38))
        self.go(on(low), t=0.5)
        self.until_phrase("վեցին՝ դրական")
        up = self.new(col(tex("d(18)=L-0>0", 40, ORANGE), -2.05))
        self.go(on(up), t=0.5)
        self.until_phrase("պահի զրո է")
        zero = self.new(col(tex(r"d(t_0)=0\ \Rightarrow\ s_1(t_0)=s_2(t_0)", 37), -2.85))
        self.go(on(zero), t=0.5)
        self.until_phrase("միշտ, ինչպես էլ")
        yes = self.new(check_at(self.opts[0].get_right()[0] + 0.40, self.OPT_Y[0]))
        no = self.new(*[cross_at(o.get_right()[0] + 0.40, y, 0.14) for o, y in zip(self.opts[1:], self.OPT_Y[1:])])
        self.go(on(yes, no), t=0.5)
        self.until_phrase("Պատկերացրեք")
        q = Plot(DAYS)
        axis = self.new(path_mob(np.vstack([strokes([[DAYS[0], DAYS[2]]], [[DAYS[1] + 0.2, DAYS[2]]]), strokes([[DAYS[0], DAYS[2]]], [[DAYS[0], DAYS[3] + 0.2]])]), MUTED, 2.6),
                        tex("8{:}00", 28, MUTED).move_to([DAYS[0], DAYS[2] - 0.32, 0]), tex("18{:}00", 28, MUTED).move_to([DAYS[1] - 0.1, DAYS[2] - 0.32, 0]),
                        tex("0", 30, MUTED).move_to([DAYS[0] - 0.28, DAYS[2] + 0.05, 0]), tex("L", 30, MUTED).move_to([DAYS[0] - 0.28, DAYS[3], 0]))
        self.clock.set_value(8.0)
        lines_ = [day_graph(q, DAY_1, self.clock), day_graph(q, DAY_2, self.clock, dashed=True)]
        gap = gap_arrow(q, DAY_1, DAY_2, self.clock)
        days = self.new(label(W["day_1"], 23).move_to([float(q.X(10.2)), float(q.Y(0.14)), 0]), label(W["day_2"], 23).move_to([float(q.X(10.9)), float(q.Y(0.98)), 0]))
        gone = (what, times, *rows, *[c for r in cells for c in r], both, *self.opts, yes, no, name, self.way)
        keep = {m.op: 1.0 for m in (d, cont, low, up, zero)}
        self.go({m.op: win(0.0, 0.0, 0.35) for m in gone}, keep, {k: win(v, 0.2, 0.9, ease_in_out_sine) for k, v in s.move(-2.05, 1.62, 5.35).items()},
                {m.op: win(1.0, 0.6, 1.0) for m in (axis, self.walk_1, self.walk_2, self.dial, gap, days, *lines_)}, t=1.6)
        self.until_phrase("մեկը բարձրանում է")
        self.run_to("անպայման կհանդիպեն", {self.clock: MEET}, rate=ease_in_out_sine, lead=-0.6)
        at_noon = q.guide(MEET, 0.55)
        at_time = self.new(tex("11{:}30", 28).move_to([float(q.X(MEET)), DAYS[2] - 0.32, 0]))
        spark = s.spark(0.6)
        here = self.new(col(row(label(W["here"], 26), tex("11{:}30", 40)), 1.10))
        self.go(on(spark, here, at_noon, at_time), t=0.4)
        self.go({spark.k.big: 1.0, gap.k.big: 1.0}, t=0.45, rate=ease_in_out_sine)
        self.go({spark.k.big: 0.0, gap.k.big: 0.0}, t=0.45, rate=ease_in_out_sine)
        self.finish_beat()

    # ================================================================ the final task

    def b_task_ask(self):
        self.beat("task_ask")
        self.until_phrase("Վերջին խնդիրը")
        card = self.new(bracket(TASK[0], TASK[1], 2.90))
        head = self.new(left_at(label(W["last"], 34), -6.2, 3.05))
        self.wipe(on(head, card), t=0.8)
        self.until_phrase("կոսինուս իքսը")
        law = self.new(tex(r"\cos x=x", 72).move_to([-2.45, 1.50, 0]))
        unit = self.new(words(W["radians"], 24, MUTED).move_to([-2.45, 0.68, 0]))
        self.go(on(law), {unit.op: win(1.0, 0.5, 1.0)}, t=0.7)
        self.until_phrase("Կոսինուսն անընդհատ է")
        cont = self.new(col(lines(W["cos_cont"], 25), 2.25))
        self.go(on(cont), t=0.5)
        self.until_phrase("տվյալներն էկրանին են")
        facts = [self.new(col(tex(t, 42), y, dx=0.1)) for t, y in ((r"\cos0=1", 1.12), (r"\cos\tfrac12>0{,}8", 0.32), (r"\cos1<0{,}6", -0.50))]
        self.go({m.op: win(1.0, 0.25 * i, 0.25 * i + 0.5) for i, m in enumerate(facts)}, t=0.9)
        self.until_phrase("Զրոյից մեկ հատվածի")
        x0, x1, y = -5.4, 0.5, -0.80
        mid = 0.5 * (x0 + x1)
        line = self.new(path_mob(np.vstack([strokes([[x0, y]], [[x1, y]]), strokes([[v, y - 0.12] for v in (x0, mid, x1)], [[v, y + 0.12] for v in (x0, mid, x1)])]), INK, 4.0),
                        tex("0", 36).move_to([x0, y - 0.42, 0]), tex(r"\tfrac12", 46).move_to([mid, y - 0.52, 0]), tex("1", 36).move_to([x1, y - 0.42, 0]))
        self.go(on(line), t=0.5)
        self.until_phrase("ո՞ր կեսում")
        marks = [self.new(tex("?", 44).move_to([0.5 * (a + b), y + 0.42, 0])) for a, b in ((x0, mid), (mid, x1))]
        ask = self.new(lines(W["which_half"], 28).move_to([mid, -2.25, 0]))
        self.go(on(*marks, ask), t=0.6)
        self.until_phrase("Դադար տվեք")
        sign = self.stop(W["decide"])
        self.task = (card, head, law, unit, cont, facts, line, marks, ask, sign, (mid, x1, y))

    def b_task_answer(self):
        card, head, law, unit, cont, facts, line, marks, ask, sign, (mid, x1, y) = self.task
        self.beat("task_answer")
        self.until_phrase("Աջ կեսում։")
        lit = self.new(path_mob(strokes([[mid, y]], [[x1, y]]), INK, 13.0), check_at(0.5 * (mid + x1), y + 0.45))
        self.go(off(*marks, sign), on(lit), t=0.5)
        self.until_phrase("կոսինուս իքս հանած")                                # the lit half stays a moment
        p = Plot(COSINE)
        one, two = p.curve(lambda x, v: np.cos(x), INK, 6.0, 0.25), p.curve(lambda x, v: x, INK, 4.0, 0.1)
        frame_ = self.new(path_mob(np.vstack([strokes([[COSINE[0] - 0.1, COSINE[2]]], [[COSINE[1] + 0.2, COSINE[2]]]), strokes([[COSINE[0], COSINE[2] - 0.1]], [[COSINE[0], COSINE[3] + 0.15]]),
                                              strokes([[float(p.X(v)), COSINE[2] - 0.09] for v in (0.5, 1)], [[float(p.X(v)), COSINE[2] + 0.09] for v in (0.5, 1)])]), MUTED, 2.6),
                          *[tex(t, 34 if v != 0.5 else 44, MUTED).move_to([float(p.X(v)), COSINE[2] - 0.46, 0]) for v, t in ((0, "0"), (0.5, r"\tfrac12"), (1, "1"))],
                          tex("1", 34, MUTED).move_to([COSINE[0] - 0.32, float(p.Y(1)), 0]))
        names = self.new(tex(r"\cos x", 38).move_to([float(p.X(0.40)), float(p.Y(0.92)) + 0.42, 0]), tex("x", 38).move_to([float(p.X(0.36)) + 0.1, float(p.Y(0.36)) - 0.42, 0]))
        fun = self.new(col(tex(r"f(x)=\cos x-x", 42), 3.05))
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (card, head, law, unit, cont, *facts, line, ask, lit)}, {fun.op: win(1.0, 0.4, 1.0), frame_.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.go(self.draw_in(one), self.draw_in(two), {names.op: win(1.0, 0.6, 1.0)}, t=1.1)
        self.until_phrase("Ձախ ծայրում և")
        v0 = self.new(col(tex(r"f(0)=1-0>0", 37, ORANGE), 2.32))
        v1 = self.new(col(tex(r"f(\tfrac12)>0{,}8-\tfrac12=0{,}3", 37, ORANGE), 1.66))
        v2 = self.new(col(tex(r"f(1)<0{,}6-1=-0{,}4", 37, BLUE), 1.00))
        self.go(on(v0), t=0.4)
        self.until_phrase("միջնակետում պլյուս է")
        self.go(on(v1), t=0.4)
        self.until_phrase("աջ ծայրում՝ մինուս")
        self.go(on(v2), t=0.4)
        self.until_phrase("Ուրեմն նշանները")
        at = ValueTracker(0.5)
        gap = gap_arrow(p, np.cos, lambda x: x, at)
        part = p.seg(lambda v: ((0.5, 0.0), (1.0, 0.0)), INK, 11.0, 0.0)
        self.go(on(gap, part), t=0.5)
        self.until_phrase("տարբեր են աջ կեսի")
        self.go({at: 1.0}, t=2.0, rate=ease_in_out_sine)
        self.until_phrase("Ձախը գայթակղիչ է")
        a, b = COL + 0.35, COL + 4.10
        m = 0.5 * (a + b)
        cases = []
        for y_, sg, half, text in ((-1.05, (-1, 1, 1), (a, m), "ours"), (-2.50, (1, 1, -1), (m, b), "this")):
            cases.append((self.new(left_at(label(W[text], 25), COL, y_ + 0.60)),
                          self.new(path_mob(strokes([[a, y_]], [[b, y_]]), INK, 3.6), path_mob(strokes([[half[0], y_]], [[half[1], y_]]), INK, 13.0), badge(sg[1], m, y_, 0.21), badge(sg[2], b, y_, 0.21)),
                          self.new(badge(sg[0], a, y_, 0.21))))
        half_name = self.new(tex(r"\tfrac12", 38, MUTED).move_to([m, y_ - 0.50, 0]))
        self.go(on(*cases[0]), t=0.5)
        self.go(on(*cases[1], half_name), t=0.6)
        self.until_phrase("ձախ ծայրում մինուս էր")
        self.go(*self.swell(cases[0][2], cases[1][2], s=1.45), t=1.0)
        self.finish_beat()

    # ================================================================ takeaway and the open question

    def b_takeaway(self):
        x = -4.95                                                                 # lines of size 30, never shrunk: 20 on the last frame
        self.beat("takeaway")
        self.until_phrase("Ամփոփենք")
        card = self.new(frame(-5.35, 5.35, -3.05, 3.40, MUTED))
        items = [(1, "take_1", 2.68), (2, "take_2", 0.98), (3, "take_3", -0.76), (4, "take_4", -2.26)]
        blocks = [self.new(plate(n, x + 0.23, y, MUTED, 0.25, 34), left_at(lines(W[k], 30, step=0.60), x + 0.75, y)) for n, k, y in items]
        self.wipe(on(card), t=0.6)
        self.until_phrase("Անընդհատությունն ու")
        self.go(on(blocks[0]), t=0.6)
        self.until_phrase("կիսումը բռնում է այն")
        self.go(on(blocks[1]), t=0.5)
        self.go(on(blocks[2]), t=0.6)
        self.until_phrase("երբ պետք է ապացուցել")
        self.go(on(blocks[3]), t=0.6)
        self.until_phrase("երկու բան հանդիպում են")
        self.go(*self.swell(blocks[3], s=1.05), t=0.9)
        self.finish_beat()
        self.takeaway = (card, *blocks)

    def b_closing(self):
        self.beat("closing")
        self.until_phrase("Մի հարց տանը մտածելու համար")
        s, middle, to = 0.67, np.array([0.0, 0.175, 0]), np.array([-3.24, 0.10, 0])            # the card stays, small, until the last frame
        self.play(*[m.animate.scale(s, about_point=middle).shift(to - middle) for m in self.takeaway], run_time=1.2)
        x = 0.72
        home = self.new(left_at(fit(lines(W["home"], 27), 3.3), x, 3.05))
        self.go(on(home), t=0.5)
        self.until_phrase("Ենթադրենք՝ հասարակածի")
        ball, belt, two = globe(3.70, 1.15, 1.25)
        self.go(on(ball), t=0.5)
        self.until_phrase("ջերմաստիճանն անընդհատ")
        warm = self.new(left_at(lines(W["warm"], 24, MUTED), x, -0.72))
        self.go(on(belt, warm), t=0.6)
        self.until_phrase("տրամագծորեն հակադիր")
        ask = left_at(fit(lines(W["home_q"], 24.5), 6.1), x, -1.98)
        why = self.new(left_at(label(W["home_why"], 32), x, -2.85))
        ask = self.new(ask)
        self.go(on(two, ask), t=0.6)
        self.until_phrase("Ինչո՞ւ։")
        say = self.new(left_at(fit(label(W["comments"], 22, MUTED), 6.0), x, -3.42))
        self.go(on(why), t=0.5)
        self.go(on(say), t=0.4)
        self.finish_beat()


class Runner:
    """The two ends of the segments on the axis on their way to c."""

    def __init__(self, plot):
        self.u = ValueTracker(0.0)
        xs = np.linspace(0, 1, 7)
        low, up = np.array(SEG[:7]).T
        low[-1], up[-1] = C - 0.031, C + 0.031                                 # they stop at the ring: its middle stays open
        way = lambda ends: (lambda v: (float(np.interp(self.u.get_value(), xs, ends)), 0.0))
        self.low = plot.dot(way(low), BLUE, 0.095, glow=0.0, watch=(self.u,))
        self.up = plot.dot(way(up), ORANGE, 0.095, glow=0.0, watch=(self.u,))
