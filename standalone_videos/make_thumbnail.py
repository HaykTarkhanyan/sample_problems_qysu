"""YouTube thumbnail (1280x720 JPEG) for a standalone video: a hook layout made to be clicked, not a course card.

Left: a kicker line (white), a struck-through 'before' line (red), one huge number (orange, glowing) and a short
question (blue). Right: a picture cut from the video (--crop), faded into the background on its left edge. Font:
Mardoto (umath's font, kept in the timestamp_generation_agentic repo). The course videos use
animations/tools/non_essential/make_yt_thumbnail.py instead (series, topic, subtitle over a plot strip).
Owner, 2026-12-12: "pls create nice thumbail real nice and clickuble" for the 100 prisoners video.

Usage (from the repo root):
    python standalone_videos/make_thumbnail.py VIDEO.mp4 SECONDS OUT.jpg --crop x0,y0,x1,y1 \
        --kicker "100 բանտարկյալ" --before "Պատահական՝ ≈0%" --big "31%" --question "Ինչպե՞ս"
--crop is in the video's own pixels (1920x1080 for a final render). Runtime: about a second.
"""
import argparse
import logging
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONTS = Path.home() / "OneDrive" / "Desktop" / "timestamp_generation_agentic" / "fonts" / "mardoto"
BG, INK, BLUE, ORANGE, RED = (0x1B, 0x24, 0x30), (0xF2, 0xF4, 0xF7), (0x7F, 0xA8, 0xFF), (0xFF, 0xB0, 0x00), (0xFF, 0x4D, 0x5E)
W, H = 1280, 720
LEFT = 64                       # text margin
PIC_X = 520                     # the picture fills x = PIC_X .. W, faded in over its first FADE columns
FADE = 170

(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "make_thumbnail.log", encoding="utf-8")])
log = logging.getLogger("make_thumbnail")


def font(name, size):
    path = FONTS / name
    if not path.exists():
        raise FileNotFoundError(f"font {path} is missing")
    return ImageFont.truetype(str(path), size)


def grab(video, t):
    with tempfile.TemporaryDirectory() as d:
        png = Path(d) / "f.png"
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(video),
                        "-frames:v", "1", str(png)], check=True)
        return Image.open(png).convert("RGB")


def fit_size(draw, text, name, start, max_w):
    """The biggest size <= start at which text fits in max_w pixels."""
    size = start
    while size > 10 and draw.textlength(text, font=font(name, size)) > max_w:
        size -= 2
    return font(name, size)


def glow_text(img, xy, text, fnt, fill, glow, radius):
    """Text with a soft coloured glow behind it and a dark shadow under it."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).text(xy, text, font=fnt, fill=glow + (190,))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(radius)))
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).text((xy[0] + 5, xy[1] + 7), text, font=fnt, fill=(0, 0, 0, 170))
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(4)))
    ImageDraw.Draw(img).text(xy, text, font=fnt, fill=fill)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("video")
    ap.add_argument("seconds", type=float)
    ap.add_argument("out")
    ap.add_argument("--crop", required=True, help="x0,y0,x1,y1 in the video's pixels")
    ap.add_argument("--kicker", required=True)
    ap.add_argument("--before", required=True)
    ap.add_argument("--big", required=True)
    ap.add_argument("--question", required=True)
    a = ap.parse_args()

    frame = grab(a.video, a.seconds)
    x0, y0, x1, y1 = (int(v) for v in a.crop.split(","))
    pic = frame.crop((x0, y0, x1, y1))
    pw, ph = W - PIC_X, H
    scale = max(pw / pic.width, ph / pic.height)                 # cover the area, centred
    pic = pic.resize((round(pic.width * scale), round(pic.height * scale)), Image.LANCZOS)
    left, top = (pic.width - pw) // 2, (pic.height - ph) // 2
    pic = pic.crop((left, top, left + pw, top + ph))

    img = Image.new("RGBA", (W, H), BG + (255,))
    # a soft warm light behind the number, a cool one behind the picture
    light = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(light)
    d.ellipse((-120, 170, 560, 650), fill=ORANGE + (40,))
    d.ellipse((700, -100, 1400, 600), fill=BLUE + (28,))
    img.alpha_composite(light.filter(ImageFilter.GaussianBlur(110)))
    mask = Image.new("L", (pw, ph), 255)
    md = ImageDraw.Draw(mask)
    for x in range(FADE):
        md.line([(x, 0), (x, ph)], fill=round(255 * (x / FADE) ** 1.6))
    img.paste(pic.convert("RGBA"), (PIC_X, 0), mask)

    draw = ImageDraw.Draw(img)
    text_w = PIC_X + 40 - LEFT
    fk = fit_size(draw, a.kicker, "Mardoto-Black.ttf", 66, text_w)
    glow_text(img, (LEFT, 46), a.kicker, fk, INK, (0, 0, 0), 8)
    fb = fit_size(draw, a.before, "Mardoto-Bold.ttf", 50, text_w)
    yb = 46 + fk.size + 26
    glow_text(img, (LEFT, yb), a.before, fb, RED, (0, 0, 0), 6)
    bw = ImageDraw.Draw(img).textlength(a.before, font=fb)
    sy = yb + fb.size * 0.62
    ImageDraw.Draw(img).line([(LEFT - 6, sy), (LEFT + bw + 6, sy)], fill=RED, width=7)
    fbig = fit_size(draw, a.big, "Mardoto-Black.ttf", 300, text_w + 40)
    ybig = yb + fb.size + 4
    glow_text(img, (LEFT - 8, ybig), a.big, fbig, ORANGE, ORANGE, 26)
    fq = fit_size(draw, a.question, "Mardoto-Black.ttf", 92, text_w)
    glow_text(img, (LEFT, H - fq.size - 64), a.question, fq, BLUE, BLUE, 14)

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, quality=93)
    log.info(f"{out} ({out.stat().st_size // 1024} KB), frame {a.seconds} s, crop {a.crop}")


if __name__ == "__main__":
    main()
