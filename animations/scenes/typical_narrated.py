"""The most likely report is one you will never see: typical sequences, entropy, compression (script:
information_theory/typical/PLAN.md, version 2; narration/typical.hy.json, 18 beats; after A. Harutyunyan's deck L-11).

Ten patients, then a thousand: why the most likely report never comes; how many times how rare; the bells part; surprise in bits
and the entropy; the arch of the numbers and the line that touches it at one point; the band; typical reports; numbering only
the typical ones is enough on average, 400 bits are not; takeaway, a task, a question for the comments.

Steps (from animations/; PY = the main checkout's .venv python, every run through tools/non_essential/with_lock.py):
    PY tools/non_essential/check_anchors.py scenes/typical_narrated.py narration/typical.hy.json
    PY tools/non_essential/draft_narration.py narration/typical.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/typical_narrated.py TypicalNarrated
    NARRATION_DRAFT=1 TYPICAL_FROM=gap TYPICAL_TO=touch PY tools/render_check.py scenes/typical_narrated.py TypicalNarrated
TYPICAL_FROM / TYPICAL_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations.
Length follows the narration: about 10.8 min. The big picture with its trackers is in typical_stage.py.
"""
import os
import sys
from itertools import combinations
from math import comb, exp, lgamma, log
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from typical_stage import *  # noqa: E402,F401,F403
from typical_stage import (  # noqa: E402
    BASE, BG, BIT, BLUE, DOWN, EPS_Q, H, INK, LEFT, LENS_H, LENS_W, MUTED, ORANGE, P, PEAK1, PEAK2, RED, RIGHT, S0, SLOPE, TOP_Y, UBASE, UP,
    WIDE, X0, CapStyleType, Drawn, Shown, Slab, Stage, TypicalBase, ValueTracker, VGroup, VMobject, around, boxes, clip01, config, corners, crowd, discs,
    ease_in_out_sine, ease_out_cubic, entropy, frame, h, log2_binom, ink_check, ink_cross, join, label, linear, mass, mix, off, on, parts, row, smooth,
    soft, strokes, surprise, tex, upright, win,
)

# the final version (1080p60): with manim's default encoder settings still text changes a little at every key frame and soft glows
# show blocks; the same quality for all frame types and a lower crf take both away (measured for the evidence video)
if config.pixel_height == 1080 and config.frame_rate == 60:
    config.video_encoder_options = {**config.video_encoder_options, "crf": "10", "aq-mode": "3", "x264-params": "ipratio=1.0:pbratio=1.0"}

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    # names of the objects (A2, A3 of the owner's list)
    "possible": "հնարավոր հաշվետվությունները",
    "many": "քանիսն են",
    "rare": "որքան հազվադեպ է մեկը",
    "rare_2": ("որքան հազվադեպ", "է մեկը"),
    "get": "ինչ ենք ստանում",
    "all_negative": ("բոլորը", "բացասական"),
    # axes and readouts
    "share": "դրականների մասնաբաժինը",
    "bits": "բիթ՝ մեկ պացիենտի հաշվով",
    "bit": "բիթ",
    "patients": "պացիենտների թիվը",
    # hook, ladder
    "report": "հաշվետվություն",
    "zeros": "45 զրո",
    "rest": "մնացածը միասին՝",
    # the card
    "question": "Մոտավորապես քանի՞ դրական կլինի",
    "options": (("ա)", "0", "ամենահավանականն է"), ("բ)", "մոտ 100", "միջինում յուրաքանչյուր տասներորդը"),
                ("գ)", "մոտ 500", "այդպիսիններն ամենաշատն են")),
    "pause": "Դադար տվեք և մտածեք",
    "three_places": "Մեկ առանցք, երեք տարբեր տեղ",
    # surprise, average
    "surprise": "զարմանք",
    "of_result": "այս արդյունքի հավանականությունը",
    "random_report": "պատահական հաշվետվություն",
    "all_reports": "միջին զարմանքի բաշխումը",
    "lln": "մեծ թվերի օրենք",
    "entropy": "էնտրոպիա",
    # the big picture
    "see_points": "100 պացիենտ, որ կետերը երևան",
    "others": "ուրիշ պացիենտներ, անկախ",
    "touches": "Ուղիղը կորին շոշափում է մեկ կետում",
    "around": "Ինչ ստանում ենք, այս կետի շուրջն է",
    "gap": "տարբերություն",
    "in_band": "շերտի մեջ",
    "outside": "շերտից դուրս",
    "exactly": "ճիշտ 100",
    "typical_report": "տիպական հաշվետվություններ",
    "in_example": "մեր օրինակում",
    # compression (A6: the binary names are «համար»)
    "at_most_1": "ամենաշատը 1",
    "typical": "տիպական",
    "not_typical": "ոչ տիպական",
    "on_average": "միջինում",
    "one_length": "Բոլոր համարները՝ 400 բիթ",
    "numbers": "համար",
    "covered": "ծածկված մասը",
    "choose": "ընտրենք",
    # cards
    "sum_up": "Ամփոփում",
    "take_get": "Ինչ ստանում ենք",
    "take_touch": ("Ուղիղը կորին շոշափում է մեկ կետում.", "ինչ ստանում ենք, դրա շուրջն է"),
    "take_example": ("Մեր օրինակում ամենահավանական", "հաշվետվությունը տիպական չէ"),
    "take_average": ("Միջինում բավական է մոտ", "բիթ մեկ պացիենտի հաշվով"),
    "take_fixed": ("Եթե բոլոր համարները դրանից կարճ են, երկար", "հաշվետվությունները գրեթե միշտ մնում են առանց համարի"),
    "your_turn": "Ձեր հերթն է",
    "task_1": "1. Որտե՞ղ է ուղիղը շոշափում կորին",
    "task_2": ("2. 999 բիթանոց յուրաքանչյուր համար՝ ուրիշ հաշվետվության.", "հաշվետվությունների ո՞ր մասը կմնա առանց համարի"),
    "reports": "հաշվետվություն",
    "home": "Մի հարց տանը մտածելու համար",
    "home_question": ("Կարո՞ղ է «բոլորը բացասական» հաշվետվությունը", "տիպական լինել"),
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
}

BEATS = ["hook", "ladder", "ask", "part", "surprise", "average", "roof", "gap", "touch", "band", "typical", "few", "code", "not_fewer",
         "takeaway", "task_ask", "task_answer", "closing"]
CHAPTERS = ["hook", "ladder", "surprise", "roof", "few", "not_fewer", "takeaway", "task_ask", "closing"]     # they start from an empty screen

CAP_Y = -3.52                                             # the caption line
N_TOP, N_LOW = (3.95, 3.62), (0.55, -1.00)                # upper left corner of the number of patients: beside the bells, in the strip
THINK, THINK_TASK = 5.0, 6.0                              # seconds of silence for the viewer
EXAMPLE = "--+----+--"                                    # the example report: two positives of ten


def at_left(mob, x, y):
    return mob.move_to([x, y, 0], aligned_edge=LEFT)


def at_right(mob, x, y):
    return mob.move_to([x, y, 0], aligned_edge=RIGHT)


def at_mid(mob, x, y):
    return mob.move_to([x, y, 0])


def lines(texts, size=28, color=INK, buff=0.12, edge=LEFT):
    return VGroup(*[label(t, size, color) for t in texts]).arrange(DOWN, buff=buff, aligned_edge=edge)


def person(x, y, r=1.0):
    head = VMobject(stroke_color=INK, stroke_width=2.4, fill_color=INK, fill_opacity=0.16)
    head.points = discs(x, y + 0.40 * r, 0.155 * r)
    body = VMobject(stroke_color=INK, stroke_width=2.4, fill_color=INK, fill_opacity=0.16)
    t = np.linspace(0, np.pi, 25)
    top = np.stack([x - 0.30 * r * np.cos(t), y - 0.12 * r + 0.31 * r * np.sin(t) ** 0.8], 1)
    body.points = corners(np.vstack([top, top[:1]]))
    return VGroup(head, body)


