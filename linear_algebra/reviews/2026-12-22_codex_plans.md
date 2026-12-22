# Codex review of the two plans, 2026-12-22

`gpt-6.2-sol`, effort xhigh, read-only, one run (105 124 tokens, 5% of the 5-hour window). "Lines" are lines of the plan
outline of that day; the briefs in `skew_lines/` and `elimination/` already contain the fixes.

## What was done with each finding (every number recomputed with sympy, 0 failures)

- **Applied in the briefs:** F1, F2, F3, F4, F5, F6, F7, F8, F9, F10, F17 (F17: the second problem book's title is still
  needed for the credit line).
- **Already solved by `animations/scenes/_la3d.py` when the report came:** F11 (planes are cut along each other and painted
  back to front, 1440 test rays in order), F12 (glyphs copied, no LaTeX per frame), F13 (a deliberate overlap and an
  off-screen label in a 3D scene were both reported, a free label was not).
- **F14:** silent cloud drafts pack the draft clips as `media/narration/<key>/`; written into the agents' instructions.
- **F15:** `gce_render.sh` takes `quality=h` (1080p60).
- **F16, partly:** the shared base stays (it was finished and small); the Armenian scripts get their own Codex review before
  the scenes are built.
- **F18:** the three claims were removed from the plan.

---

### F1 · critical · Video 1, lines 25–28

The top view gives a lower bound. The proof assumes that bound is attained when it calls \(MN\) the shortest segment. Horizontality alone is insufficient. The connector in line 22 is also horizontal and has length \(3\).

**Evidence.** Every connector has length at least that of its shadow, and every connector between the two shadow lines has length at least \(3/\sqrt2\). Taking \(N=C=(0,-1,-4)\) and \(M=A-\tfrac52(1,1,2)=(-\tfrac32,\tfrac12,-4)\) gives \(N-M=(\tfrac32,-\tfrac32,0)\), which attains both bounds. Mikaelian’s PDF p. 435 has a typo in the intermediate expression \(1+3t\). The parametrization above it, the simplified expression \(6r-2t-5\), and the answer on p. 436 use \(1+2t\).

**Fix.** Use this order. “Every connector is at least as long as its shadow. The shadows are at least \(3/\sqrt2\) apart. Can we reach that bound?” Start at \(C\), find the point on line 1 with \(z=-4\), then show that its shadow is the perpendicular foot. Only then label \(MN\) the shortest connector. For line 25, show the right triangle formed when one endpoint slides to the perpendicular foot with the other endpoint fixed. That proves why a minimum must be perpendicular to each line.

### F2 · critical · Video 2, lines 35–41

The hinge picture alone cannot justify elimination. It shows that old solutions survive, but the viewer also needs a reason that new solutions cannot appear. A row addition can also translate a plane, leave it in place, or end with an equation that defines no plane.

**Evidence.** With \(R_j\) kept fixed, \(R_i\gets R_i+cR_j\) is undone by subtracting \(cR_j\) from the updated row. For example, adding \(c(x=0)\) to \(x=1\) gives \((1+c)x=1\), a sliding plane for \(c\ne-1\). The hinge exists when the two plane normals are nonparallel. Mikaelian gives the reversibility proof on pp. 52–54.

**Fix.** At the first 2D operation, say “Keep the first equation. Add the same multiple of both sides of that equation to the second. We can undo the step by subtracting that multiple, so exactly the same points solve both systems.” Carry that sentence into 3D. At line 39, specify **nonzero** scaling and animate a swap as an exchange of row positions while the geometry stays fixed. At line 41, draw both arrows from the **old** rows. The slip is that the two new rows are identical and the original pair cannot be recovered. The sequential version has a different second row, \(R_1^{\rm old}+2R_2^{\rm old}\).

### F3 · critical · Video 1, lines 21–22 and 26, and shared lines 10–11

