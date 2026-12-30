# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commit and push without asking (overrides the global "commit only when asked" rule)

For this repo the owner has given standing permission (2026-11-11): commit finished, checked work to `main`
and push it without asking first. Pushing deploys the site through the Pages workflow; watch that run and
report its result. Branch switches and anything destructive still need a question.

## Render full videos on Google Cloud, not on this laptop

A render of a whole narrated video, silent drafts included, goes to a GCP VM with `animations/cloud/gce_render.sh`
(commands in `animations/cloud/README.md`; for a silent draft pack `media/narration_draft/<key>/` as
`media/narration/<key>/`). The owner asked for this on 2026-12-22 ("just do on google cloud pls next time"), after a
silent draft took 14 min on the laptop next to another session's renders; the same video takes about 12 min on the VM
and leaves the laptop free. That counts as the OK for a render VM on the trial account (about $0.15 of credit each):
say what was launched, report the cost after, and check `gcloud compute instances list` first because the 16 vCPUs are
shared. Quick checks of a few beats (`PENNEY_FROM` / `PENNEY_TO`, `layout_check.py`) stay local.

## Edit code with the Edit/Write tools, never a shell heredoc

Change `.js`, `.html`, `.css`, `.tex` and `.py` files with the Edit or Write tool. Do not pipe code
through Bash (`python - <<'EOF' ... EOF`, `cat > file <<EOF`, long `sed` scripts with code in them).
JavaScript template literals (`${...}`, backticks) inside a heredoc make Claude Code's safety check
unable to parse the command; it then shows "Dangerous rm operation not ruled out" and blocks or
asks, even though nothing is deleted. Bash stays for running things (node, python scripts saved to
a file, git, checks). (Learned 2026-11-10: a heredoc rewriting two widgets in `w10.js` was flagged
and rejected.)

## Agents' work copies go as soon as their work is merged

A subagent with its own worktree leaves a full copy of the repo in `.claude/worktrees/`, with every draft it rendered. Remove each copy in the
same session, right after its branch is merged into `main`; that needs no question. At the end of a session with agents, `git worktree list`
shows only the main folder and copies whose agent is still working. Before removing one:

1. `git log main..HEAD` in the copy is empty (everything is merged).
2. `git status --porcelain -uall` shows nothing worth keeping; copy voice clips (paid) and useful scripts out first.
3. There are no links (junctions, symlinks) inside: a recursive delete would go through them into the real folder.

Then `git worktree remove --force <path>`. Copies of another session that is still running stay. (Learned 2026-12-31: 23 merged copies from
24 December held 4.4 GB for a week, with 3.2 GB of disk space left on the PC.)

## What this repo is

This is **not a software project**. It is a bilingual (Armenian / English) collection of
worked solutions and study pages for QYSU (Yerevan State University) math courses, published as a
static Armenian site from `site/` (GitHub Pages; QA gate `node tools/check_site.mjs`):

- `numerical_methods/` + `site/numerical/` — Numerical Analysis (YSU 301, fall 2026). Source PDFs are
  local only (gitignored); `numerical_methods/README.md` maps every file and problem block. Pages follow
  CONVENTIONS.md "Numerical analysis pages": runnable Python (Pyodide), widgets, Manim videos from
  `animations/`. **Current focus** (2026-11-11).
- `probability/` + `site/probability/` — Probability Theory 1 (15 lecture pages, all reviewed).
- `discrete/` + `site/discrete/` — Discrete Mathematics (12 lectures, 8 practice sets). See
  `discrete/README.md` for the full lecture/practice/topic map; do not duplicate that table here.
- `group_theory/` — Group Theory practice sets (currently practice 10).
- `standalone_videos/`: narrated videos on interesting problems outside the courses (Josephus-style). The idea
  list is `standalone_videos/IDEAS.md` (54 ideas, IDs V1-V54); one folder per video, V1 = `prisoners_100/`.

Discrete solutions are AI-generated (Claude + Gemini), typeset in LaTeX, and produced in both English
and Armenian; the newer courses are site-first (HTML + KaTeX), no LaTeX/PDF track.

`group_theory/` is kept for reference but is not being maintained. Do not edit, regenerate, or delete
`group_theory/` unless explicitly asked.

## The one thing that will break builds: two LaTeX engines

The same problem set exists in two language variants that require **different compilers**.
The distinction is encoded in the preamble, not the filename, so check before compiling:

