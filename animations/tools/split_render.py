"""Render one long Manim scene as parallel chunks and join them, with the narration and subtitles laid back on.

Why: a manim render uses one core, so a 7-8 min narrated video takes ~17 min at 1080p30 on the laptop and no less on
a cloud VM. Split into K chunks of animations rendered at the same time, it takes about 1/K of that plus a short
planning pass (owner, 2026-12-04, DECISIONS #35).

How:
  1. plan: the scene runs once with every animation skipped (`manim -n <huge>`), patched in two ways. A skipped
     animation advances the scene clock by the whole frames a render would write: manim adds the exact run time when
     skipping but whole frames when rendering, so a skipped stretch would drift by about half a frame per animation,
     and the narration's waits read that clock. And every add_sound / add_subcaption is recorded, also when skipped
     (manim drops sounds while skipping). Result: plan.json with each animation's start time, frames and whether it
     is a static wait.
  2. chunks: K contiguous ranges of animations with about equal rendering work (frames of the moving animations; a
     static wait renders a single frame), each rendered by `manim -n first,last` in its own process and its own
     media folder (own TeX cache: two processes compiling into one media/Tex break each other, see _learnings).
  3. join: the chunk videos are concatenated without re-encoding, the narration clips are placed at their recorded
     times into one WAV and muxed as AAC, and the subtitles are written as .srt. The result goes where manim would
     write it (media/videos/<file>/<quality>/<Scene>.mp4), so render_check.py --skip-render and the review steps work
     as before.
  Checks, all fatal: a chunk's clock at its first animation equals the plan's; every chunk and the joined video have
  exactly the planned frame count, the matching duration and no audio stream (a chunk with audio or a gap in the
  timestamps would shift what follows); no narration clip runs past the end of the video.

Only for scenes whose look does not depend on per-frame time steps: always_redraw and ValueTracker are fine, updaters
that integrate dt are not (a skipped animation runs its updaters once, at its end).

Usage (from animations/):
    uv run python tools/split_render.py scenes/sequence_limit_narrated.py SequenceLimitNarrated --jobs 4
    uv run python tools/split_render.py scenes/x.py X --jobs 12            # on a 12-vCPU VM (cloud/gce_render.sh)
    uv run python tools/render_check.py scenes/x.py X --quality f --skip-render     # frames and layout, as usual
Options: --quality l|m|h|f|v|d (default f = 1080p30; v, d: upright 1080x1920 at 60 fps and its draft), --chunks K (default 3 x jobs), --encoder-option KEY=VALUE
(repeatable, passed to manim, e.g. threads=1), --keep (keep the work folder media/split/<Scene>/<time>/; by default
it is removed after a successful join and kept after a failure).
Measured 2026-12-04 (DECISIONS #35): FunctionLimitNarrated (4:43) in 2 chunks on the laptop gave all 8497 frames
bit-identical to a plain render, the same .srt, audio 21 ms later (AAC encoder delay, constant) - but it took 844 s
against 589 s for the plain render. Each chunk ran 1.6-2.6x slower than the same animations in the plain render
(0-75: 697 s against 426 s; 76-131: 440 s against 144 s), although a render uses only about 1-1.5 cores (measured:
1.5 cores at steady state, x264 encodes in a thread of its own). Likely cause, not measured: the laptop's power limit
(i7-1165G7, 15-28 W) lowers the clock when two renders run, so total throughput barely grows. On a VM it pays:
SequenceLimitNarrated (9:37) on an n2-custom-8-16384 with --jobs 6 took 301 s (plan 54 s, 18 chunks 217 s, join
29 s) against 1207 s for a plain render on the laptop, same 17315 frames (cloud/gce_render.sh with `split=6`,
DECISIONS #35). Runtime: plan pass ~1 min plus ~40 s copying the caches on
Windows, then the chunks, then ~40 s to join. The run logs progress with an ETA every 30 s and its total time at the
end. Needs ffmpeg and ffprobe on PATH.
Do not start it while another manim process writes into media/Tex (the caches are copied from there).
"""
import argparse
import json
import logging
import os
import re
import shutil
import subprocess
import sys
import time
import wave
from pathlib import Path

