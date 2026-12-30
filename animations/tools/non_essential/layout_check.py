"""Layout check of a HouseScene without rendering it: overlaps and off-frame content with the time and beat of each;
given a rendered video, also the frame of every finding with the two boxes marked, and the settled end frame of
every beat on one sheet (the overall visual check).

Why (owner, 2026-12-12, after five drafts of the 100 prisoners video): "the overlap and overall visual check" is the
part that matters most. Overlaps had been found only by eye on contact sheets of a 16-minute video, and some were
missed until the owner saw them (a formula box over a crossed ring at 8:07, "= 31.5%" running into an axis title).

Usage (from animations/):
    uv run python tools/non_essential/layout_check.py scenes/prisoners_narrated.py PrisonersNarrated
    uv run python tools/non_essential/layout_check.py scenes/prisoners_narrated.py PrisonersNarrated \
        --video media/videos/prisoners_narrated/480p15/PrisonersNarrated_v5b.mp4
Options: --quality l|m|h|f, upright v|d (default l; give the quality of the video, since times match a render only frame for
frame at the same frame rate), --video PATH (default: the scene's usual output, if it exists), --no-frames,
--skip-run (reuse the last layout.json: new sheets for a newer video of unchanged code, in seconds).

What it does:
  1. runs the scene once with every animation skipped (manim -n <huge>), with split_render's patch so the clock
     advances by whole frames exactly as in a render, and with HOUSE_LAYOUT=1: HouseScene then checks every play()
     that moves something (rules in scenes/_template.py, "layout check": text-text, line-in-text, line-in-frame;
     plus the off-frame check it always does). The narration is not played and no video is written;
  2. writes media/checks/<Scene>/layout/layout.json (as HouseScene wrote it) and layout.txt (one line per moment,
     rule and object: time, beat, rule, the texts involved, the other object) and logs the count per rule;
  3. with a video: findings_NN.png (one frame per moment with findings, i.e. per play: every text involved outlined
     in red, the other object in orange, up to 30 frames a sheet) and beats_NN.png (the last frame of every beat,
     0.3 s before the next one starts). Sheets of an earlier run are deleted first.
     Read these sheets; a finding can be intended (a label on its arrow): then mark it in the scene with
     self.allow_overlap(mob), for one beat only with beat=True, or give a helper class `layout_ok = True` (the
     prisoners' Slip, always on its box), and it is no longer reported.
Runtime, measured on this laptop (2026-12-12): PrisonersNarrated (16:41 of video, ~900 animations) 242 s for the
skipped run (most of it the checks; the 14 s template scene: 6 s), then about 0.3 s per frame for the sheets. The run
logs its elapsed time every 30 s and its total at the end.
Exit codes: 0 no findings, 3 findings, 1 the scene failed.
"""
import argparse
import json
import logging
import math
import os
import subprocess
import sys
import time
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
ANIM_DIR = TOOLS.parent
REPO_ROOT = ANIM_DIR.parent
sys.path.insert(0, str(TOOLS))
from split_render import FPS, QUALITY_DIRS, UPRIGHT  # noqa: E402

FRAME_W, FRAME_H = 8 * 16 / 9, 8.0          # manim's frame in scene units; an upright scene has 9 x 16 (main)
PER_SHEET = 30
BEAT_END_LEAD = 0.3                          # seconds before the next beat: the settled end of a beat

log = logging.getLogger("layout_check")


def setup_logging():
    (REPO_ROOT / "logs").mkdir(exist_ok=True)
    log.setLevel(logging.INFO)
    fmt = logging.Formatter("%(asctime)s %(levelname)-7s %(message)s")
    for h in (logging.StreamHandler(sys.stdout),
              logging.FileHandler(REPO_ROOT / "logs" / "layout_check.log", encoding="utf-8")):
        h.setFormatter(fmt)
        log.addHandler(h)


