"""YouTube thumbnail (1280x720 JPEG) for a narrated video: three lines of text on the video's background at the top
(the series in orange, the topic in white, a subtitle in blue) and a wide strip of the video's plot below, cut from one
frame with --crop. Font: Mardoto from fonter.am, as on the umath channel's course thumbnails (kept in the
timestamp_generation_agentic repo). Made 2026-12-04 for the first uploads to umath; the first layout (text left, frame
right) hid the plot behind the fade, since the videos keep their plot on the left and a readout panel on the right.

Usage (from the repo root):
    python animations/tools/non_essential/make_yt_thumbnail.py VIDEO.mp4 SECONDS OUT.jpg \
        --topic "Հաջորդականության սահմանը" --sub "էպսիլոն և N լեզվով" --crop 150,230,1500,641 [--series "..."]
--crop is x0,y0,x1,y1 in the 1920x1080 frame; it is scaled to fill the strip (aspect about 3.3:1).
Runtime: about a second (one ffmpeg frame grab, Pillow). Needs ffmpeg on PATH.
"""
import argparse
import logging
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[3]
FONT_DIR = Path.home() / "OneDrive" / "Desktop" / "timestamp_generation_agentic" / "fonts" / "mardoto"
BG, INK, BLUE, ORANGE = (0x1B, 0x24, 0x30), (0xE8, 0xEC, 0xF1), (0x6F, 0x9B, 0xFF), (0xF2, 0xA8, 0x00)
W, H = 1280, 720
MARGIN = 56
STRIP_TOP = 330          # the plot strip fills y = STRIP_TOP .. H, faded in over its first FADE rows
FADE = 60

(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "make_yt_thumbnail.log", encoding="utf-8")])
log = logging.getLogger("make_yt_thumbnail")


def font(name, size):
    path = FONT_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"font {path} is missing")
    return ImageFont.truetype(str(path), size)


def fitted(draw, text, name, size, min_size):
    """The largest font size <= size at which the text fits between the margins."""
    while size >= min_size:
        f = font(name, size)
        if draw.textlength(text, font=f) <= W - 2 * MARGIN:
            return f
        size -= 2
    raise ValueError(f"{text!r} does not fit even at {min_size} px")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("video", type=Path)
    ap.add_argument("seconds", type=float)
    ap.add_argument("out", type=Path)
    ap.add_argument("--topic", required=True)
    ap.add_argument("--sub", required=True)
    ap.add_argument("--crop", required=True, help="x0,y0,x1,y1 in the 1920x1080 frame")
    ap.add_argument("--series", default="Մաթեմատիկական անալիզ՝ անիմացիաներով")
    args = ap.parse_args()
    box = tuple(int(v) for v in args.crop.split(","))
    with tempfile.TemporaryDirectory() as d:
        png = Path(d) / "frame.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(args.seconds), "-i", str(args.video), "-frames:v", "1",
                        str(png)], check=True)
        frame = Image.open(png).convert("RGB")
    if frame.size != (1920, 1080):
        raise ValueError(f"expected a 1920x1080 frame, got {frame.size}")
    strip = frame.crop(box).resize((W, H - STRIP_TOP), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H), BG)
    canvas.paste(strip, (0, STRIP_TOP))
    fade = Image.new("L", (W, H), 0)
    for y in range(STRIP_TOP, STRIP_TOP + FADE):
        fade.paste(round(255 * (1 - (y - STRIP_TOP) / FADE)), (0, y, W, y + 1))
    fade.paste(255, (0, 0, W, STRIP_TOP))
    canvas = Image.composite(Image.new("RGB", (W, H), BG), canvas, fade)
    draw = ImageDraw.Draw(canvas)
    f_series = fitted(draw, args.series, "Mardoto-Medium.ttf", 38, 26)
    f_topic = fitted(draw, args.topic, "Mardoto-Bold.ttf", 92, 56)
    f_sub = fitted(draw, args.sub, "Mardoto-Medium.ttf", 60, 36)
    draw.text((MARGIN, 44), args.series, font=f_series, fill=ORANGE)
    draw.text((MARGIN, 108), args.topic, font=f_topic, fill=INK)
    draw.text((MARGIN, 108 + round(f_topic.size * 1.25)), args.sub, font=f_sub, fill=BLUE)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(args.out, quality=92)
    size = args.out.stat().st_size
    if size > 2 * 1024 * 1024:
        raise ValueError(f"{args.out} is {size} bytes, over YouTube's 2 MB thumbnail limit")
    log.info(f"wrote {args.out} ({size // 1024} KB), topic {f_topic.size} px, sub {f_sub.size} px")


if __name__ == "__main__":
    main()