ANIM_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = ANIM_DIR.parent
MEDIA_DIR = ANIM_DIR / "media"
SPLIT_DIR = MEDIA_DIR / "split"
# The formats of all tools (render_check.py and layout_check.py read them here): manim's video_dir names for -ql / -qm / -qh;
# "f" = 1080p at 30 fps (-qh --fps 30), for the long analysis videos (owner 2026-11-27: 1080p; 60 fps would double frames and
# size for slow animations that do not need it); upright (shorts, 9:16): "v" = 1080x1920 at 60 fps, "d" = its small draft.
# An upright scene sets config.frame_width = 9 and config.frame_height = 16 itself: manim keeps its wide frame otherwise.
QUALITY_DIRS = {"l": "480p15", "m": "720p30", "h": "1080p60", "f": "1080p30", "v": "1920p60", "d": "960p30"}
FPS = {"l": 15, "m": 30, "h": 60, "f": 30, "v": 60, "d": 30}
UPRIGHT = {"v": (1080, 1920), "d": (540, 960)}                                  # pixels
PLAN_ALL_SKIPPED = 10 ** 9            # -n start beyond any scene: every animation is skipped
PROGRESS_EVERY = 30                   # seconds between progress lines

log = logging.getLogger("split_render")


class SplitError(Exception):
    """A failure that stops the run; main() logs it at ERROR level and exits 1."""


def setup_logging():
    (REPO_ROOT / "logs").mkdir(exist_ok=True)
    log.setLevel(logging.INFO)
    fmt = logging.Formatter("%(asctime)s %(levelname)-7s %(message)s")
    for h in (logging.StreamHandler(sys.stdout),
              logging.FileHandler(REPO_ROOT / "logs" / "split_render.log", encoding="utf-8")):
        h.setFormatter(fmt)
        log.addHandler(h)


def manim_quality(quality):
    if quality in UPRIGHT:
        w, h = UPRIGHT[quality]
        return ["-r", f"{w},{h}", "--fps", str(FPS[quality])]
    return ["-q", "h", "--fps", "30"] if quality == "f" else ["-q", quality]


# ---------------------------------------------------------------- worker (runs inside the manim subprocess)

def install_patches(records):
    """Patch manim so skipped animations keep render-mode time, and record every play, sound and subtitle."""
    import numpy as np
    from manim import config
    from manim.manager import Manager
    from manim.renderer.cairo_renderer import CairoRenderer

    orig_play, orig_sub = CairoRenderer.play, Manager.add_subcaption

    def play(self, scene, *args, **kwargs):
        t0, index = self.time, self.num_plays
        orig_play(self, scene, *args, **kwargs)          # raises EndSceneEarlyException past the -n range
        frozen = scene.is_current_animation_frozen_frame()
        dt = 1 / self.camera.frame_rate
        if frozen:                                       # freeze_current_frame: one add_frame of int(d / dt) frames
            frames = int(scene.duration / dt)
            t_render = t0 + frames * dt
        else:                                            # play_internal: one add_frame per np.arange step
            frames = len(np.arange(0, scene.duration, 1 / config.frame_rate))
            t_render = t0
            for _ in range(frames):
                t_render += dt
        if self.skip_animations:
            self.time = t_render                         # manim added the exact duration; use what a render adds
        elif abs(self.time - t_render) > 1e-9:
            raise RuntimeError(f"animation {index}: rendered clock {self.time!r} != predicted {t_render!r}; "
                               f"manim's frame rules changed, the split timing is not valid")
        records["plays"].append({"index": index, "t0": t0, "frames": frames, "static": bool(frozen),
                                 "skipped": bool(self.skip_animations)})

    def add_sound(self, sound_file, time_offset=0, gain=None, **kwargs):
        # record only, never add: in a chunk, manim would place the clip at its global time, so the chunk's audio
        # would start with silence and could outlast its video, and the concat would then shift the next chunk
        records["sounds"].append({"t": self.time + time_offset, "file": str(Path(sound_file).resolve()),
                                  "gain": gain})

    def add_subcaption(self, content, duration=1, offset=0):
        records["subs"].append({"start": self.time + offset, "end": self.time + offset + duration,
                                "text": content})
        return orig_sub(self, content, duration, offset)

    CairoRenderer.play, Manager.add_sound, Manager.add_subcaption = play, add_sound, add_subcaption


def worker(spec_json):
    """Render (or only plan) one range of animations in this process and write the records next to it."""
    spec = json.loads(spec_json)
    records = {"plays": [], "sounds": [], "subs": []}
    install_patches(records)
    from manim.__main__ import main as manim_main
    enc = [a for kv in spec.get("encoder_options", []) for a in ("--encoder-option", kv)]
    sys.argv = ["manim", "render", *manim_quality(spec["quality"]), "--disable_caching", *enc,
                "--media_dir", spec["media_dir"], "--progress_bar", "none", "-n", spec["range"],
                spec["scene_file"], spec["scene"]]
    code = 0
    try:
        manim_main()
    except SystemExit as e:
        code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    Path(spec["records"]).write_text(json.dumps(records), encoding="utf-8")
    sys.exit(code)


