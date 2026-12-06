"""Narrated video 2 of the discrete counting series (plan: discrete/videos/PLAN.md, DECISIONS #42): 6 as a sum of
three summands, ordered, zeros allowed (Practice 6 #9 of the site): the list as a triangle of 28 dots, boxes turning
into stars and bars, reading a row and zeros, the matching swept through all 28 bar placements (each dot lights
once), C(8,2) = 28 with the 21 and 56 slips, the general formula in the site's and the lecture's form, the row as a
lattice path, "at least one" two ways (10), identical versus different objects (3^6 = 729), unordered (3 kinds),
find-the-slip, and the final task: the 28 terms of (x+y+z)^6. One predict card plus the final one.

Steps (from animations/). No voice yet (owner, Q5): a silent draft.
    uv run python tools/non_essential/draft_narration.py narration/stars_bars.hy.json
    uv run python tools/non_essential/check_anchors.py scenes/stars_bars_narrated.py narration/stars_bars.hy.json
    NARRATION_DRAFT=1 uv run python tools/render_check.py scenes/stars_bars_narrated.py StarsBarsNarrated
Length follows the narration, about 9-10 min with the rings.
"""
import sys
from itertools import combinations, product
from math import comb
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Brace, Circle, Circumscribe, Create, FadeIn, FadeOut, FadeTransform, Indicate,
    LaggedStart, Line, RoundedRectangle, SurroundingRectangle, VGroup,
)

from _analysis import line  # noqa: E402
from _discrete import (  # noqa: E402
    BLUE, INK, MUTED, ORANGE, RED, DiscreteNarrated, DotTriangle, Grid, counts_to_row, fit, label, predict_card, right_mark, row_to_counts, slots, star_mob, star_row, takeaway_card, tex, title,
)
from narration import soft_wiggle  # noqa: E402

N, K = 6, 3
SOLS = [(a, b, N - a - b) for a in range(N + 1) for b in range(N + 1 - a)]
ROWS = ["".join("|" if i in bars else "*" for i in range(N + K - 1)) for bars in combinations(range(N + K - 1), K - 1)]
assert len(SOLS) == comb(8, 2) == 28 and sorted(row_to_counts(r) for r in ROWS) == sorted(SOLS)
assert comb(7, 2) == 21 and comb(8, 3) == 56 and comb(9, 3) == 84 and comb(5, 2) == 10 and 3 ** 6 == 729
assert comb(24, 4) == 10626
SPACING = 0.62
TRI_POS = [4.3, -0.2, 0]


def box(w=1.6, h=1.3, color=MUTED):
    """An open box: left wall, bottom, right wall (separate lines so the walls can turn into bars)."""
    left = Line([-w / 2, h, 0], [-w / 2, 0, 0], color=color, stroke_width=5)
    bottom = Line([-w / 2, 0, 0], [w / 2, 0, 0], color=color, stroke_width=5)
    right = Line([w / 2, 0, 0], [w / 2, h, 0], color=color, stroke_width=5)
    return VGroup(left, bottom, right)


def stars_in(bx, n):
    g = VGroup(*[star_mob(r=0.17) for _ in range(n)])
    if n:
        g.arrange(RIGHT, buff=0.08)
        if g.width > bx.width - 0.2:
            g.arrange_in_grid(rows=2, buff=0.08)
        g.move_to(bx[1].get_center() + UP * (g.height / 2 + 0.12))
    return g


def counts_tex(c, size=36, color=INK):
    return tex(rf"({c[0]},{c[1]},{c[2]})", size, color)


