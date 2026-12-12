"""Shared helpers for the Penney's game video (V20; script: standalone_videos/penney/PLAN.md).

Coins (heads ORANGE «Ղ», tails BLUE «Գ», the owner's answer A36: heads = ղուշ, tails = գիր), face-down and ghost
coins, a strip of flips with flip numbers and a sliding window, the players' name cards, rows of dots for the board
of games, gamblers with their money, and the pure functions the check script uses too (simulate, first_runs,
stream, money, reply). Palette, fonts and the narrated base scene come from `_discrete.py`.

Quick look at the helpers (from animations/, a few seconds):
    uv run python tools/render_check.py scenes/_penney.py PenneyHelpersDemo
"""
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Circle, DashedVMobject, FadeIn, RoundedRectangle, SurroundingRectangle, VGroup,
)

from _discrete import BG, BLUE, INK, MUTED, ORANGE, RED, HouseScene, label, tex  # noqa: E402,F401

SEED = 509
LETTER = {"H": "Ղ", "T": "Գ"}            # owner's answer A36
WORD = {"H": "ղուշ", "T": "գիր"}
COL = {"H": ORANGE, "T": BLUE}


# ---------- pure functions (the same as standalone_videos/penney/check_plan_numbers.py)

def simulate(a, b, games, seed=SEED):
    """Race a against b `games` times with one random.Random(seed); returns (winners, flip strings)."""
    rng = random.Random(seed)
    winners, flips = [], []
    for _ in range(games):
        s = ""
        while not (s.endswith(a) or s.endswith(b)):
            s += rng.choice("HT")
        winners.append(a if s.endswith(a) else b)
        flips.append(s)
    return winners, flips


def first_runs(pat, runs, seed=SEED):
    """Flip until `pat` appears, `runs` times in a row with one generator; returns the flip strings."""
    rng = random.Random(seed)
    out = []
    for _ in range(runs):
        s = ""
        while not s.endswith(pat):
            s += rng.choice("HT")
        out.append(s)
    return out


def stream(n, seed=SEED):
    """n flips from a fresh random.Random(seed): the 100 000-flip stream of `windows` and `clumps`."""
    rng = random.Random(seed)
    return "".join(rng.choice("HT") for _ in range(n))


def money(flips, pat, j):
    """Money history of the gambler who walks in before flip j (1-based) and bets on `pat` letter by letter."""
    m, hist = 1, [1]
    for k, c in enumerate(flips[j - 1:]):
        if m == 0 or k >= len(pat):
            break
        m = 2 * m if c == pat[k] else 0
        hist.append(m)
    return hist


def reply(a):
    """Penney's reply to a 3-flip pattern: (the opposite of the 2nd letter), 1st, 2nd."""
    return {"H": "T", "T": "H"}[a[1]] + a[0] + a[1]