# ---------------------------------------------------------------- orchestrator

def run_worker(spec, log_path):
    # unbuffered: the progress lines read the workers' logs while they run
    env = dict(os.environ, COLUMNS="240", PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONUNBUFFERED="1")
    fh = open(log_path, "w", encoding="utf-8")
    proc = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "--worker", json.dumps(spec)],
                            cwd=ANIM_DIR, env=env, stdin=subprocess.DEVNULL, stdout=fh, stderr=subprocess.STDOUT)
    return proc, fh


def seed_caches(src_media, dst_media):
    """Copy the TeX and Pango text caches, so a worker compiles only formulas it has not seen."""
    for sub in ("Tex", "texts"):
        if (src_media / sub).is_dir():
            shutil.copytree(src_media / sub, dst_media / sub, dirs_exist_ok=True)


def tail(path, n=25):
    lines = Path(path).read_text(encoding="utf-8", errors="replace").splitlines()
    return "\n".join(lines[-n:])


def plan_pass(args, run_dir):
    media = run_dir / "plan"
    media.mkdir(parents=True)
    seed_caches(MEDIA_DIR, media)
    rec = run_dir / "plan.json"
    spec = {"quality": args.quality, "media_dir": str(media), "range": str(PLAN_ALL_SKIPPED),
            "scene_file": args.scene_file, "scene": args.scene, "records": str(rec)}
    t0 = time.perf_counter()
    log.info("plan pass: running the scene with every animation skipped")
    proc, fh = run_worker(spec, run_dir / "plan.log")
    code = proc.wait()
    fh.close()
    if code != 0 or not rec.exists():
        raise SplitError(f"plan pass failed (exit {code}); last lines of {run_dir / 'plan.log'}:\n"
                         f"{tail(run_dir / 'plan.log')}")
    plan = json.loads(rec.read_text(encoding="utf-8"))
    if not plan["plays"]:
        raise SplitError("the plan has no animations")
    frames = sum(p["frames"] for p in plan["plays"])
    log.info(f"plan pass done in {time.perf_counter() - t0:.0f} s: {len(plan['plays'])} animations, {frames} frames "
             f"({frames / FPS[args.quality]:.1f} s of video), {len(plan['sounds'])} sounds, {len(plan['subs'])} "
             f"subtitles")
    return plan


def make_chunks(plays, k):
    """K contiguous index ranges with about equal work; a static wait costs one frame, a moving animation its frames
    plus a small per-animation overhead."""
    work = [(1 if p["static"] else p["frames"]) + 2 for p in plays]
    total = sum(work)
    k = max(1, min(k, len(plays)))
    chunks, start, acc = [], 0, 0
    for i, w in enumerate(work):
        acc += w
        if len(chunks) < k - 1 and acc >= total * (len(chunks) + 1) / k and i < len(plays) - 1:
            chunks.append((start, i))
            start = i + 1
    chunks.append((start, len(plays) - 1))
    return chunks, work


def count_frames(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                          "stream=nb_read_packets", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True)
    return int(out.stdout.strip())


def check_video(path, frames, fps, what):
    """Exactly `frames` frames, no audio stream, and a duration of frames / fps (a gap in the timestamps would make
    it longer even with the right frame count)."""
    n = count_frames(path)
    if n != frames:
        raise SplitError(f"{what}: {n} frames, plan says {frames}")
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type", "-of",
                          "json", str(path)], capture_output=True, text=True, check=True)
    info = json.loads(out.stdout)
    if any(s["codec_type"] == "audio" for s in info["streams"]):
        raise SplitError(f"{what}: has an audio stream; the chunks must be video only")
    dur = float(info["format"]["duration"])
    if abs(dur - frames / fps) > 1.5 / fps:
        raise SplitError(f"{what}: lasts {dur:.3f} s, {frames} frames at {fps} fps make {frames / fps:.3f} s")


