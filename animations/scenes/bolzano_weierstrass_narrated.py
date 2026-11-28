"""Narrated long video: subsequences, partial limits and the Bolzano-Weierstrass lemma (Musoyan, part 1, 2.3.1-2.3.3,
with the nested intervals lemma of 2.2.5). The hook: sin n wanders between -1 and 1 and has no limit; can we pick a
convergent part? Then: subsequences (odd indices); every subsequence of a convergent sequence has its limit; partial
limits of (-1)^(n+1)(1 + 1/n) (the book's (-1)^(n+1) with 1/n added so the approach is visible); theorem 3.2 and its
construction with neighbourhoods of radius 1, 1/2, 1/3, ...; upper and lower limits; nested intervals; the lemma, proved
by halving [-1, 1] on sin n itself (picks n_k computed), the nested intervals closing on c = 1; the book's shorter proof
via the upper limit; other choices of halves give other partial limits. Same building blocks and the owner's feedback as
SequenceLimitNarrated (DECISIONS #32, #33).

Steps (from animations/):
    uv run python tools/tts_gemini.py --key-name GEMINI_API_KEY beats narration/bolzano_weierstrass.hy.json \
        media/narration/bolzano_weierstrass/
    uv run python tools/soften_breaths.py media/narration/bolzano_weierstrass/
    uv run python tools/level_narration.py media/narration/bolzano_weierstrass/
    uv run python tools/render_check.py scenes/bolzano_weierstrass_narrated.py BolzanoWeierstrassNarrated
    uv run python tools/render_check.py scenes/bolzano_weierstrass_narrated.py BolzanoWeierstrassNarrated --quality f --strict
Video length follows the narration (4:55). Render time, measured 2026-11-28 on one core: 3-4 min at -ql, about 7 min
at 1080p30 (12.6 MB). --strict lists only manim's "Some options were not used" notice (sound track muxed).
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules below

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Axes, Circle, Circumscribe, Create, CurvedArrow, DashedLine, Dot, FadeIn, FadeOut,
    GrowArrow, Indicate, LaggedStart, Line, MathTex, NumberLine, Rectangle, RoundedRectangle, SurroundingRectangle,
    Transform, ValueTracker, VGroup, VMobject, Wiggle, always_redraw,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402
from sequence_limit_narrated import NMAX, PANEL_X, SequenceLimitNarrated, dec  # noqa: E402

SOURCE = "Վ. Մուսոյան, Մաթեմատիկական անալիզ, մաս 1, կետեր 2.2.5, 2.3.1-2.3.3"
SIN_N = 60                                  # terms of sin n shown


def osc(k):
    """(-1)^(k+1) (1 + 1/k): odd terms -> 1 from above, even terms -> -1 from below."""
    return (-1) ** (k + 1) * (1 + 1 / k)


def halving(steps, prefer_upper=True, proxy=5000):
    """The proof's construction on sin n: halve [-1, 1], keep a half (the one holding more of the first `proxy`
    terms, or the half nearer 0 when prefer_upper is False), pick the first later term inside it. Both halves hold
    infinitely many terms of sin n here (its values are dense in [-1, 1]), so either choice is a valid step."""
    a, b, last, out = -1.0, 1.0, 0, []
    for _ in range(steps):
        m = (a + b) / 2
        if prefer_upper:
            lo = sum(1 for n in range(1, proxy) if a <= math.sin(n) <= m)
            hi = sum(1 for n in range(1, proxy) if m <= math.sin(n) <= b)
            a, b = (m, b) if hi >= lo else (a, m)
        else:
            a, b = (a, m) if abs(a) + abs(m) <= abs(m) + abs(b) else (m, b)
        nk = next(n for n in range(last + 1, 10 ** 6) if a <= math.sin(n) <= b)
        out.append((a, b, nk))
        last = nk
    return out


class BolzanoWeierstrassNarrated(SequenceLimitNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "bolzano_weierstrass"

    def construct(self):
        head = title("Ենթահաջորդականություններ և Բոլցանո-Վայերշտրասի լեմմա")
        self.add(head)
        steps = (self.hook, self.subsequence, self.same_limit, self.partial_and_criterion, self.limsup, self.nested,
                 self.statement, self.proof, self.another, self.answer, self.closing_card)
        for i, step in enumerate(steps):
            step(head)
            if i < len(steps) - 1:      # the card stays on the last frame
                self.fade_all(keep=[head])

    def panel(self, mob, y, width=2.7):
        """A readout or label in the right-hand panel, never wider than the panel (no right-edge overflow)."""
        return fit(mob, width).move_to([PANEL_X, y, 0])

    def sin_axes(self, head):
        ax = Axes(x_range=[0, SIN_N + 1, 10], y_range=[-1.3, 1.3, 0.5], x_length=8.8, y_length=4.3, tips=False,
                  axis_config={"color": MUTED, "include_ticks": False})
        ax.next_to(head, DOWN, buff=0.45).set_x(-0.6)          # room on the left for the nested brackets
        deco = VGroup(*[tex(str(n), 24, MUTED).next_to(ax.c2p(n, -1.3), DOWN, buff=0.12) for n in (1, 10, 20, 30, 40, 50, 60)],
                      *[tex(t, 24, MUTED).next_to(ax.c2p(0, v), LEFT, buff=0.15) for t, v in (("-1", -1), ("0", 0), ("1", 1))],
                      tex("n", 30, MUTED).next_to(ax.x_axis.get_end(), RIGHT, buff=0.12),
                      tex(r"\sin n", 30, MUTED).next_to(ax.y_axis.get_end(), RIGHT, buff=0.12))
        pts = VGroup(*[Dot(ax.c2p(k, math.sin(k)), radius=0.05, color=BLUE) for k in range(1, SIN_N + 1)])
        return ax, deco, pts

    def hband(self, ax, a, b, x1, color=ORANGE, opacity=0.2):
        """A horizontal strip a <= y <= b across the plot (x from 0 to x1)."""
        lo, hi = ax.c2p(0, a), ax.c2p(x1, b)
        return VGroup(Rectangle(width=hi[0] - lo[0], height=hi[1] - lo[1], stroke_width=0, fill_color=color,
                                fill_opacity=opacity).move_to((lo + hi) / 2),
                      *[DashedLine(ax.c2p(0, v), ax.c2p(x1, v), color=color, stroke_width=2.5, dash_length=0.1) for v in (a, b)])

    def ring(self, ax, k, y, color=ORANGE):
        return Circle(radius=0.15, color=color, stroke_width=4).move_to(ax.c2p(k, y))

    # beat 1: sin n wanders and has no limit; can we pick a convergent part?
    def hook(self, head):
        self.beat("hook")
        ax, deco, pts = self.sin_axes(head)
        self.until_phrase("Սա էն-ի սինուսի հաջորդականությունն է")
        self.play(Create(ax), FadeIn(deco), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.05), run_time=2.2)
        path = VMobject(stroke_color=MUTED, stroke_width=1.2, stroke_opacity=0.6)
        path.set_points_as_corners([ax.c2p(k, math.sin(k)) for k in range(1, SIN_N + 1)])
        self.until_phrase("ամբողջ ժամանակ թափառում են")
        self.play(Create(path), run_time=2.0)
        nolim = self.panel(VGroup(label("սահմանը", 26, RED), label("գոյություն չունի", 26, RED)).arrange(DOWN, buff=0.1), 1.4)
        self.until_phrase("նրա սահմանը գոյություն չունի")
        self.play(FadeIn(nolim), run_time=0.6)
        self.play(Wiggle(nolim, scale_value=1.2), run_time=0.9)
        picks = [nk for _, _, nk in halving(7)]
        rings = VGroup(*[self.ring(ax, k, math.sin(k)) for k in picks])
        self.until_phrase("Բայց կարո՞ղ ենք նրա անդամներից ընտրել մի մաս")
        self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.3), run_time=1.8)
        bw = self.panel(VGroup(label("Բոլցանո-Վայերշտրաս՝", 26, ORANGE), label("այո", 30, ORANGE)).arrange(DOWN, buff=0.1), -0.6)
        self.until_phrase("Բոլցանո-Վայերշտրասի լեմման ասում է")
        self.play(FadeIn(bw), run_time=0.6)
        self.play(Wiggle(bw, scale_value=1.2), run_time=0.9)
        self.finish_beat()

    # beat 2: a subsequence: odd indices, order kept, some terms skipped
    def subsequence(self, head):
        self.beat("subsequence")
        ax, deco, names = self.seq_axes(head, [-2.2, 2.2, 0.5], (-2, -1, 1, 2))
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        pts = self.dots(ax, osc)
        name = tex(r"x_n=(-1)^{n+1}\left(1+\frac1n\right)", 30, BLUE).move_to([PANEL_X, 2.2, 0])
        fit(name, 3.0)
        self.play(Create(ax), FadeIn(deco), FadeIn(zero), FadeIn(names), FadeIn(name), run_time=0.9)
        self.until_phrase("Հաջորդականությունից ընտրենք անդամներ աճող համարներով")
        self.play(LaggedStart(*[FadeIn(d) for d in pts], lag_ratio=0.04), run_time=1.6)
        odd = VGroup(*[Dot(ax.c2p(k, osc(k)), radius=0.07, color=ORANGE) for k in range(1, NMAX + 1, 2)])
        dim = VGroup(*[Dot(ax.c2p(k, osc(k)), radius=0.045, color=MUTED) for k in range(2, NMAX + 1, 2)])
        idx = VGroup(*[tex(f"n_{i}={k}", 24, ORANGE).next_to(ax.c2p(k, osc(k)), UP, buff=0.15) for i, k in ((1, 1), (2, 3), (3, 5))])
        self.until_phrase("օրինակ՝ միայն կենտ համարներով անդամները")
        self.play(FadeOut(pts), FadeIn(dim), FadeIn(odd), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(t) for t in idx], lag_ratio=0.4), run_time=1.2)
        defn = self.panel(MathTex(r"y_k=x_{n_k},\quad n_1<n_2<\dots", font_size=34, color=ORANGE), 1.2)
        word = self.panel(label("ենթահաջորդականություն", 24, ORANGE), 0.55)
        self.until_phrase("Ստացվածը կոչվում է ենթահաջորդականություն")
        self.play(FadeIn(defn), FadeIn(word), run_time=0.7)
        self.play(Wiggle(word, scale_value=1.2), run_time=0.9)
        hops = VGroup(*[CurvedArrow(ax.c2p(k, osc(k)) + UP * 0.12, ax.c2p(k + 2, osc(k + 2)) + UP * 0.12, color=ORANGE,
                                    stroke_width=3, tip_length=0.12, angle=-1.2) for k in (1, 3, 5, 7)])
        self.until_phrase("Համարների կարգը պահպանվում է")
        self.play(LaggedStart(*[Create(h) for h in hops], lag_ratio=0.3), run_time=1.4)
        self.finish_beat()

    # beat 3: a convergent sequence: every subsequence has the same limit
    def same_limit(self, head):
        self.beat("same_limit")
        ax, deco, names = self.seq_axes(head, [-0.35, 1.05, 0.25], (0.25, 0.5, 0.75, 1.0))
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        self.until_phrase("Եթե հաջորդականությունը ձգտում է ա-ին")
        judged = self.dots(ax, lambda k: 1 / k, 0, 0.1, 10)
        b = self.band(ax, 0, 0.1)
        mk = self.n_marker(ax, 10, -0.35, 1.05)
        name = tex(r"x_n=\frac1n\to0", 34, BLUE).move_to([PANEL_X, 2.2, 0])
        self.play(Create(ax), FadeIn(deco), FadeIn(zero), FadeIn(names), FadeIn(b), FadeIn(mk), FadeIn(judged),
                  FadeIn(name), run_time=1.2)
        sub = VGroup(*[Circle(radius=0.13, color=ORANGE, stroke_width=4).move_to(ax.c2p(k, 1 / k)) for k in range(3, NMAX + 1, 3)])
        sub_lab = MathTex(r"x_{3k}=\frac{1}{3k}\to0", font_size=32, color=ORANGE).move_to([PANEL_X, 1.2, 0])
        self.until_phrase("ցանկացած ենթահաջորդականություն նույնպես ձգտում է ա-ին")
        self.play(LaggedStart(*[Create(s) for s in sub], lag_ratio=0.08), FadeIn(sub_lab), run_time=1.6)
        outside = VGroup(*[Circle(radius=0.16, color=RED, stroke_width=4).move_to(ax.c2p(k, 1 / k)) for k in range(1, 11)])
        self.until_phrase("Շերտից դուրս վերջավոր քանակով անդամներ են")
        self.play(Create(outside), run_time=0.9)
        self.play(Wiggle(outside, scale_value=1.15), run_time=0.9)
        self.finish_beat()

    # beats 4-6: partial limits 1 and -1; the criterion; the construction with radii 1, 1/2, 1/3, ...
    def partial_and_criterion(self, head):
        self.beat("partial")
        ax, deco, names = self.seq_axes(head, [-2.2, 2.2, 0.5], (-2, -1, 1, 2))
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        pts = self.dots(ax, osc)
        self.until_phrase("նրա ենթահաջորդականությունները կարող են տարբեր թվերի ձգտել")
        self.play(Create(ax), FadeIn(deco), FadeIn(zero), FadeIn(names), FadeIn(pts), run_time=1.1)
        odd = VGroup(*[Dot(ax.c2p(k, osc(k)), radius=0.065, color=ORANGE) for k in range(1, NMAX + 1, 2)])
        even = VGroup(*[Dot(ax.c2p(k, osc(k)), radius=0.065, color=INK) for k in range(2, NMAX + 1, 2)])
        l1 = VGroup(DashedLine(ax.c2p(0, 1), ax.c2p(NMAX + 1, 1), color=ORANGE, stroke_width=3, dash_length=0.1),
                    tex("1", 30, ORANGE).next_to(ax.c2p(NMAX + 1, 1), RIGHT, buff=0.1))
        lm1 = VGroup(DashedLine(ax.c2p(0, -1), ax.c2p(NMAX + 1, -1), color=INK, stroke_width=3, dash_length=0.1),
                     tex("-1", 30, INK).next_to(ax.c2p(NMAX + 1, -1), RIGHT, buff=0.1))
        self.until_phrase("կենտ համարներով անդամները ձգտում են մեկի")
        self.play(FadeOut(pts), FadeIn(odd), Create(l1), run_time=0.9)
        self.add(VGroup(*[Dot(ax.c2p(k, osc(k)), radius=0.045, color=MUTED) for k in range(2, NMAX + 1, 2)]))
        self.until_phrase("իսկ զույգերը՝ մինուս մեկի")
        self.play(FadeIn(even), Create(lm1), run_time=0.9)
        word = self.panel(label("մասնակի սահման", 28, ORANGE), 1.9)
        self.until_phrase("Ենթահաջորդականության սահմանը կոչվում է մասնակի սահման")
        self.play(FadeIn(word), run_time=0.6)
        self.play(Wiggle(word, scale_value=1.2), run_time=0.9)
        both = MathTex(r"1,\ \ -1", font_size=40, color=INK).next_to(word, DOWN, buff=0.3)
        self.until_phrase("Այստեղ մասնակի սահմանները երկուսն են")
        self.play(FadeIn(both), Indicate(VGroup(l1, lm1), scale_factor=1.05), run_time=0.9)
        self.finish_beat()

        # beat 5: a is a partial limit <=> every neighbourhood of a holds infinitely many terms
        self.beat("criterion")
        crit = VGroup(label("a-ն մասնակի սահման է", 26, INK), MathTex(r"\iff", font_size=34, color=INK),
                      VGroup(label("a-ի ցանկացած շրջակայքում՝", 26, INK), label("անվերջ թվով անդամներ", 26, INK)
                             ).arrange(DOWN, buff=0.08)).arrange(DOWN, buff=0.12)
        self.panel(crit, 0.0)
        self.until_phrase("Ա թիվը մասնակի սահման է այն և միայն այն դեպքում")
        self.play(FadeOut(both), FadeIn(crit[:2]), run_time=0.7)
        self.until_phrase("ցանկացած շրջակայք պարունակում է հաջորդականության անվերջ թվով անդամներ")
        nb = self.hband(ax, 0.8, 1.2, NMAX + 1)
        nb0 = self.hband(ax, -0.25, 0.25, NMAX + 1, color=MUTED, opacity=0.15)
        empty = tex(r"0\ ?", 28, MUTED).next_to(ax.c2p(NMAX + 1, 0), RIGHT, buff=0.1)
        self.play(FadeIn(crit[2]), FadeIn(nb), run_time=0.8)
        inside = VGroup(*[Circle(radius=0.12, color=ORANGE, stroke_width=3).move_to(ax.c2p(k, osc(k)))
                          for k in range(1, NMAX + 1, 2) if abs(osc(k) - 1) < 0.2])
        self.play(LaggedStart(*[Create(c) for c in inside], lag_ratio=0.05), run_time=1.2)
        self.play(FadeIn(nb0), FadeIn(empty), run_time=0.7)          # around 0: no terms at all, not a partial limit
        self.finish_beat()

        # beat 6: the construction: radius 1, 1/2, 1/3, ... around 1, each pick with a larger index
        self.beat("construct")
        self.play(FadeOut(nb), FadeOut(nb0), FadeOut(empty), FadeOut(inside), FadeOut(crit), run_time=0.5)
        picks, last = [], 0
        for k in range(1, 6):
            nk = next(n for n in range(last + 1, NMAX + 1) if abs(osc(n) - 1) < 1 / k)
            picks.append((k, nk))
            last = nk
        r = ValueTracker(1.0)
        band = always_redraw(lambda: self.hband(ax, 1 - r.get_value(), 1 + r.get_value(), NMAX + 1))
        r_read = always_redraw(lambda: MathTex(rf"r={dec(r.get_value())}", font_size=32, color=ORANGE).move_to([PANEL_X, 0.6, 0]))
        made = VGroup()
        phrases = {1: "Առաջին քայլում ա-ի մեկ շառավղով շրջակայքից", 2: "Երկրորդ քայլում՝ կես շառավղով շրջակայքից",
                   3: "հետո՝ մեկ երրորդ շառավղով"}
        for k, nk in picks:
            if k in phrases:
                self.until_phrase(phrases[k])
            if k == 1:
                self.play(FadeIn(band), FadeIn(r_read), run_time=0.7)
            else:
                self.play(r.animate.set_value(1 / k), run_time=0.8)
            mark = VGroup(self.ring(ax, nk, osc(nk)), tex(f"n_{k}={nk}", 24, ORANGE).next_to(ax.c2p(nk, osc(nk)), UP, buff=0.2))
            self.play(Create(mark[0]), FadeIn(mark[1]), run_time=0.6)
            made.add(mark)
        self.until_phrase("ավելի մեծ համարով անդամ միշտ գտնվում է")
        self.play(Wiggle(VGroup(*[m[1] for m in made]), scale_value=1.2), run_time=1.0)
        path = VMobject(stroke_color=ORANGE, stroke_width=3)
        path.set_points_as_corners([ax.c2p(nk, osc(nk)) for _, nk in picks])
        self.until_phrase("Ընտրված անդամները ձգտում են ա-ին")
        self.play(Create(path), run_time=1.0)
        self.finish_beat()

    # beat 7: the largest and smallest partial limits; if equal, the limit exists
    def limsup(self, head):
        self.beat("limsup")
        ax, deco, names = self.seq_axes(head, [-2.2, 2.2, 0.5], (-2, -1, 1, 2))
        zero = tex("0", 24, MUTED).next_to(ax.c2p(0, 0), LEFT, buff=0.15)
        pts = self.dots(ax, osc)
        self.play(Create(ax), FadeIn(deco), FadeIn(zero), FadeIn(names), FadeIn(pts), run_time=1.0)
        sup = VGroup(Line(ax.c2p(0, 1), ax.c2p(NMAX + 1, 1), color=ORANGE, stroke_width=4),
                     MathTex(r"\overline{\lim}\,x_n=1", font_size=32, color=ORANGE).move_to([PANEL_X, 1.6, 0]))
        inf = VGroup(Line(ax.c2p(0, -1), ax.c2p(NMAX + 1, -1), color=BLUE, stroke_width=4),
                     MathTex(r"\underline{\lim}\,x_n=-1", font_size=32, color=BLUE).move_to([PANEL_X, 0.9, 0]))
        self.until_phrase("Մասնակի սահմաններից ամենամեծը կոչվում է վերին սահման")
        self.play(Create(sup[0]), FadeIn(sup[1]), run_time=0.8)
        self.play(FadeIn(label("վերին սահման", 24, ORANGE).next_to(sup[1], DOWN, buff=0.1)), run_time=0.5)
        self.until_phrase("ամենափոքրը՝ ստորին սահման")
        self.play(Create(inf[0]), FadeIn(inf[1]), run_time=0.8)
        self.play(FadeIn(label("ստորին սահման", 24, BLUE).next_to(inf[1], DOWN, buff=0.1)), run_time=0.5)
        exists = self.panel(label("միշտ գոյություն ունեն", 26, INK), -0.3)
        self.until_phrase("Գիրքն ապացուցում է, որ դրանք գոյություն ունեն")
        self.play(FadeIn(exists), run_time=0.6)
        eq = MathTex(r"\underline{\lim}\,x_n=\overline{\lim}\,x_n=a\ \Rightarrow\ x_n\to a", font_size=36, color=INK)
        eq.next_to(ax, DOWN, buff=0.5).set_x(-1.0)
        self.until_phrase("Իսկ եթե վերին և ստորին սահմանները հավասար են")
        self.play(FadeIn(eq), run_time=0.8)
        self.play(Circumscribe(eq, color=INK, buff=0.12, stroke_width=3), run_time=1.0)
        self.finish_beat()

    # beat 8: nested intervals with lengths -> 0 share exactly one point
    def nested(self, head):
        self.beat("nested")
        nl = NumberLine(x_range=[-1, 1, 0.5], length=11, color=MUTED, include_ticks=False).move_to([0, 0.3, 0])
        c = 0.3
        ivs = [(-0.9, 0.95), (-0.4, 0.8), (0.05, 0.6), (0.18, 0.45), (0.25, 0.36), (0.28, 0.32)]
        bars = VGroup(*[VGroup(Line(nl.n2p(a) + UP * 0.32 * (i + 1), nl.n2p(b) + UP * 0.32 * (i + 1), color=ORANGE,
                                    stroke_width=6),
                               *[Line(nl.n2p(v) + UP * (0.32 * (i + 1) - 0.1), nl.n2p(v) + UP * (0.32 * (i + 1) + 0.1),
                                      color=ORANGE, stroke_width=4) for v in (a, b)])
                        for i, (a, b) in enumerate(ivs)])
        self.play(Create(nl), FadeIn(bars[0]), run_time=0.8)          # the first segment from the first words
        self.until_phrase("ներդրված հատվածների լեմման")
        for bar in bars[1:]:
            self.play(FadeIn(bar), run_time=0.45)
        self.until_phrase("Եթե ամեն հատված պարունակվում է նախորդի մեջ")
        self.play(Indicate(bars, color=ORANGE, scale_factor=1.03), run_time=1.0)
        lens = MathTex(r"b_n-a_n\to0", font_size=36, color=INK).move_to([0, -1.2, 0])
        self.until_phrase("երկարությունները ձգտում են զրոյի")
        self.play(FadeIn(lens), run_time=0.6)
        point = VGroup(Dot(nl.n2p(c), radius=0.09, color=RED), tex("c", 34, RED).next_to(nl.n2p(c), DOWN, buff=0.2),
                       DashedLine(nl.n2p(c), nl.n2p(c) + UP * 0.32 * len(ivs), color=RED, stroke_width=2, dash_length=0.06))
        self.until_phrase("ճիշտ մեկ կետ")
        self.play(FadeIn(point), run_time=0.7)
        self.play(Wiggle(point[:2], scale_value=1.5), run_time=0.9)
        self.finish_beat()

    # beat 9: the lemma
    def statement(self, head):
        self.beat("statement")
        body = VGroup(label("Թեորեմ 3.4 (Բոլցանո-Վայերշտրասի լեմմա)", 30, ORANGE),
                      label("Յուրաքանչյուր սահմանափակ հաջորդականություն", 32, INK),
                      label("պարունակում է զուգամետ ենթահաջորդականություն։", 32, INK)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body)).next_to(head, DOWN, buff=1.0)
        self.play(FadeIn(frame), FadeIn(body[0]), run_time=0.7)
        self.until_phrase("Յուրաքանչյուր սահմանափակ հաջորդականություն")
        self.play(FadeIn(body[1:]), run_time=0.9)
        self.play(Circumscribe(body[1:], color=ORANGE, buff=0.12, stroke_width=3), run_time=1.1)
        self.finish_beat()

    # beats 10-12: halving [-1, 1] on sin n; nested intervals closing on c = 1; a pick in each, indices increasing
    def proof(self, head):
        self.beat("halve")
        ax, deco, pts = self.sin_axes(head)
        self.play(Create(ax), FadeIn(deco), FadeIn(pts), run_time=1.0)
        steps = halving(7)
        x_br = ax.c2p(0, 0)[0] - 0.6                  # nested brackets left of the y-axis labels

        def bracket(a, b, i):
            x = x_br - 0.1 * i
            return VGroup(Line([x, ax.c2p(0, a)[1], 0], [x, ax.c2p(0, b)[1], 0], color=ORANGE, stroke_width=4),
                          *[Line([x, ax.c2p(0, v)[1], 0], [x + 0.08, ax.c2p(0, v)[1], 0], color=ORANGE, stroke_width=3)
                            for v in (a, b)])

        whole = self.hband(ax, -1, 1, SIN_N + 1)
        self.until_phrase("բոլոր անդամները մինուս մեկից մինչև մեկ հատվածում են")
        self.play(FadeIn(whole), FadeIn(bracket(-1, 1, 0)), run_time=0.8)
        mid = DashedLine(ax.c2p(0, 0), ax.c2p(SIN_N + 1, 0), color=INK, stroke_width=3, dash_length=0.12)
        self.until_phrase("Կիսենք այն")
        self.play(Create(mid), run_time=0.7)
        self.until_phrase("Կեսերից գոնե մեկը պարունակում է անվերջ թվով անդամներ")
        self.play(Indicate(VGroup(*[p for k, p in enumerate(pts, start=1) if math.sin(k) >= 0]), color=ORANGE,
                           scale_factor=1.3), run_time=1.2)
        a0, b0, n0 = steps[0]
        band = self.hband(ax, a0, b0, SIN_N + 1)
        picks = VGroup()
        self.until_phrase("Վերցնենք այդպիսի կեսը")
        self.play(Transform(whole, band), FadeOut(mid), FadeIn(bracket(a0, b0, 1)), run_time=0.9)
        # the picked indices go to a growing list in the panel: the picks cluster near the top of the plot, where
        # labels beside the rings collided (n_1 = 1 and n_2 = 2 are neighbours)
        def index_list(k):
            return self.panel(MathTex(r"n_k:\ " + ",\\ ".join(str(nk) for _, _, nk in steps[:k]), font_size=30, color=ORANGE),
                              -1.7)

        mark = VGroup(self.ring(ax, n0, math.sin(n0)))
        idx = index_list(1)
        self.play(Create(mark[0]), FadeIn(idx), run_time=0.6)
        picks.add(mark)
        self.finish_beat()

        self.beat("repeat")
        length = MathTex(rf"b_k-a_k=\frac{{2}}{{2^k}}", font_size=32, color=INK).move_to([PANEL_X, 1.5, 0])
        self.play(FadeIn(length), run_time=0.5)
        for i, (a, b, nk) in enumerate(steps[1:], start=2):
            self.play(Transform(whole, self.hband(ax, a, b, SIN_N + 1)), FadeIn(bracket(a, b, i)), run_time=0.7)
            mark = VGroup(self.ring(ax, nk, math.sin(nk)))
            new_idx = index_list(i)
            self.play(Create(mark[0]), Transform(idx, new_idx), run_time=0.45)
            picks.add(mark)
            if i == 3:
                self.until_phrase("որոնց երկարությունն ամեն անգամ կիսվում է")
                self.play(Indicate(length, color=ORANGE, scale_factor=1.2), run_time=0.8)
        c_mark = VGroup(Line(ax.c2p(0, 1), ax.c2p(SIN_N + 1, 1), color=RED, stroke_width=3),
                        tex("c=1", 30, RED).next_to(ax.c2p(SIN_N + 1, 1), RIGHT, buff=0.1))
        self.until_phrase("ճիշտ մեկ ընդհանուր կետ")
        self.play(Create(c_mark), run_time=0.8)
        self.play(Wiggle(c_mark[1], scale_value=1.5), run_time=0.9)
        self.finish_beat()

        self.beat("conclude")
        self.until_phrase("Ցե-ի ցանկացած շրջակայք պարունակում է մեր հատվածներից մեկը")
        nb = self.hband(ax, 0.9, 1.1, SIN_N + 1, color=RED, opacity=0.12)
        self.play(FadeIn(nb), run_time=0.7)
        part = self.panel(label("մասնակի սահման", 26, RED), -0.2)   # clear of the axis label "n" at y ~ 0.6
        self.until_phrase("Նախորդ թեորեմով ցե-ն մասնակի սահման է")
        self.play(FadeIn(part), run_time=0.6)
        path = VMobject(stroke_color=ORANGE, stroke_width=3)
        path.set_points_as_corners([ax.c2p(nk, math.sin(nk)) for _, _, nk in steps])
        self.until_phrase("ամեն հատվածից ընտրենք մի անդամ")
        self.play(Create(path), Indicate(VGroup(*[m[0] for m in picks]), color=ORANGE, scale_factor=1.3), run_time=1.4)
        sub = MathTex(r"x_{n_k}\to c", font_size=38, color=ORANGE).move_to([PANEL_X, -0.9, 0])
        self.play(FadeIn(sub), run_time=0.5)
        self.play(Wiggle(sub, scale_value=1.4), run_time=0.9)
        self.finish_beat()

    # beat 13: the book's shorter proof: the upper limit is finite and a partial limit
    def another(self, head):
        self.beat("another")
        f1 = MathTex(r"a\le x_n\le b\ \Rightarrow\ \overline{\lim}\,x_n\in[a,b]", font_size=42, color=INK).move_to([0, 1.4, 0])
        f2 = MathTex(r"\exists\ x_{n_k}\to\overline{\lim}\,x_n", font_size=42, color=ORANGE).move_to([0, 0.1, 0])
        self.until_phrase("Գիրքը տալիս է նաև ավելի կարճ ապացույց")
        self.play(FadeIn(label("Մեկ այլ ապացույց", 30, ORANGE).move_to([0, 2.5, 0])), run_time=0.6)
        self.until_phrase("Սահմանափակ հաջորդականության վերին սահմանը վերջավոր թիվ է")
        self.play(FadeIn(f1), run_time=0.8)
        self.until_phrase("ուրեմն դեպի այն ձգտող ենթահաջորդականություն գոյություն ունի")
        self.play(FadeIn(f2), run_time=0.8)
        self.play(Circumscribe(f2, color=ORANGE, buff=0.12, stroke_width=3), run_time=1.0)
        self.finish_beat()

    # beat 14: back to sin n: the picks approach 1; other halves give other partial limits (here 0)
    def answer(self, head):
        self.beat("answer")
        ax, deco, pts = self.sin_axes(head)
        steps = halving(7)
        self.play(Create(ax), FadeIn(deco), FadeIn(pts), run_time=1.0)
        rings = VGroup(*[self.ring(ax, nk, math.sin(nk)) for _, _, nk in steps])
        path = VMobject(stroke_color=ORANGE, stroke_width=3)
        path.set_points_as_corners([ax.c2p(nk, math.sin(nk)) for _, _, nk in steps])
        one = VGroup(DashedLine(ax.c2p(0, 1), ax.c2p(SIN_N + 1, 1), color=ORANGE, stroke_width=3, dash_length=0.1),
                     tex("1", 30, ORANGE).next_to(ax.c2p(SIN_N + 1, 1), RIGHT, buff=0.1))
        self.until_phrase("Կիսման մեթոդով գտանք ենթահաջորդականություն")
        self.play(Create(rings), Create(path), Create(one), run_time=1.4)
        alt = halving(5, prefer_upper=False)
        alt_rings = VGroup(*[self.ring(ax, nk, math.sin(nk), color=INK) for _, _, nk in alt if nk <= SIN_N])
        alt_path = VMobject(stroke_color=INK, stroke_width=3)
        alt_path.set_points_as_corners([ax.c2p(nk, math.sin(nk)) for _, _, nk in alt if nk <= SIN_N])
        zero = tex("0", 30, INK).next_to(ax.c2p(SIN_N + 1, 0), RIGHT, buff=0.1)
        self.until_phrase("Ուրիշ կեսեր ընտրելով՝ կստանայինք ուրիշ մասնակի սահման")
        self.play(Create(alt_rings), Create(alt_path), FadeIn(zero), run_time=1.4)
        always = self.panel(VGroup(label("զուգամետ", 26, ORANGE), label("ենթահաջորդականություն՝", 26, ORANGE),
                                   label("միշտ", 26, ORANGE)).arrange(DOWN, buff=0.08), -0.9)
        self.until_phrase("բայց զուգամետ ենթահաջորդականություն միշտ գոյություն ունի")
        self.play(FadeIn(always), run_time=0.6)
        self.play(Wiggle(always, scale_value=1.15), run_time=0.9)
        self.finish_beat()

    # beat 15: the takeaway card
    def closing_card(self, head):
        self.beat("closing")
        rows = [VGroup(label("սահմանափակ", 30), MathTex(r"\Rightarrow", font_size=36, color=INK),
                       label("զուգամետ ենթահաջորդականություն", 30, ORANGE)).arrange(RIGHT, buff=0.2),
                VGroup(MathTex(r"\overline{\lim}\,x_n,\ \underline{\lim}\,x_n", font_size=38, color=INK),
                       label("՝ ամենամեծ և ամենափոքր մասնակի սահմանները", 28)).arrange(RIGHT, buff=0.15)]
        src = label(SOURCE, 22, MUTED)
        body = VGroup(*rows, src).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        frame = RoundedRectangle(corner_radius=0.15, width=body.width + 0.8, height=body.height + 0.6,
                                 stroke_color=MUTED, stroke_width=2).move_to(body)
        fit(VGroup(frame, body)).next_to(head, DOWN, buff=0.9)
        self.play(FadeIn(frame), FadeIn(src), FadeIn(rows[0][0]), run_time=0.7)   # "սահմանափակ" from the first words
        self.until_phrase("բայց նրա անդամներից միշտ կարելի է ընտրել զուգամետ ենթահաջորդականություն")
        self.play(FadeIn(rows[0][1:]), run_time=0.7)
        self.play(Circumscribe(rows[0], color=ORANGE, buff=0.1, stroke_width=3), run_time=1.0)
        self.until_phrase("Իսկ մասնակի սահմաններից ամենամեծն ու ամենափոքրը")
        self.play(FadeIn(rows[1]), run_time=0.7)
        self.finish_beat()
        self.wait(3.0)