def race(a, b):
    """P(pattern a appears before pattern b) for a fair coin, exact (a Fraction), from the chain of remembered
    suffixes; the same computation as check_plan_numbers.py."""
    from fractions import Fraction
    half = Fraction(1, 2)

    def reduce(s):
        for k in range(len(s), -1, -1):
            if any(p.startswith(s[len(s) - k:]) for p in (a, b)):
                return s[len(s) - k:]
        return ""

    states, todo, rows = {""}, [""], {}
    while todo:
        s = todo.pop()
        rows[s] = {}
        for c in "HT":
            t = s + c
            if t.endswith(a) or t.endswith(b):
                rows[s][c] = ("won", t.endswith(a))
                continue
            n = reduce(t)
            rows[s][c] = n
            if n not in states:
                states.add(n)
                todo.append(n)
    names = sorted(rows)
    idx = {n: i for i, n in enumerate(names)}
    m = [[Fraction(0)] * (len(names) + 1) for _ in names]
    for s, nxt in rows.items():
        m[idx[s]][idx[s]] += 1
        for c, n in nxt.items():
            if isinstance(n, tuple):
                m[idx[s]][-1] += half if n[1] else 0
            else:
                m[idx[s]][idx[n]] -= half
    for c in range(len(names)):
        p = next(r for r in range(c, len(m)) if m[r][c] != 0)
        m[c], m[p] = m[p], m[c]
        m[c] = [v / m[c][c] for v in m[c]]
        for r in range(len(m)):
            if r != c and m[r][c] != 0:
                f = m[r][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return m[idx[""]][-1]


# ---------- coins

class Coin(VGroup):
    """A coin showing one side: a ring in the side's colour with its letter (or the whole word, for the big tossing
    coin). Animate the coin as a whole, never coin[0] or coin[1] alone (learning 2026-12-11-2012)."""

    def __init__(self, side, r=0.3, word=False, stroke=None, size=None):
        self.side = side
        ring = Circle(radius=r, color=COL[side], stroke_width=stroke or max(2.5, 10 * r)).set_fill(BG, 1)
        ring.layout_ok = True        # rings sit inside windows and cards on purpose; the letter is still checked
        text = WORD[side] if word else LETTER[side]
        glyph = label(text, size or (r * (45 if word else 95)), COL[side]).move_to(ring)
        super().__init__(ring, glyph)


class FaceDown(VGroup):
    """A coin not yet seen: a MUTED disc with a question mark."""

    def __init__(self, r=0.3, mark="?"):
        ring = Circle(radius=r, color=MUTED, stroke_width=max(2.5, 10 * r)).set_fill(MUTED, 0.25)
        ring.layout_ok = True
        q = tex(r"\textbf{" + mark + "}", r * 110, INK).move_to(ring) if mark else VGroup()
        super().__init__(ring, q)


def ghost(side, r=0.3):
    """A coin that might have been: a dashed ring with a faint letter."""
    ring = DashedVMobject(Circle(radius=r, color=COL[side], stroke_width=3), num_dashes=16)
    glyph = label(LETTER[side], r * 95, COL[side]).move_to(ring).set_opacity(0.55)
    return VGroup(ring, glyph)


def empty_slot(r=0.3):
    return DashedVMobject(Circle(radius=r, color=MUTED, stroke_width=2.5), num_dashes=14)


def pattern(s, r=0.3, buff=0.12):
    """A pattern as a row of coins, e.g. pattern("HHT")."""
    return VGroup(*[Coin(c, r) for c in s]).arrange(RIGHT, buff=buff)


def dots(s, r=0.075, buff=0.05):
    """A finished game on the board: plain discs in the coin colours."""
    return VGroup(*[Circle(radius=r, stroke_width=0).set_fill(COL[c], 1) for c in s]).arrange(RIGHT, buff=buff)


# ---------- the strip of flips

class Strip:
    """Slot positions of a row of flips (1-based), with coins placed on demand. Not a mobject: the scene adds the
    coins, numbers and windows it wants, so each can be faded or moved on its own."""

    def __init__(self, n, y=0.6, step=0.78, r=0.3, x_left=None):
        self.n, self.y, self.step, self.r = n, y, step, r
        self.x0 = x_left if x_left is not None else -(n - 1) * step / 2

    def pos(self, i):
        return np.array([self.x0 + (i - 1) * self.step, self.y, 0.0])

    def coin(self, side, i):
        return Coin(side, self.r).move_to(self.pos(i))

    def coins(self, s, first=1):
        return VGroup(*[self.coin(c, first + k) for k, c in enumerate(s)])

    def number(self, i, size=24):
        return label(str(i), size, MUTED).move_to(self.pos(i) + DOWN * (self.r + 0.28))

    def numbers(self, a, b, size=24):
        return VGroup(*[self.number(i, size) for i in range(a, b + 1)])

    def window(self, a, b, color=INK, width=3.5, buff=0.1):
        """The frame round slots a..b (inclusive)."""
        w = (b - a) * self.step + 2 * self.r + 2 * buff
        h = 2 * self.r + 2 * buff
        centre = (self.pos(a) + self.pos(b)) / 2
        return RoundedRectangle(corner_radius=0.12, width=w, height=h, color=color,
                                stroke_width=width).move_to(centre)


def window_round(mob, color=INK, width=3.5, buff=0.1):
    return SurroundingRectangle(mob, color=color, stroke_width=width, buff=buff, corner_radius=0.12)


# ---------- players and gamblers

class NameCard(VGroup):
    """A player's card: the name above three (or k) coin slots in a frame. `slots` holds what sits in each slot
    (an empty slot, a face-down coin or a Coin); `set_pattern` returns the coins to transform the slots into."""

    def __init__(self, name, k=3, r=0.27, name_size=26):
        self.r, self.k = r, k
        self.name = label(name, name_size, INK)
        self.slots = VGroup(*[empty_slot(r) for _ in range(k)]).arrange(RIGHT, buff=0.12)
        inner = VGroup(self.name, self.slots).arrange(DOWN, buff=0.14)
        self.frame = RoundedRectangle(corner_radius=0.12, width=inner.width + 0.4, height=inner.height + 0.3,
                                      color=MUTED, stroke_width=2.5).move_to(inner)
        super().__init__(self.frame, inner)

    def slot_pos(self, i):
        return self.slots[i].get_center()

    def coins_for(self, s):
        return VGroup(*[Coin(c, self.r).move_to(self.slot_pos(i)) for i, c in enumerate(s)])

    def face_down(self):
        return VGroup(*[FaceDown(self.r).move_to(self.slot_pos(i)) for i in range(self.k)])


class Gambler(VGroup):
    """A neutral figure (head and body in MUTED outline) with its money as a number above the head."""

    def __init__(self, amount=1, h=0.55, size=30):
        self.size = size
        head = Circle(radius=h * 0.18, color=INK, stroke_width=2.5).set_fill(BG, 1)
        body = RoundedRectangle(corner_radius=h * 0.12, width=h * 0.5, height=h * 0.5, color=MUTED,
                                stroke_width=2.5).set_fill(BG, 1)
        fig = VGroup(head, body).arrange(DOWN, buff=h * 0.04)
        self.h = h
        self.amount = amount
        self.money = self._money(amount).next_to(fig, UP, buff=0.08)
        super().__init__(fig, self.money)

    def _money(self, amount):
        return tex(str(amount), self.size, RED if amount == 0 else INK)

    def money_to(self, amount):
        """A new money label in the old one's place (the scene transforms self.money into it, then calls
        keep_money)."""
        self.amount = amount
        return self._money(amount).move_to(self.money)

    def keep_money(self, new):
        self.remove(self.money)
        self.money = new
        self.add(new)


# ---------- demo

class PenneyHelpersDemo(HouseScene):
    def construct(self):
        st = Strip(9, y=1.6)
        game = "TTTHTHTHH"
        coins = st.coins(game)
        self.play(FadeIn(coins), FadeIn(st.numbers(1, 9)), run_time=0.6)
        self.play(FadeIn(st.window(7, 9)), run_time=0.4)
        you, me = NameCard("Դուք"), NameCard("Ես")
        VGroup(you, me).arrange(RIGHT, buff=4).to_edge(UP, buff=0.9)
        self.play(FadeIn(you), FadeIn(me), run_time=0.4)
        self.play(FadeIn(you.coins_for("HHT")), FadeIn(me.face_down()), run_time=0.4)
        row = VGroup(Coin("H", 0.68, word=True), Coin("T", 0.68, word=True), ghost("H", 0.3), FaceDown(0.3),
                     dots("THTHH"), Gambler(1), Gambler(4), Gambler(0)).arrange(RIGHT, buff=0.35).shift(DOWN * 1.2)
        self.play(FadeIn(row), run_time=0.6)
        self.wait(1)
