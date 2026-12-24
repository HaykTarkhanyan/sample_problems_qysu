"""Still pictures of the saddle video without rendering it: every animation is skipped and the settled picture is saved.

    python tools/ma_saddle_stills.py dense|ends|moves [beat ...]          (from animations/, NARRATION_DRAFT=1, on the bench)

dense: just before every new cue and at the end of every beat; ends: the end of every beat; moves: also every 0,8 s while something moves by
itself (the turning section, the growing b). Sheets of 12 pictures go to media/stills/; one picture in memory at a time.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scenes"))
from manim import config  # noqa: E402

config.update({"pixel_width": 1280, "pixel_height": 720, "frame_rate": 30, "disable_caching": True, "dry_run": True, "progress_bar": "none",
               "verbosity": "WARNING", "from_animation_number": 10**9})
import ma_saddle_narrated as M  # noqa: E402

mode, only = sys.argv[1], sys.argv[2:]
out = Path("media/stills")
out.mkdir(parents=True, exist_ok=True)
files = []


def shot(scene, tag):
    if only and scene._key not in only:
        return
    scene.renderer.update_frame(scene, ignore_skipping=True)
    f = out / f"{len(files):03d}_{scene._key}_{tag}_{scene.renderer.time - scene._t0:.1f}.png"
    scene.renderer.camera.get_image().convert("RGB").save(f)
    files.append(f)


class Stills(M.MaSaddleNarrated):
    busy = False

    def wait(self, duration=1.0, **kw):
        t = self.renderer.time
        if mode != "moves" or self.busy or duration < 1.0 or not any(a < t + duration and b > t for a, b in self.spans):
            return super().wait(duration, **kw)
        self.busy, n = True, max(1, round(duration / 0.8))
        for i in range(n):
            super().wait(duration / n, **kw)
            if i < n - 1:
                shot(self, "move")
        self.busy = False

    def until_phrase(self, phrase, lead=0.3):
        super().until_phrase(phrase, lead)
        if mode != "ends":
            shot(self, "cue")

    def finish_beat(self):
        super().finish_beat()
        shot(self, "end")


Stills().render()
COLS, W, H = 3, 640, 360
for s in range(0, len(files), 12):
    part = files[s:s + 12]
    sheet = Image.new("RGB", (COLS * W + 12, -(-len(part) // COLS) * (H + 18)), "black")
    draw = ImageDraw.Draw(sheet)
    for i, f in enumerate(part):
        x, y = i % COLS * (W + 6), i // COLS * (H + 18)
        with Image.open(f) as im:
            sheet.paste(im.resize((W, H), Image.LANCZOS), (x, y + 18))
        draw.text((x + 4, y + 3), f.stem, fill="white")
    sheet.save(out / f"sheet_{mode}_{s // 12:02d}.png")
print(len(files), "pictures")
