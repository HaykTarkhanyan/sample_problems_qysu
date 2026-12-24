"""Does a sum depend on the order? Rearranging a series, for students who work along (script:
math_analysis/active_videos/rearrange/PLAN.md, version 2; narration/ma_rearrange.hy.json, 20 beats, five stops).

Ten numbers in any order; the usual order of 1 - 1/2 + 1/3 - ... as a walk; one plus and two minus (stop) gives half; the student
steers the sum to 1,5 (stop) and the machine goes on; does the rule reach 100 (stop); why it always works, Riemann's theorem; a friend's
slip with 1 - 1/4 + 1/9 - ... (stop), Dirichlet's theorem; three series (stop); takeaway; a question for the comments.

Steps (from animations/; everything heavy runs on the shared cloud bench, PY = the main checkout's .venv python):
    PY tools/non_essential/check_anchors.py scenes/ma_rearrange_narrated.py narration/ma_rearrange.hy.json
    PY tools/non_essential/draft_narration.py narration/ma_rearrange.hy.json
    NARRATION_DRAFT=1 PY tools/non_essential/layout_check.py scenes/ma_rearrange_narrated.py MaRearrangeNarrated
    NARRATION_DRAFT=1 MA_FROM=steer_ask MA_TO=run PY tools/render_check.py scenes/ma_rearrange_narrated.py MaRearrangeNarrated
MA_FROM / MA_TO show only those beats: the scene starts at the beginning of their chapter with skipped animations. About 8.5 min of
video with the draft clips. The drawing layer is in ma_rearrange_stage.py.
"""
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ma_rearrange_stage import *  # noqa: E402,F401,F403
from ma_rearrange_stage import (  # noqa: E402
    BLUE, INK, MUTED, NOTHING, ORANGE, PANEL, RED, RIGHT, Chips, Drawn, Live, RearrangeBase, Supplies, VGroup, Walk, around, boxes, check_at,
    corners, cross_at, dashes, discs, ease_in_out_sine, fit, frame, join, label, left_at, linear, lines, off, on, parts, path, series, smooth, span,
    strokes, term_tex, tex, win, words,
)

# ---------------------------------------------------------------- every Armenian word on the screen
W = {
    "title": "Կախվա՞ծ է գումարը հերթականությունից", "sum": "գումարը՝",
    "usual": "սովորական հերթականություն", "partial": "մասնակի գումարներ",
    # stops
    "think": "Դադար տվեք և մտածեք", "compute": "Դադար տվեք և հաշվեք", "choose": "Դադար տվեք և ընտրեք",
    "what_sum": "Ի՞նչ կլինի գումարի հետ",
    "opt_sum": ("ա) կմնա նույնը", "բ) կփոքրանա", "գ) այլևս գոյություն չի ունենա"),
    "rearrangement": "շարքի տեղափոխություն՝ ամեն անդամը ճիշտ մեկ անգամ",
    "a_new": "$A'_n$՝ նոր շարքի մասնակի գումարները",
    "groups": "$n$ ամբողջական խումբ՝", "extra": "դրանից հետո՝ ամենաշատը ևս երկու անդամ",
    "new": "նոր հերթականություն", "step_no": "քայլի համարը", "end": "վերջ",
    # steering
    "plus": "դրական անդամներ", "minus": "բացասական անդամներ", "left_steps": "Ո՞ր քայլերն են դեպի ձախ",
    "step": "քայլը", "distance": "հեռավորությունը", "last_cross": ("$c_n$՝ վերջին քայլը,", "որով կետն անցավ $\\tfrac32$-ից"),
    "pass_100": "Կանցնի՞ գումարը $100$-ից",
    "opt_100": ("ա) այո", "բ) ոչ, անդամները չափազանց փոքր են", "գ) միայն եթե հրաժարվենք բացասականներից"),
    "hint": "Հուշում՝", "p_k": "$p_k$՝ $k$-րդ դրական անդամը", "until_100": "մինչև $100$՝",
    "r_terms": "$r$ անդամ, յուրաքանչյուրը մեծ է $\\tfrac1{4r}$-ից", "endless": "անսպառ պաշար", "endless_1": "անսպառ", "steps": "քայլ",
    # Riemann
    "k_m": "$k$ դրական, $m$ բացասական", "conditional": "պայմանական զուգամետ", "riemann": "Թեորեմ 4.3 (Ռիման)", "if_cond": "Եթե շարքը պայմանական զուգամետ է,",
    "for_any": "ցանկացած թվի համար", "exists": "գոյություն ունի տեղափոխություն", "whose": "որի գումարը՝",
    "zeros": ("Զրոյի հավասար անդամները, եթե կան,", "ավելացնում ենք հերթով. գումարը չի փոխվում"),
    # the slip
    "slip": "Գտեք սխալը", "claim": "«Դրականները միասին 1-ից մեծ են, ուրեմն շարքի գումարը կդարձնեմ 1»",
    "all_plus": "բոլոր դրականները՝", "taken": "արդեն վերցրել ենք՝", "point": "կետը՝", "rest": "մնացել է՝", "missing": "պակասում է՝",
    "no_rearr": "տեղափոխություն չէ",
    # Dirichlet
    "same_q": "նույնը՝ $Q$-ի համար", "lit": "$P'_n$՝ լուսավորված անդամների գումարը", "absolute": "բացարձակ զուգամետ", "dirichlet": "Թեորեմ 4.2 (Դիրիխլե)",
    "if_abs": ("Բացարձակ զուգամետ շարքի ցանկացած տեղափոխություն", "նույնպես բացարձակ զուգամետ է, և $A'=A$"),
    # the task
    "last": "Վերջին խնդիրը", "col_p": "դրականները՝ $P$", "col_q": "բացասականների մոդուլները՝ $Q$",
    "which": "Որո՞նց գումարը կարող է լինել $\\tfrac32$",
    "only_plus": "միայն դրականները", "all_terms": "բոլոր անդամները", "any_order": "ցանկացած հերթականությամբ՝",
    # takeaway
    "sum_up": "Ամփոփում",
    "take_1": ("Շարքի գումարը սահման է՝ $A=\\lim A_n$,", "հերթականությունը կարող է կարևոր լինել"),
    "take_2": ("Պայմանական զուգամետ՝ $|a_1|+|a_2|+\\dots=+\\infty$,", "պաշարներն անսպառ են, $a_n\\to0$"),
    "take_2b": "ցանկացած գումար՝ $\\alpha\\in\\mathbb{R}$",
    "take_3": ("Բացարձակ զուգամետ՝ $|a_1|+|a_2|+\\dots<+\\infty$,", "պաշարները վերջավոր են"),
    "take_3b": "միշտ նույն գումարը՝ $P-Q$",
    # closing
    "home": "Մի հարց տանը մտածելու համար", "in_order": "Ի՞նչ հերթականությամբ՝", "each_once": "ամեն անդամը ճիշտ մեկ անգամ",
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
}

BEATS = ["hook", "walker", "reorder_ask", "reorder_answer", "same_terms", "steer_ask", "steer_answer", "run", "overshoot", "hundred_ask",
         "hundred_answer", "why_all", "riemann", "slip_ask", "slip_answer", "dirichlet", "task_ask", "task_answer", "takeaway", "closing"]
CHAPTERS = ["hook", "walker", "reorder_ask", "steer_ask", "hundred_ask", "why_all", "riemann", "slip_ask", "dirichlet", "task_ask",
            "takeaway"]                                    # they start from an empty screen


# ---------------------------------------------------------------- the walks (numbers: math_analysis/active_videos/rearrange/check_numbers.py)

def steer(target, plus, minus, n):
    """The rule of the video: at most the target -> the next plus, otherwise the next minus."""
    p = q = 1
    s, out = 0.0, []
    for _ in range(n):
        if s <= target + 1e-12:
            a, p = plus(p), p + 1
        else:
            a, q = -minus(q), q + 1
        s += a
        out.append(a)
    return out


def odd(k):
    return 1 / (2 * k - 1)


def even(k):
    return 1 / (2 * k)


USUAL = [(-1) ** (k + 1) / k for k in range(1, 61)]
NEW = [t for k in range(1, 21) for t in (odd(k), -even(2 * k - 1), -even(2 * k))]
TO_15 = steer(1.5, odd, even, 90)
TO_0 = steer(0.0, odd, even, 20)
TO_1 = steer(1.0, lambda k: odd(k) ** 2, lambda k: even(k) ** 2, 12)
LN2 = np.log(2)
P, Q = np.pi**2 / 8, np.pi**2 / 24
assert [t > 0 for t in TO_15[:6]] == [True, True, True, False, True, True] and sum(t < 0 for t in TO_1) == 1
assert abs(sum(TO_0[:5]) + 1 / 24) < 1e-12


