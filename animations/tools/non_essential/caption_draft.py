"""Put the narration as captions under a silent draft, so the owner can review pacing and wording before any voice run.

The beat times come from the .srt that manim writes next to the video (one entry per beat); each beat's text is split
into sentences, timed by their share of the characters (as until_phrase estimates cues). The captions are drawn in a
band added under the picture, so they cover nothing.

Usage (from animations/; about 1 min for a 17 min 480p draft):
    uv run python tools/non_essential/caption_draft.py media/videos/<scene>/480p15/<Name>.mp4
Writes <Name>_captions.srt and <Name>_captions.mp4 next to the video.
"""
import logging
import math
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "caption_draft.log", encoding="utf-8")])
log = logging.getLogger("caption_draft")
MAX = 110                                  # characters in one caption (two lines at 854 px)


def seconds(t):
    h, m, s = t.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def stamp(x):
    ms = round(x * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def pieces(text):
    """Sentences; a long one is cut into roughly equal pieces of at most MAX characters (no one-word leftovers)."""
    out = []
    for sent in re.findall(r"[^։]+։?»?", text):
        words, cur = sent.split(), ""
        n = math.ceil(len(sent) / MAX)
        room = MAX if n == 1 else min(MAX, len(sent) / n + 12)
        for w in words:
            if cur and len(cur) + 1 + len(w) > room:
                out.append(cur)
                cur = w
            else:
                cur = f"{cur} {w}".strip()
        if cur:
            out.append(cur)
    return out


def main():
    t0 = time.time()
    video = Path(sys.argv[1])
    srt = video.with_suffix(".srt")
    rows = []
    for block in re.split(r"\n\s*\n", srt.read_text(encoding="utf-8").strip()):
        lines = block.splitlines()
        a, b = [seconds(x.strip()) for x in lines[1].split("-->")]
        text = " ".join(lines[2:])
        ps = pieces(text)
        total, span = sum(len(p) for p in ps), b - a
        for p in ps:
            d = span * len(p) / total
            rows.append((a, a + d, p))
            a += d
    out_srt = video.with_name(video.stem + "_captions.srt")
    out_srt.write_text("".join(f"{i}\n{stamp(a)} --> {stamp(b)}\n{p}\n\n" for i, (a, b, p) in enumerate(rows, 1)),
                       encoding="utf-8")
    out = video.with_name(video.stem + "_captions.mp4")
    style = "FontName=Arial,FontSize=11,PrimaryColour=&H00FFFFFF,Outline=0,Shadow=0,Alignment=2,MarginV=8"
    vf = f"pad=iw:ih+80:0:0:color=0x10161e,subtitles={out_srt.name}:force_style='{style}'"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", video.name, "-vf", vf, "-c:v", "libx264", "-crf", "26",
           "-preset", "veryfast", "-c:a", "copy", out.name]
    subprocess.run(cmd, cwd=video.parent, check=True)
    log.info(f"{len(rows)} captions -> {out} ({out.stat().st_size / 1e6:.1f} MB), {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
