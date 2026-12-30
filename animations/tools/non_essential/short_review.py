"""Review page for one video (made for upright shorts, --wide for 16:9): the video, and beside it the script line by line with clickable times, a line for general
comments, and the open questions. One standalone HTML file, to be opened with the html-review skill (select text, press C).

The video goes in as it is, in full quality: the size limit for shared pages does not hold for a review page
(owner, 2026-12-04, for the Shorts in ughegh_amprop; same for the script beside the video, 2026-12-05).

Usage (from the repo root, about a second):
    python animations/tools/non_essential/short_review.py VIDEO.mp4 NARRATION.hy.json OUT.html --title "..." [--wide] [--note "..." ...]
The .srt next to the video gives the start of every beat; its texts must be those of the narration file.
"""
import argparse
import base64
import html
import json
import logging
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout), logging.FileHandler(ROOT / "logs" / "short_review.log", encoding="utf-8")])
log = logging.getLogger("short_review")

CSS = """
:root { --bg:#f6f7f9; --ink:#1b2430; --muted:#5d6b7a; --card:#fff; --line:#d9dee5; --acc:#0033A0; }
@media (prefers-color-scheme: dark) { :root { --bg:#11161d; --ink:#e8ecf1; --muted:#9aa6b3; --card:#1b2430; --line:#2c3846; --acc:#7ea2ff; } }
* { box-sizing:border-box; } body { margin:0; background:var(--bg); color:var(--ink); font:17px/1.55 system-ui, sans-serif; }
.wrap { display:grid; grid-template-columns:minmax(300px, 46vh) minmax(0, 1fr); gap:32px; max-width:1240px; margin:0 auto; padding:20px; }
.film { position:sticky; top:16px; align-self:start; } video { width:100%; max-height:88vh; border-radius:12px; background:#000; }
h1 { font-size:1.4rem; margin:0 0 4px; } nav a { margin-right:14px; color:var(--acc); } summary { cursor:pointer; } summary h2 { display:inline; font-size:1.1rem; }
details { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:12px 16px; margin:14px 0; }
.row { display:grid; grid-template-columns:64px 1fr; gap:10px; padding:9px 0; border-top:1px solid var(--line); }
button { border:0; background:none; color:var(--acc); font:inherit; cursor:pointer; text-align:left; padding:0; } .on { background:color-mix(in srgb, var(--acc) 12%, transparent); }
.muted { color:var(--muted); } @media (max-width:860px) { .wrap { grid-template-columns:1fr; } .film { position:static; } }
"""
WIDE = ".wrap { grid-template-columns:minmax(0, 1.75fr) minmax(320px, 1fr); max-width:1800px; } @media (max-width:860px) { .wrap { grid-template-columns:1fr; } }"
JS = """
const v = document.querySelector('video'), rows = [...document.querySelectorAll('.row[data-t]')];
rows.forEach(r => r.querySelector('button').onclick = () => { v.currentTime = +r.dataset.t; v.play(); });
v.ontimeupdate = () => { const k = rows.filter(r => +r.dataset.t <= v.currentTime + .05).length - 1; rows.forEach((r, i) => r.classList.toggle('on', i === k)); };
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("video", type=Path)
    ap.add_argument("narration", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--title", required=True)
    ap.add_argument("--wide", action="store_true", help="a 16:9 video: the video takes the larger column")
    ap.add_argument("--note", nargs="*", default=[], help="open questions, one per item")
    a = ap.parse_args()
    beats = json.loads(a.narration.read_text(encoding="utf-8"))
    subs = re.findall(r"\d+\n(\d\d):(\d\d):(\d\d),(\d+) --> .*\n(.+)", a.video.with_suffix(".srt").read_text(encoding="utf-8"))
    if [s[4].strip() for s in subs] != [b["text"].strip() for b in beats]:
        raise ValueError(f"{a.video.with_suffix('.srt')}: the texts are not those of {a.narration}")
    e, rows = html.escape, []
    for (h, m, s, ms, _), b in zip(subs, beats):
        t = int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
        rows.append(f'<div class="row" data-t="{t:.2f}"><button>{int(t // 60)}:{int(t % 60):02d}</button><div>{e(b["text"])} <span class="muted">({e(b["key"])})</span></div></div>')
    notes = "".join(f"<li>{e(n)}</li>" for n in a.note)
    data = base64.b64encode(a.video.read_bytes()).decode("ascii")
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(a.title)}</title>'
            f'<style>{CSS + (WIDE if a.wide else "")}</style></head><body><div class="wrap"><div class="film"><video controls playsinline src="data:video/mp4;base64,{data}"></video></div><main>'
            f'<h1>{e(a.title)}</h1><nav><a href="#general">General</a><a href="#script">Script</a>{"<a href=#open>Open questions</a>" if notes else ""}</nav>'
            f'<details open id="general"><summary><h2>General comments</h2></summary><p class="muted">Select this line and press C for a comment on the whole video.</p></details>'
            f'<details open id="script"><summary><h2>Script</h2></summary><p class="muted">Click a time to jump there.</p>{"".join(rows)}</details>'
            + (f'<details open id="open"><summary><h2>Open questions</h2></summary><ul>{notes}</ul></details>' if notes else "")
            + f'</main></div><script>{JS}</script></body></html>')
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(page, encoding="utf-8")
    log.info("%s: %d lines, %.1f MB", a.out, len(rows), a.out.stat().st_size / 1e6)


if __name__ == "__main__":
    main()
