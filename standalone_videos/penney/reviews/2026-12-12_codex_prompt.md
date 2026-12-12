You are the final reviewer of a script for a narrated math video, before it is built. Do NOT edit, create or delete any file in the repository, and do not run git. You may run read-only commands and small Python computations (in a temporary folder outside the repository) to check numbers. Keep compute light.

Repository: the current directory (a collection of teaching material for Yerevan State University courses, published as a static site; videos are Manim Community 0.22.1 scenes with Armenian narration voiced by TTS, one clip per "beat").

## What to review

- `standalone_videos/penney/PLAN.md`: the script under review (the video "Penney's game": two players pick 3-flip coin patterns, a fair coin is flipped until one appears). It holds the complete English narration of every beat and every planned animation step, each step tied to a quoted anchor phrase (the step waits until the voice reaches that phrase). The Armenian narration will be written from this English later.
- `standalone_videos/penney/check_plan_numbers.py`: the script that is supposed to check every number in the plan (run it: `python standalone_videos/penney/check_plan_numbers.py`). Check whether it really checks what it claims, and whether numbers in the plan are not covered.
- `standalone_videos/penney/BRIEF.md`: the requirements and sources the script was written from (sections 1, 2, 5, 6).

## The owner's requirements (read these files; the plan must satisfy them)

- `standalone_videos/prisoners_100/PLAN.md`: the previous video's plan, the format and level of detail expected.
- `standalone_videos/prisoners_100/reviews/2026-12-11_owner_draft2_notes.md` and `2026-12-11_owner_draft4_notes.md`: the owner's 40 notes on the previous video's drafts. Anything in the new plan that would draw the same kind of note is a finding.
- `animations/AUTHORING.md` (house style, palette, fonts, sizes, layout, gotchas) and the "Narration" section of `animations/README.md`.
- `animations/tools/non_essential/codex_video_brief.md`: the owner's review rules for narrated videos (rules 1, 7, 8, 10, 12, 13 and the narration rules apply; the epsilon/delta-specific ones do not).

## Be very critical. Look especially for

1. Mathematical errors: any number, probability, waiting time or claim said aloud or shown that is false, or true only under a condition that is not stated; a proof with a gap (a step asserted, not shown); a finite example or one simulation standing in for a "for every" claim; approximations presented as exact; a takeaway or card that drops a hypothesis. Verify every number yourself, independently of the check script.
2. The fair-casino (martingale) argument: is each step true as narrated, and is it honest about the one technical point (stopping a fair game at a random time keeps it fair only under conditions)? Would a first-year student who has never heard of martingales follow it, or is a step skipped?
3. History and attributions: check them on the web (Penney 1969, Gardner 1974, Conway, the Gardner quote, Li 1980, Guibas and Odlyzko 1981). Flag anything stated more strongly than the sources support.
4. Predict cards: is each wrong option a real, plausible mistake; is the right answer derivable by a viewer from what was shown before; does the answer beat explain why each wrong option is wrong?
5. Timing and sync: an animation step whose anchor phrase does not occur verbatim in its beat's narration; a picture that appears before the voice names it; a beat that opens on an empty screen; a still stretch over about 8 seconds; too many steps crammed between two close anchors.
6. Layout: coordinates that overlap or leave the 14.2 x 8 frame (title at y 3.6), text below the minimum sizes (Text 22, MathTex 28), screens too crowded to read, colour used for two meanings, RED used for anything but wrong or failed.
7. Narration: sentences that are not plain, ambiguous references ("it", "this one") when two patterns are on screen, Latin letters spoken as names, anything that will not survive translation into Armenian.
8. Anything else that would make the video worse: padding, a weak hook in the first 30 seconds, a missing payoff, a promise in the hook that the video does not keep.

## Report format

Problems only (no praise, no summary of what is good). For each finding: an ID (F1, F2, ...), severity (critical / high / medium / low), the location (`file:line` and beat key), the evidence (quote the text; for numbers, show your computation), and an exact fix (replacement narration or animation text, or the corrected number). Then a short list of the checks you ran. Write the report in plain English, no em dashes.