The proposed hook relies on orthographic projections. The repository’s normal 3D camera uses perspective, so simply setting a front or top camera angle does not produce the claimed picture. A single oblique image also cannot establish that the infinite lines are skew.

**Evidence.** Looking from \(-y\), orthographic projection sends both marked points to \((x,z)=(3,5)\). With the repository’s perspective formula at focal distance \(20\), those same unscaled points project to \((2.4,4)\) and approximately \((2.73,4.55)\). The top-view parallelism is likewise a claim about \((x,y)\) shadows. [3D notes, lines 17–26](../../_knowledge/manim_3d_notes.md:17)

**Fix.** Make the proof views explicit orthographic projections onto \(xz\) and \(xy\), with equal axis scales and the dropped coordinate identified. Use the camera turn to separate the **two marked points** that shared a front shadow. Then show why the **lines** are skew. Distinct top shadows rule out a common point, and \((1,1,2)\) and \((2,2,6)\) are not proportional. Keep both front markers and the shortest connector inside the drawing window. They require \(\ell_1\) parameters \(2\) and \(-5/2\), and \(\ell_2\) parameter \(3/2\), all beyond at least one of the given point pairs.

### F4 · critical · Video 1, lines 29–30

“Look along any direction” drops the conditions for getting two parallel line shadows. The general distance formula also appears without an argument that its lower bound can be reached.

**Evidence.** Looking along \(d_1\) collapses line 1 to a point. Nonparallel lines that meet give coincident shadows when viewed along a direction in their direction plane that collapses neither line. For parallel lines, \(d_1\times d_2=0\) and the displayed quotient is undefined.

**Fix.** Say “For two skew lines, choose a nonzero viewing direction in the plane of \(d_1,d_2\) that is parallel to neither direction. The orthographic shadows are distinct parallel lines.” Then justify the general formula in one step. Put \(n=d_1\times d_2\). The component of \(AC\) along \(n\) is shared by every connector. The rest lies in the plane spanned by \(d_1,d_2\), so sliding the two endpoints cancels it. The remaining length is \(|AC\cdot n|/\|n\|\). For nonparallel lines, zero gives a zero-length connector, hence an intersection. State the parallel case separately if it appears.

### F5 · critical · Video 2, lines 42–43 and 62

These two examples need distinct visual rules. In Example 5.12 the last plane translates and eventually leaves the viewing box. In Example 5.13 the two coincident planes remain coincident throughout the last sweep until the updated row becomes a tautology. A fade or a vanished patch alone cannot convey either conclusion.

**Evidence.** On PDF p. 55, the preceding replacements give the fixed plane \(3y-3z=0\). In 5.12 the moving equation is \(3(1-c)(y-z)=1\). At \(c=0,\ 0.9,\ 0.99\) its distances from the origin are approximately \(0.24,\ 2.36,\ 23.57\). For example, in a box with \(y,z\in[-4,4]\) it leaves the box for \(c>23/24\), before \(c=1\). In 5.13 the moving equation is \(3(1-c)(y-z)=0\). For every \(c\ne1\) its plane is still \(y=z\).

**Fix.** Show the examples side by side from their last pair of rows. For 5.12, keep a fixed distance readout after the patch exits and label it «Հարթությունը տեսադաշտից դուրս է։» At \(c=1\), replace that readout with \(0=1\) and «Այս հավասարումը ոչ մի կետ չի բավարարում։» For 5.13, hold the coincident outline until \(c=1\), then retire the duplicate row badge and show \(0=0\) with «Այս հավասարմանը բավարարում է տարածության յուրաքանչյուր կետ։» Keep the two remaining constraints and their intersection visible. Show \(z=y=a,\ x=1-a,\ a\in\mathbb R\) so the viewer sees why the line accounts for all solutions.

### F6 · major · Video 2, line 44

“Twelve turns” is underspecified, and the worked task can be solved by substitution without using the lesson.