def not_typical_part(n, eps):
    """The probability that a report is not typical (floats, by lgamma)."""
    c = lgamma(n + 1)
    return 1 - sum(2 ** ((c - lgamma(k + 1) - lgamma(n - k + 1)) / log(2) - n * float(surprise(k / n)))
                   for k in range(n // 5) if abs(float(surprise(k / n)) - H) <= eps)


class Cells:
    """A strip of cells with a sign in each: a report. write() gives the targets for one play."""

    def __init__(self, scene, x0, y, side, count=10, size=38, gap=0.0, pitch=None):
        self.scene, self.side, self.size, self.y = scene, side, size, y
        pitch = pitch or side + gap
        self.xs = [x0 + pitch * i for i in range(count)]
        self.plain = [scene.new(frame(x - side / 2, x + side / 2, y - side / 2, y + side / 2, MUTED, 1.8, 0.06)) for x in self.xs]
        self.red = [scene.new(frame(x - side / 2, x + side / 2, y - side / 2, y + side / 2, RED, 2.2, 0.06, fill=0.16)) for x in self.xs]
        self.signs, self.now = {}, [None] * count

    def sign(self, i, s, color):
        if (i, s, color) not in self.signs:
            m = tex(s, self.size, color)
            self.signs[i, s, color] = self.scene.new(m.move_to([self.xs[i], self.y, 0]))
        return self.signs[i, s, color]

    def write(self, text, colors=None, a=None, b=None):
        """Targets that turn the strip into `text` ('+', '-', '?' or ' ' for each cell); one after the other between the shares a, b."""
        out, n = {}, len(text)
        colors = colors or {"+": INK, "-": MUTED, "?": MUTED}
        for i, c in enumerate(text):
            new = self.sign(i, c, colors[c]) if c != " " else None
            old = self.now[i]
            if new is old:
                continue
            if a is None:
                u0, u1, um = 0.0, 1.0, 0.45
            else:
                u0 = a + (b - a) * i / n * 0.75
                u1 = u0 + (b - a) * 0.25
                um = (u0 + u1) / 2
            if old is not None:
                out[old.op] = win(0.0, u0, um)
            if new is not None:
                out[new.op] = win(1.0, um if old is not None else u0, u1)
            self.now[i] = new
        return out

    def every(self):
        return [*self.plain, *self.red, *self.signs.values()]


class Patients:
    """The number of patients: its name and, at the stops, its value; an arrow while the picture is under way."""

    def __init__(self, scene, corner):
        self.scene, self.corner = scene, corner
        self.name = scene.new(label(W["patients"], 22, MUTED).move_to([*corner, 0], aligned_edge=UP + LEFT))
        self.values, self.now = {}, None

    def value(self, text, color=INK, size=46):
        if text not in self.values:
            m = tex(text, size, color)
            m.move_to([self.corner[0], self.corner[1] - 0.62, 0], aligned_edge=LEFT)
            self.values[text] = self.scene.new(m)
        return self.values[text]

    def show(self, n):
        """Targets for a stop."""
        new = self.value(f"n = {n}")
        out = {self.name.op: 1.0, new.op: 1.0}
        if self.now is not None and self.now is not new:
            out[self.now.op] = win(0.0, 0.0, 0.45)
            out[new.op] = win(1.0, 0.45, 1.0)
        self.now = new
        return out

    def run(self, n0, n1, b=0.16):
        """Targets for the start of a run: the number goes, 'n: 10 -> 100' stands instead."""
        new = self.value(rf"n:\ {n0}\to {n1}", MUTED, 36)
        out = {self.now.op: win(0.0, 0.0, b), new.op: win(1.0, b * 0.8, 2 * b)}
        self.now = new
        return out

    def hide(self):
        out = {self.name.op: 0.0}
        if self.now is not None:
            out[self.now.op] = 0.0
        self.now = None
        return out


class TypicalNarrated(TypicalBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "typical"

    def construct(self):
        self.st = Stage(self, W["share"])
        self.add(self.st.director, *self.st.order)
        first, last = os.environ.get("TYPICAL_FROM", BEATS[0]), os.environ.get("TYPICAL_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        start = max(BEATS.index(c) for c in CHAPTERS if BEATS.index(c) <= i)
        if start < i:
            self.next_section("before", skip_animations=True)
        for k in range(start, j + 1):
            if k == i and start < i:
                self.next_section("shown", skip_animations=False)
            getattr(self, f"b_{BEATS[k]}")()

    # ---------------------------------------------------------------- small things

    def caption(self, words, size=30, x=0.35):
        return self.new(at_mid(label(words, size), x, CAP_Y))

    def swap(self, old, new, t=0.6, *more):
        """One text out, then the next one in, within one play."""
        self.go({old.op: win(0.0, 0.0, 0.45), new.op: win(1.0, 0.45, 1.0)}, *more, t=t)

    def red_name(self, y=BASE - 0.60):
        m = lines(W["all_negative"], 22, RED, 0.07, UP * 0)
        for part in m:
            part.set_x(X0)
        m[0].move_to([X0, y - 0.1, 0])
        m[1].next_to(m[0], DOWN, buff=0.07)
        return self.new(m)

    def pause_sign(self, x, y, seconds):
        """The pause sign, its words and a ring that fills in `seconds`."""
        bars = VMobject(stroke_width=0, fill_color=INK, fill_opacity=0.9)
        bars.points = boxes([x - 0.11, x + 0.04], [x - 0.04, x + 0.11], y - 0.13, y + 0.13)
        words = at_left(label(W["pause"], 26, INK), x + 0.55, y)
        sign = self.new(bars, words)

        def draw(s, v):
            t = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi, 121)
            full = np.stack([x + 0.31 * np.cos(t), y + 0.31 * np.sin(t)], 1)
            s["back"].put(corners(full), stroke=(MUTED, 3, 0.45 * v.a))
            k = max(2, int(round(1 + 120 * v.u)))
            s["ring"].put(corners(full[:k]) if v.u > 0.002 else full[:0], INK, 4.5, v.a, glow=0.4)
        ring = Drawn(draw, shapes=("back",), glows=("ring",), u=0.0)
        self.go(on(sign, ring), t=0.5)
        self.go({ring.k.u: 1.0}, t=seconds, rate=linear)
        self.go(off(sign, ring), t=0.4)

    # ================================================================ the hook

    def b_hook(self):
        xs = [-5.4 + 1.2 * i for i in range(10)]
        people = [self.new(person(x, 1.45, 1.35)) for x in xs]
        chances = [self.new(tex("p=0{,}1", 30, MUTED).move_to([x, 0.80, 0])) for x in xs]
        strip = Cells(self, xs[0], -0.45, 0.96, size=46, pitch=1.2)
        name = self.new(at_mid(label(W["report"], 30), 0, -1.55))
        for m in (people[0],):                                       # something is there from the first frame
            m.op.set_value(1.0)
            m.follow()
            self.add(m)
        self.beat("hook")
        self.go({m.op: win(1.0, 0.08 * i, 0.08 * i + 0.28) for i, m in enumerate(people)}, t=1.5)
        self.until_phrase("մեկ տասներորդ հավանականությամբ")
        self.go({m.op: win(1.0, 0.07 * i, 0.07 * i + 0.3) for i, m in enumerate(chances)}, t=1.4)
        self.until_phrase("Հաշվետվության մեջ", lead=1.1)
        self.go({m.op: win(1.0, 0.06 * i, 0.06 * i + 0.4) for i, m in enumerate(strip.plain)}, on(name), t=0.6)
        self.go(strip.write(EXAMPLE, a=0.0, b=1.0), self.walk(xs[0], xs[-1], -0.45, 0.96, 0.96, steps=10), t=1.9)
        self.until_phrase("բոլորի արդյունքները")
        self.go(self.halo(VGroup(*strip.plain)), t=1.1)
        self.until_phrase("Ո՞ր հաշվետվությունն է")
        for text in ("----+-----", "+--+----+-", "------+---"):
            self.go(strip.write(text, a=0.0, b=0.45), self.halo(*[strip.plain[i] for i, c in enumerate(text) if c == "+"]), t=0.85)
        self.go(strip.write("?" * 10), t=0.5)
        self.until_phrase("բոլորը բացասական են")
        chance = self.new(at_mid(tex(r"\approx 0{,}35", 48, RED), 0, -1.58))
        self.go(strip.write("-" * 10, {"-": RED}, a=0.0, b=1.0), {m.op: win(1.0, 0.05 * i, 0.05 * i + 0.4) for i, m in enumerate(strip.red)},
                off(*strip.plain), t=1.3)
        self.go({name.op: win(0.0, 0.0, 0.4), chance.op: win(1.0, 0.45, 1.0)}, t=0.7)

        # ten become a thousand: the ten signs of the strip are the first ones of the block
        col, rows, pitch = 40, 25, 0.15
        i = np.arange(col * rows)
        gx, gy = (i % col - (col - 1) / 2) * pitch, ((rows - 1) / 2 - i // col) * pitch

        def draw(s, v):
            cx, cy = v.cx, v.cy
            x, y, w = cx + gx, cy + gy, np.full(len(i), 0.082)
            first = i < 10
            x[first] = mix(np.array(xs), x[first], v.u)
            y[first] = mix(-0.45, y[first], v.u)
            w[first] = mix(0.24, 0.082, v.u)
            see = i < max(10, v.count)
            s["old"].put(strokes(np.stack([x - w / 2, y], 1)[see & first], np.stack([x + w / 2, y], 1)[see & first]), stroke=(RED, mix(3.6, 2.0, v.u), v.a))
            rest = see & ~first
            s["new"].put(strokes(np.stack([x - w / 2, y], 1)[rest], np.stack([x + w / 2, y], 1)[rest]) if rest.any() else x[:0], stroke=(RED, 2.0, v.a))
        block = Drawn(draw, shapes=("old", "new"), u=0.0, count=10.0, cx=0.0, cy=1.1)
        self.until_phrase("Հազար պացիենտի դեպքում")
        self.go({block.op: 1.0}, off(*strip.every(), *people, *chances, chance), t=0.6)
        thousand = self.new(at_mid(tex("n = 1000", 40), 0, 3.35))
        self.go({block.k.u: 1.0}, {thousand.op: win(1.0, 0.5, 1.0)}, t=1.2)
        self.go({block.k.count: 1000.0}, t=2.0, rate=ease_in_out_sine)

        # the number, zero after zero
        digits = tex(r"\approx 0{,}" + "0" * 45 + "17", 36, RED)
        at_mid(digits, 0, -1.75)
        glyphs = digits[0]

        def reveal(m):
            f = front.get_value()
            for j, g in enumerate(glyphs):
                g.set_opacity(float(clip01(f - j)))
        front = ValueTracker(0.0)
        digits.add_updater(reveal)
        reveal(digits)
        self.until_phrase("զրո ամբողջ, զրո")
        self.add(digits)
        t0, t1 = self.renderer.time, self.phrase_time("հետո տասնյոթ", 0.0)
        self.go({front: 48.0}, t=max(1.5, t1 - t0), rate=linear)
        self.go({front: 52.0}, t=0.5, rate=linear)
        zeros = VGroup(*glyphs[3:48])
        brace = VMobject(stroke_color=MUTED, stroke_width=2.2)
        x0, x1, yb = zeros.get_left()[0], zeros.get_right()[0], digits.get_bottom()[1] - 0.14
        brace.points = join(corners([[x0, yb], [x0, yb - 0.12], [x1, yb - 0.12], [x1, yb]]))
        count = self.new(brace, at_mid(label(W["zeros"], 26, MUTED), (x0 + x1) / 2, yb - 0.38))
        self.go(on(count), t=0.5)
        self.until_phrase("Ինչպե՞ս կարող է")
        shadow = {thousand.op: 0.0, count.op: 0.0, front: 0.0}
        self.go(shadow, {block.k.cx: win(-3.45, 0.25, 1.0), block.k.cy: win(0.75, 0.25, 1.0)}, t=1.5)
        self.remove(digits)
        likely = self.new(at_mid(label(" ".join(W["all_negative"]), 28, RED), -3.45, -1.62))
        self.go(on(likely), t=0.5)
        self.until_phrase("այսքան անհավանական")
        tiny = self.new(at_mid(tex(r"\approx 1{,}7\cdot 10^{-46}", 42, RED), -3.45, -2.30))
        self.go(on(tiny), t=0.6)
        self.until_phrase("ի՞նչ ենք ստանում")
        empty = self.new(frame(0.45, 6.45, 0.75 - 1.9, 0.75 + 1.9, INK, 2.6, 0.12), at_mid(tex("?", 90), 3.45, 0.75), at_mid(label(W["get"], 28), 3.45, -1.62))
        self.go(on(empty), self.ripple([3.45, 0.75], size=1.6), t=1.0)
        self.finish_beat(hold=0.6)
        self.clear_all()

    def phrase_time(self, phrase, lead=0.3):
        return self._t0 + self.spoken(phrase) - lead

    # ================================================================ how many times how rare

    def b_ladder(self):
        st, k = self.st, self.st.k
        st.set(all=0, logn=1, lq=0, strip=0, up=0, ink=0, org=0, red=0, cols=1, hull=0, irise=1, t2=1, t3=1, axis=1, name=1, scale=1, lit0=0,
               lit1=0, lit5=0, reddot=0)
        unit = PEAK1 / float(mass(10, P))
        one = [float(mass(10, j / 10)) / comb(10, j) * unit for j in range(4)]
        half = WIDE / 10 * 0.8 / 2
        reports = [list(combinations(range(10), j)) for j in range(4)]
        # the panel on the right: one report, the products, all reports of a kind
        strip = Cells(self, 0.35, 3.08, 0.56, size=34, gap=0.06)
        products = []
        for j, (count, power, total) in enumerate((("1", r"0{,}9^{10}", r"\approx 0{,}3487"), ("10", r"0{,}1\cdot 0{,}9^{9}", r"\approx 0{,}3874"),
                                                   ("45", r"0{,}1^2\cdot 0{,}9^{8}", r"\approx 0{,}1937"),
                                                   ("120", r"0{,}1^3\cdot 0{,}9^{7}", r"\approx 0{,}0574"))):
            y = 2.28 - 0.60 * j
            products.append([self.new(at_right(tex(count, 42, ORANGE), 1.00, y)), self.new(at_left(tex(r"\cdot\ " + power, 42, BLUE), 1.18, y)),
                             self.new(at_left(tex(total, 42, RED if j == 0 else INK), 4.15, y))])

        def draw(s, v):
            """The four columns, made of blocks: one block is one report."""
            for j in range(4):
                b = getattr(v, f"b{j}")
                x, full = X0 + WIDE * j / 10, int(np.floor(b + 1e-6))
                color = RED if j == 0 else INK
                body = boxes(x - half, x + half, BASE, BASE + one[j] * full) if full else x * np.zeros((0, 3))
                part, shade = b - full, (0.42 if j == 0 else 0.30) * v.a
                s[f"fill{j}"].put(body, fill=(color, shade))
                top, edge = BASE + one[j] * full, float(full > 0)
                if part > 1e-3:                                      # the next block comes down from above
                    y0, seen = top + 1.1 * (1 - part) ** 2, clip01(part / 0.3)
                    s[f"drop{j}"].put(boxes(x - half, x + half, y0, y0 + one[j]), fill=(color, shade * seen))
                    if not full:
                        top, edge = y0 + one[j], seen
                else:
                    s[f"drop{j}"].clear()
                s[f"cap{j}"].put(strokes([[x - half, top]], [[x + half, top]]), stroke=(color, 4.0, v.a * edge))
                if j in (1, 2) and full > 1:
                    ys = BASE + one[j] * np.arange(1, full)
                    s[f"cuts{j}"].put(strokes(np.stack([0 * ys + x - half, ys], 1), np.stack([0 * ys + x + half, ys], 1)),
                                      stroke=(BG, 2.4 if j == 1 else 1.0, 0.9 * v.a))
                else:
                    s[f"cuts{j}"].clear()
            if v.copy > 0.002:                                       # a copy of the red column shrinks to a ninth and goes to 0,1
                u, w = v.copy, clip01(v.copy * 1.8 - 0.8)
                x, tall = X0 + WIDE / 10 * w, mix(one[0], one[1], soft(u * 1.6))
                seen, last = clip01(u / 0.15) * v.a, clip01((u - 0.85) / 0.15)      # at the end it looks like the block it becomes
                s["copy"].put(boxes(x - half, x + half, BASE, BASE + tall), fill=(INK, 0.30 * seen), stroke=(INK, 2.4, 0.9 * seen * (1 - last)))
                s["copy_cap"].put(strokes([[x - half, BASE + tall]], [[x + half, BASE + tall]]), stroke=(INK, 4.0, seen * last))
            else:
                s["copy"].clear(), s["copy_cap"].clear()
        names = [f"{a}{j}" for j in range(4) for a in ("fill", "drop", "cuts", "cap")]
        stack = Drawn(draw, shapes=(*names, "copy", "copy_cap"), b0=0.0, b1=0.0, b2=0.0, b3=0.0, copy=0.0)

        def small(j, columns, dx, dy, r, at):
            """All reports with j positives, each a row of ten dots; the front runs through the list."""
            rows = -(-len(reports[j]) // columns)
            wide = 9 * dx

            def draw(s, v):
                m = int(round(v.front))
                x = np.array([at[0] + (c // rows) * (wide + 2.6 * dx) for c in range(m)])
                y = np.array([at[1] - (c % rows) * dy for c in range(m)])
                if not m:
                    s["minus"].clear(), s["plus"].clear()
                    return
                grid = x[:, None] + dx * np.arange(10)
                plus = np.zeros((m, 10), bool)
                for c in range(m):
                    plus[c, list(reports[j][c])] = True
                yy = np.repeat(y[:, None], 10, 1)
                s["minus"].put(discs(grid[~plus], yy[~plus], r * 0.55), fill=(MUTED, 0.45 * v.a))
                s["plus"].put(discs(grid[plus], yy[plus], r), fill=(INK, v.a))
            return Drawn(draw, shapes=("minus", "plus"), front=0.0)
        lists = {1: small(1, 1, 0.26, 0.19, 0.064, (2.15, -0.30)), 2: small(2, 3, 0.165, 0.122, 0.042, (0.45, -0.30)),
                 3: small(3, 6, 0.082, 0.092, 0.025, (0.40, -0.30))}

        self.beat("ladder")
        red_name = self.red_name()
        self.go({k.all: 1.0}, on(red_name, stack), t=0.3)
        self.until_phrase("նույն տասը պացիենտը")
        self.go({stack.k.b0: 1.0}, on(*strip.red), strip.write("-" * 10, {"-": RED}, a=0.0, b=1.0), t=0.8)
        self.go(on(*products[0]), t=0.5)
        self.until_phrase("Մեկ բացասականը փոխարինենք")
        self.go(off(*strip.red), on(*strip.plain), strip.write("--+-------"), t=0.8)
        self.until_phrase("ինն անգամ ավելի հազվադեպ")
        nine = self.new(at_mid(tex(":9", 40, BLUE), X0 + WIDE / 10, BASE + 1.05))
        self.go({stack.k.copy: 1.0, nine.op: win(1.0, 0.6, 1.0)}, t=1.7)
        stack.k.b1.set_value(1.0)
        stack.k.copy.set_value(0.0)
        self.until_phrase("որովհետև ինը")
        self.go(self.halo(products[0][1], color=BLUE), t=0.8)
        self.until_phrase("ինը տասներորդի փոխարեն")
        self.go(on(products[1][1]), t=0.6)
        box = self.new(around(products[1][1].submobjects[0][0][1:4], 0.07, color=BLUE, width=2.2))
        box.layout_ok = True                                          # this frame belongs to its formula
        self.go(on(box), t=0.4)
        self.until_phrase("մեկ տասներորդով")
        self.go(self.halo(box, color=BLUE), self.halo(strip.plain[2]), t=1.1)
        self.until_phrase("այդպիսի հաշվետվությունները")
        for i in (5, 8, 0, 3):
            self.go(strip.write("".join("+" if j == i else "-" for j in range(10)), a=0.0, b=0.45), self.halo(strip.plain[i]), t=0.42)
        self.until_phrase("տասն են")
        self.go(off(nine, box), on(lists[1], products[1][0]), {stack.k.b1: win(10.0, 0.1, 1.0, linear), lists[1].k.front: win(10.0, 0.1, 1.0, linear)}, t=2.0)
        self.until_phrase("երեսունինը տոկոս")
        self.go(on(products[1][2]), t=0.5)
        self.until_phrase("ևս ինն անգամ")
        self.go(off(lists[1]), {stack.k.b2: 1.0}, strip.write("--+----+--"), on(products[2][1]), t=0.8)
        self.until_phrase("քառասունհինգն են")
        self.go(on(lists[2], products[2][0]), {stack.k.b2: win(45.0, 0.05, 1.0, linear), lists[2].k.front: win(45.0, 0.05, 1.0, linear)}, t=1.6)
        self.go(on(products[2][2]), t=0.4)
        self.until_phrase("նորից ինն անգամ")
        self.go(off(lists[2]), {stack.k.b3: 1.0}, strip.write("--+--+-+--"), on(products[3][1]), t=0.7)
        self.until_phrase("հարյուր քսանն են")
        self.go(on(lists[3], products[3][0]), {stack.k.b3: win(120.0, 0.05, 1.0, linear), lists[3].k.front: win(120.0, 0.05, 1.0, linear)}, t=1.7)
        self.go(on(products[3][2]), t=0.4)
        self.until_phrase("որոշում են երկու բան")
        self.go(off(lists[3], *strip.every()), {k.ink: 1.0, k.red: 1.0, stack.op: win(0.0, 0.5, 1.0)}, t=0.8)
        line = self.new(at_mid(row(label(W["many"], 30, ORANGE), tex(r"\times", 34), label(W["rare"], 30, BLUE), buff=0.25), 1.9, CAP_Y))
        rest = self.new(at_left(row(label(W["rest"], 22, MUTED), tex(r"\approx 0{,}0128", 28, MUTED)), X0 + 0.355 * WIDE, BASE + 0.62))
        self.go(on(line, rest), t=0.6)
        for j in range(4):
            glow = self.new(around(VGroup(*products[j]), 0.09, color=INK, width=2.0))
            self.go({glow.op: win(1.0, 0.0, 0.4)}, t=0.45)
            self.go(off(glow), t=0.3)
        self.finish_beat()
        self.go(off(*[m for m in self.shown() if m is not red_name]), {k.ink: 0.0, k.red: 0.0, k.t2: 0.0, k.t3: 0.0, k.scale: 0.0}, t=0.7)
        self.left_over = red_name

    # ================================================================ the question

    def b_ask(self):
        self.beat("ask")
        k = self.st.k
        card = self.new(frame(-4.9, 5.3, -1.70, 3.45, MUTED, 2.0, 0.16))
        data = self.new(at_right(tex(r"n=1000,\quad p=0{,}1", 36, MUTED), 4.95, 2.92))
        question = self.new(at_left(label(W["question"], 32), -4.5, 2.10))
        options, marks = [], []
        for i, (letter, value, reason) in enumerate(W["options"]):
            y = 1.22 - 0.74 * i
            options.append(self.new(at_left(label(letter, 30, MUTED), -4.5, y), at_left(label(value, 30), -3.80, y), at_left(label(reason, 27, MUTED), -1.70, y)))
            m = VMobject(stroke_color=INK, stroke_width=2.6, fill_color=BG, fill_opacity=1.0)
            m.points = discs(X0 + WIDE * (0, 0.1, 0.5)[i], BASE, 0.10)
            marks.append(self.new(m))
        self.until_phrase("հազար պացիենտ")
        self.go(on(card, data), off(self.left_over), t=0.7)
        self.until_phrase("Մոտավորապես քանի՞ դրական")
        self.go(on(question), t=0.6)
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(options[0], marks[0]), t=0.6)
        self.until_phrase("որովհետև «բոլորը բացասական»")
        self.go(self.halo(options[0][2]), t=1.3)
        self.until_phrase("Երկրորդ")
        self.go(on(options[1], marks[1]), t=0.6)
        self.until_phrase("որովհետև միջինում")
        self.go(self.halo(options[1][2]), t=1.3)
        self.until_phrase("Երրորդ")
        self.go(on(options[2], marks[2]), t=0.6)
        self.until_phrase("որովհետև հնարավոր")
        self.go(self.halo(options[2][2]), t=1.3)
        self.until_phrase("Դադար տվեք")
        self.finish_beat()
        self.pause_sign(-4.12, -1.16, THINK)
        self.go(off(card, data, question, *options, *marks), t=0.6)
        k.scale.set_value(0.0)

    # ================================================================ the bells part

    def b_part(self):
        st, k = self.st, self.st.k
        st.set(logn=1, strip=0, up=0, ink=1, org=1, red=1, cols=1, hull=0, irise=0, orise=0, scale=0)
        self.beat("part")
        red_name = self.red_name()
        possible = self.new(at_mid(label(W["possible"], 26, ORANGE), st.qx(0.5) + 0.4, BASE + 0.64 * PEAK1 + 0.42))
        get = self.new(at_left(label(W["get"], 26, INK), -3.55, BASE + PEAK1 - 0.25))
        n = self.n = Patients(self, N_TOP)
        self.until_phrase("Նարնջագույնը ցույց է տալիս")
        self.go({k.scale: 1.0, k.orise: 1.0, possible.op: win(1.0, 0.5, 1.0)}, n.show(10), t=1.4)
        self.until_phrase("որ մասն ունի")
        high = [PEAK1 / float(mass(10, P)) * float(crowd(10, j / 10)) for j in range(11)]

        def column(s, u, light):
            w = float(clip01((u - 0.08) / 0.84)) * 11
            j = min(int(w), 10)
            over = float(soft((w - j - 0.4) / 0.6)) if j < 10 else 0.0
            for name, i, part in (("col", j, 1 - over), ("next", min(j + 1, 10), over)):
                x = st.qx(i / 10)
                s[name].put(boxes(x - 0.45, x + 0.45, BASE, BASE + max(high[i], 0.03)), fill=(ORANGE, 0.45 * light * part), stroke=(ORANGE, 2.6, light * part))
            s["foot"].put(st.qx((j + over) / 10), BASE, 0.06, ORANGE, light, glow=1.0)
        self.go(self.moment(column, shapes=("col", "next"), dots=("foot",)), t=2.6)
        self.until_phrase("սպիտակը")
        chance = self.new(at_mid(tex(r"\approx 0{,}35", 32, RED), X0, BASE + 0.3487 / 0.3874 * PEAK1 + 0.27))
        self.go({k.irise: 1.0, get.op: win(1.0, 0.4, 0.9)}, {red_name.op: win(1.0, 0.2, 0.7), chance.op: win(1.0, 0.7, 1.0)}, t=1.4)
        self.until_phrase("Ավելացնենք պացիենտների թիվը")
        self.go(off(chance), {k.cols: win(0.0, 0.0, 0.25), k.hull: win(1.0, 0.03, 0.28), k.logn: win(2.0, 0.12, 1.0, ease_in_out_sine)},
                n.run(10, 100), t=2.6)
        self.go({k.cols: 1.0}, n.show(100), t=0.6)
        self.wait(1.4)
        self.go({k.cols: win(0.0, 0.0, 0.2), k.logn: win(3.0, 0.05, 1.0, ease_in_out_sine)}, n.run(100, 1000), t=2.5)
        self.until_phrase("կարմիր սյունն անհետանում է")
        tiny = self.new(at_left(tex(r"\approx 1{,}7\cdot 10^{-46}", 32, RED), X0 + 1.05, BASE - 0.86))
        self.go({k.cols: 1.0, tiny.op: win(1.0, 0.4, 1.0)}, n.show(1000), t=0.8)
        self.until_phrase("Զրոյում")
        mini, marks = [], []
        for i, (letter, value, _) in enumerate(W["options"]):
            y = 1.75 - 0.62 * i
            mini.append(self.new(at_left(label(letter, 26, MUTED), 4.0, y), at_left(label(value, 26), 4.6, y)))
            marks.append((6.35, y))
        self.go({k.lit0: 1.0, k.reddot: 1.0}, on(*mini), self.ripple([X0, BASE], RED, 0.5), t=0.9)
        self.until_phrase("ամենահավանական հաշվետվությունն է")
        self.go(self.halo(red_name, tiny, color=RED), self.ripple([X0, BASE], RED, 0.7), t=1.3)
        self.until_phrase("ընդամենը մեկն է")
        a = self.new(ink_cross(marks[0]))
        self.go(on(a), self.halo(mini[0]), t=0.9)
        self.until_phrase("Հնարավոր հաշվետվությունների մեծ մասը")
        self.go(self.halo(possible, color=ORANGE), t=1.3)
        self.until_phrase("մեկ երկրորդի շուրջն է")
        most = self.new(at_left(tex(r">99{,}99\,\%", 34, ORANGE), 1.55, 0.05))
        self.go({k.zorg: 1.0, k.lit5: 1.0}, {most.op: win(1.0, 0.4, 1.0)}, t=1.0)
        self.until_phrase("բոլորը միասին էլ")
        never = self.new(at_left(tex(r"\approx 3{,}5\cdot 10^{-138}", 34, INK), 1.55, -0.60))
        c = self.new(ink_cross(marks[2]))
        self.go(on(never), {c.op: win(1.0, 0.5, 1.0)}, t=0.9)
        self.until_phrase("մեկ տասներորդի շուրջն է")
        self.go({k.zink: 1.0, k.lit1: 1.0}, t=1.0)
        self.until_phrase("Ճիշտ պատասխանը")
        b = self.new(ink_check(marks[1]))
        cap = self.caption(W["three_places"], x=1.2)
        self.go(on(b, cap), t=0.6)
        self.finish_beat(hold=0.8)
        self.clear_all()

    # ================================================================ surprise in bits

    def b_surprise(self):
        U = self.U = 1.08                                             # one bit
        xs = X0 + 0.25

        def draw(s, v):
            y = BASE + U * np.arange(5)
            s["axis"].put(join(strokes([[xs, BASE]], [[xs, BASE + U * 4.25]]), strokes(np.stack([0 * y + xs - 0.10, y], 1), np.stack([0 * y + xs, y], 1))),
                          stroke=(MUTED, 2.2, 0.9 * v.a))
            s["level"].put(upright(xs, BASE, BASE + U * v.level) if v.level > 0.01 else y[:0], BLUE, 6.0, v.a, glow=0.7)
            # the square: every halving is one bit
            side, x0, y0 = 3.0, -3.75, -1.35
            u = [float(clip01(v.halves - j)) for j in range(3)]
            w, tall = side * (1 - u[0] / 2) * (1 - u[2] / 2), side * (1 - u[1] / 2)
            s["square"].put(corners([[x0, y0], [x0 + side, y0], [x0 + side, y0 + side], [x0, y0 + side], [x0, y0]]), stroke=(INK, 2.4, 0.9 * v.a * v.square))
            s["lit"].put(boxes(x0, x0 + w, y0, y0 + tall), fill=(INK, 0.42 * v.a * v.square))
            cuts = [strokes([[x0 + side / 2, y0]], [[x0 + side / 2, y0 + side]])] * (u[0] > 0.02) + [
                strokes([[x0, y0 + side / 2]], [[x0 + side / 2, y0 + side / 2]])] * (u[1] > 0.02) + [
                strokes([[x0 + side / 4, y0]], [[x0 + side / 4, y0 + side / 2]])] * (u[2] > 0.02)
            s["cuts"].put(join(*cuts) if cuts else y[:0], stroke=(MUTED, 1.6, 0.7 * v.a * v.square))
        scale = self.scale4 = Drawn(draw, shapes=("axis", "square", "lit", "cuts"), glows=("level",), level=0.0, halves=0.0, square=0.0)
        ticks = self.ticks4 = self.new(*[at_right(tex(str(j), 30, MUTED), xs - 0.22, BASE + U * j) for j in range(5)],
                                       at_left(label(W["bit"], 24, MUTED), xs + 0.15, BASE + U * 4.25))
        self.beat("surprise")
        self.go(on(scale, ticks), t=0.8)
        self.until_phrase("բիթերով")
        self.go(self.ripple([xs + 0.35, BASE + U * 4.25], MUTED, 0.6), t=0.8)
        self.until_phrase("Որքան փոքր է արդյունքի")
        self.go({scale.k.square: 1.0}, t=0.8)
        self.until_phrase("մեկ երկրորդը")
        half = self.new(at_mid(tex(r"\tfrac12", 54), -0.15, 0.15))
        eighth = self.new(at_mid(tex(r"\tfrac18", 54), -0.15, 0.15))
        self.go({scale.k.halves: 1.0, scale.k.level: 1.0}, {half.op: win(1.0, 0.0, 0.5)}, t=0.9)
        self.until_phrase("մեկ ութերորդը")
        self.go({half.op: win(0.0, 0.0, 0.3), eighth.op: win(1.0, 0.6, 1.0)}, {scale.k.halves: 3.0, scale.k.level: 3.0}, t=1.8)
        self.until_phrase("լոգարիթմն է")
        name = self.new(at_left(label(W["surprise"], 34, BLUE), -3.75, 3.15))
        formula = self.new(at_left(tex(r"=\ \log_2\tfrac1u=-\log_2 u", 44), -1.55, 3.12))
        under = self.new(at_left(row(tex("u:", 36, MUTED), label(W["of_result"], 25, MUTED), buff=0.18), -1.00, 2.42))
        self.go(on(name, formula), t=0.7)
        self.go(on(under), t=0.5)
        self.until_phrase("Դրական արդյունքը")
        bars = {}
        for s_, x, v in (("+", 1.6, -log(P) / log(2)), ("-", 4.1, S0)):
            cell = self.new(frame(x - 0.31, x + 0.31, BASE - 0.82, BASE - 0.20, MUTED, 1.8, 0.06), at_mid(tex(s_, 38, INK if s_ == "+" else MUTED), x, BASE - 0.51))
            bar = Slab(x - 0.50, x + 0.50, BASE, BASE + 0.001, BLUE, fill=0.55)
            value = self.new(at_mid(tex(r"\approx 3{,}32" if s_ == "+" else r"\approx 0{,}152", 34, BLUE), x, BASE + U * v + 0.32))
            bars[s_] = (cell, bar, value, BASE + U * v)
        self.go({scale.k.square: 0.0, scale.k.level: 0.0}, off(eighth), t=0.5)
        cell, bar, value, top = bars["+"]
        self.go(on(cell, bar), {bar.y1: top}, {value.op: win(1.0, 0.7, 1.0)}, t=1.2)
        self.until_phrase("բացասականը, որին")
        cell, bar, value, top = bars["-"]
        self.go(on(cell, bar), {bar.y1: top}, {value.op: win(1.0, 0.6, 1.0)}, t=0.9)
        self.until_phrase("ընդամենը մոտ")
        high = bars["+"][3]

        def level(s, u, light):
            y = mix(high, top, float(soft((u - 0.15) / 0.65)))
            s["line"].put(corners([[1.0, y], [4.7, y]]), BLUE, 5.0, light, glow=1.4)
        self.go(self.moment(level, glows=("line",)), t=1.9)
        self.until_phrase("հարյուրերորդական բիթ")
        self.go(self.halo(value, color=BLUE), self.nod(value), t=1.1)
        self.finish_beat()
        self.go(off(name, formula, under, *[m for b in bars.values() for m in b[:3]]), t=0.6)

    # ================================================================ the average and the entropy

    def b_average(self):
        U, scale, ticks = self.U, self.scale4, self.ticks4
        xs = [-3.95 + 0.98 * i for i in range(10)]
        bits = [-log(P) / log(2) if c == "+" else S0 for c in EXAMPLE]
        strip = Cells(self, xs[0], BASE - 0.52, 0.62, pitch=0.98)
        ends = np.concatenate([[0], np.cumsum(bits)]) * U
        long, step = np.array(bits) * U, ends[-1] / 10
        x0, y0 = -4.15, 2.45

        def draw_bars(s, v):
            lie = np.array([getattr(v, f"a{i}") for i in range(10)])
            tall = np.maximum(long * v.rise, 1e-3)
            s["bars"].put(turned(mix(np.array(xs), x0 + ends[:-1] + long / 2, lie), mix(BASE + tall / 2, y0, lie), lie * np.pi / 2, tall / 2 - 0.012 * lie,
                                 mix(0.27, 0.21, lie)), fill=(BLUE, 0.55 * v.a * v.first), stroke=(BLUE, 2.0, 0.9 * v.a * v.first))
            up = np.array([getattr(v, f"b{i}") for i in range(10)])
            s["even"].put(turned(mix(x0 + step * (np.arange(10) + 0.5), np.array(xs), up), mix(y0, BASE + step / 2, up), (1 - up) * np.pi / 2, step / 2,
                                 mix(0.21, 0.27, up)), fill=(BLUE, 0.55 * v.a * v.second), stroke=(BLUE, 2.0, 0.9 * v.a * v.second))
        bars = Drawn(draw_bars, shapes=("bars", "even"), rise=0.0, first=1.0, second=0.0, **{f"{c}{i}": 0.0 for c in "ab" for i in range(10)})
        self.beat("average")
        self.until_phrase("Պացիենտներն անկախ են")
        self.go(on(*strip.plain, bars), strip.write(EXAMPLE), {bars.k.rise: 1.0}, t=1.1)
        self.until_phrase("զարմանքի բիթերը՝ գումարվում")
        self.go({getattr(bars.k, f"a{i}"): win(1.0, 0.04 * i, 0.04 * i + 0.6) for i in range(10)}, t=2.2)
        self.until_phrase("Պատահական հաշվետվության")
        random = self.new(at_left(label(W["random_report"], 26), xs[0] - 0.31, BASE - 1.12))
        self.go(on(random), t=0.5)
        self.until_phrase("պացիենտների թվի վրա")
        tenth = self.new(at_left(tex(":10", 44), x0 + ends[-1] + 0.3, y0))
        self.go({bars.k.first: 0.0, bars.k.second: 1.0}, on(tenth), t=0.6)
        self.go({getattr(bars.k, f"b{i}"): win(1.0, 0.04 * i, 0.04 * i + 0.6) for i in range(10)}, t=1.9)

        # all reports instead of this one: the distribution of the average surprise, on its side
        V = 3.0                                                       # one bit in this picture
        xa = X0 + 0.25

        def draw(s, v):
            n = 10.0 ** v.logn
            y = BASE + V * np.array([0, 0.5, 1.0, 1.5])
            s["axis"].put(join(strokes([[xa, BASE]], [[xa, BASE + V * 1.7]]), strokes(np.stack([0 * y + xa - 0.10, y], 1), np.stack([0 * y + xa, y], 1))),
                          stroke=(MUTED, 2.2, 0.9 * v.a))
            stop = (10, 100, 1000)[int(np.argmin([abs(v.logn - e) for e in (1, 2, 3)]))]
            long = 5.6 / float(mass(n, P))
            kk = np.arange(int(0.45 * stop) + 1) / stop
            yy, w = BASE + V * surprise(kk), V * SLOPE / stop * (0.42 if stop == 10 else 0.5)
            m = long * mass(stop, kk)
            see = m > 0.01
            s["bars"].put(boxes(xa, xa + m[see], yy[see] - w, yy[see] + w), fill=(INK, 0.34 * v.a * v.cols * v.show))
            q = np.linspace(0, 0.45, 901)
            m = long * mass(n, q)
            q, m = q[m > 0.012], m[m > 0.012]
            pts = np.stack([xa + m, BASE + V * surprise(q)], 1)
            s["area"].put(corners(np.vstack([pts, [[xa, pts[-1, 1]], [xa, pts[0, 1]], pts[0]]])), fill=(INK, 0.30 * v.a * v.hull * (1 - v.cols) * v.show))
            s["line"].put(corners(pts), INK, 3.0, v.a * v.hull * v.show, glow=0.5 + v.flash)
            yh = BASE + V * H
            cut = np.linspace(xa, xa + 8.6, 73)
            s["mean"].put(strokes(np.stack([cut[:-1:2], 0 * cut[:-1:2] + yh], 1), np.stack([cut[1::2], 0 * cut[1::2] + yh], 1)), stroke=(INK, 2.4, v.mean * v.a))
            s["red"].put(strokes([[xa, BASE + V * S0]], [[xa + 2.0, BASE + V * S0]]), RED, 3.4, v.red * v.a, glow=0.6)
        haze = Drawn(draw, shapes=("axis", "bars", "area", "mean"), glows=("line", "red"), logn=1.0, cols=1.0, hull=0.0, show=0.0, mean=0.0, red=0.0, flash=0.0)
        marks = self.new(*[at_right(tex(t, 30, MUTED), xa - 0.22, BASE + V * v) for t, v in (("0", 0), ("0{,}5", 0.5), ("1", 1), ("1{,}5", 1.5))],
                         at_left(label(W["bits"], 24, MUTED), xa + 0.15, BASE + V * 1.72))
        name = self.new(at_left(label(W["all_reports"], 26), 0.9, BASE + V * 1.05))
        n = Patients(self, N_TOP)
        self.until_phrase("Երբ պացիենտները շատ են", lead=0.9)
        haze.k.show.set_value(1.0)
        self.go({m.op: win(0.0, 0.0, 0.45) for m in (*strip.every(), bars, tenth, random, scale, ticks)}, {m: win(v, 0.5, 1.0) for m, v in n.show(10).items()},
                {haze.op: win(1.0, 0.5, 1.0), marks.op: win(1.0, 0.5, 1.0), name.op: win(1.0, 0.5, 1.0)}, t=1.1)
        self.wait(1.0)
        self.go({haze.k.cols: win(0.0, 0.0, 0.2), haze.k.hull: win(1.0, 0.03, 0.25), haze.k.logn: win(3.0, 0.08, 1.0, ease_in_out_sine)}, n.run(10, 1000), t=1.9)
        self.go({haze.k.cols: 1.0}, n.show(1000), t=0.3)
        self.until_phrase("մոտ է իր մաթսպասմանը")
        self.go({haze.k.flash: 0.9}, t=0.5)
        self.until_phrase("մեծ թվերի օրենքն է")
        law = self.new(at_left(label(W["lln"], 30), 0.9, BASE + V * 1.30))
        self.go(on(law), {haze.k.flash: 0.2}, t=0.6)
        self.until_phrase("Մաթսպասումը")
        formula = self.new(at_left(parts((r"0{,}1\cdot", INK), (r"3{,}32", BLUE), (r"+\,0{,}9\cdot", INK), (r"0{,}152", BLUE), (r"\approx 0{,}469", INK), size=38),
                                   0.9, BASE + V * 0.72))
        self.go({haze.k.mean: 1.0}, on(formula), t=0.8)
        self.until_phrase("կոչվում է էնտրոպիա")
        mean = self.new(at_left(row(label(W["entropy"], 32), tex(r"H\approx 0{,}469", 42), buff=0.3), 0.9, BASE + V * 0.33))
        self.go(on(mean), t=0.7)
        self.finish_beat()
        low = self.new(at_left(row(label(" ".join(W["all_negative"]), 24, RED), tex(r"\approx 0{,}152", 32, RED), buff=0.2), xa + 2.2, BASE + V * S0 - 0.02))
        self.go({haze.k.red: 1.0}, on(low), t=0.7)
        self.wait(1.8)
        self.clear_all()

    # ================================================================ how many: the arch and its roof

    def b_roof(self):
        st, k = self.st, self.st.k
        st.set(all=0, logn=3, lq=0, bit=BIT, strip=0, tall=1, up=0, ua=1, ink=1, org=1, red=1, cols=1, hull=1, irise=1, orise=1, scale=1, axis=1,
               name=1, t2=0, t3=0, lit0=0, lit1=0, lit5=0, reddot=0, zorg=0, zink=0, feet=0, open=0, upv=0, bits=0, dots=0, roof=0, roofa=1,
               stairs=0, line=0, linea=1, lift=0, touch=0, strings=0, thread=0, hit=0, redline=0, calm=0, band=0, lens=0, lensa=0)
        possible = self.new(at_mid(label(W["possible"], 26, ORANGE), st.qx(0.5) + 0.4, BASE + 0.64 * PEAK1 + 0.42))
        get = self.new(at_left(label(W["get"], 26, INK), -3.55, BASE + PEAK1 - 0.25))
        n = Patients(self, N_TOP)
        self.go({k.all: 1.0}, on(possible, get), n.show(1000), t=0.6)
        self.wait(0.9)
        self.beat("roof")
        self.until_phrase("քանի՞սն են հաշվետվությունները")
        self.go({k.strip: 1.0, k.up: 1.0}, off(possible, get), n.hide(), t=1.6)
        self.get_low = self.new(at_left(label(W["get"], 26, INK), -3.55, BASE + 0.66))
        n = self.n = Patients(self, N_LOW)
        self.go(on(self.get_low), n.show(1000), t=0.4)

        # one column alone: its part of all reports, the number, the logarithm of the number per patient
        self.until_phrase("Դա էլ չափենք բիթերով")
        top = UBASE + st.unit() * 0 + PEAK1 * float(crowd(1000, 0.5) / mass(1000, P))
        spot = Drawn(lambda s, v: s["dot"].put(st.qx(0.5), v.y, 0.085, ORANGE, v.a, glow=1.0), dots=("dot",), y=top)
        fx, fy = 3.75, 2.85
        f1 = self.new(at_mid(parts((r"\frac{1}{2^{1000}}", MUTED), (r"\binom{1000}{500}", ORANGE), (r"\approx 0{,}025", INK), size=36), fx, fy))
        f3 = self.new(at_mid(parts((r"\frac{1}{1000}\log_2", INK), (r"\binom{1000}{500}", ORANGE), (r"\approx 0{,}995", INK), size=36), fx, fy))
        self.go(on(spot), {f1.op: win(1.0, 0.0, 0.5)}, self.ripple([st.qx(0.5), top], ORANGE, 0.6), t=0.7)
        self.until_phrase("քանակի լոգարիթմը")
        self.swap(f1, f3, 0.9, {k.upv: 1.0, k.bits: 1.0, k.scale: 0.0})
        bits = self.bits = self.new(at_left(label(W["bits"], 22, MUTED), X0 + 0.2, TOP_Y))
        self.go({spot.k.y: UBASE + BIT * 0.9947}, on(bits), t=0.9)
        self.until_phrase("Յուրաքանչյուր մասնաբաժնի համար")
        general = self.new(at_mid(parts((r"\frac{1}{n}\log_2", INK), (r"\binom{n}{k}", ORANGE), size=36), fx, fy))
        self.many = self.new(at_mid(label(W["many"], 26, ORANGE), st.qx(0.905), 1.24))
        self.go({k.cols: win(0.0, 0.0, 0.15), k.feet: win(1.0, 0.0, 0.45, ease_in_out_sine), k.open: win(1.0, 0.25, 1.0), f3.op: win(0.0, 0.0, 0.3),
                 general.op: win(1.0, 0.4, 0.7), self.many.op: win(1.0, 0.75, 1.0), spot.op: win(0.0, 0.7, 1.0)}, t=2.4)
        self.until_phrase("նարնջագույն կետ")
        why = self.caption(W["see_points"], 28)
        self.go({k.logn: win(2.0, 0.1, 1.0, ease_in_out_sine), k.dots: win(1.0, 0.55, 1.0), k.hull: win(1.0, 0.0, 1.0)}, on(why), n.run(1000, 100), t=1.2)
        self.go({k.cols: 1.0, k.org: 0.0}, n.show(100), t=0.3)
        self.until_phrase("ոչ մի կետ այս կորից վերև չէ")
        self.go({k.roof: 1.0}, t=1.5, rate=ease_in_out_sine)
        self.go(off(why), t=0.4)

        # why: other patients, for whom exactly this share is the usual one
        self.until_phrase("Պատկերացնենք ուրիշ անկախ պացիենտների")
        q0 = 0.45
        dot = st.at(q0, float(log2_binom(100, q0)) / 100)
        guide = VMobject(stroke_color=ORANGE, stroke_width=2.2, stroke_opacity=0.85)
        ys = np.linspace(BASE, dot[1] - 0.1, 41)
        guide.points = upright(dot[0], ys[:-1:2], ys[1::2])
        pick = self.new(guide, at_left(tex(r"q=\tfrac kn", 36, ORANGE), dot[0] + 0.15, -0.22))
        figures = [person(-4.55 + 0.56 * i, 2.62, 0.62) for i in range(10)]
        signs = [tex("q", 26, ORANGE).move_to([-4.55 + 0.56 * i, 2.32, 0]) for i in range(10)]
        crowd_ = self.new(*figures)
        signs = [self.new(m) for m in signs]
        title = self.new(at_left(label(W["others"], 24), 1.05, 3.28))
        self.go(off(general, bits), on(pick), self.ripple(dot, ORANGE, 0.5), t=0.7)
        self.go(on(crowd_, title), t=0.8)
        self.until_phrase("անկախ պացիենտների")
        self.go(self.walk(-4.55, 0.49, 2.70, 0.56, 0.74, steps=10), t=1.8)
        self.until_phrase("լինելու հավանականությունը")
        self.go(self.halo(pick[1], color=ORANGE), t=1.2)
        self.until_phrase("ճիշտ մեր մասնաբաժինն է")
        self.go(self.halo(pick[1], color=ORANGE, b=0.4), {m.op: win(1.0, 0.05 * i + 0.48, 0.05 * i + 0.54) for i, m in enumerate(signs)},
                *[self.flight(pick[1][0][0], m[0], 0.05 * i, 0.05 * i + 0.52) for i, m in enumerate(signs)], t=1.9)
        self.until_phrase("այս հաշվետվությունները")
        self.go(self.comet([[dot[0], BASE], dot[:2]], ORANGE), self.ripple(dot, ORANGE, 0.8), t=1.3)

        # one square is the probability of one of these reports for the other patients (as in `few`; not to scale)
        x0, y0, side, cols = 1.05, -0.44, 1.50, 6
        size = side / cols

        def draw(s, v):
            s["frame"].put(corners([[x0, y0], [x0 + side, y0], [x0 + side, y0 + side], [x0, y0 + side], [x0, y0]]), stroke=(INK, 2.2, 0.9 * v.a * v.box))
            m = int(round(v.count))
            a, b = np.arange(m) % cols, np.arange(m) // cols
            s["blocks"].put(boxes(x0 + size * a + 0.025, x0 + size * (a + 1) - 0.025, y0 + size * b + 0.025, y0 + size * (b + 1) - 0.025) if m else np.zeros((0, 3)),
                            fill=(INK, 0.40 * v.a), stroke=(INK, 1.2, 0.7 * v.a))
        area = Drawn(draw, shapes=("frame", "blocks"), count=0.0, box=0.0)
        self.until_phrase("հավասարահավանական են")
        one = self.new(at_left(tex(r"q^k(1-q)^{n-k}=2^{-n\,h(q)}", 38), 1.05, 2.70))
        self.go(on(one, area), {area.k.count: win(6.0, 0.1, 1.0, linear)}, t=1.0)
        self.until_phrase("հավանականությունների գումարը")
        most = self.new(at_left(label(W["at_most_1"], 24), x0 + side + 0.16, y0 + 0.18))
        self.go({area.k.box: win(1.0, 0.0, 0.3), area.k.count: win(28.0, 0.2, 1.0, linear)}, on(most), t=1.3)
        both = self.new(at_left(parts((r"\tbinom nk", ORANGE), (r"\cdot 2^{-n\,h(q)}\le 1", INK), size=40), 1.05, 2.04))
        self.go(on(both), t=0.7)
        self.until_phrase("վերին եզրը")
        bound = self.new(at_left(parts((r"\tfrac1n\log_2\tbinom nk", ORANGE), (r"\le h(q)", INK), size=40), 1.05, 2.04))
        self.swap(both, bound, 0.8, self.ripple(dot, ORANGE, 0.5))
        self.until_phrase("կորի բարձրությունն")
        height = VGroup(label(W["entropy"], 27, ORANGE), tex(r"h(q)=-q\log_2 q", 38, ORANGE), tex(r"-\,(1-q)\log_2(1-q)", 38, ORANGE)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        height[2].shift(RIGHT * 0.76)
        height = self.new(at_left(height, -0.55, 0.36))
        self.go({area.op: win(0.0, 0.0, 0.35), most.op: win(0.0, 0.0, 0.35), pick.op: win(0.0, 0.0, 0.35), height.op: win(1.0, 0.4, 1.0)}, {k.roofa: 1.0}, self.ripple(st.at(q0, h(q0)), ORANGE, 0.5), t=0.8)
        self.finish_beat()
        self.go(off(pick, crowd_, *signs, title, one, bound, height), on(bits), t=0.7)

    # ================================================================ how rare: the line, and the gap

    def b_gap(self):
        st, k, n = self.st, self.st.k, self.n
        self.beat("gap")
        self.until_phrase("որքա՞ն հազվադեպ է")
        red_name = self.red_low = self.red_name()
        low = self.new(at_right(tex(r"\approx 0{,}152", 28, RED), X0 - 0.17, st.at(0, S0)[1]))
        self.go({k.redline: 1.0, k.lit0: 1.0}, on(red_name, low), self.ripple(st.at(0, S0), RED, 0.5), t=0.8)
        self.until_phrase("ավելացնում է նույնքան բիթ")
        step = self.new(at_left(tex(r"+\tfrac1n\log_2 9", 36, BLUE), -4.75, 1.62))
        self.go({k.stairs: 1.0}, {step.op: win(1.0, 0.0, 0.25)}, t=2.1, rate=ease_in_out_sine)
        self.until_phrase("սա ուղիղ է")
        rare = lines(W["rare_2"], 24, BLUE, 0.10)
        rare.shift(np.array([st.qx((1.40 - S0) / SLOPE) - 0.38, st.at(0, 1.40)[1], 0]) - rare[0].get_right())
        rare[1].align_to(rare[0], LEFT)
        self.rare = self.new(rare)
        self.go({k.line: 1.0}, off(step, low), {self.rare.op: win(1.0, 0.5, 1.0)}, t=1.2)
        self.until_phrase("Նայենք մեկ հինգերորդին")
        q5 = 0.2
        guide = VMobject(stroke_color=INK, stroke_width=2.0, stroke_opacity=0.7)
        ys = np.linspace(UBASE, st.at(q5, float(surprise(q5)))[1], 41)
        guide.points = upright(st.qx(q5), ys[:-1:2], ys[1::2])
        five = self.new(guide)
        self.go({k.logn: win(3.0, 0.1, 1.0, ease_in_out_sine), k.cols: win(0.0, 0.0, 0.2), k.t2: 1.0}, on(five), n.run(100, 1000), t=1.5)
        self.go({k.cols: 1.0}, n.show(1000), t=0.4)
        self.until_phrase("Քանակը բազմապատկենք")
        product = self.new(at_left(parts((r"2^{\,1000\cdot 0{,}717}", ORANGE), (r"\cdot\,2^{-1000\cdot 0{,}786}", BLUE), size=36), -2.50, 0.48))
        self.go(on(product), t=0.7)
        self.until_phrase("ուղղի և կետի տարբերությունն է")
        st.lens_q, st.lens_at, st.lens_w0 = q5, (4.35, 2.72), 0.05
        st.set(lens=0, lflat=0, lwide=0, lgap=0, lto=0, ledge=0, ldelta=0)
        self.go({k.lensa: win(1.0, 0.0, 0.3), k.lens: 1.0}, t=1.3)
        less = self.new(at_left(parts((r"0{,}786", BLUE), ("-", INK), (r"0{,}717", ORANGE), (r"\approx 0{,}069", INK), size=38), -2.95, -0.22))
        d1 = self.new(at_right(tex(r"0{,}069", 32), 4.20, 3.18))
        self.go({k.lgap: 1.0}, on(less, d1), t=0.8)
        self.until_phrase("մոտ վաթսունինը")
        self.go(self.halo(less[0][3], d1), t=1.3)
        self.until_phrase("մեկ պացիենտի հաշվով")
        self.go(self.halo(self.bits), t=1.3)
        self.until_phrase("հազար պացիենտի դեպքում")
        times = self.new(at_left(tex(r"1000\cdot 0{,}069\approx 69", 38), 1.25, -0.22))
        self.go(on(times), self.halo(n.now), t=1.2)
        self.until_phrase("այդ բոլոր հաշվետվությունների")
        self.go(self.halo(product[0][0], color=ORANGE), t=1.4)
        self.until_phrase("հավանականությունը միասին")
        self.go(self.halo(product), t=1.4)
        self.until_phrase("երկուսի մինուս")
        result = self.new(tex(r"\approx 2^{-69}", 36).next_to(product, RIGHT, buff=0.16).align_to(product, DOWN))
        self.go(on(result), t=0.6)
        self.until_phrase("վաթսունիններորդ աստիճանն")
        self.go(self.halo(result, times), self.nod(result), t=1.4)
        self.until_phrase("Ապացույցի համար")
        q = np.linspace(0, 1, 201)
        self.go(self.comet(np.stack([st.qx(q), UBASE + BIT * entropy(q)], 1), ORANGE), t=1.4)
        self.until_phrase("ավելի փոքր տարբերությունը")
        d2 = self.new(at_right(tex(r"0{,}064", 32), 4.20, 3.18))
        bound = self.new(tex(r"\le 2^{-64}", 36).next_to(result, RIGHT, buff=0.16).align_to(result, DOWN))
        less_2 = self.new(at_left(parts((r"0{,}786", BLUE), ("-", INK), (r"0{,}722", ORANGE), (r"\approx 0{,}064", INK), size=38), -2.95, -0.22))
        times_2 = self.new(at_left(tex(r"1000\cdot 0{,}064\approx 64", 38), 1.25, -0.22))
        self.go({k.lto: 1.0, d1.op: win(0.0, 0.0, 0.4), d2.op: win(1.0, 0.5, 1.0), less.op: win(0.0, 0.0, 0.4), less_2.op: win(1.0, 0.5, 1.0)}, t=1.2)
        self.go({times.op: win(0.0, 0.0, 0.4), times_2.op: win(1.0, 0.4, 0.8), bound.op: win(1.0, 0.6, 1.0)}, t=1.1)
        self.finish_beat(hold=0.5)
        self.go(off(product, less_2, times_2, result, bound, d2, five), {k.lensa: 0.0, k.t2: 0.0}, t=0.7)

    # ================================================================ the high point: they touch

    def b_touch(self):
        st, k = self.st, self.st.k
        st.set(lens=0, lgap=0, lto=0)
        self.beat("touch")
        self.go({k.calm: 1.0}, on(self.get_low, self.rare, self.many, self.red_low, self.bits, a=0.35), {self.n.name.op: 0.35, self.n.now.op: 0.35}, t=1.0)
        self.until_phrase("շոշափում է")
        at = st.at(P, H)
        cap = self.caption(W["touches"])
        self.go({k.touch: 1.0, k.lit1: 1.0}, on(cap), self.ripple(at, INK, 0.95), t=1.3)
        self.until_phrase("նույն բարձրությունը")
        same = self.new(at_left(parts((r"s(0{,}1)", BLUE), ("=", INK), (r"h(0{,}1)", ORANGE), (r"=H\approx 0{,}469", INK), size=38), -2.30, 0.78))
        self.go(on(same), t=0.7)
        self.until_phrase("նույն թեքությունը")
        d = np.array([WIDE, BIT * SLOPE])
        d /= np.linalg.norm(d)

        def draw(s, v):
            s["line"].put(corners([at[:2] - d * 1.25 * v.u, at[:2] + d * 1.25 * v.u]), INK, 5.0, v.a, glow=0.9)
        common = Drawn(draw, glows=("line",), u=0.05)
        slopes = self.new(at_left(parts(("s'(q)", BLUE), (r"=\log_2 9", INK), size=38), -2.30, 0.05))
        slope_h = self.new(at_left(parts((r"h'(0{,}1)", ORANGE), (r"=\log_2\tfrac{0{,}9}{0{,}1}=\log_2 9", INK), size=38), 0.42, 0.05))
        self.go(on(common, slopes, slope_h), {common.k.u: 1.0}, t=0.9)
        self.until_phrase("Իսկ կորն ամենուր")
        st.lens_q, st.lens_at, st.lens_w0, st.lens_bit = P, (4.35, 2.72), 0.05, 95.0
        self.go({common.op: win(0.0, 0.0, 0.3), k.lensa: win(1.0, 0.0, 0.3), k.lens: 1.0}, t=1.2)
        self.go({k.lflat: 1.0}, t=0.7, rate=ease_in_out_sine)
        self.go({k.lwide: 1.0}, t=1.2, rate=ease_in_out_sine)
        self.until_phrase("մնացած բոլոր տեղերում")
        self.go({k.lensa: 0.0}, off(same, slopes, slope_h, cap), t=0.5)
        self.go({k.strings: 1.0}, t=1.6, rate=ease_in_out_sine)
        self.until_phrase("Այն, ինչ ստանում ենք")
        self.go({k.calm: 0.0}, on(self.get_low, self.rare, self.many, self.red_low, self.bits), {self.n.name.op: 1.0, self.n.now.op: 1.0}, t=0.6)
        cap = self.around = self.caption(W["around"])
        self.go({k.thread: 1.0}, on(cap), t=1.1, rate=ease_in_out_sine)
        self.until_phrase("այս կետի շուրջն է")
        self.go({k.hit: 1.0}, self.ripple([st.qx(P), BASE + 0.5], INK, 0.9), t=0.6)
        self.go({k.hit: 0.25}, t=1.2)
        self.finish_beat(hold=0.8)

    # ================================================================ the band

    def b_band(self):
        st, k = self.st, self.st.k
        # closer: the shares 0 to 0,25 fill the axis, the bits grow
        self.go(off(self.around, self.many, self.rare, self.get_low), self.n.hide(), {k.thread: 2.0, k.name: 0.0, k.stra: 0.0}, t=0.4)
        self.beat("band")
        self.go({k.lq: float(np.log(0.25)), k.bit: 3.5, k.t2: win(1.0, 0.5, 1.0)}, t=1.5, rate=ease_in_out_sine)
        self.until_phrase("շատ փոքր է")
        self.get_low = self.new(at_left(label(W["get"], 24, INK), X0 + 0.12, BASE + 0.66))
        self.n = Patients(self, (1.15, -1.00))
        self.go({k.stra: 1.0, k.name: 1.0}, on(self.get_low), self.n.show(1000), self.ripple(st.at(P, H), INK, 0.7), t=0.7)
        self.until_phrase("բազմապատկում է այն")
        power = VGroup(tex("2", 46), row(tex(r"-n\,\cdot", 30), label(W["gap"], 22, BLUE), buff=0.08))
        power[1].next_to(power[0], RIGHT, buff=0.05).shift(UP * 0.24)
        power = self.new(at_left(power, 1.7, 0.55))
        self.go(on(power), t=0.7)
        self.until_phrase("ցանկացած լայնության շերտ")
        st.set(bandw=0.015, bandy=2.75, banda=1)
        self.go({k.band: 1.0}, t=0.9)
        self.go({k.bandw: 0.037}, t=0.8)
        self.go({k.bandw: EPS_Q}, t=0.7)
        edges = self.new(at_mid(tex(r"0{,}1\pm 0{,}0315", 30), st.qx(P), 3.02))
        self.go(on(edges), t=0.4)
        self.until_phrase("այս թվից փոքր չէ")
        st.lens_q, st.lens_at, st.lens_w0, st.lens_bit, st.lens_source = P, (3.75, 0.50), 0.06, 92.0, False
        st.set(lens=0, lflat=0, lwide=0, lgap=0, ledge=0, ldelta=0)
        self.go({k.lensa: win(1.0, 0.0, 0.3), k.lens: 1.0, k.lflat: win(1.0, 0.45, 1.0), power.op: win(0.0, 0.0, 0.3)}, t=1.3)
        self.go({k.lwide: 1.0}, t=0.9)
        self.go({k.ledge: 1.0}, t=0.5)
        (left, right), depth = st.lens_edges
        g1 = self.new(at_right(tex(r"0{,}0089", 26), left[0] - 0.10, left[1] - 0.36))
        g2 = self.new(at_left(tex(r"0{,}0073", 26), right[0] + 0.10, right[1] - 0.30))
        self.go(on(g1, g2), t=0.4)
        self.go({k.ldelta: 1.0}, t=0.6)
        delta = self.new(at_mid(tex(r"\delta>0", 32), st.lens_at[0], st.lens_delta_y - 0.30))
        self.go(on(delta), t=0.4)
        self.until_phrase("էն գումարած մեկն են")
        outside = self.new(at_left(label(W["outside"], 28), -5.1, 2.70))
        count = self.new(at_left(tex(r"\le\,(n+1)", 42), -5.1, 2.10))
        self.go(on(outside, count), t=0.5)
        self.until_phrase("դրսում մնացածների")
        xa, xb = st.qx(P - EPS_Q), st.qx(P + EPS_Q)

        def beyond(s, u, light):
            s["area"].put(boxes([X0, xb], [xa, X0 + WIDE], BASE, 2.75), fill=(INK, 0.09 * light))
        self.go(self.moment(beyond, shapes=("area",)), self.halo(outside), t=2.0)
        self.until_phrase("ձգտում է զրոյի")
        rest = self.new(at_left(tex(r"\cdot\,2^{-n\delta}\to 0", 42), -4.72, 1.48))
        self.go(on(rest), t=0.6)

        # the band stays, the bell narrows: big, from ten patients on
        self.until_phrase("Շերտը մնում է տեղում")
        self.go(off(g1, g2, delta, edges, self.bits), self.n.hide(), {self.get_low.op: 0.0, k.lensa: 0.0, k.ua: 0.0, k.ink: 0.0}, t=0.4)
        st.lens_source = True
        st.set(strip=0, logn=2, cols=1, hull=0, irise=0, scale=0)
        self.go({k.ink: 1.0, k.irise: 1.0, k.scale: 1.0, k.bandy: BASE + PEAK1 + 0.45}, t=0.7)
        head = self.new(at_right(label(W["in_band"], 28), 6.25, 3.20))
        table = []
        for i, (m, share) in enumerate(((100, "76"), (1000, r"99{,}9"))):
            y = 2.45 - 0.78 * i
            table.append(self.new(at_right(tex(f"n={m}", 42, INK), 4.15, y), at_left(tex(rf"\approx {share}\,\%", 42), 4.50, y)))
        self.go(on(head, table[0]), {k.hull: 1.0}, t=0.4)
        self.wait(0.6)
        self.go({k.cols: win(0.0, 0.0, 0.25), k.logn: win(3.0, 0.05, 1.0, ease_in_out_sine)}, t=2.3)
        self.go({k.cols: 1.0}, on(table[1]), t=0.4)
        self.until_phrase("ճիշտ հարյուր դրականի")
        exact = self.new(at_left(row(label(W["exactly"], 26), tex(r"\approx 4{,}2\,\%", 36), buff=0.2), st.qx(P + EPS_Q) + 0.2, 1.0))
        lead = VMobject(stroke_color=INK, stroke_width=2.0, stroke_opacity=0.8)
        lead.points = strokes([[st.qx(P) + 0.06, 1.0]], [[st.qx(P + EPS_Q) + 0.1, 1.0]])
        lead = self.new(lead)
        self.go({k.one: 1.0}, on(exact, lead), t=0.6)
        self.until_phrase("մոտ չորս տոկոս")
        self.go({k.one: 0.3}, t=0.4)
        self.go({k.one: 1.0}, self.halo(exact), t=1.2)
        self.finish_beat(hold=0.6)
        self.go(off(head, *table, exact, lead, outside, count, rest), {k.one: 0.0}, t=0.6)

    # ================================================================ typical

    def b_typical(self):
        st, k = self.st, self.st.k
        self.beat("typical")
        name = self.new(at_mid(label(W["typical_report"], 28), st.qx(P), 3.25))
        self.go({k.ink: 0.0, k.scale: 0.0}, t=0.3)
        st.set(strip=1, up=1, stra=0, thread=0, hit=0.0)
        self.go({k.ink: 1.0, k.ua: 1.0, k.bandy: 2.95}, on(name), t=0.9)
        self.until_phrase("էնտրոպիայից տարբերվում է")
        self.go({k.bits: 0.0}, t=0.3)
        ys = {s_: st.at(0, H + e)[1] for s_, e in (("+", 0.1), ("0", 0.0), ("-", -0.1))}
        letters = [self.new(at_right(tex(t, 32), X0 - 0.16, ys[c])) for t, c in ((r"H+\varepsilon", "+"), ("H", "0"), (r"H-\varepsilon", "-"))]
        self.go(on(letters[1]), {k.eps: 1.0}, {letters[0].op: win(1.0, 0.6, 1.0), letters[2].op: win(1.0, 0.6, 1.0)}, t=1.3)
        self.until_phrase("ոչ ավելի, քան էպսիլոնով")
        eps = self.new(at_left(tex(r"\varepsilon>0", 40), 1.25, 0.48))
        self.go(on(eps), {k.bandw: EPS_Q * 1.12}, t=0.5)
        self.go({k.bandw: EPS_Q}, t=0.5)
        self.until_phrase("մեկ տասներորդ բիթ")
        value = self.new(at_left(tex(r"\varepsilon=0{,}1", 40), 1.25, 0.48))
        numbers = [self.new(at_right(tex(t, 32), X0 - 0.16, ys[c])) for t, c in ((r"\approx 0{,}569", "+"), (r"\approx 0{,}369", "-"))]
        self.go({eps.op: win(0.0, 0.0, 0.45), value.op: win(1.0, 0.45, 1.0)}, {letters[0].op: win(0.0, 0.0, 0.45), letters[2].op: win(0.0, 0.0, 0.45),
                numbers[0].op: win(1.0, 0.45, 1.0), numbers[1].op: win(1.0, 0.45, 1.0)}, t=0.8)
        self.until_phrase("վաթսունինից")
        ends = [self.new(at_mid(tex(t, 32), st.qx(m / 1000) + dx, BASE - 0.36)) for t, m, dx in (("69", 69, -0.05), ("131", 131, 0.05))]

        def draw(s, v):
            q = P + EPS_Q * (2 * v.u - 1)
            x, y = st.at(q, float(surprise(q)))[:2]
            ys = np.linspace(BASE, y, 47)
            s["fall"].put(upright(x, ys[:-1:2], ys[1::2]), stroke=(INK, 2.2, 0.75 * v.a))
            s["dot"].put(x, y, 0.09, INK, v.a, glow=1.0)
        walk = Drawn(draw, shapes=("fall",), dots=("dot",), u=0.0)
        self.go(on(ends[0], walk), {k.name: 0.0}, t=0.5)
        self.go({walk.k.u: 1.0}, {ends[1].op: win(1.0, 0.75, 1.0)}, t=2.2, rate=ease_in_out_sine)
        self.go(off(walk), t=0.4)
        self.until_phrase("դրանց ընդհանուր հավանականությունը")

        def adds_up(s, u, light):
            q = np.linspace(P - EPS_Q, mix(P - EPS_Q, P + EPS_Q, float(soft(u / 0.8))), 90)
            y = BASE + st.unit() * mass(1000, q)
            s["area"].put(corners(np.vstack([np.stack([st.qx(q), y], 1), [[st.qx(q[-1]), BASE], [st.qx(q[0]), BASE], [st.qx(q[0]), y[0]]]])), fill=(INK, 0.45 * light))
            s["front"].put(upright(st.qx(q[-1]), BASE, y[-1] + 0.05), INK, 2.6, light, glow=0.8)
        self.go(self.moment(adds_up, shapes=("area",), glows=("front",)), t=2.4)
        self.until_phrase("իննսունինն ամբողջ ինը")
        share = self.new(at_left(tex(r"\approx 99{,}9\,\%", 38), 1.0, BASE + 0.75))
        thousand = self.new(at_left(tex("n=1000", 38), 3.6, BASE + 0.75))
        self.go(on(share, thousand), {k.hit: 0.6}, t=0.6)
        self.go({k.hit: 0.0}, t=0.6)
        self.until_phrase("Առանձին հավանականությունները")
        lo, hi = st.at(P - EPS_Q, H - 0.1), st.at(P + EPS_Q, H + 0.1)
        dots = [Drawn(lambda s, v, at=at: s["dot"].put(at[0], at[1], 0.075, INK, v.a, glow=0.8), dots=("dot",)) for at in (lo, hi)]
        far = [self.new(at_right(tex(r"\approx 2^{-371}", 36), lo[0] - 0.15, lo[1] + 0.42)), self.new(at_left(tex(r"\approx 2^{-567}", 36), hi[0] + 0.35, hi[1] - 0.38))]
        both = self.new(at_left(tex(r"2^{-n(H+\varepsilon)}\le P\le 2^{-n(H-\varepsilon)}", 38), 1.25, -0.14))
        self.go(on(*dots), self.ripple(lo, INK, 0.8), self.ripple(hi, INK, 0.8), self.halo(*ends, pad=0.20, strength=0.28), t=1.4)
        self.until_phrase("հսկայական թվով անգամ")
        self.go(on(*far), t=0.6)
        self.go(on(both), t=0.5)
        self.until_phrase("իրար մոտ է միայն")
        self.go(self.halo(numbers[0], letters[1], numbers[1]), t=1.0)
        self.until_phrase("միջին զարմանքը")
        self.go(self.comet([lo, hi], INK, length=0.5, width=10), t=1.2)
        self.until_phrase("«բոլորը բացասական» հաշվետվությունը")
        self.go(self.halo(self.red_low, color=RED), self.ripple(st.at(0, S0), RED, 0.8), t=1.3)
        self.until_phrase("մեր օրինակում տիպական չէ")
        example = self.new(at_left(row(label(W["in_example"], 26, MUTED), tex(r"p=0{,}1,\ \varepsilon=0{,}1", 36), buff=0.2), 1.25, 0.48))
        low = self.new(at_right(tex(r"\approx 0{,}152", 32, RED), X0 - 0.16, st.at(0, S0)[1]))
        self.go({value.op: 0.0, example.op: win(1.0, 0.4, 1.0)}, on(low), self.ripple(st.at(0, S0), RED, 0.8), t=0.9)
        self.go({k.redline: 1.0}, self.ripple(st.at(0, S0), RED, 0.8), t=0.9)
        self.finish_beat(hold=0.4)
        self.clear_all()

    # ================================================================ few typical reports

    def cells_1000(self, y, tall=0.44):
        """A thousand cells in one line; only the first `count` of them are there."""
        x0, wide = -5.0, 10.4

        def draw(s, v):
            m = int(round(v.count))
            x = x0 + wide * np.arange(m) / 1000
            w = wide / 1000 * 0.32
            s["cells"].put(boxes(x - w + w, x + w, v.y - tall / 2, v.y + tall / 2), fill=(INK, 0.55 * v.a * v.bright))
            x1 = x0 + wide * m / 1000
            s["frame"].put(corners([[x0 - 0.05, v.y - tall / 2 - 0.05], [x1 + 0.03, v.y - tall / 2 - 0.05], [x1 + 0.03, v.y + tall / 2 + 0.05],
                                    [x0 - 0.05, v.y + tall / 2 + 0.05], [x0 - 0.05, v.y - tall / 2 - 0.05]]), stroke=(INK, 2.0, 0.8 * v.a * v.bright))
            s["read"].put(upright(x0 + wide * v.read / 1000, v.y - tall / 2 - 0.12, v.y + tall / 2 + 0.12), INK, 3.0, v.a * (0.5 < v.read < m - 0.5), glow=0.9)
        return Drawn(draw, shapes=("cells", "frame"), glows=("read",), count=1000.0, y=y, bright=1.0, read=0.0)

    def b_few(self):
        self.beat("few")
        strip = self.strip = self.cells_1000(2.75)
        bits = self.thousand = self.new(at_left(row(tex("1000", 36), label(W["bit"], 26), buff=0.14), -5.0, 3.38))
        strip.k.count.set_value(1.0)
        self.until_phrase("տվյալների սեղմման")
        self.go(on(strip), {strip.k.count: win(1000.0, 0.0, 1.0, ease_in_out_sine)}, t=1.8)
        # as it is: one bit for each result
        self.until_phrase("Հազար արդյունքն ինչպես կա")
        pattern = "----+-------+------"
        xs = [-4.72 + 0.50 * i for i in range(len(pattern))]
        signs = self.new(*[tex(c, 46, INK if c == "+" else MUTED).move_to([x, 0.62, 0]) for c, x in zip(pattern, xs)], tex(r"\cdots", 46, MUTED).move_to([4.92, 0.62, 0]))
        digits = [self.new(tex("1" if c == "+" else "0", 46, INK if c == "+" else MUTED).move_to([x, -0.45, 0])) for c, x in zip(pattern, xs)]
        rest = self.new(tex(r"\cdots", 46, MUTED).move_to([4.92, -0.45, 0]))
        self.go(on(signs), t=0.6)
        self.go({d.op: win(1.0, 0.045 * i, 0.045 * i + 0.15) for i, d in enumerate(digits)}, {rest.op: win(1.0, 0.85, 1.0)}, self.walk(xs[0], xs[-1], 0.085, 0.46, 1.70), t=1.7)
        self.until_phrase("պետք է հազար բիթ")
        self.go(on(bits), {strip.k.read: win(1000.0, 0.0, 1.0, linear)}, self.halo(bits, b=0.6), t=1.9)
        strip.k.read.set_value(0.0)
        self.until_phrase("տիպական հաշվետվություններից")
        self.go(self.halo(signs), t=1.4)
        self.until_phrase("հավանականությունն ունի")
        self.go(off(signs, rest, *digits), t=0.4)
        x0, y0, side = -5.0, -2.55, 3.5
        cols, size = 7, 3.5 / 7
        kinds = [(i % cols, i // cols) for i in range(33)]

        def draw(s, v):
            s["frame"].put(corners([[x0, y0], [x0 + side, y0], [x0 + side, y0 + side], [x0, y0 + side], [x0, y0]]), stroke=(INK, 2.4, 0.9 * v.a * v.box))
            m = int(round(v.count))
            if m:
                a, b = np.array(kinds[:m]).T
                s["blocks"].put(boxes(x0 + size * a + 0.04, x0 + size * (a + 1) - 0.04, y0 + size * b + 0.04, y0 + size * (b + 1) - 0.04), fill=(INK, 0.38 * v.a),
                                stroke=(INK, 1.4, 0.7 * v.a))
            else:
                s["blocks"].clear()
        area = Drawn(draw, shapes=("frame", "blocks"), count=0.0, box=0.0)
        each = self.new(at_left(tex(r"P\ge 2^{-n(H+\varepsilon)}", 42), -0.6, 1.05))
        self.go(on(area, each), {area.k.count: win(1.0, 0.0, 0.6)}, t=0.8)
        self.until_phrase("մեկից մեծ չէ")
        most = self.new(at_mid(label(W["at_most_1"], 26), x0 + side / 2, y0 + side + 0.32))
        self.go({area.k.box: win(1.0, 0.0, 0.3), area.k.count: win(33.0, 0.2, 1.0, linear)}, on(most), t=1.7)
        self.until_phrase("վերին եզր")
        how = self.new(at_left(row(label(W["many"], 30, ORANGE), tex(r"\le 2^{\,n(H+\varepsilon)}", 42), buff=0.2), -0.6, 0.05))
        value = self.new(at_left(row(tex(r"n=1000:", 36, MUTED), tex(r"\le 2^{569}", 42, ORANGE), buff=0.3), -0.6, -0.95))
        self.go(on(how), t=0.7)
        self.go(on(value), t=0.6)
        self.until_phrase("շատ փոքր է")
        against = self.new(at_left(parts((r"2^{569}", ORANGE), (r"\ll 2^{1000}", INK), size=46), -0.6, -1.95))
        self.go(on(against), t=0.7)
        self.finish_beat(hold=1.0)
        self.go(off(area, each, most, how, value, against), t=0.6)

    # ================================================================ the code

    def b_code(self):
        strip, bits = self.strip, self.thousand
        x0, wide = -5.0, 10.4
        # the typical reports get numbers: a few rows of the long list
        heights, count = [1.62, 1.02, 0.42, -0.98], 60
        rng = np.random.default_rng(509)
        plus = np.zeros((4, count), bool)
        for r in plus:
            r[rng.choice(count, 6, replace=False)] = True
        px = -3.55 + 0.145 * np.arange(count)

        def draw_list(s, v):
            seen = [clip01(v.rows - i) for i in range(4)]
            for i, y in enumerate(heights):
                s[f"m{i}"].put(discs(px[~plus[i]], y, 0.022), fill=(MUTED, 0.6 * v.a * seen[i]))
                s[f"p{i}"].put(discs(px[plus[i]], y, 0.050), fill=(INK, v.a * seen[i]))
        rows = Drawn(draw_list, shapes=[f"{c}{i}" for c in "mp" for i in range(4)], rows=0.0)
        numbers = [self.new(at_right(tex(t, 38, ORANGE), -3.95, y)) for t, y in zip(("1", "2", "3", "M"), heights)]
        dots = self.new(at_mid(tex(r"\vdots", 38, ORANGE), -4.10, -0.26), at_mid(tex(r"\vdots", 38, MUTED), 0.7, -0.26))
        self.beat("code")
        self.until_phrase("Համարակալենք")
        self.go(on(rows, dots), {rows.k.rows: win(4.0, 0.0, 1.0, linear), dots.op: win(1.0, 0.6, 0.9)},
                {m.op: win(1.0, 0.25 * i, 0.25 * i + 0.25) for i, m in enumerate(numbers)}, t=1.7)
        self.until_phrase("Ուղղակի հաշվելով")
        total = self.new(at_left(tex(r"M=\sum_{k=69}^{131}\binom{1000}{k}", 40, ORANGE), -4.35, -2.15))
        between = self.new(at_left(parts((r"2^{555}<", INK), ("M", ORANGE), (r"<2^{556}", INK), size=44), 0.4, -2.15))
        self.go(on(total), t=0.7)
        self.go(on(between), t=0.6)
        self.until_phrase("հինգ հարյուր հիսունվեց")
        short = self.new(at_left(row(tex("556", 36), label(W["bit"], 26), buff=0.14), -5.0, 3.38))
        self.go({strip.k.count: 556.0, bits.op: win(0.0, 0.0, 0.3), short.op: win(1.0, 0.6, 1.0)}, t=1.6)

        def flag(text, y, color):
            f = frame(x0 - 0.62, x0 - 0.16, y - 0.27, y + 0.27, color, 2.6, 0.05, fill=0.30)
            return self.new(f, at_mid(tex(text, 36, INK), x0 - 0.39, y))
        self.until_phrase("ևս մեկ բիթ")
        one = flag("1", 2.75, INK)
        name1 = self.new(at_left(label(W["typical"], 26), x0 + wide * 0.556 + 0.35, 2.75))
        self.go(on(one, name1), off(total, between, rows, dots, *numbers), t=0.7)
        self.until_phrase("Եթե տիպական չէ")
        zero = flag("0", 1.55, MUTED)
        long = self.cells_1000(1.55)
        long.k.bright.set_value(0.6)
        long.k.count.set_value(1.0)
        name0 = self.new(at_left(row(label(W["not_typical"], 26, MUTED), tex("1000", 34, MUTED), label(W["bit"], 24, MUTED), buff=0.16), x0, 0.88))
        self.go(on(zero, long, name0), {long.k.count: 1000.0}, t=1.3)
        self.until_phrase("առաջին բիթից գիտի")
        self.go(self.ripple([x0 - 0.39, 2.75], INK, 0.6), self.halo(one, b=0.8, strength=0.3), {strip.k.read: win(556.0, 0.25, 1.0, linear)}, t=1.4)
        self.go(self.ripple([x0 - 0.39, 1.55], INK, 0.6), self.halo(zero, b=0.8, strength=0.3), {long.k.read: win(1000.0, 0.25, 1.0, linear)}, t=1.5)
        self.until_phrase("Միջինում")
        word = label(W["on_average"], 28)
        word = self.new(at_left(word, -4.85, -0.05), around(word, 0.14, color=INK, width=2.0))
        mean = self.new(at_left(tex(r"557\cdot P+1001\cdot(1-P)\approx 557{,}4", 38), -2.55, -0.05))
        top = Slab(x0, x0 + 0.01, -1.20, -0.75, MUTED, fill=0.25)
        low = Slab(x0, x0 + 0.01, -2.05, -1.60, INK, fill=0.45)
        t1 = self.new(at_left(tex("1000", 34, MUTED), x0 + wide + 0.15, -0.975))
        t2 = self.new(at_left(tex(r"\approx 557{,}4", 34), x0 + wide * 0.5574 + 0.15, -1.825))
        self.go(on(word, mean), t=0.7)
        self.go(on(top, low), {top.x1: x0 + wide, low.x1: x0 + wide * 0.5574}, {t1.op: win(1.0, 0.6, 1.0), t2.op: win(1.0, 0.6, 1.0)}, t=1.2)
        self.until_phrase("փոքր էպսիլոնի", lead=0.5)
        self.clear_all(t=0.6)

        # per patient: H + eps + 2/n + P(not typical), an upper bound that comes down
        y0, y1 = -0.45, 0.45

        def draw(s, v):
            ends = x0 + wide * np.cumsum([0, H, v.eps, v.two, v.rest])
            for name, a, b, color, o in (("h", 0, 1, ORANGE, 0.55), ("e", 1, 2, INK, 0.50), ("t", 2, 3, MUTED, 0.45), ("r", 3, 4, MUTED, 0.22)):
                s[name].put(boxes(ends[a], max(ends[b], ends[a] + 1e-3), y0, y1), fill=(color, o * v.a), stroke=(color, 1.8, 0.8 * v.a))
            xh = x0 + wide * H
            cut = np.linspace(-1.15, 1.35, 31)
            s["mean"].put(upright(xh, cut[:-1:2], cut[1::2]), stroke=(ORANGE, 2.6, 0.95 * v.a))
            s["full"].put(corners([[x0, y0], [x0 + wide, y0], [x0 + wide, y1], [x0, y1], [x0, y0]]), stroke=(MUTED, 1.8, 0.7 * v.a))
        states = [(0.1, 100), (0.1, 1000), (0.01, 100000)]              # the bound only comes down
        rests = [not_typical_part(m, e) for e, m in states]
        bound = Drawn(draw, shapes=("full", "h", "e", "t", "r", "mean"), eps=0.1, two=2 / 100, rest=rests[0])
        title = self.new(at_mid(row(label(W["on_average"], 30), parts((r"\le\ ", INK), ("H", ORANGE), (r"+\varepsilon", INK), (r"+\tfrac2n+(1-P)", MUTED), size=46),
                                    buff=0.25), 0.2, 2.45))
        hh = self.new(at_mid(tex("H", 40, ORANGE), x0 + wide * H, 1.62))
        unit = self.new(at_right(row(tex("1", 34, MUTED), label(W["bit"], 24, MUTED), buff=0.12), x0 + wide, y0 - 0.38))
        tags = [self.new(at_mid(tex(rf"\varepsilon={'0{,}1' if e > 0.05 else '0{,}01'},\quad n={m // 1000}\,000" if m >= 10000 else
                                    rf"\varepsilon={'0{,}1' if e > 0.05 else '0{,}01'},\quad n={m}", 40), 0.2, -1.95)) for e, m in states]
        self.go(on(bound, title, hh, unit), {tags[0].op: win(1.0, 0.0, 0.5)}, t=0.7)
        self.until_phrase("հաշվետվության դեպքում", lead=0.0)
        for i, t in ((1, 1.4), (2, 1.6)):
            e, m = states[i]
            self.go({bound.k.eps: e, bound.k.two: 2 / m, bound.k.rest: rests[i]}, {tags[i - 1].op: win(0.0, 0.0, 0.3), tags[i].op: win(1.0, 0.3, 0.6)}, t=t)
            self.wait(1.0)
        self.finish_beat(hold=0.4)
        self.clear_all()

    # ================================================================ fewer bits are not enough

    def b_not_fewer(self):
        st, k = self.st, self.st.k
        st.set(all=0, logn=3, lq=float(np.log(0.2)), strip=0, tall=0.62, up=0, ua=0, ink=1, org=0, red=0, cols=1, hull=1, irise=1, hit=0, scale=1, axis=1,
               name=1, t2=1, t3=0, lit0=0, lit1=0, reddot=0, band=0, eps=0, one=0, dots=0, redline=0, cover=0, covera=0, thread=0, calm=0)
        self.beat("not_fewer")
        head = self.new(at_left(label(W["one_length"], 30), -5.0, 3.30))
        get = self.new(at_left(label(W["get"], 26), st.qx(P) + 1.35, BASE + 2.45))
        self.go({k.all: 1.0}, on(head, get), t=0.8)
        self.until_phrase("չորս հարյուր բիթանո՞ց")
        # how much of the 2^400 numbers is left when everything up to c positives has one (exact)
        used = [0]
        for m in range(82):
            used.append(used[-1] + comb(1000, m))
        all_ = 2 ** 400
        end = 81 + (all_ - used[81]) / comb(1000, 81)
        jx0, jx1, jy0, jy1 = 4.75, 6.05, -0.55, 1.75

        def level(c):
            m = min(int(c), 81)
            return 1 - min(1.0, used[m] / all_ + (c - m) * (comb(1000, m) / all_))

        def draw(s, v):
            f = level(float(k.cover.get_value()))
            s["jar"].put(corners([[jx0, jy1 + 0.12], [jx0, jy0], [jx1, jy0], [jx1, jy1 + 0.12]]), stroke=(INK, 2.6, 0.9 * v.a))
            s["light"].put(boxes(jx0 + 0.07, jx1 - 0.07, jy0 + 0.07, jy0 + 0.07 + (jy1 - jy0 - 0.07) * f) if f > 0.003 else np.zeros((0, 3)), fill=(ORANGE, 0.62 * v.a))
        jar = Drawn(draw, shapes=("jar", "light"))
        many = self.new(at_mid(row(tex("2^{400}", 40, ORANGE), label(W["numbers"], 26, ORANGE), buff=0.14), (jx0 + jx1) / 2 - 0.1, jy1 + 0.52))
        self.go(on(jar, many), t=0.8)
        self.until_phrase("դրանք տալիս ենք")
        self.go(self.halo(many, color=ORANGE), self.nod(many), t=0.9)
        self.until_phrase("ամենահավանական հաշվետվություններին")
        u = np.linspace(0, 1, 60)[:, None]
        way = (1 - u) ** 2 * np.array([jx0 + 0.3, jy1 + 0.2]) + 2 * u * (1 - u) * np.array([0.6, 4.2]) + u ** 2 * np.array([X0, BASE + 0.1])
        self.go(*[self.comet(way, ORANGE, a, a + 0.6, length=0.18) for a in (0.0, 0.2, 0.4)], t=2.4)
        self.until_phrase("ձախից սկսած")
        k.covera.set_value(1.0)
        t0, t1 = self.renderer.time, self.phrase_time("ութսունմեկ դրականի վրա")
        self.go({k.cover: end}, t=max(2.0, t1 - t0), rate=ease_out_cubic)
        self.until_phrase("ութսունմեկ դրականի վրա")
        mark = VMobject(stroke_color=ORANGE, stroke_width=2.4)
        mark.points = upright(st.qx(end / 1000), BASE - 0.12, BASE)
        eighty = self.new(at_mid(tex("81", 32, ORANGE), st.qx(end / 1000), BASE - 0.36), mark)
        self.go(on(eighty), t=0.5)
        self.until_phrase("զանգակի ձախ ստորոտում")
        q = np.linspace(0.060, end / 1000, 60)
        foot = np.stack([st.qx(q), BASE + st.unit() * mass(1000, q)], 1)
        self.go(self.comet(foot, ORANGE, length=0.6), self.ripple([st.qx(0.077), BASE + 0.1], ORANGE, 0.8), t=1.4)
        self.until_phrase("ծածկում են հավանականության")
        self.go({k.hit: 0.7}, t=0.7)                                     # the whole of it, for comparison
        self.go({k.hit: 0.0}, t=0.9)
        self.until_phrase("մոտ երկու տոկոսը")
        two = self.new(at_right(tex(r"\approx 1{,}9\,\%", 42, ORANGE), st.qx(end / 1000) - 0.25, BASE + 1.35))
        self.go(on(two), t=0.6)

        self.until_phrase("Այդպես է միշտ")
        self.go(self.halo(two, color=ORANGE), t=1.3)

        # in general: R bits per patient, less than H
        self.until_phrase("էնտրոպիայից քիչ են")
        lx, ly, per = -4.9, 3.20, 9.0

        def draw_r(s, v):
            s["line"].put(join(strokes([[lx, ly]], [[lx + 0.62 * per, ly]]), upright([lx, lx + 0.4 * per, lx + H * per], ly - 0.12, ly + 0.12)), stroke=(MUTED, 2.4, v.a))
            s["piece"].put(strokes([[lx + 0.4 * per, ly]], [[lx + H * per, ly]]), INK, 5.0, v.a * v.u, glow=0.7)
        rates = Drawn(draw_r, shapes=("line",), glows=("piece",), u=0.0)
        marks = self.new(at_mid(tex("R=0{,}4", 32), lx + 0.4 * per - 0.35, ly - 0.42), at_mid(tex("H", 34, ORANGE), lx + H * per + 0.12, ly - 0.42), at_mid(tex("0", 30, MUTED), lx, ly - 0.42))
        choose = self.new(at_left(row(label(W["choose"], 26, MUTED), tex(r"0<\varepsilon<H-R", 38), buff=0.2), 1.35, ly))
        self.go({m.op: win(0.0, 0.0, 0.45) for m in (jar, many, head)}, {rates.op: win(1.0, 0.45, 1.0), marks.op: win(1.0, 0.45, 1.0)}, t=0.8)
        self.go({rates.k.u: 1.0}, on(choose), t=0.6)
        self.until_phrase("ոչ տիպականները միասին")
        lead = self.new(at_left(row(label(W["covered"], 28), tex(r"\le", 38), buff=0.18), -4.9, 2.08))
        first = tex(r"(1-P)", 40).next_to(lead, RIGHT, buff=0.18)
        one_ = first[0][1]
        first = self.new(first)
        plus = self.new(tex("+", 40).next_to(first, RIGHT, buff=0.18))
        second = tex(r"2^{-n(H-\varepsilon-R)}", 40).next_to(plus, RIGHT, buff=0.18)
        second = self.new(second.shift(UP * float(one_.get_bottom()[1] - second[0][0].get_bottom()[1])))

        def to_zero(over):
            m = VGroup(tex(r"\downarrow", 34), tex("0", 36)).arrange(DOWN, buff=0.08)
            return self.new(m.next_to(over, DOWN, buff=0.12))
        z1, z2 = to_zero(first), to_zero(second)
        self.go(on(lead, first, plus, second), t=0.7)
        self.go({k.ink: 0.55, k.covera: 0.5}, on(z1), off(two, get), t=0.6)
        self.until_phrase("քիչ հավանական են")
        self.go(self.halo(VGroup(first, z1)), t=1.3)
        self.until_phrase("տիպականներից յուրաքանչյուրը")
        self.go(on(z2), t=0.6)
        self.until_phrase("չափազանց հազվադեպ")
        self.go(self.halo(VGroup(second, z2)), t=1.4)
        self.finish_beat(hold=0.4)
        self.clear_all()

    # ================================================================ the takeaway

    def b_takeaway(self):
        self.beat("takeaway")
        head = self.new(at_left(label(W["sum_up"], 30, MUTED), -6.2, 3.35))
        ys = [2.45, 1.22, -0.05, -1.32, -2.65]
        ix, tx = -5.55, -4.15

        def bars(s, v):
            y = ys[0] - 0.38
            for name, x, tall, color in (("a", ix - 0.55, 0.42, ORANGE), ("b", ix, 0.80, BLUE), ("c", ix + 0.55, 0.62, INK)):
                s[name].put(boxes(x - 0.17, x + 0.17, y, y + tall * v.u), fill=(color, 0.6 * v.a), stroke=(color, 2, 0.9 * v.a))
        icon1 = Drawn(bars, shapes=("a", "b", "c"), u=0.05)

        def arch(s, v):
            y, wide = ys[1] - 0.42, 1.7
            q = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, 80))
            s["curve"].put(corners(np.stack([ix - wide / 2 + wide * q, y + 0.66 * entropy(q)], 1)), ORANGE, 3.2, v.a, glow=0.5)
            lift = 0.35 * (1 - v.u)
            qe = np.array([0, 0.42])
            s["line"].put(corners(np.stack([ix - wide / 2 + wide * qe, y + 0.66 * surprise(qe) + lift], 1)), BLUE, 3.2, v.a, glow=0.5)
            s["dot"].put(ix - wide / 2 + wide * P, y + 0.66 * H, 0.055, INK, v.a * v.u, glow=0.9)
        icon2 = Drawn(arch, glows=("curve", "line"), dots=("dot",), u=0.0)

        def outside(s, v):
            y = ys[2]
            s["axis"].put(strokes([[ix - 0.85, y - 0.25]], [[ix + 0.85, y - 0.25]]), stroke=(MUTED, 2.2, v.a))
            s["band"].put(boxes(ix - 0.05, ix + 0.55, y - 0.25, y + 0.35), fill=(INK, 0.28 * v.a), stroke=(INK, 1.8, 0.7 * v.a))
            s["dot"].put(ix - 0.70, y - 0.25, 0.085, RED, v.a, glow=0.8 * v.u)
        icon3 = Drawn(outside, shapes=("axis", "band"), dots=("dot",), u=0.0)

        def strip(which, share, color):
            def draw(s, v):
                y = ys[which]
                s["full"].put(corners([[ix - 0.85, y - 0.16], [ix + 0.85, y - 0.16], [ix + 0.85, y + 0.16], [ix - 0.85, y + 0.16], [ix - 0.85, y - 0.16]]),
                              stroke=(MUTED, 1.8, 0.8 * v.a))
                s["part"].put(boxes(ix - 0.85, ix - 0.85 + 1.7 * share * v.u, y - 0.16, y + 0.16), fill=(color, 0.6 * v.a))
                s["h"].put(upright(ix - 0.85 + 1.7 * H, y - 0.32, y + 0.32), stroke=(ORANGE, 2.8, v.a))
            return Drawn(draw, shapes=("full", "part", "h"), u=0.05)
        icon4, icon5 = strip(3, H + 0.02, INK), strip(4, 0.34, ORANGE)
        line1 = self.new(at_left(row(label(W["take_get"], 28), tex("=", 34), label(W["many"], 28, ORANGE), tex(r"\times", 34), label(W["rare"], 28, BLUE), buff=0.18), tx, ys[0]))
        line2 = self.new(at_left(lines(W["take_touch"], 28), tx, ys[1]))
        line3 = self.new(at_left(lines(W["take_example"], 28), tx, ys[2]), at_left(tex(r"p=0{,}1,\ \varepsilon=0{,}1", 34, MUTED), 2.75, ys[2]))
        line4 = self.new(at_left(row(label(W["take_average"][0], 28), tex("H", 38, ORANGE), label(W["take_average"][1], 28), buff=0.16), tx, ys[3]))
        line5 = self.new(at_left(lines(W["take_fixed"], 28), tx, ys[4]))
        self.go(on(head), t=0.6)
        self.until_phrase("որոշում են")
        self.go(on(icon1, line1), {icon1.k.u: 1.0}, t=1.0)
        self.until_phrase("շոշափում է մեկ կետում")
        self.go(on(icon2, line2), {icon2.k.u: 1.0}, t=1.2)
        self.until_phrase("դրա շուրջն է")
        self.go(self.halo(line2[0][1]), self.ripple([ix - 0.68, ys[1] - 0.42 + 0.66 * H], INK, 0.45), t=1.2)
        self.until_phrase("Մեր օրինակում")
        self.go(on(icon3, line3), {icon3.k.u: 1.0}, t=0.9)
        self.until_phrase("տիպական չէ")
        self.go(self.halo(line3[0][1]), self.ripple([ix - 0.70, ys[2] - 0.25], RED, 0.45), t=1.3)
        self.until_phrase("միջինում քանի բիթն է բավական")
        self.go(on(icon4, line4), {icon4.k.u: 1.0}, t=0.9)
        self.until_phrase("դրանից կարճ են")
        self.go(on(icon5, line5), {icon5.k.u: 1.0}, t=0.9)
        self.until_phrase("գրեթե միշտ")
        self.go(self.halo(line5[0][1]), t=1.6)
        self.finish_beat(hold=1.8)
        self.clear_all()

    # ================================================================ the task

    def b_task_ask(self):
        st, k = self.st, self.st.k
        st.set(all=0, logn=3, lq=0, bit=BIT, strip=1, tall=1, up=1, ua=1, ink=0, org=0, red=0, cols=0, hull=0, scale=0, axis=1, name=1, t2=0, t3=0,
               lit0=0, lit1=0, lit5=0, reddot=0, feet=1, open=1, upv=1, bits=1, dots=0, roof=1, roofa=1, stairs=0, line=0, linea=1, lift=0, touch=0,
               strings=0, thread=0, redline=0, band=0, eps=0, lensa=0, covera=0, calm=0)
        self.beat("task_ask")
        head = self.new(at_left(label(W["your_turn"], 32), -4.75, 3.45))
        self.go({k.all: 1.0}, on(head), t=0.8)
        self.until_phrase("մեկ երկրորդ հավանականությամբ")
        data = self.new(at_right(tex(r"p=\tfrac12,\quad n=1000", 40), 6.2, 3.42))
        self.go(on(data), self.halo(data), t=1.3)
        self.until_phrase("Որտե՞ղ է հիմա ուղիղը")
        q1 = self.new(at_left(label(W["task_1"], 26), -4.75, 2.93))
        self.go(on(q1), t=0.6)
        self.until_phrase("շոշափում կորին")
        q = np.linspace(0, 1, 201)
        self.go(self.comet(np.stack([st.qx(q), UBASE + BIT * entropy(q)], 1), ORANGE), t=2.0)
        both = at_left(lines(W["task_2"], 26, buff=0.07), -4.75, 2.32)
        q2, q3 = self.new(both[0]), self.new(both[1])
        self.until_phrase("իննհարյուր իննսունինը")
        self.go(on(q2), t=0.6)
        self.until_phrase("բոլոր համարները բաժանենք")
        self.go(self.halo(q2), t=1.4)
        self.until_phrase("ո՞ր մասը")
        self.go(on(q3), t=0.6)
        self.until_phrase("Դադար տվեք")
        self.finish_beat()
        self.pause_sign(-1.55, 0.35, THINK_TASK)
        self.asked = [q1, q2, q3, head]

    def b_task_answer(self):
        st, k = self.st, self.st.k
        self.beat("task_answer")
        U, y0 = 0.95, -0.30
        cells, bars = [], []
        for s_, x in (("+", -1.25), ("-", 1.05)):
            cells.append(self.new(at_mid(tex(s_, 38, INK), x, y0 - 0.0 - 0.14 + 0.0)))
            bars.append(Slab(x - 0.3, x + 0.3, y0 + 0.08, y0 + 0.09, BLUE, fill=0.55))
        one = [self.new(at_left(row(tex("1", 34, BLUE), label(W["bit"], 24, BLUE), buff=0.1), x + 0.42, y0 + 0.55)) for x in (-1.25, 1.05)]
        self.until_phrase("մեկական բիթ")
        self.go(off(*self.asked), on(*cells, *bars, *one), {b.y1: y0 + 0.08 + U for b in bars}, t=0.9)
        self.until_phrase("ուղիղը հորիզոնական է")
        st.set(s0=1.0, sl=0.0, lift=0.75, linea=1)
        st.touch_q = 0.5
        self.go({k.line: win(1.0, 0.0, 0.5), k.lift: win(0.0, 0.2, 1.0, ease_out_cubic)}, t=1.6)
        self.until_phrase("գագաթում")
        self.go({k.touch: 1.0, k.lit5: 1.0}, self.ripple(st.at(0.5, 1.0), INK, 0.9), t=1.1)
        self.until_phrase("Էնտրոպիան էլ է մեկ բիթ")
        same = self.new(at_mid(parts(("s(q)", BLUE), ("=1=", INK), ("H", ORANGE), size=48), 0.2, 2.85))
        self.go(on(same), off(*cells, *bars, *one), t=0.7)
        self.until_phrase("բոլոր հաշվետվությունները տիպական են")
        mid = X0 + WIDE / 2
        band = Slab(mid - 0.05, mid + 0.05, BASE, st.at(0, 1.0)[1] + 0.28, INK, fill=0.13, line=1.8, line_a=0.6)
        self.go(on(band), {band.x0: X0, band.x1: X0 + WIDE}, t=1.2)
        self.until_phrase("Նույնիսկ «բոլորը բացասական»")
        red_name = self.red_name()
        self.go({k.redline: 1.0, k.lit0: 1.0}, on(red_name), self.ripple(st.at(0, 1.0), RED, 0.8), t=0.9)
        self.go(self.halo(red_name, color=RED), t=1.3)
        self.until_phrase("մյուսների չափ հավանական է")
        other = st.at(0.3, 1.0)
        dot = Drawn(lambda s, v: s["dot"].put(other[0], other[1], 0.075, INK, v.a, glow=0.8), dots=("dot",))
        p1 = self.new(at_left(tex("2^{-1000}", 36, RED), X0 + 0.18, 2.22))
        p2 = self.new(at_mid(tex("2^{-1000}", 36), other[0], 2.22))
        self.go(on(p1, p2, dot), self.comet([st.at(0, 1.0), other], BLUE), t=1.1)
        self.go(self.halo(p1, p2), self.nod(p1), self.nod(p2), t=1.3)
        self.until_phrase("երկու անգամ քիչ են")
        # the reports and the numbers, one half as long
        x0, wide = -3.6, 7.2
        full = Slab(x0, x0 + 0.01, -0.28, 0.06, INK, fill=0.10)
        numbers = Slab(x0, x0 + 0.01, -1.42, -1.08, ORANGE, fill=0.55)
        t1 = self.new(at_left(row(tex("2^{1000}", 34), label(W["reports"], 24), buff=0.14), x0, 0.42))
        t2 = self.new(at_left(row(tex("2^{999}", 34, ORANGE), label(W["numbers"], 24, ORANGE), buff=0.14), x0, -1.80))
        self.go(on(full, t1), {full.x1: x0 + wide}, t=0.7)
        self.go(on(numbers, t2), {numbers.x1: x0 + wide / 2}, t=0.7)
        self.until_phrase("ճիշտ կեսը")
        empty = self.new(frame(x0 + wide / 2, x0 + wide, -1.42, -1.08, INK, 2.6, 0.04), at_mid(tex(r"\tfrac12", 38), x0 + wide * 0.75, -1.84))
        self.go(on(empty), t=0.6)
        self.finish_beat(hold=1.5)
        self.clear_all()
        st.set(s0=S0, sl=SLOPE)

    # ================================================================ the question for the comments

    def b_closing(self):
        self.beat("closing")
        card = self.new(frame(-5.6, 5.6, -2.55, 3.15, MUTED, 2.0, 0.18))
        head = self.new(at_mid(label(W["home"], 32), 0, 2.45))
        self.go(on(card, head), t=0.7)
        self.until_phrase("պատասխանը գրեք")
        write = self.new(at_mid(label(W["comments"], 26, MUTED), 0, 1.86))
        self.go(on(write), t=0.6)
        self.until_phrase("մեկնաբանություններում")
        self.go(self.halo(write), t=1.4)
        p = at_mid(tex(r"p=0{,}01", 48), -1.6, 0.92)[0]
        p, number = self.new(p[0]), self.new(p[1:])
        self.until_phrase("դրական արդյունքի հավանականությունը")
        self.go(on(p), self.halo(p, pad=0.36, strength=0.30), t=1.3)
        self.until_phrase("մեկ հարյուրերորդ է")
        self.go(on(number), self.halo(VGroup(p, number), pad=0.24), t=1.2)
        self.until_phrase("էպսիլոնը")
        e = self.new(at_mid(tex(r"\varepsilon=0{,}1", 48), 1.6, 0.92))
        self.go(on(e), self.halo(e, pad=0.24), t=1.2)
        self.until_phrase("Պացիենտների թիվն աճելիս")

        def draw(s, v):
            pitch = 8.8 / max(v.count, 12)
            w = pitch * 0.28
            x = -4.4 + pitch * (np.arange(int(np.ceil(v.count)) + 1) + 0.5)
            x = x[x + w < 4.4]
            s["row"].put(strokes(np.stack([x - w, 0 * x + 0.16], 1), np.stack([x + w, 0 * x + 0.16], 1)), stroke=(RED, 5.0, v.a * v.pale))
        many = Drawn(draw, shapes=("row",), count=12.0, pale=1.0)
        self.go(on(many), t=0.4)
        self.go({many.k.count: 110.0, many.k.pale: 0.6}, t=2.1, rate=ease_in_out_sine)
        zero = at_mid(tex(r"0{,}99^{\,n}\to 0", 44, RED), 0, -0.32)[0]
        power, zero = self.new(zero[:-2]), self.new(zero[-2:])
        self.until_phrase("հաշվետվության հավանականությունը")
        self.go(on(power), self.halo(power, color=RED, pad=0.22), t=1.2)
        self.until_phrase("ձգտում է զրոյի")
        self.go(on(zero), t=0.6)
        self.until_phrase("Կարո՞ղ է այն այնուամենայնիվ")
        ask = self.new(at_mid(lines(W["home_question"], 32, buff=0.16, edge=UP * 0), 0, -1.55))
        self.go(on(ask), t=0.7)
        self.until_phrase("տիպական լինել")
        self.go(self.halo(ask[0][1]), t=1.6)
        self.finish_beat(hold=2.2)
