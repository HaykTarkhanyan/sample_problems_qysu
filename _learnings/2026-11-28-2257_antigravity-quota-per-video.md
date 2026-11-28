# One narrated video costs most of Antigravity's weekly Gemini quota; the Claude/GPT bucket lasts minutes

**Symptom.** The same job that Codex does for ~15-19% of its 5-hour window (one narrated video: study the repo,
write narration + scene, lint, check) used 87% of Antigravity's weekly Gemini quota, and the Claude/GPT bucket ran
out in about 3 minutes without writing anything.

**Measurement (2026-11-28, Google AI Plus plan, `agy -p /usage` every 2 min; local time).** Same brief
(`animations/tools/non_essential/codex_video_brief.md`) plus a note pointing at the page PNGs, run with
`agy -p "Read the file <prompt> ..." --model <m> --dangerously-skip-permissions --add-dir <prompt dir>
--output-format stream-json`.

| run | model | result | quota |
|---|---|---|---|
| 4.2-4.3 differential | gemini-4-hydrogen-xhigh | done in 22 min, both files pass the checks (96 anchors, lint 0 errors) | Gemini weekly 97% -> 10% (87 points) |
| 4.4 mean value theorems | claude-opus-4-6-thinking | stopped at 6 min: `429 Third-party quota reached`, no files | Claude+GPT weekly 100% -> 0% within ~3 min |
| (reference) 11 earlier videos | Codex gpt-6.1-sol xhigh | 20-30 min each, all done | ~15-19% of the 5-hour window, ~2-3% of the weekly per video |

Gemini timeline: 22:34 97%, 22:37 72%, 22:39 64%, 22:41 55%, 22:43 36%, 22:45 24%, 22:47 21%, 22:53 16% (end
22:56), and 10% at 22:58: `/usage` lags behind the spend by a couple of minutes, so read it again after a run
ends before quoting the cost. Most of the spend came during the study phase (90 file reads, 40 commands), not while writing: every tool step
resends the growing context (the run reported 8.5M cache-read tokens, 357k input, 132k output, 80k thinking).
The Claude run read the 5 pages and then started 3 research subagents in parallel; the bucket was empty two
minutes later (parent usage only 23k input + 3.5k output tokens; subagents not counted).

**Consequences.**
- Antigravity is not a substitute for Codex for writing whole videos: about one Gemini video per week at xhigh.
- The Claude/GPT bucket on AI Plus is too small for agent work (and leaves the plan on 30 Nov 2026).
- If Gemini is used again, keep the job small: name the exact files to read instead of "study the finished videos",
  forbid subagents, or use a lower tier (gemini-4-hydrogen-medium, gemini-3.8-flash). A narrow job such as an
  independent math check of one narration against the book pages should cost far less, but that is untested.

**Decision (owner, 2026-11-29):** Antigravity is not used anymore, its quota is too small (DECISIONS #34).