**Evidence.** Four pivots with at most one addition into each of the other three rows per pivot give a bound of \(4\cdot3=12\) row additions under that Gauss–Jordan schedule. Forward elimination below pivots uses at most \(3+2+1=6\). An arbitrary sequence can add and undo operations indefinitely. Four equations also do not specify the ambient dimension or whether an addition is a geometric turn. Mikaelian introduces pivot clearing explicitly on pp. 70–72.

**Fix.** Keep the worked system and ask “What multiple of the first equation should we add to the second to make the second line horizontal?” Show \(R_2\gets R_2-2R_1\), obtain \(3y=6\), and complete the solution \((3,2)\). Replace the closing question with “The fixed plane is \(x+y+z=2\). What multiple of its equation should we add to \(x+z=1\) so that the new second plane passes through the origin?” The production answer is \(-\tfrac12\). Leave it off screen and out of the narration.

### F7 · major · Video 2, lines 36–38

Line 36 gives away the answer to line 37. “Both lines move” is also easy to reject as soon as the screen identifies \(R_2\) as the only updated row. The plan omits the required pause.

**Fix.** Show the starting lines and identify \(R_2\) as the one being changed. Before showing any motion, offer three pictured choices: it shifts parallel to itself, it pivots about its original \(y\)-intercept \((0,1)\), or it pivots about the common point \((2,3)\). Hold the choices for five seconds after reading them. Then reveal \((c-1)x+(c+1)y=1+5c\) and show why \((2,3)\) satisfies it throughout. At \(c=1\), display \(2y=6\) before simplifying to \(y=3\).

### F8 · major · Video 1, lines 23–24

The plan leaves the three options unspecified. It also calls for both ends to slide from \(AC\), although the winning endpoint on line 2 is \(C\) itself. A straight interpolation from \(AC\) to \(MN\) holds \(C\) fixed.

**Evidence.** The connector between the apparent front-crossing points has length \(3\). If a student fixes \(A\) and projects it onto line 2, the foot is \(K=(20/11,9/11,16/11)\). This gives length \(\sqrt{62/11}\), but \(AK\cdot d_1=-5/11\). The correct connector has length \(3/\sqrt2\). Along the slide with \(C\) fixed, the squared length is \(9/2+6(t+5/2)^2\).

**Fix.** Offer the front-crossing connector, \(AK\), and \(MN\) as three labelled choices. Hide their lengths until after the pause. For the countdown, show \(C\) fixed and slide the point on line 1 from \(t=0\) to \(t=-5/2\). Start at \(\sqrt{42}\approx6{,}48\) and end at \(3/\sqrt2\approx2{,}12\).

### F9 · major · Video 2, lines 33, 35 and 40

“Five turns, each about its own hinge” gives the scriptwriter no reproducible sequence and implies that the hinge changes every time. The disappearance of two coefficients in one move is a chance to simplify the example for beginners.

**Evidence.** PDF p. 55 starts Example 5.11 with \(y+z=1,\ 2x-y+z=9,\ x-y-z=2\). The first and third rows already have opposite \(y,z\) coefficients. Two successive replacements using the same pair of planes can reuse their intersection line.

**Fix.** Specify four turns using the original row order:

1. \(R_3\gets R_3+R_1\) gives \(x=3\).
2. \(R_2\gets R_2-2R_3\) gives \(-y+z=3\).
3. \(R_2\gets R_2-R_1\) gives \(-2y=2\). Scale to \(y=-1\).
4. \(R_1\gets R_1-R_2\) gives \(z=2\).

Turns 3 and 4 reuse the line \(y=-1,\ z=2\). Keep its highlight in place between the turns. Describe the lecture scope as “the geometry of elementary row operations, §§5.1–5.2.” The ending can point ahead to Gauss–Jordan in §7.2 without taking on the full algorithm.

### F10 · major · Video 1, lines 18 and 31