class MaRearrangeNarrated(RearrangeBase):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_rearrange"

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

    def text(self, key, x, y, size=26, color=INK, width=None):
        """Words (one line or several) with the left edge at x, first line at y."""
        t = W[key] if key in W else key
        m = lines(t, size, color) if isinstance(t, tuple) else words(t, size, color)
        if width:
            fit(m, width)
        first = m[0] if isinstance(t, tuple) else m
        m.shift([x - m.get_left()[0], y - first.get_center()[1], 0])
        return self.new(m)

    def math(self, s, x, y, size=38, color=INK, width=None):
        return self.new(left_at(tex(s, size, color) if isinstance(s, str) else s, x, y, width))

    def pair(self, key, s, x, y, size=24, fsize=40, color=INK, fcolor=None, gap=0.22, width=None):
        """Words and right after them a formula, as one plain group."""
        a = left_at(words(W[key], size, color), x, y)
        b = left_at(tex(s, fsize, fcolor or color), a.get_right()[0] + gap, y)
        return left_at(VGroup(a, b), x, y, width)

    # ================================================================ ten numbers

    def b_hook(self):
        n = 10
        pitch, y = 1.26, 0.85
        xs = -pitch * (n - 1) / 2 + pitch * np.arange(n)
        self.ten = c = Chips([(term_tex(k, k % 2 == 1), BLUE if k % 2 else ORANGE) for k in range(1, 17)], w=1.06, h=0.92, size=46)
        places = self.new(*[frame(x - 0.53, x + 0.53, y - 0.46, y + 0.46, MUTED, 1.8, 0.13) for x in xs])
        places.op.set_value(1.0)
        places.follow()
        self.add(places, c)                                                   # something is there from the first frame
        for i in range(16):
            c.put(i, x=xs[min(i, n - 1)], y=y)
        self.beat("hook")
        self.until_phrase("տասը թիվ")
        self.go(c.to(0, a=1.0), t=0.45)
        self.until_phrase("մինուս մեկ երկրորդ")
        self.go(c.to(1, a=1.0), t=0.45)
        self.until_phrase("մեկ երրորդ")
        self.go(c.to(2, a=1.0), t=0.45)
        self.until_phrase("և այդպես")
        t = self.left("Ինչպես էլ խառնենք", cut=0.7)
        self.go({k: v for i in range(3, n) for k, v in c.to(i, a=1.0, when=((i - 3) / 8, (i - 1) / 8)).items()}, t=t)
        total = sum(USUAL[:10])
        value = self.new(VGroup(label(W["sum"], 32), tex(r"\approx 0{,}646", 48)).arrange(RIGHT, buff=0.3).move_to([0, -1.25, 0]))
        assert abs(total - 0.6456) < 1e-4
        self.go(on(value), {places.op: 0.0}, t=0.5)
        for order in ((3, 7, 0, 9, 5, 1, 8, 2, 6, 4), (8, 2, 5, 0, 6, 9, 3, 7, 1, 4)):
            what = {}
            for place, i in enumerate(order):
                what.update(c.to(i, x=xs[place]))
            lift = {c.y[i]: y + (0.55 if k % 2 else -0.55) for k, i in enumerate(order)}
            self.go(what, {k: win(v, 0.0, 0.5) for k, v in lift.items()}, t=0.75, rate=smooth)
            self.go({c.y[i]: y for i in range(n)}, t=0.35)
        self.until_phrase("անվերջ շարունակե՞նք")
        small, back = 0.70, 0.86
        x2 = -5.95 + back * np.arange(16)
        what = {}
        for i in range(n):
            what.update(c.to(i, x=x2[i], s=small, when=(0.0, 0.75)))
        for i in range(n, 15):
            c.put(i, x=x2[i] + 0.5, s=small)
            what.update(c.to(i, x=x2[i], a=0.85 - 0.16 * (i - n), when=(0.55 + 0.06 * (i - n), 0.72 + 0.06 * (i - n))))
        unknown = self.new(VGroup(label(W["sum"], 32), tex("?", 56)).arrange(RIGHT, buff=0.3).move_to([0, -1.25, 0]))
        self.go(what, {value.op: win(0.0, 0.0, 0.3), unknown.op: win(1.0, 0.5, 0.9)}, t=1.6)
        self.until_phrase("Կախվա՞ծ է")
        ask = self.new(label(W["title"], 38).move_to([0, 2.85, 0]))
        self.go(on(ask), t=0.7)
        self.finish_beat()

    # ================================================================ the usual order as a walk

    def b_walker(self):
        self.clear_all()
        self.w = w = Walk(USUAL, cx=-5.45, c=0.0, unit=6.9, goal=LN2, goal_tex="A", ticks=((0, "0"), (0.5, "0{,}5"), (1, "1")), right=2.0, names=20)
        read = Live(w.now, PANEL + 0.15, 3.25, name="A", count=w.count)
        self.layers(w, read)
        self.beat("walker")
        self.until_phrase("սովորական հերթականությունից")
        head = self.text("usual", -6.2, 3.45, 26, MUTED)
        self.go(on(w, head), t=0.7)
        self.until_phrase("աջ մեկով")
        self.go({w.k.n: 1}, on(read), t=1.0)
        self.until_phrase("ձախ՝ մեկ երկրորդով")
        self.go({w.k.n: 2}, t=1.0)
        self.until_phrase("աջ՝ մեկ երրորդով")
        self.go({w.k.n: 3}, t=1.0)
        self.until_phrase("ձախ՝ մեկ չորրորդով")
        self.go({w.k.n: 4}, t=1.0)
        self.until_phrase("Աջ կանգառները նվազում են")
        t = self.left("դրանց հեռավորությունը")
        a = min(0.8, (self.due("ձախերն աճում են") - self.renderer.time) / t)
        self.go({w.k.n: 16, w.k.env: win(1.0, 0.0, 0.3), w.k.envl: win(1.0, a, min(1, a + 0.3))}, t=t, rate=ease_in_out_sine)
        self.until_phrase("դրանց հեռավորությունը")
        gap = self.math(r"A_{2n+1}-A_{2n}=\frac{1}{2n+1}\to 0", PANEL + 0.15, 2.1, 38, width=4.2)
        self.go(on(gap), {w.k.n: 19}, t=1.0)
        self.until_phrase("մասնակի գումարները")
        def_ = self.math(r"A_n=a_1+a_2+\dots+a_n", PANEL + 0.15, 0.95, 38, width=4.2)
        name = self.text("partial", PANEL + 0.15, 0.40, 24, MUTED)
        self.go(on(def_, name), {w.k.n: 21}, t=0.8)
        self.until_phrase("ձգտում են մեկ թվի")
        lim = self.math(r"A_n\to A", PANEL + 0.15, -0.55, 42)
        self.go(on(lim), {w.k.goal: 1.0, w.k.n: 24}, t=0.9)
        self.until_phrase("լոգարիթմ երկու")
        val = self.math(r"A=\ln 2\approx 0{,}693", PANEL + 0.15, -1.45, 46)
        self.go(on(val), t=0.7)
        self.go({w.k.n: 30}, t=max(0.5, self._beat_end - self.renderer.time - 0.3), rate=linear)
        self.finish_beat()

    # ================================================================ one plus, two minus

    def rows_of_chips(self, ya, yb, pitch=1.09, x0=-6.0):
        """The usual row (12 chips) and nine chips that will form the new row; order: the new place of every chip."""
        qs = list(range(1, 13))
        self.a = Chips([(term_tex(q, q % 2 == 1), BLUE if q % 2 else ORANGE) for q in qs], w=0.94, h=0.80)
        self.order = [1, 2, 4, 3, 6, 8, 5, 10, 12]
        self.b = Chips([(term_tex(q, q % 2 == 1), BLUE if q % 2 else ORANGE) for q in self.order], w=0.94, h=0.80)
        self.px = x0 + pitch * np.arange(12)
        for i in range(12):
            self.a.put(i, x=self.px[i], y=ya, a=0.0)
        for j, q in enumerate(self.order):
            self.b.put(j, x=self.px[q - 1], y=ya, a=0.0)
        self.ya, self.yb = ya, yb

    def b_reorder_ask(self):
        self.clear_all()
        self.rows_of_chips(2.90, 1.45)
        a, b, px = self.a, self.b, self.px
        self.more_a = self.new(tex(r"\cdots", 44, MUTED).move_to([6.75, 2.90, 0]))
        self.more_b = self.new(tex(r"\cdots", 44, INK).move_to([px[9] - 0.25, 1.45, 0]))
        self.ticks_ = {q: self.new(check_at(px[q - 1], 3.60, 30, INK)) for q in self.order}
        self.add(a, b)
        self.beat("reorder_ask")
        self.go({k: v for i in range(12) for k, v in a.to(i, a=1.0, when=(i / 24, i / 24 + 0.4)).items()}, {self.more_a.op: win(1.0, 0.7, 1.0)}, t=1.3)
        self.until_phrase("այլ հերթականությամբ")
        self.go(off(), t=0.0)
        pattern = [self.new(frame(px[j] - 0.47, px[j] + 0.47, 1.05, 1.85, BLUE if j % 3 == 0 else ORANGE, 2.0, 0.13).set_stroke(opacity=0.55)) for j in range(9)]
        self.until_phrase("յուրաքանչյուր դրականից")
        self.go({m.op: win(1.0, 0.08 * j, 0.08 * j + 0.3) for j, m in enumerate(pattern)}, t=1.6)

        def fly(js, t):
            what = {}
            for n, j in enumerate(js):
                q = self.order[j]
                what[pattern[j].op] = win(0.0, min(0.8, n / (len(js) + 1.2) + 0.45), min(1.0, n / (len(js) + 1.2) + 0.7))
                s0, s1 = n / (len(js) + 1.2), min(1.0, n / (len(js) + 1.2) + 0.62)
                what.update(b.to(j, x=px[j], y=self.yb, when=(s0, s1)))
                what.update(b.to(j, a=1.0, when=(s0, s0 + 0.03)))
                what.update(a.to(q - 1, a=0.30, when=(s0, s0 + 0.2)))
                what[self.ticks_[q].op] = win(1.0, min(0.9, s0 + 0.3), min(1.0, s0 + 0.6))
            self.go(what, t=t)
        self.until_phrase("Մեկ, մինուս մեկ երկրորդ")
        fly((0, 1, 2), 2.8)
        self.until_phrase("Հետո մեկ երրորդ")
        fly((3, 4, 5), 2.8)
        self.until_phrase("ճիշտ մեկ անգամ", lead=1.0)
        note = self.text("rearrangement", -6.45, 0.55, 26, MUTED)
        fly((6, 7, 8), 1.6)
        self.go(on(note, self.more_b), t=0.6)
        self.until_phrase("Ի՞նչ կլինի գումարի հետ")
        ask = self.text("what_sum", -6.45, -0.40, 32)
        self.go(on(ask), t=0.6)
        self.opts = [self.text(t, -6.45, -1.25 - 0.75 * i, 28) for i, t in enumerate(W["opt_sum"])]
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(self.opts[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ կփոքրանա")
        self.go(on(self.opts[1]), t=0.5)
        self.until_phrase("Երրորդ՝ այլևս")
        self.go(on(self.opts[2]), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think(W["think"], 6)
        self.card = (ask, note)

    def b_reorder_answer(self):
        a, b, px = self.a, self.b, self.px
        self.beat("reorder_answer")
        right = self.opts[1]
        mark = self.new(around(right, 0.16), check_at(right.get_right()[0] + 0.55, right.get_center()[1], 48))
        self.allow_overlap(mark)
        self.go(on(mark), off(self.opts[0], self.opts[2]), t=0.5)
        self.until_phrase("միացնենք հաջորդ")
        top = 3.05
        self.go({k: v for i in range(12) for k, v in a.to(i, a=0.0).items()}, off(mark, right, *self.card, self.more_a, *self.ticks_.values()),
                {k: v for j in range(9) for k, v in b.to(j, y=top, when=(0.2, 1.0)).items()}, {self.more_b.op: 0.0}, t=0.9)
        self.remove(a)
        dots = [self.new(tex(r"\cdots", 44).move_to([px[9] - 0.25, y, 0])) for y in (top, 1.55, 0.10)]
        pairs = []
        for g in range(3):
            x0, x1 = px[3 * g] - 0.30, px[3 * g + 1] + 0.30
            pairs.append(self.new(path(corners([[x0, top - 0.52], [x0, top - 0.70], [x1, top - 0.70], [x1, top - 0.52]]), INK, 3)))
        # the third row: what the pairs leave, and the minus terms that are left over
        self.c = c = Chips([(term_tex(q, k % 2 == 0), ORANGE if k % 2 else BLUE) for k, q in enumerate((2, 4, 6, 8, 10, 12))], w=0.94, h=0.80)
        cx = [(px[3 * (k // 2)] + px[3 * (k // 2) + 1]) / 2 if k % 2 == 0 else px[3 * (k // 2) + 2] for k in range(6)]
        for k in range(6):
            c.put(k, x=cx[k], y=1.55 if k % 2 == 0 else top)
        self.add(c)
        eqs = [self.new(tex(s, 38).move_to([cx[2 * g], 0.75, 0])) for g, s in enumerate(
            (r"1-\tfrac12=\tfrac12", r"\tfrac13-\tfrac16=\tfrac16", r"\tfrac15-\tfrac{1}{10}=\tfrac{1}{10}"))]
        self.go(on(*pairs, dots[0]), t=0.6)
        self.until_phrase("Մեկ հանած մեկ երկրորդ")
        self.go(on(eqs[0]), c.to(0, a=1.0, when=(0.4, 1.0)), t=0.9)
        self.until_phrase("Մեկ երրորդ հանած")
        self.go(on(eqs[1]), c.to(2, a=1.0, when=(0.4, 1.0)), t=0.9)
        self.until_phrase("Ստացանք", lead=1.1)
        self.go(on(eqs[2]), c.to(4, a=1.0, when=(0.4, 1.0)), t=0.8)
        self.until_phrase("Ստացանք")
        for k in (1, 3, 5):
            c.put(k, a=1.0)
        self.go({k_: v for k in (1, 3, 5) for k_, v in c.to(k, y=1.55).items()}, off(*eqs), on(dots[1]), t=0.9)
        boxes_ = [self.new(frame(px[3 * g] - 0.52, px[3 * g + 2] + 0.52, 1.02, top + 0.50, INK, 2.2, 0.16)) for g in range(3)]
        self.allow_overlap(*boxes_)
        self.go(on(*boxes_, a=0.75), t=0.7)
        self.until_phrase("առաջին շարքն է")
        under = [r"\tfrac12\cdot 1", r"-\tfrac12\cdot\tfrac12", r"\tfrac12\cdot\tfrac13", r"-\tfrac12\cdot\tfrac14", r"\tfrac12\cdot\tfrac15", r"-\tfrac12\cdot\tfrac16"]
        halves = self.new(*[tex(s, 40, ORANGE if k % 2 else BLUE).move_to([cx[k], 0.10, 0]) for k, s in enumerate(under)])
        self.go(on(halves, dots[2]), t=0.7)
        self.until_phrase("բաժանած երկուսի")
        g1 = self.text("groups", -6.45, -0.85, 26, MUTED)
        f1 = self.math(r"A'_{3n}=\tfrac12\,A_{2n}", g1.get_right()[0] + 0.3, -0.85, 44)
        g0 = self.text("a_new", -6.45, -3.35, 22, MUTED)
        self.go(on(g1, f1, g0), t=0.6)
        self.finish_beat()
        g2 = self.text("extra", -6.45, -1.70, 26, MUTED)
        f2 = self.math(r"A'_{3n+1}-A'_{3n}=\tfrac{1}{2n+1}\to0,\qquad A'_{3n+2}-A'_{3n}=\tfrac{1}{4n+2}\to0", -6.45, -2.42, 38, width=9.6)
        self.go(on(g2, f2), {boxes_[2].op: 0.0}, {b.z[6]: win(1.18, 0.1, 0.5), b.z[7]: win(1.18, 0.5, 0.9)}, t=0.9)
        res = tex(r"A'=\tfrac12\,A", 50).move_to([5.0, -0.85, 0])
        out = self.new(res, around(res, 0.22))
        self.go(on(out), {b.z[6]: 1.0, b.z[7]: 1.0}, t=0.5)
        self.wait(0.6)

    # ================================================================ the same terms, other partial sums

    def b_same_terms(self):
        self.clear_all()
        self.rows_of_chips(3.10, 1.75)
        a, b, px = self.a, self.b, self.px
        for i in range(12):
            a.put(i, a=1.0)
        for j in range(9):
            b.put(j, x=px[j], y=1.75, a=1.0)
        self.add(a, b)
        a.op.set_value(0.0)
        b.op.set_value(0.0)

        def threads(s, v):
            for tag, color, sign in (("B", BLUE, 1), ("O", ORANGE, 0)):
                js = [j for j, q in enumerate(self.order) if q % 2 == sign]
                p0 = np.array([[px[self.order[j] - 1], 3.10 - 0.42] for j in js])
                p1 = np.array([[px[j], 1.75 + 0.42] for j in js])
                s[tag].put(strokes(p0, p0 + (p1 - p0) * v.u), stroke=(color, 2.6, 0.85 * v.a))
        th = Drawn(threads, shapes=("B", "O"), u=0.0)
        more = self.new(*[tex(r"\cdots", 44, MUTED).move_to([x, y, 0]) for x, y in ((6.75, 3.10), (px[9] - 0.25, 1.75))])
        # the graph: partial sum against the number of the step
        X = lambda n: -5.6 + 9.6 * np.asarray(n, float) / 42  # noqa: E731
        Y = lambda v: -3.25 + 4.0 * np.asarray(v, float)  # noqa: E731
        su, sn = np.cumsum(USUAL), np.cumsum(NEW)
        ax = path(join(strokes([[-5.6, -3.25], [-5.6, -3.25]], [[4.35, -3.25], [-5.6, 1.05]]), strokes([[-5.68, Y(1)]], [[-5.52, Y(1)]])), MUTED, 2.4, 0.9)
        axes = self.new(ax, tex("0", 30, MUTED).move_to([-5.9, -3.25, 0]), tex("1", 30, MUTED).move_to([-5.9, float(Y(1)), 0]))
        name_n = self.text("step_no", 4.5, -3.25, 22, MUTED, width=2.2)

        def dots(s, v):
            n = np.arange(1, int(v.nu) + 1)
            s["u"].put(discs(X(n), Y(su[n - 1]), 0.055) if len(n) else NOTHING, fill=(MUTED, v.a))
            s["ul"].put(corners(np.stack([X(n), Y(su[n - 1])], 1)) if len(n) > 1 else NOTHING, stroke=(MUTED, 1.6, 0.6 * v.a))
            n = np.arange(1, int(v.nn) + 1)
            plus = np.array(NEW)[n - 1] > 0
            s["nl"].put(corners(np.stack([X(n), Y(sn[n - 1])], 1)) if len(n) > 1 else NOTHING, stroke=(INK, 1.6, 0.6 * v.a))
            for tag, pick, color in (("B", plus, BLUE), ("O", ~plus, ORANGE)):
                s[tag].put(discs(X(n[pick]), Y(sn[n - 1][pick]), 0.065) if pick.any() else NOTHING, fill=(color, v.a))
        g = Drawn(dots, shapes=("ul", "u", "nl", "B", "O"), nu=0.0, nn=0.0)
        lim = [self.new(path(dashes([-5.6, float(Y(v))], [4.35, float(Y(v))], 0.13, 0.10), INK if k else MUTED, 2.4),
                        left_at(tex(s, 38, INK if k else MUTED), 4.50, float(Y(v)))) for k, (v, s) in enumerate(
            ((LN2, r"A\approx0{,}693"), (LN2 / 2, r"\tfrac12A\approx0{,}347")))]
        for m in lim:
            self.allow_overlap(m)
        self.beat("same_terms")
        self.go(on(a, b, more), t=0.6)
        self.until_phrase("ոչ մի անդամ չի կորել")
        self.go({th.op: win(1.0, 0.0, 0.15), th.k.u: 1.0}, t=1.4)
        self.until_phrase("մասնակի գումարների սահմանն է")
        self.layers(axes, *lim, g)
        t = self.left("հիմա ուրիշ են")
        self.go(on(axes, name_n), {g.op: win(1.0, 0.0, 0.1), g.k.nu: win(32, 0.1, 1.0, linear), lim[0].op: win(1.0, 0.55, 0.9)}, t=t)
        self.until_phrase("հիմա ուրիշ են")
        self.go({g.k.nn: win(32, 0.0, 1.0, linear), lim[1].op: win(1.0, 0.6, 1.0)}, t=min(2.0, self.left("Տասը թվի դեպքում", cut=0.1)))
        self.until_phrase("Տասը թվի դեպքում")
        ten = Chips([(term_tex(k, k % 2 == 1), BLUE if k % 2 else ORANGE) for k in range(1, 11)], w=0.94, h=0.80)
        for i in range(10):
            ten.put(i, x=px[i] - 0.1, y=2.65, a=1.0)
        ten.op.set_value(0.0)
        self.add(ten)
        stop = self.new(path(strokes([[px[9] + 0.55, 2.15]], [[px[9] + 0.55, 3.15]]), INK, 6), left_at(label(W["end"], 26), px[9] + 0.75, 2.65),
                        VGroup(label(W["sum"], 26), tex(r"\approx0{,}646", 40)).arrange(RIGHT, buff=0.2).move_to([-0.6, 1.75, 0]))
        self.go(off(a, b, th, more), {ten.op: win(1.0, 0.35, 1.0), stop.op: win(1.0, 0.6, 1.0)}, t=1.1)
        self.until_phrase("վերջ չկա")
        go_on = self.new(tex(r"\cdots", 50, INK).move_to([4.15, float(Y(LN2 / 2)) - 0.32, 0]), tex(r"\cdots", 50, MUTED).move_to([4.15, float(Y(LN2)) - 0.32, 0]))
        self.go(off(ten, stop), {g.k.nu: 40, g.k.nn: 40, go_on.op: win(1.0, 0.7, 1.0)}, t=1.2)
        self.finish_beat()

    # ================================================================ the student steers

    def steer_set(self, **knobs):
        """The number line with the wanted number 3/2, the two supplies on the right, the running sum."""
        self.w = w = Walk(TO_15, cx=0.75, c=1.5, unit=4.2, goal=1.5, goal_tex=r"\tfrac32", ticks=((0, "0"), (0.5, "0{,}5"), (1, "1")), left=-5.75, right=2.05,
                          names=26)
        for k, v in knobs.items():
            getattr(w.k, k).set_value(v)
        names = {(0, 2): r"1/5=0{,}2", (0, 3): r"1/7\approx0{,}143", (1, 0): r"1/2=0{,}5", (1, 1): r"1/4=0{,}25"}
        self.sp = Supplies(w, [odd(k) for k in range(1, 90)], [even(k) for k in range(1, 40)], ys=(1.38, -0.42), pitch=0.37, unit=4.2, names=names)
        self.read = Live(w.now, PANEL + 0.10, 3.50, count=w.count)
        self.heads = [self.new(left_at(label(W[k], 22, c), PANEL + 0.10, y)) for k, c, y in (("plus", BLUE, 1.76), ("minus", ORANGE, -0.04))]
        self.rule = [self.new(left_at(parts((r"A'_n\le\tfrac32:", INK), (r"\ +", BLUE), size=38), PANEL + 0.10, 2.90)),
                     self.new(left_at(parts((r"A'_n>\tfrac32:", INK), (r"\ -", ORANGE), size=38), PANEL + 0.10, 2.32))]
        self.layers(w, self.sp, self.read)
        return w

    def b_steer_ask(self):
        self.clear_all()
        w = self.steer_set()
        self.beat("steer_ask")
        self.go(on(w), t=0.7)
        self.until_phrase("ինքներս ընտրել")
        self.pulse(w.k.big, t=0.8)
        self.until_phrase("մեկուկես")
        self.go({w.k.goal: 1.0}, t=0.7)
        self.until_phrase("երկու պաշար")
        self.go(on(self.sp, *self.heads), t=0.8)
        self.until_phrase("մեծ չէ")
        self.go(on(self.rule[0]), t=0.6)
        self.until_phrase("եթե մեծ է")
        self.go(on(self.rule[1]), t=0.6)
        self.until_phrase("պաշարի հաջորդ անդամը")
        self.pulse(self.sp.k.lit, t=1.0)
        self.until_phrase("Առաջին երկու քայլն")
        w.k.fly.set_value(1.0)
        self.go({w.k.n: 2, self.read.op: win(1.0, 0.0, 0.2)}, t=max(2.2, self.left("Հաջորդ երեք քայլից", cut=0.1)), rate=linear)
        exact = self.math(r"A'_2=\tfrac43", 5.20, 3.50, 40)
        self.until_phrase("Հաջորդ երեք քայլից")
        self.q = [self.new(tex(rf"{i}.\ ?", 34).move_to([1.60, float(w.row(i)), 0])) for i in (3, 4, 5)]
        self.ask = self.text("left_steps", -6.45, -0.95, 30)
        self.go(on(exact, *self.q, self.ask), t=0.7)
        self.until_phrase("Դադար տվեք")
        self.think(W["compute"], 8)
        self.exact = exact

    def b_steer_answer(self):
        w = self.w
        self.beat("steer_answer")
        self.until_phrase("Միայն չորրորդը")
        marks = []
        for i, side in ((3, 1), (4, -1), (5, 1)):
            y = float(w.row(i))
            color = BLUE if side > 0 else ORANGE
            shaft = path(join(strokes([[1.75 - 0.25 * side, y]], [[1.75 + 0.25 * side, y]]),
                              corners([[1.75 + 0.10 * side, y + 0.10], [1.75 + 0.25 * side, y], [1.75 + 0.10 * side, y - 0.10]])), color, 5)
            marks.append(self.new(tex(rf"{i}.", 34).move_to([1.28, y, 0]), shaft))
        self.go(off(*self.q, self.ask, self.exact), on(*marks), t=0.6)
        self.until_phrase("Երրորդ քայլը")
        self.go({w.k.n: 3}, t=1.5, rate=linear)
        self.until_phrase("անցնում է մեկուկեսից")
        self.go({w.k.far: 1.0, w.k.big: 1.0}, t=0.4)
        self.go({w.k.big: 0.0}, t=0.4)
        self.until_phrase("մինուս մեկ երկրորդ")
        self.go({w.k.n: 4}, t=1.3, rate=linear)
        self.until_phrase("նորից դրականի")
        self.go({w.k.n: 5}, t=1.3, rate=linear)
        self.until_phrase("երրորդ քայլն արեց ձախ")
        y, x1, x0 = float(w.row(3)), float(w.X(4 / 3)), float(w.X(4 / 3 - 1 / 2))
        ghost = path(join(dashes([x0, y + 0.10], [x1, y + 0.10]), dashes([x0, y - 0.10], [x1, y - 0.10]), dashes([x0, y - 0.10], [x0, y + 0.10], 0.06, 0.05)), ORANGE, 2.6)
        why = tex(r"\tfrac43\le\tfrac32", 40)
        left_at(why, x0 - 1.35, y)
        wrong = self.new(ghost, why)
        no = self.new(cross_at((x0 + x1) / 2, y, 0.20))
        self.allow_overlap(no, wrong)
        self.go(on(wrong), t=0.6)
        self.go(on(no), t=0.4)
        self.until_phrase("անցնելը թույլատրված է")
        end = w.at(3)
        self.go(self.ripple(end, size=0.6), t=0.8)
        self.finish_beat()
        self.extra = [*marks, wrong, no]

    def b_run(self):
        w = self.w
        self.beat("run")
        w.k.fly.set_value(0.0)
        self.go(off(*self.extra), t=0.5)
        self.until_phrase("Եվս չորս քայլ աջ")
        self.go({w.k.n: 9}, t=self.left("նորից անցանք", least=1.4), rate=linear)
        self.until_phrase("նորից անցանք")
        size = self.math(r"\approx0{,}022", 1.10, 2.75, 32, RED)
        self.go(on(size), {w.k.big: 1.0}, t=0.4)
        self.go({w.k.big: 0.0}, t=0.4)
        self.until_phrase("Մինուս մեկ չորրորդ")
        self.go(off(size), {w.k.n: 10}, t=0.9)
        self.until_phrase("Հինգ քայլ աջ")
        self.go({w.k.n: 15}, t=self.left("մեկ քայլ ձախ", least=1.0), rate=linear)
        self.go({w.k.n: 16}, t=0.8)
        self.until_phrase("Նայեք՝ կետը")
        rest = max(3.0, self._beat_end - self.renderer.time)
        self.go({w.k.n: 41}, t=rest, rate=lambda u: 0.35 * u + 0.65 * u * u)
        self.finish_beat()
        self.wait(2.0)

    def b_overshoot(self):
        w = self.w
        self.beat("overshoot")
        w.k.last.set_value(41)
        self.until_phrase("Ինչո՞ւ է փոքրանում")
        self.go({w.k.last: 16, w.k.first: 8, w.k.unit: 11.0, w.k.point: 0.0, w.k.plumb: 0.0, w.k.far: 0.0, w.k.dy: 0.56, w.k.tall: 0.25}, off(self.sp, self.read, *self.heads, *self.rule), t=1.7)

        def brackets(i):
            y = float(w.row(i))
            a, b, g = float(w.X(w.s_[i - 1])), float(w.X(w.s_[i])), float(w.X(1.5))
            step = path(span(min(a, b), max(a, b), y + 0.245, 0.08), INK, 3.6)
            far = path(span(min(b, g), max(b, g), y - 0.245, 0.08), RED, 4.6)
            m = self.new(step, far)
            self.allow_overlap(m)
            return m
        x = PANEL + 0.10
        self.until_phrase("անցնելիս կետը")
        k1, k2 = brackets(9), brackets(10)
        f1 = self.math(parts((r"\tfrac{1}{15}", INK), (">", INK), (r"A'_9-\tfrac32\approx0{,}022", RED), size=40), x, 2.55, width=4.2)
        f2 = self.math(parts((r"\tfrac14", INK), (">", INK), (r"\tfrac32-A'_{10}\approx0{,}228", RED), size=40), x, 1.70, width=4.2)
        key = self.new(left_at(label(W["step"], 24), x, 3.25), left_at(label(W["distance"], 24, RED), x + 1.35, 3.25))
        self.go({w.k.f0: 9, w.k.f1: 9}, t=0.0)
        self.go({w.k.focus: 1.0}, on(k1, f1, key), t=0.7)
        self.until_phrase("ամենաշատն իր վերջին քայլի")
        self.go({w.k.f0: 10, w.k.f1: 10}, off(k1), on(k2, f2), t=0.6)
        self.until_phrase("Հետո շրջվում է")
        self.go({w.k.f0: 11, w.k.f1: 11}, off(k2), t=0.4)
        gen = self.math(parts((r"\left|A'_n-\tfrac32\right|", RED), (r"\le |c_n|", INK), size=42), x, 0.60, width=4.2)
        note = self.text("last_cross", x, -0.10, 24, MUTED, width=4.2)
        self.go({w.k.f1: win(15.4, 0.0, 1.0, linear), gen.op: win(1.0, 0.3, 0.6), note.op: win(1.0, 0.5, 0.8)}, t=self.left("քայլերը ձգտում են զրոյի", least=1.5, cut=0.1))
        self.until_phrase("քայլերը ձգտում են զրոյի")
        zero = self.math(r"a_n\to0", x, -1.45, 42)
        self.go(on(zero), {w.k.focus: 0.0}, t=0.6)
        self.until_phrase("միշտ նորից կանցնի՞")
        ask = self.new(tex("?", 80).move_to([1.45, -3.20, 0]))
        self.go(on(ask), t=0.6)
        self.finish_beat()

    # ================================================================ one hundred

    def b_hundred_ask(self):
        self.clear_all()
        self.beat("hundred_ask")
        y, x0, x1 = 2.75, -5.9, 5.9
        line = path(join(strokes([[x0 - 0.15, y]], [[x1 + 0.55, y]]), strokes([[x, y - 0.08] for x in (x0, 0, x1)], [[x, y + 0.08] for x in (x0, 0, x1)])), MUTED, 2.6)
        nums = [tex(s, 32, MUTED).move_to([x, y + 0.42, 0]) for x, s in ((x0, "0"), (0, "50"))]
        goal = self.new(path(dashes([x1, y + 0.12], [x1, y - 0.65], 0.13, 0.10), INK, 2.8), tex("100", 44).move_to([x1, y + 0.50, 0]))
        axis = self.new(line, *nums)
        unit = (x1 - x0) / 100
        step = self.new(path(boxes(x0, x0 + unit, y - 0.42, y - 0.22), BLUE, 0, fill=(BLUE, 0.94)), left_at(tex("1", 32, BLUE), x0 + unit + 0.12, y - 0.32))
        dot = Drawn(lambda s, v: s["dot"].put(x0, y, 0.095, INK, v.a), dots=("dot",))
        self.go(on(axis, dot), t=0.6)
        self.until_phrase("հարյուր")
        self.go(on(goal), t=0.6)
        self.until_phrase("գնալով փոքրանում են")
        ps = [self.new(tex(s, 42, BLUE).move_to([x, 1.35, 0])) for x, s in zip((-5.2, -2.0, 1.4, 5.0), (
            "p_1=1", r"p_{10}=\tfrac{1}{19}", r"p_{100}=\tfrac{1}{199}", r"p_{1000}=\tfrac{1}{1999}"))]
        what_p = self.new(left_at(words(W["p_k"], 22, MUTED), 1.15, 2.02, 4.0))
        self.go({m.op: win(1.0, 0.18 * i, 0.18 * i + 0.4) for i, m in enumerate(ps)}, on(step, what_p), t=1.5)
        self.until_phrase("գումարը կանցնի՞ հարյուրից")
        ask = self.text("pass_100", -6.45, 0.40, 32)
        self.go(on(ask), t=0.6)
        self.opts = [self.text(t, -6.45, -0.45 - 0.75 * i, 28, width=8.4) for i, t in enumerate(W["opt_100"])]
        self.until_phrase("Առաջին տարբերակ")
        self.go(on(self.opts[0]), t=0.5)
        self.until_phrase("Երկրորդ՝ ոչ")
        self.go(on(self.opts[1]), t=0.5)
        self.until_phrase("Երրորդ՝ միայն")
        self.go(on(self.opts[2]), t=0.5)
        self.until_phrase("Հուշումն")
        hint = self.new(left_at(label(W["hint"], 28), PANEL + 0.6, 0.02), left_at(tex(r"\tfrac15+\tfrac17\ \ ?\ \ \tfrac14", 50), PANEL + 0.6, -0.72))
        box_ = self.new(around(hint, 0.22, color=MUTED))
        self.allow_overlap(box_)
        self.go(on(hint, box_), t=0.6)
        self.until_phrase("Դադար տվեք")
        self.think(W["think"], 7)

    def b_hundred_answer(self):
        self.beat("hundred_answer")
        a, b, c = self.opts
        good = self.new(check_at(a.get_right()[0] + 0.5, a.get_center()[1], 48))
        bad = self.new(cross_at(b.get_right()[0] + 0.5, b.get_center()[1], 0.18))
        self.go(on(good), t=0.4)
        self.go(on(bad), t=0.4)
        self.until_phrase("խմբավորենք", lead=0.9)
        self.clear_all(0.5, keep=(c,))
        self.play(c.animate.shift([0, -3.10 - c.get_center()[1], 0]), c.op.animate.set_value(0.55), run_time=0.4)
        x0, u, h = -6.4, 7.6, 0.30
        rows = {}
        for r in range(4):
            first = 2**r + 1
            t = [odd(k) for k in range(first, 2 * first - 1)]
            e = x0 + u * np.concatenate([[0], np.cumsum(t)])
            y = 2.30 - 0.82 * r
            tiles = path(boxes(e[:-1] + 0.012, e[1:] - 0.012, y - h / 2, y + h / 2), BLUE, 0, fill=(BLUE, 0.94))
            quarter = frame(x0, x0 + u / 4, y - h / 2 - 0.07, y + h / 2 + 0.07, INK, 3.2, 0.04)
            at = (u / 8, u / 10, u / 18, None)[r]                              # inside one tile, so that no edge cuts the number
            rows[r] = (self.new(tiles), self.new(quarter, *([tex("1/4", 30, "#1b2430").move_to([x0 + at, y, 0])] if at else [])))
            self.allow_overlap(*rows[r])
        one = self.new(path(boxes(x0, x0 + u, 3.15 - h / 2, 3.15 + h / 2), BLUE, 0, fill=(BLUE, 0.94)), tex("1", 34, "#1b2430").move_to([x0 + u / 2, 3.15, 0]))
        self.go(on(one), t=0.4)
        fx = -3.35
        texts = [self.math(s, fx, 2.30 - 0.82 * r, 42, width=9.8) for r, s in enumerate((
            r"\tfrac13>\tfrac14", r"\tfrac15+\tfrac17>\tfrac28=\tfrac14",
            r"\tfrac19+\tfrac{1}{11}+\tfrac{1}{13}+\tfrac{1}{15}>\tfrac{4}{16}=\tfrac14"))]
        texts.append(self.text("r_terms", fx, 2.30 - 0.82 * 3, 26))

        def group(r):
            self.go(on(rows[r][0]), {rows[r][1].op: win(1.0, 0.3, 0.8), texts[r].op: win(1.0, 0.4, 1.0)}, t=0.9)
        self.until_phrase("Մեկ երրորդը մեծ է")
        group(0)
        self.until_phrase("Հաջորդ երկուսը")
        group(1)
        self.until_phrase("Հաջորդ չորսը")
        group(2)
        self.until_phrase("և այդպես շարունակ")
        group(3)
        self.until_phrase("Խմբերն անվերջ շատ են")
        yb = -1.05

        def chain(s, v):
            n = v.q
            unit = min(1.25, 12.6 / max(n, 1))
            m = np.arange(int(np.ceil(n)))
            e0, e1 = -6.4 + unit * m, -6.4 + unit * np.minimum(m + 1, n)
            s["fill"].put(boxes(e0, e1, yb - 0.13, yb + 0.13), fill=(BLUE, 0.32 * v.a))
            s["box"].put(boxes(e0, e1, yb - 0.13, yb + 0.13), stroke=(INK, 2.2 if unit > 0.3 else 1.4, v.a))
        ch = Drawn(chain, shapes=("fill", "box"), q=0.2)
        quarters = self.math(r"\tfrac14+\tfrac14+\tfrac14+\cdots", 3.70, -0.52, 38)
        self.go({ch.op: win(1.0, 0.0, 0.1), ch.k.q: 44, quarters.op: win(1.0, 0.1, 0.35)}, t=max(2.0, self.left("կանցնի ցանկացած թվից")), rate=lambda q: 0.25 * q + 0.75 * q**3)
        self.until_phrase("կանցնի ցանկացած թվից")
        pk = self.math(r"P_k=1+\tfrac13+\dots+\tfrac{1}{2k-1}\ \to\ +\infty", -6.4, -2.05, 44)
        self.go(on(pk), {ch.k.q: 70}, t=0.9)
        self.until_phrase("անսպառ")
        name = left_at(label(W["endless"], 30), pk.get_right()[0] + 0.55, -2.05)
        named = self.new(name, around(name, 0.18))
        self.allow_overlap(named)
        self.go(on(named), {ch.k.q: 80}, t=0.7)
        self.until_phrase("հարյուրից անցնելու")
        big = self.new(words(W["until_100"], 26, MUTED).move_to([4.95, 2.95, 0]), tex(r"\approx10^{86}", 66).move_to([4.95, 2.25, 0]), label(W["steps"], 30).move_to([4.95, 1.55, 0]))
        self.go(on(big), t=0.7)
        self.until_phrase("բացասականների հերթը")
        half = self.new(path(boxes(3.1, 3.1 + 3.4, -3.25, -2.95), ORANGE, 0, fill=(ORANGE, 0.94)), tex("-1/2", 30, "#1b2430").move_to([4.8, -3.10, 0]))
        no = self.new(cross_at(c.get_right()[0] + 0.45, -3.10, 0.18))
        self.go(on(half), {c.op: 1.0}, t=0.5)
        self.go(on(no), t=0.4)
        self.finish_beat()

    # ================================================================ why it always works

    def b_why_all(self):
        self.clear_all()
        w = self.steer_set(n=16, first=8, unit=11.0, goal=1.0)
        ends = []
        for y in (1.01, -0.79):
            m = left_at(label(W["endless_1"], 26), 5.05, y)
            ends.append(self.new(m, around(m, 0.14)))
        self.allow_overlap(*ends)
        self.beat("why_all")
        self.until_phrase("Բացասականների պաշարն")
        u, x0, pairs, texts = 5.2, -6.4, [], []
        for i, q in enumerate((2, 4, 6)):
            y = 2.95 - 0.95 * i
            pairs.append(self.new(path(boxes(x0, x0 + u / q, y + 0.03, y + 0.27), ORANGE, 0, fill=(ORANGE, 0.94)),
                                  path(boxes(x0, x0 + u / (q + 1), y - 0.27, y - 0.03), BLUE, 0, fill=(BLUE, 0.94))))
            texts.append(self.math(parts((rf"\tfrac1{q}", ORANGE), (">", INK), (rf"\tfrac1{q + 1}", BLUE), size=44), -3.2, y))
        qm = self.math(parts((r"Q_m=\tfrac12+\tfrac14+\dots+\tfrac{1}{2m}", ORANGE), (r">", INK), (r"P_{m+1}-1", BLUE), (r"\to+\infty", INK), size=42), x0, -0.35, width=8.4)
        self.go(on(self.sp, *self.heads, ends[0]), t=0.4)
        self.go({m.op: win(1.0, 0.2 * (i % 3), 0.2 * (i % 3) + 0.4) for i, m in enumerate(pairs + texts)}, {qm.op: win(1.0, 0.6, 1.0), ends[1].op: win(1.0, 0.7, 1.0)}, t=1.7)
        self.until_phrase("որքան էլ վերցնենք")
        self.go({w.k.n: 34}, t=self.left("մեկուկեսից անցնում է", least=1.5, cut=0.7), rate=smooth)
        self.go(off(*pairs, *texts, qm), t=0.5)
        self.until_phrase("մեկուկեսից անցնում է")
        w.k.point.set_value(1.0)
        self.go(on(w), {w.k.rings: 1.0}, t=0.6)
        self.go({w.k.n: 66}, t=self.left("անցնող քայլերը", least=2.0, cut=0.1), rate=linear)
        self.until_phrase("անցնող քայլերը")
        eps = self.math(r"\tfrac32\pm\varepsilon", -2.2, float(w.row(33)) - 0.25, 38)
        cn = self.math(r"c_n\to0", PANEL + 0.10, -2.15, 42)
        self.allow_overlap(eps)
        self.go({w.k.eps: 1.0, w.k.rings: 0.0}, on(cn, eps), t=0.8)
        self.until_phrase("ճիշտ մեկուկես")
        res = left_at(tex(r"A'=\tfrac32", 50), PANEL + 2.35, -2.15)
        out = self.new(res, around(res, 0.20))
        self.allow_overlap(out)
        self.go(on(out), t=0.6)
        self.finish_beat()

    # ================================================================ Riemann's theorem

    def b_riemann(self):
        self.clear_all()
        self.beat("riemann")
        x = -6.5
        f1 = self.math(r"A_n=P_k-Q_m\ \to\ A", x, 3.25, 40)
        km = self.new(left_at(words(W["k_m"], 22, MUTED), f1.get_right()[0] + 0.35, 3.25, 3.4))
        self.go(on(f1, km), t=0.6)
        self.until_phrase("անդամների մոդուլների")
        f2 = self.math(r"|a_1|+\dots+|a_n|=P_k+Q_m\ \to\ +\infty", x, 2.50, 40, width=6.6)
        self.go(on(f2), t=0.7)
        self.until_phrase("պայմանական զուգամետ")
        name = left_at(label(W["conditional"], 28), x + 0.15, 1.72)
        named = self.new(name, around(name, 0.15))
        self.allow_overlap(named)
        self.go(on(named), t=0.6)
        self.until_phrase("երկու պաշարն էլ անսպառ են")
        f3 = self.math(parts((r"\Rightarrow\ ", INK), (r"P_k\to+\infty", BLUE), (r",\ \ ", INK), (r"Q_m\to+\infty", ORANGE), size=40), x, 0.98, width=6.6)
        self.go(on(f3), t=0.7)
        self.until_phrase("Ռիմանի թեորեմն")
        bx, by = 0.95, 3.45
        card = self.new(frame(0.70, 6.80, 0.62, 3.78, INK, 2.4), left_at(label(W["riemann"], 28), bx, by))
        l1 = self.text("if_cond", bx, 2.90, 24, width=5.6)
        self.allow_overlap(card)
        self.go(on(card, l1), t=0.7)
        # "for any number": the same rule with three wanted numbers, one after the other
        tries = []
        for a in (1.7, 0.4, -0.6):
            m = Walk(steer(a, odd, even, 40), cx=-3.95, c=0.0, unit=2.25, y=-0.62, goal=a, goal_tex=r"\alpha", ticks=((-1, "-1"), (0, "0"), (1, "1")), left=-6.4, right=0.55,
                     floor=-3.55, dy=0.30, tall=0.16, axis=(-1.02, None), first_gap=0.30, goal_size=44)
            m.k.goal.set_value(1.0)
            tries.append(m)
        quick = lambda u: 0.3 * u + 0.7 * u * u  # noqa: E731
        self.until_phrase("ցանկացած թվի համար")
        l2 = self.new(left_at(tex(r"\forall\,\alpha\in\mathbb{R}", 40), bx, 2.35), left_at(label(W["for_any"], 22, MUTED), bx + 2.05, 2.35))
        self.go(on(l2, tries[0]), {tries[0].k.n: win(34, 0.15, 1.0, quick)}, t=self.left("գոյություն ունի", least=1.2, cut=0.05))
        self.until_phrase("գոյություն ունի")
        l3 = self.new(left_at(tex(r"\exists", 40), bx, 1.78), left_at(label(W["exists"], 24), bx + 0.45, 1.78))
        half = max(1.2, 0.5 * (self.due("հենց այդ թիվն է") - self.renderer.time) - 0.03)
        self.go(on(l3), {tries[0].op: win(0.0, 0.0, 0.2), tries[1].op: win(1.0, 0.08, 0.3), tries[1].k.n: win(34, 0.25, 1.0, quick)}, t=half)
        self.go({tries[1].op: win(0.0, 0.0, 0.2), tries[2].op: win(1.0, 0.08, 0.3), tries[2].k.n: win(34, 0.25, 1.0, quick)}, t=half)
        self.until_phrase("հենց այդ թիվն է")
        l4 = self.new(left_at(label(W["whose"], 24), bx, 1.12), left_at(tex(r"A'=\alpha", 48), bx + 2.35, 1.12))
        zeros = self.text("zeros", 0.72, 0.22, 22, MUTED, width=6.05)
        self.go(on(l4), t=0.6)
        self.go(on(zeros), t=0.5)
        self.until_phrase("զրոյի դեպքում")
        w = Walk(TO_0, cx=-4.55, c=0.0, unit=4.6, y=0.02, goal=0.0, goal_tex="0", ticks=((0.5, "0{,}5"), (1, "1")), left=-5.15, right=0.55, floor=-3.40, dy=0.31,
                 names=10, name_x=-6.10, tall=0.17, axis=(-0.13, None), first_gap=0.36, name_size=28, name_from=0.20)
        self.layers(w)
        w.k.goal.set_value(1.0)
        self.go({w.op: win(1.0, 0.3, 1.0)}, off(zeros, tries[2]), t=0.6)
        self.go({w.k.n: 5}, t=1.9, rate=linear)
        low = self.new(tex(r"-\tfrac{1}{24}", 34).move_to([-5.32, float(w.row(5)) - 0.02, 0]))
        self.allow_overlap(low)
        self.go(on(low), {w.k.big: 1.0}, t=0.35)
        self.go({w.k.big: 0.0}, t=0.35)
        gx = 1.05
        g1 = self.new(left_at(series("1", "-1/2", "-1/4", "-1/6", "-1/8", size=44, tail=None), gx, -0.45))
        g2 = self.new(left_at(series("+1/3", "-1/10", "-1/12", "-1/14", "-1/16", size=44, tail=None), gx, -1.25))
        self.until_phrase("չորս բացասական", lead=0.5)
        self.go(on(g1), {w.k.n: 10}, {g2.op: win(1.0, 0.6, 1.0)}, t=1.7, rate=linear)
        self.until_phrase("գումարը զրո է")
        res = left_at(tex(r"A'=0", 54), gx + 1.5, -2.40)
        out = self.new(left_at(tex(r"+\ \cdots", 44), gx, -2.40), res, around(res, 0.20))
        self.allow_overlap(out)
        self.go(on(out), t=0.6)
        self.finish_beat(hold=1.0)

    # ================================================================ the friend's slip

    def b_slip_ask(self):
        self.clear_all()
        self.beat("slip_ask")
        head = self.new(left_at(label(W["slip"], 34), -6.45, 3.45))
        self.go(on(head), t=0.5)
        # the terms as chips: large in the middle while they are read, then small along the lower edge
        self.terms = chips = Chips([(("-" if k % 2 else "") + ("1" if k == 0 else rf"\tfrac{{1}}{{{(k + 1) ** 2}}}"), ORANGE if k % 2 else BLUE) for k in range(7)], w=0.94, h=0.80)
        for k in range(7):
            chips.put(k, x=-4.35 + 1.32 * k, y=0.75, s=1.25)
        more = self.new(tex(r"\cdots", 52, MUTED).move_to([4.95, 0.75, 0]))
        self.add(chips)
        self.until_phrase("ուրիշ շարք")
        self.go({q: v for k in range(7) for q, v in chips.to(k, a=1.0, when=(0.13 * k, 0.13 * k + 0.2)).items()}, {more.op: win(1.0, 0.85, 1.0)},
                t=self.left("Ընկերս ասում է", cut=0.4))
        self.until_phrase("Ընկերս ասում է")
        claim = fit(words(W["claim"], 26), 11.7)
        claim.move_to([-0.20, 2.62, 0])
        self.claim = self.new(claim, around(claim, 0.20, color=MUTED))
        self.allow_overlap(self.claim)
        cx = -4.95 + 1.04 * np.arange(7)
        self.cx = cx
        self.go({q: v for k in range(7) for q, v in chips.to(k, x=cx[k], y=-3.00, s=0.92).items()}, off(more), {self.claim.op: win(1.0, 0.4, 1.0)}, t=1.0)
        # the positive supply as one bar in the scale of the number line
        self.w = w = Walk(TO_1, cx=-0.9, c=1.0, unit=4.5, y=1.40, goal=1.0, goal_tex="1", ticks=((0, "0"), (0.5, "0{,}5")), left=-5.75, right=0.75, floor=-0.75, dy=0.40,
                          names=8, goal_size=36, goal_low=0.10)
        bar_y, x0 = -1.35, float(w.X(0))
        sizes = np.array([odd(k) ** 2 for k in range(1, 40)])
        e = x0 + 4.5 * np.concatenate([[0], np.cumsum(sizes)])

        def supply(s, v):
            k = int(round(v.used))
            s["used"].put(boxes(e[:k] + 0.01, e[1:k + 1] - 0.01, bar_y - 0.15, bar_y + 0.15) if k else NOTHING, fill=(MUTED, 0.55 * v.a))
            s["left"].put(boxes(e[k:-1] + 0.004, e[k + 1:] - 0.004, bar_y - 0.15, bar_y + 0.15), fill=(BLUE, 0.94 * v.a))
            s["frame"].put(boxes(x0, x0 + 4.5 * P, bar_y - 0.20, bar_y + 0.20), stroke=(INK, 2.2, v.a))
        self.bar = Drawn(supply, shapes=("used", "left", "frame"), used=0.0)
        self.until_phrase("մոտ մեկ ամբողջ քսաներեք")
        tx = 1.55
        all_ = self.new(self.pair("all_plus", r"P\approx1{,}23", x0, -0.82, color=BLUE))
        self.go(on(self.bar, all_), t=0.7)
        self.until_phrase("գումարը կդարձնեմ մեկ")
        self.layers(w)
        w.k.goal.set_value(1.0)
        self.go(on(w), t=0.6)
        self.until_phrase("Երեք քայլ")
        self.used_ = {k: self.new(check_at(cx[k], -3.60, 26)) for k in (0, 1, 2, 4, 6)}
        self.go({w.k.n: 3, self.bar.k.used: win(2, 0.0, 0.66, lambda u: 0.5 * (u > 0.02) + 0.5 * (u > 0.5))},
                {self.used_[0].op: win(1.0, 0.1, 0.33), self.used_[2].op: win(1.0, 0.4, 0.66), self.used_[1].op: win(1.0, 0.75, 1.0)}, t=1.5, rate=linear)
        taken = self.new(left_at(label(W["taken"], 24, MUTED), tx, 1.05), left_at(tex(r"1+\tfrac19\approx1{,}11", 42), tx, 0.45))
        point = self.new(left_at(label(W["point"], 24), tx, -0.25), left_at(tex(r"1+\tfrac19-\tfrac14\approx0{,}86", 42), tx, -0.85))
        self.go(on(taken, point), {w.k.far: 1.0}, t=0.4)
        self.until_phrase("Որքա՞ն է մնացել")
        ru, rp = x0 + 4.5 * 10 / 9, x0 + 4.5 * P
        rest = self.new(path(span(ru, rp, bar_y - 0.38, 0.08), BLUE, 3.4), left_at(label(W["rest"], 26, BLUE), ru - 1.55, bar_y - 0.80), tex("?", 48, BLUE).move_to([(ru + rp) / 2, bar_y - 0.80, 0]))
        used = self.new(path(span(x0, ru, bar_y - 0.38, 0.08), MUTED, 3.0), tex(r"\approx1{,}11", 34, MUTED).move_to([x0 + 1.4, bar_y - 0.78, 0]))
        self.go(on(rest, used), t=0.6)
        self.until_phrase("կբավականացնի՞ դա")
        gap = self.new(tex("?", 44, RED).move_to([float(w.X(0.93)), 1.82, 0]))
        self.go(on(gap), t=0.5)
        self.until_phrase("Դադար տվեք")
        self.think(W["compute"], 8)
        self.slip = dict(all_=all_, taken=taken, point=point, rest=rest, used=used, gap=gap)

    def b_slip_answer(self):
        w, s, chips = self.w, self.slip, self.terms
        self.beat("slip_answer")
        c = self.claim.get_right()
        no = self.new(cross_at(c[0] + 0.42, c[1], 0.24, 7))
        self.go(on(no), t=0.5)
        self.until_phrase("մոտ տասներկու հարյուրերորդական")
        tx, u = 1.55, 13.5
        self.go(off(s["taken"], s["point"], s["rest"], s["used"], s["gap"]), t=0.3)
        left = self.new(self.pair("rest", r"P-1-\tfrac19\approx0{,}12", tx, 1.15, 26, 42, BLUE), path(boxes(tx, tx + u * (P - 10 / 9), 0.42, 0.72), BLUE, 0, fill=(BLUE, 0.94)))
        self.go(on(left), t=0.6)
        self.until_phrase("մոտ տասնչորս հարյուրերորդական")
        need = self.new(path(boxes(tx, tx + u * 5 / 36, 0.02, 0.32), RED, 0, fill=(RED, 0.94)),
                        self.pair("missing", r"1-\tfrac{31}{36}=\tfrac{5}{36}\approx0{,}14", tx, -0.42, 26, 42, RED, width=5.25))
        self.go(on(need), t=0.6)
        self.until_phrase("մեկից այլևս չի անցնի")
        self.go({w.k.unit: 17.0, w.k.n: win(6, 0.35, 1.0, linear), self.used_[4].op: win(1.0, 0.4, 0.6), self.used_[6].op: win(1.0, 0.65, 0.85)}, off(self.bar, s["all_"]), t=1.6)
        g = float(w.X(31 / 36 + P - 10 / 9))
        lim = self.new(path(dashes([g, 1.52], [g, -0.72], 0.10, 0.09), MUTED, 2.8), tex(r"\approx0{,}98", 34).move_to([g - 0.05, -1.02, 0]),
                       tex(r"\cdots", 40, BLUE).move_to([float(w.X(w.s_[6])) + 0.32, float(w.row(6)) - 0.24, 0]))
        self.allow_overlap(lim)
        self.go(on(lim), t=0.5)
        self.until_phrase("հաջորդ բացասականի հերթը")
        self.go({chips.z[3]: 1.20}, t=0.4)
        self.go({chips.z[3]: 0.92, chips.a[3]: 0.30, chips.a[5]: 0.30}, t=0.5)
        self.until_phrase("տեղափոխություն չէ")
        word = self.new(left_at(label(W["no_rearr"], 28), self.cx[6] + 0.85, -3.00))
        self.go(on(word), t=0.6)
        self.until_phrase("պաշարը մեկից մեծ է")
        big = self.new(left_at(tex(r"P>1", 46, BLUE), tx, -1.65), check_at(tx + 1.62, -1.65, 46))
        self.go(on(big), t=0.5)
        self.until_phrase("անսպառ չէ")
        fin = left_at(tex(r"P<+\infty", 46, BLUE), tx + 2.75, -1.65)
        fin_ = self.new(fin, around(fin, 0.18))
        self.allow_overlap(fin_)
        self.go(on(fin_), t=0.5)
        self.finish_beat()

    # ================================================================ Dirichlet's theorem

    def b_dirichlet(self):
        self.clear_all()
        self.beat("dirichlet")
        x0, u = -6.4, 6.6
        ep = x0 + u * np.concatenate([[0], np.cumsum([odd(k) ** 2 for k in range(1, 200)])])
        eq = x0 + u * P - u * np.concatenate([[0], np.cumsum([even(k) ** 2 for k in range(1, 200)])])
        yp, yq, ya = 2.55, 2.05, 1.62

        def bars(s, v):
            for tag, e, y, color, share in (("B", ep, yp, BLUE, v.p), ("O", eq, yq, ORANGE, v.q)):
                lo, hi = np.minimum(e[:-1], e[1:]), np.maximum(e[:-1], e[1:])
                gap = np.minimum(0.012, 0.2 * (hi - lo))
                cut = e[0] + (e[-1] - e[0]) * share
                keep = (lo < cut) if e[1] > e[0] else (hi > cut)
                lo, hi = lo[keep] + gap[keep], hi[keep] - gap[keep]
                lo, hi = (lo, np.minimum(hi, cut)) if e[1] > e[0] else (np.maximum(lo, cut), hi)
                s[tag].put(boxes(lo, np.maximum(hi, lo), y - 0.17, y + 0.17) if share > 0.002 else NOTHING, fill=(color, 0.94 * v.a))
        bar = Drawn(bars, shapes=("B", "O"), p=0.0, q=0.0)
        bar.op.set_value(1.0)
        self.add(bar)
        zero = self.new(path(strokes([[x0, 1.35]], [[x0, 2.85]]), MUTED, 2.4))
        self.until_phrase("օգտագործենք բոլոր")
        self.go(on(zero), t=0.5)
        self.until_phrase("Դրականները միասին")
        fp = self.math(r"P=1+\tfrac19+\tfrac{1}{25}+\cdots\approx1{,}23", x0, 3.30, 42, BLUE)
        self.go({bar.k.p: 1.0}, on(fp), t=1.4)
        self.until_phrase("բացասականների մոդուլները")
        fq = self.math(r"Q=\tfrac14+\tfrac{1}{16}+\tfrac{1}{36}+\cdots\approx0{,}41", 0.75, 3.30, 42, ORANGE, width=5.95)
        self.go({bar.k.q: 1.0}, on(fq), t=1.2)
        self.until_phrase("Ինչ հերթականությամբ էլ")
        # one strip: the positive terms light up in a mixed order; when the first K are lit, P'_n is at least P_K
        strip = Chips([("1" if k == 1 else rf"\tfrac{{1}}{{{(2 * k - 1) ** 2}}}", BLUE) for k in range(1, 9)], w=0.92, h=0.72, size=40)
        for k in range(8):
            strip.put(k, x=-5.92 + 1.02 * k, y=0.35, a=0.25)
        strip.op.set_value(0.0)
        self.add(strip)
        t = self.left("դրանց տարբերությունն է", least=2.5, cut=0.1)
        order = [2, 0, 5, 1, 3, 7, 4, 6]
        light = {strip.a[k]: win(1.0, 0.12 + 0.09 * i, 0.22 + 0.09 * i) for i, k in enumerate(order[:6])}
        br = self.new(path(span(-5.92 - 0.46, -5.92 + 3.06 + 0.46, -0.18, 0.08), INK, 3), tex("K", 34).move_to([-5.92 + 1.53, -0.45, 0]))
        ineq = self.math(r"P_K\le P'_n\le P", 2.55, 0.62, 42)
        lit = self.new(left_at(words(W["lit"], 22, MUTED), -2.25, -0.50, 4.6))
        lim = self.new(left_at(tex(r"K\to\infty:\ \ P'_n\to P", 38), 2.55, 0.0), left_at(words(W["same_q"], 24, MUTED), 2.55, -0.55))
        self.go({strip.op: win(1.0, 0.0, 0.12), br.op: win(1.0, 0.5, 0.65), lit.op: win(1.0, 0.45, 0.6), ineq.op: win(1.0, 0.62, 0.8), lim.op: win(1.0, 0.82, 1.0)}, light, t=t)
        self.until_phrase("դրանց տարբերությունն է")
        xd = x0 + u * (P - Q)
        diff = self.new(path(span(x0, xd, ya, 0.10), INK, 3.6), tex(r"P-Q\approx0{,}82", 42).move_to([(x0 + xd) / 2, ya - 0.42, 0]))
        self.go(on(diff), {strip.op: 0.45, br.op: 0.45, lit.op: 0.6}, t=0.7)
        self.until_phrase("այստեղ վերջավոր է")
        fin = self.math(r"|a_1|+|a_2|+\cdots=P+Q<+\infty", x0, -1.35, 42)
        self.go(on(fin), t=0.6)
        self.until_phrase("բացարձակ զուգամետ")
        name = left_at(label(W["absolute"], 28), fin.get_right()[0] + 0.6, -1.35)
        named = self.new(name, around(name, 0.15))
        self.allow_overlap(named)
        self.go(on(named), t=0.5)
        self.until_phrase("Դիրիխլեի թեորեմն")
        card = self.new(frame(-6.6, 6.6, -3.68, -1.95, INK, 2.4), left_at(label(W["dirichlet"], 28), -6.3, -2.27))
        body = self.text("if_abs", -6.3, -2.82, 27)
        self.allow_overlap(card)
        self.go(on(card), {body.op: win(1.0, 0.3, 0.9)}, t=1.2)
        self.finish_beat()

    # ================================================================ three series

    ROWS = (("1", "-1/3", "+1/5", "-1/7"), ("1", "-1/2", "+1/4", "-1/8"), ("1", "-1", "+1", "-1"))

    def b_task_ask(self):
        self.clear_all()
        self.beat("task_ask")
        head = self.new(left_at(label(W["last"], 34), -6.45, 3.45))
        ys = (1.70, 0.65, -0.40)
        cols = self.new(left_at(words(W["col_p"], 24), -0.35, 2.60), left_at(words(W["col_q"], 24), 2.55, 2.60, 4.3))
        rule = self.new(path(strokes([[-6.5, y] for y in (2.25, 1.18, 0.13, -0.92)], [[6.85, y] for y in (2.25, 1.18, 0.13, -0.92)]), MUTED, 1.8, 0.7),
                        path(strokes([[-0.75, 2.90], [2.15, 2.90]], [[-0.75, -0.92], [2.15, -0.92]]), MUTED, 1.8, 0.7))
        self.go(on(head), {cols.op: win(1.0, 0.4, 1.0), rule.op: win(1.0, 0.4, 1.0)}, t=0.9)
        values = ((r"+\infty", r"+\infty"), (r"\tfrac43", r"\tfrac23"), (r"+\infty", r"+\infty"))
        self.task = [self.new(left_at(series(*r, size=48), -6.3, y), tex(p, 46, BLUE).move_to([0.70, y, 0]), tex(q, 46, ORANGE).move_to([4.6, y, 0]))
                     for y, r, (p, q) in zip(ys, self.ROWS, values)]
        self.until_phrase("Առաջինում")
        self.go(on(self.task[0]), t=0.6)
        self.until_phrase("Երկրորդում")
        self.go(on(self.task[1]), t=0.6)
        self.until_phrase("Երրորդում")
        self.go(on(self.task[2]), t=0.6)
        self.until_phrase("որո՞նց անդամները")
        ask = self.text("which", -6.45, -2.10, 30)
        self.go(on(ask), t=0.6)
        self.until_phrase("Դադար տվեք")
        self.think(W["choose"], 8)

    def b_task_answer(self):
        self.beat("task_answer")
        ok = self.new(check_at(-1.15, self.task[0].get_center()[1], 52))
        self.go(on(ok), t=0.35)
        self.clear_all(0.3)
        ys = (2.90, 0.50, -1.90)                                              # the three number lines
        rows = [self.new(left_at(series(*r, size=38), -6.75, y)) for r, y in zip(self.ROWS, ys)]
        seps = self.new(path(strokes([[-6.75, 1.29], [-6.75, -1.11]], [[6.8, 1.29], [6.8, -1.11]]), MUTED, 1.8, 0.6))
        t1 = steer(1.5, lambda n: 1 / (4 * n - 3), lambda n: 1 / (4 * n - 1), 44)
        t2 = steer(1.5, lambda n: 0.25 ** (n - 1), lambda n: 0.5 * 0.25 ** (n - 1), 12)
        t3 = steer(1.5, lambda n: 1.0, lambda n: 1.0, 12)
        kw = dict(cx=0.85, c=1.5, unit=1.95, goal=1.5, goal_tex=r"\tfrac32", left=-2.20, right=2.25, dy=0.17, tall=0.11, first_gap=0.24, goal_size=34, r=0.08)
        ws = [Walk(t, y=y, floor=y - 1.46, ticks=((0, "0"), (1, "1")) + (((2, "2"),) if i == 2 else ()), **kw) for i, (t, y) in enumerate(zip((t1, t2, t3), ys))]
        for w in ws:
            w.k.goal.set_value(1.0)
        self.layers(*ws)
        mx = -2.62                                                            # check marks and crosses
        check = self.new(check_at(mx, ys[0], 46))
        self.go(on(*rows, seps, ws[0], check), t=0.4)
        rx = 2.70
        self.until_phrase("երկու պաշարն էլ անսպառ են")
        both = lambda y: self.math(parts((r"P=+\infty", BLUE), (r",\ ", INK), (r"Q=+\infty", ORANGE), size=38), rx, y, width=4.0)  # noqa: E731
        inf = both(ys[0])
        self.go(on(inf), {ws[0].k.n: win(7, 0.1, 1.0, linear)}, t=self.left("անդամները ձգտում են զրոյի", least=1.4, cut=0.05))
        self.until_phrase("անդամները ձգտում են զրոյի")
        ze = self.math(r"\tfrac{1}{2n-1}\to0", rx, ys[0] - 0.80, 42)
        self.go(on(ze), {ws[0].k.n: 34}, t=self.left("Երկրորդում", least=1.0, cut=0.1), rate=linear)
        self.until_phrase("Երկրորդում")
        w, y = ws[1], ys[1]
        self.go(on(w), {w.k.n: win(3, 0.25, 1.0, linear)}, t=1.6)
        g43, g23 = float(w.X(4 / 3)), float(w.X(2 / 3))
        lim = self.new(path(dashes([g43, y + 0.10], [g43, y - 1.05], 0.08, 0.07), BLUE, 2.6), tex(r"\cdots", 34, BLUE).move_to([g43 - 0.32, y - 0.80, 0]))
        red = self.new(path(strokes([[g43, y]], [[float(w.X(1.5)), y]]), RED, 7))
        why = self.new(left_at(label(W["only_plus"], 22, MUTED), rx, y + 0.30), left_at(tex(r"P=\tfrac43<\tfrac32", 42, BLUE), rx, y - 0.15), cross_at(mx, y, 0.17))
        self.allow_overlap(lim, red)
        self.go(on(lim, red, why), t=0.6)
        self.until_phrase("միշտ երկու երրորդ է")
        m23 = self.new(path(dashes([g23, y + 0.10], [g23, y - 1.35], 0.08, 0.07), INK, 2.6), tex(r"\tfrac23", 34).move_to([g23, y + 0.42, 0]))
        two = self.new(left_at(label(W["all_terms"], 22, MUTED), rx, y - 0.72), left_at(tex(r"P-Q=\tfrac43-\tfrac23=\tfrac23", 42), rx, y - 1.17, 4.0))
        self.allow_overlap(m23)
        self.go(on(m23, two), t=0.6)
        self.until_phrase("Երրորդը թակարդ է")
        w, y = ws[2], ys[2]
        self.go(on(w, both(y)), {w.k.n: win(6, 0.12, 1.0, linear)}, t=self.left("չեն կարճանում", least=2.4, cut=0.1))
        self.until_phrase("չեն կարճանում")
        self.go({w.k.n: 8, w.k.big: 1.0}, t=0.8, rate=linear)
        self.go({w.k.big: 0.0}, t=0.3)
        self.until_phrase("ամբողջ թվեր են")
        whole = self.new(left_at(label(W["any_order"], 22, MUTED), rx, y - 0.62, 4.1), left_at(tex(r"A'_n\in\mathbb{Z}\ \Rightarrow\ \left|A'_n-\tfrac32\right|\ge\tfrac12", 40), rx, y - 1.20, 4.05),
                         cross_at(mx, y, 0.17))
        self.go(on(whole), t=0.6)
        self.finish_beat()

    # ================================================================ takeaway and the question for home

    def b_takeaway(self):
        self.clear_all()
        self.beat("takeaway")
        x = -4.35
        parts_ = [left_at(label(W["sum_up"], 34), x, 3.15)]
        rows = []
        for key, y, extra in (("take_1", 2.25, None), ("take_2", 0.75, "take_2b"), ("take_3", -1.35, "take_3b")):
            m = lines(W[key], 28, INK, step=0.56)
            m.shift([x - m.get_left()[0], y - m[0].get_center()[1], 0])
            rows.append(self.new(m))
            if extra:
                e = words(W[extra], 32, INK)
                e.move_to([x + 0.35 + e.width / 2, y - 1.22, 0])
                rows.append(self.new(e))
        final = self.new(around(rows[4], 0.18))
        bars = self.new(path(boxes(x - 0.35, x - 0.25, 0.75 - 1.45, 1.0), BLUE, 0, fill=(BLUE, 0.94)), path(boxes(x - 0.22, x - 0.12, 0.75 - 1.45, 1.0), ORANGE, 0, fill=(ORANGE, 0.94)))
        head = self.new(*parts_)
        card = self.new(frame(-4.95, 4.95, -3.35, 3.65, MUTED, 2.4))
        self.allow_overlap(card, final)
        self.go(on(card, head), t=0.6)
        self.until_phrase("Շարքի գումարը սահման է")
        self.go(on(rows[0]), t=0.6)
        self.until_phrase("Պայմանական զուգամետ")
        self.go(on(rows[1], bars), t=0.6)
        self.until_phrase("ցանկացած գումար")
        self.go(on(rows[2]), t=0.6)
        self.until_phrase("Բացարձակ զուգամետ")
        self.go(on(rows[3]), t=0.6)
        self.until_phrase("միշտ նույնն է")
        self.go(on(rows[4], final), t=0.6)
        self.finish_beat()
        self.takeaway_ = [card, head, *rows, final, bars]

    def b_closing(self):
        self.beat("closing")
        every = VGroup(*self.takeaway_)
        self.remove(*self.takeaway_)
        for m in self.takeaway_:
            m.clear_updaters()
        self.add(every)
        self.allow_overlap(every)
        k = 0.72
        self.play(every.animate.scale(k).move_to([-6.75 + every.width * k / 2, 0.15, 0]), run_time=1.1)
        x0 = 0.60
        head = self.new(left_at(label(W["home"], 28), x0, 3.35, 6.1))
        self.go(on(head), t=0.6)
        self.until_phrase("պատասխանը գրեք")
        com = self.new(left_at(label(W["comments"], 25, MUTED), x0, -3.15, 6.1))
        self.go(on(com), t=0.6)
        self.until_phrase("Ի՞նչ հերթականությամբ")
        chips = Chips([(term_tex(q, q % 2 == 1), BLUE if q % 2 else ORANGE) for q in range(1, 7)], w=0.86, h=0.76, size=40)
        xs = x0 + 0.43 + 0.94 * np.arange(6)
        for i in range(6):
            chips.put(i, x=xs[i], y=2.20, a=1.0)
        chips.op.set_value(0.0)
        self.add(chips)
        dots = self.new(*[tex(r"\cdots", 40, MUTED).move_to([xs[5] + 0.76, y, 0]) for y in (2.20, 0.85)])
        empty = path(join(*[join(dashes([a, 0.85 + s * 0.38], [a + 0.86, 0.85 + s * 0.38], 0.09, 0.07), ) for a in xs - 0.43 for s in (-1, 1)],
                          *[dashes([a + e, 0.47], [a + e, 1.23], 0.09, 0.07) for a in xs - 0.43 for e in (0.0, 0.86)]), MUTED, 2.4)
        places = self.new(empty, *[tex("?", 40).move_to([q, 0.85, 0]) for q in xs])
        self.allow_overlap(places)
        self.go(on(chips, dots), {places.op: win(1.0, 0.4, 1.0)}, t=1.0)
        self.until_phrase("ձգտեն պլյուս անվերջության")
        goal = self.new(left_at(label(W["in_order"], 27), x0, -0.10), left_at(tex(r"A'_n\to+\infty", 54), x0, -0.85))
        self.go(on(goal), t=0.6)
        self.until_phrase("ամեն անդամի հերթը")
        once = self.new(left_at(label(W["each_once"], 27), x0, -1.70, 6.1))
        self.go(on(once), t=0.6)
        self.finish_beat(hold=2.5)
