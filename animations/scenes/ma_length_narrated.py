"""How long is a curve? The staircase that stays at 2 while the eye sees the diagonal, for students who work along (script:
math_analysis/active_videos/length/PLAN.md, version 2; narration/ma_length.hy.json, 22 beats, five stops).

The way along the sides and the diagonal; what does the length do when the steps become more (stop); every corner moves inside, the
number stays; so the root of two is two?; the lens; a quarter circle; the condition the staircase never satisfies (stop); chords;
the exact upper bound; one small piece (stop); its slope; the integral; two errors times n (stop); x sqrt(x), which function is the
curve's (stop); its length and the check; takeaway; a question for the comments.

Steps (from animations/; checks, stills and renders run on the shared cloud machine, not on the laptop):
    python tools/non_essential/check_anchors.py scenes/ma_length_narrated.py narration/ma_length.hy.json
    python tools/non_essential/draft_narration.py narration/ma_length.hy.json
    NARRATION_DRAFT=1 python tools/non_essential/layout_check.py scenes/ma_length_narrated.py MaLengthNarrated
    NARRATION_DRAFT=1 MA_FROM=arc MA_TO=grow python tools/render_check.py scenes/ma_length_narrated.py MaLengthNarrated
    NARRATION_DRAFT=1 python tools/split_render.py scenes/ma_length_narrated.py MaLengthNarrated --jobs 4
MA_FROM / MA_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations. About 9 min of
video. The drawing layer is in ma_length_stage.py; the numbers are checked in the folder of the script.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_length_stage import (  # noqa: E402
    BG, BLUE, INK, LEFT, LENS, LENS_R, MUTED, NOTHING, ORANGE, RED, UP, Broken, Drawn, LengthBase, Plot, Roaming, Ruler, Shown, Stairs, VGroup, arc,
    around, arrow, clipped, corners, cross_at, dashes, diagonal, discs, ease_in_out_sine, fit, frame, left_at, lens, linear, lit_line, mix,
    number, off, on, part_of, parts, power, still, strokes, tangent_ends, tex, win, words,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "think": "Դադար տվեք և մտածեք", "compute": "Դադար տվեք և հաշվեք",
    "distance": "հեռավորությունը",
    # stop 1
    "q1": "Ի՞նչ է լինում երկարության հետ, երբ $n=4,\\ 8,\\ 16,\\ \\dots,\\ 1024,\\ \\dots$",
    "o1": ("ա) ձգտում է $\\sqrt2$-ի", "բ) մնում է ճիշտ $2$", "գ) ձգտում է $L$ թվի, $\\sqrt2<L<2$"),
    "pieces": "բոլոր կտորները միասին", "stairs_length": "սանդուղքի երկարությունը",
    # the paradox
    "tend_1": ("Սանդուղքները ձգտում են", "անկյունագծին"), "tend_2": ("Երկարություններն էլ ձգտում են", "անկյունագծի երկարությանը"),
    "greatest": "ամենամեծ հեռավորությունը",
    # stop 2
    "q2": ("Ո՞ր պայմանին երբեք չի բավարարի", "մեր սանդուղքը,", "որքան էլ այն մանրացնենք"),
    "o2": ("ա) բոլոր կտորները կարճ են $0{,}001$-ից", "բ) կորից հեռավորությունը փոքր է $0{,}001$-ից", "գ) բոլոր գագաթները կորի վրա են"),
    "still_two": "երկարությունը՝ $2$",
    "chord": "լար",
    "inscribed": "Ներգծած բեկյալ", "inscribed_how": ("գագաթները կորի վրա են՝", "կորի կարգով, ծայրից ծայր"),
    # the definition
    "p_is": "$p$՝ ներգծած բեկյալի երկարությունը", "finite": "Եթե $\\sup p<+\\infty$, ապա", "has": "կորն ունի երկարություն՝", "rectifiable": "(ուղղելի կոր)",
    # stop 3
    "chord_q": "լարը $=\\ ?$", "stairs_q": "սանդուղքը $=\\ ?$",
    "slope": "լարի թեքությունը",
    "lagrange": "Լագրանժի թեորեմ", "lagrange_if": ("$f$-ը ծայրերի միջև անընդհատ է", "և ներսում ունի ածանցյալ"),
    # the integral
    "riemann": "Ռիմանի գումար", "cont": "$f'$-ն անընդհատ է $[a,b]$-ում", "refine": "$P_k$՝ $P$-ի մանրացումներ", "graph_length": "գրաֆիկի երկարությունը",
    # stop 4
    "claim_1": "«Մեկ աստիճանի սխալանքը ձգտում է զրոյի։", "claim_2": "Մակերեսի համար սա", "claim_enough": "բավական է,",      # three lines
    "claim_3": "ուրեմն բավական է նաև երկարության համար»",
    "one_step": "մեկ աստիճանի սխալանքը", "area": "մակերես", "size": "երկարություն",
    "q4": ("Ո՞րը կկիսվի, երբ $n\\to2n$,", "և ո՞րը չի փոխվի"),
    # the final task
    "turn": "Ձեր հերթն է", "q5": "Ո՞րն է չափում կորը", "is_curve": "կորը", "is_stairs": "սանդուղքը",
    "task_cont": "$f'$-ն անընդհատ է այս հատվածում",
    # takeaway and closing
    "take_1": ("Իրար մոտ կորերը կարող են շատ", "տարբեր երկարություններ ունենալ"),
    "take_2": ("Ներգծած բեկյալներ՝", "գագաթները կորի վրա են,", "կորի կարգով, ծայրից ծայր"),
    "take_if": "Եթե $\\sup p<+\\infty$,", "take_then": "ապա $l=\\sup p$",
    "take_3": ("Եթե $f'$-ն անընդհատ է $[a,b]$-ում", "(սա բավական է), ապա"),
    "home": "Մի հարց տանը մտածելու համար", "home_q": "Այս կորն ունի՞ երկարություն", "comments": "Պատասխանը գրեք մեկնաբանություններում",
    "source": ("Ըստ Վ. Մուսոյանի «Մաթեմատիկական", "անալիզ» դասագրքի, մաս 1"),
}

BEATS = ["hook", "stairs_ask", "stairs_answer", "paradox", "lens", "arc", "rule_ask", "rule_answer", "grow", "definition", "piece_ask",
         "piece_answer", "slope", "integral", "slip_ask", "slip_answer", "task_ask", "task_answer", "task_number", "task_check", "takeaway",
         "closing"]
CHAPTERS = ["hook", "arc", "piece_ask", "integral", "slip_ask", "task_ask", "takeaway"]          # they start from an empty screen

R2, HALF_PI = np.sqrt(2.0), np.pi / 2
PANEL = 2.60                                               # left edge of the formulas beside the lens
WIDE = 4.20                                                # their width
SIDE = 1.15                                                # left edge of what stands beside the ruler
# divisions of the arc as shares of its angle: their lengths are 1,4771 to 1,5607; the last one is used for the angles
ROAM = np.array([[0, 0.25, 0.5, 0.75, 1], [0, 0.04, 0.09, 0.16, 1], [0, 0.45, 0.52, 0.6, 1], [0, 0.82, 0.88, 0.95, 1], [0, 0.2, 0.55, 0.8, 1]])


def hump(t):
    """The graph of `integral`: smooth, no special function; the picture is an example for any f with continuous derivative."""
    t = np.asarray(t, float)
    return np.stack([t, 0.55 + 1.65 * np.sin(1.02 * t) + 0.12 * t], -1)


def hump_d(t):
    return 1.65 * 1.02 * np.cos(1.02 * t) + 0.12


def meeting(a, b):
    """The c between a and b where the tangent of the hump is parallel to the chord (its derivative falls)."""
    k = (hump(b)[1] - hump(a)[1]) / (b - a)
    lo, hi = a, b
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if hump_d(m) > k else (lo, m)
    return (lo + hi) / 2


def chevron(p, d, size=0.13, color=INK):
    """The sign for 'parallel' on a line at p with the direction d (screen)."""
    p, d = np.asarray(p, float), np.asarray(d, float) / np.linalg.norm(d)
    side = np.array([-d[1], d[0]])
    return still(np.vstack([corners([q - size * d + 0.8 * size * side, q, q - size * d - 0.8 * size * side]) for q in (p, p + 0.13 * d)]),
                 stroke=(color, 4))


def lit_arrow(a, b, color, width=8, head=0.26):
    """A thick arrow; only the shaft has the soft light (a wide stroke round the sharp head makes spikes)."""
    return lit_line(strokes([a], [b]), color, width, 0.9), still(arrow(a, b, head), stroke=(color, width))


def box_path(x0, x1, y0, y1):
    """A closed rectangle as a path; nothing when it is flat."""
    return corners([[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]) if y1 - y0 > 1e-6 else NOTHING


def swap(old, new):
    """The new amount takes the place of the old one in the second half of a play."""
    return {old.op: win(0.0, 0.45, 0.7)}, {new.op: win(1.0, 0.65, 1.0)}


def rows(texts, x, y, size=25, color=INK, step=0.42, width=WIDE):
    """Lines of words under each other, each no wider than `width`."""
    return VGroup(*[left_at(fit(words(t, size, color), width), x, y - i * step) for i, t in enumerate(texts)])


class MaLengthNarrated(LengthBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_length"

    def construct(self):
        first, last = os.environ.get("MA_FROM", BEATS[0]), os.environ.get("MA_TO", BEATS[-1])
        i, j = BEATS.index(first), BEATS.index(last)
        start = max(BEATS.index(c) for c in CHAPTERS if BEATS.index(c) <= i)
        if start < i:
            self.next_section("before", skip_animations=True)
        for k in range(start, j + 1):
            if k == i and start < i:
                self.next_section("shown", skip_animations=False)
            getattr(self, f"b_{BEATS[k]}")()

    # ---------- small helpers

    def put(self, mob, x, y, width=WIDE):
        """A formula or a line with its left edge at x, no wider than `width`."""
        return self.new(left_at(fit(mob, width), x, y))

    def under(self, new, old):
        """`new` gets the place of `old` in the drawing order."""
        new.stays = getattr(old, "stays", False)
        self.mobjects.insert(self.mobjects.index(old), new)

    def change(self, level, *what, t=0.7):
        """The red staircase gives way to one with 2**level steps, by a cross-fade."""
        old = self.red
        self.red = new = Stairs(old.plot, old.curve, level, old.to)
        self.under(new, old)
        self.steps = lambda: (new if new.op.get_value() >= 0.5 else old).n      # the live n changes in the middle of the cross-fade
        self.go(on(new), off(old), *what, t=t)
        self.steps = lambda: self.red.n
        old.stays = False
        if old in self.mobjects:
            self.remove(old)

    def refine(self, t, *what):
        """Every corner of the red staircase moves inside; the number of steps changes when the way is whole again."""
        self.go({self.red.k.h: 1.0, self.red.k.v: 1.0}, *what, t=t)
        self.red.finer()
        self.sync()

    def sync(self):
        """Live numbers, marks and the lens read the staircase or the broken line: after a change without a play they are drawn anew."""
        for m in self.mobjects:
            if isinstance(m, (Drawn, Shown)):
                m.follow()

    def pull(self, line, t, *what, rate=None):
        """The middles of the chords are pulled onto the curve; then they are vertices."""
        self.go({line.k.u: 1.0}, *what, t=t, rate=rate)
        line.more()
        self.sync()

    def count(self, at, color=RED, size=40):
        """'n = ' with the live number of steps."""
        self.steps = lambda: self.red.n
        head = left_at(tex("n=", size, color), *at)
        base = head[0][0].get_bottom()[1]
        live = number(lambda: self.steps(), head.get_right()[0] + 0.10, base, size, color, "{:.0f}")
        return self.new(head), live

    def triangle(self, x, y, a=1.25, b=0.95):
        """One chord with the two legs of its step: a small still picture."""
        p, c, q = [x, y], [x + a, y], [x + a, y + b]
        return self.new(lit_line(corners([p, c, q]), RED, 4.5), lit_line(strokes([p], [q]), BLUE, 4.5), tex("a", 30, RED).move_to([x + a / 2, y - 0.24, 0]),
                        tex("b", 30, RED).move_to([x + a + 0.24, y + b / 2, 0]))

    # ================================================================ the square and its diagonal

    def b_hook(self):
        self.pl = pl = Plot((-6.10, -1.15, -2.55, 2.40), (0, 1), (0, 1))
        self.ruler = ru = Ruler(0.25, -2.55, 2.40, 1, 2)
        self.box = self.new(still(corners(pl.at([0, 1, 1, 0, 0], [0, 0, 1, 1, 0])), stroke=(MUTED, 2.4, 0.9)))
        ones = self.new(tex("1", 32, MUTED).move_to([(pl.x0 + pl.x1) / 2, pl.y0 - 0.38, 0]), tex("1", 32, MUTED).move_to([pl.x1 + 0.30, 0.95, 0]))
        self.diag = pl.seg(lambda v: ((0, 0), (1, 1)), INK, 4.5, 0.35)
        self.red = Stairs(pl, diagonal, 0)
        ends = [pl.bead(lambda v, q=q: ([q], [q]), INK, 0.095) for q in (0, 1)]
        self.layers(self.box, self.diag, self.red, *ends)
        self.box.op.set_value(1.0)
        self.box.follow()
        self.beat("hook")
        self.until_phrase("մի գագաթից")
        self.go(on(ends[0]), self.ripple(pl.at(0, 0)), t=0.7)
        self.until_phrase("հանդիպակաց գագաթին")
        self.go(on(ends[1]), self.ripple(pl.at(1, 1)), t=0.7)
        self.until_phrase("Կողմը մեկ է")
        self.go(on(ones), t=0.5)
        self.until_phrase("Անկյունագծով")
        self.diag.k.u.set_value(0.0)
        self.go({self.diag.op: win(1.0, 0.0, 0.1), self.diag.k.u: 1.0}, on(ru.line), t=1.1)
        self.until_phrase("արմատ երկու")
        self.m_diag, self.n_diag = ru.mark(R2, INK, -1), ru.name(tex(r"\sqrt2", 36), R2, -1)
        self.go(on(self.m_diag, self.n_diag), t=0.5)
        self.until_phrase("մոտ մեկ ամբողջ")
        v1 = self.put(tex(r"\sqrt2\approx1{,}41", 42), SIDE, float(ru.y(R2)))
        self.go(on(v1), t=0.5)
        self.until_phrase("Կողմերով")
        self.red.k.u.set_value(0.0)
        self.go({self.red.op: win(1.0, 0.0, 0.08), self.red.k.u: 1.0}, t=1.2, rate=ease_in_out_sine)
        m2, v2 = ru.mark(2, RED), self.put(tex("2", 46, RED), SIDE, float(ru.y(2)))
        self.go(on(m2, v2), t=0.4)
        self.until_phrase("երկու աստիճան")
        self.n_name, self.n_live = self.count(pl.at(0.09, 0.86))
        self.change(1, off(m2, v2), on(self.n_name, self.n_live), t=0.7)
        self.until_phrase("հետո չորս")
        self.change(2, t=0.7)
        self.until_phrase("ավելի է մոտենում")
        a, b = pl.at(0.5, 0.25), pl.at(0.375, 0.375)
        gap = self.new(still(arrow(a, b, 0.15), stroke=(INK, 3.5)))
        head = self.put(words(W["distance"], 24, MUTED), 3.55, 1.75)
        lines_ = [self.put(tex(s, 34), 3.55, y) for s, y in ((r"n=1:\ \ 0{,}71", 1.20), (r"n=2:\ \ 0{,}35", 0.70), (r"n=4:\ \ 0{,}18", 0.20))]
        self.go(on(gap, head), t=0.4)
        for m in lines_:
            self.go(on(m), t=0.35)
        self.until_phrase("Իսկ երկարությո՞ւնը")
        ask = self.put(tex("?", 72), SIDE, float(ru.y(1.76)))
        self.go(on(ask), t=0.5)
        self.finish_beat()
        self.hook_things = (ones, v1, gap, head, *lines_, ask)

    def b_stairs_ask(self):
        ru = self.ruler
        self.beat("stairs_ask")
        self.go(off(*self.hook_things), t=0.6)
        line = fit(words(W["q1"], 27), 12.6)
        line.move_to([0, 3.42, 0])
        text, many = self.new(line[0]), self.new(line[1])
        self.until_phrase("հազար քսանչորս")
        self.go(on(many), t=0.6)
        self.until_phrase("Ի՞նչ է լինում")
        self.go(on(text), t=0.6)
        ys = (float(ru.y(R2)), float(ru.y(2)), float(ru.y(1.72)))
        self.options = [self.put(words(s, 28), 0.95, y, 5.7) for s, y in zip(W["o1"], ys)]
        x, lo, hi = ru.x + 0.30, ys[0] + 0.12, ys[1] - 0.12
        self.open_piece = self.new(still(corners([[x - 0.12, hi], [x, hi], [x, lo], [x - 0.12, lo]]), stroke=(INK, 3.0)))
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(self.options[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ մնում")
        self.go(on(self.options[1]), t=0.5)
        self.until_phrase("Երրորդ՝ ձգտում")
        self.go(on(self.options[2], self.open_piece), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think(W["think"], 6)
        self.question = (text, many)

    def b_stairs_answer(self):
        pl, ru = self.pl, self.ruler
        self.beat("stairs_answer")
        o = self.options
        tick = self.new(tex(r"\checkmark", 46).move_to([o[1].get_right()[0] + 0.45, float(ru.y(2)), 0]))
        self.go(on(tick), {o[0].op: 0.3, o[2].op: 0.3, self.open_piece.op: 0.3}, t=0.5)
        self.until_phrase("Սանդուղքի անկյունը")
        self.m_red = ru.mark(2, RED)
        what = self.put(words(W["pieces"], 25, MUTED), SIDE + 0.15, 1.35)
        live = number(lambda: 2.0, SIDE + 0.15, 0.42, 84, RED)
        self.change(0, off(*o, tick, self.open_piece, *self.question), on(self.m_red, what, live), t=0.8)
        ghost = self.new(still(np.vstack([dashes(pl.at(0.5, 0), pl.at(1, 0)), dashes(pl.at(1, 0), pl.at(1, 0.5))]), stroke=(MUTED, 3.5)))
        self.under(ghost, self.red)
        self.until_phrase("հորիզոնական կտորը")
        self.go(on(ghost), {self.red.k.h: 1.0}, t=1.5, rate=ease_in_out_sine)
        self.until_phrase("ուղղաձիգը")
        self.go({self.red.k.v: 1.0}, t=1.5, rate=ease_in_out_sine)
        self.until_phrase("Կտորները նույնն են")
        halves = self.new(*[tex(r"\tfrac12", 34, RED).move_to([*(pl.at(x, y) + d), 0]) for x, y, d in
                            ((0.25, 0, (0, 0.38)), (0.5, 0.25, (-0.28, 0.05)), (0.75, 0.5, (0.12, -0.38)), (1, 0.75, (0.30, 0)))])
        total = self.put(tex(r"\tfrac12+\tfrac12+\tfrac12+\tfrac12=2", 38, RED), SIDE + 0.15, -0.55)
        self.go(on(halves), {self.red.k.lit: 1.0}, t=0.5)
        self.go(on(total), {self.red.k.lit: 0.0}, t=0.6)
        self.until_phrase("կրկնակի շատ")
        self.red.finer()
        self.sync()
        self.go(self.ripple(self.n_live.get_center(), RED, 0.5), t=0.7)
        self.until_phrase("Նույնն անենք")
        self.go(off(halves, total, ghost), t=0.4)
        self.refine(1.1)
        self.until_phrase("նորից ու նորից")
        self.refine(1.0)
        self.until_phrase("Հետևեք միայն")
        ring = self.new(frame(SIDE - 0.05, live.get_right()[0] + 0.20, 0.18, 1.08, INK, 2.6))
        self.go(on(ring), t=0.4)
        for t in (1.0, 0.9, 0.8, 0.7, 0.6, 0.6, 0.6):
            self.refine(t)
        rest = self._beat_end + 6.0 - self.renderer.time
        if rest < 1.4:
            raise ValueError(f"the still look at the end of the high point has only {rest:.2f} s")
        self.wait(rest)
        self.live_things = (what, live, ring)

    def b_paradox(self):
        self.beat("paradox")
        what, live, ring = self.live_things
        name = self.put(words(W["stairs_length"], 25, MUTED), SIDE + 0.15, 1.35)
        self.go(off(what), on(name), {self.red.k.lit: 1.2}, t=0.6)
        self.go({self.red.k.lit: 0.0}, t=0.6)
        self.until_phrase("արմատ երկուսը երկո՞ւ է")
        x, tick = 1.70, 6.45
        eq = self.put(parts((r"\sqrt2", INK), ("=", INK), ("2", RED), (r"\ ?", INK), size=70), x, 2.95)
        self.go(off(name, live, ring), on(eq), t=0.6)
        self.until_phrase("Իհարկե՝ ոչ")
        mid = eq[0][1].get_center()
        no = self.new(cross_at(mid[0], mid[1], 0.30, 7, INK))
        self.allow_overlap(no)                                               # crossed out on purpose
        self.go(on(no), t=0.4)
        self.until_phrase("իրոք ձգտում են")
        l1 = self.new(rows(W["tend_1"], x, 1.75, 27, width=4.5))
        ok = self.new(tex(r"\checkmark", 46).move_to([tick, 1.55, 0]))
        self.go(on(l1, ok), t=0.6)
        self.until_phrase("հեռավորությունը ձգտում է")
        big = self.put(words(W["greatest"], 23, MUTED), x, 0.72, 4.8)
        dist = self.put(tex(r"\frac{1}{n\sqrt2}\to0\,,\quad n=1024:\ \approx0{,}0007", 34), x, 0.12, 4.9)
        self.go(on(big, dist), t=0.6)
        self.until_phrase("լռելյայն ենթադրեցինք")
        down = self.new(still(arrow([x + 0.35, -0.45], [x + 0.35, -1.20], 0.2), stroke=(INK, 4.5)))
        l2 = self.new(rows(W["tend_2"], x, -1.62, 25, width=4.6))
        self.go(on(down, l2), t=0.7)
        self.until_phrase("Դա սխալ էր")
        n1, n2 = self.new(cross_at(x + 0.35, -0.80, 0.20, 6, INK)), self.new(cross_at(tick, -1.82, 0.19, 6, INK))
        self.go(on(n1, n2), {l2.op: 0.45}, t=0.5)
        self.finish_beat()

    # ================================================================ the lens on one step

    def step_in_lens(self, s=0.68):
        """One step of the staircase in the lens and its piece of the diagonal, cut off at the rim. Returns (diagonal, steps, corners)."""
        a, c, b = LENS + [-s, -s], LENS + [s, -s], LENS + [s, s]
        way = [a + [0, -2 * s], a, c, b, b + [2 * s, 0]]
        diag = self.new(lit_line(clipped([a + [-2, -2], b + [2, 2]]), INK, 4.5, 0.35))
        step = self.new(lit_line(clipped(way), RED, 5.5))
        return diag, step, (a, c, b)

    def b_lens(self):
        pl = self.pl
        self.beat("lens")
        keep = (self.box, self.diag, self.red, self.n_name, self.n_live)
        self.go({m.op: 0.0 for m in self.shown() if m not in keep}, t=0.5)
        self.change(2, t=0.5)
        size = lambda: 2.0 ** -(self.red.level + self.red.k.h.get_value())  # noqa: E731
        spot = lambda: pl.at(0.5 + size() / 2, 0.5 + size() / 2)  # noqa: E731
        glass = lens(spot, lambda: max(0.075, 0.5 * R2 * size() * pl.sx))
        diag, step, (a, c, b) = self.step_in_lens()
        leg = self.new(tex(r"\tfrac1n", 34, RED).move_to([*(LENS + [0, -1.05]), 0]), tex(r"\tfrac1n", 34, RED).move_to([*(LENS + [1.00, 0.0]), 0]))
        self.until_phrase("խոշորացույցով")
        self.go(on(glass, diag, step, leg), t=0.8)
        self.until_phrase("գնում է աջ")
        right = self.new(*lit_arrow(a, c, RED))
        self.go(on(right), t=0.4)
        self.until_phrase("հետո վեր")
        up = self.new(*lit_arrow(c, b, RED))
        self.go(on(up), t=0.4)
        self.until_phrase("անկյունագծի ուղղությամբ")
        along = self.new(*lit_arrow(a, b, INK))
        self.go(on(along), t=0.5)
        self.until_phrase("արմատ երկու անգամ")
        ratio = self.put(parts((r"\frac{2}{n}", RED), (":", INK), (r"\frac{\sqrt2}{n}", INK), ("=", INK), (r"\sqrt2", INK), size=52), PANEL, 0.72)
        self.go(on(ratio), off(right, up, along), t=0.6)
        self.until_phrase("որքան էլ մանրացնենք")
        for t in (0.5, 0.4, 0.3, 0.25, 0.2, 0.2, 0.2, 0.2):
            self.refine(t)
        self.finish_beat()

    # ================================================================ a quarter of a circle

    def quarter(self):
        """Axes, the arc and its square place on the left."""
        self.pl = pl = Plot((-6.10, -1.15, -2.55, 2.40), (0, 1), (0, 1))
        self.axes_ = pl.axes(((0, "0", -0.22), (1, "1")), ((1, "1"),), (None, None), over=0.25)
        t = np.linspace(0, HALF_PI, 140)
        line = pl.at(*arc(t).T)
        self.curve = Drawn(lambda s, v: s["line"].put(corners(part_of(line, v.u)), INK, 4.5, v.a, glow=0.35 + v.lit), glows=("line",), u=1.0, lit=0.0)
        return pl

    def b_arc(self):
        self.clear_all()
        pl = self.quarter()
        self.ruler = ru = Ruler(0.25, -2.55, 2.40, 1, 2)
        ghost = Stairs(pl, arc, 2, width=2.6, color=MUTED, glow=0.0)
        self.red = Stairs(pl, arc, 2)
        self.layers(self.axes_, ghost, self.curve, self.red)
        self.beat("arc")
        self.go(on(self.axes_), t=0.6)
        self.until_phrase("իսկական կոր")
        self.curve.k.u.set_value(0.0)
        self.go({self.curve.op: win(1.0, 0.0, 0.08), self.curve.k.u: 1.0}, t=1.1)
        self.until_phrase("մեկ շառավղով")
        end = arc(0.9)
        radius = self.new(still(dashes(pl.at(0, 0), pl.at(*end)), stroke=(INK, 3)), tex("1", 34).move_to([*(pl.at(*(0.5 * end)) + [0.24, -0.16]), 0]))
        self.go(on(radius), t=0.6)
        self.until_phrase("Բոլոր աստիճանները")
        self.red.k.u.set_value(0.0)
        self.go({self.red.op: win(1.0, 0.0, 0.08), self.red.k.u: 1.0}, off(radius), t=1.0, rate=ease_in_out_sine)
        ghost.op.set_value(0.6)
        self.until_phrase("մեկ միավոր աջ")
        self.go({self.red.k.ph: 1.0}, t=1.2, rate=ease_in_out_sine)
        self.until_phrase("մեկ միավոր ներքև")
        self.go({self.red.k.pv: 1.0}, t=1.2, rate=ease_in_out_sine)
        self.until_phrase("դարձյալ երկու է")
        self.m_red = ru.mark(2, RED)
        two = self.put(tex("1+1=2", 44, RED), SIDE, float(ru.y(2)))
        self.go(on(ru.line, self.m_red, two), t=0.6)
        self.until_phrase("դպրոցից գիտենք")
        y = float(ru.y(HALF_PI))
        size = self.put(tex(r"\frac{2\pi}{4}=\frac{\pi}{2}", 44), SIDE, y)
        self.go(on(size), {self.curve.k.lit: 1.2}, t=0.6)
        self.m_arc, self.n_arc = ru.mark(HALF_PI, INK, -1), ru.name(tex(r"\tfrac{\pi}{2}", 38), HALF_PI, -1)
        self.go(on(self.m_arc, self.n_arc), {self.curve.k.lit: 0.0}, t=0.6)
        self.until_phrase("մոտ մեկ ամբողջ")
        about = self.put(tex(r"\approx1{,}57", 44), size.get_right()[0] + 0.18, y)
        self.go(on(about), t=0.5)
        self.finish_beat()
        self.arc_things = (two, size, about)
        self.old_place = ghost

    def b_rule_ask(self):
        pl, ru = self.pl, self.ruler
        self.beat("rule_ask")
        dots = pl.bead(lambda v: self.red.vertices().T, INK, 0.09, hollow=True)
        self.go(off(ru.line, self.m_red, self.m_arc, self.n_arc, *self.arc_things), {self.red.k.ph: 0.0, self.red.k.pv: 0.0}, t=0.7, rate=ease_in_out_sine)
        self.until_phrase("բեկյալ է")
        self.go(on(dots), off(self.old_place), t=0.5)
        self.until_phrase("Ո՞ր պայմանին")
        x = 0.05
        q = self.new(rows(W["q2"], x, 3.25, 28, step=0.47, width=6.7))
        self.go(on(q), t=0.6)
        self.options = [self.put(words(s, 26), x, y, 6.7) for s, y in zip(W["o2"], (1.45, 0.60, -0.25))]
        self.until_phrase("Առաջին՝ բոլոր")
        self.go(on(self.options[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ կորից")
        self.go(on(self.options[1]), t=0.5)
        self.until_phrase("Երրորդ՝ բոլոր")
        self.go(on(self.options[2]), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think(W["think"], 7)
        self.question = (q,)
        self.dots = dots

    def b_rule_answer(self):
        pl, o = self.pl, self.options
        self.beat("rule_answer")
        tick = self.new(tex(r"\checkmark", 44).move_to([o[2].get_right()[0] + 0.45, o[2].get_center()[1], 0]))
        self.go(on(tick), t=0.5)
        self.until_phrase("Երկու հազար")
        self.n_name, self.n_live = self.count(pl.at(0.10, 0.22))
        self.go(off(self.dots, *self.question), on(self.n_name, self.n_live), t=0.4)
        for t in (0.5, 0.45, 0.4, 0.35, 0.3, 0.25, 0.25, 0.25, 0.25):
            self.refine(t)
        self.until_phrase("առաջին երկու պայմանն")
        true = [self.put(tex(s, 32), 0.55, y) for s, y in ((r"\approx0{,}0008<0{,}001", 1.02), (r"\approx0{,}0004<0{,}001", 0.17))]
        self.go(on(*true), t=0.5)
        self.until_phrase("երկարությունը դարձյալ")
        two = self.put(words(W["still_two"], 32, RED), 0.05, 2.45)
        self.go(on(two), t=0.5)
        self.until_phrase("ամեն երկրորդ գագաթը")
        good = pl.bead(lambda v: arc(np.linspace(0, HALF_PI, 5)).T, BLUE, 0.10)
        self.red_target = Stairs(pl, arc, 2)
        corners_ = self.red_target.outer()
        bad = pl.bead(lambda v: corners_.T, RED, 0.12)
        self.change(2, off(*true, two, tick, self.n_name, self.n_live), {o[0].op: 0.3, o[1].op: 0.3}, on(good, bad), t=0.7)
        self.go(*[self.ripple(pl.at(*c), RED, 0.42) for c in corners_], t=0.8)
        self.until_phrase("Հեռացնենք")
        self.go(off(bad, *o), t=0.6)
        self.blue = Broken(pl, arc, np.linspace(0, HALF_PI, 5))
        self.until_phrase("մնացածները հերթով")
        self.blue.k.upto.set_value(0.0)
        self.go({self.blue.op: win(1.0, 0.0, 0.02), self.blue.k.upto: 4.0, self.red.k.cut: 4.0}, t=2.6, rate=linear)
        self.go(off(good), t=0.1)
        self.until_phrase("մնաց մեկ լար")
        name = self.new(words(W["chord"], 28, BLUE).move_to([*pl.at(0.44, 0.72), 0]))
        self.go(on(name), {self.blue.k.lit: 1.0}, t=0.5)
        self.go({self.blue.k.lit: 0.0}, t=0.5)
        self.finish_beat()
        self.red.op.set_value(0.0)
        self.red.follow()
        self.chord_name = name

    def b_grow(self):
        pl, ru = self.pl, self.ruler
        self.beat("grow")
        name = self.put(words(W["inscribed"], 31, BLUE), SIDE, 3.35)
        how = self.new(rows(W["inscribed_how"], SIDE, 2.87, 24, MUTED, 0.38, 5.4))
        self.go(on(name), t=0.5)
        self.go(on(how), t=0.5)
        self.until_phrase("մեկ լարից")
        old = self.blue
        self.blue = blue = Broken(pl, arc, [0, HALF_PI])
        ab = self.new(tex("A", 34).move_to([*(pl.at(0, 1) + [0.02, 0.36]), 0]), tex("B", 34).move_to([*(pl.at(1, 0) + [0.34, 0.22]), 0]))
        self.m_blue = ru.mark(lambda: self.blue.size, BLUE)
        ys = (1.62, 1.05, 0.48, -0.09)
        texts = (r"p_1=\sqrt2\approx1{,}4142", r"p_2\approx1{,}5307", r"p_4\approx1{,}5607", r"p_8\approx1{,}5683")
        p = [self.put(tex(s, 38, BLUE), SIDE + 0.35, y) for s, y in zip(texts, ys)]
        self.go(off(old, self.chord_name), on(blue, ab, ru.line, self.m_blue, self.n_arc, self.m_arc), t=0.7)
        self.go(on(p[0]), t=0.4)
        self.until_phrase("ևս մեկ գագաթ")
        m = arc(HALF_PI / 2)
        spot = pl.bead(lambda v: ([m[0]], [m[1]]), INK, 0.11, hollow=True)
        mm = self.new(tex("M", 34).move_to([*(pl.at(*m) + [0.30, 0.26]), 0]))
        self.go(on(spot, mm), self.ripple(pl.at(*m)), t=0.6)
        self.until_phrase("Եռանկյան մեկ")
        ghost = self.new(still(dashes(pl.at(0, 1), pl.at(1, 0)), stroke=(MUTED, 3.5)))
        self.under(ghost, self.curve)
        less = self.put(tex("AB<AM+MB", 38), SIDE + 0.35, -0.90)
        self.go(on(ghost), t=0.3)
        self.pull(blue, 2.4, {less.op: win(1.0, 0.75, 1.0)}, rate=ease_in_out_sine)
        self.until_phrase("Երկու լար")
        self.go(on(p[1]), off(spot), t=0.4)
        self.until_phrase("չորս, ութ")
        self.pull(blue, 0.6, {p[2].op: win(1.0, 0.5, 1.0)})
        self.pull(blue, 0.6, {p[3].op: win(1.0, 0.5, 1.0)})
        self.until_phrase("երկուսին չի հասնում")
        self.m_red = ru.mark(2, RED)
        self.go(on(self.m_red), {self.m_red.k.lit: 1.5}, off(less, ghost, mm), t=0.5)
        self.go({self.m_red.k.lit: 0.0}, t=0.5)
        self.until_phrase("ամեն լար իր աստիճանից")
        tri = self.triangle(SIDE + 0.35, -2.75)
        ineq = self.put(tex(r"\sqrt{a^2+b^2}<a+b", 38), SIDE + 2.45, -2.25)
        self.go(on(tri, ineq), t=0.6)
        self.finish_beat()
        self.grow_things = (name, how, *p, ab, tri, ineq)

    def b_definition(self):
        pl, ru, blue = self.pl, self.ruler, self.blue
        self.beat("definition")
        # "all inscribed broken lines": the vertices slide along the arc, the mark goes up and down and leaves a trace of all lengths
        self.blue = uneven = Roaming(pl, arc, HALF_PI * ROAM)

        def trace(s, v):
            y = [float(ru.y(q)) for q in uneven.sizes(uneven.way.get_value())]
            s["l"].put(strokes([[ru.x + 0.06, q] for q in y], [[ru.x + 0.40, q] for q in y]), stroke=(BLUE, 2.0, 0.55 * v.a))
        cloud = Drawn(trace, shapes=("l",))
        self.layers(cloud)
        self.go(off(blue, *self.grow_things, self.m_red, self.m_arc, self.n_arc), on(uneven, cloud), t=0.5)
        self.run_to("ճշգրիտ վերին եզրը", {uneven.way: len(ROAM) - 1.0}, rate=linear, least=2.0)
        self.until_phrase("ճշգրիտ վերին եզրը")
        x = SIDE + 0.15
        pis = self.put(words(W["p_is"], 24, MUTED), x, 3.40, 5.4)
        sup = self.put(words(W["finite"], 29), x, 2.83, 5.4)
        self.go(on(pis, sup, self.m_arc), t=0.6)
        self.until_phrase("կորն ունի երկարություն")
        has = self.put(words(W["has"], 28), x, 2.20, 5.4)
        rect = self.put(words(W["rectifiable"], 23, MUTED), x + 3.05, 1.58, 2.3)
        self.go(on(has), t=0.6)
        self.until_phrase("հենց այդ եզրն է")
        val = self.put(tex(r"l=\sup p", 42), x, 1.58)
        ring = self.new(frame(x - 0.18, 6.80, 1.25, 3.13, INK, 2.4))
        self.go(on(val, rect, ring), t=0.6)

        self.until_phrase("Մեր աղեղի համար")
        ts = ROAM[-1] * HALF_PI
        ends = arc(ts)
        radii = self.new(still(np.vstack([dashes(pl.at(0, 0), pl.at(*q)) for q in ends[1:-1]]), stroke=(MUTED, 2.6)))
        mid = arc((ts[1] + ts[2]) / 2)
        angle = np.linspace(ts[1], ts[2], 30)
        bow = self.new(still(corners(pl.at(*(0.30 * arc(angle)).T)), stroke=(INK, 3)), tex(r"\Delta\theta_i", 32).move_to([*pl.at(*(0.45 * mid)), 0]))
        self.under(radii, self.curve)
        self.go(off(cloud), on(radii, bow, self.n_arc), t=0.7)
        self.until_phrase("ամեն լար իր աղեղից")
        any_ = self.put(tex(r"p=\sum 2\sin\frac{\Delta\theta_i}{2}<\sum\Delta\theta_i=\frac{\pi}{2}", 36), x, 0.45, 5.5)
        self.go(on(any_), {uneven.k.lit: 1.0}, t=0.6)
        self.go({uneven.k.lit: 0.0}, t=0.5)
        self.until_phrase("մանրացնելիս")
        self.blue = even = Broken(pl, arc, np.linspace(0, HALF_PI, 5))
        lim = self.put(tex(r"p_n=2n\,\sin\frac{\pi}{4n}\to\frac{\pi}{2}", 36), x, -0.75, 5.5)
        so = self.put(tex(r"\Rightarrow\ \ l=\frac{\pi}{2}", 38), lim.get_right()[0] + 0.35, -0.75, 2.2)
        self.go(off(uneven, radii, bow), on(even, lim), t=0.5)
        for t in (0.7, 0.6, 0.6):
            self.pull(even, t)
        self.go(on(so), t=0.4)
        self.until_phrase("Իսկ անկյունագծին")
        straight = pl.seg(lambda v: ((0, 0), (1, 1)), INK, 7.5, 0.0)
        cut = Broken(pl, diagonal, [0, 0.1, 0.3, 0.7, 1.0], width=4.0, dot=0.095)
        m_diag, n_diag = ru.mark(R2, INK, -1), ru.name(tex(r"\sqrt2", 36), R2, -1)
        self.go(off(even, self.curve, self.m_blue, self.m_arc, self.n_arc), t=0.4)
        self.blue = cut
        self.go(on(straight), t=0.3)
        self.go(on(cut, self.m_blue, m_diag, n_diag), t=0.6)
        self.until_phrase("ճիշտ արմատ երկու է")
        both = self.put(tex(r"p=\sqrt2\,,\quad l=\sqrt2", 42), x, float(ru.y(R2)) - 1.25, 5.5)
        self.go(on(both), t=0.5)
        self.finish_beat()

    # ================================================================ one small piece

    def b_piece_ask(self):
        self.clear_all()
        pl = self.quarter()
        self.layers(self.axes_, self.curve)
        self.beat("piece_ask")
        ask = self.put(tex(r"l=\ ?", 46), PANEL, 2.85)
        self.go(on(self.axes_, self.curve), {ask.op: win(1.0, 0.3, 1.0)}, t=0.7)      # «ինչպե՞ս հաշվել» are the first words
        # the piece: right 3, down 4, scaled by 0.4; the arc is a broad pale band, straight for the eye, as it really is at this size
        a, b, c = LENS + [-0.6, 0.8], LENS + [0.6, -0.8], LENS + [0.6, 0.8]
        d = (b - a) / 2.0
        self.glass = lens(lambda: pl.at(0.8, 0.6), lambda: 0.085)
        self.band = self.new(still(clipped([a - 2 * d, b + 2 * d]), stroke=(INK, 17, 0.24)))
        self.blue_piece = self.new(lit_line(strokes([a], [b]), BLUE, 5.0, 0.6), still(np.vstack([discs(*a, 0.085), discs(*b, 0.085)]), fill=(BLUE, 1)))
        where = self.put(tex("(0{,}8;\\ 0{,}6)", 30, MUTED), 0, 0)
        where.move_to([*(pl.at(0.8, 0.6) + [-0.95, -0.30]), 0])
        self.until_phrase("Խոշորացույցը")
        self.go(on(self.glass, self.band), {where.op: win(1.0, 0.5, 1.0)}, off(ask), t=0.8)
        self.go(on(self.blue_piece), t=0.5)
        self.until_phrase("երեք հազարերորդական աջ")
        self.leg_1 = self.new(lit_line(strokes([a], [c]), RED, 4.5))
        dx = self.new(still(arrow(a + [0, 0.20], c + [0, 0.20], 0.16), stroke=(ORANGE, 4)), tex(r"\Delta x", 34, ORANGE).move_to([*(LENS + [0, 1.24]), 0]))
        self.val = [self.put(tex(r"\Delta x=0{,}003", 40, ORANGE), PANEL, 2.75)]
        self.go(on(self.leg_1, dx, self.val[0]), t=0.6)
        self.until_phrase("չորս հազարերորդական ներքև")
        self.leg_2 = self.new(lit_line(strokes([c], [b]), RED, 4.5))
        dy = self.new(still(arrow(c + [0.20, 0], b + [0.20, 0], 0.16), stroke=(ORANGE, 4)), tex(r"\Delta y", 34, ORANGE).move_to([*(LENS + [1.14, 0.0]), 0]))
        self.val.append(self.put(tex(r"\Delta y=-0{,}004", 40, ORANGE), PANEL, 2.10))
        self.go(on(self.leg_2, dy, self.val[1]), t=0.6)
        self.until_phrase("Որքա՞ն է լարի")
        q1 = self.put(words(W["chord_q"], 32, BLUE), PANEL, 0.95)
        self.go(on(q1), t=0.5)
        self.until_phrase("որքա՞ն կհաշվի")
        q2 = self.put(words(W["stairs_q"], 32, RED), PANEL, 0.20)
        self.go(on(q2), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think(W["compute"], 7)
        self.ends_ab = (a, b, c)
        self.where, self.arrows, self.questions = where, (dx, dy), (q1, q2)

    def b_piece_answer(self):
        self.beat("piece_answer")
        five = self.put(tex(r"\sqrt{0{,}003^2+0{,}004^2}=0{,}005", 38, BLUE), PANEL, 0.95)
        self.go(off(self.questions[0]), on(five), t=0.5)
        self.until_phrase("Սանդուղքը գումարում է")
        seven = self.put(tex(r"0{,}003+0{,}004=0{,}007", 38, RED), PANEL, 0.20)
        self.go(off(self.questions[1]), on(seven), t=0.5)
        self.until_phrase("Լարի բանաձևում")
        top = self.put(tex(r"\sqrt{0{,}003^2+0{,}004^2}=0{,}005", 38, BLUE), PANEL, 3.30)
        f1 = self.put(tex(r"\sqrt{\Delta x^2+\Delta y^2}", 40), PANEL, 2.40)
        self.go(off(seven, five, *self.val), on(top), t=0.5)
        five = top
        self.go(on(f1), t=0.5)
        self.until_phrase("հանենք արմատի տակից")
        f2 = self.put(tex(r"=\sqrt{1+\left(\frac{\Delta y}{\Delta x}\right)^2}\cdot\Delta x", 40), PANEL, 1.42)
        pos = self.put(tex(r"(\Delta x>0)", 30, MUTED), f1.get_right()[0] + 0.40, 2.38)
        self.go(on(f2, pos), t=0.7)
        self.until_phrase("թեքության քառակուսին")
        name = self.put(words(W["slope"], 25, ORANGE), PANEL, 0.48)
        frac = self.put(tex(r"\frac{\Delta y}{\Delta x}=-\frac43", 40, ORANGE), PANEL, -0.25)
        self.go(on(name), t=0.6)
        self.until_phrase("Այստեղ թեքությունը")
        self.go(on(frac), t=0.6)
        self.until_phrase("արմատը՝")
        r = self.put(tex(r"\sqrt{1+\tfrac{16}{9}}=\tfrac53", 40), PANEL, -1.28)
        self.go(on(r), t=0.6)
        self.until_phrase("Արտադրյալը")
        prod = self.put(tex(r"\tfrac53\cdot0{,}003=0{,}005", 40, BLUE), PANEL, -2.35)
        self.go(on(prod), t=0.5)
        rings = self.new(around(five, 0.14, color=INK, width=2.4), around(prod, 0.14, color=INK, width=2.4))
        self.go(on(rings), t=0.5)
        self.finish_beat()
        self.answer_things = (five, f1, f2, pos, name, frac, r, prod, rings)

    def b_slope(self):
        pl = self.pl
        a, b, c = self.ends_ab
        self.beat("slope")
        q = self.put(tex(r"\frac{\Delta y}{\Delta x}=\ ?", 44, ORANGE), PANEL, 2.75)
        self.go(off(*self.answer_things, *self.arrows), t=0.4)
        self.go(on(q), t=0.4)
        self.until_phrase("Լագրանժի թեորեմով")
        eq = self.put(parts((r"\frac{\Delta y}{\Delta x}", ORANGE), ("=", INK), ("f'(c)", INK), size=44), PANEL, 2.75)
        name = self.put(words(W["lagrange"], 26), PANEL, 3.48)
        cond = self.new(rows(W["lagrange_if"], PANEL, 1.88, 23, MUTED, 0.36))
        self.go(off(q), on(eq, name, cond), t=0.6)
        self.until_phrase("լարի ծայրերի միջև")
        between = self.put(tex("x_1<c<x_2", 40), PANEL, 0.82)
        nums = self.put(tex(r"x_1\approx0{,}7985\,,\ \ x_2\approx0{,}8015", 30, MUTED), PANEL, 0.28)
        drop = self.new(still(dashes(pl.at(0.8, 0.6) - [0, 0.09], pl.at(0.8, 0)), stroke=(INK, 2.6)), tex("c", 36).move_to([*(pl.at(0.8, 0) + [0, -0.36]), 0]))
        self.go(on(between, nums, drop), t=0.6)
        self.until_phrase("շոշափողը զուգահեռ է")
        tan = pl.seg(lambda v: tangent_ends(0.8, 0.6, -4 / 3, 1.55, pl), INK, 4.5, 0.5)
        way = pl.at(0.6, -0.8) - pl.at(0, 0)
        p = pl.at(0.8, 0.6) - 0.95 * way / np.linalg.norm(way)
        marks = self.new(chevron(p, way), chevron((a + b) / 2, b - a))
        fx = self.put(tex(r"f(x)=\sqrt{1-x^2}", 36), PANEL, -0.70)
        fd = self.put(tex(r"f'(0{,}8)=-\tfrac43", 36), PANEL, -1.40)
        self.go(on(tan, marks), {self.curve.op: 0.5}, off(self.where), t=0.7)
        self.go(on(fx, fd), t=0.5)
        self.until_phrase("ինչ էր պակասում")
        self.go({self.leg_1.op: 0.0, self.leg_2.op: 0.0}, t=0.35)
        self.go(on(self.leg_1, self.leg_2), t=0.35)
        self.until_phrase("հենց կորից")
        self.go(off(self.leg_1, self.leg_2), {tan.k.lit: 1.2}, t=0.5)
        self.go({tan.k.lit: 0.0}, t=0.5)
        self.finish_beat()

    # ================================================================ the integral

    def b_integral(self):
        self.clear_all()
        self.pl = pl = Plot((-6.20, -0.85, -2.60, 2.55), (0, 3), (0, 2.6))
        axes = pl.axes(((0, "a"), (3, "b")), (), (None, None), over=0.3)
        curve = pl.graph(lambda x, v: hump(x)[..., 1], 0, 3, INK, 4.5, 0.3)
        ts = np.linspace(0, 3, 4)
        first = Broken(pl, hump, ts, width=4.0, glow=0.0)
        blue = Broken(pl, hump, ts)
        self.layers(axes, curve, first, blue)
        self.beat("integral")
        self.go(on(axes, curve), t=0.6)
        self.until_phrase("բոլոր լարերը")
        blue.k.upto.set_value(0.0)
        self.go({blue.op: win(1.0, 0.0, 0.05), blue.k.upto: 3.0}, t=1.0)
        blue.k.upto.set_value(1e9)
        x = 0.05
        total = self.put(tex(r"p=\sum\sqrt{1+f'(c_i)^2}\cdot\Delta x_i", 40), x, 2.95, 6.6)
        self.go(on(total), t=0.5)
        self.until_phrase("Ռիմանի գումար")
        cs = [meeting(p, q) for p, q in zip(ts[:-1], ts[1:])]
        pts = [hump(c) for c in cs]
        at_c = self.new(*[still(dashes(pl.at(c, 0), pl.at(*p)), stroke=(MUTED, 2.4)) for c, p in zip(cs, pts)],
                        *[tex(f"c_{i + 1}", 32).move_to([*(pl.at(c, 0) + [0, -0.34]), 0]) for i, c in enumerate(cs)])
        name = self.put(words(W["riemann"], 24, MUTED), x, 3.62, 3.0)
        self.go(on(at_c, name), t=0.6)
        self.until_phrase("ածանցյալն անընդհատ է")
        cond = self.put(words(W["cont"], 26), x, 2.12, 6.6)
        lam = self.put(tex(r"\lambda=\max\Delta x_i", 32, MUTED), cond.get_right()[0] + 0.45, 2.10, 2.3)
        self.go(on(cond), t=0.5)
        self.until_phrase("տրոհումը մանրացնելիս")
        self.go(off(at_c), t=0.3)
        whole = self.put(parts(("I", INK), (r"=\int_a^b\sqrt{1+f'(x)^2}\,dx", INK), size=44), x + 1.35, 1.05, 5.3)
        way = self.new(still(arrow([x + 0.35, 1.72], [x + 0.35, 0.55], 0.2), stroke=(INK, 4)), tex(r"\lambda\to0", 30, MUTED).move_to([x + 0.88, 1.42, 0]))
        self.go(on(way, lam), t=0.3)
        self.pull(blue, 0.8, {whole.op: win(1.0, 0.4, 1.0)})
        self.pull(blue, 0.7)
        self.pull(blue, 0.7)
        self.until_phrase("ոչ մի բեկյալ")
        l1 = self.put(tex(r"p(P)\le p(P_k)", 40), x, -0.35, 6.6)
        what = self.put(words(W["refine"], 24, MUTED), l1.get_right()[0] + 0.45, -0.35, 3.8)
        first.op.set_value(0.0)
        mid = (hump(ts[1]) + hump(ts[2])) / 2
        names = self.new(tex("P", 34, BLUE).move_to([*(pl.at(*mid) + [0.05, -0.32]), 0]), tex("P_k", 34, BLUE).move_to([*(pl.at(*hump(2.35)) + [0.42, 0.22]), 0]))
        self.go({first.op: 0.6, blue.k.lit: 0.8}, on(l1, what, names), t=0.6)
        self.go({blue.k.lit: 0.0}, t=0.4)
        self.until_phrase("ուրեմն ոչ մեկի")
        l2 = self.put(tex(r"p(P_k)\to I", 40), x, -1.05, 6.6)
        self.go(on(l2), t=0.5)
        self.until_phrase("ինտեգրալից մեծ չէ")
        l3 = self.put(tex(r"\Rightarrow\ \ p(P)\le I", 40), l2.get_right()[0] + 0.40, -1.05, 4.0)
        self.go(on(l3), t=0.5)
        self.until_phrase("ճշգրիտ վերին եզրն է")
        end = self.put(tex(r"l=\sup p=I", 48), x + 0.2, -2.20, 6.0)
        say = self.put(words(W["graph_length"], 25), end.get_right()[0] + 0.35, -2.20, 6.60 - end.get_right()[0] - 0.35)
        ring = self.new(frame(x - 0.02, say.get_right()[0] + 0.22, -2.62, -1.78, INK, 2.6))
        self.go(on(end), t=0.6)
        self.until_phrase("գրաֆիկի երկարությունը")
        self.go(on(say, ring), {curve.k.lit: 1.0}, t=0.5)
        self.go({curve.k.lit: 0.0}, t=0.5)
        self.finish_beat(hold=1.5)

    # ================================================================ two errors

    def b_slip_ask(self):
        self.clear_all()
        self.pl = pl = Plot((-6.10, -1.55, -2.60, 1.95), (0, 1), (0, 1))
        self.box = self.new(still(corners(pl.at([0, 1, 1, 0, 0], [0, 0, 1, 1, 0])), stroke=(MUTED, 2.4, 0.9)))
        self.diag = pl.seg(lambda v: ((0, 0), (1, 1)), INK, 4.5, 0.35)
        self.red = Stairs(pl, diagonal, 2)

        def fill(s, v):
            # while a horizontal leg rises, the columns under it rise with it: what is left above them is the error at that moment
            h = self.red.k.h.get_value()
            p, m = pl.at(*self.red.on_curve().T), pl.at(*self.red.on_curve(self.red.level + 1)[1::2].T)
            floor = float(pl.Y(0))
            columns, gaps = [], []
            for u, k, w in zip(p[:-1], m, p[1:]):
                y = mix(u[1], k[1], h)
                columns += [box_path(u[0], w[0], floor, u[1]), box_path(k[0], w[0], u[1], y)]
                gaps += [corners([u, [k[0], u[1]], k, u]), corners([k, [w[0], k[1]], w, k]), box_path(k[0], w[0], y, k[1])]
            s["columns"].put(np.vstack(columns), fill=(RED, 0.16 * v.a * v.columns))
            s["gaps"].put(np.vstack(gaps), fill=(MUTED, 0.75 * v.a * v.gaps))
        self.areas = Drawn(fill, shapes=("columns", "gaps"), columns=0.0, gaps=0.0)
        self.layers(self.box, self.areas, self.diag, self.red)
        self.n_name, self.n_live = self.count(pl.at(0.08, 0.84), size=38)
        self.beat("slip_ask")
        self.go(on(self.box, self.diag, self.red, self.n_name, self.n_live), t=0.6)
        c1 = left_at(words(W["claim_1"], 27), -6.10, 3.52)
        c2 = left_at(words(W["claim_2"], 27), -6.10, 3.04)
        c3 = left_at(words(W["claim_enough"], 27), c2.get_right()[0] + 0.13, 3.04)
        c4 = left_at(words(W["claim_3"], 27), -6.10, 2.56)
        self.claim = [self.new(m) for m in (c1, c2, c3, c4)]
        self.until_phrase("մեկ աստիճանի սխալանքը")
        self.go(on(self.claim[0]), t=0.6)
        self.until_phrase("Մակերեսի համար")
        self.areas.op.set_value(1.0)
        self.go(on(self.claim[1], self.claim[2]), {self.areas.k.columns: 1.0, self.areas.k.gaps: win(1.0, 0.4, 1.0)}, t=0.9)
        self.until_phrase("ուրեմն բավական է")
        self.go(on(self.claim[3]), t=0.5)
        self.until_phrase("Մեկ աստիճանի երկու")
        self.glass = lens(lambda: pl.at(0.625, 0.625), lambda: 0.5 * R2 * 0.25 * pl.sx)
        diag, step, (a, c, b) = self.step_in_lens(0.72)
        tri = self.new(still(corners([a, c, b, a]), fill=(MUTED, 0.75)))
        self.lens_things = (self.glass, tri, diag, step)
        x = PANEL
        n1, n2 = self.put(words(W["area"], 24, MUTED), x, 2.12), self.put(words(W["size"], 24, MUTED), x, 0.58)
        e1 = left_at(parts((r"n\,\cdot", INK), (r"\frac{1}{2n^2}", INK), (r"=\ ?", INK), size=40), x, 1.42)
        e2 = left_at(parts((r"n\,\cdot", INK), (r"\frac{2-\sqrt2}{n}", INK), (r"=\ ?", INK), size=40), x, -0.12)
        self.one = [self.new(e1[1]), self.new(e2[1])]
        self.times = [self.new(e1[0], e1[2]), self.new(e2[0], e2[2])]
        self.go(on(*self.lens_things), t=0.6)
        self.go(on(n1, self.one[0]), t=0.4)
        self.go(on(n2, self.one[1]), t=0.4)
        self.until_phrase("Բազմապատկեք աստիճանների")
        self.go(on(*self.times), t=0.5)
        self.until_phrase("Ո՞ր ընդհանուր")
        q = self.new(rows(W["q4"], x, -1.05, 25, step=0.42))
        self.go(on(q), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think(W["compute"], 8)
        self.slip_things = (q,)
        self.e_at = (e1, e2)

    def b_slip_answer(self):
        self.beat("slip_answer")
        e1, e2 = self.e_at
        base, top = -0.95, 1.55
        bars = {}

        def bar(cx, color, height):
            def draw(s, v):
                h = height() * v.up
                s["bar"].put(corners([[cx - 0.36, base], [cx + 0.36, base], [cx + 0.36, base + h], [cx - 0.36, base + h], [cx - 0.36, base]]), fill=(color, 0.85 * v.a))
            return Drawn(draw, shapes=("bar",), up=0.0)
        # one scale for both: 2 - √2 is the full height; the error of the area is the grey area of this moment
        scale = (top - base) / (2 - R2)
        error = lambda: (1 - self.red.k.h.get_value() / 2) / (2 * self.red.n)  # noqa: E731
        bars["area"] = bar(-0.30, MUTED, lambda: scale * error())
        bars["size"] = bar(1.50, RED, lambda: top - base)
        floor = self.new(still(strokes([[-0.85, base]], [[2.10, base]]), stroke=(MUTED, 3)))
        names = self.new(words(W["area"], 22).move_to([-0.30, base - 0.32, 0]), words(W["size"], 22).move_to([1.50, base - 0.32, 0]))
        r1 = left_at(tex(r"=\frac{1}{2n}", 40), e1[1].get_right()[0] + 0.14, e1.get_center()[1])
        r1, r2 = self.new(r1), self.put(tex(r"=2-\sqrt2\approx0{,}59", 40), PANEL + 0.42, -1.02)
        # the amounts stand on the bars; that of the area rides down with its bar
        size = self.new(tex(r"\approx0{,}59", 34, RED).move_to([1.50, top + 0.30, 0]))
        amounts = [Shown(tex(rf"\tfrac{{1}}{{{2 * n}}}", 36), place=lambda: (-0.30, base + scale * error() * bars["area"].k.up.get_value() + 0.36)) for n in (4, 8, 16, 32)]
        nd = [self.new(e1[0].copy()), self.new(e2[0].copy())]
        self.go(off(*self.slip_things, *self.times), on(*nd), off(*self.lens_things), t=0.5)
        self.until_phrase("մակերեսի ընդհանուր")
        self.go(on(r1, floor, names, amounts[0]), {bars["area"].op: win(1.0, 0.0, 0.05), bars["area"].k.up: 1.0}, t=0.7)
        self.until_phrase("Իսկ երկարության սխալանքը")
        self.go(on(r2, size), {bars["size"].op: win(1.0, 0.0, 0.05), bars["size"].k.up: 1.0}, t=0.7)
        self.until_phrase("ցանկացած էն-ի դեպքում")
        self.refine(1.6, *swap(amounts[0], amounts[1]))
        self.until_phrase("Մեկ աստիճանի սխալանքը")
        self.refine(1.5, *swap(amounts[1], amounts[2]))
        self.until_phrase("աստիճաններն էլ են")
        self.refine(1.4, *swap(amounts[2], amounts[3]))
        self.until_phrase("Կարևորը դրանց գումարն է")
        word = self.claim[2]
        strike = self.new(still(strokes([[word.get_left()[0] - 0.05, word.get_center()[1] - 0.16]], [[word.get_right()[0] + 0.02, word.get_center()[1] + 0.16]]), stroke=(INK, 6)))
        self.allow_overlap(strike)                                           # struck out on purpose
        self.go(on(strike), {self.claim[3].op: 0.4}, t=0.5)
        self.finish_beat()

    # ================================================================ the final task

    def b_task_ask(self):
        self.clear_all()
        self.pl = pl = Plot((-6.05, -1.36, -2.70, 2.66), (0, 1.4), (0, 1.6))
        axes = pl.axes(((0, "0", -0.22), (4 / 3, r"\tfrac43")), (), (None, None), over=0.2)
        self.curve = pl.graph(lambda x, v: x**1.5, 0, 4 / 3, INK, 4.5, 0.35)
        self.layers(axes, self.curve)
        self.beat("task_ask")
        head = self.put(words(W["turn"], 32), PANEL, 3.35)
        self.go(on(axes, head), t=0.6)
        self.until_phrase("իքս անգամ արմատ")
        self.curve.k.u.set_value(0.0)
        f1 = self.put(tex(r"f(x)=x\sqrt x", 40), PANEL, 2.70)
        self.go({self.curve.op: win(1.0, 0.0, 0.08), self.curve.k.u: 1.0}, on(f1), t=1.0)
        self.until_phrase("զրոյից չորս երրորդ")
        seg = self.new(lit_line(strokes([pl.at(0, 0)], [pl.at(4 / 3, 0)]), INK, 5.0, 0.4))
        f2 = self.put(tex(r"0\le x\le\tfrac43", 32, MUTED), f1.get_right()[0] + 0.35, 2.70, 1.7)
        self.go(on(seg, f2), t=0.6)
        self.until_phrase("Ածանցյալն էկրանին է")
        f3 = self.put(tex(r"f'(x)=\tfrac32\sqrt x", 40), PANEL, 2.05)
        # one small piece of the graph near x = 0,64, where the slope is 1,2: right 1,25, up 1,5 in the lens
        spot = np.array([0.64, 0.512])
        a = LENS + [-1.00, -0.75]
        c, b = a + [1.25, 0], a + [1.25, 1.5]
        d = (b - a) / np.linalg.norm(b - a)
        glass = lens(lambda: pl.at(*spot), lambda: 0.085)
        band = self.new(still(clipped([a - 3 * d, b + 3 * d]), stroke=(INK, 17, 0.24)))
        legs = self.new(still(np.vstack([arrow(a, c, 0.17), arrow(c, b, 0.17)]), stroke=(ORANGE, 4.5)), tex("dx", 34, ORANGE).move_to([*((a + c) / 2 + [0, -0.27]), 0]),
                        tex(r"f'(x)\,dx", 32, ORANGE).move_to([*((c + b) / 2 + [0.68, -0.05]), 0]))
        self.go(on(f3), off(seg), t=0.4)
        self.go(on(glass, band, legs), t=0.6)
        self.until_phrase("Տրված երկու")
        self.f_a = self.put(tex(r"1)\ \ 1+\tfrac32\sqrt x", 44), PANEL, 0.92)
        self.f_b = self.put(tex(r"2)\ \ \sqrt{1+\tfrac94x}", 44), PANEL, 0.05)
        self.go(on(self.f_a), t=0.4)
        self.go(on(self.f_b), t=0.4)
        self.until_phrase("Ո՞րն է կորինը")
        q = self.put(words(W["q5"], 29), PANEL, -0.95)
        self.go(on(q), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think(W["think"], 8)
        self.task_things = (head, f1, f2, f3)
        self.zoom = (glass, band, legs)
        self.piece = (a, b, c)
        self.q5, self.seg = q, seg

    def b_task_answer(self):
        a, b, c = self.piece
        self.beat("task_answer")
        x = self.f_b.get_right()[0] + 0.40
        fb = self.put(tex(r"2)\ \ \sqrt{1+\tfrac94x}", 44, BLUE), PANEL, 0.05)
        yes = self.put(words(W["is_curve"], 29, BLUE), x, 0.05)
        tick = self.new(tex(r"\checkmark", 44).move_to([yes.get_right()[0] + 0.40, 0.05, 0]))
        self.go(off(self.f_b, self.q5), on(fb, yes, tick), t=0.5)
        self.until_phrase("Լարը ներքնաձիգն է")
        hyp = self.new(lit_line(strokes([a], [b]), BLUE, 5.0, 0.7))
        self.go(on(hyp), t=0.6)
        self.until_phrase("մեկ գումարած ածանցյալի")
        why = self.put(tex(r"1+\left(\tfrac32\sqrt x\right)^2=1+\tfrac94x", 38, BLUE), PANEL, -1.00)
        self.go(on(why), t=0.6)
        self.until_phrase("Իսկ առաջինը գումարում է")
        fa = self.put(tex(r"1)\ \ 1+\tfrac32\sqrt x", 44, RED), PANEL, 0.92)
        no = self.put(words(W["is_stairs"], 29, RED), fa.get_right()[0] + 0.30, 0.92, 6.82 - fa.get_right()[0] - 0.30)
        legs = self.new(lit_line(corners([a, c, b]), RED, 6.0, 0.7))
        self.go(off(self.f_a), on(fa, no, legs), t=0.7)
        self.finish_beat()
        self.answer_things = (fb, yes, tick, hyp, why, fa, no, legs)

    def b_task_number(self):
        self.beat("task_number")
        x = -0.55
        self.go(off(*self.task_things, *self.zoom, *self.answer_things), t=0.5)
        l1 = self.put(parts(("l=", INK), (r"\int_0^{4/3}\sqrt{1+\tfrac94x}\;dx", BLUE), size=46), x, 2.95, 7.0)
        self.go(on(l1), {self.curve.k.lit: 1.0}, t=0.6)
        self.go({self.curve.k.lit: 0.0}, t=0.5)
        self.until_phrase("նոր փոփոխական")
        u1 = self.put(tex(r"u=1+\tfrac94x\,,\qquad dx=\tfrac49\,du", 40), x, 1.75, 7.0)
        self.go(on(u1), t=0.6)
        self.until_phrase("հատվածի սկզբում")
        u2 = self.put(tex(r"x=0:\ \ u=1", 40), x, 0.95, 3.2)
        self.go(on(u2), t=0.5)
        self.until_phrase("վերջում՝ չորս")
        u3 = self.put(tex(r"x=\tfrac43:\ \ u=4", 40), x + 3.4, 0.95, 3.4)
        self.go(on(u3), t=0.5)
        self.until_phrase("Մնում է արմատի")
        l2 = self.put(tex(r"l=\tfrac49\int_1^4\sqrt u\;du", 44), x, -0.25, 7.0)
        self.go(on(l2), {u1.op: 0.45, u2.op: 0.45, u3.op: 0.45}, t=0.6)
        self.until_phrase("բազմապատկած չորս իններորդով")
        l3 = self.put(tex(r"=\tfrac{8}{27}\;u\sqrt u\;\Big|_1^4", 44), l2.get_right()[0] + 0.20, -0.25, 3.6)
        self.go(on(l3), t=0.6)
        self.until_phrase("Ստանում ենք")
        l4 = self.put(tex(r"=\tfrac{8}{27}\,(8-1)=\tfrac{56}{27}", 44), x + 0.25, -1.45, 7.0)
        self.go(on(l4), t=0.6)
        self.until_phrase("մոտ երկու ամբողջ յոթ")
        l5 = self.put(tex(r"\approx2{,}07", 50), l4.get_right()[0] + 0.50, -1.45, 3.0)
        ring = self.new(around(l5, 0.16, color=INK, width=2.6))
        self.go(on(l5, ring), t=0.5)
        self.finish_beat(hold=1.0)

    def b_task_check(self):
        pl = self.pl
        end = float(power(4 / 3)[1])
        self.beat("task_check")
        keep = [m for m in self.mobjects if getattr(m, "stays", False)]
        self.go({m.op: 0.0 for m in self.shown() if m not in keep}, t=0.5)
        ru = Ruler(0.35, -2.35, 2.45, 2, 3)
        chord = pl.seg(lambda v: ((0, 0), (4 / 3, end)), BLUE, 4.8, 0.45)
        size = float(np.hypot(4 / 3, end))
        self.until_phrase("Ծայրերը միացնող")
        chord.k.u.set_value(0.0)
        self.go({chord.op: win(1.0, 0.0, 0.08), chord.k.u: 1.0}, on(ru.line), t=0.9)
        m1 = ru.mark(size, BLUE)
        v1 = self.put(tex(r"\sqrt{\tfrac{112}{27}}\approx2{,}04", 38, BLUE), 1.0, float(ru.y(size)) - 0.10, 3.0)
        self.until_phrase("մոտ երկու ամբողջ չորս")
        self.go(on(m1, v1), t=0.6)
        self.until_phrase("կորը մի քիչ երկար է")
        m2 = ru.mark(56 / 27, INK, -1)
        v2 = ru.name(tex(r"2{,}07", 34), 56 / 27 + 0.03, -1)
        self.go(on(m2, v2), {self.curve.k.lit: 1.2}, t=0.6)
        self.go({self.curve.k.lit: 0.0}, t=0.5)
        self.until_phrase("առաջին ֆունկցիայի")
        x = 1.15
        i1 = self.put(tex(r"\int_0^{4/3}\!\left(1+\tfrac32\sqrt x\right)dx=\tfrac43+f\!\left(\tfrac43\right)", 38, RED), x, 0.95, 5.6)
        red = Stairs(pl, power, 2, to=(4 / 3, 0.0))
        self.under(red, self.curve)
        self.go(on(red, i1), t=0.6)
        self.go({red.k.ph: 1.0, red.k.pv: 1.0}, t=1.3, rate=ease_in_out_sine)
        self.until_phrase("մոտ երկու ամբողջ ութսունյոթ")
        top = 4 / 3 + end
        m3, v3 = ru.mark(top, RED), self.put(tex(r"\approx2{,}87", 40, RED), 1.0, float(ru.y(top)), 3.0)
        self.go(on(m3, v3), t=0.5)
        self.go({red.k.ph: 0.0, red.k.pv: 0.0}, t=0.9, rate=ease_in_out_sine)
        self.until_phrase("Գումարի արմատն")
        chain = self.put(tex(r"2{,}04<2{,}07<2{,}87", 34, MUTED), 4.05, float(ru.y(top)), 2.7)
        ineq = self.put(tex(r"\sqrt{a^2+b^2}<a+b", 40), 3.75, -0.55, 3.0)
        self.go(on(ineq, chain), t=0.5)
        self.until_phrase("լարն իր աստիճանը չէ")
        tri = self.triangle(1.75, -1.05)
        self.go(on(tri), t=0.5)
        self.finish_beat()

    # ================================================================ takeaway and the question

    def card(self):
        """The takeaway card in the size it has at the end: three rows, 6 wide, words of size 22; its middle is the origin."""
        left, text = -3.0, -1.62
        r1 = VGroup(rows(W["take_1"], text, 2.32, 22, step=0.38, width=4.62))
        p = Plot((left, left + 1.05, 1.58, 2.63), (0, 1), (0, 1))
        s = Stairs(p, diagonal, 2)
        q = s.vertices()
        r1.add(still(corners(p.at([0, 1], [0, 1])), stroke=(INK, 3)), lit_line(corners(p.at(*q.T)), RED, 3.2, 0.3))
        r1.add(left_at(parts((r"2", RED), (r"\ne", INK), (r"\sqrt2", INK), size=32), text, 1.45))
        p = Plot((left, left + 1.05, -0.62, 0.43), (0, 1), (0, 1))
        t = np.linspace(0, HALF_PI, 40)
        r2 = VGroup(rows(W["take_2"], text, 0.78, 22, step=0.36, width=4.62), left_at(words(W["take_if"], 23), text, -0.36), left_at(words(W["take_then"], 23), text, -0.76))
        v = p.at(*arc(np.linspace(0, HALF_PI, 4)).T)
        r2.add(still(corners(p.at(*arc(t).T)), stroke=(INK, 3)), lit_line(corners(v), BLUE, 3.4, 0.3), still(np.vstack([discs(*w, 0.05) for w in v]), fill=(BLUE, 1)))
        p = Plot((left, left + 1.05, -2.50, -1.55), (0, 3), (0, 2.6))
        g = hump(np.linspace(0, 3, 40))
        r3 = VGroup(rows(W["take_3"], text, -1.42, 22, step=0.38, width=4.62), left_at(tex(r"l=\int_a^b\sqrt{1+f'(x)^2}\,dx", 34), text, -2.42))
        r3.add(still(corners(p.at(*g.T)), stroke=(INK, 3.2)), still(strokes([[left - 0.02, -2.50]], [[left + 1.10, -2.50]]), stroke=(MUTED, 2.4)))
        ring = frame(left - 0.22, 3.12, -1.02, 1.02, INK, 2.4)
        return r1, VGroup(r2, ring), r3

    BIG, SMALL_AT = 1.32, np.array([-3.45, 0.30, 0])

    def b_takeaway(self):
        self.clear_all()
        self.beat("takeaway")
        parts_ = self.card()
        for m in parts_:
            m.scale(self.BIG, about_point=np.zeros(3))
        # strokes keep their width when scaled: fine for these small pictures
        r1, r2, r3 = self.rows_ = [self.new(m) for m in parts_]
        self.until_phrase("Իրար մոտ կորերը")
        self.go(on(r1), t=0.7)
        self.until_phrase("Կորի երկարությունը ներգծած")
        self.go(on(r2), t=0.7)
        self.until_phrase("ածանցյալն անընդհատ է")
        self.go(on(r3), t=0.7)
        self.finish_beat()

    def b_closing(self):
        self.beat("closing")
        x = 0.35
        pl = Plot((x + 0.35, 6.35, -2.05, 1.75), (0, 1), (-1, 1))
        axes = pl.axes(((1, "1"),), ((1, "1"), (-1, "-1")), (None, None), over=0.25)
        head = self.put(words(W["home"], 27), x, 3.50, 6.5)
        self.until_phrase("Մի հարց տանը")
        self.go(*[m.animate.scale(1 / self.BIG, about_point=np.zeros(3)).shift(self.SMALL_AT) for m in self.rows_], {head.op: win(1.0, 0.5, 1.0)}, t=1.3)
        self.until_phrase("Ահա ֆունկցիա")
        f1 = self.put(tex(r"f(x)=x\,\sin\frac{\pi}{2x}\,,\ \ 0<x\le1", 36), x, 2.72, 4.6)
        f2 = self.put(tex("f(0)=0", 36), f1.get_right()[0] + 0.45, 2.72, 1.6)
        self.go(on(f1, f2, axes), t=0.7)
        s = np.arange(1.0, 50.0, 0.02)                                       # x = 1/s: evenly along the swings
        data = np.stack([1 / s, np.sin(np.pi * s / 2) / s], 1)
        pts = pl.at(*data.T)

        def draw(sh, v):
            k = int(np.searchsorted(s, 1 / max(1 - v.u, 0.0201)))
            sh["line"].put(corners(pts[:max(2, k)]), INK, 3.6, v.a, glow=0.25)
            sh["zero"].put(discs(*pl.at(0, 0), 0.075), fill=(INK, v.a * v.zero))
        graph = Drawn(draw, shapes=("zero",), glows=("line",), u=0.0, zero=0.0)
        self.until_phrase("Այն անընդհատ է")
        self.go({graph.op: win(1.0, 0.0, 0.05), graph.k.u: 1.0}, {graph.k.zero: win(1.0, 0.85, 1.0)}, t=3.0, rate=ease_in_out_sine)
        self.until_phrase("երկու ուղղի միջև")
        lines_ = self.new(still(np.vstack([dashes(pl.at(0, 0), pl.at(1, 1)), dashes(pl.at(0, 0), pl.at(1, -1))]), stroke=(MUTED, 3)))
        self.go(on(lines_), t=0.6)
        self.until_phrase("Այս կորն ունի՞")
        ask = self.put(words(W["home_q"], 31), x, -2.68, 6.4)
        foot = self.put(words(W["comments"], 23, MUTED), x, -3.25, 6.4)
        src = self.new(rows(W["source"], -6.67, -3.32, 20, MUTED, 0.34, 6.3))
        self.go(on(ask), t=0.5)
        self.go(on(foot, src), t=0.5)
        self.finish_beat(hold=2.0)