def render_chunks(args, run_dir, plan, chunks, work):
    plays = plan["plays"]
    stem = Path(args.scene_file).stem
    planned = {i: sum(p["frames"] for p in plays[a:b + 1]) for i, (a, b) in enumerate(chunks)}
    chunk_work = {i: sum(work[a:b + 1]) for i, (a, b) in enumerate(chunks)}
    total_work = sum(chunk_work.values())
    pending = list(range(len(chunks)))
    running = {}                       # chunk index -> (proc, file handle, log path)
    done = set()
    t0 = time.perf_counter()
    last_report = t0
    log.info(f"rendering {len(chunks)} chunks, {args.jobs} at a time: "
             + ", ".join(f"{a}-{b}" for a, b in chunks))
    while pending or running:
        while pending and len(running) < args.jobs:
            i = pending.pop(0)
            a, b = chunks[i]
            media = run_dir / f"chunk_{i:02d}"
            media.mkdir()
            seed_caches(run_dir / "plan", media)
            spec = {"quality": args.quality, "media_dir": str(media), "range": f"{a},{b}",
                    "encoder_options": args.encoder_option,
                    "scene_file": args.scene_file, "scene": args.scene, "records": str(media / "records.json")}
            proc, fh = run_worker(spec, media / "render.log")
            running[i] = (proc, fh, media / "render.log")
        time.sleep(2)
        for i in list(running):
            proc, fh, lp = running[i]
            if proc.poll() is None:
                continue
            fh.close()
            del running[i]
            if proc.returncode != 0:
                for p, f, _ in running.values():
                    p.kill()
                    f.close()
                raise SplitError(f"chunk {i} ({chunks[i][0]}-{chunks[i][1]}) failed (exit {proc.returncode}); "
                                 f"last lines of {lp}:\n{tail(lp)}")
            done.add(i)
            log.info(f"  chunk {i} done after {time.perf_counter() - t0:.0f} s ({len(done)}/{len(chunks)})")
        now = time.perf_counter()
        if now - last_report >= PROGRESS_EVERY and running:
            last_report = now
            got = sum(chunk_work[i] for i in done)
            for i, (_, _, lp) in running.items():
                a, b = chunks[i]
                n = len(re.findall(r"Partial movie file written", lp.read_text(encoding="utf-8", errors="replace")))
                got += sum(work[a:a + n])
            frac = got / total_work
            eta = (now - t0) * (1 - frac) / frac if frac > 0 else float("nan")
            log.info(f"  {frac:.0%} of the work, {now - t0:.0f} s elapsed, ~{eta:.0f} s left")
    # checks: each chunk's clock and frame count against the plan
    outputs = []
    for i, (a, b) in enumerate(chunks):
        media = run_dir / f"chunk_{i:02d}"
        rec = json.loads((media / "records.json").read_text(encoding="utf-8"))
        first = next((p for p in rec["plays"] if p["index"] == a), None)
        if first is None or first["skipped"] or abs(first["t0"] - plays[a]["t0"]) > 1e-6:
            raise SplitError(f"chunk {i}: clock at animation {a} is {first and first['t0']!r}, plan says "
                             f"{plays[a]['t0']!r}")
        out = media / "videos" / stem / QUALITY_DIRS[args.quality] / f"{args.scene}.mp4"
        if not out.exists():
            raise SplitError(f"chunk {i}: no video at {out}")
        check_video(out, planned[i], FPS[args.quality], f"chunk {i}")
        outputs.append(out)
    log.info(f"all chunks rendered in {time.perf_counter() - t0:.0f} s; clocks, frame counts and durations match "
             f"the plan")
    return outputs


def build_audio(plan, total_s, wav_out):
    """Every recorded sound at its time in one WAV of the video's length (int16, like the clips)."""
    import numpy as np
    params, track = None, None
    for s in plan["sounds"]:
        if s["gain"] is not None:
            raise SplitError(f"sound {s['file']} has a gain; not supported by the join, add it here first")
        with wave.open(s["file"], "rb") as w:
            p = (w.getnchannels(), w.getsampwidth(), w.getframerate())
            data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, p[0])
        if p[1] != 2:
            raise SplitError(f"{s['file']}: {8 * p[1]}-bit audio, the join expects 16-bit")
        if params is None:
            params = p
            track = np.zeros((round(total_s * p[2]), p[0]), dtype=np.int32)
        elif p != params:
            raise SplitError(f"{s['file']}: audio format {p} differs from the first clip's {params}")
        i0 = round(s["t"] * params[2])
        if i0 + len(data) > len(track):
            raise SplitError(f"{Path(s['file']).name} at {s['t']:.2f} s runs {(i0 + len(data) - len(track)) / params[2]:.2f}"
                             f" s past the end of the video ({total_s:.2f} s)")
        track[i0:i0 + len(data)] += data
    if track is None:
        return False
    with wave.open(str(wav_out), "wb") as w:
        w.setnchannels(params[0])
        w.setsampwidth(2)
        w.setframerate(params[2])
        w.writeframes(np.clip(track, -32768, 32767).astype(np.int16).tobytes())
    return True


