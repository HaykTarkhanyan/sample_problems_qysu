"""Subtitles of the volume video in short entries (the .srt of the render has one entry of up to 380 characters per beat).

One entry per sentence; a sentence of more than 90 characters is cut at a comma, at a mijaket, at the mark "՝" or before «և». The text is exactly the
narration. Times: the share of the characters inside a beat. That is exact for the silent draft, whose scene is timed the same way;
for the voiced version use the pauses of the clips instead, as linear_algebra/elimination/subtitles.py does.

    python -I math_analysis/active_videos/volume/subtitles.py VIDEO.srt OUT.srt        (under 1 s, standard library only)
Checks that the entries put together are the text of the .srt, that none is longer than 90 characters and that they do not overlap.
"""
import re
import sys
from pathlib import Path

LONGEST = 90


def seconds(t):
    h, m, s = t.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def cut(sentence):
    """The sentence in the fewest pieces of at most LONGEST characters, as even as possible, after a comma, a mijaket or the mark ՝, or before «և»."""
    if len(sentence) <= LONGEST:
        return [sentence]
    spots = [m.end() for m in re.finditer(r"[,.՝] | (?=և )", sentence)]
    if not spots:                                                       # a long sentence without any mark: between two words, near the middle, not after «ոչ»
        spots = [m.end() for m in re.finditer(r"(?<! ոչ) ", sentence.rstrip())]
    best = min(spots, key=lambda i: (max(0, max(i, len(sentence) - i) - LONGEST), abs(2 * i - len(sentence))))
    return cut(sentence[:best]) + cut(sentence[best:])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    out = []
    for block in source.read_text(encoding="utf-8").strip().split("\n\n"):
        _, times, text = block.split("\n", 2)
        a, b = (seconds(t) for t in times.split(" --> "))
        text = text.replace("\n", " ")
        pieces = [p for s in re.findall(r"[^։]+։\s*", text) for p in cut(s)]
        k = 0
        while k < len(pieces) - 1:                                      # a word like «Վեց։» stays with the next sentence
            if (b - a) * len(pieces[k]) / len(text) < 1.3 and len(pieces[k] + pieces[k + 1]) <= LONGEST:
                pieces[k:k + 2] = [pieces[k] + pieces[k + 1]]
            else:
                k += 1
        assert "".join(pieces) == text, text
        i = 0
        for p in pieces:
            t0, t1 = (a + (b - a) * k / len(text) for k in (i, i + len(p)))
            out.append((t0, t1, p.strip()))
            i += len(p)
    assert all(x[1] <= y[0] + 1e-6 for x, y in zip(out, out[1:])), "entries overlap"
    assert max(len(p) for _, _, p in out) <= LONGEST
    target.write_text("\n".join(f"{n}\n{stamp(a)} --> {stamp(b)}\n{p}\n" for n, (a, b, p) in enumerate(out, 1)), encoding="utf-8", newline="\n")
    print(f"{len(out)} entries, longest {max(len(p) for _, _, p in out)} characters, shortest {min(b - a for a, b, _ in out):.1f} s")


if __name__ == "__main__":
    main()
