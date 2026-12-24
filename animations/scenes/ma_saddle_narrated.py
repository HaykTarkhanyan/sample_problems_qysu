"""Up on all four sides: is it a minimum? Extremum of a function of two variables (script:
math_analysis/active_videos/saddle/PLAN.md, version 2). Narration: narration/ma_saddle.hy.json (20 beats, six stops); surface, sections,
turning plane, graph of the coefficient, slider: ma_saddle_stage.py.

A walker at night on x² + 3xy + y²: up along both axes (stop 1), a point below (stop 2); a turning section draws the saddle; its
coefficient; x² + bxy + y² while b grows, from bowl to saddle (stop 3); the second derivatives; completing the square (stop 4); the rule;
determinant 0 (stop 5); x³ - 3x + y² (stop 6); takeaway and an open question.

Steps (from animations/, Python of the main checkout; everything heavy on the render bench, not on the laptop):
    tools/non_essential/check_anchors.py scenes/ma_saddle_narrated.py narration/ma_saddle.hy.json
    tools/non_essential/draft_narration.py narration/ma_saddle.hy.json
    NARRATION_DRAFT=1 tools/non_essential/layout_check.py scenes/ma_saddle_narrated.py MaSaddleNarrated
    NARRATION_DRAFT=1 MA_FROM=turn MA_TO=turn tools/render_check.py scenes/ma_saddle_narrated.py MaSaddleNarrated
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Create, FadeIn, FadeOut, Line, RoundedRectangle, VGroup, there_and_back,
)

from _discrete import pause_icon, tex_parts  # noqa: E402
from ma_saddle_stage import (  # noqa: E402
    FLAT, INK, LAST, MUTED, ORANGE, RED, VIEWS, BG, Degrees, Film, Front, Picture, Slider, Track, Wave, around, circle, coefficient,
    family, fit, label, quartic, ray, smooth, still, tex, Plot,
)

# ---------------------------------------------------------------- the words on the screen
TITLE = "Չորս կողմում վերելք է. ուրեմն մինիմո՞ւմ է"
TITLE_2 = "Երկու փոփոխականի ֆունկցիայի էքստրեմումը"
W = {
    "sure": "Մոտակայքում ավելի ցածր տեղ չկա՞",
    "lower": "Սկզբնակետից ցածր կետ կա՞",
    "yours": "ձեր կետի համար՝ նույնը",
    "is_min": "P₀-ն մինիմումի կետ է, եթե",
    "fails": ("ցանկացած շրջանում կան", "կետեր"),
    "section": "հատույթ", "front": "նույն հատույթը՝ դիմացից", "saddle_point": "թամբի կետ",
    "smallest": "ամենափոքրը",
    "until": "մինիմումի կետ է մինչև",
    "yes_min": "մինիմումի կետ է", "no_min": "մինիմումի կետ չէ",
    "inner": "P₀-ն ներքին կետ է, f-ը P₀-ի մոտ դիֆերենցելի է,", "twice": "իսկ P₀ կետում՝ երկու անգամ դիֆերենցելի",
    "min_at": "մինիմում P₀-ում", "ours": "մեր թամբը՝",
    "sign": "Ի՞նչ նշան ունի f-ը",
    "general": "ընդհանուր դեպքում", "det": "որոշիչ", "alone": "երբ առաջին քառակուսին 0 է",
    "theorem": "Թեորեմ 4.2", "near": "P₀-ի մոտ",
    "min": "մինիմում", "max": "մաքսիմում", "none": "էքստրեմում չկա", "none_saddle": "էքստրեմում չկա՝ թամբի կետ",
    "small_t": "փոքր t", "our": "մեր օրինակում",
    "claim": "«D = 0, ուրեմն միշտ մինիմում է»", "right?": "Ճի՞շտ է ընկերս",
    "silent": "D = 0՝ կանոնը չի որոշում",
    "local": "լոկալ մինիմում", "far": "հեռվում՝",
    "your_turn": "Ձեր հերթն է", "step": "s և y՝ փոքր քայլեր կետից", "along_x": "x-ի ուղղությամբ՝", "along_y": "y-ի ուղղությամբ՝",
    "axes_no": "Երկու առանցքով վերելքը դեռ մինիմում չէ", "all_dirs": "պետք է նայել բոլոր ուղղություններով",
    "no_verdict": "կանոնը չի որոշում",
    "home": "Մի հարց տանը մտածելու համար", "every_line": ("Սկզբնակետով անցնող ցանկացած ուղղի վրա", "սկզբնակետը լոկալ մինիմումի կետ է"),
    "ask": "Սկզբնակետը w-ի մինիմումի կե՞տ է", "justify": "Հիմնավորեք պատասխանը",
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
}
CHOOSE, COMPUTE, SOLVE = "Դադար տվեք և ընտրեք", "Դադար տվեք և հաշվեք", "Դադար տվեք և լուծեք"
PREDICT = ("ոչ, ոչ մի տեղ", "մոտակայքում՝ ոչ, հեռվում՝ այո", "այո, որքան ասես մոտ")
TASK = ("մինիմում", "մաքսիմում", "էքստրեմում չկա")
LETTERS = ("ա)", "բ)", "գ)")
PAUSES = dict(predict_ask=6, find_ask=8, family_ask=7, square_ask=8, slip_ask=7, task_ask=8)      # seconds of the ring

# ---------------------------------------------------------------- places
HOME = dict(x=-2.9, y=-0.4)                                              # the picture beside the right column
PX, PW = 1.35, 5.5                                                       # the right column: its left edge, its width
FN_Y = 2.95                                                              # the function
SMALL = 22


# ---------------------------------------------------------------- small flat things (as in ma_two_vars_narrated.py)

def put(mob, x, y, width=PW):
    """Left end at x, middle at y, never wider than `width`."""
    fit(mob, width)
    return mob.move_to([x + mob.width / 2, y, 0])


def words(rows, size=26, color=INK, buff=0.12):
    rows = (rows,) if isinstance(rows, str) else rows
    return VGroup(*[label(r, size, color) for r in rows]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def line(*parts, buff=0.2):
    """Words and formulas in one row."""
    return VGroup(*parts).arrange(RIGHT, buff=buff)


def check_mark(size=40):
    return tex(r"\checkmark", size, INK)


def cross_mark(size=0.14, color=INK):
    return VGroup(Line([-size, -size, 0], [size, size, 0]), Line([-size, size, 0], [size, -size, 0])).set_stroke(color, 4.5)


def pulse(*mobs, s=1.16):
    return [m.animate(rate_func=there_and_back).scale(s) for m in mobs]


def box(w, h, color=INK, fill=0.0):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=2.5).set_fill(BG, opacity=fill)


def framed(mob, pad=0.12, color=INK):
    return box(mob.width + 2 * pad, mob.height + 2 * pad, color).move_to(mob)


class Card:
    """A question with three lettered options in the right column."""

    def __init__(self, question, options, top, size=25, low=-2.52):
        x0, x1 = PX - 0.22, PX + PW + 0.12
        self.frame = box(x1 - x0, top - low).move_to([(x0 + x1) / 2, (top + low) / 2, 0])
        self.question = put(question, PX, 0, PW - 0.1)
        self.rows = VGroup(*[label(f"{a}  {o}", size) for a, o in zip(LETTERS, options)])
        self.rows.scale(min(1.0, (PW - 0.7) / max(r.width for r in self.rows)))
        room = top - 0.2 - (Film.STOP[1] + 0.36)
        heights = [self.question.height, *[r.height for r in self.rows]]
        gap = (room - sum(heights)) / len(heights)
        y = top - 0.2
        for m, h in zip((self.question, *self.rows), heights):
            put(m, PX + (0 if m is self.question else 0.12), y - h / 2, PW - 0.7)
            y -= h + gap
        self.marks = []

    def mark(self, i, good):
        m = check_mark() if good else cross_mark()
        m.next_to(self.rows[i], RIGHT, buff=0.25)
        self.marks.append(m)
        return FadeIn(m, scale=1.4)

    def mobs(self):
        return [self.frame, self.question, self.rows, *self.marks]


class MaSaddleNarrated(Film):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_saddle"
    BEATS = ("hook", "cross", "predict_ask", "find_ask", "find_answer", "turn", "coefficient", "family_ask", "bend", "general",
             "square_ask", "square_answer", "rule", "slip_ask", "slip_answer", "task_example", "task_ask", "task_answer", "takeaway", "closing")

    def construct(self):
        self.b, self.c = Track(self, 3.0), Track(self, 0.0)
        self.fam = family(lambda: self.b())
        self.p = Picture(self, self.fam, x=0.0, y=-0.45, zoom=1.35, **VIEWS["C"])
        self.gone, self.items = [], []                                   # flat things and parts of the picture to clear later
        self.run_beats()

    # ---------- helpers

    def leave(self, *mobs):
        self.gone += mobs

    def leave_items(self, *items):
        self.items += items

    def clear(self, *more, keep=()):
        """Animations that take away what the last beats left."""
        out = [FadeOut(m) for m in (*self.gone, *more) if m not in keep]
        for i in self.items:
            h = i.hide()                                                 # a section gives several animations
            out += h if isinstance(h, list) else [h]
        self.gone, self.items = [m for m in self.gone if m in keep], []
        return out

    def rows(self, *mobs):
        """Bring flat things in and remember them."""
        self.leave(*mobs)
        return [FadeIn(m, shift=UP * 0.08) for m in mobs]

    def stop(self, text):
        """The pause sign, at its fixed place."""
        s = VGroup(pause_icon(INK), label(text, 26)).arrange(RIGHT, buff=0.25)
        fit(s, 3.7)
        return s.move_to([self.STOP[0] + s.width / 2, self.STOP[1], 0])

    def pause(self, text):
        """The end of a stop: the sign with its words, then the ring for the whole pause."""
        s = self.stop(text)
        self.play(FadeIn(s), run_time=0.5)
        self.finish_beat()
        self.think(s, PAUSES[self._key])
        self.play(FadeOut(s), run_time=0.3)

    def legs(self, track, *places):
        """One smooth move of a track through (value, phrase): it has the value when the voice reaches the phrase."""
        t0, v0 = 0.0, track()
        stops = [(0.0, v0)] + [(self.cue(s, lead=0.15), v) for v, s in places]
        speeds = [(b - a) / (t - s) for (s, a), (t, b) in zip(stops, stops[1:])]
        for i, ((s, _), (t, v)) in enumerate(zip(stops, stops[1:])):
            end = 0.0 if i == len(speeds) - 1 else (speeds[i] + speeds[i + 1]) / 2
            track.go(v, t - s, delay=s, speed=end)

    @staticmethod
    def even(track, b, seconds, delay=0.0, ramp=0.7):
        """Move a track to b at one steady speed, with a short soft start and end."""
        a = track()
        v = (b - a) / (seconds - ramp)
        track.go(a + v * ramp / 2, ramp, delay=delay, speed=v)
        track.go(b - v * ramp / 2, seconds - 2 * ramp, delay=delay + ramp, speed=v)
        track.go(b, ramp, delay=delay + seconds - ramp)

    def switch(self, seconds=0.4):
        """Take the picture away for a moment to change what it shows; the caller brings it back with self.back()."""
        self.play(self.p.master.animate.set_value(0.0), *self.clear(), run_time=seconds)

    def back(self, *more, seconds=0.5):
        self.play(self.p.master.animate.set_value(1.0), *more, run_time=seconds)

    def function(self, middle="3"):
        return put(tex_parts(["f(x,y)=", "x^2", "+", middle, "xy", "+", "y^2"], 44), PX, FN_Y)

    # ================================================================ at night

    def b_hook(self):
        self.beat("hook")
        p = self.p
        self.lamp = Track(self, 1.2)
        self.me = p.dot((0, 0, 0), INK, 0.1, self.lamp, band=LAST)
        self.head = VGroup(label(TITLE, 34).move_to([0, 3.5, 0]), label(TITLE_2, 24, MUTED).move_to([0, 3.0, 0]))
        self.until_phrase("Գիշեր է")
        self.play(p.floor.to(0.75), self.me.show(), FadeIn(self.head), run_time=0.9)
        self.reach = [Track(self, 0.0) for _ in range(4)]
        self.arms = [p.arm(d, r, k=lambda: 1.0, shade=0.0) for d, r in zip((0.0, 180.0, 90.0, 270.0), self.reach)]
        for a in self.arms:
            a.now()
        self.until_phrase("Դեպի արևելք")
        self.reach[0].go(0.8, 1.7)
        self.until_phrase("դեպի արևմուտք")
        self.reach[1].go(0.8, 1.7)
        self.until_phrase("Դեպի հյուսիս")
        self.reach[2].go(0.8, 1.7)
        self.until_phrase("դեպի հարավ")
        self.reach[3].go(0.8, 1.7)
        self.until_phrase("Մնացածը")
        asks = [p.tag(tex("?", 52), np.array([*ray(a, 0.95), 0.0]), (0, 0)) for a in (45, 135, 225, 315)]
        self.play(*[m.show() for m in asks], run_time=0.8)
        self.until_phrase("Կարո՞ղ է նա")
        self.play(*self.subtitle(W["sure"]), run_time=0.7)
        self.finish_beat()
        self.leave_items(*asks)

    def b_cross(self):
        self.beat("cross")
        p = self.p
        self.until_phrase("Բարձրությունը գրենք")
        p.view.fly(1.6, **HOME, zoom=1.0)
        self.lamp.go(0.5, 1.6)
        self.names = p.names()
        self.play(*self.clear(self.head), *self.subtitle(None), p.floor.show(), *[n.show() for n in self.names], run_time=0.8)
        fn = self.fn = self.function()
        self.until_phrase("իքս քառակուսի, գումարած")
        self.play(FadeIn(fn[:2]), run_time=0.5)
        self.until_phrase("երեք իքս իգրեկ")
        self.play(FadeIn(fn[2:5]), run_time=0.5)
        self.until_phrase("իգրեկ քառակուսի։")
        self.play(FadeIn(fn[5:]), run_time=0.5)
        self.add(fn)
        self.until_phrase("սկզբնակետում է")
        p.flash((0, 0, 0))
        zero = put(tex("f(0,0)=0", 38), PX, 2.2)
        self.play(*self.rows(zero), run_time=0.6)
        self.until_phrase("Իքսերի առանցքի վրա")
        for r in self.reach[:2]:
            r.go(p.R, 1.3)
        self.arm_names = [p.tag(tex(s, 36, ORANGE), q, sh) for s, q, sh in (("x^2", (p.R, 0, p.R**2), (0.28, 0.22)), ("y^2", (0, p.R, p.R**2), (0.36, 0.1)))]
        self.play(*self.rows(put(tex_parts(["y=0:", r"\quad f=x^2"], 38), PX, 1.6)), run_time=0.6)
        self.play(self.arm_names[0].show(), run_time=0.5)
        self.until_phrase("իգրեկների առանցքի վրա")
        for r in self.reach[2:]:
            r.go(p.R, 1.3)
        self.play(*self.rows(put(tex_parts(["x=0:", r"\quad f=y^2"], 38), PX, 1.0)), run_time=0.6)
        self.play(self.arm_names[1].show(), run_time=0.5)
        self.until_phrase("ճյուղերը դեպի վեր")
        self.play(*[a.glow.animate(rate_func=there_and_back).set_value(2.4) for a in self.arms], run_time=1.6)
        self.finish_beat()

    def b_predict_ask(self):
        self.beat("predict_ask")
        self.until_phrase("Սկզբնակետը համեմատենք")
        c = self.card = Card(label(W["lower"], 27), PREDICT, 0.5)
        self.allow_overlap(c.frame)
        self.play(FadeIn(c.frame), FadeIn(c.question), run_time=0.6)
        self.until_phrase("Առաջին տարբերակ")
        self.play(FadeIn(c.rows[0], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Երկրորդ")
        self.play(FadeIn(c.rows[1], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Երրորդ")
        self.play(FadeIn(c.rows[2], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Դադար տվեք")
        self.pause(CHOOSE)

    def b_find_ask(self):
        self.beat("find_ask")
        c, fn = self.card, self.fn
        # the three options stay as a short list, without a mark
        self.options = [put(label(f"{a}  {o}", SMALL), PX, y) for a, o, y in zip(LETTERS, PREDICT, (2.25, 1.83, 1.41))]
        self.play(*self.clear(), *[FadeOut(m) for m in c.mobs()], run_time=0.35)
        self.play(*[FadeIn(m) for m in self.options], run_time=0.45)
        self.until_phrase("Գոյություն ունի՞ կետ")
        ask = put(tex(r"f(x,y)<0\ ?", 44), PX, 0.55)
        self.play(*self.rows(ask), run_time=0.6)
        self.until_phrase("Քառակուսիները")
        sq = put(tex(r"x^2\ge 0,\quad y^2\ge 0", 36, MUTED), PX, -0.1)
        self.play(*self.rows(sq), *pulse(fn[1], fn[6], s=1.25), run_time=0.9)
        self.until_phrase("միայն արտադրյալը")
        around_ = framed(fn[3:5], 0.09)
        self.allow_overlap(around_)
        self.play(Create(around_), run_time=0.7)
        self.leave(around_)
        self.until_phrase("Իքսը վերցրեք մեկ")
        self.play(*self.rows(put(tex_parts(["f(1,y)=1+3y+y^2", r",\quad y=\ ?"], 40), PX, -0.95)), run_time=0.7)
        self.until_phrase("Դադար տվեք")
        self.pause(COMPUTE)

    def b_find_answer(self):
        self.beat("find_answer")
        p, o = self.p, self.options
        self.until_phrase("երբ իգրեկը մինուս մեկ է")
        t = self.t = Track(self, 1.0)
        at = lambda s=1: np.array([s * t(), -s * t(), -t() ** 2])
        self.red = [p.arm(d, np.sqrt(2), lambda: np.sqrt(2) * t(), k=lambda: -0.5, shade=0.0) for d in (-45.0, 135.0)]
        low = [p.dot(lambda s=s: at(s), RED, 0.085, 1.0) for s in (1, -1)]
        post = p.seg(lambda: at() * [1, 1, 0], at, INK, 2.4, alpha=0.7)
        foot = p.dot(lambda: at() * [1, 1, 0], INK, 0.05, 0.0)
        name = p.tag(tex("(1,-1)", 32), (1, -1, 0), (0.62, 0.12))
        for a in self.red:
            a.now()
        self.play(*self.clear(), foot.show(), post.grow(), low[0].show(), name.show(), run_time=0.8)
        self.until_phrase("մեկ հանած երեք")
        val = put(tex_parts(["f(1,-1)=1-3+1=", "-1"], 40), PX, 0.65)
        val[1].set_color(RED)
        marks = [cross_mark().next_to(o[0], RIGHT, buff=0.25)]
        self.play(*self.rows(val), run_time=0.6)
        self.play(FadeIn(marks[0], scale=1.4), run_time=0.5)
        self.until_phrase("մոտեցնենք սկզբնակետին")
        t.go(0.2, 5.5)
        self.play(low[1].show(), name.hide(), run_time=0.8)
        self.until_phrase("տե քառակուսով")
        gen = put(tex_parts([r"f(tx,ty)=t^2\cdot f(x,y)", r",\quad 0<t<1"], 38), PX, -0.05)
        self.play(*self.rows(gen, put(label(W["yours"], SMALL, MUTED), PX, -0.55)), run_time=0.7)
        self.until_phrase("ճիշտ է երրորդը")
        marks += [check_mark().next_to(o[2], RIGHT, buff=0.25), cross_mark().next_to(o[1], RIGHT, buff=0.25)]
        d1 = put(line(label(W["is_min"], 24), tex(r"\exists\delta>0:", 36)), PX, -1.25)
        d2 = put(tex(r"f(P)\ge f(P_0)\quad\forall P\in B(P_0,\delta)", 38), PX, -1.8)
        self.play(FadeIn(marks[1], scale=1.4), FadeIn(marks[2], scale=1.4), FadeIn(d1), FadeIn(d2), run_time=0.6)
        self.until_phrase("մինիմումի կետ չէ")
        d3 = put(line(label(W["fails"][0], 24), tex("f<0", 36, RED), label(W["fails"][1], 24), buff=0.14), PX, -2.4)
        self.play(FadeIn(d3, shift=UP * 0.08), run_time=0.6)
        self.finish_beat()
        self.leave(*o, *marks)
        self.definition = [d1, d2, d3]
        self.leave_items(*self.red, *low, post, foot)

    # ================================================================ the section turns and draws the saddle

    def b_turn(self):
        self.beat("turn")
        p = self.p
        self.until_phrase("Միացնենք լույսը")
        self.play(*self.clear(), run_time=0.7)                           # the definition stays a little longer
        angle = self.angle = Track(self, 0.0)
        p.sweep, p.plane_at = angle, angle
        p.net.now()
        cut = self.cut = p.section(angle, k=lambda: coefficient(angle()))
        self.until_phrase("ուղղաձիգ հարթություն")
        self.play(p.plane.show(), *cut.show(), *[a.hide() for a in (*self.arms, *self.arm_names)], run_time=0.9)
        self.until_phrase("հատման կորն")
        front = self.front = Front(self, lambda: coefficient(angle()))
        name = p.tag(label(W["section"], 26), lambda: np.array([*ray(angle(), 0.62 * p.R), coefficient(angle()) * (0.62 * p.R) ** 2]), (-0.7, 0.5))
        cap = put(label(W["front"], 24, MUTED), front.x - 1.07 * front.half, front.y - 0.75)
        self.play(*[FadeOut(m) for m in self.definition], *cut.light(2.4, rate_func=there_and_back), name.show(), run_time=0.9)
        self.play(*[FadeIn(m) for m in (*front.flat, cap)], front.curve.show(), run_time=0.7)
        deg = Degrees(self, angle, (PX + 0.1, 2.05, 0))
        self.until_phrase("Իքսերի առանցքի վրա")
        self.play(deg.show(), run_time=0.5)
        self.until_phrase("Կտրուկ է դառնում", lead=0.15)
        self.legs(angle, (90.0, "Իսկ հիմա բացվում"), (FLAT[0], "պառկում և"), (135.0, "Ձեր գտած կետն"), (FLAT[1], "նորից պառկում է"), (180.0, "Ստացվեց թամբ"))
        self.play(name.hide(), run_time=0.5)
        self.until_phrase("հասնում ենք իգրեկների")
        self.play(self.names[1].animate(rate_func=there_and_back).set_color(INK), run_time=0.8)
        self.until_phrase("Իսկ հիմա բացվում")
        self.until_phrase("պառկում և")
        self.until_phrase("շրջվում վար")
        part = p.sector(*FLAT)
        found = [p.dot((v, -v, -1.0), RED, 0.085, 1.0, band=LAST) for v in (1, -1)]      # the point of the last beat and the one opposite
        self.until_phrase("Ձեր գտած կետն")
        self.play(part.show(), *[d.show() for d in found], run_time=0.8)
        self.until_phrase("նորից պառկում է")
        self.until_phrase("Ստացվեց թամբ", lead=0.0)
        p.view.fly(2.5, **VIEWS["M"])
        self.play(p.plane.hide(), *cut.hide(), part.hide(), *[d.hide() for d in found], deg.hide(), front.curve.hide(), *[FadeOut(m) for m in (*front.flat, cap)], run_time=0.8)
        self.until_phrase("կոչվում է թամբի կետ")
        p.flash((0, 0, 0), size=0.8)
        word = put(label(W["saddle_point"], 32), PX, 1.9)
        point = put(tex("(0,0)", 38), PX + word.width + 0.3, 1.9)
        self.play(*self.rows(word, point), run_time=0.7)
        self.finish_beat()
        self.wait(0.5)

    def b_coefficient(self):
        self.beat("coefficient")
        p = self.p
        self.until_phrase("Արժեքը")
        spot = np.array([*ray(32.0, 1.25), 0.0])
        r = p.seg((0, 0, 0), spot, INK, 4.0, glow=0.5)
        arc = p.curve(lambda: np.column_stack([ray(np.linspace(0, 32, 20), 0.55), np.zeros(20)]), INK, 3.0)
        tags = [p.tag(tex("r", 36), spot * 0.62, (0.02, 0.26)), p.tag(tex(r"\varphi", 34), np.array([*ray(15, 0.78), 0]), (0.0, 0.0))]
        end = p.dot(spot, INK, 0.07, 0.6)
        xy = put(tex(r"x=r\cos\varphi,\quad y=r\sin\varphi", 36, MUTED), PX, 2.3)
        self.play(*self.clear(), p.net.to(0.45), run_time=0.35)
        self.play(*self.rows(xy), r.grow(), arc.show(), end.show(), *[t.show() for t in tags], run_time=0.8)
        self.until_phrase("հեռավորության քառակուսին")
        f = put(tex_parts(["f=", "r^2", r"\cdot", r"k(\varphi)"], 44), PX, 1.68)
        self.play(*self.rows(f[:3]), run_time=0.6)
        self.until_phrase("մի գործակցով")
        around_ = framed(f[3], 0.09)
        self.allow_overlap(around_)
        self.play(*self.rows(f[3], around_), run_time=0.6)
        self.until_phrase("մեկ գումարած")
        k1 = put(tex_parts([r"k(\varphi)=\cos^2\varphi+3\cos\varphi\sin\varphi+\sin^2\varphi"], 34), PX, 1.02)
        k2 = put(tex(r"=1+\tfrac32\sin 2\varphi", 38), PX + 0.72, 0.46)
        self.play(*self.rows(k1), run_time=0.5)
        self.play(*self.rows(k2), run_time=0.6)
        self.until_phrase("Որտեղ գործակիցը", lead=0.15)
        angle = Track(self, 0.0)
        p.plane_at = angle
        cut = p.section(angle, k=lambda: coefficient(angle()))
        wave = self.wave = Wave(self, lambda: self.b(), angle)
        spot2 = wave.dot(self, angle)
        self.even(angle, 180.0, self.cue("ահա թե ինչու"), delay=0.3)
        self.play(p.net.show(), p.plane.show(), *cut.show(), *[i.hide() for i in (r, arc, end, *tags)], *[FadeIn(m) for m in wave.flat], wave.curve.show(),
                  spot2.show(), run_time=0.7)
        self.until_phrase("Երկու առանցքի վրա")
        ones = [wave.dot(self, d, 0.085) for d in (0, 90, 180)]
        self.play(ones[0].show(), ones[1].show(), run_time=0.5)
        self.until_phrase("ահա թե ինչու")
        self.play(ones[2].show(), spot2.hide(), *[n.animate(rate_func=there_and_back).set_color(INK) for n in self.names], run_time=0.9)
        self.finish_beat()
        self.leave(*wave.flat)
        self.leave_items(wave.curve, *ones, cut, p.plane)

    # ================================================================ the family: from bowl to saddle

    def b_family_ask(self):
        self.beat("family_ask")
        p = self.p
        self.until_phrase("Ե՞րբ է կորչում")
        self.switch()
        self.b = Track(self, 0.0)
        p.sweep = Track(self, 180.0)
        p.view.jump(**VIEWS["C"], **HOME, zoom=1.0)
        p.net.now(0.0)
        self.back()
        fb = self.function("b")
        slider = self.slider = Slider(self, lambda: self.b())
        self.until_phrase("բե թիվ")
        self.play(FadeOut(self.fn), FadeIn(fb), *[FadeIn(m) for m in slider.flat], slider.knob.show(), slider.number.show(), run_time=0.8)
        self.fn = fb
        self.until_phrase("կլոր թաս")
        self.play(p.net.show(), run_time=0.9)
        self.until_phrase("նույն հեռավորության վրա")
        ring = p.ground_circle(1.0, INK, 2.6)
        self.diag = p.ground_line(135.0, INK, 3.4)
        self.k_row = put(tex(r"k(\varphi)=1+\tfrac b2\sin 2\varphi", 40), PX, 0.85)
        self.play(ring.show(), FadeIn(self.k_row, shift=UP * 0.08), run_time=0.8)
        self.until_phrase("այս ուղղի վրա")
        low = put(line(tex(r"\varphi=135^\circ:\ \ \sin 2\varphi=-1", 34, MUTED), label(W["smallest"], SMALL, MUTED)), PX, 0.25)
        name = p.tag(tex("y=-x", 34), np.array([*ray(-45.0, 1.5), 0.0]), (0.74, 0.12))
        self.play(self.diag.grow(), name.show(), *self.rows(low), run_time=0.9)
        self.until_phrase("Տեղադրեք")
        q1 = put(tex(r"f(x,-x)=\ ?", 42), PX, -0.6)
        q2 = put(line(label(W["until"], 25), tex(r"b=\ ?", 42)), PX, -1.25)
        self.play(*self.rows(q1, q2), run_time=0.7)
        self.until_phrase("Դադար տվեք")
        self.pause(COMPUTE)
        self.leave_items(ring)
        self.diag_name = name

    def b_bend(self):
        self.beat("bend")
        p, s = self.p, self.slider
        self.until_phrase("Երկուսից հետո")
        two = Plot(self, lambda: [circle(s.at(2), 0.22, 4.0, INK, 1.0)], 4)
        self.play(two.show(), *self.clear(), run_time=0.7)
        self.until_phrase("Այս ուղղի վրա")
        v = put(tex_parts(["f(x,-x)=x^2-bx^2+x^2=", "(2-b)", "x^2"], 36), PX, 0.95)
        cut = self.cut = p.section(135.0, k=lambda: coefficient(135.0, self.b()), width=6.4, glow=0.9)
        wave = self.wave = Wave(self, lambda: self.b())
        low = wave.dot(self, 135.0, 0.085)
        self.play(FadeOut(self.k_row), run_time=0.3)
        self.play(*self.rows(v), *cut.show(), run_time=0.6)
        self.play(*[FadeIn(m) for m in wave.flat], wave.curve.show(), low.show(), run_time=0.7)
        kk = put(tex(r"k(135^\circ)=1-\tfrac b2", 36), PX, 0.34)
        self.play(*self.rows(kk), run_time=0.5)
        self.until_phrase("Նայեք՝ բե-ն աճում է", lead=0.1)
        self.b.go(1.0, self.cue("Մեկի դեպքում"))
        self.until_phrase("Մեկի դեպքում")
        fn = self.fn
        self.play(*pulse(fn[1], fn[6], s=1.3), run_time=0.5)
        self.b.go(2.0, max(1.6, self.cue("Երկուսի դեպքում", lead=0.0)), delay=0.1)
        self.play(*pulse(fn[3:5], s=1.3), run_time=0.6)
        self.until_phrase("Երկուսի դեպքում", lead=0.0)
        self.play(*cut.light(2.2, rate_func=there_and_back), run_time=1.0)
        self.until_phrase("ավելի ցածր կետ դեռ չկա")
        sq = put(tex(r"b=2:\quad f=(x+y)^2\ge 0", 36), PX, -2.8)
        self.play(*self.rows(sq), run_time=0.6)
        self.until_phrase("Իսկ հետո", lead=0.0)
        self.b.go(3.0, self.cue("դարձավ թամբ", lead=-0.4))
        self.play(FadeOut(sq), two.hide(), run_time=0.6)
        self.gone.remove(sq)
        self.until_phrase("դարձավ թամբ")
        self.play(*self.rows(put(line(line(tex(r"0\le b\le2:", 34), label(W["min"], 24), buff=0.14), line(tex("b>2:", 34), label(W["saddle_point"], 24), buff=0.14), buff=0.5), PX, -2.8, 5.6)), run_time=0.6)
        self.finish_beat()
        self.wait(1.5)
        self.leave(*wave.flat, *s.flat)
        self.leave_items(wave.curve, low, s.knob, s.number, self.diag, self.diag_name, cut)

    # ================================================================ any function: the second derivatives

    def b_general(self):
        self.beat("general")
        p = self.p
        self.until_phrase("Իսկ ուրիշ ֆունկցիայի")
        setup = VGroup(put(label(W["inner"], SMALL, MUTED), PX - 0.35, 3.3, 5.75), put(label(W["twice"], SMALL, MUTED), PX - 0.35, 2.92, 5.75))
        self.play(*self.clear(self.fn), run_time=0.4)
        self.play(*self.rows(setup), run_time=0.5)
        self.until_phrase("առաջին կարգի մասնակի")
        need = put(line(label(W["min_at"], 24), tex(r"\Rightarrow", 38), tex(r"f'_x(P_0)=f'_y(P_0)=0", 36)), PX - 0.35, 2.15, 5.85)
        self.play(*self.rows(need), run_time=0.7)
        self.until_phrase("Բայց մեր թամբի կետում")
        ours = put(line(label(W["ours"], 24), tex(r"f'_x=2x+3y=0,\ f'_y=3x+2y=0", 34), buff=0.14), PX - 0.35, 1.45, 5.95)
        p.flash((0, 0, 0), size=0.8)
        self.play(*self.rows(ours), run_time=0.7)
        self.until_phrase("բավարար չէ")
        note = put(line(tex(r"f'_x=f'_y=0\ \nRightarrow", 36), label(W["min_at"], 24)), PX - 0.35, 0.85)
        self.play(*self.rows(note), run_time=0.7)
        self.until_phrase("ֆունկցիայի աճը")
        q = np.array([*ray(18.0, 1.2), 0.0])
        top = p.up(q[:2])[0]
        r = p.seg((0, 0, 0), q, INK, 4.4, glow=0.6)
        post = p.seg(q, top, INK, 2.6, alpha=0.75)
        dots = [p.dot(q, INK, 0.06, 0.3), p.dot(top, INK, 0.08, 0.6)]
        tags = [p.tag(tex("r", 36), q * 0.55, (0.05, -0.28)), p.tag(tex("P_0", 34), (0, 0, 0), (-0.32, -0.28)), p.tag(tex("P", 34), top, (0.3, 0.12))]
        inc = put(tex_parts([r"\Delta f=f(P)-f(P_0)=r^2\cdot(", r"k(\varphi)", "+", r"\,\varepsilon\,", ")"], 38), PX - 0.35, -0.02, 5.85)
        self.play(p.net.to(0.6), r.grow(), post.grow(), *[d.show() for d in dots], *[t.show() for t in tags], *self.rows(inc), run_time=0.9)
        dist = put(tex(r"r=\sqrt{(\Delta x)^2+(\Delta y)^2}", 32, MUTED), PX - 0.35, -0.7)
        self.play(*self.rows(dist), run_time=0.5)
        self.until_phrase("շատ փոքր մնացորդ")
        around_ = framed(inc[3], 0.06)
        self.allow_overlap(around_)
        eps = tex(r"r\to 0:\ \varepsilon\to 0", 32, MUTED).next_to(dist, RIGHT, buff=0.55)
        self.play(*self.rows(around_, eps), run_time=0.7)
        self.until_phrase("երկրորդ ածանցյալներից")
        xs = (1.93, 3.87, 5.81)
        slots = [box(1.84, 1.16, MUTED).move_to([x, -1.9, 0]) for x in xs]
        self.allow_overlap(*slots)
        self.play(*pulse(inc[1], s=1.2), *self.rows(*slots), run_time=0.7)
        for x, s, n, phrase in zip(xs, ("a_{11}=f''_{xx}(P_0)", "a_{12}=f''_{xy}(P_0)", "a_{22}=f''_{yy}(P_0)"), ("2", "3", "2"), ("ա մեկ մեկ", "ա մեկ երկու", "ա երկու երկու")):
            if phrase == "ա մեկ մեկ":
                self.until_phrase("ա մեկ մեկ")
            elif phrase == "ա մեկ երկու":
                self.until_phrase("ա մեկ երկու")
            else:
                self.until_phrase("ա երկու երկու")
            self.play(*self.rows(fit(tex(s, 32), 1.68).move_to([x, -1.62, 0]), tex(n, 34, MUTED).move_to([x, -2.18, 0])), run_time=0.5)
        self.finish_beat()
        self.wait(0.5)
        self.leave_items(r, post, *dots, *tags)

    # ================================================================ completing the square

    def b_square_ask(self):
        self.beat("square_ask")
        p = self.p
        self.until_phrase("գործակցի նշանը")
        k = put(tex_parts([r"k(\varphi)", r">0\ \ ?\qquad", r"k(\varphi)", r"<0\ \ ?"], 40), PX, FN_Y)
        self.play(*self.clear(), p.net.show(), run_time=0.4)
        self.play(*self.rows(k), run_time=0.5)
        self.until_phrase("մեր թամբին")
        self.fn = self.function()
        self.play(*self.clear(), run_time=0.3)
        self.play(FadeIn(self.fn), run_time=0.5)
        self.until_phrase("Ֆունկցիան իքսի")
        sq = self.sq = put(tex_parts(["f=", r"\left(x+\tfrac32y\right)^2", "-", r"\tfrac54y^2"], 44), PX, 2.05)
        self.play(FadeIn(sq[:2], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("հանած հինգ քառորդ")
        self.play(FadeIn(sq[2:], shift=UP * 0.08), run_time=0.6)
        self.add(sq)
        self.until_phrase("Ընտրեք սկզբնակետից")
        ask = put(tex(r"x=\ ?\qquad y=\ ?\qquad (x,y)\neq(0,0)", 38), PX, 0.35)
        self.play(*self.rows(ask), run_time=0.7)
        self.until_phrase("առաջին քառակուսին զրո է")
        self.first = framed(sq[1], 0.09)
        self.allow_overlap(self.first)
        self.zero = tex("=0", 40).next_to(self.first, DOWN, buff=0.14)
        self.play(Create(self.first), FadeIn(self.zero), run_time=0.7)
        self.until_phrase("Ի՞նչ նշան")
        self.play(*self.rows(put(line(label(W["sign"], 26), tex(r"f>0\ \ ?\quad f<0\ \ ?", 38)), PX, -0.75)), run_time=0.6)
        self.until_phrase("Դադար տվեք")
        self.pause(COMPUTE)

    def b_square_answer(self):
        self.beat("square_answer")
        p = self.p
        deg = float(np.degrees(np.arctan2(-1.0, 1.5)))
        self.until_phrase("Բացասական")
        p.set_surface(self.fam, 2.0, 0.49 * 2.25 / 4)                    # drawn up to the distance 2 the same surface looks the same
        neg = put(tex("f<0", 46, RED), PX, 0.75)
        cut = p.section(deg, k=lambda: -0.5)
        self.play(*self.clear(), run_time=0.35)
        self.play(*cut.show(), *self.rows(neg), run_time=0.45)
        self.until_phrase("մեկուկես և մինուս մեկ")
        q = np.array([1.5, -1.0, 0.0])
        low = np.array([1.5, -1.0, -1.25])
        dots = [p.dot(q, INK, 0.055, 0.0), p.dot(low, RED, 0.09, 1.1)]
        post = p.seg(q, low, INK, 2.4, alpha=0.7)
        name = p.tag(tex(r"\left(\tfrac32,-1\right)", 32), q, (0.78, 0.2))
        zero = put(tex(r"\tfrac32+\tfrac32\cdot(-1)=0", 36), PX, 0.05)
        self.play(dots[0].show(), post.grow(), dots[1].show(), name.show(), *self.rows(zero), run_time=0.8)
        self.until_phrase("մնում է մինուս հինգ քառորդ")
        val = put(tex_parts([r"f\left(\tfrac32,-1\right)=0-\tfrac54\cdot1=", r"-\tfrac54"], 38), PX, -0.7)
        val[1].set_color(RED)
        self.play(*self.rows(val), run_time=0.6)
        self.until_phrase("նշանը նույնն է")
        every = put(tex(r"x=-\tfrac32y,\ y\neq0:\quad f=-\tfrac54y^2<0", 36), PX, -1.45)
        self.play(*self.rows(every), *cut.light(2.0, rate_func=there_and_back), run_time=0.7)
        self.until_phrase("Ընդհանուր դեպքում")
        k = put(tex(r"2k(\varphi)=a_{11}\cos^2\varphi+2a_{12}\cos\varphi\sin\varphi+a_{22}\sin^2\varphi", 34), PX - 0.4, 2.35, 5.95)
        head = put(label(W["general"], 24, MUTED), PX - 0.4, FN_Y)
        self.play(*self.clear(self.fn, self.sq, self.first, self.zero, keep=()), run_time=0.4)
        self.play(FadeIn(head), FadeIn(k), run_time=0.5)
        self.until_phrase("ստացվում է երկու քառակուսի")
        lead = put(line(tex(r"2a_{11}\,k(\varphi)=", 40), tex(r"(a_{11}\neq0)", 32, MUTED), buff=0.5), PX - 0.4, 1.6)
        two = put(tex_parts([r"\left(a_{11}\cos\varphi+a_{12}\sin\varphi\right)^2", "+", r"\ D\ ", r"\sin^2\varphi"], 40), PX - 0.1, 0.92, 5.6)
        hole = box(0.46, 0.52).move_to(two[2])
        self.allow_overlap(hole)
        self.play(FadeIn(lead), FadeIn(two[:2]), FadeIn(two[3]), FadeIn(hole), run_time=0.7)
        self.until_phrase("երկրորդի նշանը")
        self.play(*pulse(hole, s=1.35), run_time=0.8)
        self.until_phrase("ա մեկ մեկ անգամ")
        d = tex_parts(["D", "=", "a_{11}a_{22}-a_{12}^2"], 46)
        put(d, PX - 0.4, -0.15)
        self.play(FadeIn(d[2], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("կոչվում է որոշիչ")
        name_d = label(W["det"], 28).next_to(d, RIGHT, buff=0.4)
        self.play(FadeIn(d[:2]), FadeIn(two[2]), FadeIn(name_d), run_time=0.7)
        self.add(two, d)
        self.until_phrase("իսկապես որոշում է")
        alone = VGroup(put(label(W["alone"], 25, MUTED), PX - 0.4, -1.15), put(tex(r"k(\varphi)=\frac{D}{2a_{11}}\sin^2\varphi", 42), PX - 0.1, -1.93))
        self.play(FadeIn(alone, shift=UP * 0.08), run_time=0.7)
        self.finish_beat()
        self.leave(head, k, lead, two, hole, d, name_d, alone)
        self.leave_items(cut, *dots, post, name)

    # ================================================================ the rule

    def b_rule(self):
        self.beat("rule")
        p = self.p
        self.until_phrase("Ահա կանոնը")
        self.play(p.net.hide(), *self.clear(), run_time=0.4)
        self.b, flip = Track(self, 1.0), Track(self, 1.0)
        fam = family(lambda: self.b())
        p.set_surface(lambda x, y: flip() * fam(x, y), 1.5, 0.49)
        x0, x1 = 0.72, 6.92
        frame = box(x1 - x0, 6.15).move_to([(x0 + x1) / 2, 0.42, 0])
        self.allow_overlap(frame)
        x, w = x0 + 0.22, x1 - x0 - 0.44
        head = put(label(W["theorem"], 28), x, 3.2)
        cond = VGroup(put(label(W["inner"], SMALL, MUTED), x, 2.76, w), put(label(W["twice"], SMALL, MUTED), x, 2.4, w))
        first = tex(r"f'_x(P_0)=f'_y(P_0)=0", 32).move_to([0, 3.2, 0])
        put(first, x1 - 0.25 - first.width, 3.2)
        self.play(p.net.show(), FadeIn(frame), FadeIn(head), FadeIn(cond), FadeIn(first), run_time=0.6)
        self.leave(frame, head, cond, first)
        self.until_phrase("որոշիչը դրական է")
        r1 = put(tex("D>0", 40), x, 1.75)
        self.play(*self.rows(r1), run_time=0.5)
        self.until_phrase("ոչ մի ուղղությամբ զրո")
        m1 = put(tex(r"m=\min_{\varphi}|k(\varphi)|>0", 36), x + 1.4, 1.69, w - 1.4)
        self.play(*self.rows(m1), run_time=0.7)
        self.until_phrase("կետի մոտ փոքր")
        m2 = put(line(tex(r"0<r<\delta\ \Rightarrow\ |\varepsilon|<m", 36), label(W["near"], SMALL, MUTED), buff=0.25), x + 1.4, 1.08, w - 1.4)
        self.play(*self.rows(m2), run_time=0.7)
        self.until_phrase("Եթե ա մեկ մեկը դրական")
        a1 = put(tex("a_{11}>0", 36), x + 1.4, 0.48)
        self.play(*self.rows(a1), run_time=0.4)
        self.until_phrase("մինիմում է")
        self.play(*self.rows(put(label(W["min"], 26), x + 3.0, 0.48)), run_time=0.5)
        self.until_phrase("եթե բացասական է")
        flip.go(-1.0, 1.5)
        self.play(*self.rows(put(tex("a_{11}<0", 36), x + 1.4, -0.04)), run_time=0.5)
        self.until_phrase("մաքսիմում")
        self.play(*self.rows(put(label(W["max"], 26), x + 3.0, -0.04)), run_time=0.5)
        self.until_phrase("որոշիչը բացասական է")
        flip.go(1.0, 1.0)
        self.b.go(3.0, 1.4)
        self.play(*self.rows(put(tex("D<0", 40), x, -0.72)), run_time=0.5)
        self.until_phrase("մի հատույթը գնում է վեր")
        deg = float(np.degrees(np.arctan2(-1.0, 1.5)))
        up, down = p.section(0.0, k=lambda: 1.0), p.section(deg, k=lambda: -0.5)
        ks = put(tex_parts([r"k(0)=\tfrac{a_{11}}2", r",\quad k=\tfrac{D}{2a_{11}}\sin^2\varphi"], 34), x + 1.4, -1.22, w - 1.4)
        ks[0].set_color(ORANGE)
        ks[1][1:].set_color(RED)
        self.play(*up.show(), FadeIn(ks[0]), run_time=0.6)
        self.until_phrase("մյուսը՝ վար")
        self.play(*down.show(), FadeIn(ks[1]), run_time=0.6)
        self.leave(ks)
        self.add(ks)
        self.until_phrase("էքստրեմում չկա")
        self.play(*self.rows(put(label(W["none_saddle"], 26), x + 1.4, -0.72, w - 1.4)), run_time=0.5)
        zero = put(line(tex(r"a_{11}=0:\ a_{12}\neq0,\ \ (1,\pm t)", 28, MUTED), label(W["small_t"], SMALL, MUTED), buff=0.22), x + 1.4, -1.68, w - 1.4)
        self.play(*self.rows(zero), run_time=0.5)
        self.until_phrase("Մեր օրինակում")
        self.b.go(2.0, 1.4)
        ours = put(line(label(W["our"], 24), tex_parts([r"D=2\cdot2-b^2=4-b^2,\quad b=2:\ D=0"], 36), buff=0.3), -6.6, -2.95, 7.0)
        last = VGroup(put(tex("D=0", 40), x, -2.25), put(tex("?", 44), x + 1.4, -2.25))
        self.play(*self.rows(ours, last), *up.hide(), *down.hide(), run_time=0.7)
        self.finish_beat()
        self.wait(0.5)
        self.last = last

    # ================================================================ determinant 0

    def b_slip_ask(self):
        self.beat("slip_ask")
        p = self.p
        self.until_phrase("երբ որոշիչը զրո է")
        self.play(*pulse(self.last[1], s=1.7), run_time=1.0)
        self.until_phrase("Ընկերս ասում է")
        square = put(tex(r"b=2:\quad f=(x+y)^2\ge0", 40), PX, FN_Y)
        self.diag = p.section(135.0, k=lambda: coefficient(135.0, self.b()) if self.c() == 0 else self.c(), width=6.4, glow=0.9)
        self.play(*self.clear(), run_time=0.4)
        self.play(*self.rows(square), *self.diag.show(), run_time=0.6)
        self.until_phrase("զրո որոշիչի դեպքում")
        claim = self.claim = put(label(W["claim"], 27), PX, 2.25, 4.95)
        self.play(FadeIn(claim, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Այդ քառակուսուն գումարենք")
        g = self.g = put(tex_parts(["g=", "(x+y)^2", "+x^4"], 42), PX, 1.4)
        self.play(FadeIn(g, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("հանենք այն")
        h = self.h = put(tex_parts(["h=", "(x+y)^2", "-x^4"], 42), PX, 0.78)
        self.play(FadeIn(h, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("որոշիչը դարձյալ զրո է")
        self.play(*self.rows(put(tex(r"(0,0):\ a_{11}=a_{12}=a_{22}=2,\ \ D=0", 34, MUTED), PX, 0.12)), run_time=0.6)
        self.until_phrase("Ի՞նչ կմնա")
        self.asked = [put(tex(r"g(x,-x)=\ ?", 40), PX, -0.62), put(tex(r"h(x,-x)=\ ?", 40), PX + 2.85, -0.62)]
        name = p.tag(tex("y=-x", 34), lambda: np.array([*ray(-45.0, p.R), 0.0]), (0.74, 0.12))
        self.play(*[FadeIn(m, shift=UP * 0.08) for m in self.asked], name.show(), run_time=0.6)
        self.until_phrase("ճի՞շտ է ընկերս")
        self.play(*self.rows(put(label(W["right?"], 27), PX, -1.35)), run_time=0.5)
        self.until_phrase("Դադար տվեք")
        self.pause(COMPUTE)
        self.diag_name = name

    def b_slip_answer(self):
        self.beat("slip_answer")
        p, g, h, ask = self.p, self.g, self.h, self.asked
        self.until_phrase("Ճիշտ չէ")
        no = cross_mark(0.15).next_to(self.claim, RIGHT, buff=0.2)
        self.play(FadeIn(no, scale=1.4), *self.clear(), run_time=0.6)
        self.until_phrase("Քառակուսին անհետանում է")
        gone = put(tex(r"y=-x:\quad (x+y)^2=0", 38), PX, 0.12)
        self.play(FadeIn(gone, shift=UP * 0.08), *pulse(g[1], h[1], s=1.12), run_time=0.8)
        # x⁴ needs its own size: the surface up to the distance 1,4; at c = 0 it is the same trough
        self.c = Track(self, 0.0)
        p.set_surface(quartic(lambda: self.c()), 1.4, 0.49 * 2.25 / 1.96)
        self.until_phrase("մնում է իքսի չորրորդ աստիճանը")
        self.c.go(1.0, 2.6)
        v1 = put(tex_parts(["g(x,-x)=", "x^4"], 40), PX, -0.62)
        v1[1].set_color(ORANGE)
        self.play(FadeOut(ask[0]), FadeOut(ask[1]), FadeIn(v1), run_time=0.6)
        self.until_phrase("ոչ մի տեղ բացասական չէ")
        w1 = VGroup(put(tex(r"g\ge0=g(0,0)", 36), PX + 2.95, -0.62), put(label(W["yes_min"], 25), PX, -1.16))
        self.play(FadeIn(w1, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Երկրորդ դեպքում", lead=0.1)
        self.play(p.net.hide(), *self.diag.hide(), run_time=0.3)
        self.c = Track(self, -1.0)
        self.play(p.net.show(), *self.diag.show(), *pulse(h[2], s=1.3), run_time=0.5)
        self.until_phrase("մինուս իքսի չորրորդ աստիճանը")
        v2 = put(tex_parts(["h(x,-x)=", "-x^4<0"], 40), PX, -1.88)
        v2[1].set_color(RED)
        nz = tex(r"x\neq0", 30, MUTED).next_to(v2, RIGHT, buff=0.35)
        self.play(FadeIn(v2), FadeIn(nz), *self.diag.light(2.0, rate_func=there_and_back), run_time=0.7)
        self.until_phrase("մինիմում չկա")
        w2 = put(label(W["no_min"], 25), PX, -2.42)
        self.play(FadeIn(w2, shift=UP * 0.08), run_time=0.5)
        self.until_phrase("առնվազն մի ուղղությամբ")
        wave = Wave(self, lambda: 2.0, y=-0.35)
        spot = wave.dot(self, 135.0, 0.09)
        flat = [self.claim, no, g, h, gone, w1, v1, v2, nz, w2]
        self.play(*[FadeOut(m) for m in flat], run_time=0.4)
        k0 = put(tex(r"D=0:\quad k(135^\circ)=0", 40), PX, FN_Y - 0.1)
        self.play(*[FadeIn(m) for m in wave.flat], wave.curve.show(), spot.show(), *self.rows(k0), run_time=0.7)
        self.until_phrase("նշանը տալիս է")
        rest = put(tex(r"\Delta f=r^2\cdot(0+\varepsilon)", 40), PX, -1.75)
        self.play(*self.rows(rest), run_time=0.6)
        verdict = put(label(W["silent"], 27), PX, -2.45)
        self.play(*self.rows(verdict), run_time=0.6)
        self.finish_beat()
        self.leave(*wave.flat)
        self.leave_items(wave.curve, spot, self.diag, self.diag_name)

    # ================================================================ the last function: one point together, one for the student

    def b_task_example(self):
        self.beat("task_example")
        p = self.p
        self.until_phrase("վերցնենք իքս խորանարդ")
        u = self.u = put(tex_parts(["u(x,y)=", "x^3-3x", "+y^2"], 44), PX, FN_Y)
        self.play(p.net.hide(), self.me.hide(), *self.clear(), run_time=0.4)
        self.play(FadeIn(u), run_time=0.5)
        p.set_surface(around(1), 2.0, 0.2)                               # first only the plane with the two points, up to the distance 2
        self.until_phrase("Առաջին ածանցյալները")
        d1 = put(tex(r"u'_x=3x^2-3=0,\qquad u'_y=2y=0", 36), PX, 2.2)
        self.play(FadeIn(d1, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("երկու կետում")
        pts = self.pts = put(tex_parts(["(1,0)", r"\qquad", "(-1,0)"], 42), PX, 1.5)
        two = [p.dot((v, 0, 0), INK, 0.085, 0.6) for v in (1, -1)]
        near = [p.tag(tex(s, 32), (v, 0, 0), (0.0, -0.38)) for v, s in ((1, "(1,0)"), (-1, "(-1,0)"))]
        self.play(FadeIn(pts), *[d.show() for d in two], *[t.show() for t in near], run_time=0.7)
        self.until_phrase("Երբ իքսը մեկ է")
        ring = framed(pts[0], 0.1)
        self.allow_overlap(ring)
        self.play(*[i.hide() for i in (*two, *near, *self.names)], Create(ring), run_time=0.4)
        p.set_surface(around(1), 0.8, 0.9375)                            # now the plane around this point, up to the distance 0,8
        self.steps = p.names("s", "y")
        here = self.here = p.tag(tex("(1,0)", 34), (0, 0, 0), (-0.42, -0.36))
        second = put(tex("a_{11}=6x,\\quad a_{12}=0,\\quad a_{22}=2", 36), PX, 0.7)
        self.play(self.me.show(), here.show(), *[n.show() for n in self.steps], *self.rows(second), run_time=0.5)
        self.until_phrase("որոշիչը տասներկու է")
        self.play(*self.rows(put(tex(r"D=6\cdot2-0^2=12>0", 38), PX, 0.02)), run_time=0.6)
        self.until_phrase("ա մեկ մեկը՝ վեց")
        self.play(*self.rows(put(tex("a_{11}=6>0", 38), PX, -0.58)), run_time=0.5)
        self.until_phrase("Սա լոկալ մինիմում է")
        self.play(p.net.show(), *self.rows(put(line(label(W["local"], 27), tex("u(1,0)=-2", 36), buff=0.35), PX, -1.3)), run_time=0.7)
        self.until_phrase("միայն մոտ կետերի մեջ")
        far = put(line(label(W["far"], 24, MUTED), tex("u(-3,0)=-18<-2", 36, MUTED), buff=0.3), PX, -1.95)
        self.play(*self.rows(far), run_time=0.6)
        self.finish_beat()
        self.leave(ring, d1, pts)

    def b_task_ask(self):
        self.beat("task_ask")
        p = self.p
        self.until_phrase("Մյուս կետը ձերն է")
        head = put(label(W["your_turn"], 30), PX, 2.2)
        self.play(p.net.hide(), self.here.hide(), *self.clear(), run_time=0.45)
        p.set_surface(around(-1), 0.8, 0.9375)
        p.view.fly(0.7, y=0.4)                                           # this surface goes further down
        self.remove(self.here)
        here = self.here = p.tag(tex("(-1,0)", 34), (0, 0, 0), (0.66, 0.36))
        self.play(here.show(), FadeIn(head), run_time=0.7)
        self.until_phrase("Էկրանին ֆունկցիայի")
        inc = put(tex(r"\Delta u=u(-1+s,\,y)-u(-1,0)", 36, MUTED), PX, 1.52)
        i1 = put(line(label(W["along_x"], 25), tex(r"s^2(s-3)", 40), buff=0.3), PX, 0.93)
        i2 = put(line(label(W["along_y"], 25), tex(r"y^2", 40), buff=0.3), PX, 0.38)
        self.play(FadeIn(inc), run_time=0.4)
        self.until_phrase("իքսերի և իգրեկների")
        self.play(FadeIn(i1, shift=UP * 0.08), run_time=0.5)
        self.until_phrase("իգրեկների ուղղությամբ")
        self.play(FadeIn(i2, shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Որոշեք դրանց նշանը")
        marks = [tex(r"\square\ 0", 38, MUTED).next_to(m, RIGHT, buff=0.18) for m in (i1, i2)]
        note = put(label(W["step"], SMALL, MUTED), PX, -0.1)
        self.play(*[FadeIn(m) for m in marks], FadeIn(note), run_time=0.6)
        self.until_phrase("Ի՞նչ կա այնտեղ")
        opts = self.opts = [put(label(f"{a}  {o}", 26), PX + 0.1, y) for a, o, y in zip(LETTERS, TASK, (-0.62, -1.09, -1.56))]
        self.play(FadeIn(opts[0]), run_time=0.4)
        self.until_phrase("մաքսիմո՞ւմ")
        self.play(FadeIn(opts[1]), run_time=0.4)
        self.until_phrase("թե՞ էքստրեմում չկա")
        self.play(FadeIn(opts[2]), run_time=0.4)
        self.until_phrase("Դադար տվեք")
        self.pause(SOLVE)
        self.inc, self.signs, self.task_words = (i1, i2), marks, (head, inc, note)

    def b_task_answer(self):
        self.beat("task_answer")
        p, o, (i1, i2), marks = self.p, self.opts, self.inc, self.signs
        self.until_phrase("Էքստրեմում չկա")
        ok = check_mark().next_to(o[2], RIGHT, buff=0.25)
        around_ = framed(o[2], 0.06)
        self.allow_overlap(around_)
        self.play(FadeIn(ok, scale=1.4), Create(around_), run_time=0.6)
        self.until_phrase("Իքսերի ուղղությամբ աճը")
        down, up = p.section(0.0, k=lambda: -1.0), p.section(90.0, k=lambda: 1.0)
        self.play(*down.show(), run_time=0.6)
        self.until_phrase("աճը բացասական է")
        s1 = tex("<0", 38, RED).next_to(i1, RIGHT, buff=0.18)
        self.play(FadeOut(marks[0]), FadeIn(s1), run_time=0.5)
        self.until_phrase("իգրեկների ուղղությամբ՝ դրական")
        s2 = tex(">0", 38, ORANGE).next_to(i2, RIGHT, buff=0.18)
        self.play(FadeOut(marks[1]), FadeIn(s2), *up.show(), run_time=0.6)
        self.until_phrase("սա թամբի կետ է")
        self.play(p.net.show(), run_time=0.8)
        self.until_phrase("Որոշիչը հաստատում")
        d = put(tex(r"a_{11}=-6:\quad D=-6\cdot2-0^2=-12<0", 37), PX, -2.3)
        self.play(*self.rows(d), run_time=0.7)
        self.until_phrase("Ով ասաց մաքսիմում")
        no = cross_mark().next_to(o[1], RIGHT, buff=0.25)
        self.play(FadeIn(no, scale=1.4), *down.light(2.4, rate_func=there_and_back), run_time=1.1)
        self.finish_beat()
        self.wait(0.5)
        self.leave(self.u, *self.task_words, i1, i2, s1, s2, *o, ok, around_, no)

    # ================================================================ takeaway, the open question

    def b_takeaway(self):
        self.beat("takeaway")
        p = self.p
        frame = box(13.0, 6.7, MUTED).move_to([0, 0.1, 0])
        self.allow_overlap(frame)
        top = put(label(W["inner"] + " " + W["twice"], 24, MUTED), -6.2, 3.05, 12.4)
        first = put(tex(r"f'_x(P_0)=f'_y(P_0)=0", 38), -6.2, 2.45)
        det = tex(r"D=a_{11}a_{22}-a_{12}^2", 38)
        det.move_to([6.2 - det.width / 2, 2.45, 0])
        ys, x, k = (1.35, 0.05, -1.2, -2.45), -3.35, 42
        both = VGroup(line(tex("a_{11}>0:", k), label(W["min"], 28)), line(tex("a_{11}<0:", k), label(W["max"], 28))).arrange(RIGHT, buff=0.7)
        rows = [put(label(W["axes_no"], 28), x, ys[0] + 0.22, 9.2), VGroup(put(tex("D>0", k), x, ys[1]), put(both, x + 1.65, ys[1], 8.0)),
                VGroup(put(tex("D<0", k), x, ys[2]), put(label(W["none_saddle"], 28), x + 1.65, ys[2], 8.0)),
                VGroup(put(tex("D=0", k), x, ys[3]), put(label(W["no_verdict"], 28), x + 1.65, ys[3]))]
        bowl = family(0.6)
        pics = [still(self, family(3), (-4.95, ys[0] - 0.25), 0.68, sections=(0, 90)), still(self, bowl, (-5.55, ys[1] - 0.12), 0.56),
                still(self, lambda a, c: -bowl(a, c), (-4.25, ys[1] + 0.16), 0.56), still(self, family(3), (-4.95, ys[2] - 0.25), 0.68, sections=(0, 135)),
                still(self, family(2), (-4.95, ys[3] - 0.2), 0.68, sections=(135,))]
        self.play(*self.clear(), p.master.animate.set_value(0.0), run_time=0.3)
        self.play(FadeIn(frame), FadeIn(top), FadeIn(first), run_time=0.4)
        self.until_phrase("Երկու առանցքով վերելքը")
        self.play(FadeIn(pics[0]), FadeIn(rows[0], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("պետք է նայել բոլոր")
        all_ways = put(label(W["all_dirs"], 26), x, ys[0] - 0.26, 9.2)
        down = still(self, family(3), (-4.95, ys[0] - 0.25), 0.68, sections=(0, 90, 135))      # the third section is the one that goes down
        self.play(FadeOut(pics[0]), FadeIn(down), FadeIn(all_ways, shift=UP * 0.08), run_time=0.7)
        pics[0] = down
        rows.append(all_ways)
        self.until_phrase("դա մեր փոխարեն")
        self.play(FadeIn(det, shift=UP * 0.08), run_time=0.5)
        self.play(FadeIn(pics[1]), FadeIn(pics[2]), FadeIn(rows[1], shift=UP * 0.08), run_time=0.6)
        self.play(FadeIn(pics[3]), FadeIn(rows[2], shift=UP * 0.08), run_time=0.6)
        self.until_phrase("եթե որոշիչը զրո է")
        self.play(FadeIn(pics[4]), FadeIn(rows[3], shift=UP * 0.08), run_time=0.7)
        self.finish_beat()
        self.wait(1.0)
        self.big = [frame, top, first, det, *rows, *pics]

    def b_closing(self):
        self.beat("closing")
        self.until_phrase("Մի հարց տանը")
        # the takeaway stays, small, at the left: words of size 22
        x0, x1 = -6.85, -0.3
        frame = box(x1 - x0, 6.3, MUTED).move_to([(x0 + x1) / 2, 0.2, 0])
        self.allow_overlap(frame)
        x, w, k = x0 + 0.2, x1 - x0 - 0.4, 33
        cond = [put(label(W["inner"], SMALL, MUTED), x, 3.05, w), put(label(W["twice"], SMALL, MUTED), x, 2.68, w), put(tex(r"f'_x(P_0)=f'_y(P_0)=0", k), x, 2.18)]
        det = tex(r"D=a_{11}a_{22}-a_{12}^2", k)
        det.move_to([x1 - 0.2 - det.width / 2, 2.18, 0])
        ys, xt = (1.5, 0.45, -0.85, -2.1), x + 1.42
        rows = [put(label(W["axes_no"], SMALL + 1), x, ys[0], w),
                VGroup(put(tex("D>0", k), xt, ys[1]), put(line(tex("a_{11}>0:", k), label(W["min"], SMALL)), xt + 1.15, ys[1] + 0.24),
                       put(line(tex("a_{11}<0:", k), label(W["max"], SMALL)), xt + 1.15, ys[1] - 0.24)),
                VGroup(put(tex("D<0", k), xt, ys[2]), put(label(W["none"], SMALL), xt + 1.15, ys[2] + 0.2), put(label(W["saddle_point"], SMALL), xt + 1.15, ys[2] - 0.2)),
                VGroup(put(tex("D=0", k), xt, ys[3]), put(label(W["no_verdict"], SMALL), xt + 1.15, ys[3]))]
        pics = [still(self, family(0.6), (x + 0.68, ys[1] - 0.15), 0.52, weight=0.5), still(self, family(3), (x + 0.68, ys[2] - 0.22), 0.6, sections=(0, 135), weight=0.5),
                still(self, family(2), (x + 0.68, ys[3] - 0.2), 0.6, sections=(135,), weight=0.5)]
        small = [frame, *cond, det, *rows, *pics]
        x = 0.1
        home = put(label(W["home"], 29), x, 2.9, 6.8)
        self.play(*[FadeOut(m) for m in self.big], run_time=0.5)
        self.play(*[FadeIn(m) for m in small], FadeIn(home), run_time=0.7)
        self.until_phrase("Իգրեկ հանած իքս քառակուսին")
        fn = put(tex_parts(["w(x,y)=", "(y-x^2)", "(y-2x^2)"], 46), x, 1.75, 6.8)
        self.play(FadeIn(fn[:2]), run_time=0.6)
        self.until_phrase("իգրեկ հանած երկու իքս")
        self.play(FadeIn(fn[2]), run_time=0.6)
        self.add(fn)
        self.until_phrase("ցանկացած ուղղի վրա")
        every = put(words(W["every_line"], 26), x, 0.55, 6.8)
        self.play(FadeIn(every, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Ուրեմն այն ամբողջ")
        ask = put(label(W["ask"], 28), x + 0.2, -0.75, 6.4)
        around_ = framed(ask, 0.2)
        self.allow_overlap(around_)
        why = put(label(W["justify"], 26), x, -1.7, 6.8)
        say = put(label(W["comments"], SMALL, MUTED), x, -2.3, 6.8)
        self.play(FadeIn(ask), Create(around_), run_time=0.7)
        self.play(FadeIn(why), FadeIn(say), run_time=0.6)
        self.finish_beat()
        self.wait(2.0)