def join(args, run_dir, plan, outputs):
    import datetime
    import srt
    stem = Path(args.scene_file).stem
    final_dir = MEDIA_DIR / "videos" / stem / QUALITY_DIRS[args.quality]
    final_dir.mkdir(parents=True, exist_ok=True)
    final = final_dir / f"{args.scene}.mp4"
    total_frames = sum(p["frames"] for p in plan["plays"])
    total_s = total_frames / FPS[args.quality]
    lst = run_dir / "concat.txt"
    lst.write_text("".join(f"file '{o.as_posix()}'\n" for o in outputs), encoding="utf-8")
    video = run_dir / "video_only.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-map", "0:v",
                    "-c", "copy", str(video)], check=True)
    check_video(video, total_frames, FPS[args.quality], "joined video")
    wav = run_dir / "narration.wav"
    if build_audio(plan, total_s, wav):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(wav), "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-b:a", "128k", str(final)], check=True)
    else:
        shutil.copyfile(video, final)
    if plan["subs"]:
        subs = [srt.Subtitle(index=i + 1, start=datetime.timedelta(seconds=s["start"]),
                             end=datetime.timedelta(seconds=s["end"]), content=s["text"])
                for i, s in enumerate(plan["subs"])]
        final.with_suffix(".srt").write_text(srt.compose(subs), encoding="utf-8")
    log.info(f"joined: {final.relative_to(ANIM_DIR).as_posix()}, {total_s:.2f} s, {total_frames} frames, "
             f"{final.stat().st_size / 1e6:.1f} MB, {len(plan['sounds'])} sounds, {len(plan['subs'])} subtitles")
    return final


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--worker":
        worker(sys.argv[2])
        return 0
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("scene_file", help="path relative to animations/, e.g. scenes/x.py")
    ap.add_argument("scene")
    ap.add_argument("--jobs", type=int, required=True, help="processes at the same time (one core each)")
    ap.add_argument("--chunks", type=int, default=None,
                    help="number of chunks (default: 3 x --jobs, so a process that finishes early takes the next one; "
                         "the work estimate per animation is rough, 2 chunks on 2026-12-04 took 697 s and 440 s)")
    ap.add_argument("--encoder-option", action="append", default=[], metavar="KEY=VALUE",
                    help="passed to manim's --encoder-option for the chunks, e.g. threads=1 or preset=veryfast "
                         "(x264 spreads over all cores by default)")
    ap.add_argument("--quality", choices=sorted(QUALITY_DIRS), default="f")
    ap.add_argument("--keep", action="store_true", help="keep the work folder after a successful join")
    args = ap.parse_args()
    setup_logging()
    if not (ANIM_DIR / args.scene_file).exists():
        log.error(f"no scene file {args.scene_file} under {ANIM_DIR}")
        return 2
    for tool in ("ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            log.error(f"{tool} is not on PATH")
            return 2
    t_start = time.perf_counter()
    run_dir = SPLIT_DIR / args.scene / time.strftime("%Y%m%d-%H%M%S")
    run_dir.mkdir(parents=True)
    log.info(f"split render of {args.scene} ({args.scene_file}) at -q{args.quality}, work folder "
             f"{run_dir.relative_to(ANIM_DIR).as_posix()}")
    try:
        plan = plan_pass(args, run_dir)
        chunks, work = make_chunks(plan["plays"], args.chunks or 3 * args.jobs)
        outputs = render_chunks(args, run_dir, plan, chunks, work)
        join(args, run_dir, plan, outputs)
    except (SplitError, subprocess.CalledProcessError) as e:
        log.error(f"{e}\nwork folder kept: {run_dir}")
        return 1
    if not args.keep:
        # remove only the folder this run created: under media/split/<Scene>/, named by its start time
        if run_dir.parent.parent == SPLIT_DIR and re.fullmatch(r"\d{8}-\d{6}", run_dir.name):
            shutil.rmtree(run_dir)
        else:
            log.error(f"not removing unexpected work folder {run_dir}")
            return 1
    log.info(f"done in {time.perf_counter() - t_start:.0f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