def worker(spec_json):
    """Runs inside the manim subprocess: patch the clock, then run the scene with every animation skipped."""
    spec = json.loads(spec_json)
    from split_render import PLAN_ALL_SKIPPED, install_patches, manim_quality
    install_patches({"plays": [], "sounds": [], "subs": []})
    from manim.__main__ import main as manim_main
    sys.argv = ["manim", "render", *manim_quality(spec["quality"]), "--disable_caching", "--progress_bar", "none",
                "-n", str(PLAN_ALL_SKIPPED), spec["scene_file"], spec["scene"]]
    code = 0
    try:
        manim_main()
    except SystemExit as e:
        code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    sys.exit(code)


def mmss(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def run_scene(args, out_json, run_log):
    spec = {"quality": args.quality, "scene_file": args.scene_file, "scene": args.scene}
    env = dict(os.environ, HOUSE_LAYOUT="1", HOUSE_LAYOUT_OUT=str(out_json), COLUMNS="240",
               PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONUNBUFFERED="1")
    if out_json.exists():
        out_json.unlink()            # our own output of the previous run; a stale file must not pass as this run's
    t0 = time.perf_counter()
    with open(run_log, "w", encoding="utf-8") as fh:
        proc = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "--worker", json.dumps(spec)],
                                cwd=ANIM_DIR, env=env, stdin=subprocess.DEVNULL, stdout=fh, stderr=subprocess.STDOUT)
        next_report = 30
        while proc.poll() is None:
            time.sleep(1)
            if time.perf_counter() - t0 >= next_report:
                log.info(f"scene still running, {next_report} s elapsed")
                next_report += 30
    secs = time.perf_counter() - t0
    if proc.returncode != 0 or not out_json.exists():
        tail = "\n".join(run_log.read_text(encoding="utf-8", errors="replace").splitlines()[-25:])
        raise SystemExit(f"the scene failed (exit {proc.returncode}) after {secs:.0f} s; end of {run_log}:\n{tail}")
    log.info(f"scene ran in {secs:.0f} s with every animation skipped")
    return json.loads(out_json.read_text(encoding="utf-8"))


def grab(video, t, out_png):
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{max(0.0, t):.3f}", "-i", str(video),
                    "-frames:v", "1", str(out_png)], check=True)


def to_px(box, w, h):
    x0, x1, y0, y1 = box
    return ((x0 + FRAME_W / 2) / FRAME_W * w, (FRAME_H / 2 - y1) / FRAME_H * h,
            (x1 + FRAME_W / 2) / FRAME_W * w, (FRAME_H / 2 - y0) / FRAME_H * h)


def sheets(items, header, stem, out_dir):
    from render_check import contact_sheet
    paths = []
    for k in range(0, len(items), PER_SHEET):
        p = out_dir / f"{stem}_{k // PER_SHEET + 1:02d}.png"
        part = items[k:k + PER_SHEET]
        contact_sheet(part, [*header, f"{k + 1}-{k + len(part)} of {len(items)}"], p)
        paths.append(p)
    return paths


def moments(findings):
    """Findings grouped by the play they come from (one frame each), in time order."""
    groups = {}
    for f in findings:
        groups.setdefault((f["play"], f["t"]), []).append(f)
    return [(t, fs) for (_, t), fs in sorted(groups.items())]


def summary_lines(findings):
    """One line per moment, rule and second object: the texts it hits are listed together."""
    lines = []
    for t, fs in moments(findings):
        by = {}
        for f in fs:
            by.setdefault((f.get("rule", f["kind"]), f.get("b", "")), []).append(f.get("a", ""))
        for (rule, b), as_ in by.items():
            a = as_[0] if len(as_) == 1 else f"{len(as_)} texts: {', '.join(as_[:4])}{', ...' if len(as_) > 4 else ''}"
            lines.append(f"{mmss(t):>7}  {(fs[0].get('beat') or '-'):<16} {rule:<18} {a}" + (f"  |  {b}" if b else ""))
    return lines


