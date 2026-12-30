# A picture that follows the clock freezes during `wait()` unless its updater takes `dt`

**Symptom.** In the first draft of the short «Երկու փամփուշտ» the burned-in captions stood still or were missing while nothing else moved: no caption
at all from second 1 to 3, and from 81 to 85 only the first word was bright. In every `play()` they ran correctly.

**Cause.** For a `wait()` Manim renders one single frame and repeats it, unless some mobject has a *time-based* updater, that is a function with a second
argument called `dt` (`Mobject.has_time_based_updater`). `mob.add_updater(lambda m: ...)` that reads `scene.renderer.time` does not count.

**Fix.** `def _draw(self, _, dt)` for the captions (`scenes/_short.py`), even though `dt` is not used. All waits of such a scene are then drawn frame by
frame: 86.7 s at 540x960 and 30 fps took 53 s instead of 47 s on the render machine.

**Consequences.** The layout check and the length are right in both cases, so no tool reports it. Look at one frame per second of the first draft, not only
at the settled frame of each beat.

**Second trap of the same day.** A new folder in the bucket for the render machine needs `env.tar.gz` and `bin/*.sh` before the machine starts
(`animations/cloud/bench/README.md` has the commands). Without them the start script stops, and the machine runs without ever getting ready;
`gcloud compute instances reset` starts it again after the upload.
