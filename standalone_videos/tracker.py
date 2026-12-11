"""Planner for the standalone videos: a small local app with the ideas, each video's stage and the plan.

Borrowed from ughegh_amprop's shorts tracker (03_shorts/tools/tracker.py, its DECISIONS #37) at the owner's request
(2026-12-12: "pls borrow dashbaord from ughegh_amprop and create one for us for planning vids"). As there, progress is
read from the repo files on every page load, so it cannot drift, and only the plan is stored:
  idea     a **Vnn. Title.** entry in IDEAS.md (category, hook, its "*In plain words:*" paragraph, top pick, timely:
           all read from that file)
  planned  standalone_videos/<folder>/PLAN.md, where <folder>/video.json names the idea: {"id": "V1", ...}
  script   animations/narration/<narration>.hy.json   ("narration" in video.json)
  voiced   animations/media/narration/<narration>/manifest.json (flagged when its texts no longer match the script)
  draft    animations/media/videos/<scene file>/480p15/*.mp4 or 720p30/*.mp4, the newest ("scene" in video.json)
  final    animations/media/videos/<scene file>/1080p30/<Scene class>.mp4
  live     "published" in video.json: {"youtube": {"url": ..., "at": "2026-12-20"}}
Review rounds come from <folder>/reviews/*_owner_*notes*.md: a checklist row whose last cell is empty is an open note.
The plan (priority, target week, next step, notes per idea; new ideas N1, N2, ...; the release order) lives in
standalone_videos/plan_board.json, edited from the page and versioned with git. media/ is gitignored, so the voiced,
draft and final stages reflect this PC's files.

Usage (from the repo root): python standalone_videos/tracker.py [--port 8791] [--no-open]
Starts in under a second and serves http://127.0.0.1:8791 until Ctrl+C (ughegh's tracker uses 8790).
"""
import argparse
import hashlib
import json
import logging
import os
import re
import sys
import threading
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
ANIM = REPO / "animations"
UI = HERE / "tracker_ui.html"
PLAN = HERE / "plan_board.json"
STAGES = ["idea", "planned", "script", "voiced", "draft", "final", "live"]
WEEK = re.compile(r"^\d{4}-W\d{2}$")
NEW_ID = re.compile(r"^N\d{1,3}$")
HEADER = "X-Tracker"   # browsers send a custom header cross-origin only after a CORS preflight, which this server never answers
LOCK = threading.Lock()

log = logging.getLogger("standalone_tracker")


class PlanError(ValueError):
    """An edit that does not fit the schema (HTTP 400)."""


class Conflict(Exception):
    """plan_board.json changed on disk after the page loaded it (HTTP 409)."""


def setup_logging():
    (REPO / "logs").mkdir(exist_ok=True)
    log.setLevel(logging.INFO)
    fmt = logging.Formatter("%(asctime)s %(levelname)-7s %(message)s")
    for h in (logging.StreamHandler(sys.stdout),
              logging.FileHandler(REPO / "logs" / "standalone_tracker.log", encoding="utf-8")):
        h.setFormatter(fmt)
        log.addHandler(h)


def now():
    return datetime.now().isoformat(timespec="minutes")