def frame_sheets(data, video, fps, out_dir, scene):
    from PIL import Image, ImageDraw
    for old in [*out_dir.glob("findings_*.png"), *out_dir.glob("beats_*.png")]:
        old.unlink()                               # our own sheets of the last run: none may pass as this run's
    tmp = out_dir / "frames"
    tmp.mkdir(exist_ok=True)
    items = []
    for n, (t, fs) in enumerate(moments(data["findings"])):
        png = tmp / f"moment_{n:03d}.png"
        grab(video, t - 0.5 / fps, png)
        img = Image.open(png).convert("RGB")
        d = ImageDraw.Draw(img)
        lw = max(2, img.width // 320)
        for f in fs:
            for key, colour in (("box_b", "#ffa000"), ("box_a", "#ff2020")):
                if f.get(key):
                    d.rectangle(to_px(f[key], img.width, img.height), outline=colour, width=lw)
        rules = sorted({f.get("rule", f["kind"]) for f in fs})
        items.append({"image": img, "label": f"#{n + 1} {mmss(t)} {fs[0].get('beat') or ''}", "flagged": True,
                      "notes": [(f"{len(fs)}x {', '.join(rules)}", "#d90012")]})
    paths = sheets(items, [f"{scene}: layout findings, one frame per moment", f"video {video.name}"], "findings",
                   out_dir) if items else []
    beats, items = data["beats"], []
    for n, b in enumerate(beats):
        end = beats[n + 1]["t"] if n + 1 < len(beats) else data["end"]
        png = tmp / f"beat_{n:03d}.png"
        grab(video, end - BEAT_END_LEAD, png)
        items.append({"image": Image.open(png).convert("RGB"), "label": f"{b['key']} (end {mmss(end)})",
                      "flagged": False, "notes": []})
    if items:
        paths += sheets(items, [f"{scene}: the end of every beat", f"video {video.name}"], "beats", out_dir)
    return paths


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--worker":
        worker(sys.argv[2])
        return
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("scene_file")
    ap.add_argument("scene")
    ap.add_argument("--quality", choices=list(QUALITY_DIRS), default="l")
    ap.add_argument("--video")
    ap.add_argument("--no-frames", action="store_true")
    ap.add_argument("--skip-run", action="store_true", help="reuse layout.json of the last run (new sheets only)")
    args = ap.parse_args()
    if args.quality in UPRIGHT:
        global FRAME_W, FRAME_H
        FRAME_W, FRAME_H = 9.0, 16.0
    setup_logging()
    t0 = time.perf_counter()
    scene_file = ANIM_DIR / args.scene_file
    if not scene_file.exists():
        raise SystemExit(f"no scene file {scene_file}")
    out_dir = ANIM_DIR / "media" / "checks" / args.scene / "layout"
    out_dir.mkdir(parents=True, exist_ok=True)
    if args.skip_run:
        data = json.loads((out_dir / "layout.json").read_text(encoding="utf-8"))
    else:
        data = run_scene(args, out_dir / "layout.json", out_dir / "manim_output.log")

    fs = data["findings"]
    lines = summary_lines(fs)
    (out_dir / "layout.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    counts = {}
    for f in fs:
        counts[f.get("rule", f["kind"])] = counts.get(f.get("rule", f["kind"]), 0) + 1
    log.info(f"{len(fs)} finding(s) at {len(moments(fs))} moment(s): {counts or 'none'}; {len(data['beats'])} beats, "
             f"{mmss(data['end'])} of video")
    for line in lines:
        log.info(line)
    log.info(f"list: {out_dir / 'layout.txt'}")

    video = Path(args.video) if args.video else (ANIM_DIR / "media" / "videos" / Path(args.scene_file).stem
                                                 / QUALITY_DIRS[args.quality] / f"{args.scene}.mp4")
    if not video.is_absolute():
        video = ANIM_DIR / video
    if args.no_frames:
        pass
    elif not video.exists():
        log.info(f"no video at {video}: frames skipped (render first, or pass --video)")
    else:
        for p in frame_sheets(data, video, FPS[args.quality], out_dir, args.scene):
            log.info(f"sheet: {p}")
    log.info(f"done in {time.perf_counter() - t0:.0f} s")
    sys.exit(3 if fs else 0)


if __name__ == "__main__":
    main()