class StarsBarsNarrated(DiscreteNarrated):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "stars_bars"

    def tri(self, side=3.6):
        t = DotTriangle(N, side=side, radius=0.075, color=BLUE).move_to(TRI_POS)
        corners = VGroup(counts_tex((6, 0, 0), 26, MUTED).next_to(t.corner(0), UP, buff=0.15),
                         counts_tex((0, 6, 0), 26, MUTED).next_to(t.corner(1), DOWN, buff=0.2),
                         counts_tex((0, 0, 6), 26, MUTED).next_to(t.corner(2), DOWN, buff=0.2))
        return t, corners

    def construct(self):
        self.head = title("Աստղեր և ձողիկներ՝ գումարելիների հաշվումը")
        self.add(self.head)
        self.hook()
        self.fade_all(keep=[self.head])
        self.convention()
        self.fade_all(keep=[self.head])
        self.listing()
        self.doesnt_scale()
        self.boxes_to_bars()
        self.read_row()
        self.both_ways()
        self.fade_all(keep=[self.head])
        self.count_rows()
        self.fade_all(keep=[self.head])
        self.general()
        self.fade_all(keep=[self.head])
        self.same_as_paths()
        self.fade_all(keep=[self.head])
        self.positive()
        self.fade_all(keep=[self.head])
        self.identical_matters()
        self.fade_all(keep=[self.head])
        self.unordered()
        self.fade_all(keep=[self.head])
        self.mistakes()
        self.fade_all(keep=[self.head])
        self.takeaway()
        self.fade_all(keep=[self.head])
        self.final_task()

    # beat hook: the sheet's sentence; six candies into three boxes; x1, x2, x3
    def hook(self):
        self.beat("hook")
        stmt = line("Հաշվեք", "$6$", "-ը երեք գումարելիի գումարի տեսքով ներկայացնելու", text_size=26, tex_size=32)
        stmt2 = label("տարբերակների քանակը։", 26)
        s = VGroup(stmt, stmt2).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([0, 2.35, 0])
        self.play(FadeIn(s), run_time=0.9)
        self.until_phrase("Դասախոսության մեջ նույն հարցը")
        lect = line("Դասախոսությունում՝", "$4=x_1+x_2$", text_size=24, tex_size=32, color=MUTED).next_to(s, DOWN, buff=0.3)
        self.play(FadeIn(lect), run_time=0.7)
        self.until_phrase("Պատկերացնենք այսպես")
        boxes = VGroup(*[box() for _ in range(3)]).arrange(RIGHT, buff=0.8).move_to([0, -1.0, 0])
        stars = VGroup(*[star_mob(r=0.17) for _ in range(6)]).arrange(RIGHT, buff=0.12).move_to([0, 0.75, 0])
        self.play(FadeIn(boxes), LaggedStart(*[FadeIn(st, scale=0.5) for st in stars], lag_ratio=0.15), run_time=1.4)
        targets = [stars_in(boxes[i], n) for i, n in enumerate((2, 1, 3))]
        order = [targets[0][0], targets[0][1], targets[1][0], targets[2][0], targets[2][1], targets[2][2]]
        self.play(*[st.animate.move_to(tg) for st, tg in zip(stars, order)], run_time=1.6)
        self.until_phrase("Առաջին երեխայի կոնֆետների թիվը")
        names = VGroup(*[tex(f"x_{i + 1}", 36, BLUE).next_to(boxes[i], DOWN, buff=0.2) for i in range(3)])
        for nm in names:
            self.play(FadeIn(nm, shift=UP * 0.1), run_time=0.5)
        eq = tex(r"x_1+x_2+x_3=6", 42).next_to(boxes, DOWN, buff=0.9)
        self.play(FadeIn(eq), run_time=0.7)
        self.finish_beat()

    # beat convention: order matters, zeros allowed; the lecture's 4 = x1 + x2 in five ways
    def convention(self):
        self.beat("convention")
        self.until_phrase("Գումարելիների կարգը կարևոր է")
        r1 = tex(r"1+2+3\ \neq\ 3+2+1", 44).move_to([-3.0, 2.1, 0])
        self.play(FadeIn(r1), run_time=0.8)
        # the two orders as boxes, so "the children differ" is seen (the draft held r1 alone for 12 s)
        pics = VGroup()
        for counts in ((1, 2, 3), (3, 2, 1)):
            bx = VGroup(*[box(w=1.0, h=0.9) for _ in range(3)]).arrange(RIGHT, buff=0.25)
            st = VGroup(*[stars_in(b, n) for b, n in zip(bx, counts)])
            nm = VGroup(*[tex(f"x_{i + 1}", 28, BLUE).next_to(b, DOWN, buff=0.12) for i, b in enumerate(bx)])
            pics.add(VGroup(bx, st, nm))
        pics.arrange(RIGHT, buff=0.7).next_to(r1, DOWN, buff=0.45)
        self.until_phrase("որովհետև երեխաները տարբեր են")
        self.play(FadeIn(pics[0]), run_time=0.7)
        self.play(FadeIn(pics[1]), run_time=0.7)
        self.until_phrase("Իսկ զրոն թույլատրելի է")
        r2 = tex(r"6+0+0\ \checkmark", 44, BLUE).next_to(pics, DOWN, buff=0.45)
        self.play(FadeIn(r2), run_time=0.7)
        self.until_phrase("Դասախոսության օրինակում")
        hd = tex(r"4=x_1+x_2", 40, MUTED).move_to([4.2, 2.1, 0])
        ways = VGroup(*[tex(f"{a}+{4 - a}", 40) for a in (4, 3, 2, 1, 0)]).arrange(DOWN, buff=0.22).next_to(hd, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.5)
        # each way appears as the voice reads it
        self.until_phrase("չորս գումարած զրո")
        self.play(FadeIn(ways[0], shift=LEFT * 0.2), run_time=0.5)
        self.until_phrase("երեք գումարած մեկ")
        self.play(FadeIn(ways[1], shift=LEFT * 0.2), run_time=0.5)
        self.until_phrase("երկու գումարած երկու")
        self.play(FadeIn(ways[2], shift=LEFT * 0.2), run_time=0.5)
        self.until_phrase("մեկ գումարած երեք")
        self.play(FadeIn(ways[3], shift=LEFT * 0.2), run_time=0.5)
        self.until_phrase("զրո գումարած չորս")
        self.play(FadeIn(ways[4], shift=LEFT * 0.2), run_time=0.5)
        five = tex(r"5", 48, BLUE).next_to(ways, RIGHT, buff=0.5)
        self.play(FadeIn(five), run_time=0.5)
        self.finish_beat()

    # beat list: by hand, sorted by x1: 7 + 6 + ... + 1 = 28, the dots form a triangle
    def listing(self):
        self.beat("list")
        t, corners = self.tri()
        self.t, self.corners = t, corners
        rowsx = {a: VGroup(*[t.dot(y) for y in SOLS if y[0] == a]) for a in range(7)}
        tbl = VGroup(*[tex(rf"x_1={a}:\ \ {7 - a}", 34) for a in range(7)]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        tbl.move_to([-3.6, -0.3, 0])
        self.until_phrase("Եթե իքս մեկը զրո է")
        self.play(FadeIn(tbl[0]), LaggedStart(*[FadeIn(d, scale=1.5) for d in rowsx[0]], lag_ratio=0.12), run_time=1.6)
        self.until_phrase("Եթե իքս մեկը մեկ է")
        self.play(FadeIn(tbl[1]), LaggedStart(*[FadeIn(d, scale=1.5) for d in rowsx[1]], lag_ratio=0.12), run_time=1.3)
        self.until_phrase("Այսպես շարունակելով")
        for a in range(2, 7):
            self.play(FadeIn(tbl[a]), FadeIn(rowsx[a]), run_time=0.55)
        self.until_phrase("Ընդամենը քսանութ")
        tot = tex(r"7+6+5+4+3+2+1=28", 36, BLUE).next_to(tbl, DOWN, buff=0.4)
        self.play(FadeIn(tot), run_time=0.7)
        self.until_phrase("Յուրաքանչյուր լուծում էկրանին կետ է")
        self.play(FadeIn(corners), Circumscribe(t.dots, color=BLUE, buff=0.15, stroke_width=3), run_time=1.4)
        self.finish_beat()
        self.tbl, self.tot = tbl, tot

    # beat doesnt_scale: 20 into 5 summands has 10626 lines
    def doesnt_scale(self):
        self.beat("doesnt_scale")
        self.play(FadeOut(self.tbl), FadeOut(self.tot), run_time=0.5)
        self.until_phrase("Բայց եթե քսանը")
        eq = tex(r"x_1+x_2+x_3+x_4+x_5=20", 38).move_to([-3.3, 2.0, 0])
        sols = [s for s in product(range(21), repeat=4) if sum(s) <= 20][:12]
        lines = VGroup(*[tex(rf"({a},{b},{c},{d},{20 - a - b - c - d})", 30, MUTED) for a, b, c, d in sols])
        lines.arrange(DOWN, buff=0.12).next_to(eq, DOWN, buff=0.35)
        self.play(FadeIn(eq), LaggedStart(*[FadeIn(x) for x in lines], lag_ratio=0.15), run_time=2.0)
        big = tex(r"10\,626", 60, ORANGE).next_to(lines, RIGHT, buff=0.6)
        self.play(FadeIn(big, scale=1.3), lines.animate.set_opacity(0.3), run_time=0.8)
        self.until_phrase("Պետք է հնարք")
        self.play(soft_wiggle(big, 1.3), run_time=0.9)
        self.finish_beat()
        self.play(FadeOut(VGroup(eq, lines, big)), run_time=0.5)

    # beat boxes_to_bars: boxes side by side, inner walls become bars: **|*|***
    def boxes_to_bars(self):
        self.beat("boxes_to_bars")
        boxes = VGroup(*[box(w=1.4) for _ in range(3)]).arrange(RIGHT, buff=0.7).move_to([-2.6, -0.4, 0])
        stars = VGroup(*[stars_in(boxes[i], n) for i, n in enumerate((2, 1, 3))])
        self.play(FadeIn(boxes), FadeIn(stars), run_time=0.8)
        self.until_phrase("Երեք տուփը դնենք կողք կողքի")
        self.play(boxes[0].animate.shift(RIGHT * 0.7), stars[0].animate.shift(RIGHT * 0.7),
                  boxes[2].animate.shift(LEFT * 0.7), stars[2].animate.shift(LEFT * 0.7), run_time=1.0)
        self.until_phrase("Իրականում կարևոր են միայն")
        inner = VGroup(boxes[0][2], boxes[1][0], boxes[1][2], boxes[2][0])
        self.play(inner.animate.set_color(ORANGE), run_time=0.6)
        self.play(Indicate(inner, color=ORANGE, scale_factor=1.1), run_time=0.9)
        self.until_phrase("Արտաքին պատերը հանենք")
        outer = VGroup(boxes[0][0], boxes[2][2], boxes[0][1], boxes[1][1], boxes[2][1], boxes[1][0], boxes[2][0])
        self.play(FadeOut(outer), run_time=0.9)
        self.until_phrase("Մնում է վեց աստղից")
        row = star_row(counts_to_row((2, 1, 3)), SPACING).move_to([-2.6, -0.3, 0])
        st_flat = [s for grp in stars for s in grp]
        targets = [m for m, ch in zip(row, "**|*|***") if ch == "*"]
        bars = [m for m, ch in zip(row, "**|*|***") if ch == "|"]
        self.play(*[FadeTransform(a, b) for a, b in zip(st_flat, targets)],
                  FadeTransform(boxes[0][2], bars[0]), FadeTransform(boxes[1][2], bars[1]), run_time=1.4)
        self.until_phrase("Օրինակ՝ երկու աստղ")
        groups = [VGroup(row[0], row[1]), VGroup(row[3]), VGroup(row[5], row[6], row[7])]
        braces = VGroup(*[Brace(gp, DOWN, buff=0.15, color=MUTED) for gp in groups])
        nums = VGroup(*[tex(str(n), 34, BLUE).next_to(b, DOWN, buff=0.1) for n, b in zip((2, 1, 3), braces)])
        self.play(LaggedStart(*[FadeIn(VGroup(b, n)) for b, n in zip(braces, nums)], lag_ratio=0.4), run_time=1.5)
        self.until_phrase("Այս շարքը նշանակում է")
        res = line("$(x_1,x_2,x_3)=$", "$(2,1,3)$", text_size=26, tex_size=40).next_to(nums, DOWN, buff=0.45)
        self.play(FadeIn(res), Indicate(self.t.dot((2, 1, 3)), color=ORANGE, scale_factor=2.0), run_time=1.0)
        self.finish_beat()
        self.row, self.braces, self.bnums, self.res = row, braces, nums, res

    # beat read_row: before the first bar x1, between x2, after x3; zeros: |******| and ******||
    def read_row(self):
        self.beat("read_row")
        row = self.row
        self.play(FadeOut(self.res), run_time=0.4)
        hl = SurroundingRectangle(VGroup(row[0], row[1]), color=BLUE, buff=0.12, corner_radius=0.08)
        lab = tex("x_1", 34, BLUE).next_to(hl, UP, buff=0.12)
        self.until_phrase("Առաջին ձողիկից առաջ եղած աստղերը")
        self.play(Create(hl), FadeIn(lab), run_time=0.6)
        self.until_phrase("ձողիկների միջև եղածները")
        hl2 = SurroundingRectangle(row[3], color=BLUE, buff=0.12, corner_radius=0.08)
        lab2 = tex("x_2", 34, BLUE).next_to(hl2, UP, buff=0.12)
        self.play(FadeTransform(hl, hl2), FadeTransform(lab, lab2), run_time=0.6)
        self.until_phrase("երկրորդ ձողիկից հետո եկածները")
        hl3 = SurroundingRectangle(VGroup(row[5], row[6], row[7]), color=BLUE, buff=0.12, corner_radius=0.08)
        lab3 = tex("x_3", 34, BLUE).next_to(hl3, UP, buff=0.12)
        self.play(FadeTransform(hl2, hl3), FadeTransform(lab2, lab3), run_time=0.6)
        self.until_phrase("Իսկ զրո՞ն")
        self.play(FadeOut(hl3), FadeOut(lab3), FadeOut(self.braces), FadeOut(self.bnums), run_time=0.5)
        self.until_phrase("Զրոն երկու կողք կողքի ձողիկ է")
        rule = label("զրո՝ կողք կողքի ձողիկներ կամ ձողիկ ծայրում", 26, ORANGE).next_to(row, DOWN, buff=0.45)
        self.play(FadeIn(rule), run_time=0.7)
        self.until_phrase("Օրինակ՝ ձողիկ, վեց աստղ, ձողիկ")
        z1 = star_row(counts_to_row((0, 6, 0)), SPACING).next_to(rule, DOWN, buff=0.5).align_to(row, LEFT)
        z1t = counts_tex((0, 6, 0), 34, BLUE).next_to(z1, RIGHT, buff=0.5)
        self.play(FadeIn(z1), FadeIn(z1t), Indicate(self.t.dot((0, 6, 0)), color=ORANGE, scale_factor=2.0), run_time=1.0)
        self.until_phrase("իսկ վեց աստղ և երկու ձողիկ վերջում")
        z2 = star_row(counts_to_row((6, 0, 0)), SPACING).next_to(z1, DOWN, buff=0.6)
        z2t = counts_tex((6, 0, 0), 34, BLUE).next_to(z2, RIGHT, buff=0.5)
        self.play(FadeIn(z2), FadeIn(z2t), Indicate(self.t.dot((6, 0, 0)), color=ORANGE, scale_factor=2.0), run_time=1.0)
        self.finish_beat()
        self.play(FadeOut(VGroup(rule, z1, z1t, z2, z2t)), run_time=0.4)

    # beat both_ways: solution -> row; then the bars sweep all 28 placements, each lighting one dot
    def both_ways(self):
        self.beat("both_ways")
        row, t = self.row, self.t
        self.play(t.dots.animate.set_color(MUTED).set_opacity(0.5), run_time=0.6)
        self.until_phrase("Գրում ենք իքս մեկ հատ աստղ")
        target = (1, 3, 2)
        tt = counts_tex(target, 40, INK).move_to([-2.6, 1.6, 0])
        built = star_row(counts_to_row(target), SPACING).move_to([-2.6, 0.7, 0])
        self.play(FadeIn(tt), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.15) for m in built], lag_ratio=0.25), run_time=2.2)
        self.until_phrase("Համոզվենք աչքով")
        self.play(FadeOut(tt), FadeOut(built), run_time=0.4)
        cur = row
        readout = counts_tex(row_to_counts(ROWS[0]), 40, BLUE).move_to([-2.6, 1.2, 0])
        self.play(FadeIn(readout), run_time=0.3)
        self.until_phrase("Ձողիկները հերթով կանցնեն")
        for r in ROWS:
            new = star_row(r, SPACING).move_to(cur)
            c = row_to_counts(r)
            nr = counts_tex(c, 40, BLUE).move_to(readout)
            d = t.dot(c)
            self.play(FadeOut(cur), FadeIn(new), FadeTransform(readout, nr, stretch=False),
                      d.animate.set_color(BLUE).set_opacity(1).scale(1.25), run_time=0.32)
            cur, readout = new, nr
        self.until_phrase("Ոչ մի կետ չի վառվում երկու անգամ")
        self.play(Circumscribe(t.dots, color=BLUE, buff=0.15, stroke_width=3), run_time=1.2)
        self.finish_beat()

    # beats count_rows_ask / count_rows_answer: 28 = C(8,2); 21 misses the 7 rows with the bars together; 56
    def count_rows(self):
        self.beat("count_rows_ask")
        q = label("Քանի՞ շարք՝ վեց աստղից և երկու ձողիկից", 26)
        card, rows = predict_card(q, [tex("21", 36), tex("28", 36), tex("56", 36)])
        card.move_to([0, -0.2, 0])
        self.until_phrase("Տարբերակներն են")
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
        self.finish_beat()
        self.ring(card)

        self.beat("count_rows_answer")
        mark = right_mark(rows[1])
        self.play(Create(mark), run_time=0.6)
        self.until_phrase("Շարքն ունի ութ դիրք")
        self.play(FadeOut(card), FadeOut(mark), run_time=0.4)
        sl = slots(8, w=0.6, h=0.7).move_to([0, 1.7, 0])
        self.play(FadeIn(sl), run_time=0.6)
        self.until_phrase("Ընտրում ենք, թե որ երկու դիրքում են ձողիկները")
        filled = VGroup(*[(star_mob() if ch == "*" else Line(DOWN * 0.3, UP * 0.3, color=INK, stroke_width=7)).move_to(b)
                          for ch, b in zip("*|**|***", sl[0])])
        self.play(LaggedStart(*[FadeIn(filled[i], scale=1.3) for i in (1, 4)], lag_ratio=0.4), run_time=0.8)
        self.play(FadeIn(VGroup(*[filled[i] for i in range(8) if i not in (1, 4)])), run_time=0.6)
        self.until_phrase("Զուգորդություն ութից երկուական")
        f = tex(r"\binom{8}{2}=\frac{8\cdot 7}{2}=28", 46).next_to(sl, DOWN, buff=0.6)
        self.play(FadeIn(f), run_time=0.8)
        self.until_phrase("Քսանմեկը կստացվեր")
        gaps_row = star_row("******", SPACING).move_to([-1.9, -1.4, 0])
        gx = [gaps_row[0].get_left()[0] - SPACING / 2] + [(gaps_row[i].get_right()[0] + gaps_row[i + 1].get_left()[0]) / 2
                                                          for i in range(5)] + [gaps_row[5].get_right()[0] + SPACING / 2]
        ticks = VGroup(*[Line([x, -1.95, 0], [x, -1.75, 0], color=ORANGE, stroke_width=5) for x in gx])
        seven = tex(r"\binom{7}{2}=21", 40, RED).next_to(gaps_row, RIGHT, buff=0.9)
        self.play(FadeIn(gaps_row), Create(ticks), run_time=0.8)
        self.play(FadeIn(seven), run_time=0.6)
        self.until_phrase("Այդպես կորչում են այն յոթ շարքերը")
        miss = star_row("**||****", SPACING).next_to(gaps_row, DOWN, buff=0.55)
        mlab = line("$28-21=7$", "՝ ձողիկները կողք կողքի", text_size=24, tex_size=32, color=ORANGE).next_to(miss, RIGHT, buff=0.5)
        self.play(FadeIn(miss), FadeIn(mlab), run_time=0.8)
        self.until_phrase("Հիսունվեցն ութ դիրքից երեքն է ընտրում")
        w56 = tex(r"\binom{8}{3}=56", 40, RED).next_to(f, RIGHT, buff=0.8)
        self.play(FadeIn(w56), run_time=0.6)
        self.finish_beat()

    # beat general: C(n+k-1, k-1) = C(n+k-1, n); the lecture's form; its example 4 = x1 + x2
    def general(self):
        self.beat("general")
        self.until_phrase("Ձողիկները մեկով պակաս են գումարելիներից")
        r1 = line("$n$", "աստղ,", "$k$", "գումարելի՝", "$k-1$", "ձողիկ,", "$n+k-1$", "դիրք", text_size=28, tex_size=38)
        r1.move_to([0, 2.45, 0])                          # five rows in this beat: the draft ran into the bottom edge
        self.play(FadeIn(r1), run_time=0.9)
        self.until_phrase("Ձողիկների դիրքերն ընտրելով")
        fa = tex(r"\binom{n+k-1}{k-1}", 48, BLUE)
        fb = tex(r"=\binom{n+k-1}{n}", 48)
        fab = VGroup(fa, fb).arrange(RIGHT, buff=0.15).next_to(r1, DOWN, buff=0.35)
        self.play(FadeIn(fa), run_time=0.7)
        self.until_phrase("Կարող ենք ընտրել նաև աստղերի դիրքերը")
        self.play(FadeIn(fb), run_time=0.7)
        self.until_phrase("Դասախոսությունում սա գրվում է")
        lect = line("Դասախոսությունում՝", r"$\overline{C}_3^{\,6}=C_8^6=\binom{8}{2}$", text_size=26, tex_size=40, color=MUTED)
        lect.next_to(fab, DOWN, buff=0.35)
        self.play(FadeIn(lect), run_time=0.8)
        self.until_phrase("Ստուգենք դասախոսության օրինակով")
        ex = line("$4$", "աստղ,", "$2$", "գումարելի,", "$1$", "ձողիկ,", "$5$", "դիրք", text_size=26, tex_size=36)
        ex.next_to(lect, DOWN, buff=0.4)
        self.play(FadeIn(ex), run_time=0.8)
        self.until_phrase("Զուգորդություն հինգից մեկական")
        exf = tex(r"\binom{5}{1}=C_5^4=5\ \checkmark", 40, BLUE).next_to(ex, DOWN, buff=0.25)
        self.play(FadeIn(exf), run_time=0.7)
        self.finish_beat()

    # beat same_as_paths: star = right step, bar = up step: a path to (6,2); the dictionary card
    def same_as_paths(self):
        self.beat("same_as_paths")
        row = star_row("**|*|***", SPACING).move_to([-3.2, 1.9, 0])
        self.play(FadeIn(row), run_time=0.6)
        self.until_phrase("Աստղը համարեք աջ քայլ")
        g = Grid(6, 2, unit=0.7).move_to([-3.2, -0.4, 0])
        o = tex("O", 30).next_to(g.p(0, 0), LEFT + DOWN, buff=0.08)
        e = tex("(6,2)", 28).next_to(g.p(6, 2), UP + RIGHT, buff=0.06)
        self.play(FadeIn(g), FadeIn(o), FadeIn(e), run_time=0.7)
        self.until_phrase("Այդ դեպքում շարքը դառնում է")
        word = "RRURURRR"
        x = y = 0
        for ch, sym in zip(word, row):
            nx, ny = (x + 1, y) if ch == "R" else (x, y + 1)
            seg = Line(g.p(x, y), g.p(nx, ny), color=ORANGE if ch == "R" else INK, stroke_width=7)
            self.play(Indicate(sym, scale_factor=1.4), Create(seg), run_time=0.4)
            x, y = nx, ny
        self.until_phrase("Դասախոսության ապացույցն էլ")
        dct = VGroup(VGroup(tex(r"\mathrm{R}\ \ \mathrm{U}", 38), label("քայլեր", 24, MUTED)).arrange(RIGHT, buff=0.4),
                     VGroup(VGroup(star_mob(), Line(DOWN * 0.25, UP * 0.25, color=INK, stroke_width=6)).arrange(RIGHT, buff=0.5),
                            label("աստղեր և ձողիկներ", 24, MUTED)).arrange(RIGHT, buff=0.4),
                     VGroup(tex(r"0\ \ \ 1", 38), label("դասախոսության ապացույցը", 24, MUTED)).arrange(RIGHT, buff=0.4))
        dct.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([3.4, 0.6, 0])
        self.play(LaggedStart(*[FadeIn(r) for r in dct], lag_ratio=0.4), run_time=1.5)
        self.until_phrase("երկու տեսակի նշաններից կազմված բառը")
        moral = label("Երկու տեսակի նշանների բառ = դիրքերի ընտրություն", 28, ORANGE).move_to([0, -2.6, 0])
        fit(moral, 12.0)                                   # under both pictures: beside the card it ran off the frame
        self.play(FadeIn(moral), run_time=0.7)
        self.finish_beat()

    # beats positive / positive_gaps: give one to each first (10); bars in the 5 gaps (10)
    def positive(self):
        self.beat("positive")
        boxes = VGroup(*[box(w=1.4) for _ in range(3)]).arrange(RIGHT, buff=0.7).move_to([-2.8, 0.6, 0])
        self.play(FadeIn(boxes), run_time=0.6)
        self.until_phrase("Սկզբում յուրաքանչյուրին տանք մեկական կոնֆետ")
        ones = VGroup(*[stars_in(b, 1) for b in boxes])
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.4) for s in ones], lag_ratio=0.3), run_time=1.1)
        self.until_phrase("Մնում է երեք կոնֆետ")
        rest = star_row("***||", SPACING).move_to([-2.8, -1.1, 0])
        self.play(FadeIn(rest), run_time=0.7)
        self.until_phrase("Երեք աստղ, երկու ձողիկ, հինգ դիրք")
        f = tex(r"\binom{5}{2}=10", 46, BLUE).move_to([3.3, 0.0, 0])
        self.play(FadeIn(f), run_time=0.7)
        self.finish_beat()
        self.fade_all(keep=[self.head, f])
        self.beat("positive_gaps")
        six = star_row("******", SPACING).move_to([-2.8, 0.8, 0])
        self.play(FadeIn(six), run_time=0.5)
        self.until_phrase("Վեց աստղի միջև կա հինգ տեղ")
        gx = [(six[i].get_right()[0] + six[i + 1].get_left()[0]) / 2 for i in range(5)]
        ticks = VGroup(*[Line([x, 0.15, 0], [x, 0.35, 0], color=ORANGE, stroke_width=5) for x in gx])
        self.play(Create(ticks), run_time=0.8)
        self.until_phrase("ձողիկները կարող են կանգնել միայն այդ տեղերում")
        bars = VGroup(*[Line(DOWN * 0.3, UP * 0.3, color=INK, stroke_width=7).move_to([gx[i], 0.8, 0]) for i in (1, 2)])
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.5) for b in bars], lag_ratio=0.4), run_time=1.0)
        readt = counts_tex((2, 1, 3), 36, BLUE).next_to(six, DOWN, buff=0.9)
        self.play(FadeIn(readt), run_time=0.5)
        self.until_phrase("Հինգ տեղից ընտրում ենք երկուսը")
        f2 = tex(r"\binom{5}{2}=10", 46, BLUE).next_to(readt, DOWN, buff=0.5)
        self.play(FadeIn(f2), run_time=0.6)
        self.until_phrase("Մեր խնդրում կարող են")
        both = star_row("**||****", SPACING).move_to([3.3, -1.4, 0])
        bl = line("$x_2=0$", text_size=24, tex_size=32, color=ORANGE).next_to(both, DOWN, buff=0.3)
        self.play(FadeIn(both), FadeIn(bl), run_time=0.7)
        self.finish_beat()

    # beat identical_matters: six different books to three students: 3^6 = 729
    def identical_matters(self):
        self.beat("identical_matters")
        books = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.06, width=0.55, height=0.75, stroke_color=ORANGE,
                                                 stroke_width=3), tex(str(i + 1), 30, ORANGE)) for i in range(6)])
        books.arrange(RIGHT, buff=0.35).move_to([-2.4, 1.4, 0])
        studs = VGroup(*[VGroup(Circle(radius=0.33, color=BLUE, stroke_width=3), tex(chr(65 + i), 30, BLUE)) for i in range(3)])
        studs.arrange(RIGHT, buff=1.5).move_to([-2.4, -1.1, 0])
        stars6 = star_row("******", 0.55).move_to([-2.4, 1.4, 0])
        self.play(FadeIn(stars6), run_time=0.6)                 # identical stars first, from the first words
        self.until_phrase("Եթե վեց տարբեր գիրք")
        self.play(FadeTransform(stars6, books), FadeIn(studs), run_time=1.0)
        self.until_phrase("Յուրաքանչյուր գրքի համար ընտրում ենք ուսանող")
        pick = (0, 2, 1, 0, 2, 2)
        arrows = VGroup(*[Arrow(b.get_bottom(), studs[s].get_top(), buff=0.08, color=MUTED, stroke_width=3,
                                max_tip_length_to_length_ratio=0.08) for b, s in zip(books, pick)])
        self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.25), run_time=1.8)
        three = VGroup(*[tex("3", 30, MUTED).next_to(b, UP, buff=0.12) for b in books])
        self.play(FadeIn(three), run_time=0.5)
        self.until_phrase("արտադրյալի կանոնով")
        f = tex(r"3^6=729\ \neq\ 28", 46).move_to([3.6, 0.2, 0])
        self.play(FadeIn(f), run_time=0.8)
        self.finish_beat()

    # beat unordered: the 10 positive solutions in three kinds: 3 + 6 + 1 orders
    def unordered(self):
        self.beat("unordered")
        t, corners = self.tri(side=4.2)
        t.move_to([3.6, -0.4, 0])
        corners = VGroup(counts_tex((6, 0, 0), 26, MUTED).next_to(t.corner(0), UP, buff=0.15),
                         counts_tex((0, 6, 0), 26, MUTED).next_to(t.corner(1), DOWN, buff=0.2),
                         counts_tex((0, 0, 6), 26, MUTED).next_to(t.corner(2), DOWN, buff=0.2))
        t.dots.set_color(MUTED).set_opacity(0.35)
        self.until_phrase("այսինքն՝ չորս, մեկ, մեկը և մեկ, չորս, մեկը")
        q = tex(r"4+1+1\ \overset{?}{=}\ 1+4+1", 40).move_to([-3.2, 2.0, 0])
        self.play(FadeIn(q), FadeIn(t), FadeIn(corners), run_time=0.9)
        self.until_phrase("Նայեք դրական լուծումների տասը կետին")
        pos = t.where(lambda y: min(y) >= 1)
        self.play(pos.animate.set_color(INK).set_opacity(1), run_time=0.8)
        kinds = [((4, 1, 1), ORANGE, 3), ((3, 2, 1), BLUE, 6), ((2, 2, 2), INK, 1)]
        rows = VGroup()
        for i, (kd, col, n) in enumerate(kinds):
            if i == 0:
                self.until_phrase("չորս, մեկ, մեկ՝ երեք կարգով")
            elif i == 1:
                self.until_phrase("երեք, երկու, մեկ՝ վեց կարգով")
            else:
                self.until_phrase("երկու, երկու, երկու՝ մեկ կարգով")
            grp = t.where(lambda y, kd=kd: min(y) >= 1 and tuple(sorted(y, reverse=True)) == kd)
            r = line("$\\{" + ",".join(map(str, kd)) + "\\}$", "՝", f"${n}$", "կարգ", text_size=26, tex_size=36, color=col)
            rows.add(r)
            r.move_to([-3.2, 1.0 - 0.75 * i, 0])
            self.play(grp.animate.set_color(col).scale(1.3), FadeIn(r), run_time=0.8)
        self.until_phrase("Կարգավորված լուծումները տասն են")
        sm = line("$3+6+1=10$", "կարգավորված,", "$3$", "՝ ոչ", text_size=26, tex_size=38).move_to([-3.2, -1.5, 0])
        self.play(FadeIn(sm), run_time=0.7)
        self.finish_beat()

    # beat mistakes: 84, 56, 21, 10
    def mistakes(self):
        self.beat("mistakes")
        headm = label("Գտեք սխալը", 32, ORANGE).move_to([-4.6, 2.3, 0])
        self.play(FadeIn(headm), run_time=0.5)
        wrong = [tex(r"\binom{9}{3}=84", 38), tex(r"\binom{8}{3}=56", 38), tex(r"\binom{7}{2}=21", 38), tex(r"\binom{5}{2}=10", 38)]
        reasons = [label("երեք ձողիկ՝ չորս մաս", 24, RED), label("դասախոսության տառերը փոխված", 24, RED),
                   label("երկու ձողիկը կողք կողքի՝ արգելված", 24, RED), label("զրոն մոռացված", 24, RED)]
        VGroup(*wrong).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(headm, DOWN, buff=0.5).align_to(headm, LEFT)
        for w, r in zip(wrong, reasons):
            r.next_to(w, RIGHT, buff=0.5)
        self.until_phrase("Առաջին սխալ պատասխանը")
        self.play(FadeIn(wrong[0]), run_time=0.6)
        self.until_phrase("Ձողիկները վերցվել են այնքան")
        self.play(FadeIn(reasons[0]), wrong[0].animate.set_color(RED), run_time=0.7)
        self.until_phrase("Երկրորդը՝ հիսունվեց")
        self.play(FadeIn(wrong[1]), run_time=0.6)
        self.until_phrase("Դասախոսության բանաձևում տառերը")
        self.play(FadeIn(reasons[1]), wrong[1].animate.set_color(RED), run_time=0.7)
        self.until_phrase("Երրորդը՝ քսանմեկ")
        self.play(FadeIn(wrong[2]), run_time=0.6)
        self.until_phrase("Երկու ձողիկը չի թույլատրվել")
        self.play(FadeIn(reasons[2]), wrong[2].animate.set_color(RED), run_time=0.7)
        self.until_phrase("Չորրորդը՝ տասը")
        self.play(FadeIn(wrong[3]), run_time=0.6)
        self.until_phrase("Մոռացվել է, որ զրոն թույլատրելի է")
        self.play(FadeIn(reasons[3]), wrong[3].animate.set_color(RED), run_time=0.7)
        self.finish_beat()

    # beat takeaway
    def takeaway(self):
        self.beat("takeaway")
        rows = [VGroup(label("Լուծում =", 28), star_row("**|*|***", 0.45)).arrange(RIGHT, buff=0.35),
                line("Լուծումների թիվը՝", r"$\binom{n+k-1}{k-1}$", text_size=28, tex_size=42),
                label("«Գոնե մեկ»՝ նախ տալ յուրաքանչյուրին մեկական", 28)]
        card = takeaway_card(rows).move_to([0, -0.2, 0])
        self.play(FadeIn(card[0]), run_time=0.5)
        self.until_phrase("Լուծումն աստղերից և ձողիկներից")
        self.play(FadeIn(rows[0]), run_time=0.7)
        self.until_phrase("Լուծումների թիվը զուգորդություն է")
        self.play(FadeIn(rows[1]), run_time=0.7)
        self.until_phrase("Իսկ եթե յուրաքանչյուր գումարելի")
        self.play(FadeIn(rows[2]), run_time=0.7)
        self.finish_beat()
        self.wait(1.5)

    # beats final_ask / final_answer: (x+y+z)^6 has 28 terms
    def final_task(self):
        self.beat("final_ask")
        e = tex(r"(x+y+z)^6=x^6+6x^5y+\dots+90\,x^2y^2z^2+\dots+z^6", 36).move_to([0, 2.1, 0])
        fit(e, 12.5)
        self.until_phrase("Բացենք փակագծերը")
        self.play(FadeIn(e), run_time=1.0)
        self.until_phrase("Տարբերակներն են")
        q = label("Քանի՞ տարբեր անդամ", 26)
        card, rows = predict_card(q, [tex("7", 36), tex("28", 36), tex("729", 36)])
        card.move_to([0, -0.8, 0])
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
        self.finish_beat()
        self.ring(card)

        self.beat("final_answer")
        mark = right_mark(rows[1])
        self.play(Create(mark), run_time=0.6)
        self.until_phrase("Յուրաքանչյուր անդամ իքսի")
        t, corners = self.tri()
        t.dots.set_color(MUTED).set_opacity(0.4)
        gen = tex(r"x^a y^b z^c,\ \ a+b+c=6", 40).move_to([-3.2, 0.9, 0])
        self.play(FadeOut(card), FadeOut(mark), FadeIn(t), FadeIn(corners), FadeIn(gen), run_time=1.0)
        self.until_phrase("Օրինակ՝ իքս քառակուսի")
        term = tex(r"x^2\,y\,z^3", 44, ORANGE).move_to([-3.2, -0.2, 0])
        self.play(FadeIn(term), run_time=0.6)
        self.until_phrase("Դա հենց մեր երկու աստղ")
        r = star_row("**|*|***", 0.5).next_to(term, DOWN, buff=0.45)
        d = t.dot((2, 1, 3))
        self.play(FadeIn(r), d.animate.set_color(ORANGE).set_opacity(1).scale(1.6), run_time=1.0)
        self.until_phrase("Ուրեմն անդամները նույնքան են")
        self.play(t.dots.animate.set_color(BLUE).set_opacity(1), run_time=1.0)
        n28 = tex("28", 50, BLUE).next_to(t, LEFT, buff=0.4).shift(DOWN * 1.4)
        self.play(FadeIn(n28), run_time=0.5)
        self.until_phrase("Յոթը երկու տառի դեպքն է")
        w7 = tex(r"(x+y)^6:\ 7", 36, MUTED).move_to([-3.2, -2.3, 0])
        self.play(FadeIn(w7), run_time=0.6)
        self.until_phrase("Յոթ հարյուր քսանինը բոլոր արտադրյալներն են")
        w729 = tex(r"3^6=729", 36, MUTED).next_to(w7, RIGHT, buff=0.8)
        self.play(FadeIn(w729), run_time=0.6)
        self.until_phrase("Հաջորդ տեսանյութում")
        nxt = label("Հաջորդ տեսանյութը՝ եզրերով լուծումներ", 26, MUTED).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(nxt), run_time=0.7)
        self.finish_beat()
        self.wait(3.0)
