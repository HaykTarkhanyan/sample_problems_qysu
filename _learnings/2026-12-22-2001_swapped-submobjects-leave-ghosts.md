# Submobjects swapped during an animation leave their old picture on the screen

**Symptom** In the first demo of `scenes/_la3d.py` every moving plane was drawn twice, at its new place and where it was when
the animation started. Live numbers showed two values on top of each other.

**Cause** At the start of an animation manim flattens the families of all moving mobjects into one list and draws that list
until the animation ends (`Scene.get_moving_and_static_mobjects` returns `all_moving_mobject_families`). A group that
removes its submobjects and adds new ones in an updater is drawn with both: the old ones from the list, the new ones through
the group.

**Fix** Keep the same submobjects for good and change only their points and styles (`Pool` in `_la3d.py`). Filling the pool
with bare arrays instead of freshly built `VMobject`s also made a frame 5 times faster (98.7 to 18.1 ms), with a
pixel-identical picture (ffmpeg `psnr`: inf).

**Related** `run_time` leftovers such as 3.2 - 2.4 = 0.8000000000000003 give one frame too many, a hitch where a camera move
is split over several plays. `whole_frames()` in `_la3d.py` rounds every run time to whole frames.
