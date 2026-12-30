# Decisions

Newest first. Superseded entries stay, marked as such.

## 56. Simple puzzles go to Ուղեղ Ամպրոպ, not to umath; the revolver short has moved there

- **Date / status:** 2026-12-30, active (owner: "isnt this video too simple for the channel btw?", then to the proposal to move it: "yes, dont
  upload though just move the files to that repo and add notes"). Changes #55: umath was the owner's first choice for this short.
- **Decision:** the short is in `ughegh_amprop/03_shorts/revolver/` (film, voice, text, scene, plan, reviews, `NOTES.md` with what is open); nothing
  of it is left here except the history (last complete state: commit `90fd08e`). Both Unlisted uploads on umath are to be deleted.
- **Why:** umath stands for university mathematics. Counting four cases is school level: its viewers come for limits and linear algebra, and
  the viewers of a puzzle do not stay for a lecture. Ուղեղ Ամպրոպ has Monty Hall, the birthday paradox, Bayes and Simpson.
- **Test for the next idea:** a video for umath needs a proof or a method of a university course. V3 (31 pieces) passes: combinations,
  Pascal's triangle, a full proof.
- **Alternatives rejected:** keeping it on umath to bring in new viewers (then it would have to be harder: why the answer turns around with
  random chambers).
- **What stays here:** the tools for upright films (`scenes/_short.py`, the formats `v` and `d`, `short_review.py`).
- **What would change this:** the owner wanting shorts on umath as trailers for the long videos.

## 55. First upright short («Երկու փամփուշտ»), made with this repo's Manim tools; Claude writes the scripts of standalone videos

- **Date / status:** 2026-12-30, active for the tools; the channel is changed by #56 (owner, through the math_platform session: a short, 9:16, reels and shorts style; answers Q23-Q28: umath,
  dark style, "Leave second idea for viewer to think and answer in comments", "Now opus 5.6 is out and its good the rule is now stale").
- **Decision:** shorts for umath are Manim scenes on `scenes/_short.py` (9 x 16 frame, burned-in captions timed by the voice, small sounds) and go
  through the same steps as the long videos. The tools know two upright formats, `v` (1080x1920, 60 fps) and `d` (540x960, 30 fps); the table of
  formats stands once, in `split_render.py`. The script is written by Claude (Opus 5.6) and reviewed by Codex; this replaces the Fable step of #48.
- **Why:** the layout numbers of `ughegh_amprop` are measured against the app's buttons, so they are taken over, but not its pipeline: that one has
  the paper look, a mascot and an end card of another channel. For 940 characters a separate script agent adds nothing.
- **Alternatives rejected:** making it in `ughegh_amprop` (other look, other channel); Remotion for the captions (a second renderer for two lines of
  text); a wide video with an upright cut (the drum would be small).
