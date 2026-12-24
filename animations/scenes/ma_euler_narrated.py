"""The walk that always ends on the circle: Euler's formula from the series, for students who work along (script:
math_analysis/active_videos/euler/PLAN.md, version 2; narration/ma_euler.hy.json, 22 beats, five stops).

e^10 as a path to the right; i turns every step to the left; how far from 0 does the path of e^(10i) end (stop)? It runs out to 2056 and comes
back to the unit circle; four steps for phi = 1 (stop); phi grows, the line breathes, its end slides along the circle; horizontal and vertical
steps are the series of cos and sin; "so the exponents are equal" (stop); multiplying adds angles; 3/5 + 4/5 i at the double angle (stop);
distance and angle; (1 + i)^10 (stop); takeaway; i^i for the comments.

Steps (from animations/; the heavy ones run on the cloud bench, not on the laptop):
    python tools/non_essential/check_anchors.py scenes/ma_euler_narrated.py narration/ma_euler.hy.json
    python tools/non_essential/draft_narration.py narration/ma_euler.hy.json
    NARRATION_DRAFT=1 python tools/non_essential/layout_check.py scenes/ma_euler_narrated.py MaEulerNarrated
    NARRATION_DRAFT=1 MA_FROM=breathe MA_TO=breathe python tools/render_check.py scenes/ma_euler_narrated.py MaEulerNarrated
MA_FROM / MA_TO show only those beats (without sound); the beats before them run with skipped animations, so every beat finds the picture
it needs. About 8:35 of video. The drawing layer is ma_euler_stage.py on top of ma_radius_stage.py.
"""
import math
import os
import sys
from pathlib import Path

import numpy as np
from manim import ValueTracker, smooth, squish_rate_func

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_euler_stage import Decades, EulerBase, Sheet, along, glass, number, powers, soft_scale  # noqa: E402
from ma_radius_stage import (  # noqa: E402
    BLUE, INK, MUTED, ORANGE, RED, TAU, Field, Shown, VGroup, around, arrow, bracket, check_at, corners, cross_at, ease_in_out_sine, fit, frame, label, left_at,
    linear, lines, off, on, parts, path_mob, plate, strokes, tex, win, words,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": "Ո՞ւր է տանում այս ճանապարհը",
    "real": "իրական մաս", "imaginary": "կեղծ մաս",
    "way": "ճանապարհի երկարությունը", "distance": "հեռավորությունը զրոյից", "distance_end": "վերջի հեռավորությունը զրոյից", "end": "ճանապարհի վերջը",
    "after_n": "$S_n$-ը $n$ քայլից հետո հասած կետն է",
    "their_sum": "դրանց գումարը՝", "definition": "Սահմանում", "converges": "շարքը բացարձակ զուգամիտում է",
    "left": "դեպի ձախ", "every_left": "ամեն քայլից հետո՝ ձախ", "sizes": "քայլերի երկարությունները",
    # the stops
    "choose": "Դադար տվեք և ընտրեք", "find": "Դադար տվեք և գտեք", "solve": "Դադար տվեք և լուծեք",
    "ten_q": ("Զրոյից որքա՞ն հեռու է", "ճանապարհի վերջը"),
    "ten_options": ("հազարներով", "գրեթե զրոյում", "$1$ հեռավորության վրա"),
    "why_one": "Ինչո՞ւ $1$",
    "far": "ամենահեռու գագաթը",
    "taylor": ("Թեյլորի շարքեր՝", "ցանկացած իրական $\\varphi$-ի համար"),
    "euler": "Էյլերի բանաձևը", "radians": "$\\varphi$-ն ռադիաններով է",
    # the friend's three sentences
    "so": "ուրեմն", "said_3": "Ուրեմն ցուցիչները հավասար են",
    "slip_q": ("Ո՞ր նախադասությունից", "է սկսվում սխալը,", "և ինչո՞ւ"),
    "real_exponents": "իրական ցուցիչների դեպքում",
    "grouping": ("Շարքերը բացարձակ զուգամետ են,", "անդամները կարելի է խմբավորել"),
    "period": "պարբերությունը՝ $2\\pi i$",
    "polar": "բևեռային ներկայացում",
    "last": "Վերջին խնդիրը", "angle": "անկյունը",
    # takeaway and closing
    "take_1": "Գումարին մոտենում ենք քայլ առ քայլ", "take_2": "Միավոր շրջանագծի կետը, որի անկյունը $\\varphi$ է",
    "take_3": ("Հեռավորությունները բազմապատկվում են,", "անկյունները՝ գումարվում"), "take_4": "Անկյունը՝ լրիվ պտույտների ճշտությամբ",
    "in_radians": "ռադիաններով",
    "home": "Մի հարց տանը մտածելու համար", "every_w": ("Վերցրեք բոլոր $w$ թվերը,", "որոնց համար $e^w=i$"),
    "is_real": "Իրակա՞ն է", "is_one": "Մե՞կն է", "comments": "Պատասխանը գրեք մեկնաբանություններում",
}

BEATS = ["hook", "line", "define", "turn", "ten_ask", "ten_walk", "ten_answer", "one_ask", "one_answer", "breathe", "split", "euler", "slip_ask",
         "slip_answer", "multiply", "double_ask", "double_answer", "polar", "task_ask", "task_answer", "takeaway", "closing"]
THINK = {"ten_ask": 6, "one_ask": 7, "slip_ask": 8, "double_ask": 8, "task_ask": 8}            # seconds, PLAN.md

# ---------------------------------------------------------------- numbers (math_analysis/active_videos/euler/check_numbers.py proves them)
PI, E10 = math.pi, math.exp(10)
S10 = along(10, 10)[0]
FAR_PI = along(PI, 3)[0]                                                       # the farthest corner for phi = pi
PHI_P = math.atan2(4, 3)                                                      # the angle of 3/5 + 4/5 i
assert round(abs(S10)) == 2056 and round(abs(FAR_PI), 2) == 5.04 and f"{E10:.2f}" == "22026.47"
assert abs(along(1, 4)[0] - (1 / 2 + 5j / 6)) < 1e-12 and round(abs(along(1, 6)[0]), 4) == 1.0009
assert abs(along(10, 34)[0] - np.exp(10j)) < 1e-4 and abs(np.exp(2j * PHI_P) - (-7 + 24j) / 25) < 1e-12
assert (round(math.cos(1), 3), round(math.sin(1), 3)) == (0.540, 0.841) and (round(math.cos(10), 3), round(math.sin(10), 3)) == (-0.839, -0.544)

# ---------------------------------------------------------------- places
BOX = (-6.75, 1.85, -3.55, 3.55)                                              # the window of the plane, the whole height
LOW = (-6.75, 1.85, -3.40, 2.45)                                              # and below the title
MID = dict(ox=-2.45, oy=0.0, box=BOX)
ONE = 2.7                                                                     # units of the picture for 1, when the circle is the subject
NEAR = 3.3                                                                    # after the zoom of `ten_answer`
WIDE = NEAR / 2000                                                            # before it: "two thousand times"
COL = 2.30                                                                    # left edge of the right column
CARD = (2.05, -2.80, 2.60)                                                    # the bracket beside every task: x, low, high
OPTION_Y = (0.62, -0.18, -0.98)


def reach(n):
    """How far the walk for 10i has come in one of the two directions, up to step n."""
    z = [along(10, q)[0] for q in [*range(int(n) + 1), n]]
    return max(max(abs(q.real), abs(q.imag)) for q in z)


TO_RIGHT = soft_scale(lambda n: along(10, n, 0)[1] + 1.7, 10.6)               # the number line: the whole way always fits
ROOM = [3.39, 3.39, 3.30, 3.15, 2.80, 2.40, 2.10, 2.40, 2.90, 3.30, 3.55]         # how far from 0 the power number t may lie on the screen, t = 0, 1, ..., 10
TO_POWERS = soft_scale(lambda t: 2 ** (max(t, 1) / 2) / float(np.interp(t, range(11), ROOM)), 1.0, count=10)
TO_TEN = soft_scale(lambda n: max(1.0, reach(min(n, 12))) + 0.1, WIDE * (S10.real + 0.1), count=14)


def col(mob, y, dx=0.0, width=4.45):
    """Into the right column, its left edge on the edge of the column, never wider than the column."""
    return left_at(fit(mob, width - dx), COL + dx, y)


