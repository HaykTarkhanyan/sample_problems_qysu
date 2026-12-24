"""A fan instead of columns: area in polar coordinates (script: math_analysis/active_videos/polar/PLAN.md, version 2; narration
narration/ma_polar.hy.json, 21 beats; after Musoyan, part 1, section 6.1.5).

What part of the disc does the turning segment of a spiral cover (stop 1); one sector (stop 2); the inner and the outer fan; eight red pieces
(stop 3) close into one sector, the first high point; the sectors against the columns under x^2, the second one; exactly a third; a friend's
rule that is right for one disc (stop 4); why the square; the general figure and its formula; the lemniscate, first the angles (stop 5), then
the area (stop 6); takeaway and an open question.

Steps (from animations/; PY = the main checkout's .venv python; layout checks and renders run on the cloud bench):
    PY tools/non_essential/check_anchors.py scenes/ma_polar_narrated.py narration/ma_polar.hy.json
    PY tools/non_essential/draft_narration.py narration/ma_polar.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/ma_polar_narrated.py MaPolarNarrated
    NARRATION_DRAFT=1 MA_FROM=red_ask MA_TO=fold PY tools/render_check.py scenes/ma_polar_narrated.py MaPolarNarrated
MA_FROM / MA_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations.
Length follows the narration, at most 9 min with the pauses (THINK) and holds (HOLD) of PLAN.md. The pictures are in ma_polar_stage.py.
"""
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_polar_stage import (  # noqa: E402
    ALPHA, BETA, BLUE, C, CL, G, GU, INK, LEMNISCATE, MUTED, ORANGE, PANEL, PSIDE, PX, PY, R, RED, RL, TAU, Cols, DarbouxBase, Disc, Drawn, Fan,
    FineCols, FineFan, Gauge, Hand, Live, Plot, RuleDisc, Slice, Swept, Ticker, VGroup, allowed, angle_ticks, around, boxes, cosine, cross,
    ease_in_out_sine, fit, general, general_fan, joints, label, lemniscate, lengths, mean_disc, too_wide, linear, middle_part, off, on, part_borders, parts, piece, polar, px, py,
    rays_ab, row, share_of_disc, still, strokes, sums, tex, there_and_back, twice, two_way, way_back, win,
)
from manim import DOWN, LEFT  # noqa: E402

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": ("Մակերեսը հովհարով,", "ոչ թե սյուներով"),
    "spiral": "գալարագիծ",
    "abc": ("ա)", "բ)", "գ)"),
    "pause": "Դադար տվեք և մտածեք",
    "pause_c": "Դադար տվեք և հաշվեք",
    # stop 1
    "q1": ("Շրջանի ո՞ր մասն է", "ծածկված"),
    "o1": ("կեսը", "մեկ երրորդը", "մեկ քառորդը"),
    "part": "շրջանի մասը",
    # stop 2 and the fans
    "q2": ("Շրջանի ո՞ր մասն է", "կապույտ սեկտորը"),
    "grows": "Հեռավորությունն աճում է. ամենափոքրը մասի սկզբում է, ամենամեծը՝ վերջում",
    "inner": "ներսի հովհար", "outer": "դրսի հովհար",
    "covered": ("՝ ծածկված", "մակերեսը"),
    # stop 3
    "q3": ("Շրջանի ո՞ր մասն են", "կարմիր կտորները միասին"),
    "others": "Իսկ ինչո՞ւ ոչ՝",
    # the match
    "col_area": "սյան մակերեսը",
    "lower": "ստորին գումար", "upper": "վերին գումար",
    "under": "մակերեսը պարաբոլի տակ",
    "mean_r": "-ի միջինը", "mean_r2": "-ու միջինը", "sq_mean": "միջինի քառակուսին",
    # stop 4
    "rule_of": "Ընկերոջս կանոնը",
    "rule": "կանոնը", "area": "մակերեսը",
    "q4": "Ճի՞շտ է կանոնը",
    "yours": "Ձեր շառավիղը",
    "length": "շրջանագծի երկարությունը",
    "one_example": "Մեկ ճիշտ օրինակը կանոն չի ապացուցում",
    # the formula
    "radians": "անկյունը՝ ռադիաններով",
    "polar": "բևեռային կոորդինատներ",
    "cont": ("-ն անընդհատ է", "հատվածում"),
    "disjoint": ("Մասերն ընդհանուր", "մակերես չունեն"),
    # the final task
    "your_turn": "Ձեր հերթն է",
    "real": "-ն իրական թիվ է,",
    "q5": ("Ո՞ր անկյունների դեպքում", ("այդպիսի", "գոյություն ունի")),
    "none": "գոյություն չունի",
    "lemniscate": "լեմնիսկատ",
    "q6": ("Որքա՞ն է ամբողջ", "պատկերի մակերեսը"),
    "unit_square": "միավոր քառակուսի",
    "whole_turn": "ամբողջ պտույտի ինտեգրալը",
    "first_angles": "Նախ անկյունները, հետո՝ ինտեգրալը",
    # cards
    "c2": "Նույն անկյան տակ՝",
    "c2b": ("հատվածը", "մակերեսը"),                             # with the factors 2 and 4 after them
    "c3": ("Միայն այն անկյունները, որոնց", ("դեպքում", "գոյություն ունի,"), "և ոչ ավելի, քան մեկ պտույտ"),
    "home": "Մի հարց տանը մտածելու համար",
    "home_q": "Համեմատեք երկու ծաղկի մակերեսները",
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
    "credit": "Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1",
}

BEATS = ["hook", "guess_ask", "share_ask", "share_answer", "fan", "red_ask", "fold", "quarter_out", "match", "third", "slip_ask", "slip_answer", "why_square",
         "region", "formula", "task_ask", "draw", "area_ask", "area_answer", "takeaway", "closing"]
CHAPTERS = ["hook", "slip_ask", "why_square", "region", "task_ask", "takeaway"]                             # they need nothing from before
THINK = {"guess_ask": 5, "share_ask": 7, "red_ask": 7, "slip_ask": 7, "task_ask": 8, "area_ask": 8}         # seconds of silence for the viewer
HOLD = {"fold": 1.5, "match": 1.5, "formula": 1.0, "area_answer": 1.0, "closing": 2.0}                      # silence for the picture (PLAN.md)

LOW_LINE = -3.62                                          # the one line at the bottom
READ_Y = -3.10                                            # the two readouts under the disc and under the plot


def at_left(mob, x, y, width=4.4):
    fit(mob, width)
    return mob.move_to([x, y, 0], aligned_edge=LEFT)


def at_mid(mob, x, y, width=None):
    if width:
        fit(mob, width)
    return mob.move_to([x, y, 0])


