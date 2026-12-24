"""In which direction is the climb steepest? Directional derivative and gradient (script:
math_analysis/active_videos/gradient/PLAN.md, version 2). Narration: narration/ma_gradient.hy.json (20 beats, six stops); map, ground, arrows,
level lines, graph of the slope: ma_gradient_stage.py.

A walker in the fog at (-1, -1) on the hill 10 - x² - 2y²: two known slopes (stop 1), the ground under a microscope, the slope in a
direction (stop 2), the scalar product (stop 3), the gradient, the direction of slope 0 (stop 4), one full turn; the hill from above with its level
lines; a claim about xy/(x² + y²) (stop 5) and the theorem; another point (stop 6); takeaway and an open question.

Steps (from animations/, Python of the main checkout; everything heavy on the render bench, not on the laptop):
    tools/non_essential/check_anchors.py scenes/ma_gradient_narrated.py narration/ma_gradient.hy.json
    tools/non_essential/draft_narration.py narration/ma_gradient.hy.json
    NARRATION_DRAFT=1 tools/non_essential/layout_check.py scenes/ma_gradient_narrated.py MaGradientNarrated
    NARRATION_DRAFT=1 MA_FROM=turn MA_TO=turn tools/render_check.py scenes/ma_gradient_narrated.py MaGradientNarrated
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DEGREES, DOWN, LEFT, RIGHT, UP, Create, FadeIn, FadeOut, Line, Rectangle, Restore, Rotate, RoundedRectangle, VGroup, rgb_to_color, there_and_back,
)

from _discrete import pause_icon, tex_parts  # noqa: E402
from ma_gradient_stage import (  # noqa: E402
    AT_CLAIM, AT_HILL, AT_PIECE, BEST, BG, CLAIM, HILL, HILL_M, INK, LAST, LOW, MUTED, ORANGE, PIECE, RED, SPLIT, TOP_SLOPE, VIEWS, Arc_, Cosine, Film, Fog,
    LiveNumber, Picture, Track, claim, fit, flat_arrow, hill, label, mix, piece, ray, slope, small_map, tex, tone,
)

# ---------------------------------------------------------------- the words on the screen
TITLE = "Ո՞ր ուղղությամբ է վերելքն ամենակտրուկը"
TITLE_2 = "Ուղղությամբ ածանցյալ և գրադիենտ"
W = {
    "east": "արևելք", "north": "հյուսիս", "top": "գագաթ",
    "slope_is": ("թեքությունը՝ բարձրության փոփոխության և քայլի", "հարաբերության սահմանը, երբ քայլը ձգտում է 0-ի"),
    "to_east": "դեպի արևելք", "to_north": "դեպի հյուսիս",
    "steepest?": "Ո՞ր կողմում է վերելքն ամենակտրուկը",
    "zoom": "խոշորացում", "ratio": "շեղում / քայլ", "plane": "հարթություն", "rest": "շեղում", "signed": "a-ն և b-ն կարող են լինել նաև բացասական",
    "unit": "միավոր վեկտոր", "derivative": "ածանցյալ v վեկտորի ուղղությամբ",
    "slope": "թեքությունը", "largest": "ամենամեծ թեքությունը", "exact": "առանց կլորացնելու",
    "gradient": "գրադիենտ", "along_w": "w վեկտորի ուղղությամբ թեքությունը 0 է",
    "theta": "θ՝ սլաքի պտույտը գրադիենտից",
    "line": "մակարդակի գիծ՝", "own": "ճանապարհորդի մակարդակի գիծը", "round": "կլոր բլուր", "but_top": "գագաթից բացի",
    "claim_head": "Ընկերոջս պնդումը",
    "claim": ("«Երկու մասնակի ածանցյալն էլ 0 են,", "ուրեմն բոլոր թեքությունները 0 են»"), "right?": "Ճի՞շտ է ընկերս",
    "already": "արդեն երբ t > 0",
    "theorem": "Թեորեմ 1.6", "if": "Եթե f-ը դիֆերենցելի է P₀ կետում, ապա", "every": "ցանկացած v միավոր վեկտորի համար",
    "all_zero": "բոլոր ուղղություններով", "saddle": ("Մինիմո՞ւմ է, մաքսիմո՞ւմ, թե՞ թամբ՝", "էքստրեմումների մասին տեսանյութում"),
    "your_turn": "Ձեր հերթն է", "to_top?": ("Այս ուղղությունը տանո՞ւմ է", "ուղիղ դեպի գագաթ"),
    "scale": "սլաքները՝ 1 : 5", "north_east": "Հյուսիս-արևելքը՝", "leads": "դեպի գագաթ", "steepest": "ամենակտրուկը",
    "if_card": "f-ը դիֆերենցելի է P₀ կետում,",
    "row2": ("գրադիենտի ուղղությամբ՝ ամենակտրուկ վերելքը,", "թեքությունը՝"),
    "row3": ("գրադիենտին ուղղահայաց՝ թեքությունը 0 է,", "մակարդակի ողորկ գծի շոշափողն է"),
    "row4": ("խոսում է միայն մեկ կետի մասին,", "կարող է գագաթին չնայել"),
    "small2": ("գրադիենտի ուղղությամբ՝", "ամենակտրուկ վերելքը,"),
    "small3": ("գրադիենտին ուղղահայաց՝", "թեքությունը 0 է,", "մակարդակի ողորկ գծի շոշափողն է"),
    "home": "Մի հարց տանը մտածելու համար", "start": "սկիզբը՝",
    "rule": ("Յուրաքանչյուր կետից ճանապարհորդը գնում է", "այդ կետի գրադիենտի ուղղությամբ"),
    "ask": ("Քարտեզի վրա ի՞նչ կորով է", "նա հասնում գագաթին"), "justify": "Հիմնավորեք պատասխանը",
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
}
CHOOSE, COMPUTE, SOLVE = "Դադար տվեք և ընտրեք", "Դադար տվեք և հաշվեք", "Դադար տվեք և լուծեք"
PREDICT = ("դեպի հյուսիս", "ուղիղ դեպի գագաթ (հյուսիս-արևելք)", "այդ երկուսի միջև")
SHORT = ("դեպի հյուսիս", "ուղիղ դեպի գագաթ", "այդ երկուսի միջև")                # the three options as small lines
LETTERS = ("ա)", "բ)", "գ)")
PAUSES = dict(predict_ask=6, compute_ask=8, largest_ask=7, zero_ask=7, slip_ask=7, task_ask=8)      # seconds of the ring

# ---------------------------------------------------------------- places
PX, PW = 0.95, 5.9                                                       # the right column: its left edge, its width
FN_Y = 2.95                                                              # the function
SMALL = 22
MAP_COLOR = rgb_to_color(mix(BG, MUTED, 0.085))
BIG = dict(x=0.0, y=0.95, zoom=1.35)                                     # the walker alone in the fog
STEP = 30.0                                                              # the direction of the example step (no numbers on the screen)
START = float(np.degrees(np.arctan2(-1 / np.sqrt(1.5), -1 / np.sqrt(3))))      # P₀ on its level line, as an angle of the oval


# ---------------------------------------------------------------- small flat things (as in ma_saddle_narrated.py)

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


def plate(mob, pad=0.05):
    """Words on the map with the colour of the map behind them, so that no line runs through them."""
    back = Rectangle(width=mob.width + 2 * pad, height=mob.height + 2 * pad, stroke_width=0).set_fill(MAP_COLOR, opacity=1).move_to(mob)
    return VGroup(back, mob)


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
        x0, x1 = PX - 0.22, PX + PW + 0.15                               # the ring of the pause stays inside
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

    def mobs(self):
        return [self.frame, self.question, self.rows]


class MaGradientNarrated(Film):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_gradient"
    BEATS = ("hook", "slopes", "predict_ask", "plane", "formula", "compute_ask", "compute_answer", "largest_ask", "gradient", "zero_ask", "turn",
             "level", "map", "slip_ask", "slip_answer", "theorem", "task_ask", "task_answer", "takeaway", "closing")

    def construct(self):
        self.c = Track(self, 0.8)                                        # how much of the real map one unit of the picture shows
        self.ang = Track(self, STEP)                                     # the direction of the arrow v, from the x axis
        self.p = Picture(self, piece(lambda: self.c()), **PIECE, **VIEWS["M"], **BIG)
        self.gone, self.items = [], []                                   # flat things and parts of the picture to clear later
        self.run_beats()

    # ---------- helpers

    def swell(self, track, seconds, peak=1.0, delay=0.0):
        """A light of the picture goes up and down again under everything else."""
        track.go(peak, 0.45 * seconds, delay)
        track.go(0.0, 0.55 * seconds, delay + 0.45 * seconds)

    def lane(self, a, b, width=5.0, glow=0.8):
        """A bright line on the map between two points of the plane."""
        return self.p.seg(self.foot(a), self.foot(b), INK, width, glow, band=LOW)

    def leave(self, *mobs):
        self.gone += mobs

    def leave_items(self, *items):
        self.items += items

    def clear(self, *more, keep=()):
        """Animations that take away what the last beats left."""
        out = [FadeOut(m) for m in (*self.gone, *more) if m not in keep]
        for i in self.items:
            h = i.hide()                                                 # a Pair gives several animations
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
        stops = [(t0, v0)] + [(self.cue(s, lead=0.15), v) for v, s in places]
        speeds = [(b - a) / (t - s) for (s, a), (t, b) in zip(stops, stops[1:])]
        for i, ((s, _), (t, v)) in enumerate(zip(stops, stops[1:])):
            end = 0.0 if i == len(speeds) - 1 else (speeds[i] + speeds[i + 1]) / 2
            track.go(v, t - s, delay=s, speed=end)

    def swap(self, out, into, first=0.3, then=0.5):
        """What stood here goes first, the new comes after it: two texts never lie on top of each other."""
        self.play(*out, run_time=first)
        self.play(*into, run_time=then)

    def dark(self, *more, seconds=0.4):
        """Take the picture away for a moment to change what it shows."""
        self.play(self.p.master.animate.set_value(0.0), *self.clear(), *more, run_time=seconds)

    def back(self, *more, seconds=0.5):
        self.play(self.p.master.animate.set_value(1.0), *more, run_time=seconds)

    def function(self):
        return put(tex_parts(["f(x,y)=", "10", "-\\,x^2", "-\\,2y^2"], 44), PX, FN_Y)

    # ---------- the arrow v, what lies above it, the marks of the options on the map

    def foot(self, q=(0, 0)):
        return self.p.low(q)[0]

    def direction(self, deg, r=1.0, color=INK, width=4.0, **kw):
        """An arrow on the map from the walker's place."""
        p = self.p
        return p.arrow(self.foot(), (lambda: p.low(ray(deg(), r))[0]) if callable(deg) else p.low(ray(deg, r))[0], color, width, 0.2, band=LOW, **kw)

    def climb(self, deg, width=6.0, glow=0.8, alpha=1.0):
        """The slope arrow over the direction arrow, on the tangent plane, with its post."""
        p, get = self.p, deg if callable(deg) else (lambda: deg)
        tip = lambda: np.array([*ray(get()), slope(get())])
        return (p.arrow((0, 0, 0), tip, lambda: tone(slope(get())), width, 0.25, glow=lambda: glow + 2.2 * p.flare(), alpha=alpha),
                p.seg(lambda: p.low(ray(get()))[0], tip, MUTED, 2.0, alpha=0.75 * alpha))

    # ================================================================ in the fog

    def b_hook(self):
        self.beat("hook")
        p = self.p
        self.names = [p.tag(tex("x", 34, MUTED), self.foot((1.86, 0)), (0, 0.02)), p.tag(tex("y", 34, MUTED), self.foot((0, 1.74)), (-0.2, 0.12))]
        self.winds = [p.tag(label(W["east"], 24, MUTED), self.foot((1.6, 0)), (0.5, -0.38)), p.tag(label(W["north"], 24, MUTED), self.foot((0, 1.6)), (1.08, 0.12))]
        self.lamp = Track(self, 1.2)
        self.me = p.dot((0, 0, 0), INK, 0.1, self.lamp, band=LAST)
        self.post = p.seg(self.foot(), (0, 0, 0), MUTED, 2.6, alpha=0.8)
        self.place = p.dot(self.foot(), INK, 0.055, 0.0, band=LOW)
        self.head = VGroup(label(TITLE, 34).move_to([0, 3.5, 0]), label(TITLE_2, 24, MUTED).move_to([0, 3.0, 0]))
        self.until_phrase("Մառախուղ է")
        fog = Fog(self, clear=(0.0, -0.4), size=2.7, strength=0.55, title=True)
        self.moving(self.renderer.time, self._t0 + self._dur + 1.6)
        self.play(p.map.to(0.8), fog.show(), *[m.show() for m in self.winds], FadeIn(self.head), run_time=0.9)
        self.until_phrase("Ճանապարհորդը կանգնած է")
        self.play(self.me.show(), self.post.show(), self.place.show(), run_time=0.8)
        self.until_phrase("միայն մի քանի քայլ")
        self.circle = p.arc(0, 360, 1.0, MUTED, 3.0)
        self.circle.op.set_value(1.0)
        self.play(self.circle.grow(), fog.to(0.8), run_time=1.0)
        self.until_phrase("գագաթը ճիշտ հյուսիս-արևելքում է")
        self.top = p.dot(lambda: p.low((1 / self.c(), 1 / self.c()))[0], INK, 0.075, 0.5, band=LOW)
        self.top_name = p.tag(label(W["top"], 25), lambda: p.low((1 / self.c(), 1 / self.c()))[0], (0.52, 0.26))
        self.ne = p.seg(self.foot(), lambda: p.low(ray(45, min(np.sqrt(2) / self.c(), 2.2)))[0], MUTED, 3.0, dashes=9, band=LOW)
        self.play(self.ne.grow(), run_time=0.8)
        self.play(self.top.show(), self.top_name.show(), run_time=0.5)
        self.until_phrase("հենց այս կետում")
        p.flash((0, 0, 0))
        self.until_phrase("Ո՞ր կողմ")
        ask = p.tag(tex("?", 60), (0, 0, 0), (0.0, 0.62))
        self.play(ask.show(), run_time=0.6)
        self.finish_beat()
        self.leave_items(ask, fog)

    def b_slopes(self):
        self.beat("slopes")
        p = self.p
        self.until_phrase("Բարձրությունը գրենք")
        self.lamp.go(0.6, 1.2)
        p.view.fly(1.6, **AT_PIECE)
        self.play(*self.clear(self.head), p.map.show(), *[n.show() for n in self.names], run_time=0.8)
        fn = self.fn = self.function()
        self.until_phrase("տասը հանած")
        self.play(FadeIn(fn[:2]), run_time=0.5)
        self.until_phrase("իքս քառակուսի, հանած")
        self.play(FadeIn(fn[2]), run_time=0.5)
        self.until_phrase("երկու իգրեկ քառակուսի")
        self.play(FadeIn(fn[3]), run_time=0.5)
        self.add(fn)
        self.until_phrase("երկու կոորդինատն էլ")
        self.p0 = p.tag(tex("P_0", 34), self.foot(), (-0.38, -0.2))
        at = put(tex_parts(["P_0=(-1,-1)", r",\qquad f(P_0)=10-1-2=7"], 38), PX, 2.25)
        way = [self.lane((1.25, 1.25), (0, 1.25)), self.lane((0, 1.25), (0, 0))]
        self.play(way[0].grow(), run_time=0.8)
        self.play(way[1].grow(), self.p0.show(), FadeIn(at[0]), run_time=0.8)
        self.until_phrase("բարձրությունը՝ յոթ")
        lift = p.seg(self.foot(), (0, 0, 0), INK, 6.0, 1.0)
        self.play(FadeIn(at[1]), lift.grow(), *[i.hide() for i in way], run_time=0.8)
        self.add(at)
        self.play(*pulse(at[1][-1], s=1.6), run_time=0.7)
        self.leave(at)
        self.until_phrase("Այս կետում")
        self.lamp.go(1.7, 0.7)
        self.lamp.go(0.6, 1.0, delay=0.7)
        p.flash((0, 0, 0), size=1.1)
        self.play(lift.hide(), run_time=0.9)
        self.until_phrase("մասնակի ածանցյալներն են")
        der = put(tex(r"f'_x=-2x,\qquad f'_y=-4y", 38, MUTED), PX, 1.6)
        self.play(*self.rows(der), *self.rows(put(words(W["slope_is"], 24, MUTED), PX, -0.75)), run_time=0.8)
        self.until_phrase("Դեպի արևելք")
        self.east, self.north = self.direction(0), self.direction(90)
        up1, post1 = self.climb(0)
        tri1 = [p.seg((0, 0, 0), (1, 0, 0), MUTED, 2.2, dashes=6), p.seg((1, 0, 0), (1, 0, 2), ORANGE, 2.6)]
        n1 = p.tag(tex("2", 40, ORANGE), (1, 0, 1), (0.24, 0.0))
        row1 = put(line(label(W["to_east"], 26), tex("f'_x(P_0)=2", 38), buff=0.35), PX, 0.9)
        self.play(self.east.grow(), run_time=0.6)
        self.play(up1.grow(), post1.show(), *[t.show() for t in tri1], n1.show(), *self.rows(row1), run_time=0.9)
        self.until_phrase("դեպի հյուսիս՝")
        up2, post2 = self.climb(90)
        tri2 = [p.seg((0, 0, 0), (0, 1, 0), MUTED, 2.2, dashes=6), p.seg((0, 1, 0), (0, 1, 4), ORANGE, 2.6)]
        n2 = p.tag(tex("4", 40, ORANGE), (0, 1, 2), (0.26, 0.0))
        row2 = put(line(label(W["to_north"], 26), tex("f'_y(P_0)=4", 38), buff=0.35), PX, 0.32)
        self.play(self.north.grow(), run_time=0.4)
        self.play(up2.grow(), post2.show(), *[t.show() for t in tri2], n2.show(), *self.rows(row2), run_time=0.8)
        self.finish_beat()
        self.known = [up1, post1, *tri1, n1, up2, post2, *tri2, n2]
        self.table = (at, der, row1, row2, self.gone[-3])

    def b_predict_ask(self):
        self.beat("predict_ask")
        p, (at, der, row1, row2, what) = self.p, self.table
        self.until_phrase("Ո՞ր ուղղությամբ")
        c = self.card = Card(label(W["steepest?"], 27), PREDICT, 0.62)
        self.allow_overlap(c.frame)
        self.gone.remove(der), self.gone.remove(what)
        self.play(FadeOut(der), FadeOut(what), row1.animate.shift(UP * 0.72), row2.animate.shift(UP * 0.78), FadeIn(c.frame), FadeIn(c.question), run_time=0.7)
        self.until_phrase("Առաջին տարբերակ")
        self.play(FadeIn(c.rows[0], shift=UP * 0.08), self.east.to(0.3), self.north.to(0.75), run_time=0.5)
        # each option lights up once when it is named, then all three are equal again
        first, second = self.lane((0, 0), (0, 0.8)), self.lane((0, 0), (1.25, 1.25))
        self.until_phrase("դեպի հյուսիս")
        self.play(first.grow(), run_time=0.7)
        self.until_phrase("չորսը մեծ է երկուսից")
        self.swell(p.flare, 1.8)
        self.play(first.hide(), run_time=0.9)
        self.until_phrase("Երկրորդ")
        self.play(FadeIn(c.rows[1], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("ուղիղ դեպի գագաթ")
        self.play(second.grow(), run_time=0.7)
        p.flash(p.low((1.25, 1.25))[0], size=0.5)
        self.play(second.hide(), run_time=0.9)
        self.until_phrase("Երրորդ")
        self.fan = p.arc(45, 90, 1.0, INK, 5.0)
        self.fan_ask = p.tag(tex("?", 40), p.low(ray(72, 1.0))[0], (0.06, 0.3))
        self.fan.op.set_value(0.6)                                       # no brighter than the ways of the other two options
        self.fan.grown.set_value(0.0)
        self.play(FadeIn(c.rows[2], shift=UP * 0.08), self.fan.grown.animate.set_value(1.0), run_time=0.7)
        third = p.arc(45, 90, 1.0, INK, 9.0)
        self.play(third.show(rate_func=there_and_back), run_time=1.2)
        self.until_phrase("Դադար տվեք")
        self.pause(CHOOSE)

    # ================================================================ under the microscope

    def b_plane(self):
        self.beat("plane")
        p, c = self.p, self.card
        self.until_phrase("Ձեր ընտրությունը")
        self.options = [put(label(f"{a}  {o}", SMALL), PX, y) for a, o, y in zip(LETTERS, SHORT, (2.3, 1.92, 1.54))]
        self.swap([*self.clear(), *[FadeOut(m) for m in c.mobs()], *[i.hide() for i in self.known], self.fan.hide(), self.fan_ask.hide(), self.north.hide(), self.east.hide(),
                   self.ne.to(0.6)], [FadeIn(m) for m in self.options], 0.4, 0.5)
        t = self.t = Track(self, 1.2)                                    # the length of the example step
        s = self.s = lambda: ray(STEP, t())
        flat = lambda q: 2 * q[0] + 4 * q[1]
        self.until_phrase("Լանջի այս կտորը")
        real = self.real = p.curve(lambda: p.up(ray(STEP, np.linspace(0, t(), 30))), INK, 4.6, 0.6)
        end = self.end = p.dot(lambda: p.up(s())[0], INK, 0.075, 0.6)
        straight = self.straight = p.seg((0, 0, 0), lambda: np.array([*s(), flat(s())]), ORANGE, 5.0, 0.6)
        gap = self.gap = p.seg(lambda: p.up(s())[0], lambda: np.array([*s(), flat(s())]), INK, 2.6)
        self.play(p.net.show(), p.plane.show(), self.circle.to(0.6), run_time=0.8)
        off = p.tag(label(W["rest"], SMALL), lambda: p.up(s())[0], (0.62, 0.02))
        self.play(real.show(), end.show(), straight.show(), gap.show(), off.show(), run_time=0.7)
        self.until_phrase("որքան խոշորացնում ենք", lead=0.15)
        name = label(W["zoom"], 25).move_to([-5.9, 3.3, 0])
        size = LiveNumber(lambda: 0.8 / self.c(), [name.get_right()[0] + 0.25, 3.3, 0], r"\times", 40, INK, 0, left=True)
        self.add(size)
        self.c.go(0.08, max(4.0, self.cue("Հարթության վրա")), delay=0.3)
        rate = put(label(W["ratio"], 26), PX, 0.65)
        much = LiveNumber(lambda: self.c() * t() * (ray(STEP)[0] ** 2 + 2 * ray(STEP)[1] ** 2), [rate.get_right()[0] + 0.25, 0.64, 0], "=", 42, INK, 2, left=True)
        self.add(much)
        self.play(FadeIn(name), size.show(), FadeIn(rate), much.show(), self.top.hide(), self.top_name.hide(), run_time=0.7)
        self.until_phrase("Հարթության վրա")
        self.swell(p.glint, 1.8)
        self.until_phrase("քայլը կարելի է բաժանել")
        step = self.step = p.seg(self.foot(), lambda: p.low(s())[0], INK, 8.0, band=LOW)
        self.play(step.grow(), real.to(0.35), end.to(0.6), gap.hide(), self.ne.to(0.25), FadeOut(name), size.hide(), off.hide(), run_time=0.8)
        self.until_phrase("իքսերի առանցքի")
        corner = lambda: np.array([s()[0], 0.0])
        a1 = p.seg(self.foot(), lambda: p.low(corner())[0], INK, 3.4, band=LOW)
        a2 = p.tag(tex("a", 36), lambda: p.low(corner() / 2)[0], (-0.05, -0.27))
        axis = [self.lane((-1.6, 0), (1.6, 0), 4.2), self.lane((0, -1.6), (0, 1.6), 4.2)]
        self.play(axis[0].grow(), a1.grow(), a2.show(), run_time=0.8)
        self.until_phrase("հետո՝ իգրեկների")
        b1 = p.seg(lambda: p.low(corner())[0], lambda: p.low(s())[0], INK, 3.4, band=LOW)
        b2 = p.tag(tex("b", 36), lambda: p.low((corner() + s()) / 2)[0], (0.24, -0.04))
        self.play(axis[0].hide(), axis[1].grow(), b1.grow(), b2.show(), run_time=0.8)
        self.until_phrase("Բարձրության փոփոխությունները")
        q0, q1 = (lambda: np.array([*corner(), 0.0])), (lambda: np.array([*corner(), 2 * s()[0]]))
        q2, q3 = (lambda: np.array([*s(), 2 * s()[0]])), (lambda: np.array([*s(), flat(s())]))
        up = [p.seg((0, 0, 0), q0, MUTED, 2.2, dashes=7), p.seg(q0, q1, ORANGE, 5.0), p.seg(q1, q2, MUTED, 2.2, dashes=5), p.seg(q2, q3, ORANGE, 5.0)]
        ta = p.tag(tex("2a", 34, ORANGE), lambda: (q0() + q1()) / 2, (0.3, -0.02))
        tb = p.tag(tex("4b", 34, ORANGE), lambda: (q2() + q3()) / 2, (0.32, 0.02))
        ex = put(tex_parts(["f(-1+a,\\,-1+b)=", "7+2a+4b", r"-\,(a^2+2b^2)"], 38), PX, 0.65)
        self.play(FadeOut(rate), much.hide(), axis[1].hide(), straight.to(0.5), up[0].show(), up[1].grow(), ta.show(), *self.rows(ex[0]), run_time=0.7)
        n1 = label(W["plane"], SMALL, MUTED).next_to(ex[1], DOWN, buff=0.16)
        self.play(up[2].show(), up[3].grow(), tb.show(), *self.rows(ex[1], n1), run_time=0.7)
        n2 = label(W["rest"], SMALL, MUTED)
        n2.move_to([ex[2].get_center()[0], n1.get_y(), 0])
        ex[2].set_color(MUTED)
        self.play(*self.rows(ex[2], n2), run_time=0.5)
        self.until_phrase("իրենց նշաններով")
        self.play(*self.rows(put(label(W["signed"], 23, MUTED), PX, -0.75)), run_time=0.5)
        self.finish_beat()
        self.legs_ = [a1, b1]
        self.leave_items(*up, ta, tb, a2, b2)

    def b_formula(self):
        self.beat("formula")
        p, t = self.p, self.t
        self.until_phrase("միավոր վեկտորով")
        self.ang = Track(self, STEP)
        v = self.v = self.direction(lambda: self.ang())
        name = p.tag(tex("v", 38), lambda: p.low(ray(self.ang(), 1.0))[0], (0.3, 0.17))
        t.go(0.62, 1.3)
        unit = label(W["unit"], SMALL, MUTED)
        r1 = put(tex_parts(["v=(v_1,v_2)", r",\quad |v|=\sqrt{v_1^2+v_2^2}=1"], 38), PX, 0.85)
        unit.next_to(r1, DOWN, buff=0.14, aligned_edge=LEFT)
        self.swap(self.clear(), [v.grow(), name.show(), self.circle.show(), *self.rows(r1[0], unit)], 0.35, 0.7)
        self.play(*self.rows(r1[1]), run_time=0.5)
        self.until_phrase("Առաջին կոորդինատը հաշվում")
        side = [p.tag(tex("v_1", 34), lambda: p.low(np.array([0.5 * ray(STEP)[0], 0.0]))[0], (0.0, -0.28)),
                p.tag(tex("v_2", 34), lambda: p.low(ray(STEP) * [1.0, 0.5])[0], (0.3, -0.02))]
        thin = [p.seg(self.foot(), p.low((ray(STEP)[0], 0))[0], MUTED, 2.6, band=LOW, dashes=7), p.seg(p.low((ray(STEP)[0], 0))[0], p.low(ray(STEP))[0], MUTED, 2.6, band=LOW, dashes=4)]
        self.play(*[i.hide() for i in self.legs_], *[i.show() for i in thin], side[0].show(), run_time=0.6)
        half = [self.lane((0, 0), q) for q in ((1.6, 0), (0, 1.6), (-1.6, 0), (0, -1.6))]
        self.until_phrase("դեպի արևելք")
        self.play(half[0].grow(), self.winds[0].animate.set_color(INK), run_time=0.8)
        self.until_phrase("երկրորդը՝ դեպի հյուսիս")
        self.play(side[1].show(), half[0].hide(), half[1].grow(), self.winds[0].animate.set_color(MUTED), self.winds[1].animate.set_color(INK), run_time=0.8)
        self.until_phrase("մինուսը նշանակում է")
        self.play(half[1].hide(), half[2].grow(), half[3].grow(), self.winds[1].animate.set_color(MUTED), run_time=1.1)
        self.until_phrase("Ուրեմն թեքությունը")
        quo = put(tex_parts([r"\frac{f(P_0+tv)-f(P_0)}{t}=\;\;", "2v_1+4v_2", r"\;\;-\,t\,(v_1^2+2v_2^2)"], 38), PX, -0.45)
        tn = p.tag(tex("tv", 34), lambda: p.low(ray(STEP, 0.5 * t()))[0], (-0.16, 0.27))
        self.play(*self.rows(quo[0]), self.real.to(0.8), tn.show(), half[2].hide(), half[3].hide(), run_time=0.7)
        around_ = framed(quo[1], 0.09)
        self.allow_overlap(around_)
        self.play(*self.rows(quo[1], quo[2], around_), run_time=0.7)
        # two times the first coordinate, four times the second: the two climbs of the arrow of length 1
        (x1, y1), base = ray(STEP), 2 * ray(STEP)[0]
        bars = [p.seg((0, 0, 0), (x1, 0, 0), MUTED, 2.2, dashes=7), p.seg((x1, 0, 0), (x1, 0, base), ORANGE, 6.0, 0.9),
                p.seg((x1, 0, base), (x1, y1, base), MUTED, 2.2, dashes=5), p.seg((x1, y1, base), (x1, y1, base + 4 * y1), ORANGE, 6.0, 0.9)]
        self.until_phrase("առաջին կոորդինատն է")
        self.play(bars[0].show(), bars[1].grow(), *pulse(quo[1][:3], s=1.35), run_time=0.9)
        self.until_phrase("չորս անգամ երկրորդը")
        self.play(bars[2].show(), bars[3].grow(), *pulse(quo[1][4:], s=1.35), run_time=0.9)
        up, post = self.climb(STEP)
        self.play(up.grow(), post.show(), self.straight.hide(), self.end.hide(), run_time=0.8)
        self.until_phrase("ձգտում է զրոյի", lead=0.15)
        t.go(0.05, 3.2)
        self.play(quo[2].animate.set_opacity(0.3), tn.hide(), run_time=1.3)
        self.until_phrase("հարթությունից շեղումը")
        self.swell(p.glint, 2.0)
        self.until_phrase("Այս սահմանը կոչվում է")
        lim = put(tex_parts([r"\frac{\partial f}{\partial v}(P_0)=\lim_{t\to 0}\frac{f(P_0+tv)-f(P_0)}{t}=", "2v_1+4v_2"], 38), PX, -1.5)
        self.play(*self.rows(lim), run_time=0.8)
        self.play(*self.rows(put(label(W["derivative"], 24, MUTED), PX, -2.3)), run_time=0.5)
        self.finish_beat()
        self.leave_items(*thin, *side, self.step, self.real, self.end, self.straight, *bars, up, post)
        self.v_name = name

    # ================================================================ one direction, two rivals

    def sum_row(self, y):
        return put(tex(r"\frac{\partial f}{\partial v}(P_0)=2v_1+4v_2", 40), PX, y)

    def b_compute_ask(self):
        self.beat("compute_ask")
        p = self.p
        s = self.sum = self.sum_row(0.75)
        self.until_phrase("մի ուղղություն հյուսիսի")
        self.ang.go(SPLIT, 1.8)
        self.swap(self.clear(), [FadeIn(s), self.fan.to(0.8), self.north.to(0.4), self.ne.to(0.8), p.net.to(0.7), p.plane.to(0.6)], 0.35, 0.6)
        self.until_phrase("երեք հինգերորդ")
        c1 = put(tex_parts([r"v=\left(\tfrac35,\tfrac45\right)", r",\quad \tfrac{9}{25}+\tfrac{16}{25}=1"], 40), PX, -0.2)
        c1[1].set_color(MUTED)
        self.play(*self.rows(c1[0]), run_time=0.5)
        self.play(*self.rows(c1[1]), run_time=0.5)
        self.until_phrase("Որքա՞ն է թեքությունն")
        ask = put(tex(r"\frac{\partial f}{\partial v}(P_0)=\ ?", 40), PX, -1.15)
        self.play(*self.rows(ask), *pulse(s, s=1.05), run_time=0.7)
        self.until_phrase("Դադար տվեք")
        self.pause(COMPUTE)

    def b_compute_answer(self):
        self.beat("compute_answer")
        p, o = self.p, self.options
        self.until_phrase("Քսաներկու հինգերորդ")
        up, post = self.up, self.up_post = self.climb(lambda: self.ang())
        val = p.tag(tex("4{,}4", 36, ORANGE), lambda: np.array([*ray(self.ang()), slope(self.ang())]), (-0.14, 0.29))
        r1 = put(tex_parts([r"v=\left(\tfrac35,\tfrac45\right):", r"\quad 2\cdot\tfrac35+4\cdot\tfrac45=\tfrac{22}{5}=", "4{,}4"], 38), PX, -0.15)
        r1[2].set_color(ORANGE)
        self.swap(self.clear(), [*self.rows(r1), up.grow(), post.show(), val.show()], 0.25, 0.7)
        self.until_phrase("չորս ամբողջ չորս")
        self.swell(p.flare, 1.6)
        self.play(*pulse(r1[2], s=1.3), run_time=0.8)
        self.until_phrase("ավելի կտրուկ է, քան")
        marks = self.marks = [cross_mark().next_to(o[0], RIGHT, buff=0.25)]
        up1, post1 = self.climb(90, 5.0, 0.6, 0.9)
        n1 = p.tag(tex("4", 38, ORANGE), (0, 1, 4), (-0.26, 0.1))
        self.play(*self.rows(put(tex("4{,}4>4", 38), PX, -0.75)), up1.grow(), post1.show(), n1.show(), self.north.show(), run_time=0.7)
        self.play(FadeIn(marks[0], scale=1.4), run_time=0.4)
        self.until_phrase("Իսկ դեպի գագա՞թ")
        go = self.lane((0, 0), (1.6, 1.6))
        self.play(up1.hide(), post1.hide(), n1.hide(), self.north.to(0.4), go.grow(), run_time=1.0)
        self.until_phrase("Այնտեղ է նայում")
        m = Track(self, np.sqrt(2))
        w = p.arrow(self.foot(), lambda: p.low(ray(45, m()))[0], INK, 4.0, 0.2, band=LOW)
        wn = p.tag(tex("w=(1,1)", 34), lambda: p.low(ray(45, m()))[0], (0.84, 0.03))
        self.play(w.grow(), wn.show(), self.ne.hide(), go.hide(), run_time=0.7)
        self.until_phrase("Գումարը վեց է")
        r2 = put(tex_parts(["w=(1,1):", r"\quad 2+4=6", r",\quad |w|=\sqrt2"], 38), PX, -1.45)
        high = lambda: m() * np.array([*ray(45), slope(45)])
        lit = Track(self, 0.0)
        up2 = p.arrow((0, 0, 0), high, ORANGE, 4.6, 0.25, glow=lambda: 0.4 + 2.4 * lit(), alpha=0.75)
        post2 = p.seg(lambda: p.low(ray(45, m()))[0], high, MUTED, 2.0, alpha=0.55)
        self.play(*self.rows(r2[0], r2[1]), up2.grow(), post2.show(), self.winds[1].hide(), run_time=0.9)
        self.until_phrase("երկարությունը մեկ չէ")
        rest = p.seg(p.low(ray(45, 1.0))[0], p.low(ray(45, np.sqrt(2)))[0], INK, 9.0, 1.4, band=LOW)
        self.play(rest.show(), run_time=0.5)
        self.play(rest.op.animate(rate_func=there_and_back).set_value(0.15), run_time=0.7)
        self.until_phrase("արմատ երկու")
        self.play(*self.rows(r2[2]), run_time=0.5)
        self.until_phrase("Բաժանենք")
        m.go(1.0, 1.4)
        r3 = put(tex(r"\tfrac{6}{\sqrt2}=3\sqrt2\approx 4{,}24<4{,}4", 38), PX, -2.15)
        self.play(wn.hide(), rest.hide(), *self.rows(r3), run_time=0.7)
        val2 = p.tag(tex(r"\approx4{,}24", 32, ORANGE), np.array([*ray(45), slope(45)]), (0.62, -0.2))
        self.play(val2.show(), self.winds[1].show(), run_time=0.5)
        self.until_phrase("քսանչորս հարյուրերորդական")
        self.swell(lit, 1.8)
        # the two ways that fell light up together, then the arc between them that is left
        self.until_phrase("առաջին երկու տարբերակը")
        marks.append(cross_mark().next_to(o[1], RIGHT, buff=0.25))
        gone = [self.lane((0, 0), (0, 1.25)), self.lane((0, 0), (1.6, 1.6))]
        self.play(FadeIn(marks[1], scale=1.4), *[g.grow() for g in gone], run_time=0.8)
        self.until_phrase("ճիշտ չեն")
        self.play(*[g.hide() for g in gone], run_time=0.7)
        self.until_phrase("Երրորդը դեռ")
        third = p.arc(45, 90, 1.0, INK, 9.0)
        self.play(third.grow(), run_time=0.55)
        self.until_phrase("դեռ պետք է ստուգել")
        marks.append(tex("?", 40).next_to(o[2], RIGHT, buff=0.25))
        self.play(FadeIn(marks[2], scale=1.4), self.fan_ask.show(), run_time=0.6)
        self.play(third.hide(), run_time=0.8)
        self.finish_beat()
        self.leave_items(w, up2, post2, val, val2)

    # ================================================================ the largest slope

    def b_largest_ask(self):
        self.beat("largest_ask")
        p = self.p
        self.until_phrase("Երկու թեքությունից")
        d = put(tex_parts([r"f'_x(P_0)=", "2", r",\qquad f'_y(P_0)=", "4"], 36, MUTED), PX, 3.05)
        self.swap([*self.clear(self.fn, self.sum, *self.options, *self.marks), self.fan_ask.hide(), self.fan.to(0.4), self.north.hide(), self.up.to(0.5), self.up_post.to(0.5)],
                  [FadeIn(d)], 0.35, 0.4)
        self.until_phrase("կազմենք վեկտոր")
        g = put(tex_parts(["g=(", "2", ",", "4", ")"], 44), PX, 2.35)
        g.set_color(ORANGE)
        self.play(FadeIn(g, shift=UP * 0.08), *pulse(d[1], d[3], s=1.3), run_time=0.8)
        self.until_phrase("սկալյար արտադրյալն է")
        r1 = put(tex_parts([r"\frac{\partial f}{\partial v}(P_0)=2v_1+4v_2", "=(g,v)"], 38), PX, 1.55)
        self.play(FadeIn(r1[0]), run_time=0.5)
        self.play(FadeIn(r1[1]), run_time=0.5)
        self.add(r1)
        o = np.array([5.45, 2.0])
        far, near = o + ray(38, 1.35), o + ray(-4, 0.95)
        sk = VGroup(flat_arrow(o, far, ORANGE), flat_arrow(o, near, INK, 4.0), Arc_(o, -4, 38, 0.5), tex("g", 32, ORANGE).move_to([*(far + [0.02, 0.24]), 0]),
                    tex("v", 32).move_to([*(near + [0.2, -0.12]), 0]), tex(r"\varphi", 30).move_to([*(o + ray(17, 0.72)), 0]))
        self.until_phrase("Սլաքի երկարությունը")
        r2 = put(tex_parts(["(g,v)=|g|\\cdot", "|v|", r"\cdot\cos\varphi", r",\quad |v|=1"], 38), PX, 0.78)
        r2[3].set_color(MUTED)
        self.play(FadeIn(r2), run_time=0.6)
        off = Line(r2[1].get_corner(DOWN + LEFT) + np.array([-0.04, -0.03, 0]), r2[1].get_corner(UP + RIGHT) + np.array([0.04, 0.03, 0]), color=INK, stroke_width=3)
        self.allow_overlap(off)
        self.play(Create(off), run_time=0.5)
        whole = p.arc(0, 360, 1.0, INK, 6.0)                             # the length 1: the arrow reaches this circle
        self.play(whole.grow(), run_time=1.3)
        self.until_phrase("վեկտորի երկարությունն է")
        self.play(whole.hide(), FadeIn(sk[0]), FadeIn(sk[3]), *pulse(r2[0][6:9], g, s=1.25), run_time=0.9)
        self.until_phrase("անկյան կոսինուսով")
        self.play(FadeIn(VGroup(sk[1], sk[4])), run_time=0.5)
        self.play(Create(sk[2]), FadeIn(sk[5]), run_time=0.6)
        self.add(sk)
        self.until_phrase("ամենամեծ արժեքը")
        one = self.one = put(tex(r"\frac{\partial f}{\partial v}(P_0)=|g|\cdot\cos\varphi", 42), PX, -0.15)
        ask = VGroup(put(line(label(W["largest"], 28), tex(r"=\ ?", 44), buff=0.25), PX, -1.15), put(label(W["exact"], SMALL, MUTED), PX, -1.6))
        self.play(FadeIn(one), FadeIn(ask), *[m.animate.set_opacity(0.3) for m in (d, r1, r2, off)], self.up.to(0.25), self.up_post.to(0.25), run_time=0.8)
        self.until_phrase("Դադար տվեք")
        self.pause(COMPUTE)
        self.leave(d, r1, r2, off, ask, sk)
        self.g_row = g

    def b_gradient(self):
        self.beat("gradient")
        p = self.p
        self.until_phrase("Արմատ քսան")
        r1 = put(tex_parts([r"|g|=\sqrt{2^2+4^2}=", r"\sqrt{20}\approx 4{,}47"], 40), PX, 1.95)
        self.play(*self.clear(self.g_row), run_time=0.35)
        self.play(FadeIn(r1), self.one.animate.move_to([PX + self.one.width / 2, 2.85, 0]), run_time=0.7)
        end = ray(BEST, TOP_SLOPE / 3)                                   # (2, 4) at 1 : 3
        legs = [p.seg(self.foot(), self.foot((end[0], 0)), ORANGE, 4.2, 0.5, band=LOW), p.seg(self.foot((end[0], 0)), self.foot(end), ORANGE, 4.2, 0.5, band=LOW)]
        self.play(legs[0].grow(), run_time=0.45)
        self.play(legs[1].grow(), run_time=0.55)
        grad = self.grad = p.arrow(self.foot(), self.foot(end), ORANGE, 8.0, 0.27, glow=lambda: 0.5 + 1.6 * p.sheen(), band=LOW)
        note = self.note = p.tag(tex("1:3", 28, MUTED), self.foot(end), (0.42, 0.06))
        self.until_phrase("քառասունյոթ")
        self.play(grad.grow(), note.show(), *pulse(r1[1], s=1.15), run_time=0.9)
        self.until_phrase("Կոսինուսն ամենաշատը")
        r2 = put(tex_parts([r"\cos\varphi\le 1", r",\qquad \cos\varphi=1:\ \ \varphi=0^\circ"], 38), PX, 1.25)
        self.play(FadeIn(r2[0]), *[i.hide() for i in legs], run_time=0.8)
        self.until_phrase("միայն երբ սլաքը", lead=0.15)
        num = LiveNumber(lambda: slope(self.ang()), lambda: p.at([*ray(self.ang()), slope(self.ang())]) + np.array([0.2, 0.16, 0]), r"\approx", 36, ORANGE, 2, left=True)
        self.add(num)
        self.ang.go(BEST, 3.0, delay=0.2)
        self.play(FadeIn(r2[1]), self.up.show(), self.up_post.show(), num.show(), self.v_name.hide(), run_time=0.7)
        self.add(r2)
        self.until_phrase("կոչվում է գրադիենտ")
        r3 = put(tex_parts([r"g=\mathrm{grad}\,f(P_0)=", r"\left(f'_x(P_0),\,f'_y(P_0)\right)=(2,4)"], 38), PX, 0.45)
        name = label(W["gradient"], 27, ORANGE)
        name.next_to(r3, DOWN, buff=0.14, aligned_edge=LEFT)
        r3[0].set_color(ORANGE)
        self.play(FadeIn(r3), FadeIn(name), run_time=0.8)
        self.until_phrase("քարտեզի վրա ցույց է տալիս")
        self.swell(p.sheen, 2.4)
        self.until_phrase("ամենակտրուկ վերելքի")
        self.swell(p.flare, 2.2)
        self.until_phrase("ամենամեծ թեքությունը գրադիենտի")
        r4 = put(line(label(W["largest"], 26), tex(r"=|\mathrm{grad}\,f(P_0)|", 38), buff=0.2), PX, -0.75)
        p.flash(p.low(ray(BEST, TOP_SLOPE / 3))[0], ORANGE, 0.5)
        self.play(FadeIn(r4), run_time=0.7)
        self.until_phrase("Սլաքը հյուսիսի")
        ys = (-1.5, -1.92, -2.34)
        opts = [put(label(f"{a}  {q}", SMALL + 2), PX, y) for a, q, y in zip(LETTERS, SHORT, ys)]
        marks = [cross_mark(0.12).next_to(opts[i], RIGHT, buff=0.25) for i in (0, 1)]
        self.play(self.fan.show(), self.north.to(0.4), self.ne.to(0.8), *[FadeIn(m) for m in (*opts, *marks)], run_time=0.7)
        self.until_phrase("երրորդ տարբերակը")
        ok = check_mark(36).next_to(opts[2], RIGHT, buff=0.2)
        self.play(FadeIn(ok, scale=1.4), run_time=0.5)
        self.finish_beat()
        self.leave(self.one, r1, r2, r3, name, r4, *opts, *marks, ok)
        self.leave_items(self.up, self.up_post, num, self.fan, self.north, self.ne, self.v, self.v_name)

    # ================================================================ slope 0, one full turn

    def b_zero_ask(self):
        self.beat("zero_ask")
        self.until_phrase("Ճանապարհորդը հոգնել է")
        g = put(tex_parts([r"g=\mathrm{grad}\,f(P_0)=(2,4)"], 42, ORANGE), PX, 2.2)
        self.swap(self.clear(), [FadeIn(g)], 0.4, 0.5)
        self.until_phrase("Ո՞ր ուղղությամբ")
        r1 = put(tex(r"\frac{(g,w)}{|w|}=0", 44), PX, 1.0)
        n1 = put(label(W["along_w"], 24, MUTED), PX, 0.18)
        self.play(FadeIn(r1), FadeIn(n1), run_time=0.7)
        self.until_phrase("Գտեք այդպիսի")
        r2 = put(tex(r"w=(\ \,?\ \,;\ \,?\ \,),\qquad w\neq(0,0)", 42), PX, -0.75)
        self.play(FadeIn(r2, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Դադար տվեք")
        self.pause(COMPUTE)
        self.leave(r1, n1, r2)
        self.g_row = g

    def b_turn(self):
        self.beat("turn")
        p = self.p
        self.until_phrase("երկու և մինուս մեկ")
        w = p.arrow(self.foot(), p.low((1.0, -0.5))[0], INK, 5.0, 0.22, glow=0.4, band=LOW)
        wn = p.tag(tex("w=(2,-1)", 34), p.low((1.0, -0.5))[0], (-0.75, -0.24))
        r1 = put(tex_parts(["w=(2,-1):", r"\quad 2\cdot2+4\cdot(-1)=0"], 40), PX, 1.35)
        self.swap(self.clear(), [w.grow(), wn.show(), FadeIn(r1)], 0.25, 0.7)
        self.until_phrase("Մյուս ճիշտ պատասխաններն")
        ln = p.seg(p.low((-1.5, 0.75))[0], p.low((1.5, -0.75))[0], INK, 2.6, alpha=0.7, band=LOW)
        r2 = put(tex(r"w=(2s,-s),\quad s\neq0", 40), PX, 0.6)
        self.play(ln.show(), FadeIn(r2), run_time=0.7)
        self.until_phrase("ուղղահայաց է")
        sq = p.corner((0, 0), (1, 2), (2, -1), 0.24)
        r3 = put(tex(r"w\perp\mathrm{grad}\,f(P_0)", 40), PX, -0.15)
        self.play(sq.show(), FadeIn(r3), run_time=0.7)
        self.until_phrase("սլաքով մեկ լրիվ պտույտ", lead=0.5)
        th = self.th = Track(self, 0.0)
        ang = lambda: BEST + th()
        self.ang = ang
        v = self.direction(ang)
        up, post = self.climb(ang)
        cos = Cosine(self, th)
        spot = cos.dot(self)
        f = put(tex(r"\frac{\partial f}{\partial v}(P_0)=\sqrt{20}\,\cos\theta", 42), PX, 2.85)
        n = put(label(W["theta"], 24, MUTED), PX, 2.12)
        nl = put(label(W["slope"], 27), PX + 1.1, -2.33)
        num = LiveNumber(lambda: slope(ang()), [nl.get_right()[0] + 0.25, -2.35, 0], r"\approx", 42, INK, 2, left=True)
        self.add(num)
        self.play(FadeOut(r1), FadeOut(r2), FadeOut(r3), FadeOut(self.g_row), w.hide(), wn.hide(), ln.hide(), sq.hide(), run_time=0.4)
        self.play(FadeIn(f), FadeIn(n), *[FadeIn(m) for m in cos.flat], v.show(), up.show(), post.show(), spot.show(), cos.curve.show(), num.show(), FadeIn(nl), run_time=0.7)
        self.until_phrase("Գրադիենտի ուղղությամբ", lead=0.1)
        self.legs(th, (90.0, "ուղղահայաց դիրքում"), (180.0, "հակառակ կողմում"), (270.0, "նորից զրո է"), (360.0, "կոսինուսի գրաֆիկ"))
        self.until_phrase("ուղղահայաց դիրքում")
        self.until_phrase("հակառակ կողմում")
        self.until_phrase("նորից զրո է")
        self.until_phrase("կոսինուսի գրաֆիկ")
        cos.light.go(2.2, 0.6)
        cos.light.go(1.0, 0.7, delay=0.65)
        self.finish_beat()
        self.wait(0.5)
        self.leave(f, n, *cos.flat, nl)
        self.leave_items(v, up, post, spot, cos.curve, num)

    # ================================================================ the fog lifts: the hill as a map

    def hill_map(self, tall):
        """Set the picture to the hill (tall: 1 as it is, 0 pressed flat); what belonged to the walker's piece goes."""
        p = self.p
        for m in (*self.names, *self.winds, self.p0, self.note, self.top_name):
            m.op.set_value(0.0)
        p.drop()
        p.set_surface(hill, **HILL)
        p.tall, p.seen = Track(self, tall), Track(self, 99.0)
        p.net.now(0.0), p.plane.now(0.0), p.map.now()
        if tall:
            p.view.jump(**VIEWS["M"], **HILL_M)
        else:
            p.view.jump(**VIEWS["T"], **AT_HILL)
        self.names = [p.tag(tex("x", 32, MUTED), p.low((3.0, 0))[0], (0.12, -0.28)).now(), p.tag(tex("y", 32, MUTED), p.low((0, 2.2))[0], (-0.28, 0.1)).now()]
        self.peak = p.dot((0, 0, 8), INK, 0.07, 0.5, band=LAST)
        self.top_name = p.tag(label(W["top"], 25), (0, 0, 8), (0.55, 0.22))

    def b_level(self):
        self.beat("level")
        p = self.p
        self.until_phrase("Մառախուղը ցրվում է")
        self.dark(seconds=0.35)
        self.hill_map(1.0)
        q = np.array([-1.0, -1.0])
        self.along = Track(self, START)                                   # the walker on the level line
        spot = lambda: p.level_at(7, self.along())
        lamp = Track(self, 0.9)
        self.me = p.dot(lambda: np.array([*spot(), 5.0]), INK, 0.09, lamp, band=LAST).now()
        p.eye = q
        p.seen = Track(self, 0.7)
        p.net.now()
        fog = Fog(self, clear=tuple(p.at([*q, 5.0])[:2]), size=1.1, strength=0.72, speed=26.0, seed=510)
        self.moving(self.renderer.time, self.renderer.time + 3.6)
        p.seen.go(6.0, 2.8, delay=0.5)
        self.back(fog.show(), seconds=0.45)
        self.play(fog.hide(), self.peak.show(), self.top_name.show(), run_time=2.0)
        self.remove(fog)
        self.until_phrase("Նայենք վերևից", lead=0.1)
        p.view.fly(2.3, **VIEWS["T"], **AT_HILL)
        p.tall.go(0.0, 2.3)
        lamp.go(0.3, 2.3)
        self.until_phrase("Նույն բարձրության կետերը", lead=0.0)
        lines = self.lines = p.level_lines(range(3, 10), MUTED, 2.4, gaps=True)
        self.nums = [p.tag(tex(str(h), 24, MUTED), p.low(p.level_at(h, p.number_at(h)))[0], (0, 0)) for h in range(3, 10)]
        self.play(p.net.to(0.0), lines.show(), *[n.show() for n in self.nums], self.top_name.to(1.0), run_time=0.9)
        self.until_phrase("մակարդակի գիծ")
        self.play(*self.rows(put(line(label(W["line"], 27), tex("f(x,y)=c", 40), buff=0.35), PX, 3.0)), run_time=0.6)
        self.until_phrase("էլիպս է")
        own = self.own = p.level_lines([7], INK, 4.6, gaps=True)
        r1 = put(tex_parts(["c=7:", r"\quad x^2+2y^2=3"], 40), PX, 2.2)
        n1 = put(label(W["own"], 24, MUTED), PX, 1.68)
        self.play(own.show(), self.nums[4].animate.set_color(INK), *self.rows(r1, n1), run_time=0.8)
        self.until_phrase("Այս գծով գնալիս", lead=0.1)
        go = max(1.7, (self.cue("շոշափողի ուղղությամբ") - 0.1) / 2)
        self.along.go(START + 48, go)
        self.along.go(START, go, delay=go + 0.02)
        r2 = put(tex(r"\gamma(0)=P_0,\qquad f(\gamma(s))=7", 38), PX, 0.95)
        self.play(*self.rows(r2), run_time=0.7)
        self.until_phrase("շոշափողի ուղղությամբ")
        d = np.array([2.0, -1.0])
        tan = p.seg(p.low(q - 0.6 * d)[0], p.low(q + 0.6 * d)[0], INK, 3.0, band=LOW)
        r3 = put(tex(r"0=(f\circ\gamma)'(0)=\left(\mathrm{grad}\,f(P_0),\ \gamma'(0)\right)", 38), PX, 0.3)
        self.p0 = p.tag(plate(tex("P_0", 32)), p.low(q)[0], (-0.3, -0.3))
        self.play(tan.show(), self.p0.show(), *self.rows(r3), run_time=0.7)
        self.until_phrase("ձեր գտած ուղղությունն է")
        w = p.arrow(p.low(q)[0], p.low(q + 0.5 * d)[0], INK, 5.0, 0.2, glow=0.4, band=LOW)
        wn = p.tag(plate(tex("w", 34)), p.low(q + 0.5 * d)[0], (0.02, -0.27))
        self.play(w.grow(), wn.show(), run_time=0.6)
        self.until_phrase("գրադիենտն ուղղահայաց է")
        self.g0 = p.arrow(p.low(q)[0], p.low(q + np.array([2, 4]) / 5)[0], ORANGE, 7.0, 0.24, glow=lambda: 0.5 + 2.2 * p.flare(), band=LOW)
        self.sq0 = p.corner(q, (1, 2), (2, -1), 0.2)
        note = self.note = p.tag(label(W["scale"], SMALL, MUTED), p.low((-3.0, -2.2))[0], (1.2, 0.22))
        r4 = put(tex(r"\mathrm{grad}\,f(P_0)=(2,4)\ \perp\ w=(2,-1)", 38), PX, -0.4)
        self.play(self.g0.grow(), self.sq0.show(), note.show(), *self.rows(r4), run_time=0.8)
        self.finish_beat()
        self.leave_items(tan, w, wn)

    def b_map(self):
        self.beat("map")
        p = self.p
        self.until_phrase("Մյուս կետերում")
        pts = ((-1.0, 1.0), (np.sqrt(3), 0.0), (1.0, -np.sqrt(2.5)), (-np.sqrt(6), 0.0))
        self.others, sq = [], []
        for x, y in pts:
            g = np.array([-2 * x, -4 * y])
            self.others += [p.arrow(p.low((x, y))[0], p.low((x + g[0] / 5, y + g[1] / 5))[0], ORANGE, 5.5, 0.2, glow=0.3, band=LOW), p.dot(p.low((x, y))[0], INK, 0.05, 0.0, band=LOW)]
            sq.append(p.corner((x, y), g, (-g[1], g[0]), 0.16, width=2.2))
        four = p.level_lines([4], INK, 3.2, gaps=True)
        self.play(*self.clear(), *[a.show() for a in self.others], four.show(), self.nums[1].animate.set_color(INK), run_time=0.8)
        self.play(*[s.show() for s in sq], run_time=0.6)
        self.until_phrase("կլոր լիներ")
        at, u = np.array([3.9, 0.35]), 0.62
        ring = small_map(at, u, True, (9, 7.5, 5.5, 3))
        arrows = VGroup(*[flat_arrow(at + ray(d, u * r), at + ray(d, u * r * 0.6)) for d, r in ((20, 1.58), (80, 2.12), (140, 1.58), (200, 2.12), (260, 1.58), (320, 2.12))])
        head = put(label(W["round"], 27), PX, 2.9)
        fr = put(tex(r"10-x^2-y^2", 38), PX, 2.35)
        self.play(FadeIn(head), FadeIn(fr), FadeIn(ring), run_time=0.8)
        self.until_phrase("գագաթից բացի")
        gr = put(line(tex(r"\mathrm{grad}=-2\cdot(x,y)", 38), label(W["but_top"], SMALL, MUTED), buff=0.4), PX, -1.75)
        self.play(FadeIn(arrows), FadeIn(gr), run_time=0.8)
        self.until_phrase("ձգված է")
        q = np.array([-1.0, -1.0])
        away = p.seg(p.low(q + [0.4, 0.8])[0], p.low(q + np.array([1, 2]) * 1.5)[0], ORANGE, 2.8, dashes=9, band=LOW, alpha=0.9)
        k, r0 = Track(self, 0.0), 1.5 ** 0.25 * 3 ** 0.25                # a circle with the area of the walker's oval
        oval = p.curve(lambda: p.low(np.column_stack([(r0 + k() * (np.sqrt(3) - r0)) * np.cos(np.linspace(0, 2 * np.pi, 97)),
                                                      (r0 + k() * (np.sqrt(1.5) - r0)) * np.sin(np.linspace(0, 2 * np.pi, 97))])), INK, 6.0, 0.8, band=LOW).now()
        k.go(1.0, 1.7, delay=0.15)
        self.play(*[m.animate.set_opacity(0.25) for m in (head, fr, gr)], ring.animate.set_stroke(opacity=0.25), arrows.animate.set_opacity(0.25), four.hide(), *[s.hide() for s in sq], run_time=0.7)
        self.until_phrase("գրադիենտի ուղիղն", lead=0.2)
        look = Track(self, 45.0)
        sight = p.seg(p.low(q)[0], lambda: p.low(q + ray(look(), 2.9))[0], INK, 5.0, 0.8, band=LOW)
        self.play(sight.grow(), oval.hide(), run_time=0.7)
        look.go(BEST, max(1.0, self.cue("գագաթի կողքով")))
        self.until_phrase("գագաթի կողքով")
        aside = p.seg(p.low((0, 0))[0], p.low((-0.4, 0.2))[0], INK, 5.0, 0.9, band=LOW)      # how far the line passes from the top
        self.play(away.grow(), sight.hide(), aside.grow(), run_time=0.9)
        self.until_phrase("Գրադիենտը խոսում է")
        self.swell(p.flare, 2.6)
        p.flash(p.low(q)[0], ORANGE, 0.7)
        self.play(*[i.to(0.12) for i in self.others], aside.hide(), away.to(0.4), run_time=0.7)
        self.until_phrase("ուրիշ կետում")
        for i, (x, y) in enumerate(pts):
            p.flash(p.low((x, y))[0], ORANGE, 0.45)
            self.play(*[j.show() for j in self.others[2 * i:2 * i + 2]], run_time=0.38)
        self.finish_beat()
        self.wait(0.5)
        self.leave(head, fr, gr, ring, arrows)

    # ================================================================ a claim, and when the formula is right

    def b_slip_ask(self):
        self.beat("slip_ask")
        p = self.p
        self.until_phrase("ստուգենք ընկերոջս պնդումը")
        head = put(label(W["claim_head"], 30), PX, 3.2)
        self.dark()
        for m in (*self.names, *self.nums, self.p0, self.note, self.top_name):
            m.op.set_value(0.0)
        p.drop()
        p.set_surface(claim, **CLAIM)
        p.tall = Track(self, 1.0)
        p.net.now(0.0)
        p.view.jump(**VIEWS["M"], **AT_CLAIM)
        self.names = [p.tag(tex("x", 34, MUTED), p.low((1.35, 0))[0], (0.42, -0.12)).now(), p.tag(tex("y", 34, MUTED), p.low((0, 1.35))[0], (0.1, 0.38)).now()]
        self.back(FadeIn(head))
        self.until_phrase("համարիչը իքս անգամ")
        h = self.h = put(tex_parts([r"h(x,y)=\frac{xy}{x^2+y^2}", r",\qquad h(0,0)=0"], 42), PX, 2.45)
        turn, far = Track(self, 24.0), Track(self, 1.05)
        spot = lambda: far() * ray(turn())
        xs = p.seg(p.low((0, 0))[0], lambda: p.low((spot()[0], 0))[0], INK, 6.0, 0.8, band=LOW)
        ys = p.seg(p.low((0, 0))[0], lambda: p.low((0, spot()[1]))[0], INK, 6.0, 0.8, band=LOW)
        guide = [p.seg(lambda: p.low((spot()[0], 0))[0], lambda: p.low(spot())[0], MUTED, 2.4, dashes=6, band=LOW),
                 p.seg(lambda: p.low((0, spot()[1]))[0], lambda: p.low(spot())[0], MUTED, 2.4, dashes=8, band=LOW)]
        point = p.dot(lambda: p.low(spot())[0], INK, 0.08, 0.8)
        self.play(FadeIn(h[0][:10]), point.show(), *[g.show() for g in guide], run_time=0.6)
        self.play(xs.grow(), ys.grow(), run_time=0.8)
        self.until_phrase("հայտարարը՝ իքս")
        radius = p.seg(p.low((0, 0))[0], lambda: p.low(spot())[0], INK, 5.0, 0.8, band=LOW)
        self.play(FadeIn(h[0][10:]), radius.grow(), xs.to(0.5), ys.to(0.5), run_time=0.8)
        turn.go(-38.0, 2.6)                                              # the denominator is the square of this distance, whatever the direction
        self.until_phrase("սկզբնակետում արժեքը")
        far.go(0.0, 1.0)
        self.play(*[i.hide() for i in (xs, ys, radius, point, *guide)], run_time=0.9)
        self.me = p.dot((0, 0, 0), INK, 0.09, 0.9, band=LAST)
        self.play(FadeIn(h[1]), self.me.show(), run_time=0.6)
        self.add(h)
        self.until_phrase("Նա ասում է")
        ax = self.axes_ = [p.seg((-1.25, 0, 0), (1.25, 0, 0), INK, 5.0, 0.5), p.seg((0, -1.25, 0), (0, 1.25, 0), INK, 5.0, 0.5)]
        r1 = put(tex(r"h(x,0)=0,\qquad h(0,y)=0", 36, MUTED), PX, 1.68)
        r2 = put(tex(r"h'_x(0,0)=h'_y(0,0)=0", 38), PX, 1.14)
        self.play(ax[0].show(), ax[1].show(), FadeIn(r1), run_time=0.7)
        self.play(FadeIn(r2), run_time=0.5)
        self.until_phrase("ուրեմն բոլոր ուղղություններով")
        cl = self.claim_ = put(words(W["claim"], 26), PX, 0.38, PW - 0.5)
        self.play(FadeIn(cl, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Հաշվեք արժեքներն")
        dg = self.diag = p.seg(p.low((-0.95, -0.95))[0], p.low((0.95, 0.95))[0], INK, 3.6, band=LOW)
        dn = self.diag_name = p.tag(tex("y=x", 34), p.low((0.95, 0.95))[0], (0.42, 0.12))
        ask = self.ask = put(tex(r"h(x,x)=\ ?\qquad x\neq0", 42), PX, -0.6)
        self.play(dg.grow(), dn.show(), FadeIn(ask), run_time=0.8)
        self.until_phrase("Ճի՞շտ է ընկերս")
        rq = put(label(W["right?"], 27), PX, -1.3)
        self.play(FadeIn(rq), run_time=0.5)
        self.until_phrase("Դադար տվեք")
        self.pause(COMPUTE)
        self.leave(rq)
        self.keep = [head, h, r1, r2, cl]

    def b_slip_answer(self):
        self.beat("slip_answer")
        p, cl = self.p, self.claim_
        self.until_phrase("Ընկերս ճիշտ չէ")
        no = cross_mark(0.16).next_to(cl, RIGHT, buff=0.22)
        self.play(*self.clear(), FadeIn(no, scale=1.4), run_time=0.6)
        self.until_phrase("արժեքը մեկ երկրորդ է")
        v1 = put(tex_parts([r"h(x,x)=\frac{x^2}{2x^2}=", r"\tfrac12", r",\quad x\neq0"], 40), PX, -0.6)
        v1[1].set_color(RED)
        red = [p.seg((0.06 * k, 0.06 * k, 0.5), (0.88 * k, 0.88 * k, 0.5), RED, 6.0, 0.8) for k in (1, -1)]
        posts = [p.seg(p.low((0.88 * k, 0.88 * k))[0], (0.88 * k, 0.88 * k, 0.5), MUTED, 2.0, alpha=0.8) for k in (1, -1)]
        self.swap([FadeOut(self.ask)], [FadeIn(v1), *[r.show() for r in red], *[q.show() for q in posts]], 0.2, 0.7)
        self.until_phrase("հենց սկզբնակետում")
        p.flash((0, 0, 0), size=0.7)
        self.until_phrase("Որքան էլ փոքր", lead=0.1)
        s = Track(self, 0.8)
        dot = p.dot(lambda: np.array([s(), s(), 0.5]), RED, 0.085, 0.8)
        gap = p.seg(lambda: np.array([s(), s(), 0.0]), lambda: np.array([s(), s(), 0.5]), INK, 3.6)
        half = p.tag(tex(r"\tfrac12", 36), lambda: np.array([s(), s(), 0.25]), (-0.25, 0.0))
        step = p.seg(p.low((0, 0))[0], lambda: p.low((s(), s()))[0], INK, 8.0, band=LOW)
        self.play(dot.show(), gap.show(), half.show(), step.show(), run_time=0.5)
        s.go(0.07, max(3.5, self.cue("և այդ ուղղությամբ")))
        qu = put(tex_parts([r"v=\tfrac{(1,1)}{\sqrt2}:", r"\quad \frac{h(tv)-h(0,0)}{t}=\frac{1}{2t}"], 38), PX, -1.62)
        self.play(FadeIn(qu), run_time=0.7)
        self.until_phrase("ածանցյալ գոյություն չունի")
        li = put(line(tex(r"t\to 0+:\quad \frac{1}{2t}\to+\infty", 38), label(W["already"], SMALL, MUTED), buff=0.4), PX, -2.62)
        self.play(FadeIn(li), run_time=0.7)
        self.until_phrase("Մասնակի ածանցյալները նայում")
        self.play(p.net.show(), dot.hide(), gap.hide(), half.hide(), step.hide(), run_time=0.9)
        self.until_phrase("երկու առանցքի ուղղությամբ")
        self.play(*[i.op.animate(rate_func=there_and_back).set_value(0.2) for i in self.axes_], run_time=1.2)
        self.finish_beat()
        self.leave(*self.keep, no, v1, qu, li)

    def b_theorem(self):
        self.beat("theorem")
        p = self.p
        self.until_phrase("կետում դիֆերենցելի է")
        x0, x1 = PX - 0.2, PX + PW + 0.05
        frame = box(x1 - x0, 6.75).move_to([(x0 + x1) / 2, 0.0, 0])
        self.allow_overlap(frame)
        head = put(label(W["theorem"], 28), PX, 3.0)
        cond = put(label(W["if"], 25), PX, 2.45, PW - 0.25)
        self.dark()
        for m in (*self.names, self.diag_name):
            m.op.set_value(0.0)
        self.piece_again()
        self.play(p.master.animate.set_value(1.0), FadeIn(frame), FadeIn(head), FadeIn(cond), run_time=0.5)
        self.leave(frame, head, cond)
        self.until_phrase("բանաձևը ճիշտ է")
        r1 = put(tex(r"\frac{\partial f}{\partial v}(P_0)=\left(\mathrm{grad}\,f(P_0),\,v\right)", 40), PX, 1.55, PW - 0.2)
        n1 = put(line(label(W["every"], 23, MUTED), tex(r"|v|=1", 34, MUTED), buff=0.25), PX, 0.72, PW - 0.2)
        ring = framed(r1, 0.1)
        self.allow_overlap(ring)
        self.play(*self.rows(r1, n1, ring), run_time=0.7)
        self.until_phrase("մանրադիտակի տակ", lead=0.15)
        self.c.go(0.08, max(3.2, self.cue("Իսկ եթե գրադիենտը") - 0.4), delay=0.2)
        r2 = put(tex(r"\frac{f(P_0+tv)-f(P_0)}{t}=\left(\mathrm{grad}\,f(P_0),\,v\right)+\varepsilon(t)", 36), PX, -0.1, PW - 0.2)
        r3 = put(tex(r"t\to0:\quad \varepsilon(t)\to0", 36), PX, -0.75)
        self.play(*self.rows(r2), run_time=0.7)
        self.play(*self.rows(r3), run_time=0.5)
        self.until_phrase("եթե գրադիենտը զրո է")
        self.play(p.master.animate.set_value(0.0), run_time=0.25)
        self.piece_again(top=True)
        r4 = put(tex_parts([r"\mathrm{grad}\,f(P_0)=(0,0):", r"\quad \frac{\partial f}{\partial v}(P_0)=0"], 38), PX, -1.52, PW - 0.2)
        self.play(p.master.animate.set_value(1.0), *self.rows(r4[0]), run_time=0.5)
        self.until_phrase("բոլոր ուղղություններով")
        n4 = put(label(W["all_zero"], 23, MUTED), PX, -2.1)
        # a level arrow goes round once: no direction is better than another
        turn = Track(self, 0.0)
        stem = p.seg(lambda: p.low(ray(turn()))[0], lambda: np.array([*ray(turn()), 0.0]), MUTED, 2.0, alpha=0.75)
        level = p.arrow((0, 0, 0), lambda: np.array([*ray(turn()), 0.0]), INK, 6.0, 0.25, glow=0.6)
        turn.go(360.0, max(3.5, self._t0 + self._dur - self.renderer.time - 0.6), delay=0.3)
        self.play(*self.rows(r4[1], n4), level.grow(), stem.show(), run_time=0.6)
        self.until_phrase("չի առանձնանում")
        self.play(*self.rows(put(words(W["saddle"], SMALL, MUTED, 0.08), PX, -2.78, PW - 0.2)), run_time=0.6)
        self.finish_beat()

    def piece_again(self, top=False):
        """The walker's piece of ground once more, or the top of the hill with its level tangent plane."""
        p = self.p
        p.drop()
        self.c = Track(self, 0.8)
        if top:
            c = 0.8
            p.set_surface(lambda x, y: -c * (x * x + 2 * y * y), **{**PIECE, "V": 0.34, "below": 2.0})
            p.tangent = lambda x, y: 0 * x
        else:
            p.set_surface(piece(lambda: self.c()), **PIECE)
            p.tangent = lambda x, y: 2 * x + 4 * y
        p.view.jump(**VIEWS["M"], **AT_PIECE)
        p.map.now(), p.net.now(), p.plane.now()
        self.me = p.dot((0, 0, 0), INK, 0.09, 0.8, band=LAST).now()
        p.seg(p.low((0, 0))[0], (0, 0, 0), MUTED, 2.6, alpha=0.8).now()
        if not top:
            p.arrow(p.low((0, 0))[0], p.low(ray(BEST, TOP_SLOPE / 3))[0], ORANGE, 7.0, 0.25, glow=0.5, band=LOW).now()

    # ================================================================ another point

    def b_task_ask(self):
        self.beat("task_ask")
        p = self.p
        self.until_phrase("ձեր հերթն է")
        head = put(label(W["your_turn"], 30), PX, 3.15)
        self.dark(FadeIn(head))
        self.hill_map(0.0)
        p.plane.now(0.0)
        self.until_phrase("Վերադառնանք մեր բլրին")
        tk = self.tk = p.ticks((-2, -1, 1, 2), (-2, -1, 1, 2)).now()
        self.peak.now(), self.top_name.now()
        f = self.function().move_to([0, 0, 0])
        put(f, PX, 2.4)
        d = put(tex(r"f'_x=-2x,\qquad f'_y=-4y", 38), PX, 1.75)
        self.back(FadeIn(f), FadeIn(d))
        self.until_phrase("ուրիշ կետում է")
        self.me = p.dot(p.low((-2, -1))[0], INK, 0.09, 0.8, band=LAST)
        self.p1 = p.tag(tex("P_1", 34), p.low((-2, -1))[0], (-0.38, 0.0))
        at = put(tex("P_1=(-2,-1)", 40), PX, 1.12)
        self.play(self.me.show(), self.p1.show(), FadeIn(at), run_time=0.7)
        p.flash(p.low((-2, -1))[0], size=0.6)
        self.until_phrase("Ո՞ր ուղղությամբ")
        g = self.gq = put(tex(r"\mathrm{grad}\,f(P_1)=(\ \,?\ \,;\ \,?\ \,)", 40), PX, 0.42)
        self.play(FadeIn(g, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("որքա՞ն է թեքությունը")
        m = self.mq = put(line(tex(r"|\mathrm{grad}\,f(P_1)|=\ ?", 40), label(W["exact"], SMALL, MUTED), buff=0.35), PX, -0.28)
        self.play(FadeIn(m, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Արդյո՞ք այդ ուղղությունը")
        t = self.tq = put(words(W["to_top?"], 26), PX, -1.2)
        self.play(FadeIn(t, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Դադար տվեք")
        self.pause(SOLVE)
        self.leave(f, d, head, at)

    def b_task_answer(self):
        self.beat("task_answer")
        p = self.p
        q = np.array([-2.0, -1.0])
        self.until_phrase("Դեպի հյուսիս-արևելք")
        g1 = p.arrow(p.low(q)[0], p.low(q + 0.8)[0], ORANGE, 7.0, 0.24, glow=0.5, band=LOW)
        note = self.note = p.tag(label(W["scale"], SMALL, MUTED), p.low((-3.0, -2.2))[0], (1.2, 0.22))
        self.play(g1.grow(), note.show(), run_time=0.7)
        self.until_phrase("ոչ դեպի գագաթ")
        away = p.seg(p.low(q + 0.8)[0], p.low(q + 2.9)[0], ORANGE, 2.8, dashes=9, band=LOW, alpha=0.9)
        no = cross_mark(0.16).next_to(self.tq, RIGHT, buff=0.35)
        self.play(away.grow(), FadeIn(no, scale=1.4), run_time=0.7)
        self.until_phrase("Գրադիենտը չորս")
        g = put(tex_parts([r"\mathrm{grad}\,f(P_1)=", "(4,4)"], 40), PX, 0.42)
        g[1].set_color(ORANGE)
        self.swap([FadeOut(self.gq)], [FadeIn(g)], 0.2, 0.5)
        self.until_phrase("թեքությունը՝ արմատ")
        m = put(tex_parts([r"|\mathrm{grad}\,f(P_1)|=", r"\sqrt{32}=4\sqrt2\approx5{,}66"], 40), PX, -0.28)
        self.swap([FadeOut(self.mq)], [FadeIn(m)], 0.2, 0.5)
        self.until_phrase("երկու միավոր դեպի արևելք")
        l1 = p.seg(p.low(q)[0], p.low((0, -1))[0], INK, 2.6, dashes=8, band=LOW)
        l2 = p.seg(p.low((0, -1))[0], p.low((0, 0))[0], INK, 2.6, dashes=5, band=LOW)
        t2, t1 = p.tag(tex("2", 32), p.low((-1, -1))[0], (0.0, -0.26)), p.tag(tex("1", 32), p.low((0, -0.5))[0], (0.2, 0.0))
        way = p.arrow(p.low(q)[0], p.low((-0.06, -0.03))[0], MUTED, 5.0, 0.2, band=LOW)
        r = put(tex(r"(0,0)-P_1=(2,1)", 40), PX, -1.2)
        self.swap([FadeOut(self.tq), FadeOut(no)], [l1.grow(), t2.show(), FadeIn(r)], 0.25, 0.6)
        self.play(l2.grow(), t1.show(), way.grow(), run_time=0.7)
        self.until_phrase("Առաջին կետում")
        a = np.array([-1.0, -1.0])
        lines = p.level_lines(range(3, 10), MUTED, 1.8)
        old = [p.dot(p.low(a)[0], INK, 0.08, 0.6, band=LAST), p.arrow(p.low(a)[0], p.low(a + np.array([2, 4]) / 5)[0], ORANGE, 5.5, 0.2, glow=0.3, band=LOW),
               p.seg(p.low(a)[0], p.low((-0.05, -0.05))[0], INK, 3.4, band=LOW)]
        self.p0 = p.tag(tex("P_0", 34), p.low(a)[0], (0.3, -0.24))
        cols = (PX + 1.95, PX + 4.65)
        top = VGroup(put(label(W["north_east"], 27), PX, 3.05), label(W["leads"], 25, MUTED).move_to([cols[0], 2.4, 0]), label(W["steepest"], 25, MUTED).move_to([cols[1], 2.4, 0]))
        bar = Line([PX, 2.1, 0], [PX + PW, 2.1, 0], color=MUTED, stroke_width=2)
        n0, n1 = tex("P_0", 38).move_to([PX + 0.4, 1.7, 0]), tex("P_1", 38).move_to([PX + 0.4, 1.1, 0])
        m0 = [check_mark().move_to([cols[0], 1.7, 0]), cross_mark().move_to([cols[1], 1.7, 0])]
        m1 = [cross_mark().move_to([cols[0], 1.1, 0]), check_mark().move_to([cols[1], 1.1, 0])]
        self.play(*self.clear(), lines.to(0.55), *[i.hide() for i in (l1, l2, way)], t1.hide(), t2.hide(), *[i.show() for i in old], self.p0.show(), run_time=0.7)
        self.play(FadeIn(top), FadeIn(bar), FadeIn(n0), FadeIn(m0[0], scale=1.4), run_time=0.6)
        self.until_phrase("բայց ամենակտրուկը չէր")
        self.play(FadeIn(m0[1], scale=1.4), run_time=0.5)
        self.until_phrase("Այստեղ հակառակն է")
        p.flash(p.low(q)[0], size=0.6)
        self.play(FadeIn(n1), *[FadeIn(k, scale=1.4) for k in m1], run_time=0.6)
        self.finish_beat()
        self.wait(0.5)
        self.leave(top, bar, n0, n1, *m0, *m1, g, m, r)

    # ================================================================ takeaway, the open question

    def card_rows(self, x, ys, size, k, w):
        """The four lines of the takeaway card, words of the given size, formulas of size k."""
        rows = [put(tex(r"\frac{\partial f}{\partial v}(P_0)=\left(\mathrm{grad}\,f(P_0),\,v\right)=|\mathrm{grad}\,f(P_0)|\cos\varphi,\quad |v|=1", k), x, ys[0], w)]
        second = line(label(W["row2"][1], size), tex(r"|\mathrm{grad}\,f(P_0)|", k), buff=0.18)
        rows.append(put(VGroup(label(W["row2"][0], size), second).arrange(DOWN, buff=0.12, aligned_edge=LEFT), x, ys[1], w))
        rows += [put(words(W[n], size), x, y, w) for n, y in (("row3", ys[2]), ("row4", ys[3]))]
        return rows

    def card_picture(self, at, u, what):
        """A small map beside a line of the card: level lines, the gradient at P₀ and what the line speaks about."""
        at = np.array(at)
        c = lambda q: at + u * np.array(q, float)
        g = small_map(at, u, heights=(9, 7, 4.5))                        # the walker's place lies on the middle line
        if what == "tangent":
            g[1].set_stroke(INK, 3.2)
        q = np.array([-1.0, -1.0])
        if what == "tangent":
            a, b = c(q - np.array([2, -1]) * 0.62), c(q + np.array([2, -1]) * 0.62)
            g.add(Line([*a, 0], [*b, 0], color=INK, stroke_width=4))
        if what == "beside":
            a, b = c(q + [0.5, 1.0]), c(q + [1.45, 2.9])
            d = (b - a) / 9
            g.add(*[Line([*(a + 2 * i * d), 0], [*(a + (2 * i + 1) * d), 0], color=ORANGE, stroke_width=2.6) for i in range(5)])
        g.add(flat_arrow(c(q), c(q + np.array([2, 4]) / 3.6), ORANGE, 5.0, 0.18))
        return g

    def b_takeaway(self):
        self.beat("takeaway")
        p = self.p
        frame = box(13.0, 6.9, MUTED).move_to([0, 0.05, 0])
        self.allow_overlap(frame)
        top = put(line(label(W["if_card"], 26, MUTED), tex(r"\mathrm{grad}\,f(P_0)\neq(0,0)", 36, MUTED), buff=0.3), -6.1, 3.05, 12.2)
        ys, x = (2.1, 0.75, -0.85, -2.45), -3.0
        rows = self.card_rows(x, ys, 28, 40, 9.1)
        rows[0].move_to([0, ys[0], 0])
        pics = [self.card_picture((-4.75, y), 0.42, k) for y, k in zip(ys[1:], ("along", "tangent", "beside"))]
        pin = np.array([-4.75 - 0.42, ys[2] - 0.42, 0.0])                # P₀ in the second picture
        seven, touch = pics[1][1], pics[1][4]
        seven.set_stroke(MUTED, 2.0)
        touch.rotate(-90 * DEGREES, about_point=pin)
        for m in (*self.names, self.top_name, self.p0, self.p1, self.note):
            m.op.set_value(m.op.get_value())
        self.swap([*self.clear(), p.master.animate.set_value(0.0)], [FadeIn(frame), FadeIn(top), FadeIn(rows[0])], 0.4, 0.5)
        self.until_phrase("կետում դիֆերենցելի է")
        self.play(top[0].animate.set_color(INK), run_time=0.5)
        self.until_phrase("գրադիենտը զրո չէ")
        self.play(top[1].animate.set_color(INK), run_time=0.5)
        self.until_phrase("ամենակտրուկ վերելքը")
        self.play(FadeIn(pics[0]), FadeIn(rows[1], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Դրան ուղղահայաց")
        for m in (rows[1], pics[0]):
            m.save_state()
        self.play(FadeIn(pics[1]), FadeIn(rows[2], shift=UP * 0.08), *[m.animate.fade(0.55) for m in (rows[1], pics[0])], run_time=0.7)
        self.play(Rotate(touch, 90 * DEGREES, about_point=pin), run_time=1.4)
        self.until_phrase("մակարդակի գծի")
        self.play(seven.animate.set_stroke(INK, 4.5), run_time=0.8)
        self.until_phrase("միայն մեկ կետի մասին")
        for m in (rows[2], pics[1]):
            m.save_state()
        self.play(FadeIn(pics[2]), FadeIn(rows[3], shift=UP * 0.08), *[m.animate.fade(0.55) for m in (rows[2], pics[1])], run_time=0.7)
        self.until_phrase("կարող է գագաթին")
        self.play(*[Restore(m) for m in (rows[1], rows[2], pics[0], pics[1])], run_time=0.8)
        self.finish_beat()
        self.wait(1.0)
        self.big = [frame, top, *rows, *pics]

    def b_closing(self):
        self.beat("closing")
        self.until_phrase("Մի հարց տանը")
        # the takeaway stays, small, at the left: words of size 22
        x0, x1 = -6.85, -0.2
        frame = box(x1 - x0, 6.3, MUTED).move_to([(x0 + x1) / 2, 0.2, 0])
        self.allow_overlap(frame)
        x, w = x0 + 0.2, x1 - x0 - 0.4
        top = put(line(label(W["if_card"], SMALL), tex(r"\mathrm{grad}\,f(P_0)\neq(0,0)", 31), buff=0.2), x, 2.98, w)
        ys, xt = (2.0, 0.62, -0.9, -2.3), x + 1.5
        one = VGroup(tex(r"\frac{\partial f}{\partial v}(P_0)=\left(\mathrm{grad}\,f(P_0),\,v\right)", 32), tex(r"=|\mathrm{grad}\,f(P_0)|\cos\varphi,\quad |v|=1", 32)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        rows = [put(one, x, ys[0], w)]
        last = line(label(W["row2"][1], SMALL), tex(r"|\mathrm{grad}\,f(P_0)|", 31), buff=0.15)
        rows.append(put(VGroup(*[label(t, SMALL) for t in W["small2"]], last).arrange(DOWN, buff=0.1, aligned_edge=LEFT), xt, ys[1], w - 1.5))
        rows += [put(words(W[n], SMALL, buff=0.1), xt, y, w - 1.5) for n, y in (("small3", ys[2]), ("row4", ys[3]))]
        pics = [self.card_picture((x + 0.68, y), 0.27, k) for y, k in zip(ys[1:], ("along", "tangent", "beside"))]
        small = [frame, top, *rows, *pics]
        x = 0.25
        home = put(label(W["home"], 29), x, 2.9, 6.6)
        self.play(*[FadeOut(m) for m in self.big], run_time=0.5)
        self.play(*[FadeIn(m) for m in small], FadeIn(home), run_time=0.7)
        self.until_phrase("վերադառնում է առաջին կետ")
        s = put(tex(r"P_0=(-1,-1),\qquad f(x,y)=10-x^2-2y^2", 38), x, 1.95, 6.6)
        self.play(FadeIn(s), run_time=0.6)
        self.until_phrase("ամեն պահի")
        r = put(words(W["rule"], 25), x, 0.95, 6.6)
        g = put(tex(r"\mathrm{grad}\,f(x,y)=(-2x,-4y)", 38), x, 0.05, 6.6)
        self.play(FadeIn(r, shift=UP * 0.08), run_time=0.6)
        self.play(FadeIn(g, shift=UP * 0.08), run_time=0.5)
        self.until_phrase("ի՞նչ կորով")
        ask = put(words(W["ask"], 28), x + 0.18, -1.05, 6.25)
        around_ = framed(ask, 0.18)
        self.allow_overlap(around_)
        why = put(label(W["justify"], 26), x, -2.05, 6.6)
        say = put(label(W["comments"], SMALL, MUTED), x, -2.6, 6.6)
        self.play(FadeIn(ask), Create(around_), run_time=0.7)
        self.play(FadeIn(why), FadeIn(say), run_time=0.6)
        self.finish_beat()
        self.wait(2.0)
