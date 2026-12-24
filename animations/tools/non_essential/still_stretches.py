"""Find where the picture of a narrated video stands still while the voice goes on.

A viewer gets tired when the voice explains for ten seconds over a frozen picture. This lists every stretch without a visible
change (ffmpeg freezedetect on 5 small pictures a second) with the beat it lies in. Beats with a thinking pause («Դադար տվեք») are left
out: there the picture has to rest. First use, 24 Dec 2026: 21 finished drafts had between 13 and 172 s.

Usage (from animations/; the .srt manim writes, or one cut into sentences, must lie beside the video with the same name):
    python tools/non_essential/still_stretches.py <Name>.mp4 narration/<key>.hy.json [--min 6]
Runtime: 40 to 45 s for a 9 minute 1080p video on 2 cores of the busy bench; run it on the render bench (animations/cloud/bench/).
"""
import argparse
import json
import logging
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "still_stretches.log", encoding="utf-8")])
log = logging.getLogger("still_stretches")


def seconds(stamp):
    h, m, s = stamp.strip().replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def letters(text):
    return re.sub(r"[^\u0531-\u0587A-Za-z0-9]", "", text)


def beat_starts(srt, beats):
    """(start, key, has a pause) of every beat: the first subtitle whose text begins like the beat's text."""
    entries = []
    for block in re.split(r"\n\s*\n", srt.read_text(encoding="utf-8").strip()):
        lines = block.splitlines()
        entries.append((seconds(lines[1].split("-->")[0]), letters(" ".join(lines[2:]))))
    starts, i = [], 0
    for b in beats:
        head = letters(b["text"])[:12]
        while i < len(entries) and not (entries[i][1].startswith(head) or head.startswith(entries[i][1][:12])):
            i += 1
        if i == len(entries):
            raise ValueError(f"beat {b['key']!r} not found in {srt.name}")
        starts.append((entries[i][0], b["key"], "Դադար տվեք" in b["text"]))
        i += 1
    return starts


def still(video, shortest):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-vf",
                        f"fps=5,scale=640:-2,freezedetect=n=0.0008:d={shortest}", "-an", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError(r.stderr[-800:])
    a = [float(x) for x in re.findall(r"freeze_start: ([0-9.]+)", r.stderr)]
    d = [float(x) for x in re.findall(r"freeze_duration: ([0-9.]+)", r.stderr)]
    if len(a) == len(d) + 1:                                       # still at the end of the file: ffmpeg gives no duration
        log.info(f"the last picture stands from {a[-1]:.1f} s to the end")
    return list(zip(a, d))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", type=Path)
    ap.add_argument("narration", type=Path)
    ap.add_argument("--min", type=float, default=6, help="shortest stretch in seconds")
    a = ap.parse_args()
    t0 = time.time()
    starts = beat_starts(a.video.with_suffix(".srt"), json.loads(a.narration.read_text(encoding="utf-8")))
    rows = []
    for s, d in still(a.video, a.min):
        beat = [b for b in starts if b[0] <= s + 0.5]
        key, pause = (beat[-1][1], beat[-1][2]) if beat else ("before the first beat", False)
        if not pause:
            rows.append((d, s, key))
    for d, s, key in sorted(rows, reverse=True):
        log.info(f"{int(s // 60)}:{int(s % 60):02d}  {d:5.1f} s  {key}")
    log.info(f"{a.video.name}: {len(rows)} still stretches of at least {a.min:g} s outside the pauses, {sum(r[0] for r in rows):.0f} s in all; "
             f"done in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