- **Uploaded** 2026-12-30: https://youtu.be/BlKqjcXRsqg, Unlisted, 1:27, title and words by the owner, cover = first frame. The voice says
  «ռուսական ռուլետկա» (the owner's opening); title and description leave it out, because YouTube may limit videos on dangerous acts, animation included.
- **What would change this:** a third or fourth short (then a common end and cover are worth it), or the owner wanting them on Ուղեղ Ամպրոպ too.

## 54. The information theory and linear algebra videos go to umath as Unlisted, linked to the professor's own lessons, in no playlist

- **Date / status:** 2026-12-24, active (owner: "i liked IT2_exercise_evidence_720p.mp4 pls upload it to umath channel and add timestamps and
  descroption"; then "Don't add to playlist", and for the two linear algebra videos "upload them at 1080 pixels to YouTube and do the same
  stuff. No public, I just wanna have everything ready with chapters and everything so I can send it to the professors"). The route is that
  of #37 and #47; Claude chose the details below.
- **Uploaded:** `evidence` `0VQeP4J-KQY` (25 chapters), `skew_lines` `9Z6FOkJRRmY` (24), `elimination` `ASh92YiZMVE` (23). The linear algebra
  ones follow the same pattern: title `<topic> | Գծային հանրահաշիվ՝ անիմացիաներով`, links to V. Mikaelian's lessons 2.2-բ, 7.1 and 7.2 and to his
  playlist, files from `media/la_final/`, texts in `animations/youtube/<key>.txt`.
- **Decision:** the 1080p60 file (`media/it_final/evidence_1080p60.mp4`, the source of the 720p copy the owner watched), Unlisted, not made for
  kids. Title `<question of the video> | Ինֆորմացիայի տեսություն՝ անիմացիաներով`, the course thumbnail (`make_yt_thumbnail.py`) with the suspects and
  the witness. The description links the lesson on the same topic (Դաս 2, `N3LL6k55sao`) and the public playlist of his lectures.
  Text in `animations/youtube/evidence.txt`. Summary, chapters and thumbnail do not give away the answer: the video asks for a guess at 2:20.
- **Why:** the video belongs to a course that is already on the channel, so a viewer can go on to the lecture. Read back the same day: title and
  description identical to the file, 25 chapters recognised, 1080p60, Unlisted.
- **Alternatives rejected:** Public at once (the professors see them first); the professors' public playlists or a new one (owner: "Don't add
  to playlist"); the hook thumbnail of #47 (the title is already the hook).
- **What would change this:** the professors' answers, or the owner switching to Public.

## 53. One shared render machine per work session (the bench) instead of a machine per render

- **Date / status:** 2026-12-24, active (owner: "I don't want the laptop to be on 100%, please"; Claude chose the form). Adds to the
  rule "full videos render on Google Cloud"; `gce_render.sh` stays for a single final video.
- **Decision:** while several videos are built, one `c2d-highcpu-8` stays on (at most 9 hours, deletes itself). Agents push code over ssh
  and run layout checks, parts and drafts there through a queue with core slots; every job works in its own copy of the code. Tools and
  recipe: `animations/cloud/bench/`. The other 8 vCPUs of the quota stay free for other sessions.
- **Why:** seven video agents were sharing the laptop through a lock, and it stood at 100% for hours. A machine per render costs
  about 2 minutes of setup, more than the 100 s a layout check takes, and the quota (16 vCPUs) allows two machines at most. On the
  bench 69 jobs were done in the first 50 minutes; our share of the laptop's processor fell to about 0.1%.
- **Alternatives rejected:** the lock on the laptop (`with_lock.py`: one render at a time, still 100%); a machine per job (setup time, quota);
  one 16 vCPU machine (another session needs its half).
- **What would change this:** a bigger quota (then a machine per final render again); fewer than about three videos at the same time.

## 52. "Active" videos for Mathematical analysis 1: the student acts at least four times in each

- **Date / status:** 2026-12-24, active (owner: "a lot more videos like this but with more action items for students and for topics that
  really need an animation which will help - no need to do it for the sake of doing it"; then "u pick 5 topics", "pick more videos").
- **Decision:** 14 topics of Musoyan's part 1, listed with the reason for each in `math_analysis/active_videos/README.md`. Every video has
  at least four stops with a real pause (predict, compute, find the slip or break a condition, final task) and a closing question
  that stays open; 7 to 9 minutes. One Claude agent per video: brief, script, Codex review, silent draft. No paid voice before the owner
  has seen the drafts.
- **Why:** of the 17 analysis narrations written before, 16 never ask the viewer to do anything. A topic is taken only when a motion
  carries the argument and the book is silent about it: pages 29-342 have about 25 figures, the proofs of chapters 4 and 5 almost none.
- **Alternatives rejected:** a video per section (arithmetic of limits, L'Hopital, integration techniques, the finer convergence tests: a
  picture adds nothing to the calculation); adding pauses to the old videos (their texts were not written for them); working test shot by
  test shot (the owner was not available and asked for no questions).
- **What would change this:** the owner finding the stops too many or too long in the drafts; students skipping the pauses.

## 51. Two information theory videos for A. Harutyunyan's course, with our own pictures

- **Date / status:** 2026-12-23, active (owner: "pick one leture one exercise for ceraitng videos", "go throguh the same process as we did
  for mikaelian"; both test shots approved: "Yes, build both").
- **Decision:** `typical/` (the most likely report is one you will never see: typical sequences and entropy, his example of 10 patients)
  and `evidence/` (can evidence make a judge less certain: conditional entropy and mutual information, his exercise "compute all
  possible entropies"). His notation and words, our own story and pictures. 1080p60, all Armenian. Words fixed by the owner:
  «զարմանք», «հաշվետվություն», «վկայություն», «մեղավոր».
- **Why:** in both, a motion carries the argument. The idea of typical sequences is what happens while n grows, and his slides have a still
  circle inside a circle. A segment under the entropy curve is the information; no slide of his uses the curve for that. One search per
  topic found no animated video of either (still figures of the first exist).
- **Alternatives rejected** (the backups offered to the owner): for the lecture the horse race (slides 9-10: strong story, moves less); for
  the exercise the wrong bit in 1010111, Hamming code (very visual, but overlaps V4 of `standalone_videos/IDEAS.md`).
- **What would change this:** Harutyunyan or the owner preferring the slides' own order.

## 50. Two linear algebra videos as a showcase for V. Mikaelian, on a new 3D base that draws the geometry itself

- **Date / status:** 2026-12-22, active (owner: "select 2 videos which would be awesome if they were animated", "from
  topics in the beggining of course", "pitch video for mikaelian", "if your idea is good keep it", "all in Armenian").
- **Decision:** (1) The problem is E.2.13 (distance between skew lines), the lecture topic is what row operations do to
  lines and planes (sections 5.1-5.2). (2) Both use `animations/scenes/_la3d.py`: a flat narrated scene with its own
  camera, which cuts see-through planes along each other and paints them back to front. (3) 1080p60 on the cloud
  (`quality=h`); a 20-30 s test shot is approved before a scene is built. (4) One Claude agent per video, each in its own
  worktree, local renders one at a time (`tools/non_essential/with_lock.py`).
- **Why:** (1) in both, motion carries the argument, and the book has no figure for either (Figure 5.2 shows four still
  cases, then none through the elimination chapters). (2) `_ag3d.py` sorts each plane by its centre, which is wrong for
  planes that cross, and its `say()` clashes with `NarratedScene.say()`; in the new base 1440 of 1440 test rays through
  several planes come out in the right order, and cards, `layout_check` and `split_render` work unchanged. Perspective is
  a number that can be 0, which the proof by the view from above needs. (3) slow camera moves are the point of these two.
- **Alternatives rejected:** eigenvectors by geometry (E.24.6), polar decomposition and SVD (owner: new students need the
  early topics more); the lights panel of section 7.4 (close to V30, Lights Out); extending `_ag3d.py` (three finished
  scenes depend on it); the book's own order in 3D (a swap and five turns; four turns without a swap do it).
- **What would change this:** the owner or V. Mikaelian not liking the test shots; 60 fps not visibly better than 30 (then
  back to 1080p30, half the render time).

## 49. V20 Penney's game: the casino proves that the recipe beats every pick, and the slip is the doubling gambler

- **Date / status:** 2026-12-22, active (owner on the review of silent draft 2: "apply all"). Changes the content of
  #48, not its way of working.
- **Decision:** (1) The second half ends on a general proof read off the two teams: when I win, my pattern ends with
  your first two flips, so I lead by at most 4; when you win, my first flip (the opposite of your second) keeps your
  last two from being my beginning, so you lead by at least 6; on average nobody leads, so I win more often against
  every pick. Then all eight leads (14, 6, 8, 8, 8, 8, 6, 14 against 2, 2, 4, 4, 4, 4, 2, 2) give the table's odds.
  (2) "Find the slip" is "double the bet after every loss and a fair casino can always be beaten".
- **Why:** version 2 promised a reply to every pick and proved it for two; its casino ended on the 1/4 already known
  since 3:00. The old slip ("the shorter average wait wins the race") is true for every three-flip race, so a viewer
  had nothing to find, and its refutation said that T H T H waits 20, which answers the closing question (H T H T).
  The new one has a real wrong step and shows why our own casino may stop: long games are rare **and** at most 3 drams
  are bet on one flip. "Long games are rare" alone is not enough (the doubler's games are just as short).
- **Alternatives rejected:** a new closing question with the old slip kept (the slip stays unfindable); a fourth proof
  by a Markov chain per pick (eight computations instead of one argument); leaving "we computed it" (true, but it asks
  for trust exactly where the title trick is).
- **What would change this:** viewers getting lost between `teams_solve` and `teams_table`, or the length (about 18.5
  min) hurting retention; then `final_ask` / `final_answer` go first.

## 48. V20 Penney's game: Claude plans, Fable writes the script, Codex reviews; the "why" is a fair casino

- **Date / status:** 2026-12-12, the Fable step superseded by #55 on 2026-12-30, the rest active (owner: "next one lets do Penney's game u can start planning then ask fable
  to write the script with animations planned and then codex does final review then u implement"; then "i meant
  fable writes the plan like the script of what to say when and what to do when, not the whole video").
- **Decision:** a new standalone video is made in four hands (standalone_videos/README.md, "Who does what"): Claude
  picks the story and checks every number (`check_plan_numbers.py`, exact fractions from a Markov chain, not
  simulation) and writes `BRIEF.md`; a Fable agent writes only the script (narration and what is on screen when);
  Codex reviews it with an unbiased prompt; Claude applies the checked findings, then does layout, helpers, Armenian
  narration and the scene. For V20 the second half explains every number with one picture: a fair casino where a
  gambler joins before every flip and bets on the pattern letter by letter (Li 1980). It gives the waiting times
  (HH 6, HT 4), the race (8p + 6(1 - p) = 2p + 8(1 - p), p = 1/4), the reason for the reply recipe, and the slip's
  9/14. Owner's answers: Fable's order (race and trick first, waiting times next to the casino), one slip, a closing
  question doable by hand (the average wait for HTHT, 20), and the predict cards in INK because ORANGE means heads.
- **Why:** IDEAS.md warned that the trick's proof alone is too short for a video and would be padded; the casino is
  substance, not padding, and the same equation answers every question the video raises. Fable's first brief asked
  for the whole V1-style plan (coordinates, helpers, budget, checks): 47 minutes and the narration only after 30, so
  the scope was narrowed mid-run. Codex found 21 problems in version 1 (a false "always ends soon", "the game is fair"
  for HT although HT beats TT 3/4, a predict card whose answer the promise had already shown, the check script not
  reading the plan's numbers); 18 were applied, F15 is the build's part, F19 and half of F20 were declined
  (`standalone_videos/penney/PLAN.md`, "Review log").
- **Alternatives rejected:** Conway's leading numbers as a recipe without proof (Gardner: "I have no idea why it
  works"); the Markov-chain equations for every race (needs letters in the voice, and longer); dropping the waiting
  times (they set up the casino); Fable also doing coordinates and checks (slow, and that is the builder's job).
- **What would change this:** the owner's review of the first draft (length, about 16 min, or the casino part being
  too long); a viewer test showing the casino loses first-year students.

## 47. Standalone videos go to umath as Unlisted, with a hook thumbnail; V1 uploaded as `XEu--R7hrDo`

- **Date / status:** 2026-12-12, active (owner: "pls create nice thumbail real nice and clickuble also pls upload to
  yotuub umath using pw and set chapters and descroptipon mention veritastium video as well"). Revisited the same
  night: from four thumbnails and eight titles (`standalone_videos/prisoners_100/thumbnail_options.html`, made by
  `thumbnail_options.py`) the owner picked T4, the viewer's question «Կգտնե՞ք Ձեր համարը» over the room of boxes, and
  title N3 «Գրեթե անհնարինից՝ 31%. հարյուր բանտարկյալների խնդիրը»; both set through the API and read back in Studio.
- **Decision:** the standalone videos follow the umath route of #37 (Studio upload in Playwright, finished as Unlisted,
  not made for kids; description and thumbnail through `timestamp_generation_agentic/scripts/yt_publish.py --channel
  umath`, read back through the API), but with their own title style (the problem's name, then the hook) and a hook
  thumbnail from `standalone_videos/make_thumbnail.py` (a struck-out 'before', one huge number, a short question, a
  picture from the video on the right) instead of the course card. No playlist yet. Description: summary, «⏳ Թեմաներ»
  with chapters grouped from the beat starts (each at least 10 s, sub-steps indented), credit to the source video in
  English (Veritasium, «The Riddle That Seems Impossible Even If You Know The Answer»), the problem's authors, the AI
  voice line. Kept in `animations/youtube/<key>.txt`.
- **Why:** these videos compete for clicks outside a course, so the thumbnail has to state the surprise (~0% struck
  out, 31% huge); Unlisted lets the owner watch the uploaded version before anyone else (#37's reason). Read back on
  2026-12-12: title and description identical to the file, Unlisted, HD, 16:41, maxres thumbnail, 28 chapters parsed
  on the watch page.
- **Alternatives rejected:** the course thumbnail (series, topic, plot strip: reads as a lecture); Public at once (no
  chance to check the processed upload); typing the description in Studio (the API text is exact and checkable).
- **What would change this:** a series playlist once there are two or three standalone videos; the owner switching
  to Public on upload.

## 46. Overlaps in videos are found by a check in HouseScene, run without rendering (`layout_check.py`)

- **Date / status:** 2026-12-12, active (owner, after five drafts of the 100 prisoners video: "pls try to update our
  files based on iterations and mistakes - one thing thats definietly important i guess is the overlap and overall
  visual check").
- **Decision:** with `HOUSE_LAYOUT=1`, `HouseScene` (`animations/scenes/_template.py`) checks every `play` that moves
  something for three kinds of overlap between different top-level mobjects: text on text, a line or curve through a
  text, a line entering an unfilled frame around a text. `tools/non_essential/layout_check.py` runs a scene with every
  animation skipped (split_render's clock patch, so times match a render), lists each finding with its time and beat,
  and, given a video, makes a sheet with one frame per moment (boxes outlined) and a sheet with the last frame of every
  beat. Intended overlaps are marked in the scene (`allow_overlap(mob)`, `beat=True` for one beat, `layout_ok = True`
  on a helper class). AUTHORING.md, "Layout", makes it a step before the first render and after every round of fixes.
- **Why:** 10 of the owner's 40 notes on drafts 2 and 4 were layout, and the contact sheets (36 frames of a 16-minute
  video) missed some that the owner then found. The first run on draft 5 found 189 overlaps at 45 moments; 6 were real
  and had been missed in every draft (coins covering 90 prisoner numbers at 0:24, the red number touching a ring at
  0:34, arrow tips on box numbers at 2:24, a label across the y axis at 10:23, a slip on a ring arrow at 14:48, a label
  into a circle at 15:29); the rest were intended. After the fixes and marking slips: 56 findings at 23 moments, all
  intended. Cost: 242 s for the 16:41 video on the laptop (6 s for the 14 s template), against ~6 min for a 480p render.
- **Alternatives rejected:** more frames on contact sheets (still by eye, and each frame costs reading); a pixel check
  per mobject (render each mobject alone and intersect the masks: exact, but a render per mobject per moment);
  bounding boxes of whole top-level mobjects (a box and its own number would always collide, a ring's bounding box
  covers its empty middle).
- **What would change this:** many false findings in a new video (then tighten the rules or the shrink margins), or a
  real overlap the owner finds that the rules cannot see (low contrast, something under a filled shape, crowding: the
  beat sheet is for those, and a new rule may be worth adding).

## 45. Standalone videos on interesting problems; V1 = 100 prisoners, cold-open hook, voiced through the Gemini Batch API

- **Date / status:** 2026-12-11, active (owner: "a few on some interesting topics or some interesting problems with
  solutions", Josephus as the model; "lets plan the 100 prisoner one"; "Veritasium has a vid on that topic pls check
  it out"; Q1 prisoners, Q2 Fable review, Q3 "No worries if it gets long", Q4 the malicious guard as a teaser; "make
  sure that like the beginning is like with a hook"; "don't be lazy about animations"; "do it in like very cheap way
  ... low quality render"; "Maybe you do a batch request to Gemini to do the text to speech").
- **Decision:** a new series in `standalone_videos/` (idea list `IDEAS.md`, 54 ideas from Claude and a blind Codex
  brainstorm). V1 is planned in the discrete series' format (`prisoners_100/PLAN.md`: predict cards, slips, takeaway,
  final task), compared with Veritasium's video (`_reference_veritasium/`), reviewed by a Fable agent (12 findings and
  5 suggestions, all checked and applied, `reviews/`), and opens with a cold open: the stakes, "less than one in a
  billion billion billion", the 100 boxes flying into their loops with 31%, three promises; the random-guess card is
  dropped because the hook gives its answer away. The narration (28 beats, 11,692 Armenian characters, 14.8 min) is
  voiced through the Gemini Batch API (`tts_gemini.py batch-submit` / `batch-fetch`, key `GEMINI_API_KEY`: the
  voice key's project has no billing and the batch call fails there with FAILED_PRECONDITION). Scene
  `animations/scenes/prisoners_narrated.py` with helpers `_prisoners.py`; drafts at -ql.
- **Why:** the batch costs half (measured: 28 clips for about $0.10, done in under 3 minutes, against $0.22 at the
  standard price); the cold open puts the surprising number in the first 20 s; Veritasium's explanation is what the
  owner likes, and the review found real gaps the number check could not (the return proof, the S8 swap example).
- **Alternatives rejected:** the standard TTS endpoint (twice the price, no faster here); keeping the random card
  (spoiled by the hook); naming the colleague who found the strategy (Sven Skyum, per the reviewer's reading of
  Wikipedia, not confirmed); a shorter video (owner: length is fine).
- **What would change this:** the owner's review of the draft; a batch that takes hours (then the standard endpoint
  for small re-voices); the owner preferring another order of ideas.

## 44. Optimization video 1 (gradient), round 2: exercise and part in the corner, a close-up, a highlighter, a velocity beat

- **Date / status:** 2026-12-09, active; revisits part (2) of #39 for on-screen text only (owner, on the 720p video:
  "maybe say that cos 0 is where the value is one ... and that 180 degrees its -1, ... use more colors where they
  help, ... everything happens in the first quadrant ... perhaps you can have a zoom there, ... when you talk about
  some thing maybe u highlight in the video, maybe explain a bit better the velocity part, at 4:57 there is short
  audio cut, ... on the screen somewhere in the corner mention the exercise number and subnumber").
- **Decision:** in `OptimGradientNarrated`: (1) a small tag in the top right corner, "Exercise 1.1" then
  "Exercise 1.1 (a)" ... "(f)", following the sheet's parts; the narration still says no numbers. (2) The ascent and
  descent beats say why: a cosine is at most 1 and equals 1 only at theta = 0, at least -1 and equals -1 only at
  180 degrees; the formula with cos theta stays on screen from the cosine beat to part (d), and the graph's +-sqrt(13)
  guides are coloured and flashed. (3) Two framings of the map: the full one for the hook, (a) and the moving point
  of (e); a close-up of the first quadrant at twice the scale (x1 in [-0.9, 2.2], x2 in [-0.8, 3.3]) for (b)-(d), the
  tangent check and the summary, entered and left with a frame that grows or shrinks. (4) A highlighter box moves to
  each formula part as the voice reaches it. (5) A new beat for the velocity (the step to x(t + dt) over dt, the
  secant turning into the tangent as dt shrinks), and the chain-rule beat says that the product is the directional
  derivative along the velocity, which must be 0, linking (e) back to (d). (6) More colour: the sign of the rate
  (orange where f grows, red where it falls) on the cosine graph and the shadow, the gradient's components orange in
  3 v1 + 2 v2, part titles in the colour of their arrows. (7) The 4:57 cut was inside Gemini's takeaway clip (the
  level fell from -20 to -54 dBFS within 20 ms at 9.85 s); that beat was voiced again.
- **Why:** the owner's review. The close-up: on the full map the region where parts (b)-(d) happen was about
  2 x 2 screen units of a 4.7 x 7 plot.
- **Alternatives rejected:** a moving camera (it would also zoom the formula panel on the right); one close-up for
  the whole video (the point running round the f = 2.5 ellipse needs the full map); saying the exercise numbers aloud
  (the owner asked for the corner only, and #39 took them out of the narration).
- **What would change this:** the owner's review of the new version; the golden ratio and coordinate videos get the
  same corner tag and highlighter only if the owner asks (his notes were on video 1).

## 43. Discrete videos 4 and 5: planned by a Fable agent, reviewed by Codex, built by Claude; sheet 8 problem 6 in the sheet's wording

- **Date / status:** 2026-12-07, active (owner: "Ramsey + no-00 strings"; "ask fable to create detailed planed for
  both with planned anumation and eveything then codex reviews it and then u create it"; Q9 "take the one thats
  better pedagigiclly"; Q12 "are u suggesting putting imo level problems for undergad students? :)"; Q13, Q14).
- **Decision:** video 4 `FriendsStrangersNarrated` (Practice 5 §2 #10, 6 people, R(3,3) = 6) and video 5
  `DoubleZeroNarrated` (Practice 8 #6) in the format of #42. The plan (`discrete/videos/PLAN_4_5.md`, 173 number
  checks) was written by a Fable agent, reviewed by Codex (11 findings, report in `discrete/videos/reviews/`), and
  the revisions are at the plan's end. Video 5 answers the **sheet's** question, strings with no two neighbouring
  zeros (144), with "contains 00" (880) as the opposite question; video 4's final task is a textbook exercise
  (10 people: 3 mutual friends or 4 mutual strangers) instead of the 1964 olympiad problem Fable proposed. Friends
  ORANGE solid, strangers BLUE dashed, RED stays "wrong".
- **Why:** the owner chose the workflow; the sheet's wording is the question students are given and makes the
  recurrence the main event; the olympiad task was too hard for first-year students (owner). Checked on the PDF page:
  the sheet says «չկան երկու հարևան 0-եր»; the PDF's text layer drops «չ», which is how the English translation and
  the site page came to ask the opposite.
- **Alternatives rejected:** the site's wording (880) as the main question (answers a question the sheet does not
  ask); "why exactly 6" as video 4's final task (already the site's predict block and now inside the video); writing
  the plans myself (owner wanted Fable).
- **Site page, same day:** `p8-recurrence.html` #p6 now asks the sheet's question too (owner on Q16: "whichever one
  has higher pedagogic value"): statement, hint, idea, step 5 "the opposite question" (with 9·2^8 = 2304 > 1024 as
  the reason the direct count fails), check, answer 144 (880 in brackets), method box reordered, the exam mistakes
  ("answered the opposite question"), the widget's "problem 6's answer" note moved to the 144 sentence, its checks
  and the English translation of the sheet.
- **What would change this:** the owner's review of the drafts and of the page.

## 42. Discrete math gets three narrated counting videos, one per problem, with pause prompts and a "your turn" card

- **Date / status:** 2026-12-06, active (owner, after a shortlist of 10 ranked by how much an animated walkthrough
  adds: "Videos can be longer as well, and more explantory as well and also include call to action as a follow up for
  a student. I like your choices lets just narrow down to 3 and u start work on them afterwards"; "each topic gets its
  own video"; "Once plans are done ask fable to review them, and think critically and pedagogically").
- **Decision:** three Armenian narrated videos, one per problem, in course order: Practice 6 #8 (lattice paths through
  a checkpoint, `LatticePathsNarrated`), Practice 6 #9 (stars and bars, `StarsBarsNarrated`), Practice 7 #12 (bounded
  solutions by inclusion-exclusion, `BoundedSolutionsNarrated`). 9-11 min each, 2-3 predict cards per video (three
  options from real mistakes, a thinking ring, reasons for the wrong ones) and one final task posed and solved at the
  end (owner Q3: "instead do one interesting one and present it well, no need to dump tasks"; plan v1 had a card of
  3-4 tasks). No voice until the owner says so (Q5); C(8,2) is read «զուգորդություն ութից երկուական» (Q6, style
  guide A88); the site pages, not the old `.tex` files, are the reference (Q1). Written by Claude (as the optimization videos, #36; #34 covers the
  analysis series), shared helpers in `animations/scenes/_discrete.py`, plan and number check in `discrete/videos/`.
  The plan is reviewed by a Fable agent (the owner's choice), not Codex.
- **Why:** these three gain most from animation of the 10 shortlisted (a matching between two kinds of objects, or a
  picture that changes: path = word, boxes become bars, corners cut from a triangle of dots), their techniques come
  back throughout the course, and they build on each other. Every focused problem already has a widget on its page,
  so the videos are for the chain of reasoning, which a widget does not explain. Pause prompts and the tasks answer
  the professor's point behind #40 (students learn by solving).
- **Alternatives rejected:** one 8-minute video for all three problems (owner: each topic its own video); short silent
  clips (the owner asked for longer, more explanatory videos); the Ramsey R(3,3) proof, the no-00 strings
  recurrence, the 7, 77, 777 pigeonhole, Stirling numbers, empty-set boxes, anagram overcounting and
  images/preimages (ranks 4-10, kept as candidates for later).
- **What would change this:** the Fable review or the owner's review of the plan; students not using the pause prompts
  or the tasks; the owner preferring the next candidates.

## 41. Every page of the site opens with a red notice: written by Claude, almost no human review

- **Date / status:** 2026-12-05, active (owner: "On the website pls add a red banner on top saying content is generated
  by claude and has been throughh almost zero human review").
- **Decision:** `site.js` inserts «Այս կայքի նյութը ստեղծել է Claude արհեստական բանականությունը, և մարդն այն գրեթե չի
  ստուգել։» as the first element of every page (`.ai-banner` in `site.css`: white on #b3000f in both themes, above the
  sticky header, not dismissible).
- **Why:** readers should know before they read; the pages were checked by scripts and AI reviewers, not by people.
- **Alternatives rejected:** static HTML on each of the ~46 pages (one place is easier to keep consistent; every page
  needs JavaScript for its formulas anyway); a dismissible notice (it would hide the warning for good after one click);
  the dark theme's `--red` (a light red; white text would not read on it).
- **What would change this:** pages getting a real human review (then say so on those pages), or the owner rewording it.

## 40. Mathematical analysis 1 gets site pages built around the narrated videos: clips, tasks after each, widgets, exercises

- **Date / status:** 2026-12-05, active (deployed on the owner's "deploy it" the same day). Owner, after a professor's
  feedback that students learn by solving, not watching: "lets address this by creating a page in our webpage for math
  anaylysus and there having a page for the sequence limit where we will embed the video but also have texts
  interactive staff and problem for them to solve"; Q19 layout A (clips through the page); "only for the limit of
  sequence one for now"; Q21 the course problem book; Q22 «Մաթեմատիկական անալիզ 1»; "Start building the webpage".
- **Decision:** a new section `site/math-analysis/` (the existing `site/analysis/` is the Lebesgue course) with one
  page per topic. The first page, `sequence-limit.html`, splits the umath video `tubzaepMGuE` into 12 clips at its
  chapter starts; after each clip the student predicts, enters an N that the page checks exactly, negates the
  definition, builds sequences, or proves; two widgets (the eps-N game on the video's four sequences, and a formula
  plotter that says it is not a proof); nine exercises of our own and the course problem book's numbers by topic.
  Clips are YouTube embeds loaded on click, not mp4 files in the repo.
- **Why:** the video explains, but nothing in it makes the student act; the site's probability pattern (DECISIONS
  #13: try-mode, predict blocks, hidden solutions) already does that. The video is 24 MB at 1080p, past the "few MB"
  limit DECISIONS #17 set for repo videos, and a YouTube embed counts views on umath; loading only on click keeps the
  page offline-friendly and makes no request to YouTube until the student asks for the clip. DECISIONS #30 left the
  site placement open ("may cut the videos into shorter pieces"); this is that placement.
- **Alternatives rejected:** tasks inside the video (most viewers never pause, and a video cannot check an answer);
  the whole video on top with a workbook below (owner chose clips through the page; a student can watch passively and
  never scroll); a full text lesson repeating the video (most text, repeats the video); the mp4 in `site/assets/video/`
  (24 MB); an iframe on page load (requests to YouTube before any click, and the generic browser check fails offline).
- **What would change this:** the owner's or the professor's review of the page; students not using the tasks
  (no way to measure yet); YouTube embedding failing for many viewers (then a lower-resolution mp4 per clip); the
  video being re-uploaded (new id: change `data-id` in one place, the node check compares the clip times).

## 39. The optimization videos get more colours, no exercise numbers, and a picture for every beat

- **Date / status:** 2026-12-05, active (owner, after watching the 720p versions: "check for some overlaps or bad texts
  ..., also use more colors when it helps - no need to state the problem number and so on, show more staff and have
  better visualizations ... instead of just having long staff with just audio").
- **Decision:** for the three English optimization videos (#36) only: (1) four extra colours in `scenes/_optim.py`:
  GREEN (class +1, repaired runs, the unit vector v), PURPLE (class -1, tangent / zero-change directions, exact line
  searches), TEAL (low end of the level-curve ramp, test steps, R's optimize()), PINK (high end of the ramp); level
  curves coloured by value (`contour_lines(..., ramp=True)`); the house palette (AUTHORING.md) stays for the other
  series. (2) No sheet, exercise or part numbers in titles, panel tags or narration (20 beats re-written). (3) Every
  beat that held a still picture for long gets its own visual: a gradient-descent path as the hook, the gradient field,
  the gradient's components, gradients all round the level curve, f along the tangent line in a small graph; score
  half-planes, "sum of convex" and chord mini plots, the slack region, a shaded uncertainty bracket, an error bar
  chart; a slice inset for every coordinate search, search-direction arrows, the valley in the zoom.
- **Why:** measured on the 720p renders (render_check --holds): the picture sat still for 135 s of 284 s (video 1),
  149 s of 433 s and 146 s of 224 s, with holds of 7-8 s where only one formula row had appeared.
- **Alternatives rejected:** shorter narration to cut the holds (the owner asked for more on screen, not less said);
  keeping the six-colour palette (the owner asked for colour where it helps; classes and runs were told apart by shape
  and grey alone).
- **What would change this:** the owner's next review.

## 38. The Lean / Riemann hypothesis explainer is built here in Manim, TTS-voiced, with a silent draft first

- **Date / status:** 2026-12-04, active, design not yet approved (owner, in a session started in ughegh_amprop: Q1 "10
  min ... but mostly just explain lean", Q2 all Manim, Q3 "only tts, but just do text on screen first in any place or
  no text at all, dont spend money now", then "prep all and save in the saple_mprobelms_qysu and i later work on it
  there, that folder is more suitable").
- **Decision:** a ~10 min general-audience video in `animations/` (key `lean_riemann`), planned in
  `lean_riemann/PLAN.md` with facts in `_knowledge/lean_riemann_facts.md`; first a silent draft with the narration
  text on screen (a draft manifest with estimated lengths), the Gemini TTS voice only after the owner says so; no
  paid calls until then.
- **Why:** the maths (prime staircase, zeta zeros) and Lean code suit Manim, and this repo's narrated pipeline already
  made 4-10 min videos with this voice; the draft mode lets the whole video be reviewed for free and re-times itself
  when the voice arrives.
- **Alternatives rejected:** the ughegh_amprop Remotion pipeline with Manim clips (two toolchains, each clip timed by
  hand); all Remotion (maths drawn by hand in SVG); voicing a TTS draft right away (owner: no spending now).
- **What would change this:** the owner choosing his own voice, a different channel's look, or the draft mode costing
  more to build than it saves in review rounds.

## 37. Narrated analysis videos go to umath, Unlisted, in the playlist «Մաթեմատիկական անալիզ՝ անիմացիաներով»

- **Date / status:** 2026-12-04, active (owner: "use pw open youtube studio create playlist called math analysis
  animated ... upload this 2 videos set thumbails and descriptions and chapters", "open in umath"; Q10 Unlisted, Q11
  the Armenian playlist name, Q12 keep the AI-voice credit line, Q9 "this kind of reference is fine" for the
  function-limit video's «ապացույցը Մուսոյանի գրքում է»). Revisited 2026-12-05: the sequence-limit video was
  re-uploaded as `tubzaepMGuE` after a stale formula (nth root of 5 for example 3) was found in its convergent
  summary (owner Q20); the new upload replaces `krFDLeP9nrA` in the playlist, with the same title, description and
  thumbnail. Description recipe: upload only the text after the `---` line of `animations/youtube/<key>.txt`
  (`yt_publish.py set-description` strips only its own "🎬" header, not ours).
- **Decision:** finished narrated videos are uploaded to Համալսարանական մաթեմատիկա (umath,
  `UCMFONp28jEDHXDBWJyRVYcA`) through Studio in Playwright (the upload dialog finished as Unlisted, "not made for
  kids"), then get their description with chapters, thumbnail and playlist place through the YouTube API
  (`timestamp_generation_agentic/scripts/yt_publish.py --channel umath`). Playlist `PLAxCTlxqLo38`, Unlisted, course
  order. Titles `<topic> | Մաթեմատիկական անալիզ՝ անիմացիաներով`; descriptions follow umath's layout (summary, «⏳
  Թեմաներ» with MM:SS chapters at the beat starts, nested one level with 4 spaces, a credits line saying the voice is
  AI, «👇» playlist link) and are kept in `animations/youtube/<key>.txt`; thumbnails from
  `tools/non_essential/make_yt_thumbnail.py`. First uploads: sequence limit `krFDLeP9nrA` (9:38, 19 chapters parsed),
  function limit `k4dCtKPiE5M` (4:44, 12 chapters parsed); privacy, titles and descriptions read back through the API.
- **Why:** umath is the owner's university-math channel; the timestamp repo's convention is to finish Studio uploads
  as Unlisted and publish later; the API cannot upload for us (an unaudited API project's uploads are locked to
  private), so Studio uploads and the API sets the rest, where its text is exact and checkable.
- **Alternatives rejected:** the Playwright profile of this repo (signed in only to the GCP trial account); signing
  in there by hand (owner: open "a regular one like in timestamp_generation_agentic"); an English playlist name.
- **What would change this:** the owner making the playlist public (one switch per video and the playlist in
  Studio), or moving the series to another channel.

## 36. English worked-solution videos for LMU "Optimization in ML": in animations/, narrated, official run + repaired run

- **Date / status:** 2026-12-04, active (owner's answers Q1-Q8: exercises 1.1 and 5; English Gemini voice; this repo's
  `animations/`; worked solutions; "fine to have a bit longer video"; sheet 5 split in two; no code panels;
  side-by-side repaired runs; Q9 "Lecture's slide rule", Q10 "Keep R's optimize()").
- **Decision:** three narrated English videos, `OptimGradientNarrated` (sheet 1, exercise 1), `OptimGoldenBrentNarrated`
  (sheet 5, parts a-e) and `OptimCoordinateNarrated` (sheet 5, parts f-g), in `animations/scenes/optim_*.py` with the
  shared helper `scenes/_optim.py`; narration `narration/optim_*.en.json`, voice Sadaltager as in #29, English decimal
  points (the sheets' convention, not the Armenian site's comma). Not linked from the Armenian site. Sheet 5's data are
  generated by R itself (`tools/non_essential/optim_sheet5_data.R`, `set.seed(123)` cannot be reproduced from numpy)
  and the official R code is ported line by line, checked against all 10 printed numbers (`optim_check.py`). Where the
  official solution is weak, the video shows the official run with its exact numbers first, then a repaired run beside
  it: golden search with the lecture's stopping rule |x_best - x_new| < 0.01 (slide "Golden ratio / 9"; 11 steps, 13
  evaluations with the kept value reused, 0.0065 off, against the official 5 steps, 0.024 off; also in the
  coordinate-wise repaired run) and R's `optimize()` as the full Brent (13 evaluations, 0.0013 off, against the
  sheet's simplified Brent, 0.026 off). Written by Claude, not Codex (#34 is for the
  Armenian analysis series); one Codex review of the scripts and storyboard before any voice (25 findings, all
  computational ones verified, most applied).
- **Why:** the official stopping test (best point unchanged) fires whenever the same probe wins twice, which is normal
  in golden search, so it certifies nothing: it stopped with the bracket 0.54 wide. The simplified Brent also has no
  golden fallback when a vertex falls outside the bracket (Codex's counterexample returns -0.708 for a minimum at
  -2.895). Showing only the official run would teach the wrong stop rule; hiding it would leave students unable to match
  the solution.
- **Alternatives rejected:** a separate repo (two copies of the pipeline); silent videos; 30-60 s insight clips; one
  10-minute sheet 5 video; R code panels (owner: no code); stopping when the bracket is narrower than 0.01 (the first
  build, 14 steps, 0.002 off, and the only one of the two that guarantees the error; Claude built it without asking
  although the chosen Q8 option named the lecture's rule, so it was put to the owner as Q9 and replaced: students
  should see the rule from their slides); the sheet's Brent plus a fallback as the repaired Brent (in this run no
  vertex falls outside, so it would change nothing; `optimize()` is the safeguarded method the lecture names).
- **What would change this:** the owner's review of the videos; a sheet where the slide rule misses the requested
  accuracy (then show the bracket-width rule beside it).

## 35. Split rendering of one long video (tools/split_render.py): no gain on the laptop, 4x faster on a VM

- **Date / status:** 2026-12-04, active (owner: "do we have faster way for doing renders", then "yes write the split
  tool", then "try with vm pls"). **VM result, same day:** SequenceLimitNarrated (9:37, 1080p30) on an
  n2-custom-8-16384 with `split=6` (18 chunks, 6 at a time) took 301 s (plan pass 54 s, chunks 217 s, join 29 s)
  against 1207 s for a plain render of the same video on the laptop; door to door 9.5 min (VM setup 2.7 min, frame
  checks 32 s, download about 1 min) against about 23 min; identical frame count (17315); about $0.05 of trial credit.
  So the fast path for a single video is now the VM with `split` set; the laptop keeps plain `render_check.py`.
- **Decision:** a long narrated scene can be rendered as K chunks of animations in parallel (`manim -n first,last`
  per chunk, own media folder each) and joined without re-encoding, with the narration and subtitles laid back on
  from a planning pass. manim's clock is patched so a skipped animation advances by whole frames, as a rendered one
  does; without that the voice drifts by about half a frame per skipped animation. The VM script takes an optional
  `split` setting. Plain `render_check.py` stays the default way to render.
- **Why:** a render of one 4-8 min video takes 10-20 min on one process, and a VM alone only helps when several
  videos render at once. Measured (FunctionLimitNarrated, 4:43, 2 chunks on the laptop): all 8497 frames bit-identical
  to a plain render, identical .srt, audio a constant 21 ms later (AAC encoder delay). But 844 s against 589 s plain:
  each chunk ran 1.6-2.6x slower than the same animations in the plain render, while a render uses only ~1.5 cores
  (measured), so the likely limit is the laptop's power budget, not its core count.
- **Alternatives rejected:** Colab (CPU-only renderer, ~2 vCPUs, DECISIONS #31); manim's own cache (tested the same
  day on FunctionLimitNarrated: a cold render with caching took 917 s against 589 s, and a re-render with no change
  at all reused only animations 0-3 and drew the rest again, so its fingerprints are not stable for these
  always_redraw scenes; rejected, see _learnings); a faster x264 preset via `--encoder-option preset=...` (not tried
  yet; larger files); a VM without splitting (no faster for one video).
- **What would change this:** the trial credit or the 16-vCPU quota running out (then the laptop path only); a faster
  x264 preset giving a similar gain on the laptop with less machinery (not tested yet).

## 34. Narrated videos are written by Codex; Antigravity is not used

- **Date / status:** 2026-11-29, active (owner: "we wont use antigravity anymore, its too small")
- **Decision:** the narrated analysis videos after the hand-built ones are written by Codex sessions
  (`animations/tools/non_essential/codex_video_prompt.py`, the strongest model at xhigh), one topic per session, and
  checked by Claude before voicing. Antigravity (`agy`) is not used for this or other work in the repo.
- **Why:** measured 2026-11-28 with the same brief (`_learnings/2026-11-28-2257_antigravity-quota-per-video.md`):
  one video cost 87% of Antigravity's weekly Gemini quota (gemini-4-hydrogen-xhigh, 22 min), and a Claude Opus 4.6
  run emptied the Claude/GPT bucket in about 3 minutes without writing anything. A Codex session costs ~15-19% of
  its 5-hour window and ~2-3% of its weekly, so about 40 videos fit in a Codex week against about one in Antigravity.
- **Alternatives rejected:** Antigravity's Gemini for whole videos (about one per week); a lower Gemini tier or a
  narrower prompt (untested, and the owner judged the plan's quota too small to be worth it); its Claude/GPT models
  (bucket too small, and they leave the AI Plus plan on 30 Nov 2026).
- **What would change this:** a plan with a much larger Antigravity quota, or Codex becoming unavailable.

## 33. Gemini's breath catches are turned down to near-silence in every narration clip

- **Date / status:** 2026-11-28, active (owner: "i dont like the artifically breath catching by gemini")
- **Decision:** `tools/soften_breaths.py` finds the inhales Gemini TTS inserts between sentences and multiplies them by
  -40 dB with 20 ms fades, in place, before `tools/level_narration.py`. Lengths stay the same, so the manifest and the
  scene timing stay valid; the treated spans are recorded in the manifest and a treated beat is skipped on a rerun.
- **Why:** on function_limit the detector found 24 breaths in 11 of 12 clips, all at sentence boundaries, -37 to -50
  dBFS (levelling had raised some by up to 4.4 dB). After the pass it finds none.
- **Detector:** a quiet (-60..-22 dBFS), unvoiced, noise-like run of 120-700 ms, with silence before, speech after and
  at least 40 ms of near-silence right after; the last rule keeps word-initial «հ», «ս», «շ» (which run straight into
  a vowel) out. Measured on the ughegh_amprop Shorts (2026-11-27); no maintained package detects TTS inhales.
- **Alternatives rejected:** a style prompt asking for no breaths (style prompts sounded artificial in the Shorts
  voice tests); cutting the breaths out (would change lengths and the timing); -24 dB as in the Shorts A/B (the
  owner wants them gone, not quieter); another voice (Sadaltager is the decided voice, #29).
- **What would change this:** a clipped consonant at the start of a sentence (then tighten the detector), or a TTS
  model without breath catches.

## 32. Narrated intro videos sit beside the silent proof videos; narration clips are levelled to -17 LUFS

- **Date / status:** 2026-11-28, active (owner: Q45 "function limit", Q46 "new narrated version", Q47 "Gemini
  Sadaltager", Q48 "full build")
- **Decision:** the first narrated analysis video, `FunctionLimitNarrated` (`scenes/function_limit_narrated.py`,
  12 beats in `narration/function_limit.hy.json`, 3:47), is a separate intro video: intuition first (the eps-delta
  game with a delta that fails, one that works, eps shrinking with delta following), Cauchy's definition shown once
  the game has made it readable, a jump with no limit, Heine's sequences, sin(1/x), one-sided limits. The silent
  `FunctionLimit` keeps the book's proofs (#30). Every narration clip is levelled in place to -17 LUFS with a -1
  dBFS limiter (`tools/level_narration.py`, lengths unchanged, gain recorded in the manifest).
- **Why:** the limit of a function is the course's first big hurdle, and the place where animation adds the most
  (delta reacting to eps, sequences as probes). As an intro the silent video was too dense for 2.5 min (both
  definitions, the full proof of |1 - sin x / x| < |x|, both directions of the equivalence, one by contradiction),
  its captions carried whole inequality chains, and it showed no failing delta. A voice can carry the logic while the
  screen stays almost text-free. Loudness: the 12 Gemini clips measured -19.3 to -16.3 LUFS (3.0 LU, audible
  between beats); after levelling -17.2 to -16.9.
- **Alternatives rejected:** reworking the silent video (it would lose the book's proofs, which #30 wants);
  Darboux sums, intermediate value, Bolzano-Weierstrass, Taylor or uniform continuity first (less of a hurdle, or
  less added by animation, or they assume eps-delta); Hayk's own voice (needs a recording session and re-takes for
  every edit); leaving the clip levels as Gemini returns them.
- **What would change this:** students or the owner find the narrated version less useful than the silent one, or
  want narration added to the proof videos instead; a TTS voice that returns consistent levels.

## 31. Final renders of the long videos: 1080p30, in parallel on a GCP trial VM

- **Date / status:** 2026-11-28, active (owner: "maybe render 1080p instead of 720"; Q2 "GCP VM, in parallel"; Q3 "Yes,
  start it")
- **Decision:** the analysis videos are rendered at 1920x1080, 30 fps (`render_check.py --quality f` = manim `-qh --fps
  30`), on a self-deleting Compute Engine VM of the free-trial account (`animations/cloud/gce_render.sh`: one copy of
  `animations/` per scene, 12 renders at once, Arial uploaded from Windows, results and render_check sheets to a
  private bucket). Review galleries are split into standalone pages of at most about 10 MB.
- **Why:** 18 videos of 2-4 min at 1080p would take 4-6 hours on the laptop, one render at a time. Measured: 18 scenes
  in about 13 min on n2-custom-12-24576 (setup 3 min), then 4 re-renders in 6 min on n2-custom-8-16384; about $0.20
  of trial credit in total (estimate from VM minutes; the console lags). 1080p keeps subscripts and small captions
  sharp; 60 fps would double frames and size for slow animations that gain nothing from it.
- **Alternatives rejected:** Colab (Manim's Cairo renderer is CPU-only, so its GPU is idle, and it has about 2 vCPUs
  and no Arial); local overnight (free but 4-6 hours, and it blocks the laptop); 1080p60 (twice the size).
- **What would change this:** the trial credit ending (19 Feb 2027, or used up), the 12-vCPU quota being raised, or
  site pages needing 720p copies for size (render those separately with `--quality m`).

## 30. Mathematical analysis videos: silent, long-form, one per theorem, built on Musoyan part 1, gallery first

- **Date / status:** 2026-11-27, active (owner: all four theorem groups; Q2 "Gallery first"; Q3 "It can even be long
  form, house rule doesn't apply, do what's best in terms of quality and understanding"; "No need to voice over")
- **Decision:** 11 Manim scenes (`math_analysis/README.md` lists them) on the fundamental theorems of V. Musoyan's
  *Մաթեմատիկական անալիզ*, part 1, each following the book's own proof and ending with counterexamples for the
  hypotheses. No narration: captions carry the explanation and `scenes/_analysis.py` holds each one for its reading
  time (1.2 s + 1 s per 13 characters). Videos run 2-2.5 min, so AUTHORING.md's 12-30 s rule and 1.5 MB budget do
  not apply to them. They go to a local review gallery before any site placement.
- **Why:** the proofs are the point (halving + nested intervals, Bolzano-Weierstrass, Rolle), and a proof does not fit
  in 30 s. The videos share one helper so captions, cards and timing stay consistent across the series.
- **Alternatives rejected:** statement + picture only, 15-30 s (owner chose long form); narration with the Gemini
  pipeline of #29 (owner: not needed); a new site section right away (owner chose the gallery first).
- **What would change this:** the owner's review of the gallery (pacing too slow or fast, wanting narration after
  all), or the site placement decision, which may cut the videos into shorter pieces.

## 29. Narration: Gemini 3.8 Flash TTS, voice Sadaltager, one clip per beat synced in the scene

- **Date / status:** 2026-11-24, active (owner, after the listening test: "Lets do gemini", then "I like the third
  one, it was male voice" = Sadaltager on `gemini-3.8-flash-tts`)
- **Decision:** narration text is written per beat (`animations/narration/<scene>.hy.json`, symbols spelled out in
  words), synthesized with `animations/tools/tts_gemini.py beats` (REST, standard library only, cached per beat,
  cost ledger `animations/tts_ledger.csv`), and played by `scenes/narration.py` (`NarratedScene.say` /
  `finish_beat`), which also writes an `.srt` subtitle file. First narrated video: `CantorStaircaseNarrated`.
- **Why:** owner's choice by ear among 4 samples (Kore, Charon, Sadaltager on Flash; Kore on Flash-Lite), about
  $0.01 per 45 s of audio. Gemini has no native hy-AM voice; the prebuilt voices speak Armenian by language
  detection. One clip per beat needs no word timings and keeps re-synthesis cheap (only changed beats).
- **Alternatives rejected:** Azure hy-AM voices (cheaper, word timings, but needs a new account; not chosen);
  manim-voiceover (untested with manim 0.22, and per-beat clips do the same job here); ElevenLabs (5x the price).
- **What would change this:** the free-tier daily quota (hit after about 10 TTS calls on one key; the script now
  fails fast and `--key-name` switches keys) becoming a bottleneck (then enable billing on the key), Armenian
  pronunciation problems in longer scripts, or Gemini's price change on 2027-01-01.

## 28. Groundwork for LLM-written Manim videos: a render-and-check tool, an authoring guide, no narration engine yet

- **Date / status:** 2026-11-24, active (owner: "prep as much as you can for our future task video generation project")
- **Decision:** scenes are written against `animations/AUTHORING.md` and the cheat sheet
  `_knowledge/manim_llm_video/llm_cheatsheet_manim_ce_0_22.md`, and checked with `animations/tools/render_check.py`
  (render, loud failure with the scene line, frames picked at the end of each pause, one contact sheet for a
  vision review, a frame-border check; `HouseScene` in `scenes/_template.py` warns about off-screen objects).
  Three probability videos (lectures 7, 10, 13) are rendered but not yet on the pages. No TTS engine is chosen.
- **Why:** the research (`_knowledge/manim_llm_video/research.md`) found that LLM-written Manim rarely runs on the
  first try and that error feedback plus frame review fixes most of it (TheoremExplainAgent: 0-7% to 91-96% after
  5 repair rounds), while dumping the docs into the prompt made it worse. A curated cheat sheet and a fast check
  loop are the cheap parts of that. Only the standard library and what manim already installs (PyAV, Pillow,
  numpy) are used.
- **Alternatives rejected:** installing manim-voiceover now (untested with manim 0.22, and the engine choice is the
  owner's); an unattended API pipeline (worth it only past about 30 videos per course).
- **What would change this:** the owner picks a TTS engine after a listening test (research.md Q1: Azure
  hy-AM voices are the cheapest with word timings), or videos grow past a few MB (DECISIONS #17).

## 27. Real analysis becomes a fourth site course, built on a student's lecture notes, one page per chapter

- **Date / status:** 2026-11-24, active (owner: Q1 "New site course", Q2 "Chapter 1 page, done well")
- **Decision:** `site/analysis/` holds one page per chapter of the real analysis notes a student sent (`ch1-cardinality.html` first), with a hub card, the probability teaching pattern (DECISIONS #13), and the notes' own theorem numbers. The source PDFs stay local in the gitignored `student_feedback/`; pages are in our own words.
- **Why:** the student is behind and asked for interactive pages on exactly these files. Keeping the notes' numbering lets her move between the page and the PDF. The PDFs have no text layer, so pages were read as images (`pdftoppm -r 100`); chapter 1's outline is saved in `real_analysis/README.md` so nobody has to read the images again.
- **Alternatives rejected:** unlisted pages (the site is for these students anyway); local-only HTML for her (no updates, no search, her language fixes could not land on the site); quick drafts of all three chapters at once (shallow, more rework).
- **What would change this:** the lecturer objects to pages built on the notes, or the course's official notes change numbering (then cite by topic instead).

## 26. The glossaries move to the armenian-writing skill too

- **Date / status:** 2026-11-23, active (owner, asked whether to remove them here and point to the skill: "21 yes")
- **Decision:** `glossary_Apr.csv` and `discrete/glossary_discrete_focused.md` now live only in the skill's `references/` folder, and this repo's docs point there. The header comments in the Armenian `.tex` sheets that name them stay as written.
- **Why:** with two copies, a new term could land in only one. Nothing executable reads either file: in code, CI and LaTeX the only mentions are `.tex` comments. Both files were byte-identical to the skill's copies when removed.
- **Alternatives rejected:** keeping both with a sync script (more machinery than one pointer).
- **What would change this:** a build step starts needing the glossary inside this repo.

## 25. The Armenian guide moves to a global skill; this repo points to it

- **Date / status:** 2026-11-23, active, its glossary part superseded by #26 (owner: "make sure that the skill is good and remove the one from sample_problems and just point from there instead")
- **Decision:** `armenian_style/` now holds only a pointer README and the gitignored `_sources/`. The guide, owner answers, house rules, findings and lint live in `~/.claude/skills/armenian-writing/`. The glossary files stay in this repo for now.
- **Why:** the owner needs the same Armenian rules in every project. An independent audit of the skill found 12 points before the move; 11 were fixed and one was a false alarm. The script check confirmed each guide file is in the skill unchanged apart from a one-line note.
- **Alternatives rejected:** keeping both copies (they would drift at the first new decision); a junction from the skill to this folder (the skill would break if this repo moved).
- **What would change this:** the course needs Armenian rules that should not apply anywhere else; those belong in this repo's `CONVENTIONS.md`.

## 24. The discrete pages get the teaching pattern of the newer courses, by one agent per page plus a reviewer
- **Date** 2026-11-16 - **status** active (user: "launch agents to iterate on discrete both in terms of better
  interactives, better armenian and better pedagogy"; then answers Q47-Q50 of that session)
- **Decision** Six Opus agents, one per page (P6 and P8 share one), each in its own worktree, do four things on
  their page: the Armenian sweep with the owner's decided rules (page, widget script and LaTeX sheet), the 51
  display formulas that scroll sideways on a phone, the teaching pattern of #13 / #18 (three key ideas, predict
  blocks, folded hints, checks, typical mistakes, a closing `#exam` section), and a review and improvement of
  the 27 widgets with at most 1-2 new ones per page. Decided by the owner: the discrete pages hide solutions by
  default like the other two courses (`<body data-try-default data-two-step>`); the new teaching blocks are
  site-only and the PDFs get the language fixes only; every page gets an independent Fable review of the new
  content before it is merged. The agents do not compile LaTeX; the main session rebuilds the seven PDFs one at
  a time.
- **Why** The discrete pages predate everything learned since 2026-11-10: they had no hidden-solution mode, no
  predict blocks, no closing section, 18 lint errors against rules decided later, and the only formulas on the
  site that do not fit a phone. One agent per page keeps each context on one topic and the six merges touch
  disjoint files. Reviews are not optional here: on the five numerical pages every independent review found at
  least one false sentence that the builder's own checks had passed.
- **Alternatives rejected** Doing only the mechanical sweep and the 51 formulas in the main session (the owner
  asked for pedagogy and interactives too); one agent for all seven pages (too much for one context, and no
  parallelism); letting agents rewrite prose that "sounds unnatural" (measured 1 right in 9 in this repo: such
  doubts go to the owner as questions instead); adding the new blocks to the LaTeX sheets as well (the
  interactive parts cannot go there, and it would double the review).
- **What would change this** Students or the owner finding the hidden solutions a nuisance on a practice sheet
  (then drop `data-try-default` on the discrete pages, one word per page); a reviewer finding that an agent
  changed the mathematics of an existing solution (then that page is redone from the old version by hand).
  My cost estimate before launch, not measured: about 3 M Opus tokens for the builders and 2.5 M Fable tokens
  for the reviewers.
- **Revisited 2026-11-18** (same decision, one part reversed by the owner). The discrete pages do NOT hide
  their solutions by default: `<body data-two-step>` without `data-try-default`. Reason: on these pages almost
  every widget sits inside its problem's solution (there are no theory sections), so with hidden solutions a
  student first saw statements only, and links to widgets did nothing. Each widget shows its problem's answer
  on its first screen, so it cannot simply move out; reworking the widgets to stand above the solutions is
  parked (DEFERRED_TODO.md). The «Փորձել ինքնուրույն» button still hides the solutions, and `site.js` now opens
  a hidden solution when a link points into it.
- **Outcome** All six builders and all six reviewers finished (measured: 3.5 M Opus tokens for the builders,
  about 3.3 M Fable tokens for the reviewers, more than my estimate because each review was paused and
  resumed). No wrong answer on any page. The reviewers found and fixed: 5 false statements, all in widget
  text (P5 two in `w-grid`, P2-3 one Warshall log line, P8 two in the new `w-seq`), and 12 unclear places. One
  false sentence in the OLD content was found by a builder and confirmed by its reviewer (the check of
  problem 3.3 on P2-3, also in the English sheet). The owner answered 57 questions in the interview tool
  (`armenian_style/OWNER_ANSWERS.md`, A72-A76). After that: 0 lint errors on pages and sheets (18 before), all
  51 wide display formulas gone, so `tools/browser_check.mjs` no longer excuses the discrete pages.

## 23. A browser smoke test is the last CI step before the upload: playwright-core with the installed Chrome
- **Date** 2026-11-14 - **status** active (user: "also do the ci browser test"; the tool choice below was made by
  the model and reported, not picked by the owner from options)
- **Decision** `tools/browser_check.mjs` serves `site/` on a local port, opens every page in headless Chrome at
  390 px with all sections and solutions opened, and fails the deploy on: a console or script error, a failed
  or 4xx/5xx request, a `.katex-error`, a display formula wider than its column, a page wider than the screen,
  a `.widget` that drew nothing. The root-level stubs (`site/p1-sets.html` ...) are checked as redirects. One
  dependency: `playwright-core` 1.65.0 (exact pin and lockfile in `tools/`), driving the Chrome that is already
  installed (`channel: "chrome"`), so no browser is downloaded locally or in CI. `--python` also clicks every
  Run button; it is local only, because Pyodide comes from a CDN.
- **Why** `check_site.mjs` renders formulas statically and cannot see what only a browser shows. On 2026-11-14
  the manual 390 px check found 4 overflowing formulas on the errors page after every other gate had passed
  (#21), and that check depended on the main session remembering to do it. First full run: 37 pages in 53 s, no
  script error or failed request anywhere, all 22 numerical and probability pages clean. A throwaway broken
  copy of the splines page (missing image, script error, an 18-term formula, a cell that raises) failed on all
  four, so the gate can fail. `--python` ran the 25 cells of two pages in 34 s. The width check is
  safe to run on Linux: only 12 display formulas on those pages have Armenian text inside the formula (the one
  thing whose width depends on system fonts), and the tightest of them has 35 px of room. First CI run (Pages
  run 43588704986): all 37 pages passed in 36 s, the whole build job took 47 s. The font effect is real: on the
  Linux runner `discrete/p1-sets.html` has 9 formulas that scroll sideways, on Windows 8. On 2026-11-18 the
  step blocked a deploy for the first time, for exactly that reason: one P8 formula with Armenian words inside
  it measured 347 px in a 330 px column on the runner and fitted on Windows; it was split and the next run
  passed (run 44309537742).
- **Alternatives rejected** Puppeteer (same job, but it downloads its own Chrome by default, and the repo's
  manual browser checks already run on Playwright); `@playwright/test` with its runner and bundled browsers
  (a test framework for one loop over pages, and `playwright install` downloads a browser on every CI run:
  my estimate is over 100 MB and the better part of a minute, not measured);
  jsdom (no layout, so no overflow check, which is the main point); keeping the check manual. Version 1.65.1
  was one day old on the day of the choice, so the pin is the previous release.
- **Added the same day** A sixth failure: a root sign, brace or arrow that KaTeX draws as svg and that ends up
  at less than half its intended height. The integration reviewer found that a shared CSS rule flattened root
  signs inside widgets (1/√3 shown as 1/3); the new check then found 14 such formulas on 7 live pages, all fixed
  by one rule in `site.css` (`_learnings/2026-11-14-1322_widget-svg-rule-flattens-katex-roots.md`).
- **Known gap** On the 7 old discrete pages 51 display formulas scroll sideways at 390 px. They predate the
  "must fit" rule, so there the script prints a note instead of failing (DEFERRED_TODO.md has the counts).
- **What would change this** GitHub's ubuntu runner image dropping Chrome (the step then fails loudly: switch
  to `npx playwright install chromium`); the check turning flaky in CI while passing locally (then the width
  rule goes back to a local gate and CI keeps the error checks); the discrete formulas getting fixed (remove
  `WIDE_IS_A_NOTE`).

## 22. Blocks D (integration) and E (linear systems) are built now, without their lecture slides
- **Date** 2026-11-14 - **status** active (user: "Pls do the last 2 pages, we'll update if needed when we get
  slides"). It reverses the "D and E once their slides exist" part of #20.
- **Decision** `integration.html` (block D, 25 problems) and `linear-systems.html` (block E, 16 problems) are
  built from the problem list alone, in the process of #21 (one Opus builder per page in its own worktree, a full
  independent review by a Fable agent, then gates, browser check and merge by the main session). The theory
  sections cover what the problems themselves use, in standard textbook form.
- **Why** The problem list is the exam material and it is complete for both blocks; the slides only add the
  lecturer's notation and choice of variants. Waiting would leave 41 of the 129 list problems (45 + 26 + 17 +
  25 + 16) without a page.
- **Alternatives rejected** Waiting for the slides (no date for them); building the problems only, with no theory
  sections (the page pattern of #18 puts short theory before each group of problems, and a page without it
  would not stand alone).
- **What would change this** The slides arriving: then compare notation, method names and which variants the
  lecturer teaches (composite rules and their error constants, Gauss nodes, pivoting, the norms and the
  convergence conditions of the iterative methods) and update both pages.

## 21. Three numerical pages built by agents in parallel, each with an independent maths review before publishing
- **Date** 2026-11-14 - **status** active (user: "launch an indep agent", "use opus and then u do a pass", then
  "fable reviews")
- **Decision** `errors.html` (block A 1-15), `nonlinear.html` (A 16-45) and `interpolation.html` (B 1-26) were
  each built by one agent in its own git worktree and branch (started on Fable, finished on Opus when the Fable
  limit ran low), then reviewed in full by a separate Fable agent that re-solved every problem, and only then
  merged and deployed. The main session reran every gate, did the 390 px browser check and read the reviewers'
  diffs. The errors page covers the 15 list problems only, not PSS 1.
- **Why** Three pages in one day instead of one. Results of the reviews: no wrong answer in 71 problems; 4 false
  statements on the errors page and a handful of unclear ones, all fixed (`numerical_methods/reviews/2026-11-14_*`).
  The browser check found 4 formulas overflowing at phone width on the errors page, which no agent could see
  without a browser. Cost: about 1.1 M Fable tokens for the first builders, 1.5 M Opus tokens for the finishing
  builders, 1.2 M Fable tokens for the reviewers.
- **Alternatives rejected** Building in the main session (the owner wanted it free, and its context was long);
  publishing on the builders' check scripts plus a 12-problem sample by the main session (the repo's rule is a
  full independent review per page); Opus reviewers (the owner chose Fable for the reviews).
- **What would change this** A reviewer finding wrong answers that the builder's check script asserted (then the
  scripts are not independent enough and the builder must not write its own check); merge conflicts beyond the
  two shared files (`site/numerical/index.html`, `numerical_methods/README.md`), which is all that collided here.

## 20. Next numerical page is block B (polynomial interpolation), before A, D and E
- **Date** 2026-11-13 - **status** active (user picked it from four options, Q22 of that session; it closes the
  "which block next" question left open on 2026-11-11)
- **Decision** Build `site/numerical/` block B (problems B 1-26: Lagrange, Newton / divided differences, error,
  Chebyshev nodes) as the second page of the course, one page, in the pattern of DECISIONS #18.
- **Why** It completes lecture 4: slides p2-56 are interpolation and p57-88 are splines, and only the spline half
  has a page. `splines.html` already uses the interpolating polynomial and the Runge effect without a page that
  explains them. Slides exist, the block is self-contained, and the spline widgets already compute the
  interpolating polynomial. The glossary term «բաժանված տարբերություն» was fixed the same day.
- **Alternatives rejected** Block A first (the 2026-11-11 session's recommendation: 45 problems on errors and
  nonlinear equations, and PSS 1 is the only homework of the current run): it needs two pages and does not close
  the gap under the splines page. Blocks D and E: no lecture slides yet.
- **What would change this** An exam or homework that starts from the beginning of the course (then A 1-15 with
  PSS 1 goes first). Planned order after B: A 16-45 (nonlinear equations), A 1-15 + PSS 1 (errors), then D and E
  once their slides exist. Not verified when this was decided: the 26 problems themselves were not read (their
  Armenian text is not in the PDF's text layer), only the course map in `numerical_methods/README.md`.

## 19. Python cells are edited in place with code-input 2.9.0 (vendored), plus Python-aware Enter / Backspace
- **Date** 2026-11-11 - **status** active (user, after the first deploy: "the ui is awful, also the editor is very
  inconvenient to use")
- **Why** The first version had a separate "Edit" mode that swapped the highlighted code for a plain textarea (no
  highlighting while typing). Part of what the user saw was a stale stylesheet (GitHub Pages sends
  `cache-control: max-age=600`, so returning visitors kept the old `site.css` without any code-block rules), but
  the mode switch itself was clumsy. Now every runnable block is a Colab-like cell: always editable, highlighted
  while typing, Ctrl/Shift+Enter runs, Reset appears only after a change, the height follows the code. A narrow
  need, so a package: code-input 2.9.0 (MIT, released 2026-09-18, 27 releases; textarea over a highlighted
  `<pre>`, built-in highlight.js template, Indent plugin, autogrow CSS), npm tarball sha1 checked, vendored in
  `site/assets/vendor/code-input-2.9.0/` (22 KB JS + 5.6 KB indent + 9 KB CSS; classic script, so it works from
  `file://`). `pyrun.js` adds a capture-phase key handler: Ctrl/Shift+Enter only runs (the plugin would also insert
  a newline), Enter after a line ending in `:` indents one level deeper (the plugin indents only after brackets),
  Backspace inside the leading indent removes 4 spaces. Checked by typing in the browser: `for k in range(2):` +
  Enter gave 8 spaces, Ctrl+Enter ran it without adding a line.
- **Alternatives rejected** CodeMirror 6 (ES modules only: needs a bundler or a CDN, ~10x the size, overkill for
  20-line snippets); a hand-written textarea overlay (code-input is exactly that, with the caret/scroll syncing
  already debugged); keeping the edit-mode textarea (the user's complaint).
- **What would change this** Students needing line numbers, multi-cursor or autocompletion (then CodeMirror loaded
  on demand), or code-input breaking on a browser update.

## 18. Numerical analysis course: one page per problem-list block, solutions in the probability pattern
- **Date** 2026-11-11 - **status** active (user: "generate nice armenian solutions - focus first on pages 14-17,
  the spline part", "we won't care about pdfs for this one")
- **Why** The course material is 4 lecture slide decks plus an Armenian problem list in 5 topic blocks
  (`numerical_methods/README.md`). The user wants solutions to that list, site-first, no LaTeX/PDF track. So
  a page = one block of the list (`site/numerical/splines.html` = block C, problems 1-17), with short theory
  before each group of problems, the solve-first pattern of DECISIONS #13 (hidden solutions, two-step reveal,
  predict blocks, typical mistakes, closing summary), widgets, runnable Python (#16) and Manim video (#17).
  Problem statements are restated in our own words with the data unchanged (the list is a course handout,
  like the discrete sheets, but restating lets us use glossary terms). Terminology follows the glossary
  («ինտերպոլացիա»), not the list's spelling («ինտերպոլյացիա»); the search treats both spellings as one term
  (`normTerm` in `site.js`). Source PDFs stay local (`numerical_methods/*.pdf` gitignored).
- **Alternatives rejected** One page per lecture (the problems, not the slides, are what students practise;
  lectures 5-7 have no slides yet); LaTeX solution PDFs first like discrete (user said no PDFs); copying
  statements verbatim (would mix two spellings of key terms on one page).
- **What would change this** The lecturer or students preferring the list's spelling (switch the course's
  pages to «ինտերպոլյացիա»; the search already finds both), or a block too large for one page.
- **Confirmed 2026-11-11:** owner picked the glossary spelling (Q7).

## 17. Animations with Manim Community Edition in `animations/`, rendered to MP4 and embedded
- **Date** 2026-11-11 - **status** active (user: "install manim ce so that we can also consider creating nice
  animations")
- **Why** User's choice of tool. `animations/` is its own uv project (`manim==0.22.1`, Python 3.12 because
  manim 0.22 needs >= 3.11 and the system Python is 3.10). TeX Live lacked `dvisvgm` (needed for `MathTex`);
  installed it from the frozen TeX Live 2025 archive with `tlmgr.bat --repository ...`. Videos are rendered at
  720p30 (`-qm`, ~100 s for 15 s of video), copied to `site/assets/video/` (first one: 490 KB) and embedded with
  `<video controls playsinline preload="metadata" muted>`, so they work offline like the rest of the site.
- **Alternatives rejected** Animating in the browser with JS (that is what the widgets are for; Manim is for
  narrated, fixed sequences); GIFs (5-10x larger than H.264 for the same clip, no controls).
- **What would change this** Video files growing past a few MB each (then lower the resolution or host them
  elsewhere), or the animations needing interactivity (then a widget instead).

## 16. Runnable Python on the pages: Pyodide from the jsDelivr CDN, loaded on the first Run click
- **Date** 2026-11-11 - **status** active (user picked "CDN, on Run" out of CDN / vendored / show-only).
  **Reopens DECISIONS #4** (no CDN, everything vendored) for this one optional feature.
- **Why** Pyodide is the only in-browser CPython with numpy/scipy. Version 314.0.7 (Python 3.14.2, numpy
  2.4.6, scipy 1.18.0; released 2026-09-14). Measured download on the first Run: ~9 MB (core 3.4 MB + stdlib
  2.5 MB + numpy 2.9 MB, compressed), scipy adds 13.9 MB, only for a block that imports it. Browser check:
  first Run 19.6 s end to end (download + start), later runs 0.3 s, the scipy block 30 s the first time.
  Reading the page stays fully offline; only Run needs the internet. `site/assets/js/pyrun.js` (one shared
  file) turns `<pre class="py" data-run><code>` into a block with Run / Edit / Reset / Copy, runs each block
  in a fresh namespace, one at a time, and trims Pyodide's own frames from tracebacks. Highlighting:
  highlight.js 11.12.0 (BSD-3, `@highlightjs/cdn-assets` tarball, sha1 checked against the npm registry),
  vendored as `site/assets/vendor/highlight-11.12.0.min.js` (129 KB, common-languages build: the UMD build works
  from `file://`, the ES-module core does not); token colours come from the theme tokens in `site.css`.
- **Alternatives rejected** Vendoring Pyodide (~9 MB compressed, more on disk, in every clone and deploy);
  display-only code (user wanted it executable); a Web Worker runner (worker scripts cannot load from
  `file://`); JupyterLite or Thebe/Binder (heavier, or a remote kernel); Prism (no advantage, hand-picked
  language bundles).
- **What would change this** Students without a stable connection asking for offline Run (then vendor core +
  numpy), jsDelivr outages, or plots being needed in the output (then matplotlib in Pyodide, ~10 MB more).

## 15. Site search: MiniSearch (vendored) over a per-course index generated from the pages
- **Date** 2026-11-11 - **status** active (user: "do mobile fixes + search")
- **Why** 15 + 7 long pages; students look for a term («Բայես», «Կանտոր», «բաշխ...»). A narrow need, so an
  existing package: MiniSearch 7.2.0 (MIT, published 2025-09-16, the latest; prefix + fuzzy search, field
  boosts, ~86 KB unminified UMD), vendored as `site/assets/vendor/minisearch-7.2.0.js` after checking the npm
  tarball's sha1 against the registry. `tools/build_search_index.mjs` writes one document per page and per
  `details.sec` (heading, bold terms / box titles / h3 / widget titles, plain text with short formulas turned
  into readable text) to `site/assets/search/<course>.js`; the Pages workflow rebuilds it before every
  deploy, so the live index cannot go stale. `site.js` loads both files only when the search box opens
  (probability index: 827 KB raw, 142 KB gzipped; first open ~0.45 s locally, queries ~36 ms). Armenian
  handling: ՞ ՛ ՜ removed inside words (ինչո՞ւ -> ինչու), split on non-letters, lower case, «եվ» -> «և», a
  short stop-word list, AND first and OR as fallback. Results link to `page#section`.
- **Alternatives rejected** Pagefind (Rust binary in the build, fetch-based so it fails from `file://`, i.e.
  from a clone; DECISIONS #4 wants offline); hand-written prefix matching (the CLAUDE.md rule: use a package
  for a narrow need); headings-only index (misses terms that live in the text); one index for both courses
  (results from the other course would be noise).
- **What would change this** The index growing past ~300 KB gzipped (then index headings + terms only, or
  serialize the MiniSearch index at build time), or students asking for search across both courses.

## 14. Phone UI built at runtime by `site.js`: header menu, folded contents + sheet, top pager, suffix glue
- **Date** 2026-11-11 - **status** active (user picked U1-U5 from the UX ideas)
- **Why** Browser check at 390 px: the contents list filled the first screen, the 4 header icons had no
  visible labels (tooltips need a mouse), the course name wrapped (66 px header), prev/next only at the
  bottom, and «$F(x)$» / «-ն է» split across lines. All fixed in `site.js` + `site.css` without touching the
  25 HTML files: under 560 px the header tools move into a ⋯ menu with labels and on/off state, a course
  name that wraps gets its first word abbreviated («Հավ. տեսություն», full name kept as the label; header
  44 px); under 1120 px the contents list is folded and a floating button opens it as a bottom sheet; the
  bottom pager is cloned to the top; after inline math a suffix or closing punctuation is glued (TeX up to 32
  characters: nowrap span; longer: WORD JOINER, because nowrap would remove the formula's own breaks;
  lecture 8 at 390 px: 21 of 512 pairs broken before, 0 after).
- **Alternatives rejected** Editing every page's header markup (25 files to keep in sync); visible labels
  under the icons (header too tall); WORD JOINER alone (left 7 of 21 breaks); nowrap for every formula
  (long inline formulas would overflow); ← / → keyboard shortcuts for prev/next (pressing an arrow while a
  widget chip has focus would leave the page and lose the widget state).
- **What would change this** Student feedback that the ⋯ menu hides tools they use often (then pull the
  most used one back into the header).

## 13. Probability pages: solve first, predict first, two representations, oral-exam section
- **Date** 2026-11-10 - **status** active (user: "do stuff that you think will help" after the pedagogy review)
- **Why** Two reviews of lecture 10 (author + an independent cold read, `probability/reviews/`) agreed on the
  main gaps: visible solutions invite reading instead of solving; widgets without a question become
  decoration; F alone hides where the probability sits; nothing served the oral final (40%). So every page:
  exercises hidden by default with a two-step reveal (`<body data-try-default data-two-step>`, answer first);
  a `.predict` question before each main widget; a mass panel (`PROB.massPanel`) under graphs of F; a visible
  worked example for the homework-type computation; a typical-mistakes box; and a closing "summary + oral
  exam checklist + sample oral questions + what's next" section.
- **Alternatives rejected** Keeping solutions visible (the discrete-site default; fine for reference sheets,
  wrong for practice); free-exploration widgets only.
- **What would change this** Student feedback that hidden solutions or predict prompts get in the way.
- **Revisited 2026-11-10:** lectures 1-8 and 12-16 were built by parallel builder agents (user request) and,
  by the user's choice, published **without** the independent math review that lectures 10-11 had; their
  safety net is each builder's number-recomputation script, a mock-DOM widget smoke test, `check_site`, the
  Armenian lint and the orchestrator's browser check (1280/390 px). If students report math errors, run the
  per-page review (the prompt used for lectures 10-11) on the affected pages first. Lectures 12 and 13 were
  reviewed the same evening (user request; `probability/reviews/2026-11-10_w12_math_review.md`, `..._w13_...`):
  no wrong numbers or answer keys, but missing theorem hypotheses (g' != 0, F_eta continuous) and one invalid
  inference, all fixed. That pattern says the number scripts work and the remaining risk is in statements.
  **Revisited 2026-11-11:** the other 11 pages were reviewed too (user: "review the rest"), one agent per page
  in waves of 4 (laptop load), each writing its report first and then applying only re-verified findings;
  the orchestrator read every diff, resolved cross-page conflicts and ran the browser checks. 15/15 lectures
  are now independently reviewed; reports in `probability/reviews/`. Across the 13 pages reviewed on
  2026-11-10/11 (117 findings): 2 WRONG statements (w15 mixed-derivative claim, w05 answer to w04's
  question), no wrong number in any answer key.

## 12. Probability pages: original explanations; the problem book is cited by problem number only
- **Date** 2026-11-10 - **status** active
- **Why** The course books (Sevastyanov, Gnedenko, Borovkov, the Aharonyan/Israelyan problem book) are
  copyrighted. The pages teach the syllabus topics in our own words with our own examples and exercises,
  and point students to the matching problem-book numbers (topic mapping read from the PDF's text layer,
  e.g. lecture 10 -> 313, 314, 326, 339, 344-346, 349). The book PDFs stay local in
  `probability/books/` (gitignored).
- **Alternatives rejected** Reproducing book problems with solutions (copyright); no book references at
  all (students could not connect the page to their homework).
- **What would change this** The lecturer providing his own materials to adapt, or a book with an open licence.

## 11. Probability plots: hand-written SVG + a small shared helper (`assets/js/prob.js`)
- **Date** 2026-11-10 - **status** active (user choice, Q9)
- **Why** Same approach as the discrete widgets; exact control over filled vs hollow dots at jumps (the
  heart of lecture 10); no library weight; works offline. The helper holds distributions (atoms + continuous
  part), F and F(x+0), the generalized inverse for sampling, a seeded RNG (509), and plots that draw at the
  real container width on phones (min 300 px) so labels stay 13 px.
- **Alternatives rejected** Plotly (~3.5 MB per page, awkward open endpoints and draggable handles).
- **What would change this** Needing data-heavy zoomable charts (e.g. statistics with real datasets).

## 10. Distribution function convention on the probability pages: F(x) = P(ξ < x)
- **Date** 2026-11-10 - **status** active, **confirmed** 2026-11-10 from a student's lecture-10 notes
  (`probability/notes_from_student/`, local only): the lecturer writes F_ξ(x) = P(ξ < x), P(ξ ≤ x) = F(x+0),
  numbers the basic properties 1) non-decreasing, 2) left-continuous, 3) limits (the site now uses that order)
- **Why** The course problem book (Aharonyan/Israelyan 2016, reviewed by the lecturer S. Narimanyan) uses
  the strict inequality and left-continuity (p. 61); homework comes from it. Sevastyanov (main syllabus book)
  and Aleksanyan's notes use P(ξ ≤ x); every page has a section with the other convention and a toggle widget.
  `prob.js` exposes `conv: "lt" | "le"` in `drawF`; all formulas assume "lt".
- **Alternatives rejected** P(ξ ≤ x) as the main convention (contradicts the homework source).
- **What would change this** The lecture notes showing the lecturer uses ≤; then flip the formulas (the
  convention section lists every place that changes).

## 9. Probability pages have three levels of detail
- **Date** 2026-11-10 - **status** active (user request: intuitive first, technical parts collapsible)
- **Why** Main text (intuition, statement, example, widget) is always visible; `details.deep`
  ("∑ Ճշգրիտ ձևակերպում և ապացույց") holds proofs, closed by default, with a header button `#deep-btn`
  opening/closing all of them; `details.extra` ("+ Ավելին") holds optional material. Exercises reuse the
  discrete site's try-yourself mode.
- **Alternatives rejected** A global "intuitive / rigorous" mode that rewrites the page (two texts to keep in
  sync); proofs inline (overwhelms students, which the user explicitly wanted to avoid).
- **What would change this** Student feedback that the proofs are missed or that the boxes hide too much.

## 8. Site split into courses: `/discrete/`, `/probability/`, root hub, redirect stubs at old URLs
- **Date** 2026-11-10 - **status** active (user choice, Q8)
- **Why** One Pages site for both courses, shareable per course. Discrete pages moved to `site/discrete/`
  (paths now `../assets/`, `../pdf/`); the old root URLs (`p1-sets.html` ...) are tiny redirect pages
  (`location.replace` keeps the `#anchor`, meta refresh as fallback), so links students already have keep
  working. `tools/check_site.mjs` now walks subfolders and maps `../pdf/` to the source PDFs.
- **Alternatives rejected** Keeping discrete at the root and adding `/probability/` only (root stays "the
  discrete site").
- **What would change this** A third course (just add a folder and a hub card) or removing the stubs once no
  old links are in circulation.

## 7. Font: Noto Serif Armenian (body) + Noto Sans Armenian (UI), vendored woff2
- **Date** 2026-11-03 - **status** active
- **Why** The PDFs use Sylfaen, which only exists on Windows; on phones and Macs the Armenian text
  would fall back to whatever the OS has. Noto has full Armenian coverage in both styles and is
  OFL-licensed. Taken from `@fontsource/noto-{serif,sans}-armenian@5.3.0`, only the armenian + latin
  subsets in weights 400/700 (8 files, 112 KB total).
- **Alternatives rejected** Sylfaen/Arial system fonts (not on mobile); Google Fonts CDN (rule 4:
  no CDN); a variable font (bigger, not needed for two weights).
- **What would change this** A designer-picked Armenian typeface, or the faux italic of Armenian
  `<em>` (Noto Serif Armenian has no italic) turning out to look bad to readers.

## 6. A QA script gates every deploy
- **Date** 2026-11-03 - **status** active
- **Why** Hand-ported pages fail in ways that are invisible until someone opens the page: a KaTeX
  macro typo shows red text, math split by a tag shows raw `$`, Armenian punctuation regressions
  (U+2024, `ինչու՞`, Latin `;`). `tools/check_site.mjs` renders every static formula with the
  vendored KaTeX and lints the prose in ~2 s; the Pages workflow runs it before uploading.
- **Alternatives rejected** Browser-based testing in CI (Playwright install, minutes per run) for
  checks that do not need a browser; manual review only (the previous session showed scripted
  scans catch leftovers in every sheet).
- **What would change this** Widget-level bugs slipping through; then add a headless-browser smoke
  test that loads each page and fails on console errors.

## 5. Deploy with GitHub Actions from `site/`; PDFs copied in at deploy time
- **Date** 2026-11-03 - **status** active (user choice, Q6)
- **Why** Clean URL (`hayktarkhanyan.github.io/sample_problems_qysu/`), only the site is published,
  and the PDFs keep a single copy in git (`discrete/solutions_opus_4_8_ARM/`); the workflow copies
  them into `site/pdf/` (gitignored).
- **Alternatives rejected** Serving the repo root (whole repo browsable, PDFs by relative path);
  `docs/` folder (duplicated PDFs or links to github.com).
- **What would change this** Needing a build step (e.g. pre-rendered KaTeX), which the workflow
  can absorb without changing the URL.

## 4. Shared vendored assets instead of one self-contained file per page
- **Date** 2026-11-03 - **status** active (user choice, Q5; overrides the global "every HTML file
  standalone" rule for this site only)
- **Why** Seven pages share ~720 KB of KaTeX + fonts + CSS/JS. Inlining would put ~1-2 MB of the
  same bytes into every page and make every shared fix a 7-file edit. Everything is still local
  (`site/assets/`), no CDN, so the site works offline from a clone.
- **Alternatives rejected** Fully self-contained pages; shared + a script that bakes sendable
  single-file copies (parked in DEFERRED_TODO.md); CDN assets.
- **What would change this** A real need to send single pages as files (then build the baking script).

## 3. KaTeX 0.19.1, client-side auto-render
- **Date** 2026-11-03 - **status** active (user choice, Q4)
- **Why** Fast, no reflow, covers everything the sheets use (align/aligned, cases, binomials,
  matrices, \operatorname). 0.19.1 (2026-10-23) is a patch on 0.19.0 and was the newest release;
  pinned by vendoring the exact files.
- **Alternatives rejected** MathJax 3 (heavier, visible reflow on long pages); pre-rendering at build
  time (needs a build step; not worth it while pages load fast).
- **What would change this** First paint on slow phones looking bad (raw `$` flashing), or a needed
  LaTeX feature KaTeX lacks.

## 2. Hand-port each sheet to HTML; the `.tex` stays the PDF source
- **Date** 2026-11-03 - **status** active (user choice, Q3)
- **Why** TikZ figures have to be redrawn as SVG anyway and widgets are bespoke per problem, so a
  converter would only handle the easy part, and re-running it would wipe the hand work. Cost:
  two sources per sheet. Content fixes found while porting are mirrored into the `.tex` and the
  PDFs rebuilt.
- **Alternatives rejected** pandoc conversion + enhancement (drops TikZ and custom boxes); content
  as JSON/Markdown + JS renderer (more plumbing, still a second source next to the `.tex`).
- **What would change this** Frequent text edits making the two sources drift; then consider
  generating the `.tex` from the HTML content (not the other way round).

## 1. The site is Armenian-only, covering the 7 polished pedagogical sheets
- **Date** 2026-11-03 - **status** active (user choice, Q1 + "only discrete homeworks")
- **Why** The Armenian sheets in `discrete/solutions_opus_4_8_ARM/` are the reviewed, corrected
  versions; the English sheets still carry the content bugs fixed in the Armenian pass.
  Group theory and lectures are out of scope.
- **Alternatives rejected** Armenian + English with a toggle (needs the English fixes first,
  roughly doubles the work).
- **What would change this** A request for English pages; the page structure does not assume one
  language beyond `lang="hy"` and the UI strings.