The heading implies coverage of all of E.2.13, though the video covers its distance question. Problem 91 as written can become a formula substitution that skips the animation’s main insight.

**Evidence.** PDF p. 37 has three parts. For problem 91 on the supplied photo, the directions are \(u=(4,-3,1)\), \(v=(-2,9,2)\). A viewing direction is \(2u-v=(10,-15,0)\), and a common normal is \((-3,-2,6)\). Its length is \(7\), and its dot product with the base-point displacement \((-9,-5,2)\) is \(49\). For problem 92 the cross product is \((-3,4,12)\), its norm is \(13\), and the corresponding dot product is \(-169\).

**Fix.** Title the exercise “E.2.13(2), using the parametrizations from part (1).” In problem 91, ask the viewer to find a direction that produces parallel shadows, show the view along \((2,-3,0)\), and use the common normal to compute the gap \(49/7=7\). Leave problem 92 as the unanswered closing question. Keep \(13\) in the production notes.

### F11 · major · Video 2, lines 13, 40 and 62

A rotating rectangular patch does not stay clipped to a stationary box. One large translucent polygon also sorts as a single piece in Cairo, so a plane can appear to jump in front of another during a turn. A bright hinge can make the whole line look like the system’s solution.

**Fix.** Compute the plane–box intersection from the current equation at every rendered state. Clip a modest grid of depth-sorted faces to that intersection, keep one outline, and force a full depth sort during the sweep with `resort()`. Hold a camera angle that shows both active planes and the hinge. For the four-turn sequence in F9, a view from the direction \((4,-1,3)\) keeps the active planes away from edge-on throughout. Mark the hinge as common to **two** planes, and keep a distinct point marker where the ghosted third plane meets it. [3D notes, lines 46–77](../../_knowledge/manim_3d_notes.md:46), [`_ag3d.py`, lines 86–103 and 217–223](../../animations/scenes/_ag3d.py:217)

### F12 · major · Both videos, lines 12–13 and 50

The live-equation plan leaves open a known render failure. Rebuilding `MathTex` every frame made a three-second sweep take about 160 seconds in this repository. Camera moves can also make projected labels jump if they fade in during the move.

**Fix.** Drive the geometry and readouts from the same explicit parameter tracker. Use fixed equation glyphs with cached `CommaDecimal` numbers for the changing coefficients and right-hand side. Switch to exact static equations at the operation endpoints, especially \(0=0\) and \(0=1\). Fix readouts in the frame, re-register dynamic overlay families when they change, and finish fading in projection-following labels before moving the camera. Use explicit tracker animations for the cloud split renderer, whose skipped passes cannot reconstruct motion integrated through time-based updaters. [3D notes, lines 28–44 and 79–100](../../_knowledge/manim_3d_notes.md:28), [`split_render.py`, lines 20–26](../../animations/tools/split_render.py:20)

### F13 · major · Both videos, lines 50–52

The proposed base class has two integration traps. `NarratedScene.say()` starts a voice beat, while `AG3DScene.say()` shows a visual caption. The stock `AG3DScene` checks projected frame bounds, but the standard overlap checker expects JSON that `HouseScene` writes.

**Fix.** Keep the narrated `say`/`beat` API and expose the visual caption method under a distinct name, such as `show_caption`. Give the shared 3D base a layout-reporting path that checks projected screen coordinates and emits the expected JSON. Verify that one intentional overlap is reported before accepting a zero-findings run. Inspect the in-motion frames as well, since the standard skipped run checks settled states. [Narration API, lines 45–64](../../animations/scenes/narration.py:45), [3D caption implementation, lines 225–285](../../animations/scenes/_ag3d.py:225), [Layout checker, lines 88–109](../../animations/tools/non_essential/layout_check.py:88)

### F14 · major · Both videos, lines 52–55

A silent narrated scene still requires a manifest. The cloud runner reads scenes under `animations/scenes/` and receives committed `animations/` code plus a separate narration archive. It does not select `NARRATION_DRAFT` itself.