def read_json(p, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def write_json(p, data):
    tmp = p.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    os.replace(tmp, p)


def file_hash(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16] if p.exists() else "none"


# ---------------------------------------------------------------- the ideas, from IDEAS.md

ENTRY = re.compile(r"^\*\*(V\d+)\. (.+?)\*\*\s*(?:\[([^\]]+)\])?")


def read_ideas():
    """{id: {id, title, category, source, hook, top, close, timely, votes}} from IDEAS.md; raises if none parse."""
    text = (HERE / "IDEAS.md").read_text(encoding="utf-8")
    lines = text.splitlines()
    ideas, section, sub, cur, in_close, last, plain = {}, "", "", None, False, None, None
    top, votes, close, timely = [], {}, [], set()     # top and close keep the file's order: that is the ranking
    for line in lines:
        if line.startswith("## "):
            section, sub, cur = line[3:].strip(), "", None
            continue
        if line.startswith("### "):
            sub, cur = line[4:].strip(), None
            continue
        if section.startswith("Top picks") and line.startswith("| V"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            top.append(cells[0])
            votes[cells[0]] = cells[-1]
        if section.startswith("Top picks") and (line.startswith("Close behind") or in_close):
            in_close = bool(line.strip())                  # the paragraph runs on over wrapped lines
            close += [v for v in re.findall(r"V\d+", line) if v not in close]
        if section.startswith("Local and timely"):
            timely.update(re.findall(r"\(?(V\d+)\)?", line))
        if line.startswith("*In plain words:*") and last is not None:   # the paragraph after an entry
            plain = last
            plain["plain"] = line[len("*In plain words:*"):].strip()
            continue
        if plain is not None:
            if line.strip():
                plain["plain"] += " " + line.strip()
                continue
            plain = None
        m = ENTRY.match(line)
        if m and section == "Full list":
            cur = {"id": m.group(1), "title": m.group(2).rstrip("."), "category": sub, "source": m.group(3) or "",
                   "text": "", "plain": ""}
            ideas[cur["id"]] = last = cur
            continue
        if cur is not None:
            if not line.strip():
                cur = None
            else:
                cur["text"] += (" " if cur["text"] else "") + line.strip()
    if not ideas:
        raise ValueError("no **Vnn. Title.** entries found under '## Full list' in IDEAS.md")
    for i in ideas.values():
        text = i.pop("text")
        i["notes_full"] = text                      # the technical entry, shown in the dialog under the plain words
        hook = re.search(r"Hook:\s*(.+?)(?=\s(?:Aha|Fresh angle|Angle|Proof|Why):|$)", text)
        # most entries have no "Hook:" label: then the entry's own opening sentences, cut at about 260 characters
        s = hook.group(1) if hook else text
        i["hook"] = s if len(s) <= 260 else s[:s.rfind(" ", 0, 257)] + " ..."
        i["top"], i["close"], i["timely"] = i["id"] in top, i["id"] in close, i["id"] in timely
        i["votes"] = votes.get(i["id"], "")
        # rank: place in the merged top picks (1-12), then the ones close behind; None for the rest
        i["rank"] = (top.index(i["id"]) + 1 if i["top"] else 100 + close.index(i["id"]) if i["close"] else None)
    return ideas


# ---------------------------------------------------------------- the videos, from their folders and media/

def open_notes(folder):
    """(review rounds, open notes): checklist rows "| N3 | ... | |" whose last cell is empty."""
    rounds, open_ = 0, 0
    for p in sorted((folder / "reviews").glob("*_owner_*notes*.md")):
        rounds += 1
        for line in p.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("| ") else []
            if len(cells) >= 3 and re.match(r"^[A-Z]{1,2}\d{1,3}$", cells[0]) and not cells[-1]:
                open_ += 1
    return rounds, open_


def newest(paths):
    paths = [p for p in paths if p.is_file()]
    return max(paths, key=lambda p: p.stat().st_mtime) if paths else None


def video_row(folder, cfg):
    narr, scene = cfg.get("narration"), cfg.get("scene", "")
    sfile, _, scls = scene.partition(":")
    script = ANIM / "narration" / f"{narr}.hy.json" if narr else None
    beats = read_json(script, []) if script else []
    manifest = read_json(ANIM / "media" / "narration" / narr / "manifest.json", None) if narr else None
    voiced = manifest is not None
    outdated = voiced and {b["key"]: b["text"] for b in beats} != {k: v.get("text") for k, v in manifest["beats"].items()}
    vids = ANIM / "media" / "videos" / Path(sfile).stem
    draft = newest([*(vids / "480p15").glob("*.mp4"), *(vids / "720p30").glob("*.mp4")]) if sfile else None
    final = vids / "1080p30" / f"{scls}.mp4" if scls else None
    final = final if final and final.is_file() else None
    published = cfg.get("published") or {}
    stage = ("live" if published else "final" if final else "draft" if draft else "voiced" if voiced
             else "script" if beats else "planned" if (folder / "PLAN.md").exists() else "idea")
    rounds, open_ = open_notes(folder)
    secs = sum(v.get("seconds", 0) for v in manifest["beats"].values()) if voiced else None
    return {"folder": folder.name, "stage": stage, "beats": len(beats), "chars": sum(len(b["text"]) for b in beats),
            "voice_s": round(secs) if secs else None, "voice_outdated": bool(outdated),
            "draft": draft.relative_to(REPO).as_posix() if draft else None,
            "draft_at": datetime.fromtimestamp(draft.stat().st_mtime).isoformat(timespec="minutes") if draft else None,
            "final": final.relative_to(REPO).as_posix() if final else None, "published": published,
            "review_rounds": rounds, "open_notes": open_, "plan_doc": (folder / "PLAN.md").exists()}


def scan(ideas):
    """{idea id: video row} for every folder with a video.json; raises on a video.json naming an unknown idea."""
    rows = {}
    for cfg_path in sorted(HERE.glob("*/video.json")):
        cfg = read_json(cfg_path, {})
        vid = cfg.get("id")
        if vid not in ideas:
            raise ValueError(f"{cfg_path}: id {vid!r} is not an idea in IDEAS.md")
        if vid in rows:
            raise ValueError(f"{cfg_path}: idea {vid} already has the folder {rows[vid]['folder']}")
        rows[vid] = video_row(cfg_path.parent, cfg)
    return rows


def state():
    ideas = read_ideas()
    return {"generated": now(), "stages": STAGES, "ideas": ideas, "videos": scan(ideas),
            "plan": read_json(PLAN, {"new": [], "items": {}, "release": []}), "plan_hash": file_hash(PLAN)}


# ---------------------------------------------------------------- the plan

def check_fields(d, where, extra=()):
    if not isinstance(d, dict):
        raise PlanError(f"{where}: expected an object")
    unknown = set(d) - {"priority", "target_week", "next_step", "notes", *extra}
    if unknown:
        raise PlanError(f"{where}: unknown fields {sorted(unknown)}")
    if d.get("priority") not in (None, 1, 2, 3):
        raise PlanError(f"{where}: priority must be 1, 2 or 3")
    if d.get("target_week") is not None and not WEEK.match(str(d["target_week"])):
        raise PlanError(f"{where}: target week must look like 2026-W51")
    for f in ("next_step", "notes", "title", "hook"):
        if f in d and not isinstance(d[f], str):
            raise PlanError(f"{where}: {f} must be text")


def validate_plan(plan, idea_ids):
    if not isinstance(plan, dict) or set(plan) != {"new", "items", "release"}:
        raise PlanError("the plan must have exactly: new, items, release")
    new_ids = set()
    for n in plan["new"]:
        nid = n.get("id") if isinstance(n, dict) else None
        if not NEW_ID.match(str(nid)) or nid in new_ids:
            raise PlanError(f"bad or repeated new idea id {nid!r} (N then digits)")
        new_ids.add(nid)
        check_fields(n, f"new idea {nid}", extra=("id", "title", "hook"))
        if not n.get("title", "").strip():
            raise PlanError(f"new idea {nid} has no title")
    known = idea_ids | new_ids
    if not isinstance(plan["items"], dict):
        raise PlanError("items must be an object")
    for k, v in plan["items"].items():
        if k not in idea_ids:
            raise PlanError(f"items: {k} is not an idea in IDEAS.md")
        check_fields(v, k)
    if len(set(plan["release"])) != len(plan["release"]) or not set(plan["release"]) <= known:
        raise PlanError("release plan: an unknown or repeated item")


def save_plan(body):
    if not isinstance(body, dict) or set(body) != {"base", "plan"}:
        raise PlanError("expected {base, plan}")
    with LOCK:
        if body["base"] != file_hash(PLAN):
            raise Conflict("plan_board.json changed on disk since this page loaded it: reload the page and redo the edit")
        validate_plan(body["plan"], set(read_ideas()))
        write_json(PLAN, body["plan"])
    log.info("plan saved: %d new ideas, %d items with notes, %d in the release plan",
             len(body["plan"]["new"]), len(body["plan"]["items"]), len(body["plan"]["release"]))


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        log.debug(fmt % args)

    def send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def host_ok(self):
        port = self.server.server_address[1]
        if self.headers.get("Host") in (f"127.0.0.1:{port}", f"localhost:{port}"):
            return True
        self.send(403, {"error": "wrong Host header"})   # blocks DNS-rebinding pages
        return False

    def guard(self, fn):
        try:
            self.send(200, fn())
        except PlanError as ex:
            log.error("refused: %s", ex)
            self.send(400, {"error": str(ex)})
        except Conflict as ex:
            log.error("conflict: %s", ex)
            self.send(409, {"error": str(ex)})
        except Exception as ex:
            log.exception("request failed")
            self.send(500, {"error": f"{type(ex).__name__}: {ex}"})

    def do_GET(self):
        if not self.host_ok():
            return
        if self.path == "/":
            return self.send(200, UI.read_bytes(), "text/html; charset=utf-8")
        if self.path == "/api/state":
            return self.guard(state)
        self.send(404, {"error": "not found"})

    def do_POST(self):
        if not self.host_ok():
            return
        if self.headers.get(HEADER) != "1":
            return self.send(403, {"error": f"missing {HEADER} header"})
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        except json.JSONDecodeError as ex:
            return self.send(400, {"error": f"bad JSON: {ex}"})
        if self.path != "/api/plan":
            return self.send(404, {"error": "not found"})
        self.guard(lambda: (save_plan(body), state())[1])


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--port", type=int, default=8791)
    ap.add_argument("--no-open", action="store_true", help="do not open the browser")
    args = ap.parse_args()
    setup_logging()
    if not PLAN.exists():
        raise SystemExit(f"{PLAN} is missing (it is kept in the repo)")
    s = state()   # fail now, not on the first page load, if IDEAS.md or a video.json does not parse
    counts = {st: sum(v["stage"] == st for v in s["videos"].values()) for st in STAGES[1:]}
    log.info("%d ideas, %d videos %s, %d new ideas", len(s["ideas"]), len(s["videos"]), counts, len(s["plan"]["new"]))
    srv = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    url = f"http://127.0.0.1:{args.port}/"
    log.info("tracker on %s (Ctrl+C stops it)", url)
    if not args.no_open:
        webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        log.info("stopped")


if __name__ == "__main__":
    main()