def lines(texts, size=26, color=INK, buff=0.14):
    """Lines of text, one under the other; a pair (before, after) is a line with the letter r between the two."""
    def line(t):
        if isinstance(t, str):
            return label(t, size, color)
        return row(label(t[0], size, color), tex("r", size * 1.3, color), label(t[1], size, color), buff=0.13)
    return VGroup(*[line(t) for t in texts]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


class MaPolarNarrated(DarbouxBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_polar"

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

    # ---------------------------------------------------------------- small things

    def ready(self, *mobs):
        """They are in the scene from now on; what they show is up to their knobs."""
        for m in mobs:
            m.op.set_value(1.0)
            m.follow()
            self.add(m)

    def swap(self, old, new):
        """`new` looks like `old` at this moment and takes its place at once; a cross-fade would flash."""
        self.ready(new)
        old.op.set_value(0.0)
        old.follow()
        self.remove(old)

    def leave(self, *keep, share=1.0):
        """Everything on the screen fades out, except `keep`, within this share of the play."""
        return {m.op: 0.0 if share == 1 else win(0.0, 0.0, share) for m in self.shown() if m not in keep}

    @staticmethod
    def late(*mobs, start=0.45):
        """They come in the second part of the play, when the old texts are gone."""
        return {m.op: win(1.0, start, 1.0) for m in mobs}

    def sc(self, **values):
        """Targets for the scale."""
        return {getattr(self.gauge.k, name): v for name, v in values.items()}

    def panel(self, *items):
        """Rows of the panel as (mobject, y); returns them as things that show and hide."""
        return [self.new(at_left(m, PANEL, y)) for m, y in items]

    def beat_of(self, knob, t=0.8):
        """A knob goes up and comes back: something lights up once."""
        return {knob: (1.0, 0.0, 1.0, there_and_back)}

    def turn(self, *what, t):
        """One steady turn: every target of this play is reached at the same constant speed."""
        self.go(*what, t=t, rate=linear)

    # ================================================================ the hook

    def b_hook(self):
        self.disc, self.hand, self.swept = Disc(), Hand(), Swept()
        self.gauge = Gauge([label(t, 24) for t in W["abc"]], label(W["part"], 24, MUTED))
        title = self.new(at_left(lines(W["title"], 36, buff=0.20), PANEL, 2.45))
        self.word = self.new(at_mid(label(W["spiral"], 26), C[0] + 0.55, C[1] + 1.55))
        self.ask = self.new(at_mid(tex("?", 72), C[0] - 0.05, C[1] - 0.95))
        self.beat("hook")
        self.go(on(self.disc, self.hand, title), t=0.9)
        self.until_phrase("Ճառագայթը հավասարաչափ")
        self.ready(self.swept)
        self.turn({self.hand.k.th: TAU, self.swept.k.th: TAU}, t=self.time_to("Կետի հետագիծը", 8.0, 11.0) - 0.4)
        self.until_phrase("Կետի հետագիծը")
        self.go(on(self.word), self.beat_of(self.swept.k.lit), t=1.0)
        self.until_phrase("Շրջանի ո՞ր մասն է")
        self.go(on(self.ask), t=0.5)
        self.go({self.swept.k.area: (1.9, 0.0, 1.0, there_and_back)}, t=1.2)
        self.finish_beat()
        self.title = title

    def b_guess_ask(self):
        head = self.new(at_left(lines(W["q1"], 28), PANEL, 3.05))
        rows = []
        for i, (y, t) in enumerate(zip((1.85, 1.05, 0.25), ("1/2", "1/3", "1/4"))):
            letter, word, number = label(W["abc"][i], 28), label(W["o1"][i], 28), tex(t, 36)
            letter.move_to([PANEL + letter.width / 2, y, 0]), word.move_to([PANEL + 0.72, y, 0], aligned_edge=LEFT), number.move_to([PANEL + 3.70, y, 0])
            rows.append(self.new(letter, word, number))
        self.beat("guess_ask")
        self.until_phrase("Առաջին տարբերակ")
        self.go(off(self.title, self.word), self.late(head, rows[0], start=0.35), t=0.8)
        self.until_phrase("Երկրորդ՝ մեկ երրորդը")
        self.go(on(rows[1]), t=0.4)
        self.until_phrase("Երրորդ՝ մեկ քառորդը")
        self.go(on(rows[2]), t=0.4)
        self.until_phrase("երեքն էլ կստուգենք")
        self.go(on(self.gauge), t=0.7)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause"], THINK["guess_ask"])
        self.guess = [head, *rows]

    # ================================================================ stop 2: one sector

    def b_share_ask(self):
        d, h = self.disc, self.hand
        one = self.new(at_mid(tex("1", 34), *(polar(C, R * 0.62, np.radians(40)) + np.array([-0.16, 0.22]))))
        self.reach = self.new(at_mid(tex(r"\frac34", 34), C[0] - 0.26, C[1] - R * 0.40))
        self.blue = Slice(0.75, 3 * TAU / 4, TAU)
        q = self.new(at_left(lines(W["q2"], 28), PANEL, 2.6))
        self.beat("share_ask")
        self.go(off(*self.paused, *self.guess, self.ask), t=0.7)
        self.until_phrase("Շրջանի շառավիղը")
        self.go({d.k.one: (1.0, 0.0, 1.0, linear)}, self.late(one), t=0.8)
        self.until_phrase("չորս հավասար մասի")
        self.go({d.k.one: 0.0, d.k.four: 1.0}, off(one), {h.k.th: 3 * TAU / 4}, t=1.0, rate=ease_in_out_sine)
        self.until_phrase("Վերջին մասում")
        self.go(on(self.reach), self.ripple((*polar(C, R * 0.75, 3 * TAU / 4), 0)), t=0.7)
        self.turn({h.k.th: TAU}, t=self.time_to("այս սեկտորն ամբողջությամբ", 2.0, 4.5) - 0.2)
        self.until_phrase("այս սեկտորն ամբողջությամբ")
        self.go(on(self.blue), t=0.7)
        self.until_phrase("Շրջանի ո՞ր մասն է այն")
        self.go(on(q), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_c"], THINK["share_ask"])
        self.q2 = q

    def b_share_answer(self):
        blue = self.blue
        at = polar(C, R * 0.44, 7 * TAU / 8)
        number = self.nine = self.new(at_mid(tex(r"\frac{9}{64}", 38), *at))
        full = self.new(at_mid(tex(r"\frac{9}{16}", 38), *at))
        first, second, wrong = self.panel((tex(r"\left(\tfrac34\right)^{\!2}=\frac9{16}", 42), 2.45),
                                          (tex(r"\frac9{16}\cdot\frac14=\frac9{64}", 42), 1.05), (tex(r"\frac34\cdot\frac14=\frac3{16}", 40), -0.55))
        no = self.new(cross((PANEL + wrong.width + 0.40, -0.55), 0.15))
        self.beat("share_answer")
        self.go(off(*self.paused, self.q2), on(number), t=0.5)
        self.until_phrase("շառավղի քառակուսուն")
        self.go(on(first), t=0.6)
        self.until_phrase("լրիվ շրջանը")
        self.go({m.op: win(0.0, 0.0, 0.2) for m in (self.reach, number)}, {blue.k.from_: 0.0, self.swept.k.area: 0.4, self.hand.op: 0.3}, self.late(full, start=0.7),
                t=1.3, rate=ease_in_out_sine)
        self.until_phrase("դրա քառորդը")
        self.go({full.op: win(0.0, 0.0, 0.2), blue.k.from_: 3 * TAU / 4, self.swept.k.area: 1.0, self.hand.op: 1.0}, self.late(number, start=0.7), t=1.1, rate=ease_in_out_sine)
        self.go(on(second), t=0.5)
        self.until_phrase("երեք տասնվեցերորդ")
        self.go(on(wrong), t=0.5)
        self.go(on(no), t=0.4)
        self.finish_beat()
        self.leftover = [first, second, wrong, no]

    # ================================================================ the two fans

    def b_fan(self):
        h, f = self.hand, Fan.of(4, low=1.0, up=1.0, lowg=0.0, upg=0.0)
        s4, S4 = sums(4)
        self.four = f
        note = self.new(at_mid(label(W["grows"], 24, MUTED), 0.0, LOW_LINE, 12.6))
        low = parts(("s=", BLUE), (r"\Bigl(", INK), ("0", BLUE), ("+", INK), (r"\frac1{16}", BLUE), ("+", INK), (r"\frac4{16}", BLUE), ("+", INK),
                    (r"\frac9{16}", BLUE), (r"\Bigr)", INK), (r"\cdot\frac14", INK), size=32)
        up = parts(("S=", ORANGE), (r"\Bigl(", INK), (r"\frac1{16}", ORANGE), ("+", INK), (r"\frac4{16}", ORANGE), ("+", INK), (r"\frac9{16}", ORANGE), ("+", INK),
                   (r"\frac{16}{16}", ORANGE), (r"\Bigr)", INK), (r"\cdot\frac14", INK), size=32)
        rows = self.panel((label(W["inner"], 26, BLUE), 3.45), (low, 2.72), (tex(r"=\frac{14}{64}\approx 0{,}22", 34, BLUE), 1.80),
                          (label(W["outer"], 26, ORANGE), 1.02), (up, 0.29), (tex(r"=\frac{30}{64}\approx 0{,}47", 34, ORANGE), -0.63))
        own = low[8]
        between = self.panel((parts((r"\frac{14}{64}", BLUE), (r"<\frac P\pi<", INK), (r"\frac{30}{64}", ORANGE), size=36), -1.72))[0]
        name = self.new(at_left(VGroup(row(tex("P", 30), label(W["covered"][0], 22, MUTED), buff=0.05), label(W["covered"][1], 22, MUTED)).arrange(DOWN, buff=0.1, aligned_edge=LEFT),
                                PANEL + 2.75, -1.72, 1.6))
        half = self.panel((parts((r"\frac12=\frac{32}{64}>", INK), (r"\frac{30}{64}", ORANGE), size=36), -2.78))[0]
        self.beat("fan")
        self.go(off(*self.leftover, self.blue, self.nine), {h.k.seg: 0.0, h.k.pt: 0.0}, t=0.7)
        h.k.th.set_value(0.0)
        self.until_phrase("ամբողջ պտույտի համար")
        self.go({h.k.seg: 1.0, h.k.pt: 1.0, self.swept.k.curve: 0.6}, on(note), t=0.6)
        self.ready(f)
        self.until_phrase("Ամեն մասում")
        self.turn({h.k.th: TAU, f.k.lowg: 4.0, rows[0].op: win(1.0, 0.0, 0.1)}, t=min(6.0, self.time_to("տասնչորս վաթսունչորսերորդն", 5.0, 7.0) - 0.2))
        self.until_phrase("տասնչորս վաթսունչորսերորդն")
        self.gauge.k.s.set_value(0.0)
        self.go(on(rows[1]), {rows[2].op: win(1.0, 0.4, 1.0)}, self.sc(sa=win(1.0, 0.0, 0.3), s=s4), {h.k.seg: 0.0, h.k.pt: 0.0}, t=1.0)
        self.go(*self.pulse(own, s=1.25), t=0.7)
        self.until_phrase("Ամենամեծ հեռավորություններով")
        h.k.th.set_value(0.0)
        self.turn({h.k.th: TAU, f.k.upg: 4.0, h.k.seg: win(1.0, 0.0, 0.05), h.k.pt: win(1.0, 0.0, 0.05), rows[3].op: win(1.0, 0.0, 0.12)},
                  t=self.time_to("երեսուն վաթսունչորսերորդ", 3.6, 5.0) - 0.1)
        self.until_phrase("երեսուն վաթսունչորսերորդ")
        self.gauge.k.S.set_value(1.0)
        self.go(on(rows[4]), {rows[5].op: win(1.0, 0.4, 1.0)}, self.sc(Sa=win(1.0, 0.0, 0.3), S=S4), t=1.0)
        self.until_phrase("այս երկու թվի միջև")
        self.go(on(between, name), self.sc(mid=1.0), {self.swept.k.area: (2.2, 0.0, 1.0, there_and_back)}, t=1.2)
        self.until_phrase("Իսկ կեսը")
        self.go(on(half), self.beat_of(self.gauge.k.pa), t=1.0)
        self.until_phrase("առաջին տարբերակը սխալ է")
        self.go(self.sc(xa=1.0), t=0.6)
        self.finish_beat()
        self.leftover = [note, *rows, between, name, half]

    # ================================================================ stop 3: the red pieces

    def b_red_ask(self):
        f8 = self.eight = Fan.of(8, low=1.0, up=1.0)
        self.arcs, self.way = joints(f8), way_back()
        self.five = self.new(at_mid(tex(r"\frac58", 34), *polar(C, R * 0.80, 4.42 * TAU / 8)))
        q = self.new(at_left(lines(W["q3"], 28), PANEL, 2.6))
        self.beat("red_ask")
        self.go(off(*self.leftover, self.four), on(f8), {self.disc.k.eight: 1.0, self.hand.op: 0.0}, self.sc(sa=0.0, Sa=0.0, mid=0.0), t=0.8)
        self.until_phrase("Դրսի և ներսի հովհարների")
        self.go({f8.k.red: 1.0, self.swept.op: 0.0}, t=0.8)
        self.until_phrase("Ամեն կտոր սկսվում է")
        self.ready(self.arcs)
        self.turn({self.arcs.k.g: 7.0}, {self.five.op: win(1.0, 0.75, 1.0)}, t=min(4.2, self.time_to("հետ պտտեք", 3.5, 6.0) - 1.0))
        self.until_phrase("հետ պտտեք")
        self.ready(self.way)
        self.go({self.way.k.g: 1.0, f8.k.rays: win(1.0, 0.6, 1.0)}, t=1.3, rate=ease_in_out_sine)
        self.until_phrase("Շրջանի ո՞ր մասն են")
        self.go(on(q), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause"], THINK["red_ask"])
        self.q3 = q

    def b_fold(self):
        f = self.eight
        big = self.panel((tex(r"\frac18", 64), 2.55))[0]
        minus, eighth = self.panel((parts(("S-s=", RED), (r"\frac{204}{512}", ORANGE), ("-", INK), (r"\frac{140}{512}", BLUE), size=38), 2.60),
                                   (parts((r"=\frac{64}{512}=", INK), (r"\frac18", RED), size=40), 1.35))
        f16 = Fan.of(16, low=1.0, up=1.0, red=1.0, fill=0.0)
        n16 = self.panel((tex("n=16", 38), 0.10))[0]
        law = parts(("S-s", RED), (r"=\frac1n", INK), size=52)
        at_left(law, PANEL + 0.25, -1.35)
        law = self.new(law, around(law, 0.22, color=INK, width=2.4))
        sixteenth = self.new(at_mid(tex(r"\frac1{16}", 30), *polar(C, R * 0.80, TAU / 32)))
        self.beat("fold")
        self.go(off(*self.paused, self.q3, self.way, self.arcs, self.five), on(big), {f.k.fill: 0.0, f.k.rays: 0.0}, t=0.6)
        self.until_phrase("Փակենք հովհարը")
        self.go({f.k.rim: 1.0}, t=0.5)
        self.until_phrase("Առաջին կտորն")
        self.go({f.k.first: (1.0, 0.0, 1.0, there_and_back)}, t=0.9)
        self.until_phrase("Երկրորդը կանգնում է")
        self.go({f.u[1]: 1.0}, t=1.3, rate=ease_in_out_sine)
        self.until_phrase("երրորդը՝ երկրորդի վրա")
        self.go({f.u[2]: 1.0}, t=1.3, rate=ease_in_out_sine)
        self.until_phrase("մյուսները՝ միասին")
        self.go({f.u[i]: 1.0 for i in range(3, 8)}, t=1.6, rate=ease_in_out_sine)
        self.until_phrase("մեկ լրիվ սեկտոր")
        self.go({f.k.seam: 0.0, f.k.rim: 0.0, big.op: win(0.0, 0.0, 0.4)}, self.late(minus), t=0.8)
        self.go(on(eighth), t=0.6)
        self.until_phrase("Էն հավասար մասի դեպքում")
        self.go(off(f), {self.disc.k.eight: 0.0, self.disc.k.four: 0.0}, on(f16, n16), t=0.7)
        self.go({f16.u[i]: 1.0 for i in range(1, 16)}, t=1.6, rate=ease_in_out_sine)
        self.go({f16.k.seam: 0.0}, on(sixteenth, law), t=0.8)
        self.finish_beat(HOLD["fold"])
        self.leftover = [f16, n16, minus, eighth, law, sixteenth]

    def b_quarter_out(self):
        f = self.eight = Fan.of(8, low=1.0, up=1.0)
        s8, S8 = sums(8)
        low, up, less = self.panel((tex(r"s=\frac{140}{512}\approx 0{,}27", 38, BLUE), 2.95), (tex(r"S=\frac{204}{512}\approx 0{,}40", 38, ORANGE), 1.85),
                                   (parts((r"\frac14=\frac{128}{512}<", INK), (r"\frac{140}{512}", BLUE), size=38), 0.55))
        ask = self.panel((tex(r"0{,}3\qquad 0{,}35\qquad 0{,}38\quad ?", 36), -0.75))[0]
        self.beat("quarter_out")
        self.gauge.k.s.set_value(s8), self.gauge.k.S.set_value(S8)
        self.go(off(*self.leftover), on(f), {self.disc.k.four: 1.0, self.disc.k.eight: 1.0, self.swept.op: 1.0}, self.late(low, up), self.sc(sa=win(1.0, 0.4, 1.0), Sa=win(1.0, 0.4, 1.0)), t=1.0)
        self.until_phrase("քառորդից մեծ է")
        self.go(on(less), self.beat_of(self.gauge.k.pc), t=1.0)
        self.until_phrase("Երրորդ տարբերակն էլ")
        self.go(self.sc(xc=1.0), t=0.6)
        self.until_phrase("Մնաց մեկ երրորդը")
        self.go(self.beat_of(self.gauge.k.pb), t=1.0)
        self.until_phrase("ուրիշ թվեր")
        self.go(self.sc(more=1.0), on(ask), t=0.7)
        self.finish_beat()
        self.leftover = [low, up, less, ask]

    # ================================================================ high point 2: sectors and columns

    def readout(self, word, mob, x):
        """A label and its number in one row, centred at x under a picture."""
        return at_mid(row(label(word, 26, MUTED), mob, buff=0.25), x, READ_Y)

    def b_match(self):
        h, d, p = self.hand, self.disc, Plot(graph=0.0)
        self.plot = p
        name = self.name = self.new(at_mid(tex("y=x^2", 38), PX + 1.15, PY + PSIDE - 0.35))
        x_is = self.new(at_left(tex(r"x=\frac{\theta}{2\pi}", 36), PANEL + 0.2, 3.10))
        r_is = self.new(at_left(tex("r=x", 36), PANEL + 2.75, 3.10))
        col, sec = Cols(4, only=[3]), Slice(0.75, 3 * TAU / 4, TAU)
        wide = self.new(still(two_way((float(px(0.75)), PY - 0.12), (float(px(1.0)), PY - 0.12)), stroke=(INK, 2.8)), at_mid(tex(r"\frac14", 28), float(px(0.75)) - 0.26, PY - 0.42))
        xa = float(px(0.80))
        tall = self.new(still(two_way((xa, PY + 0.03), (xa, float(py(9 / 16)) - 0.03)), stroke=(INK, 2.8)), at_mid(tex(r"\frac9{16}", 32), float(px(0.912)), float(py(0.28))))
        left = self.readout(W["part"], tex(r"\frac{9}{64}", 38, BLUE), C[0])
        right = self.readout(W["col_area"], tex(r"\frac{9}{64}", 38, BLUE), PX + PSIDE / 2)
        first = [self.new(left), self.new(right)]
        # eight parts: the numbers of the last part passed
        f, cols = Fan.of(8, low=1.0, up=1.0, lowg=0.0, upg=0.0), Cols(8, low=1.0, up=1.0, lowg=0.0, upg=0.0)
        self.eight, self.cols = f, cols
        words, ticks = [], []
        for word, x in ((W["part"], C[0]), (W["col_area"], PX + PSIDE / 2)):
            rows = [self.readout(word, tex(rf"\frac{{{i * i}}}{{512}}", 38, BLUE), x) for i in range(8)]
            keep = rows[7]
            words.append(self.new(keep[0]))
            for r in rows:
                r[1].move_to(keep[1].get_center())
            ticks.append(Ticker([r[1] for r in rows]))
        same = self.new(at_mid(tex("=", 56), 0.5 * (words[0].get_right()[0] + 0.9 + words[1].get_left()[0]), READ_Y))
        self.beat("match")
        self.go(off(*self.leftover, self.eight), self.sc(sa=0.0, Sa=0.0, more=0.0), {m.op: 0.0 for m in self.shown() if isinstance(m, Fan)}, {d.k.eight: 0.0, self.gauge.op: 0.35}, t=0.7)
        h.k.th.set_value(0.0), h.k.seg.set_value(1.0), h.k.pt.set_value(1.0)
        self.until_phrase("իքս քառակուսու գրաֆիկը")
        self.go(on(p), {p.k.graph: 1.0}, on(name), t=1.2)
        self.until_phrase("Իքսը պտույտի անցած մասն է")
        self.go(on(h, x_is), {p.k.walla: 1.0}, t=0.4)
        self.go({h.k.th: 3 * TAU / 4, p.k.wall: 0.75}, t=1.9, rate=linear)
        self.until_phrase("կետի հեռավորությունն")
        self.go(on(r_is), t=0.5)
        self.until_phrase("Ձեր սեկտորին")
        self.ready(col)
        self.go(on(sec), {col.k.low: 1.0, h.op: 0.25, p.k.walla: 0.0}, t=0.8)
        self.until_phrase("լայնությունը մեկ քառորդ է")
        self.go(on(wide), t=0.5)
        self.until_phrase("բարձրությունը")
        self.go(on(tall), t=0.5)
        self.until_phrase("Շրջանի ինչ մաս")
        self.go(on(first[0]), t=0.6)
        self.until_phrase("այնքան է սյան մակերեսը")
        self.go(on(first[1]), t=0.6)
        self.until_phrase("ութ մաս")
        self.go(off(sec, col, wide, tall, *first, h, x_is, r_is), {d.k.eight: 1.0}, t=0.5)
        h.k.th.set_value(0.0), p.k.wall.set_value(0.0)
        self.ready(f, cols)
        self.go(on(h, *words, *ticks), {p.k.walla: 1.0}, t=0.4)
        self.until_phrase("պտտենք ճառագայթը")
        steps = {t.k.i: (7.0, 1 / 8, 1.0, lambda u: np.floor(u * 7 + 1e-9) / 7) for t in ticks}
        self.turn({h.k.th: TAU, p.k.wall: 1.0, f.k.lowg: 8.0, f.k.upg: 8.0, cols.k.lowg: 8.0, cols.k.upg: 8.0}, steps, t=self.time_to("Ձևերը տարբեր են", 4.2, 5.2) - 0.1)
        self.until_phrase("Ձևերը տարբեր են")
        last_s, last_c = Slice(7 / 8, 7 * TAU / 8, TAU), Cols(8, only=[7], low=1.0)
        self.go({last_s.op: (1.0, 0.0, 1.0, there_and_back), last_c.op: (1.0, 0.0, 1.0, there_and_back)}, off(h), {p.k.walla: 0.0}, t=1.0)
        self.until_phrase("թվերը՝ հավասար")
        self.go(on(same), t=0.5)
        self.go(*self.pulse(same, s=1.25), t=0.7)
        self.finish_beat(HOLD["match"])
        self.leftover = [*words, *ticks, same]

    def b_third(self):
        p, g, d = self.plot, self.gauge, self.disc
        fine, fines = FineFan(n=8), FineCols(n=8)
        low = self.new(at_left(row(tex("s", 34, BLUE), label("՝ " + W["lower"], 24, BLUE), buff=0.05), PANEL, 3.45))
        up = self.new(at_left(row(tex("S", 34, ORANGE), label("՝ " + W["upper"], 24, ORANGE), buff=0.05), PANEL, 2.90))
        n_is = Live([("n=", lambda: fine.k.n.get_value(), 0, "", INK)], (PANEL + 3.05, 3.18), size=36)
        both = lambda: parts((r"s=\frac{140}{512}", BLUE), (r"\quad", INK), (r"S=\frac{204}{512}", ORANGE), size=32)
        at_disc, at_plot = C[0], PX + PSIDE / 2 - 0.10
        eights = [self.new(self.readout(W["part"], both(), at_disc)), self.new(self.readout(W["area"], both(), at_plot))]
        left = self.new(self.readout(W["part"], parts(("s_n", BLUE), (r"<\frac P\pi<", INK), ("S_n", ORANGE), size=36), at_disc))
        right = self.new(self.readout(W["area"], parts(("s_n", BLUE), (r"<\int_0^1\! x^2dx<", INK), ("S_n", ORANGE), size=34), at_plot))
        ends = at_mid(row(label(W["part"], 26, MUTED), tex(r"\frac P\pi=\frac13,", 38), tex(r"P=\frac{\pi}{3}", 38), buff=0.28), at_disc, READ_Y)
        found = [self.new(ends[0], ends[1]), self.new(self.readout(W["area"], tex(r"\int_0^1\! x^2dx=\frac13", 38), at_plot))]
        whole, middle = self.new(ends[2]), mean_disc()
        rows = []
        for i, (y, words, t) in enumerate(zip((2.55, 0.65, -1.25), ((tex("r", 36), W["mean_r"]), (tex("r^2", 36), W["mean_r2"]), (None, W["sq_mean"])),
                                              (r"\frac12", r"\frac13", r"\left(\tfrac12\right)^{\!2}=\frac14"))):
            what = row(words[0], label(words[1], 26, MUTED), buff=0.05) if words[0] else label(words[1], 26, MUTED)
            letter, value = label(W["abc"][i], 28), tex(t, 40)
            letter.move_to([PANEL + letter.width / 2, y, 0]), value.move_to([PANEL + 0.60, y, 0], aligned_edge=LEFT)
            what.move_to([PANEL + 0.60, y - 0.78, 0], aligned_edge=LEFT)
            rows.append(self.new(letter, what, value))
        s8, S8 = sums(8)
        self.beat("third")
        g.k.s.set_value(s8), g.k.S.set_value(S8)
        self.until_phrase("ստորին և վերին գումարները", lead=0.8)
        self.go({m.op: win(0.0, 0.0, 0.4) for m in self.leftover}, on(low, up), self.late(*eights), {g.op: 1.0}, self.sc(sa=1.0, Sa=1.0), t=0.9)
        self.until_phrase("Մասերը շատացնելիս")
        g.digits = 3
        g.source = lambda: sums(max(1, int(round(fine.k.n.get_value()))))
        self.go(on(fine, fines, n_is), off(self.eight, self.cols, *eights), {d.k.eight: 0.0, d.k.four: 0.0, self.swept.k.curve: 0.0, self.swept.k.area: 0.0}, t=0.5)
        self.go({fine.k.n: 64.0, fines.k.n: 64.0}, t=self.time_to("մեկ երրորդի", 4.6, 5.6) - 0.1, rate=ease_in_out_sine)
        self.until_phrase("մեկ երրորդի")
        self.go(on(left, right), t=0.7)
        self.until_phrase("շրջանի ճիշտ մեկ երրորդը")
        g.source = None
        self.go({m.op: win(0.0, 0.0, 0.5) for m in (fine, fines, n_is, low, up, left, right)}, self.sc(yes=1.0, sa=0.0, Sa=0.0, guess=1.0), {self.swept.k.curve: 1.0, self.swept.k.area: 1.6, p.k.area: 1.6}, self.late(*found, self.hand), t=0.9)
        self.go(on(whole), t=0.6)
        self.until_phrase("Կետի միջին հեռավորությունն")
        self.ready(middle)
        self.go(off(p, found[1], self.name, self.hand), self.beat_of(g.k.pa), self.late(rows[0]), {self.swept.k.area: 1.0}, t=0.8)
        self.go({middle.k.ring: 1.0}, t=1.8, rate=ease_in_out_sine)
        self.until_phrase("քառակուսիների միջինը")
        self.go(on(rows[1]), self.beat_of(g.k.pb), t=0.8)
        self.until_phrase("միջինի քառակուսին")
        self.go(on(rows[2]), {middle.k.fill: 1.0}, self.beat_of(g.k.pc), t=0.9)
        self.finish_beat()

    # ================================================================ stop 4: the friend's rule

    def b_slip_ask(self):
        unit, spiral_, all_ = Disc(), Swept(th=TAU), lengths()              # the spiral stays while the rule is said for any curve
        if getattr(self, "swept", None) in self.mobjects:
            self.swap(self.disc, unit), self.swap(self.swept, spiral_)
        old = {m.op: win(0.0, 0.0, 0.6) for m in self.shown() if m not in (unit, spiral_)}
        disc = self.rule_disc = RuleDisc(2.0)
        head = self.new(at_left(label(W["rule_of"], 26, MUTED), PANEL, 3.58))
        formula = at_left(tex(r"P=\int_0^{2\pi}\! r\,d\theta", 40), PANEL + 0.25, 2.42)
        self.rule = self.new(formula, around(formula, 0.18, color=INK, width=2.4))
        self.columns = x1, x2, x3 = PANEL + 0.15, PANEL + 1.33, PANEL + 3.45
        ys = self.row_y = (1.18, 0.55, -0.08, -0.72)
        top = self.new(at_mid(tex("r", 34, MUTED), x1, ys[0]), at_mid(label(W["rule"], 24, MUTED), x2, ys[0]), at_mid(label(W["area"], 24, MUTED), x3, ys[0]))
        two = self.new(at_mid(tex("2", 34), x1, ys[1]))
        first = self.new(at_mid(tex(r"2\cdot 2\pi=4\pi", 30), x2, ys[1]))
        second = self.new(at_mid(tex(r"\pi\cdot 2^2=4\pi", 30), x3, ys[1]))
        same = self.new(at_mid(tex(r"\checkmark", 34), (x2 + x3) / 2, ys[1]))
        yours = self.new(at_mid(tex("?", 38), x1, ys[2]), at_mid(tex("?", 38), x2, ys[2]), at_mid(tex("?", 38), x3, ys[2]))
        cond = self.new(at_left(row(label(W["yours"], 24, MUTED), tex(r"r>0,\ r\ne 2", 32, MUTED), buff=0.2), PANEL, -0.64))
        q = self.new(at_left(label(W["q4"], 28), PANEL, -1.32))
        self.beat("slip_ask")
        self.go(old, on(unit, spiral_), self.late(head), t=0.8)
        self.until_phrase("ինտեգրել հեռավորությունն")
        self.ready(all_)
        self.go(on(self.rule), {all_.k.g: 1.0}, t=1.6, rate=ease_in_out_sine)
        self.until_phrase("որի շառավիղը երկու է", lead=0.6)
        self.go(off(unit, spiral_, all_), self.late(disc, start=0.3), t=0.6)
        self.turn({disc.k.g: 1.0}, on(top, two), t=1.5)
        self.until_phrase("Ամբողջ պտույտը երկու պի է")
        self.go(on(first), t=0.6)
        self.until_phrase("շրջանի մակերեսն")
        self.go(on(second), t=0.6)
        self.go(on(same), t=0.4)
        self.until_phrase("Ճի՞շտ է կանոնը")
        self.go(on(q), t=0.5)
        self.until_phrase("Ընտրեք ուրիշ շառավիղ")
        self.go(on(yours, cond), t=0.6)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_c"], THINK["slip_ask"])
        self.slip = dict(q=q, cond=cond, yours=yours, row2=[two, first, second, same], head=head)

    def b_slip_answer(self):
        disc, T, ys = self.rule_disc, self.slip, self.row_y
        x1, x2, x3 = self.columns
        no = self.new(cross((PANEL + 3.35, 2.42), 0.22, 7))

        def cells(y, a, b, c, sign):
            return self.new(at_mid(tex(a, 34), x1, y), at_mid(tex(b, 34), x2, y), at_mid(tex(c, 34), x3, y), at_mid(tex(sign, 34), (x2 + x3) / 2, y))
        one = cells(ys[2], "1", r"2\pi", r"\pi", r"\ne")
        every = self.new(at_mid(tex("r", 34), x1, ys[3]), at_mid(tex(r"2\pi r", 34), x2, ys[3]), at_mid(tex(r"\pi r^2", 34), x3, ys[3]))
        radius = lambda: disc.k.r.get_value()
        live = Live([(r"2\pi r=", lambda: 2 * radius(), 1, r"\pi", INK), (r"\pi r^2=", lambda: radius() ** 2, 1, r"\pi", INK)], (C[0] - 2.05, READ_Y), size=36, gap=0.8)
        long = self.new(at_mid(label(W["length"], 26), C[0], 3.25))
        only = self.panel((tex(r"2\pi r=\pi r^2,\ r>0\ \Rightarrow\ r=2", 36), -1.72))[0]
        lesson = self.new(at_mid(label(W["one_example"], 28), 0.0, LOW_LINE))
        self.beat("slip_answer")
        self.go(off(*self.paused, T["q"], T["cond"], T["yours"]), on(no), t=0.5)
        self.until_phrase("եթե շառավիղը մեկ է")
        self.go({disc.k.r: 1.0, disc.k.rays: 0.6}, self.late(one), t=1.0, rate=ease_in_out_sine)
        self.until_phrase("Ձեր շառավիղն էլ")
        self.go(on(every, live), t=0.5)
        self.go({disc.k.r: 3.0}, t=self.time_to("շրջանագծի երկարությունը", 3.0, 4.5) - 0.2, rate=ease_in_out_sine)
        self.until_phrase("շրջանագծի երկարությունը")
        self.go({disc.k.rim: 1.0}, on(long), t=0.7)
        self.go({disc.k.r: 2.0}, t=self.time_to("երբ շառավիղը երկու է", 1.8, 4.0) - 0.2, rate=ease_in_out_sine)
        self.until_phrase("երբ շառավիղը երկու է")
        self.go(on(only), *self.pulse(*T["row2"], s=1.12), t=0.9)
        self.until_phrase("Մեկ ճիշտ օրինակը")
        self.go(off(live, long), {disc.k.rim: 0.0}, self.late(lesson), t=0.8)
        self.finish_beat()

    # ================================================================ why the square, and the sector

    def b_why_square(self):
        old = self.leave(share=0.6)
        pic, disc = twice(), share_of_disc()
        at = pic.places
        two = self.new(at_mid(row(label(W["area"], 28, MUTED), tex(r"\times 2", 46), buff=0.2), at["col"][0], at["col"][1]))
        four = self.new(at_mid(row(label(W["area"], 28, MUTED), tex(r"\times 2^2=\times 4", 46), buff=0.2), at["sec"][0], at["sec"][1]))
        r_, d_ = (self.new(at_mid(tex(t, 36), *disc.places[k])) for k, t in (("r", "r"), ("d", r"\Delta\theta")))
        full = parts((r"\pi", INK), ("r^2", INK), (r"\cdot", INK), (r"{\Delta\theta", INK), (r"\over", INK), ("2", INK), (r"\pi}", INK), size=48)
        at_left(full, PANEL + 0.2, 2.35)
        whole = self.new(full)
        slash = self.new(*[still(strokes([[m.get_left()[0] - 0.05, m.get_bottom()[1] - 0.06]], [[m.get_right()[0] + 0.05, m.get_top()[1] + 0.06]]), stroke=(INK, 4.0)) for m in (full[0], full[6])])
        result = at_left(tex(r"\frac12\,r^2\,\Delta\theta", 48), PANEL + 0.35, 0.55)
        framed = self.new(result, around(result, 0.22, color=INK, width=2.4))
        note = self.new(at_left(label(W["radians"], 26, MUTED), PANEL, -0.75))
        self.beat("why_square")
        self.ready(pic)
        self.go(old, {pic.k.col: win(1.0, 0.5, 1.0)}, t=0.7)
        self.until_phrase("երկու անգամ բարձր է")
        self.go({pic.k.two: 1.0}, self.late(two), t=1.1, rate=ease_in_out_sine)
        self.until_phrase("երկու անգամ երկար հատվածը")
        self.go({pic.k.sec: 1.0}, t=0.6)
        self.until_phrase("մեծացրած և՛ երկարությամբ")
        self.go({pic.k.big: 2.0}, t=1.6, rate=ease_in_out_sine)
        self.until_phrase("չորս անգամ մեծ է")
        self.go(on(four), t=0.6)
        self.until_phrase("Սեկտորը շրջանի նույն մասն է")
        self.go(off(pic, two, four), self.late(disc, r_, d_), t=0.8)
        self.go(on(whole), t=0.7)
        self.until_phrase("Պին կրճատվում է")
        self.allow_overlap(slash)                                     # the two strokes that cancel pi
        self.go(on(slash), t=0.5)
        self.until_phrase("շառավղի քառակուսու կեսը")
        self.go(on(framed), t=0.6)
        self.until_phrase("ռադիաններով")
        self.go(on(note), t=0.5)
        self.finish_beat()

    # ================================================================ the general figure and its area

    def b_region(self):
        old = self.leave(share=0.6)
        spans = ((ALPHA, BETA),)
        curve, area = Swept(general, spans, G, GU, th=BETA, area=0.0), Swept(general, spans, G, GU, curve=0.0)
        hand = Hand(general, spans, G, GU, reach=0.02, th=1.12)
        names = {"alpha": tex(r"\alpha", 38), "beta": tex(r"\beta", 38), "theta": tex(r"\theta", 36), "r": tex("r", 36)}
        ab = rays_ab(names)
        ab.k.th.set_value(1.12)
        self.figure = (curve, area, ab, hand)
        head = self.new(at_left(label(W["polar"], 26, MUTED), PANEL, 3.45))
        r_is = self.new(at_left(tex(r"r=r(\theta)", 40), PANEL, 2.75))
        cont = self.new(at_left(VGroup(row(tex("r", 34), label(W["cont"][0], 26), buff=0.05), row(tex(r"[\alpha,\,\beta]", 34), label(W["cont"][1], 26), buff=0.15)).arrange(DOWN, buff=0.14, aligned_edge=LEFT), PANEL, 1.80))
        plus = self.new(at_left(tex(r"r(\theta)\ge 0", 38), PANEL, 0.95))
        figure = self.new(at_left(tex(r"0\le\rho\le r(\theta),\ \ \alpha\le\theta\le\beta", 36), PANEL, -0.10))
        once = self.new(at_left(tex(r"\beta-\alpha\le 2\pi", 38), PANEL, -1.10))
        apart = self.new(at_left(lines(W["disjoint"], 24, MUTED), PANEL, -1.95))
        self.beat("region")
        self.go(old, on(ab), self.late(curve), t=0.9)
        self.until_phrase("անկյունով և հեռավորությամբ")
        self.go(on(hand, head, r_is), {ab.k.ang: 1.0}, t=0.7)
        self.until_phrase("անընդհատ ֆունկցիա")
        self.go(on(cont), t=0.5)
        self.go(on(plus), t=0.5)
        self.until_phrase("Պատկերը կենտրոնից", lead=1.1)
        self.go({ab.k.ang: 0.0, hand.k.th: ALPHA}, t=0.7, rate=ease_in_out_sine)
        self.ready(area)
        self.until_phrase("Պատկերը կենտրոնից")
        self.turn({hand.k.th: BETA, area.k.th: BETA}, {figure.op: win(1.0, 0.3, 0.5)}, t=self.time_to("ոչ ավելի, քան մեկ պտույտում", 3.0, 4.2) - 0.1)
        self.until_phrase("ոչ ավելի, քան մեկ պտույտում")
        self.go(on(once), off(hand), t=0.6)
        self.until_phrase("որպեսզի մասերն")
        self.go(on(apart), t=0.6)
        self.finish_beat()
        self.leftover = [head, r_is, cont, plus, figure, once, apart]

    def b_formula(self):
        curve, area, ab, _ = self.figure
        borders, middle, five = part_borders(5), middle_part(5), general_fan(5, low=1.0, up=1.0)
        red = general_fan(5, red=1.0)
        fine = FineFan(general, ALPHA, BETA, G, GU, n=5)
        m_, M_ = (self.new(at_mid(tex(t, 34, c), *polar(G, GU * r, q))) for t, c, r, q in (("m_i", BLUE, 0.42, np.pi / 2), ("M_i", ORANGE, 0.97, 1.40)))
        low = at_left(tex(r"s=\frac12\sum m_i^2\,\Delta\theta_i", 36, BLUE), PANEL, 3.25)
        up = at_left(tex(r"S=\frac12\sum M_i^2\,\Delta\theta_i", 36, ORANGE), PANEL, 2.25)
        low, up = self.new(low), self.new(up)
        two = parts(("s", BLUE), (r"\le", INK), (r"\frac12\int_\alpha^\beta\! r(\theta)^2\,d\theta", INK), (r"\le", INK), ("S", ORANGE), size=40)
        one = parts(("s", BLUE), (r"\le", INK), ("P", INK), (r"\le", INK), ("S", ORANGE), size=40)
        at_left(two, PANEL + 0.1, 0.30), at_left(one, PANEL + 0.1, 1.25)
        for piece_, under in zip(one, two):                              # the common bounds exactly one under the other
            piece_.set_x(under.get_center()[0])
        first, second = self.new(one), self.new(two)
        gap = self.new(at_left(parts(("S-s", RED), (r"\to 0,\ \ \max\Delta\theta_i\to 0", INK), size=34), PANEL, -0.70))
        law = at_left(tex(r"P=\frac12\int_\alpha^\beta\! r(\theta)^2\,d\theta", 46), PANEL + 0.25, -2.05)
        law = self.new(law, around(law, 0.22, color=INK, width=2.6))
        self.beat("formula")
        self.go(off(*self.leftover), on(borders), t=0.6)
        self.until_phrase("ամենափոքր և ամենամեծ")
        self.ready(middle)
        self.go({middle.k.lo: 1.0}, on(m_), t=0.6)
        self.go({middle.k.hi: 1.0}, on(M_), t=0.6)
        self.until_phrase("ներսի և դրսի սեկտորները", lead=0.6)
        self.go(on(five), off(middle), t=0.7)
        self.go(on(low, up), t=0.5)
        self.until_phrase("այս երկու գումարի միջև է")
        self.go(on(first), {area.k.area: (2.2, 0.0, 1.0, there_and_back)}, t=1.0)
        self.go(*self.pulse(one[0], one[4], s=1.35), t=0.9)
        self.until_phrase("Նույն երկու գումարի միջև")
        self.go(on(second), t=0.7)
        self.go(*self.pulse(one[0], one[4], two[0], two[4], s=1.35), t=1.0)
        self.until_phrase("Մասերը մանրացնելիս")
        self.go(off(five, borders, m_, M_, red), on(fine, gap), t=0.6)
        self.go({fine.k.n: 48.0}, t=self.time_to("ուրեմն մակերեսն", 3.0, 4.4) - 0.1, rate=ease_in_out_sine)
        self.until_phrase("ուրեմն մակերեսն")
        self.go(on(law), {fine.k.red: 0.0, fine.k.low: 0.0, fine.k.up: 0.0, area.k.area: 1.6}, t=0.8)
        self.finish_beat(HOLD["formula"])

    # ================================================================ stops 5 and 6: the lemniscate

    def b_task_ask(self):
        old = self.leave(share=0.6)
        disc = self.ldisc = Disc(CL, RL)
        hand = self.lhand = Hand(lemniscate, LEMNISCATE, CL, RL, seg=0.0, pt=0.0)
        ticks = self.lticks = angle_ticks()
        head = self.new(at_left(label(W["your_turn"], 30), PANEL, 3.45))
        eq = self.new(at_left(tex(r"r^2=\cos 2\theta", 46), PANEL, 2.70))
        real = self.new(at_left(row(row(tex("r", 34), label(W["real"], 26), buff=0.04), tex(r"r\ge 0", 34), buff=0.18), PANEL, 1.95))
        area = self.new(at_left(tex(r"P=\ ?", 42), PANEL + 3.05, 2.70, 1.4))
        span = self.new(at_left(tex(r"-\frac{\pi}{4}\le\theta\le\frac{7\pi}{4}", 36), PANEL, 1.10))
        q = self.new(at_left(lines(W["q5"], 27), PANEL, -0.25))
        self.beat("task_ask")
        self.go(old, self.late(head, disc, hand), t=0.8)
        self.until_phrase("Հեռավորության քառակուսին")
        self.go(on(eq), t=0.6)
        self.go(on(real), t=0.6)
        self.until_phrase("պատկերի մակերեսը")
        self.go(on(area), t=0.6)
        self.until_phrase("Սկսենք անկյուններից")
        self.go(on(ticks, span), t=0.8)
        self.until_phrase("ո՞ր անկյունների դեպքում")
        self.go(on(q), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause"], THINK["task_ask"])
        self.task = dict(head=head, eq=eq, real=real, area=area, span=span, q=q)

    def b_draw(self):
        T, hand = self.task, self.lhand
        sheets = self.sheets = allowed()
        curve = self.lcurve = Swept(lemniscate, LEMNISCATE, CL, RL, area=0.0)
        one = self.new(at_left(tex(r"-\frac{\pi}{4}\le\theta\le\frac{\pi}{4}", 32), PANEL, 1.10))
        two = self.new(at_left(tex(r"\frac{3\pi}{4}\le\theta\le\frac{5\pi}{4}", 32), PANEL + 2.45, 1.10, 1.95))
        good = self.new(at_left(tex(r"\cos 2\theta\ge 0", 38), PANEL, 0.10))
        ends = self.new(at_left(tex(r"\cos 2\theta=0:\ r=0", 32, MUTED), PANEL + 2.15, 0.10, 2.3))
        bad = self.new(at_left(row(tex(r"\cos 2\theta<0:\ r", 36, MUTED), label(W["none"], 25, MUTED), buff=0.13), PANEL, -0.75))
        wrong = self.new(at_left(tex(r"\cos\theta\ge 0", 38), PANEL, -1.75), cross((PANEL + 2.0, -1.75), 0.16))
        name = self.new(at_left(row(label(W["lemniscate"], 28), tex(r"\infty", 48), buff=0.25), PANEL, -2.75))
        self.beat("draw")
        self.ready(sheets)
        self.go(off(*self.paused, T["q"], T["span"]), {sheets.k.one: 1.0}, self.late(one, start=0.4), t=0.7)
        self.until_phrase("հակառակ կողմում")
        self.go({sheets.k.two: 1.0}, on(two), t=0.6)
        self.until_phrase("Այնտեղ կրկնակի անկյան")
        self.ready(curve)
        hand.k.seg.set_value(1.0), hand.k.pt.set_value(1.0)
        self.turn({hand.k.th: np.pi / 4, curve.k.th: np.pi / 4}, {good.op: win(1.0, 0.0, 0.2), ends.op: win(1.0, 0.7, 0.9)}, t=self.time_to("Մյուս անկյունների դեպքում", 2.8, 3.6) - 0.1)
        self.until_phrase("Մյուս անկյունների դեպքում")
        gap, petal = 1.15, 3.0
        self.turn({hand.k.th: 3 * np.pi / 4 - 1e-4, bad.op: win(1.0, 0.1, 0.5)}, t=gap)
        curve.k.th.set_value(3 * np.pi / 4)                              # nothing is drawn between the petals
        self.turn({hand.k.th: 5 * np.pi / 4, curve.k.th: 5 * np.pi / 4}, t=petal)
        self.turn({hand.k.th: 7 * np.pi / 4 - 1e-4}, t=gap)
        self.go(off(hand), t=0.3)
        self.until_phrase("Եթե հասել եք")
        far = too_wide()
        self.go(on(far), t=0.7)
        self.until_phrase("նայել եք անկյան")
        self.go(on(wrong), t=0.6)
        self.until_phrase("ոչ թե կրկնակի անկյան")
        self.go(off(far), {sheets.k.one: (2.6, 0.0, 1.0, there_and_back), sheets.k.two: (2.6, 0.0, 1.0, there_and_back)}, t=1.2)
        self.until_phrase("լեմնիսկատն է")
        self.go(on(name), self.beat_of(curve.k.lit), {sheets.k.one: 0.35, sheets.k.two: 0.35}, t=1.0)
        self.finish_beat()
        self.leftover = [T["head"], T["real"], T["area"], one, two, good, ends, bad, wrong, name]

    def b_area_ask(self):
        hand, curve = self.lhand, self.lcurve
        same = self.new(at_left(tex(r"r(\theta+\pi)=r(\theta)", 38), PANEL, 1.85))
        first = self.new(at_left(tex(r"P_1=\frac12\int_{-\pi/4}^{\pi/4}\!\cos 2\theta\,d\theta", 38), PANEL, 0.90))
        hint = self.new(at_left(tex(r"\left(\tfrac12\sin 2\theta\right)'=\cos 2\theta", 34, MUTED), PANEL, -0.10))
        q = self.new(at_left(lines(W["q6"], 27), PANEL, -1.10))
        right = Swept(lemniscate, LEMNISCATE[:1], CL, RL, th=np.pi / 4, curve=0.0, area=0.0)
        self.beat("area_ask")
        hand.k.th.set_value(-np.pi / 4 + 1e-4), hand.k.seg.set_value(1.0), hand.k.pt.set_value(1.0), hand.k.twin.set_value(1.0)
        self.go(off(*self.leftover), on(hand), t=0.6)
        self.go({hand.k.th: np.pi / 4 - 1e-4, same.op: win(1.0, 0.3, 0.6)}, t=2.6, rate=linear)
        self.go(off(hand), t=0.3)
        self.until_phrase("Աջ թերթիկի ինտեգրալը")
        self.ready(right)
        self.go({right.k.area: 1.6}, on(first), t=0.7)
        self.until_phrase("նախնականը")
        self.go(on(hint), t=0.5)
        self.until_phrase("ամբողջ պատկերի մակերեսը")
        self.go({curve.k.area: 1.6, right.k.area: 0.0}, on(q), t=0.7)
        self.until_phrase("Դադար տվեք")
        self.paused = self.think(W["pause_c"], THINK["area_ask"])
        self.last = dict(same=same, first=first, hint=hint, q=q, right=right)

    def b_area_answer(self):
        T, curve, sheets = self.last, self.lcurve, self.sheets
        total = self.new(at_left(tex("P=1", 48), PANEL + 3.05, 2.70, 1.4))
        half = self.new(at_left(tex(r"P_1=\frac14\bigl(1-(-1)\bigr)=\frac12", 38), PANEL, 1.85))
        double = self.new(at_left(tex(r"P=2\cdot\frac12=1", 38), PANEL, 0.90))
        x0, y0 = PANEL + 0.35, -2.75
        square = self.new(still(boxes(x0, x0 + RL, y0, y0 + RL), fill=(INK, 0.27), stroke=(INK, 3.2)), at_mid(tex("1", 34), x0 - 0.24, y0 + RL / 2),
                          at_mid(tex("1", 34), x0 + RL / 2, y0 - 0.28))
        word = self.new(at_mid(lines(W["unit_square"].split(), 26), x0 + RL / 2, y0 + RL / 2))
        cos_ = cosine()
        head = self.new(at_left(label(W["whole_turn"], 26), PANEL, 0.12))
        zero = self.new(at_left(tex(r"\frac12\int_{-\pi/4}^{7\pi/4}\!\cos 2\theta\,d\theta=0", 36), PANEL, -2.76))
        rule = self.new(at_mid(label(W["first_angles"], 28), 0.0, LOW_LINE))
        self.beat("area_answer")
        self.go(off(*self.paused, T["q"], T["hint"]), on(total), t=0.3)
        self.until_phrase("Աջ թերթիկը")
        self.go({T["right"].k.area: 1.0, T["same"].op: win(0.0, 0.0, 0.4), T["first"].op: win(0.0, 0.0, 0.4)}, self.late(half), t=0.8)
        self.until_phrase("երկուսը միասին")
        self.go({T["right"].k.area: 0.0}, on(double), t=0.6)
        self.until_phrase("միավոր քառակուսու")
        self.go(on(square, word), {curve.k.lit: (1.0, 0.0, 1.0, there_and_back)}, t=1.0)
        self.until_phrase("ամբողջ պտույտի ինտեգրալը", lead=0.7)
        self.go({square.op: win(0.0, 0.0, 0.5), word.op: win(0.0, 0.0, 0.5)}, self.late(head, cos_), t=0.7)
        self.go({cos_.k.g: 1.0, cos_.k.plus: win(1.0, 0.7, 1.0)}, t=1.2, rate=linear)
        self.until_phrase("կոսինուսի բացասական մասերը")
        self.go({cos_.k.minus: 1.0}, t=0.5)
        self.go({cos_.k.beat: (1.0, 0.0, 1.0, there_and_back)}, on(zero), t=0.9)
        self.until_phrase("պատկեր չկա")
        self.go({sheets.k.none: (1.0, 0.0, 1.0, there_and_back)}, t=1.2)
        self.until_phrase("Նախ անկյունները")
        self.go(on(rule), t=0.6)
        self.finish_beat(HOLD["area_answer"])

    # ================================================================ takeaway and the open question

    def takeaway_rows(self):
        x, xt = -4.05, -2.65                                          # the small pictures, the words
        ys = (1.95, -0.85, -2.65)
        c1, c2, c3 = np.array([x, ys[0] - 0.45]), np.array([x - 0.55, ys[1] - 0.55]), np.array([x, ys[2]])
        t = np.linspace(np.radians(35), np.radians(145), 5)
        fan = Fan(t, (0.75, 0.87, 0.95, 0.93), (0.93, 1.05, 1.12, 1.02), c1, 1.0, z=6, low=1.0, up=1.0, lowg=0.0, upg=0.0)
        a, b = np.radians(20), np.radians(62)

        def twofold(s, v):
            s["big"].put(piece(c2, 0, 0.65 * v.big, a, b), fill=(INK, 0.12 * v.a), stroke=(INK, 2.6, v.a))
            s["small"].put(piece(c2, 0, 0.65, a, b), fill=(INK, 0.30 * v.a), stroke=(INK, 2.6, v.a))
        two = Drawn(twofold, [("shapes", "big"), ("shapes", "small")], z=6, big=1.0)
        loop, ray = Swept(lemniscate, LEMNISCATE, c3, 0.92), Hand(lemniscate, LEMNISCATE, c3, 0.92, z=6.3)
        self.icons = SimpleNamespace(fan=fan, two=two, loop=loop, ray=ray)
        law = tex(r"P=\frac12\int_\alpha^\beta\! r(\theta)^2\,d\theta", 48)
        cond = VGroup(row(row(tex("r", 32), label(W["cont"][0], 26), buff=0.04), tex(r"[\alpha,\,\beta]", 32), label(W["cont"][1], 26), buff=0.12),
                      tex(r"r(\theta)\ge 0,\quad \beta-\alpha\le 2\pi", 34), label(W["radians"], 26)).arrange(DOWN, buff=0.20, aligned_edge=LEFT)
        first = at_left(VGroup(law, cond).arrange(DOWN, buff=0.42, aligned_edge=LEFT), xt, ys[0], 9.0)
        second = at_left(VGroup(label(W["c2"], 28), row(label(W["c2b"][0], 28), tex(r"\times 2\,\Rightarrow", 40), label(W["c2b"][1], 28), tex(r"\times 4", 40), buff=0.18)).arrange(DOWN, buff=0.18, aligned_edge=LEFT),
                         xt, ys[1], 9.0)
        third = at_left(lines(W["c3"], 28), xt, ys[2], 9.0)
        return [self.new(law, around(law, 0.18, color=INK, width=2.4)), self.new(cond), self.new(second), self.new(third)]

    def freeze(self, drawn):
        """The picture of a moving helper as a still one with exactly the same look; it takes its place and can be moved with the card."""
        still_ = self.new(*[m.copy() for m in drawn.s.values() if any(len(q.points) for q in m.get_family())])
        for m in still_.get_family():                                  # the layers of a glow share one array of points: scale and shift would
            m.points = np.array(m.points)                              # change it once for every layer
        self.swap(drawn, still_)
        return still_

    def b_takeaway(self):
        old = self.leave()
        self.card = rows = self.takeaway_rows()
        self.beat("takeaway")
        self.go(old, t=0.7)
        self.until_phrase("սեկտորներ է ծածկում", lead=0.9)
        i = self.icons
        self.ready(i.fan)
        self.go(on(rows[0], rows[1]), t=0.7)
        self.turn({i.fan.k.lowg: 4.0, i.fan.k.upg: 4.0}, t=self.time_to("Երկու անգամ երկար", 3.0, 4.5) - 0.6)
        self.until_phrase("Երկու անգամ երկար")
        self.go(on(rows[2], i.two), t=0.6)
        self.go({i.two.k.big: 2.0}, t=1.8, rate=ease_in_out_sine)
        self.until_phrase("միայն այն անկյունները")
        i.loop.k.th.set_value(-np.pi / 4)
        self.go(on(rows[3], i.ray), t=0.6)
        self.ready(i.loop)
        for a, b, t in ((-1, 1, 1.5), (1, 3, 0.8), (3, 5, 1.5), (5, 7, 0.8)):          # quarters of pi: petal, empty part, petal, empty part
            i.loop.k.th.set_value(a * np.pi / 4), i.ray.k.th.set_value(a * np.pi / 4 + (0 if a in (-1, 3) else 1e-3))
            self.turn({i.ray.k.th: b * np.pi / 4 - (0 if a in (-1, 3) else 1e-3), i.loop.k.th: b * np.pi / 4}, t=t)
        self.go(off(i.ray), t=0.3)
        self.finish_beat()
        self.card = [*rows, self.freeze(i.fan), self.freeze(i.two), self.freeze(i.loop)]

    def b_closing(self):
        unit, y = 1.38, 0.85
        places = ((2.35, y), (5.35, y))
        rings = [Disc(c, unit) for c in places]
        curves = [Swept(lambda t, k=k: np.abs(np.cos(k * np.asarray(t, float))), ((0.0, TAU),), c, unit) for k, c in zip((2, 3), places)]
        hands = [Hand(lambda t, k=k: np.abs(np.cos(k * np.asarray(t, float))), ((0.0, TAU),), c, unit) for k, c in zip((2, 3), places)]
        eqs = [self.new(at_mid(tex(rf"r=|\cos {k}\theta|", 36), c[0], y - unit - 0.42)) for k, c in zip((2, 3), places)]
        x = 0.85
        head = self.new(at_left(label(W["home"], 26), x, 3.35, 6.0))
        question = self.new(at_left(label(W["home_q"], 28), x, -2.00, 6.0))
        comments = self.new(at_left(label(W["comments"], 23, MUTED), x, -2.62, 6.0))
        credit = self.new(at_left(label(W["credit"], 22, MUTED), -6.70, -3.66, 8.6))
        self.beat("closing")
        group = VGroup(*self.card)
        middle, k = group.get_center(), 0.78
        goal = np.array([-6.72 + k * group.width / 2, 0.15, 0.0])
        self.go(*[m.animate.scale(k, about_point=middle).shift(goal - middle) for m in self.card], t=1.2)
        self.go(on(head), t=0.6)
        self.until_phrase("պատասխանը գրեք")
        self.go(on(comments), t=0.6)
        self.until_phrase("երկու ծաղիկ")
        self.go(on(*rings), t=0.7)
        for i, (phrase, wait) in enumerate((("Առաջինի դեպքում", 2.6), ("երկրորդի դեպքում", 2.2))):
            if i == 0:
                self.until_phrase("Առաջինի դեպքում")
            else:
                self.until_phrase("երկրորդի դեպքում")
            self.go(on(hands[i], eqs[i]), t=0.4)
            self.ready(curves[i])
            self.turn({hands[i].k.th: TAU, curves[i].k.th: TAU}, t=wait - (0.0 if i == 0 else 0.3))
            self.go(off(hands[i]), t=0.2)
        self.until_phrase("Համեմատեք")
        self.go(on(question, credit), t=0.7)
        self.finish_beat(HOLD["closing"])