**Fix.** Use `linear_algebra/<topic>/` for the brief, script and number check. Put runnable scenes under `animations/scenes/` and Armenian beat JSON under `animations/narration/`. For each silent cloud run, generate the draft manifest and WAVs, and stage them in that run’s narration archive at `media/narration/<key>/`. Commit the scene and its shared dependencies before archiving. Use a fresh cloud output prefix for each revision, since the runner skips a scene whose MP4 already exists there. Render the voiced cut with its real manifest and review the Armenian `.srt` against that cut. [Draft narration, lines 1–11](../../animations/tools/non_essential/draft_narration.py:1), [Cloud instructions, lines 18–30](../../animations/cloud/README.md:18), [Cloud runner, lines 57–93](../../animations/cloud/gce_render.sh:57)

### F15 · major · Both videos, lines 10, 13, 54 and 59–60

The cloud runner currently hard-codes `--quality f` and collects files from `1080p30`. Selecting 60 fps in the scene plan alone will not produce or collect a 1080p60 deliverable. The render count and card-charge assurance are also unsupported by a timed 3D sample or verified billing state.

**Fix.** Use the supported 1080p30 cloud path for the first hero shots. If motion review shows a meaningful gain at 60 fps, make quality selectable through rendering, checks and output collection before scheduling the full cuts. Budget from the measured VM time of a representative 3D shot and count the hero shots, silent drafts, polish passes and voiced finals explicitly. Replace the billing assurance with “Confirm available trial credit and billing status before launch. Estimate voice separately from the approved narration length and any retakes.” [Cloud runner, lines 85–97](../../animations/cloud/gce_render.sh:85), [Cloud timing and cost, lines 58–61](../../animations/cloud/README.md:58), [Narration costs, lines 39–58](../../animations/README.md:39)

### F16 · major · Both videos, lines 10 and 48–55

The production order calls for a full shared base before the look tests and assigns the script, implementation and validation to the same pass. The repository records rework from asking the scriptwriter to deliver a full implementation plan. Reviewing these two outlines also leaves the actual Armenian script unreviewed.

**Fix.** Write a short brief and exact number check for each video, then stage the two hero shots with the existing 3D helpers. Use the shots to decide what the shared base needs. Have the script pass deliver Armenian narration and the corresponding on-screen actions, then independently review that script before full implementation. In the implementation pass, check literal phrase anchors and Armenian lint, then watch each voiced cut for timing and subtitle legibility. [Standalone workflow, lines 15–25](../../standalone_videos/README.md:15), [Video brief, lines 14–15 and 29–39](../../animations/tools/non_essential/codex_video_brief.md:14)

### F17 · minor · Video 1, lines 15, 30–31

The end-card credit misses the second problem book. Also, the determinant in the supplied photo of problem 87 appears to start with \(x-x_2\) and shows no explicit \(=0\). Copying it literally would leave the criterion incomplete.

**Fix.** If the determinant appears, write its first row as \((x_2-x_1,\ y_2-y_1,\ z_2-z_1)\), followed by the two direction rows, and set the determinant equal to zero. Credit Mikaelian for E.2.13 and the second problem book for problems 87, 91 and 92 if all three are used. The photo establishes printed p. 45. The title page would settle the author and title for the Armenian credit. [Problem book photo](../../_claude_inbox/2026-12-20-2320_analytic_geometry_lines_in_space.jpg)

### F18 · minor · Shared plan, lines 16, 49 and 61

The page 79 correction is outside the supplied review range. The model-usage ratio and account status are operational snapshots with no supporting logs or timestamped measurements in the supplied material.

**Fix.** Remove the three claims from the video plan. The page 79 image and a fresh computation would settle the proposed erratum. Comparable usage logs and a fresh quota check would settle the production claims if they are needed for scheduling.