class MaEulerNarrated(EulerBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_euler"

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
        """The plane, the walk and the circle; invisible in the scene until they are needed."""
        s = self.sheet = Sheet(-2.45, -0.45, 1.7, LOW)
        self.axes_, self.grid, self.ring, self.decades = s.axes(), s.grid(), s.ring(), Decades(s)
        self.path = s.walk()
        phi = self.path.k.phi.get_value
        self.end_ = s.end(phi)
        self.trace = s.arc(width=6.0, glow=0.40)                              # where the end has been
        self.angle = s.arc(scr=0.62)
        self.angle_2 = s.arc(scr=0.62)
        self.ray = s.seg(lambda v: ((0, 0), (np.cos(phi()), np.sin(phi()))), INK, 3.6, 0.3, watch=(self.path.k.phi,))
        self.legs = [s.seg(lambda v: ((0, 0), (np.cos(phi()), 0)), BLUE, 6.0, 0.4, watch=(self.path.k.phi,)),
                     s.seg(lambda v: ((np.cos(phi()), 0), (np.cos(phi()), np.sin(phi()))), ORANGE, 6.0, 0.4, watch=(self.path.k.phi,))]
        # the number line of the second beat: a sheet of its own, with the vertical direction left empty
        n = self.line = Sheet(-6.30, -1.35, 1.0, (-6.60, 6.35, -2.0, -0.7))
        self.line_axis = Shown(path_mob(arrow([-6.62, -1.35], [6.62, -1.35], 0.14), MUTED, 2.4))
        self.line_numbers = Decades(n, range(5), vertical=False)
        self.right = n.walk(phi=10.0, turn=0.0, width=6.0)
        self.line_end = n.dot(lambda v: (E10, 0), INK, 0.10, glow=1.0)
        self.layers(self.grid, self.axes_, self.decades, self.ring, self.trace, self.angle, self.angle_2, *self.legs, self.ray, self.path, self.end_,
                    self.line_axis, self.line_numbers, self.right, self.line_end)
        self.allow_overlap(self.decades, self.line_numbers)                   # steps and circle pass over the small numbers of the axes

    @property
    def plane(self):
        return self.axes_, self.grid, self.decades

    def set(self, thing, **values):
        """Knobs jump to values (only while the thing is invisible or nothing is seen of it)."""
        for name, value in values.items():
            getattr(thing.k, name).set_value(value)

    # ================================================================ the question

    def b_hook(self):
        title = self.new(label(W["title"], 38).move_to([0, 3.25, 0]))
        title.op.set_value(1.0)                                               # something is there from the first frame
        title.follow()
        self.add(title)
        self.beat("hook")
        ten = self.new(tex(r"e^{10}\approx22\,026{,}47", 84).move_to([0, 1.25, 0]))
        self.go(on(ten), t=0.8)
        self.until_phrase("ցուցիչը բազմապատկենք")
        whole = tex(r"e^{10i}=\ ?", 104).move_to([0, -0.65, 0])
        g = whole[0]
        base, letter, ask = self.new(VGroup(*g[:3])), VGroup(g[3]), self.new(VGroup(*g[4:]))
        x, y = letter.get_center()[:2]
        fall = ValueTracker(0.9)                                              # how far the letter still has to come down
        letter = self.new(letter, place=lambda: (x, y + fall.get_value()))
        self.go(on(base), t=0.6)
        self.go(on(letter), {fall: 0.0}, t=0.9, rate=ease_in_out_sine)
        self.go(on(ask), t=0.4)
        self.until_phrase("որի քառակուսին")
        square = self.new(tex("i^2=-1", 56, MUTED).move_to([0, -2.35, 0]))
        self.go(on(square), t=0.6)
        self.until_phrase("Ի՞նչ իմաստ")
        self.go(*self.swell(ask, s=1.2), t=1.0)
        self.until_phrase("և կոմպլեքս հարթության", 0.5)
        small = [self.new(col(tex(r"e^{10}\approx22\,026{,}47", 46), 1.75)), self.new(col(tex(r"e^{10i}=\ ?", 62), 0.60)), self.new(col(tex("i^2=-1", 40, MUTED), -1.25))]
        names = self.new(label(W["real"], 24, MUTED).move_to([0.95, -0.95, 0]), left_at(label(W["imaginary"], 24, MUTED), -2.20, 2.20))
        self.wipe(on(*small, *self.plane, names), keep=(title,), t=1.1)
        self.until_phrase("ո՞ր կետն է")
        where = self.new(tex("?", 90).move_to([-4.6, 1.05, 0]))
        self.go(on(where), t=0.5)
        self.go(*self.swell(where, s=1.2), t=0.9)
        self.finish_beat()

    # ================================================================ e^10 as a path to the right

    def b_line(self):
        n, path = self.line, self.right
        self.beat("line")
        self.until_phrase("Իրական իքսի")
        series = self.new(tex(r"e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\dots", 58).move_to([-1.0, 2.60, 0]), tex(r"x\in\mathbb{R}", 46, MUTED).move_to([4.9, 2.60, 0]))
        self.wipe(on(series), t=0.9)
        self.until_phrase("Երբ իքսը տասն է")
        steps = path.k.n
        n.tie = lambda: TO_RIGHT(steps.get_value())
        ten = self.new(left_at(tex("x=10:", 46), -6.45, 1.10), left_at(tex(r"\frac{10^k}{k!},\ \ k=0,1,2,\dots", 42, BLUE), -4.65, 1.10))
        self.go(on(ten, self.line_axis, self.line_numbers), t=0.8)
        self.until_phrase("որպես քայլ դեպի աջ")
        far = self.new(label(W["way"], 24, MUTED).move_to([4.05, 1.45, 0]))
        length = number(lambda: along(10, steps.get_value(), 0)[1], 2.75, 0.80, 2, 48)
        self.set(path, spots=1.0)
        mids = [self.new(tex(s, 40, BLUE), place=n.spot(m, 0, 0.0, 0.40)) for s, m in (("1", 0.5), ("10", 6), ("50", 36))]
        self.go(on(path, far, length, mids[0]), {steps: 1.0}, t=1.0, rate=ease_in_out_sine)
        self.until_time(self.due("տասը, հիսուն", 0.7))
        self.go({steps: 2.0}, {mids[1].op: win(1.0, 0.4, 1.0)}, t=0.75, rate=ease_in_out_sine)
        self.go({steps: 3.0}, {mids[0].op: win(0.0, 0.0, 0.35), mids[2].op: win(1.0, 0.1, 0.5)}, t=0.75, rate=ease_in_out_sine)
        self.until_phrase("Սկզբում քայլերը")
        self.run_to("հետո ֆակտորիալը", {steps: 11.0}, {mids[1].op: win(0.0, 0.0, 0.15), mids[2].op: win(0.0, 0.25, 0.45)}, rate=linear)
        self.until_phrase("հետո ֆակտորիալը")
        long = self.new(tex(r"\approx2756", 38, BLUE), place=n.spot(along(10, 10, 0)[1], 0, 0.0, 0.46))
        marks = [self.new(*self.equal_marks((0, 0), upright=True), place=n.spot(along(10, q, 0)[1], 0)) for q in (9.5, 10.5)]
        self.go(on(long, *marks), t=0.6)
        self.wait(0.5)
        self.run_to("Կետերը, որոնց", {steps: 34.0}, {m.op: win(0.0, 0.25, 0.6) for m in (long, *marks)}, rate=linear)
        self.until_phrase("Կետերը, որոնց")
        name = self.new(words(W["after_n"], 25).move_to([-3.75, 0.05, 0]))
        self.go(on(name), t=0.6)
        self.until_phrase("ձգտում են մեր թվին")
        self.go({path.k.tip: 0.0}, on(self.line_end), self.ripple(n.at(E10, 0)), t=0.7)
        limit = self.new(tex(r"S_n\to e^{10}\approx22\,026{,}47", 46).move_to([3.95, 0.05, 0]))
        self.go(on(limit), t=0.6)
        self.until_phrase("ճանապարհի վերջ")
        end = self.new(label(W["end"], 28).move_to([4.55, -2.30, 0]))
        self.go(on(end), {self.line_end.k.big: 1.0}, t=0.6)
        self.go({self.line_end.k.big: 0.0}, t=0.6)
        self.finish_beat()

    @staticmethod
    def equal_marks(*mids, upright):
        """Two short strokes across the middle of each segment: these segments have the same length."""
        out = []
        for (x, y) in mids:
            d = [(x + e, y - 0.13, x + e, y + 0.13) if upright else (x - 0.13, y + e, x + 0.13, y + e) for e in (-0.05, 0.05)]
            out.append(path_mob(strokes([w[:2] for w in d], [w[2:] for w in d]), INK, 3.4))
        return out

    def b_define(self):
        self.beat("define")
        self.until_phrase("Նույն շարքը", 0.0)
        core = tex(r"e^z=1+z+\frac{z^2}{2!}+\frac{z^3}{3!}+\dots,\quad z\in\mathbb{C}", 60).move_to([0, 0.15, 0])
        size = self.new(tex(r"\left|\frac{z^k}{k!}\right|=\frac{|z|^k}{k!},", 50).move_to([-3.6, 2.45, 0]))
        total = self.new(label(W["their_sum"], 28).move_to([0.55, 2.45, 0]), tex("e^{|z|}", 54).move_to([2.75, 2.50, 0]))
        said = self.new(label(W["converges"], 26, MUTED).move_to([0, 1.45, 0]))
        self.wipe(on(size), t=0.9)
        self.until_phrase("բացարձակ զուգամիտում է")
        self.go(on(total), t=0.6)
        self.go(on(said), t=0.6)
        self.until_phrase("և նրա գումարը")
        series = self.new(core)
        self.go(on(series), t=0.8)
        self.until_phrase("որպես աստիճանի սահմանում")
        edge = self.new(around(core, 0.30), label(W["definition"], 26, MUTED).move_to([0, -1.12, 0]))
        self.go(on(edge), t=0.7)
        self.until_phrase("ոչ բոլոր քայլերն են")
        small = Sheet(-0.95, -2.95, 1.75, (-6.75, 6.75, -3.6, -1.5))
        axis = self.new(path_mob(arrow([-3.4, -2.95], [3.4, -2.95], 0.14), MUTED, 2.4))
        one = small.vector(BLUE)
        self.go(on(axis, one), t=0.4)
        ask = self.new(tex("?", 56).move_to([1.35, -1.95, 0]))
        self.go({one.k.th: 0.42}, {ask.op: win(1.0, 0.5, 1.0)}, t=1.1, rate=ease_in_out_sine)
        self.finish_beat()

    # ================================================================ i turns to the left

    def b_turn(self):
        s = self.sheet
        self.beat("turn")
        self.sheet.jump(u=ONE, **MID)
        v = s.vector()
        self.wipe(on(*self.plane, v), t=0.8)
        x = COL + 0.1
        rows = [self.new(left_at(tex(q, 48), x, 2.75 - 0.72 * k)) for k, q in enumerate((r"1\cdot i=i", r"i\cdot i=-1", r"-1\cdot i=-i", r"-i\cdot i=1"))]
        for k, at in enumerate((self.due("Ստանում ենք ի"), self.due("մինուս մեկ, մինուս"), self.due("մինուս ի և"), self.due("վերջապես նորից մեկ"))):
            self.until_time(at)
            self.go({v.k.th: k + 1.0}, {rows[k].op: win(1.0, 0.5, 1.0)}, t=0.95 if k in (0, 3) else 0.8, rate=ease_in_out_sine)
        self.until_phrase("Ամեն բազմապատկում")
        self.set(v, th=0.0)
        old, new = s.vector(MUTED, 5.0, th=0.32), s.vector(INK, 6.0, th=0.32)
        self.go(off(v), on(new), t=0.6)
        self.until_phrase("սլաքը պտտում է")
        old.op.set_value(1.0)
        old.follow()
        self.add(old)
        self.go({new.k.th: 1.32}, t=1.1, rate=ease_in_out_sine)
        a = 0.32 * TAU / 4
        c, u1, u2 = s.at(0, 0), 0.34 * np.array([np.cos(a), np.sin(a)]), 0.34 * np.array([-np.sin(a), np.cos(a)])
        square = self.new(path_mob(corners([c + u1, c + u1 + u2, c + u2]), INK, 3.0))
        law = self.new(left_at(tex(r"i\cdot(a+bi)=-b+ai", 44), x, -0.45), left_at(label(W["left"], 25, MUTED), x, -1.0))
        self.go(on(square, law), t=0.6)
        point = self.new(left_at(tex(r"(a;\,b)=a+bi", 38, MUTED), x, -1.65))
        self.go(on(point), t=0.5)
        self.until_phrase("երկարությունը չի փոխում")
        same = self.new(left_at(tex(r"|i\cdot z|=|z|", 48), x, -2.50))
        self.go(on(same), t=0.6)
        self.finish_beat()

    # ================================================================ stop 1

    def option(self, i, y, color=INK, size=28):
        text = words(W["ten_options"][i], size, color)
        return self.new(plate(i + 1, COL + 0.4, y, color), left_at(fit(text, 3.50 if color == INK and size == 28 else 3.15), COL + 0.88, y))

    def b_ten_ask(self):
        self.beat("ten_ask")
        x = -6.45
        law = self.new(left_at(tex(r"\left|\frac{(10i)^k}{k!}\right|=\frac{10^k}{k!}", 50), x, 2.55))
        self.wipe(on(law), t=0.8)
        self.until_phrase("քայլերի երկարությունները")
        row = self.new(left_at(label(W["sizes"], 25, MUTED), x, 1.45), left_at(tex(r"1;\quad10;\quad50;\quad\dots", 48), x, 0.85))
        self.go(on(row), t=0.6)
        self.until_phrase("թեքվում ենք ձախ")
        rule = self.new(left_at(tex(r"\frac{(10i)^{k+1}}{(k+1)!}=i\cdot\frac{10}{k+1}\cdot\frac{(10i)^k}{k!}", 44), x, -0.55))
        a, b, c = [-6.2, -3.0], [-4.85, -3.0], [-4.85, -1.85]
        turn = self.new(path_mob(arrow(a, b, 0.2), BLUE, 6.0), path_mob(arrow(b, c, 0.2), ORANGE, 6.0), left_at(label(W["every_left"], 28), -4.35, -2.45))
        self.go(on(turn), t=0.6)
        self.go(on(rule), t=0.6)
        self.until_phrase("Զրոյից որքա՞ն")
        card = self.new(bracket(*CARD))
        ask = self.new(left_at(fit(lines(W["ten_q"], 29), 4.25), COL + 0.1, 1.72))
        self.go(on(card, ask), t=0.6)
        opts = [self.option(i, y) for i, y in enumerate(OPTION_Y)]
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(opts[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ գրեթե")
        self.go(on(opts[1]), t=0.5)
        self.until_phrase("Երրորդ՝ մեկ")
        self.go(on(opts[2]), t=0.5)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["choose"])
        self.go(on(stop), t=0.5)
        self.think(THINK["ten_ask"])

    # ================================================================ the walk for 10i

    def b_ten_walk(self):
        s, path = self.sheet, self.path
        n = path.k.n
        self.beat("ten_walk")
        s.jump(u=ONE, **MID)
        s.tie = lambda: TO_TEN(min(n.get_value(), 12.0))
        self.set(path, phi=10.0, n=0.0, faint=0.30, keep=5.0, spots=1.0, tip=1.0)
        x = COL
        self.live = [self.new(col(label(W["way"], 25, MUTED), 2.90)), number(lambda: along(10, n.get_value())[1], x, 2.30, 2, 50),
                     self.new(col(label(W["distance"], 25, MUTED), 1.30)), number(lambda: abs(along(10, n.get_value())[0]), x, 0.70, 2, 50)]
        self.wipe(on(*self.plane, *self.live), {path.op: win(1.0, 0.5, 1.0)}, t=0.7)
        self.until_phrase("Մեկ աջ")
        self.go({n: 1.0}, t=0.75, rate=ease_in_out_sine)
        self.until_phrase("տասը վերև")
        self.go({n: 2.0}, t=0.85, rate=ease_in_out_sine)
        self.until_phrase("հիսուն ձախ")
        self.go({n: 3.0}, t=0.85, rate=ease_in_out_sine)
        self.until_phrase("և պատկերն արդեն")
        self.run_to("Տասներորդ քայլից հետո", {n: 9.0}, rate=linear, lead=0.5)
        self.go({n: 10.0}, t=0.9, rate=ease_in_out_sine)
        to = s.seg(lambda v: ((0, 0), (S10.real, S10.imag)), MUTED, 3.0, dashed=True)
        name = self.new(tex(r"|S_{10}|\approx2056", 42).move_to([0.15, 2.95, 0]))
        self.go(self.grow(to), t=0.8)
        self.go(on(name), t=0.5)
        self.until_phrase("մեկ շառավղով շրջանագիծն")
        dot = self.new(tex("|z|=1", 40).move_to([-3.30, -0.42, 0]))
        self.go(on(self.ring, dot), self.ripple(s.at(0, 0), INK, 0.9), t=1.0)
        self.go(self.ripple(s.at(0, 0), INK, 0.9), t=0.9)
        self.until_time(self.due("Բայց շուտով") - 0.9)
        self.go({n: 11.0}, off(to), t=0.9, rate=ease_in_out_sine)
        S9, S11 = along(10, 9)[0], along(10, 11)[0]
        a, b = s.at(S10.real, 0.5 * (S9.imag + S10.imag)), s.at(0.5 * (S10.real + S11.real), S10.imag)
        marks = self.new(*self.equal_marks(tuple(a), upright=False), *self.equal_marks(tuple(b), upright=True))
        self.go(on(marks), t=0.4)
        self.until_phrase("քայլերը կարճանում են")
        self.go({n: 20.0}, {name.op: win(0.0, 0.0, 0.12), dot.op: win(0.0, 0.25, 0.40), marks.op: win(0.0, 0.3, 0.5)}, t=max(3.0, self._beat_end - self.renderer.time), rate=linear)
        self.finish_beat()
        self.go({n: 22.0}, self.ripple(s.at(0, 0), INK, 0.9), t=1.0, rate=linear)

    def grow(self, seg, a=1.0):
        """Targets that draw a segment from its first end."""
        seg.k.u.set_value(0.0)
        return {seg.op: win(a, 0.0, 0.1), seg.k.u: 1.0}

    def b_ten_answer(self):
        s, path = self.sheet, self.path
        n = path.k.n
        self.beat("ten_answer")
        self.until_phrase("Մեծացնենք պատկերը")
        s.free()
        s.jump(u=WIDE)
        self.set(path, keep=6.0)
        self.run_to("հենց այս շրջանագծի վրա է", s.to(u=NEAR), {n: win(34.0, 0.50, 1.0, linear)}, rate=ease_in_out_sine)
        y3 = -2.35
        yes = self.option(2, y3, size=26)
        good = self.new(check_at(6.55, y3))
        name = self.new(tex(r"e^{10i}", 46), place=s.turned(1.0, 10.0, -0.72, -0.42))
        self.go(on(self.end_, yes, good, name), {path.k.tip: 0.0}, self.ripple(s.at(np.cos(10), np.sin(10))), t=0.7)
        self.end_.k.big.set_value(0.0)
        self.until_phrase("ընտրեց առաջինը")
        no = [(self.option(i, y, MUTED, 26), self.new(cross_at(6.55, y, 0.15, color=RED))) for i, y in ((0, -0.75), (1, -1.55))]
        self.go(on(*no[0]), t=0.6)
        self.until_phrase("ընտրեց երկրորդը")
        self.go(on(*no[1]), t=0.6)
        self.until_phrase("Ճանապարհը քսաներկու")
        length = self.new(left_at(tex(r"\approx22\,026{,}47", 52), COL, 2.30))
        self.go({self.live[1].op: win(0.0, 0.0, 0.4), length.op: win(1.0, 0.4, 1.0)}, t=0.6)
        self.go(*self.swell(length, s=1.10), t=0.9)
        self.until_phrase("իսկ վերջը զրոյից")
        exact = self.new(left_at(tex("1", 60), COL, 0.70))
        name = self.new(col(label(W["distance_end"], 25, MUTED), 1.30))
        self.go({self.live[2].op: win(0.0, 0.0, 0.4), self.live[3].op: win(0.0, 0.0, 0.4), exact.op: win(1.0, 0.4, 1.0), name.op: win(1.0, 0.4, 1.0)}, self.grow(self.ray), t=0.9)
        self.until_phrase("Ինչո՞ւ հենց մեկ")
        self.why = self.new(words(W["why_one"], 34).move_to([-5.75, 3.05, 0]))
        self.go(on(self.why), t=0.5)
        self.go(*self.swell(self.why, s=1.15), t=0.9)
        self.finish_beat()

    # ================================================================ stop 2: four steps for phi = 1

    def b_one_ask(self):
        s = self.sheet
        self.beat("one_ask")
        self.until_phrase("ավելի կարճ ճանապարհի")
        self.go({m.op: 0.0 for m in self.shown() if m not in (*self.plane, self.ring, self.why)}, s.to(u=ONE), {self.grid.k.half: 1.0}, t=1.0, rate=ease_in_out_sine)
        self.until_phrase("վերցնենք մեկ")
        x = COL + 0.1
        card = self.new(bracket(*CARD))
        law = self.new(left_at(fit(tex(r"e^{i}=1+i+\frac{i^2}{2!}+\frac{i^3}{3!}+\dots", 46), 4.3), x, 2.10))
        self.go(on(card, law), t=0.7)
        self.until_phrase("Քայլերի երկարություններն են")
        sizes = self.new(left_at(label(W["sizes"], 25, MUTED), x, 1.25), left_at(tex(r"1;\quad1;\quad\tfrac12;\quad\tfrac16", 54), x, 0.62))
        self.go(on(sizes), t=0.6)
        self.until_phrase("առաջին քայլը")
        path = self.path
        self.set(path, phi=1.0, n=0.0, faint=1.0, keep=99.0, tip=1.0, spots=1.0)
        rule = self.new(left_at(label(W["every_left"], 26), x, -0.22))
        self.go({path.op: win(1.0, 0.0, 0.1), path.k.n: 1.0}, t=0.8, rate=ease_in_out_sine)
        self.go(on(rule), t=0.5)
        self.until_phrase("Ո՞ր կետում")
        ask = self.new(left_at(tex(r"S_4=(\,?\,;\ ?\,)", 52), x, -1.12))
        self.go(on(ask), t=0.6)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["find"])
        self.go(on(stop), t=0.5)
        self.think(THINK["one_ask"])
        self.asked = (stop, ask, rule, sizes, law, card)

    def b_one_answer(self):
        s, path = self.sheet, self.path
        n = path.k.n
        self.beat("one_answer")
        self.until_phrase("Հորիզոնականով՝ մեկ", 0.0)
        self.go({m.op: win(0.0, 0.0, 0.3) for m in self.asked}, {n: 4.0}, t=1.9, rate=linear)
        self.go({path.k.blue: 1.0}, t=0.5)
        self.until_phrase("մնում է մեկ երկրորդ")
        x = COL
        across = self.new(left_at(tex(r"1-\tfrac12=\tfrac12", 54, BLUE), x, 2.65))
        self.go(on(across), t=0.6)
        self.until_phrase("Ուղղաձիգով՝ մեկ")
        self.go({path.k.blue: 0.0, path.k.orange: 1.0}, t=0.6)
        self.until_phrase("հինգ վեցերորդ")
        up = self.new(left_at(tex(r"1-\tfrac16=\tfrac56", 54, ORANGE), x, 1.75))
        self.go(on(up), t=0.6)
        point = self.new(left_at(tex(r"S_4=\left(\tfrac12;\,\tfrac56\right)", 50), x, 0.80))
        self.go(on(point), {path.k.orange: 0.0}, t=0.6)
        self.until_phrase("յոթ վեցերորդ")
        wrong = s.seg(lambda v: ((0.5, 1), (0.5, 7 / 6)), RED, 5.0, 0.5)
        spot = s.dot(lambda v: (0.5, 7 / 6), RED, 0.085, glow=0.0)
        bad = self.new(left_at(tex(r"1+\tfrac16=\tfrac76", 46, MUTED), x, -0.25), cross_at(5.0, -0.25, 0.17, color=RED))
        self.go(self.grow(wrong), {spot.op: win(1.0, 0.6, 1.0)}, on(bad), t=0.8)
        self.until_phrase("շրջանագծի ներսում է")
        inside = self.new(left_at(fit(tex(r"\left(\tfrac12\right)^2+\left(\tfrac56\right)^2=\tfrac{34}{36}<1", 46), 4.4), x, -1.35))
        self.go(off(wrong, spot), on(inside), t=0.6)
        self.go({self.ring.k.lit: 0.8}, t=0.5)
        self.go({self.ring.k.lit: 0.0}, t=0.5)
        # the points jump over the circle; only their limit is on it
        self.until_phrase("Հաջորդ կետերը", 0.6)
        lens = self.lens = glass(s, (4.45, -1.45), r=1.85)
        self.go(off(across, up, point, bad, inside), t=0.35)
        self.go({lens.op: win(1.0, 0.0, 0.1), lens.k.u: 1.0}, t=0.8)
        self.go({lens.k.n: 5.0, n: 5.0}, t=0.6, rate=ease_in_out_sine)
        self.go({lens.k.n: 6.0, n: 6.0, lens.k.lz: math.log(560.0)}, t=1.1, rate=ease_in_out_sine)
        out = self.new(left_at(tex(r"|S_6|\approx1{,}0009", 46), x, 2.75))
        k = 560.0 * (along(1, 6)[0] - np.exp(1j))
        six = self.new(tex("S_6", 36).move_to([4.45 + k.real + 0.36, -1.45 + k.imag + 0.20, 0]))
        self.go(on(out, six), {lens.k.n: 7.0, n: 7.0}, t=0.6)
        self.until_phrase("իսկ դրանց սահմանը")
        limit = self.new(left_at(fit(tex(r"\lim S_n\approx(0{,}540;\,0{,}841)", 46), 4.4), x, 1.75))
        self.go({lens.k.n: 14.0, n: 14.0, lens.k.limit: 1.0, path.k.tip: 0.0, path.k.spots: 0.0}, on(self.end_, limit), t=0.8)
        self.go({self.end_.k.big: 1.0}, t=0.5)
        self.go({self.end_.k.big: 0.0}, t=0.5)
        self.finish_beat()
        self.found = (across, up)

    # ================================================================ the line breathes

    def b_breathe(self):
        s, path = self.sheet, self.path
        phi = path.k.phi
        self.beat("breathe")
        self.set(path, n=44.0)
        gone = [m for m in self.shown() if m not in (*self.plane, self.ring, path, self.end_)]
        self.go(off(*gone), s.to(u=1.15, ox=-0.95, oy=-0.62), {self.grid.k.half: 0.0, path.k.spots: 1.0}, t=1.2, rate=ease_in_out_sine)
        self.until_phrase("դրական ֆի")
        x = COL
        head = self.new(left_at(tex(r"e^{i\varphi},\quad\varphi>0", 60), x, 2.70))
        now = self.new(left_at(tex(r"\varphi=", 52), x, 1.75))
        value = number(phi.get_value, now.get_right()[0] + 0.18, 1.75, 2, 52)
        self.go(on(head), t=0.6)
        self.go(on(now, value), t=0.4)
        self.until_phrase("Բոլոր քայլերը")
        size = self.new(col(label(W["sizes"], 25, MUTED), 0.98), left_at(tex(r"\frac{\varphi^k}{k!}", 50), x, 0.08))
        total = self.due("Գագաթները թափառում") - self.renderer.time
        self.go({size.op: win(1.0, 0.0, 0.2)}, {phi: 2.3}, t=0.55 * total, rate=ease_in_out_sine)
        self.go({phi: 0.7}, t=0.45 * total, rate=ease_in_out_sine)
        self.until_phrase("Գագաթները թափառում")
        k = self.trace.k
        self.set(self.trace, a0=0.7, a1=0.7)
        t0, t1, t2 = self.renderer.time, self.due("իսկ վերջը սահում", 0.0), self.due("Երբ ֆին պի է", 0.0)
        self.go({phi: PI, k.a1: PI}, {self.trace.op: win(0.9, 0.0, 0.05)}, {self.end_.k.big: win(0.6, (t1 - t0) / (t2 - t0), 1.0)}, t=t2 - t0, rate=ease_in_out_sine)
        self.until_phrase("Երբ ֆին պի է", 0.0)
        there = self.new(left_at(tex(r"\varphi=\pi", 52), x, 1.75))
        self.go({now.op: win(0.0, 0.0, 0.4), value.op: win(0.0, 0.0, 0.4), there.op: win(1.0, 0.4, 1.0)}, {self.end_.k.big: 0.0}, t=0.6)
        self.until_phrase("ամենահեռու գագաթը")
        to = s.seg(lambda v: ((0, 0), (FAR_PI.real, FAR_PI.imag)), MUTED, 3.2, dashed=True)
        far = self.new(col(label(W["far"], 25, MUTED), -1.05), left_at(tex(r"\approx5{,}04", 48), x, -1.60))
        self.go(self.grow(to), on(far), t=0.8)
        self.until_phrase("վերջը մինուս մեկում է")
        last = self.new(col(label(W["end"], 25, MUTED), -2.35), left_at(tex("-1", 48), x, -2.90))
        self.go(on(last), {self.end_.k.big: 1.0}, self.ripple(s.at(-1, 0)), t=0.7)
        self.go({self.end_.k.big: 0.0}, t=0.6)
        self.finish_beat(hold=1.0)

    # ================================================================ why: two series

    def b_split(self):
        s, path = self.sheet, self.path
        self.beat("split")
        gone = [m for m in self.shown() if m not in (*self.plane, self.ring, path, self.end_)]
        self.go(off(*gone), {self.why.op: win(1.0, 0.5, 1.0)}, s.to(u=ONE, ox=MID["ox"], oy=MID["oy"]), {path.k.phi: 1.0}, t=1.3, rate=ease_in_out_sine)
        self.until_phrase("ինչ դուք արեցիք")
        x = COL
        both = self.new(left_at(parts((r"S_n=", INK), ("A_n", BLUE), ("+", INK), ("iB_n", ORANGE), size=52), x, 2.85))
        self.go(on(both), t=0.6)
        self.until_phrase("առանձին գումարենք հորիզոնական")
        here = s.at(0.5, 0)
        mine = self.new(tex(r"1-\tfrac12", 44, BLUE).move_to([here[0], here[1] - 1.28, 0])), self.new(tex(r"1-\tfrac16", 44, ORANGE).move_to([s.at(0, 0)[0] - 1.55, s.at(0, 0.42)[1], 0]))
        self.go({path.k.low: 1.0, path.k.tip: 0.0, path.k.spots: 0.0}, {mine[0].op: win(1.0, 0.5, 1.0)}, off(self.decades), t=1.2, rate=ease_in_out_sine)
        self.until_phrase("առանձին՝ ուղղաձիգները")
        self.go({path.k.side: 1.0}, {mine[1].op: win(1.0, 0.5, 1.0)}, t=1.1, rate=ease_in_out_sine)
        self.until_phrase("Հորիզոնականները շարքի")
        a = self.new(left_at(fit(tex(r"A_n=1-\frac{\varphi^2}{2!}+\frac{\varphi^4}{4!}-\dots", 46, BLUE), 4.4), x, 1.75))
        self.go(on(a), {path.k.blue: 0.9}, t=0.8)
        self.until_phrase("դա կոսինուսի շարքն է")
        a_to = self.new(left_at(tex(r"A_n\to\cos\varphi", 50, BLUE), x, 0.90))
        self.go(on(a_to), self.grow(self.legs[0]), t=0.7)
        self.until_phrase("Ուղղաձիգները կենտ")
        b = self.new(left_at(fit(tex(r"B_n=\varphi-\frac{\varphi^3}{3!}+\frac{\varphi^5}{5!}-\dots", 46, ORANGE), 4.4), x, -0.35))
        self.go(on(b), {path.k.blue: 0.0, path.k.orange: 0.9}, t=0.8)
        self.until_phrase("դա սինուսի շարքն է")
        b_to = self.new(left_at(tex(r"B_n\to\sin\varphi", 50, ORANGE), x, -1.20))
        self.go(on(b_to), self.grow(self.legs[1]), t=0.7)
        every = self.new(left_at(fit(lines(W["taylor"], 25, MUTED, step=0.48), 4.4), x, -2.45))
        self.go(on(every), {path.k.orange: 0.0}, t=0.6)
        self.finish_beat()
        self.series = (both, a, a_to, b, b_to, every, *mine)

    def b_euler(self):
        s, path = self.sheet, self.path
        phi = path.k.phi
        self.beat("euler")
        self.until_phrase("ցանկացած իրական")
        x = COL
        limit = self.new(left_at(fit(parts((r"S_n\to", INK), (r"\cos\varphi", BLUE), ("+", INK), (r"i\sin\varphi,", ORANGE), (r"\ \ \varphi\in\mathbb{R}", MUTED), size=44), 4.45), x, 2.80))
        self.go({m.op: win(0.0, 0.0, 0.4) for m in self.series}, {path.op: win(0.0, 0.0, 0.5), limit.op: win(1.0, 0.45, 1.0), self.decades.op: win(1.0, 0.5, 1.0)}, on(self.ray), t=1.0)
        self.until_phrase("ֆի-ի կոսինուսն ու")
        self.go({self.legs[0].k.lit: 1.0}, t=0.5)
        self.go({self.legs[0].k.lit: 0.0, self.legs[1].k.lit: 1.0}, t=0.5)
        self.go({self.legs[1].k.lit: 0.0}, t=0.4)
        self.until_phrase("Էյլերի բանաձևն է")
        core = left_at(fit(parts((r"e^{i\varphi}=", INK), (r"\cos\varphi", BLUE), ("+", INK), (r"i\sin\varphi", ORANGE), size=52), 4.1), x + 0.18, 1.55)
        law = self.new(core, around(core, 0.20))
        name = self.new(tex(r"e^{i\varphi}", 46), place=s.turned(1.19, phi.get_value))
        self.go(on(law, name), t=0.8)
        self.until_phrase("քառակուսիների գումարը մեկ է")
        one = self.new(left_at(parts((r"\cos^2\varphi", BLUE), ("+", INK), (r"\sin^2\varphi", ORANGE), ("=1", INK), size=48), x, 0.35))
        self.go(on(one), t=0.7)
        self.until_phrase("միշտ միավոր")
        size = self.new(left_at(tex(r"|e^{i\varphi}|=1", 48), x, -0.50))
        done = self.new(check_at(-4.62, 3.05, 50))
        self.go({size.op: win(1.0, 0.0, 0.4), done.op: win(1.0, 0.6, 1.0)}, {phi: 2.35}, t=1.5, rate=ease_in_out_sine)
        self.until_phrase("ֆին այդ կետի անկյունն է")
        self.set(self.angle, a0=0.0, a1=0.0, scr=0.62)
        self.angle.op.set_value(1.0)
        arc = self.trace
        self.set(arc, a0=0.0, a1=0.0)
        unit = self.new(left_at(words(W["radians"], 27), x, -1.55), left_at(tex(r"\pi=180^\circ", 46, MUTED), x, -2.25))
        self.go({arc.op: win(0.9, 0.0, 0.05), arc.k.a1: 2.35, self.angle.k.a1: 2.35}, on(unit), off(self.why, done), t=1.0, rate=ease_in_out_sine)
        name = self.new(tex(r"\varphi", 44), place=lambda: tuple(s.at(0, 0) + 0.98 * np.array([np.cos(0.5 * phi.get_value()), np.sin(0.5 * phi.get_value())])))
        self.go(on(name), t=0.4)
        self.finish_beat(hold=1.0)

    # ================================================================ stop 3: the friend's three sentences

    def b_slip_ask(self):
        self.beat("slip_ask")
        law = self.new(left_at(parts((r"e^{i\varphi}=", INK), (r"\cos\varphi", BLUE), ("+", INK), (r"i\sin\varphi", ORANGE), size=48), -6.4, 3.05))
        y1, y2, y3 = 1.35, 0.0, -1.35
        self.until_phrase("այս բանաձևից")
        bubble = self.new(frame(-6.5, 1.3, -2.25, 2.15, MUTED, 2.6, 0.3), path_mob(strokes([[-5.9, -2.25], [-5.3, -2.25]], [[-6.25, -2.65], [-6.25, -2.65]]), MUTED, 2.6))
        nums = self.new(*[plate(i + 1, -6.02, y) for i, y in enumerate((y1, y2, y3))])
        self.wipe(on(law), t=0.7)
        self.until_phrase("հետևություն է անում")
        self.go(on(bubble, nums), t=0.6)
        x = -5.45
        said = [self.new(left_at(tex(r"e^{2\pi i}=1", 50), x, y1)), self.new(left_at(words(rf"$e^0=1,\ $ {W['so']} $\ e^{{2\pi i}}=e^0$", 32), x, y2)), self.new(left_at(fit(label(W["said_3"], 29), 5.75), x, y3))]
        self.until_phrase("Առաջին՝ երբ")
        self.go(on(said[0]), t=0.6)
        self.until_phrase("Երկրորդ՝ է-ի")
        self.go(on(said[1]), t=0.6)
        self.until_phrase("Երրորդ՝ ուրեմն")
        self.go(on(said[2]), t=0.6)
        self.until_phrase("Ո՞ր նախադասությունից")
        card = self.new(bracket(*CARD))
        ask = self.new(left_at(fit(lines(W["slip_q"], 29), 4.25), COL + 0.1, 1.45))
        plates = self.new(*[plate(i + 1, COL + 0.55 + 1.35 * i, -0.45, r=0.34, size=46) for i in range(3)])
        self.go(on(card, ask, plates), t=0.6)
        self.go(*self.swell(plates, s=1.12), t=0.9)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["find"])
        self.go(on(stop), t=0.5)
        self.think(THINK["slip_ask"])
        self.claim = (stop, ask, plates, card, (y1, y2, y3))

    def b_slip_answer(self):
        s, path = self.sheet, self.path
        phi = path.k.phi
        stop, ask, plates, card, (y1, y2, y3) = self.claim
        x = COL
        self.beat("slip_answer")
        self.until_phrase("Երրորդից")
        no, not_zero = self.new(cross_at(0.86, y3, 0.20, color=RED)), self.new(left_at(tex(r"2\pi i\ne0", 54), x, y3))
        rows = [self.new(plate(i + 1, x + 0.26, y), left_at(tex(q, 42), x + 0.75, y), check_at(x + 3.05, y, 40) if i < 2 else cross_at(x + 3.05, y, 0.16, color=RED))
                for i, (q, y) in enumerate(((r"e^{2\pi i}=1", 1.65), (r"e^{2\pi i}=e^0", 0.90), (r"2\pi i=0", 0.15)))]
        self.go(off(stop, ask, plates, card), on(no, not_zero), t=0.5)
        self.until_phrase("Առաջինը ճիշտ է")
        good = self.new(check_at(0.88, y1, 46), check_at(0.88, y2, 46))
        self.go(on(good), t=0.5)
        self.until_phrase("երկու պի-ն լրիվ պտույտ է", 0.5)
        s.jump(u=1.7, **MID)
        self.set(path, phi=0.02, n=44.0, low=0.0, side=0.0, spots=1.0, tip=0.0, faint=1.0, keep=99.0)
        self.set(self.trace, a0=0.0, a1=0.0)
        full = self.new(left_at(tex(r"\cos2\pi+i\sin2\pi=1", 46), x, 2.75))
        self.wipe(on(*self.plane, self.ring, self.end_, full, *rows), {path.op: win(0.75, 0.4, 0.8)}, t=0.7)
        self.trace.op.set_value(0.9)
        self.run_to("Իրական ցուցիչների", {phi: 2 * PI, self.trace.k.a1: 2 * PI}, rate=ease_in_out_sine, least=2.6)
        self.go(self.ripple(s.at(1, 0)), {path.op: 0.0}, t=0.5)
        f = Field((2.55, 6.55, -3.25, -0.45, -2.2, 1.7, -0.45, 4.6))
        axes, curve = f.axes(), f.curve(lambda q, v: np.exp(q), INK, 5.0, 0.4)
        rule = self.new(left_at(fit(label(W["real_exponents"], 25, MUTED), 4.4), x, 1.90), left_at(tex(r"e^x=e^y\ \Rightarrow\ x=y", 46), x, 1.25), left_at(tex(r"x,y\in\mathbb{R}", 38, MUTED), x, 0.62))
        curve.k.u.set_value(0.0)
        self.go(off(*rows), on(axes), {curve.op: win(1.0, 0.0, 0.1), curve.k.u: 1.0}, t=0.9)
        self.until_phrase("ֆունկցիան աճող է")
        level = f.seg(lambda v: ((-2.2, 2.4), (1.7, 2.4)), MUTED, 2.6, dashed=True)
        hit = f.dot(lambda v: (math.log(2.4), 2.4), INK, 0.085, glow=0.0)
        self.go(self.grow(level), {hit.op: win(1.0, 0.7, 1.0)}, on(rule), t=0.8)
        self.until_phrase("արժեքը կրկնվում է", 0.8)
        core = VGroup(left_at(tex(r"e^{i\varphi}=e^{i\psi}\iff", 48), x + 0.18, 1.62), left_at(tex(r"\varphi-\psi=2\pi k", 48), x + 0.18, 0.95))
        turns = self.new(core, around(core, 0.20), left_at(tex(r"\varphi,\psi\in\mathbb{R},\ \ k\in\mathbb{Z}", 38, MUTED), x + 0.18, 0.28))
        self.go({m.op: win(0.0, 0.0, 0.4) for m in (axes, curve, rule, level, hit)}, {turns.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("Տասը ռադիանն")
        self.go(off(self.end_), {self.trace.op: 0.0}, t=0.3)
        spiral = s.arc(width=5.0, glow=0.35, rad=1.08, lift=0.045)
        spiral.op.set_value(1.0)
        head = s.dot(lambda v: ((1.08 + 0.045 / s.unit() * v.q) * np.cos(v.q), (1.08 + 0.045 / s.unit() * v.q) * np.sin(v.q)), INK, 0.085, glow=0.0, q=0.0)
        head.op.set_value(1.0)
        for m in (spiral, head):
            m.follow()
            self.add(m)
        rest = self.new(left_at(tex(r"10-2\pi\approx3{,}72", 46), x, -0.85))
        self.go({spiral.k.a1: 2 * PI, head.k.q: 2 * PI}, t=1.3, rate=linear)
        self.run_to("այստեղ է մեր", {spiral.k.a1: 10.0, head.k.q: 10.0}, {rest.op: win(1.0, 0.0, 0.3)}, rate=ease_in_out_sine)
        phi.set_value(10.0)
        place = self.new(left_at(fit(tex(r"e^{10i}\approx-0{,}839-0{,}544\,i", 46), 4.45), x, -1.85))
        name = self.new(tex(r"e^{10i}", 40), place=s.turned(0.55, 10.0, 0.38, -0.40))
        self.go(on(self.end_, self.ray, place, name), self.ripple(s.at(np.cos(10), np.sin(10))), t=0.7)
        self.go({self.end_.k.big: 1.0}, t=0.5)
        self.go({self.end_.k.big: 0.0}, t=0.5)
        self.finish_beat()

    # ================================================================ multiplying adds the exponents

    def b_multiply(self):
        s = self.sheet
        self.beat("multiply")
        x = COL
        head = self.new(left_at(tex(r"e^z\cdot e^w=e^{z+w}", 52), x, 2.85), left_at(tex(r"z,w\in\mathbb{C}", 36, MUTED), x, 2.25))
        z, w = ("1", "z", r"\frac{z^2}{2!}", r"\frac{z^3}{3!}"), ("1", "w", r"\frac{w^2}{2!}", r"\frac{w^3}{3!}")
        cw, ch, x0, y0 = 1.55, 1.15, -5.75, 2.75
        spot = lambda k, j: (x0 + cw * (j + 1), y0 - ch * (k + 1))
        rule = [[[x0 - 0.55, y0 - 0.55 * ch], [x0 + 4.65 * cw, y0 - 0.55 * ch]], [[x0 + 0.55 * cw, y0 + 0.45], [x0 + 0.55 * cw, y0 - 4.5 * ch]]]
        names = self.new(*[tex(q, 38, MUTED).move_to([x0, spot(k, 0)[1], 0]) for k, q in enumerate(z)], *[tex(q, 38, MUTED).move_to([spot(0, j)[0], y0, 0]) for j, q in enumerate(w)],
                         path_mob(strokes([r[0] for r in rule], [r[1] for r in rule]), MUTED, 2.4))
        product = {(0, 0): "1", (0, 1): "w", (1, 0): "z", (0, 2): w[2], (1, 1): r"z\cdot w", (2, 0): z[2], (0, 3): w[3], (1, 2): r"z\cdot\frac{w^2}{2!}", (2, 1): r"\frac{z^2}{2!}\cdot w", (3, 0): z[3]}
        cells = [self.new(*[tex(q, 40 if "frac" not in q else 32 if min(k, j) == 0 else 29).move_to([*spot(k, j), 0]) for (k, j), q in product.items() if k + j == m]) for m in range(4)]
        self.wipe(on(names, head), t=0.8)
        self.until_phrase("ցուցիչները գումարվում են")
        self.go({c.op: win(1.0, 0.15 * i, 0.15 * i + 0.5) for i, c in enumerate(cells)}, t=1.3)
        self.until_phrase("ամեն անկյունագիծ")

        def band(m):
            """The rounded band round the cells with k + j = m."""
            a, b = np.array(spot(m, 0)), np.array(spot(0, m))
            t = math.atan2(ch, cw)
            r = 0.43
            q = np.concatenate([b + r * np.column_stack([np.cos(t - PI / 2 + PI * np.linspace(0, 1, 24)), np.sin(t - PI / 2 + PI * np.linspace(0, 1, 24))]),
                                a + r * np.column_stack([np.cos(t + PI / 2 + PI * np.linspace(0, 1, 24)), np.sin(t + PI / 2 + PI * np.linspace(0, 1, 24))])])
            m_ = path_mob(corners(np.vstack([q, q[:1]])), *((INK, 3.2) if m == 2 else (MUTED, 2.2)))
            return self.new(m_.set_fill(INK, opacity=0.10 if m == 2 else 0.05))
        bands = [band(m) for m in range(4)]
        self.allow_overlap(*bands, *cells)                                    # the bands run round the cells on purpose
        two = self.new(left_at(fit(tex(r"\frac{w^2}{2!}+z\cdot w+\frac{z^2}{2!}=\frac{(z+w)^2}{2!}", 44), 4.45), x, 1.30))
        self.go(on(bands[2]), {cells[i].op: 0.45 for i in (0, 1, 3)}, t=0.6)
        self.go(on(two), t=0.6)
        self.until_phrase("երկանդամի աստիճան է տալիս", 0.0)
        whole = self.new(left_at(fit(tex(r"\sum_{n\ge0}\frac{(z+w)^n}{n!}=e^{z+w}", 46), 4.45), x, 0.05))
        note = self.new(left_at(lines(W["grouping"], 25, MUTED, step=0.46), -5.0, -3.08))
        self.go(on(*bands, *cells, whole), t=0.7)
        self.go(on(note), t=0.5)
        self.until_phrase("երկու պի ի գումարելիս")
        core = left_at(fit(tex(r"e^{z+2\pi i}=e^z\cdot e^{2\pi i}=e^z", 46), 4.05), x + 0.18, -2.05)
        period = self.new(core, around(core, 0.18), left_at(words(W["period"], 26, MUTED), x, -2.85))
        self.go(on(period), t=0.7)
        # two points of the circle
        self.until_phrase("շրջանագծի երկու կետ", 0.6)
        A, B = math.radians(35), math.radians(70)
        s.jump(u=ONE, **MID)
        rays = [s.seg(lambda v, q=q: ((0, 0), (np.cos(q), np.sin(q))), INK, 3.4, 0.2) for q in (A, B)]
        spots = [s.dot(lambda v, q=q: (np.cos(q), np.sin(q)), INK, 0.085, glow=0.0) for q in (A, B)]
        letters = [self.new(tex(q, 40), place=s.turned(1.17, a)) for q, a in ((r"e^{i\varphi}", A), (r"e^{i\psi}", B))]
        third = s.arc(scr=0.62), s.arc(scr=1.30, color=MUTED)
        self.set(third[0], a0=0.0, a1=A)
        self.set(third[1], a0=0.0, a1=B)
        angles = [self.new(tex(q, 34), place=lambda r=r, a=a: tuple(s.at(0, 0) + r * np.array([np.cos(a), np.sin(a)]))) for q, r, a in ((r"\varphi", 0.92, 0.5 * A), (r"\psi", 1.58, 0.75 * B))]
        law = self.new(left_at(tex(r"e^{i\varphi}\cdot e^{i\psi}=e^{i(\varphi+\psi)}", 48), x, 1.05))
        self.wipe(on(*self.plane, self.ring, *rays, *spots, *letters, *third, *angles, law), keep=(head, period), t=0.9)
        self.until_phrase("գումարվում են դրանց անկյունները")
        turned = third[1]
        ray = s.seg(lambda v: ((0, 0), (np.cos(v.q), np.sin(v.q))), INK, 3.4, 0.2, q=B)
        dot = s.dot(lambda v: (np.cos(v.q), np.sin(v.q)), INK, 0.085, glow=0.0, q=B)
        self.go({angles[1].op: 0.0}, {turned.k.a0: A, turned.k.a1: A + B, ray.k.q: A + B, dot.k.q: A + B}, on(ray, dot), t=1.3, rate=ease_in_out_sine)
        last = self.new(tex(r"e^{i(\varphi+\psi)}", 40), place=s.turned(1.24, A + B, -0.12, 0.02))
        psi = self.new(tex(r"\psi", 34), place=lambda: tuple(s.at(0, 0) + 1.58 * np.array([np.cos(A + 0.25 * B), np.sin(A + 0.25 * B)])))
        self.go(on(last, psi), t=0.5)
        self.until_phrase("Ի թիվն իննսուն")
        quarter = self.new(left_at(tex(r"i=e^{i\pi/2}", 48), x, 0.10))
        old, new = s.vector(MUTED, 5.0, th=0.32), s.vector(INK, 6.0, th=0.32)
        self.go(off(*rays, ray, dot, *spots, *letters, last, *third, *angles, psi), on(quarter, new, old), t=0.6)
        self.until_phrase("սլաքը թեքվում էր ձախ", 0.6)
        self.go({new.k.th: 1.32}, t=1.0, rate=ease_in_out_sine)
        self.finish_beat()

    # ================================================================ stop 4: the double angle

    def b_double_ask(self):
        s, path = self.sheet, self.path
        self.beat("double_ask")
        x = COL + 0.1
        path.k.phi.set_value(PHI_P)
        self.p = s.dot(lambda v: (0.6, 0.8), INK, 0.09, glow=0.0)
        self.p_name = self.new(tex("p", 44), place=s.spot(0.6, 0.8, 0.34, 0.02))
        gone = [m for m in self.shown() if m not in (*self.plane, self.ring)]
        self.go({m.op: win(0.0, 0.0, 0.4) for m in gone}, s.to(u=2.0, ox=-2.95, oy=-0.25), t=0.7, rate=ease_in_out_sine)
        card = self.new(bracket(*CARD))
        law = self.new(left_at(tex(r"p=\tfrac35+\tfrac45\,i", 52), x, 2.05))
        self.go(on(self.p, self.p_name), self.ripple(s.at(0.6, 0.8)), t=0.6)
        self.go(on(card, law), t=0.5)
        self.until_phrase("երեք հինգերորդ")
        self.go(self.grow(self.legs[0]), t=0.6)
        self.until_phrase("չորս հինգերորդ")
        self.go(self.grow(self.legs[1]), t=0.6)
        unit = self.new(left_at(tex(r"\left(\tfrac35\right)^2+\left(\tfrac45\right)^2=1", 42, MUTED), x, 1.20))
        self.go(on(unit), t=0.5)
        self.until_phrase("անկյունը նշանակենք ֆի")
        self.set(self.angle, a0=0.0, a1=0.0, scr=0.62)
        self.angle_name = self.new(tex(r"\varphi", 42), place=lambda: tuple(s.at(0, 0) + 0.95 * np.array([np.cos(0.5 * PHI_P), np.sin(0.5 * PHI_P)])))
        polar = self.new(left_at(tex(r"p=e^{i\varphi}", 50), x, 0.45))
        self.go(self.grow(self.ray), {self.angle.op: win(1.0, 0.0, 0.1), self.angle.k.a1: PHI_P}, on(polar), {self.angle_name.op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.until_phrase("որի անկյունը երկու ֆի է")
        ask = self.new(left_at(tex(r"e^{i\cdot2\varphi}=(\,?\,;\ ?\,)", 52), x, -0.42))
        self.go(on(ask), t=0.6)
        hint = self.new(left_at(tex(r"e^{i\varphi}\cdot e^{i\psi}=e^{i(\varphi+\psi)}", 38, MUTED), x, -1.25))
        self.go(on(hint), t=0.5)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["find"])
        self.go(on(stop), t=0.5)
        self.think(THINK["double_ask"])
        self.asked = (stop, card, law, unit, polar, ask, hint)

    def b_double_answer(self):
        s = self.sheet
        x = COL
        self.beat("double_answer")
        self.until_phrase("բազմապատկում ենք ինքն իրենով")
        twice = self.new(left_at(tex(r"e^{i\varphi}\cdot e^{i\varphi}=e^{i\cdot2\varphi}", 50), x, 2.85))
        self.go(off(*self.asked), {twice.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("անկյունը կրկնապատկվում է")
        second = self.angle_2
        self.set(second, a0=PHI_P, a1=PHI_P, scr=0.80)
        ray = s.seg(lambda v: ((0, 0), (np.cos(v.q), np.sin(v.q))), INK, 3.6, 0.3, q=PHI_P)
        dot = s.dot(lambda v: (np.cos(v.q), np.sin(v.q)), INK, 0.09, glow=0.0, q=PHI_P)
        again = self.new(tex(r"\varphi", 42), place=lambda: tuple(s.at(0, 0) + 1.13 * np.array([np.cos(1.5 * PHI_P), np.sin(1.5 * PHI_P)])))
        self.go({second.op: win(1.0, 0.0, 0.1), second.k.a1: 2 * PHI_P, ray.k.q: 2 * PHI_P, dot.k.q: 2 * PHI_P}, on(ray, dot), {again.op: win(1.0, 0.6, 1.0)}, t=1.2, rate=ease_in_out_sine)
        self.until_phrase("Ստանում ենք մինուս յոթ")
        name = self.new(tex("p^2", 44), place=s.turned(1.20, 2 * PHI_P))
        work = self.new(left_at(fit(tex(r"p^2=\tfrac{9}{25}-\tfrac{16}{25}+2\cdot\tfrac{12}{25}\,i", 46), 4.45), x, 2.0))
        self.go(on(name, work), t=0.7)
        value = self.new(left_at(parts((r"=", INK), (r"-\tfrac{7}{25}", BLUE), ("+", INK), (r"\tfrac{24}{25}\,i", ORANGE), size=54), x + 0.45, 1.15))
        self.go(on(value), t=0.7)
        self.until_phrase("ի քառակուսուց")
        minus = self.new(left_at(tex(r"\left(\tfrac45\,i\right)^2=-\tfrac{16}{25}", 46), x, 0.25))
        self.go(on(minus), t=0.6)
        self.until_phrase("տառերով")
        general = self.new(left_at(tex(r"(\cos\varphi+i\sin\varphi)^2=", 42), x, -0.75), left_at(fit(tex(r"\cos^2\varphi-\sin^2\varphi+2i\sin\varphi\cos\varphi", 42), 4.45), x, -1.32))
        self.go(on(general), t=0.7)
        self.until_phrase("կրկնակի անկյան")
        both = self.new(left_at(tex(r"\cos2\varphi=\cos^2\varphi-\sin^2\varphi", 42, BLUE), x, -2.25), left_at(tex(r"\sin2\varphi=2\sin\varphi\cos\varphi", 42, ORANGE), x, -2.90))
        self.go(on(both), t=0.7)
        self.until_phrase("կրկնապատկեց կոորդինատները")
        self.wrong = s.dot(lambda v: (1.2, 1.6), RED, 0.09, glow=0.0)
        self.wrong_name = self.new(left_at(tex(r"2p=\tfrac65+\tfrac85\,i", 42, RED), -0.30, 3.02))
        self.no = self.new(cross_at(-0.95, 3.02, 0.17, color=RED))
        self.go(on(self.wrong, self.wrong_name), t=0.6)
        self.go(on(self.no), t=0.4)
        self.finish_beat(hold=1.0)
        self.second = (second, ray, dot, again, name, twice, work, value, minus, general, both)

    def b_polar(self):
        s = self.sheet
        x = COL
        self.beat("polar")
        self.until_phrase("կոորդինատները կրկնապատկելն")
        far = s.dot(lambda v: (0.6 * v.m, 0.8 * v.m), INK, 0.09, glow=0.0, m=2.0)
        ray = s.seg(lambda v: ((0, 0), (0.6 * v.m, 0.8 * v.m)), INK, 3.6, 0.3, m=1.0)
        name = self.new(left_at(tex("2p", 42), -0.35, 3.02))
        self.go(off(*self.second, *self.legs, self.no, self.wrong, self.wrong_name), on(far, name, ray), t=0.7)
        self.until_phrase("անկյունը նույնն է մնում")
        self.go({ray.k.m: 2.0}, {self.angle.k.lit: 0.8}, t=0.9, rate=ease_in_out_sine)
        self.until_phrase("հեռավորությունը զրոյից")
        two = self.new(left_at(tex(r"2p=2\cdot e^{i\varphi}", 52), x, 2.75))
        self.go(on(two), {self.angle.k.lit: 0.0}, t=0.6)
        self.until_phrase("Զրոյից տարբեր ցանկացած")
        z = s.dot(lambda v: (v.m * np.cos(v.q), v.m * np.sin(v.q)), INK, 0.09, glow=0.0, m=2.0, q=PHI_P)
        z_ray = s.seg(lambda v: ((0, 0), (v.m * np.cos(v.q), v.m * np.sin(v.q))), INK, 3.6, 0.3, m=2.0, q=PHI_P)
        z_name = self.new(tex("z", 44), place=lambda: tuple(s.at(z.k.m.get_value() * np.cos(z.k.q.get_value()), z.k.m.get_value() * np.sin(z.k.q.get_value())) + np.array([0.30, 0.02])))
        self.go(off(far, name, ray, self.p, self.p_name, self.ray, self.angle, self.angle_name), on(z, z_ray, z_name), t=0.4)
        self.go({z.k.m: 0.6, z_ray.k.m: 0.6}, t=1.3, rate=ease_in_out_sine)
        self.go({z.k.q: 2.2, z_ray.k.q: 2.2}, t=1.3, rate=ease_in_out_sine)
        self.go({z.k.m: 1.25, z_ray.k.m: 1.25}, t=1.0, rate=ease_in_out_sine)
        self.until_phrase("որպես հեռավորության")
        core = left_at(tex(r"z=r\cdot e^{i\varphi}", 58), x + 0.2, 1.55)
        form = self.new(core, around(core, 0.22), left_at(tex(r"r=|z|>0", 44), x, 0.55), left_at(label(W["polar"], 26, MUTED), x, -0.05))
        A, B, r1, r2 = math.radians(25), math.radians(50), 1.25, 1.2
        self.go(on(form), t=0.7)
        self.go({z.k.q: A, z_ray.k.q: A}, t=1.2, rate=ease_in_out_sine)
        self.until_phrase("Երկու այդպիսի թիվ")
        w_ray = s.seg(lambda v: ((0, 0), (r2 * np.cos(B), r2 * np.sin(B))), INK, 3.6, 0.3)
        w = s.dot(lambda v: (r2 * np.cos(B), r2 * np.sin(B)), INK, 0.09, glow=0.0)
        names = [self.new(tex(q, 42), place=s.turned(r, a, 0.38, -0.04)) for q, r, a in (("z_1", r1, A), ("z_2", r2, B))]
        both = self.new(left_at(tex(r"z_1,z_2\ne0", 40, MUTED), x, -1.05))
        self.go(self.grow(w_ray), {w.op: win(1.0, 0.7, 1.0)}, off(z_name), on(*names, both), t=0.8)
        self.until_phrase("հեռավորությունները բազմապատկվում են")
        law = self.new(left_at(fit(tex(r"z_1z_2=r_1r_2\cdot e^{i(\varphi_1+\varphi_2)}", 48), 4.45), x, -1.85))
        self.go(on(law), t=0.6)
        q_ray = s.seg(lambda v: ((0, 0), (v.m * np.cos(v.q), v.m * np.sin(v.q))), INK, 5.0, 0.7, m=r2, q=B)
        q = s.dot(lambda v: (v.m * np.cos(v.q), v.m * np.sin(v.q)), INK, 0.10, glow=0.0, m=r2, q=B)
        self.go(on(q_ray, q), {q_ray.k.m: r1 * r2, q.k.m: r1 * r2}, t=0.9, rate=ease_in_out_sine)
        self.until_phrase("անկյունները՝ գումարվում")
        self.go({q_ray.k.q: A + B, q.k.q: A + B}, t=1.0, rate=ease_in_out_sine)
        last = self.new(tex("z_1z_2", 42), place=s.turned(r1 * r2, A + B, 0.52, 0.10))
        self.go(on(last), t=0.4)
        self.finish_beat()

    # ================================================================ the final task

    def b_task_ask(self):
        s = self.sheet
        self.beat("task_ask")
        x = COL + 0.1
        self.until_phrase("Վերջին խնդիրը")
        self.wipe(t=0.5)
        s.jump(u=2.4, ox=-3.55, oy=-1.05, box=(-6.75, 1.85, -3.55, 2.60))
        head = self.new(left_at(label(W["last"], 32), -6.55, 3.20))
        self.go(on(head, *self.plane), t=0.6)
        self.until_phrase("Մեկ գումարած ի")
        self.q = s.dot(lambda v: (1, 1), INK, 0.10, glow=0.0)
        self.q_name = self.new(tex("1+i", 46), place=s.spot(1, 1, 0.66, 0.26))
        self.go(on(self.q, self.q_name), self.ripple(s.at(1, 1)), t=0.7)
        self.until_phrase("բարձրացրեք տասներորդ")
        card = self.new(bracket(CARD[0], -2.80, 3.10))
        third = self.new(left_at(tex(r"(1+i)^{10}=\ ?", 52), x, -1.15))
        self.go(on(card, third), t=0.6)
        self.until_phrase("Նախ գտեք")
        first = self.new(left_at(label(W["distance"], 26, MUTED), x, 2.75)), self.new(left_at(tex(r"r=\ ?", 50), x, 2.15))
        second = self.new(left_at(label(W["angle"], 26, MUTED), x, 0.95)), self.new(left_at(tex(r"\varphi=\ ?", 50), x, 0.35))
        self.go(on(*first), t=0.6)
        self.until_phrase("և անկյունը")
        self.go(on(*second), t=0.5)
        self.until_phrase("Դադար տվեք")
        stop = self.stop_sign(W["solve"])
        self.go(on(stop), t=0.5)
        self.think(THINK["task_ask"])
        self.task = (stop, card, first, second, third, head)

    def b_task_answer(self):
        s = self.sheet
        x = COL + 0.1
        stop, card, first, second, third, head = self.task
        self.beat("task_answer")
        self.until_phrase("Հեռավորությունն արմատ")
        legs = [s.seg(lambda v: ((0, 0), (1, 0)), BLUE, 6.0, 0.4), s.seg(lambda v: ((1, 0), (1, 1)), ORANGE, 6.0, 0.4)]
        hyp = s.seg(lambda v: ((0, 0), (1, 1)), INK, 4.0, 0.4)
        r = self.new(left_at(tex(r"r=\sqrt{1^2+1^2}=\sqrt2", 46), x, 2.18))
        self.go(off(stop), {q.op: win(1.0, 0.0, 0.1) for q in legs}, {q.k.u: 1.0 for q in legs}, {first[1].op: win(0.0, 0.0, 0.4), r.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.go(self.grow(hyp), t=0.6)
        self.until_phrase("քառասունհինգ աստիճան")
        arc = s.arc(scr=0.62, a1=0.0)
        a = self.new(left_at(tex(r"\varphi=45^\circ=\tfrac{\pi}{4}", 46), x, 0.35))
        self.go({arc.op: win(1.0, 0.0, 0.1), arc.k.a1: PI / 4}, {second[1].op: win(0.0, 0.0, 0.4), a.op: win(1.0, 0.4, 1.0)}, t=0.8)
        self.until_phrase("Տասներորդ աստիճան բարձրացնելիս")
        law = self.new(tex(r"(r\cdot e^{i\varphi})^n=r^n\cdot e^{in\varphi}", 46).move_to([-0.55, 3.15, 0]))
        self.go(off(*legs, self.q_name), on(law), t=0.6)
        # the powers: each 45 degrees further and sqrt(2) times as far
        way = s.dot(lambda v: (2 ** (v.m / 2) * np.cos(v.m * PI / 4), 2 ** (v.m / 2) * np.sin(v.m * PI / 4)), INK, 0.10, glow=0.0, m=1.0)
        spoke = s.seg(lambda v: ((0, 0), (2 ** (v.m / 2) * np.cos(v.m * PI / 4), 2 ** (v.m / 2) * np.sin(v.m * PI / 4))), INK, 4.0, 0.4, m=1.0)
        trail = powers(s, way.k.m)
        self.go(off(self.q, hyp, arc), on(way, spoke, trail), t=0.3)
        jump = s.unit() / TO_POWERS(1.0)                                      # the scale of the triangle flows into the scale of the spiral
        s.tie = lambda: TO_POWERS(way.k.m.get_value()) * jump ** max(0.0, 1.5 - 0.5 * way.k.m.get_value())
        start, stop_ = self.renderer.time, self.due("Ուրեմն պատասխանը", 0.4)
        total = stop_ - start
        share = lambda at: min(0.97, max(0.0, (at - start) / total))
        power = self.new(left_at(tex(r"(\sqrt2)^{10}=2^5=32", 46), x, 1.52))
        turns = self.new(left_at(fit(tex(r"10\cdot45^\circ=450^\circ=360^\circ+90^\circ", 42), 4.3), x, -0.30))
        a1, a2 = share(self.due("երեսուներկու, իսկ")), share(self.due("մեկ լրիվ պտույտ"))
        self.go({way.k.m: win(10.0, 0.0, 1.0, linear), spoke.k.m: win(10.0, 0.0, 1.0, linear)},
                {power.op: win(1.0, a1, a1 + 0.6 / total)}, {turns.op: win(1.0, a2, min(1.0, a2 + 0.6 / total))}, t=total)
        s.free()
        self.until_phrase("Ուրեմն պատասխանը")
        core = left_at(tex(r"(1+i)^{10}=32i", 56), x + 0.15, -1.25)
        found = self.new(core, around(core, 0.20))
        name = self.new(tex("32i", 46), place=s.spot(0, 32, 0.52, 0.08))
        self.go({third.op: win(0.0, 0.0, 0.4), found.op: win(1.0, 0.4, 1.0)}, on(name), self.ripple(s.at(0, 32)), t=0.8)
        self.until_phrase("մոռացավ անկյունը")
        wrong = [self.new(left_at(tex("32", 46, MUTED), x, -2.35), cross_at(x + 0.95, -2.35, 0.16, color=RED)),
                 self.new(left_at(fit(tex(r"1^{10}+i^{10}=1-1=0", 44, MUTED), 3.75), x, -3.10), cross_at(6.60, -3.10, 0.16, color=RED))]
        self.go(on(wrong[0]), off(card), t=0.6)
        self.until_phrase("գումարելիներն առանձին")
        self.go(on(wrong[1]), t=0.6)
        self.finish_beat(hold=1.0)

    # ================================================================ takeaway and the open question

    def b_takeaway(self):
        s, path, x = self.sheet, self.path, -6.35
        self.beat("takeaway")
        card = self.new(frame(-6.75, 3.05, -3.55, 3.60))
        self.wipe(on(card), t=0.6)
        s.jump(u=1.32, ox=4.92, oy=-0.55, box=(3.38, 6.48, -2.25, 2.50))
        self.set(path, phi=2.0, n=44.0, low=0.0, side=0.0, spots=0.0, tip=0.0, faint=1.0, keep=99.0)
        one = self.new(left_at(label(W["take_1"], 27), x, 3.15), left_at(tex(r"e^z=1+z+\frac{z^2}{2!}+\frac{z^3}{3!}+\dots,\ \ z\in\mathbb{C}", 42), x, 2.38))
        core = VGroup(left_at(words(W["take_2"], 27), x, 1.28), left_at(parts((r"e^{i\varphi}=", INK), (r"\cos\varphi", BLUE), ("+", INK), (r"i\sin\varphi,", ORANGE), (r"\ \ \varphi\in\mathbb{R}", INK), size=46), x, 0.58))
        two = self.new(core, left_at(label(W["in_radians"], 25, MUTED), 0.10, 0.55), frame(x - 0.20, 2.85, 0.14, 1.68))
        three = self.new(left_at(lines(W["take_3"], 27, step=0.45), x, -0.60), left_at(tex(r"(r\cdot e^{i\varphi})^n=r^n\cdot e^{in\varphi},\ \ r>0,\ n\in\mathbb{N}", 42), x, -1.38))
        four = self.new(left_at(label(W["take_4"], 27), x, -2.30), left_at(tex(r"e^{i\varphi}=e^{i\psi}\iff\varphi-\psi=2\pi k,\ \ k\in\mathbb{Z}", 42), x, -2.98))
        self.until_phrase("Է-ի կոմպլեքս աստիճանը")
        self.go(on(one), t=0.7)
        self.until_phrase("և դրան մոտենում ենք", 0.6)
        self.set(path, n=0.0, tip=1.0, spots=1.0)                             # the path for phi = 2, step by step
        self.go(on(self.axes_, path), t=0.5)
        self.go({path.k.n: 9.0}, t=3.2, rate=linear)
        path.k.n.set_value(44.0)
        self.until_phrase("միավոր շրջանագծի կետն է", 1.2)
        self.go(on(two), on(self.ring, self.end_), {path.k.tip: 0.0}, t=0.8)
        self.go({self.end_.k.big: 1.0}, t=0.5)
        self.go({self.end_.k.big: 0.0}, t=0.5)
        self.until_phrase("անկյունները գումարվում են")
        self.go(on(three), t=0.7)
        self.until_phrase("միայն լրիվ պտույտների")
        self.go(on(four), t=0.7)
        self.finish_beat()
        self.takeaway = (card, one, two, three, four)

    def b_closing(self):
        self.beat("closing")
        self.until_phrase("Մի հարց տանը մտածելու համար")
        # the takeaway card stays until the last frame: small, formulas at least 28, words at least 22
        x0, x1, x = -6.85, -1.05, -6.60
        rows = (left_at(tex(r"e^z=1+z+\frac{z^2}{2!}+\dots,\ \ z\in\mathbb{C}", 34), x, 2.05),
                left_at(parts((r"e^{i\varphi}=", INK), (r"\cos\varphi", BLUE), ("+", INK), (r"i\sin\varphi,", ORANGE), (r"\ \ \varphi\in\mathbb{R}", INK), size=36), x, 0.95),
                left_at(tex(r"(r\cdot e^{i\varphi})^n=r^n\cdot e^{in\varphi}", 34), x, -0.15), left_at(tex(r"r>0,\ \ n\in\mathbb{N}", 30, MUTED), x, -0.68),
                left_at(tex(r"e^{i\varphi}=e^{i\psi}\iff\varphi-\psi=2\pi k", 34), x, -1.68), left_at(tex(r"\varphi,\psi\in\mathbb{R},\ \ k\in\mathbb{Z}", 30, MUTED), x, -2.21))
        small = self.new(frame(x0, x1, -2.65, 2.65), *rows)
        gone = [m for m in self.shown() if m not in self.takeaway]
        self.go(off(*gone), t=0.4)
        k, middle, to = 0.56, np.array([-1.85, 0.02, 0]), np.array([0.5 * (x0 + x1), 0.0, 0])
        for m in self.takeaway:
            m.clear_updaters()
        self.add(small)
        self.play(*[m.animate(rate_func=squish_rate_func(smooth, 0.0, 0.8)).scale(k, about_point=middle).shift(to - middle).set_opacity(0) for m in self.takeaway],
                  small.op.animate(rate_func=squish_rate_func(smooth, 0.45, 1.0)).set_value(1.0), run_time=1.2)
        self.remove(*self.takeaway)
        x = -0.55
        home = self.new(left_at(fit(label(W["home"], 33), 7.2), x, 3.05))
        self.go(on(home), t=0.6)
        self.until_phrase("Որքա՞ն է ի թվի")
        ask = self.new(left_at(tex(r"i^{i}=\ ?", 92), x, 1.75))
        self.go(on(ask), t=0.7)
        self.until_phrase("Սահմանումն էկրանին է")
        every = self.new(left_at(lines(W["every_w"], 30, step=0.62), x, 0.15))
        law = self.new(left_at(tex(r"i^{i}=e^{iw}", 60), x, -1.15))
        self.go(on(every), t=0.6)
        self.go(on(law), t=0.6)
        self.until_phrase("Իրակա՞ն է պատասխանը")
        real = self.new(left_at(label(W["is_real"], 32), x, -2.30))
        self.go(on(real), t=0.5)
        self.until_phrase("և մե՞կն է արդյոք")
        single = self.new(left_at(label(W["is_one"], 32), x + 2.6, -2.30))
        self.go(on(single), t=0.5)
        say = self.new(left_at(label(W["comments"], 25, MUTED), x, -3.30))
        self.go(on(say), t=0.5)
        self.finish_beat(hold=2.0)
