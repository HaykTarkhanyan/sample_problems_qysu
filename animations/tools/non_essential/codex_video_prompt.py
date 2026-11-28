"""Prepare one Codex session that writes a narrated video (narration + scene) for a topic in codex_video_topics.toml.

Writes <out>/<key>.md (codex_video_brief.md + the topic's text), renders the topic's book pages from musoyan_1.pdf
at 140 dpi into <out>/pages/ (the PDF's text layer is broken, so Codex reads images), and logs the exact
`codex exec` command to run (in the background: a session takes 20-30 min and ~15-19% of the Codex 5-hour window).
Nothing is launched and nothing in the repo is changed.

Usage (from animations/):
    uv run python tools/non_essential/codex_video_prompt.py --list
    uv run python tools/non_essential/codex_video_prompt.py <key> [--out DIR] [--model MODEL] [--pdf PATH]
Runtime: ~1 s per page (pdftoppm, from poppler, must be on PATH).

After the session: check its files with check_anchors.py, py_compile and the Armenian lint, then voice them with
tts_gemini.py, soften_breaths.py and level_narration.py (README "Narration").
"""
import argparse
import logging
import subprocess
import sys
import tempfile
import time
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]                       # the repo (parents: tools, animations, repo)
PDF = ROOT.parent / "code" / "manr_munr" / "opus_4_8_musoyan_qrs" / "musoyan_1.pdf"   # outside the repo
DPI = 140

(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "codex_video_prompt.log", encoding="utf-8")])
log = logging.getLogger("codex_video_prompt")


def topics() -> dict:
    data = tomllib.loads((HERE / "codex_video_topics.toml").read_text(encoding="utf-8"))
    return {t["key"]: t for t in data["topic"]}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("key", nargs="?", help="topic key from codex_video_topics.toml")
    ap.add_argument("--list", action="store_true", help="list the topics and whether their scene exists")
    ap.add_argument("--out", type=Path, default=Path(tempfile.gettempdir()) / "codex_video",
                    help="folder for the prompt, page images, Codex log and report (default: system temp)")
    ap.add_argument("--model", default="gpt-6.1-sol", help="the strongest model the Codex account can use")
    ap.add_argument("--pdf", type=Path, default=PDF)
    args = ap.parse_args()
    all_topics = topics()
    if args.list or not args.key:
        for key, t in all_topics.items():
            done = (ROOT / "animations" / "scenes" / f"{key}_narrated.py").exists()
            log.info(f"{key:28s} {t['cls']:32s} pages {t['pages'][0]}-{t['pages'][-1]}  {'written' if done else 'TO DO'}")
        return
    if args.key not in all_topics:
        raise SystemExit(f"unknown topic {args.key!r}; see --list")
    if not args.pdf.exists():
        raise FileNotFoundError(f"book PDF not found: {args.pdf} (pass --pdf)")
    t0, t = time.time(), all_topics[args.key]
    pages_dir = args.out / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)
    images = []
    for p in t["pages"]:
        stem = pages_dir / f"p{p:03d}"
        subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", str(DPI), "-png", "-singlefile", str(args.pdf),
                        str(stem)], check=True)
        images.append(stem.with_suffix(".png"))
        log.info(f"page {p} rendered")
    prompt = args.out / f"{args.key}.md"
    prompt.write_text((HERE / "codex_video_brief.md").read_text(encoding="utf-8") + t["text"], encoding="utf-8")
    image_args = " ".join(f'-i "{i.as_posix()}"' for i in images)
    out = args.out.as_posix()
    log.info(f"prompt: {prompt} ({len(prompt.read_text(encoding='utf-8'))} chars), {len(images)} pages, "
             f"{time.time() - t0:.1f} s")
    log.info("run in the background (Git Bash), then check the log's first lines for 'model:' or ERROR:\n"
             f"codex exec --dangerously-bypass-approvals-and-sandbox -m {args.model} "
             f"-c model_reasoning_effort='\"xhigh\"' -C \"{ROOT.as_posix()}\" -o \"{out}/{args.key}_out.md\" "
             f"{image_args} -- - < \"{prompt.as_posix()}\" > \"{out}/{args.key}.log\" 2>&1")


if __name__ == "__main__":
    main()
