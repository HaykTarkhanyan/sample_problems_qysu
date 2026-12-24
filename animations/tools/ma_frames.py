"""Sheets of frames from a rendered video, frame by frame (two frames in memory). Runs on the bench, a few seconds a minute of video.

    python tools/ma_frames.py <mp4> <out folder> beats <layout.json> [--step 2.0]     one sheet per beat, a frame every --step seconds
    python tools/ma_frames.py <mp4> <out folder> span <from s> <to s> [--step 0.2]     one sheet of a stretch, densely
    python tools/ma_frames.py <mp4> <out folder> at <s> <s> ...                        single frames in full size
    python tools/ma_frames.py <mp4> <out folder> jumps                                 the largest changes from one frame to the next
"""
import argparse
import json
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def frames(path):
    with av.open(path) as c:
        s = c.streams.video[0]
        s.thread_type = "AUTO"
        for f in c.decode(s):
            yield float(f.pts * s.time_base), f


def pick(path, times):
    """{time: image} for sorted times: the first frame at or after each."""
    times, out = sorted(times), {}
    i, last = 0, None
    for t, f in frames(path):
        last = f
        while i < len(times) and t >= times[i] - 1e-6:
            out[times[i]] = f.to_image()
            i += 1
        if i == len(times):
            break
    for t in times[i:]:
        out[t] = last.to_image()
    return out


def sheet(images, dest, cols, width):
    pics = [(t, im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)) for t, im in images]
    h = pics[0][1].height + 20
    rows = -(-len(pics) // cols)
    out = Image.new("RGB", (cols * (width + 6), rows * h), "#f1f1f1")
    d, font = ImageDraw.Draw(out), ImageFont.load_default(15)
    for k, (t, im) in enumerate(pics):
        x, y = (k % cols) * (width + 6), (k // cols) * h
        out.paste(im, (x, y))
        d.text((x + 4, y + im.height + 1), f"{int(t // 60)}:{t % 60:05.2f}", fill="black", font=font)
    out.save(dest)
    print(dest, len(pics), "frames")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video"); ap.add_argument("out"); ap.add_argument("what", choices=["beats", "span", "at", "jumps"]); ap.add_argument("args", nargs="*")
    ap.add_argument("--step", type=float); ap.add_argument("--cols", type=int, default=3); ap.add_argument("--width", type=int, default=640)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.what == "beats":
        info = json.loads(Path(a.args[0]).read_text(encoding="utf-8"))
        starts = [(b["key"], b["t"]) for b in info["beats"]] + [("end", info["end"])]
        step = a.step or 2.0
        plan = {k: [*np.arange(t0 + 0.7, t1 - 0.5, step), t1 - 0.25] for (k, t0), (_, t1) in zip(starts, starts[1:])}
        got = pick(a.video, sorted({round(float(t), 3) for v in plan.values() for t in v}))
        for i, (k, v) in enumerate(plan.items()):
            sheet([(t, got[round(float(t), 3)]) for t in v], out / f"beat_{i:02d}_{k}.png", a.cols, a.width)
    elif a.what == "span":
        t0, t1 = map(float, a.args)
        v = [round(float(t), 3) for t in np.arange(t0, t1 + 1e-6, a.step or 0.2)]
        got = pick(a.video, v)
        sheet([(t, got[t]) for t in v], out / f"span_{t0:.1f}_{t1:.1f}.png", a.cols, a.width)
    elif a.what == "at":
        for t, im in pick(a.video, [float(t) for t in a.args]).items():
            im.save(out / f"at_{t:.2f}.png")
            print("at", t)
    else:
        last, rows = None, []
        for t, f in frames(a.video):
            g = f.to_ndarray(format="gray")[::4, ::4].astype(np.int16)
            if last is not None:
                rows.append((float((np.abs(g - last) > 24).mean()), t))
            last = g
        for share, t in sorted(rows, reverse=True)[:40]:
            print(f"{int(t // 60)}:{t % 60:05.2f}  {100 * share:.2f} % of the picture changes")


if __name__ == "__main__":
    main()