| Variant | Preamble signature | Compile with |
|---------|--------------------|--------------|
| Armenian (`*_ARM.tex`, `*_armenian.tex`) | `\usepackage{fontspec}` + `\setmainfont{Arial}` / `\setmainfont{Sylfaen}` | **`xelatex`** (or lualatex) |
| English (everything else) | `\usepackage[utf8]{inputenc}` + `\usepackage[T1]{fontenc}` + `mathpazo` | **`pdflatex`** |

`fontspec` does not work under pdflatex, so running the wrong engine fails immediately.
The Armenian builds depend on system fonts **Arial** and **Sylfaen** (present on Windows).

Run the compiler twice for TOC / hyperref / cross-references to resolve. Example:

```bash
# Armenian combined solutions (from discrete/solutions/)
xelatex All_Solutions_ARM.tex && xelatex All_Solutions_ARM.tex

# English answer key (from discrete/solutions/)
pdflatex Answer_Key.tex && pdflatex Answer_Key.tex

# Group theory, one practice set (from group_theory/sol/)
pdflatex 10.tex            # English
xelatex  10_armenian.tex   # Armenian
```

Build artifacts (`*.aux`, `*.log`, `*.out`, `*.pdf`, etc.) are gitignored via the root
`.gitignore` — but note PDFs are intentionally tracked despite the `*.pdf` rule being commented out.

## File-naming conventions (discrete/solutions/)

Two orthogonal axes determine what a `.tex` file is:

- **Language:** plain name = English; `_ARM` suffix = Armenian.
- **Depth:** `PracticeN_Solutions*` = full worked solutions; `answer_key_practiceN*` = brief answers only.
- **Combined documents** stitch the per-practice files together with `\input{...}`:
  - `All_Solutions_ARM.tex` — every full Armenian solution.
  - `Answer_Key.tex` / `Answer_Key_ARM.tex` — every brief answer.
  - These use the `docmute` package so the `\input`-ed subfiles' own preambles/titles are ignored.
    Edit shared formatting in the combined wrapper's preamble, not the subfiles.

When adding or editing a solution, update **both** language variants and, if it feeds a
combined document, verify the combined build still compiles.

## Shared LaTeX conventions

Solution files re-declare a common set of macros and themed environments in their preambles
(they are standalone-compilable, so the definitions repeat). Match the existing set rather than
inventing new ones:

- Math shortcuts: `\Z \R \N \Q \C`, `\gen{...}` (⟨ ⟩), `\abs{...}`, `\normal` (◁), operators
  `\ord \lcm \Ker \im \Aut \Cent \sgn`, and Armenian `\armgcd` (ԱԸԲ).
- Colored boxes — discrete: `theorybox` / `problembox` / `answerbox` (tcolorbox). Group theory:
  `problem` / `sol` (mdframed). Keep the same blue/green/gold palette.
- Some Armenian solutions embed YouTube links via `\href{https://youtu.be/...}{[VIDEO] ...}`.

## Armenian terminology and punctuation

- **Language rules live in the global `armenian-style-guide` skill** (`~/.claude/skills/armenian-style-guide/`). Use it for all Armenian text.
- **`references/glossary_Apr.csv` in the `armenian-style-guide` skill is the master, authoritative**
  English→Armenian terminology list (hand-written, ~1060 terms, all of math).
  **`references/glossary_discrete_focused.md`** there is the scoped, topic-organized view for this
  course, rebuilt from that CSV. Consult the glossary
  before writing or translating any Armenian solution. In it, `†` marks project-only terms
  absent from the CSV, and `⚠` marks terms whose translation changed during the rebuild — those
  ⚠ rows flag wording that older solution `.tex` files may still use under the previous term.
- **Punctuation gotcha:** the Armenian full stop is `։` (U+0589), which is easily confused with
  the one-dot leader `․` (U+2024). The `discrete/fix_punctuation*.py` scripts exist solely to
  repair this swap in specific files. If Armenian sentences render with the wrong terminal mark,
  this is why.

## Python helper scripts (discrete/)

One-off utilities, run directly with `python <script>.py` (no package/test setup):

- `extract_pdfs.py` — walks `discrete/`, extracts text from every PDF via `pypdf`, mirrors the
  folder structure into `extracted_content/`. This is the first stage of the translation pipeline
  (PDF → extracted text → AI translation → Markdown/LaTeX). Re-run after adding source PDFs.
- `inspect_file.py` — checks file encoding.
- `fix_punctuation*.py` — hardcoded-path Unicode fixups (see above). The path inside each script
  is absolute; edit it if reusing.

## Source PDFs

Original Armenian lecture/exercise PDFs live in `discrete/Դասախոսություններ/` (lectures) and
`discrete/Առաջադրանքներ/` (exercises), and `group_theory/202-*.pdf`. Translated/derived content
should never overwrite these originals.
