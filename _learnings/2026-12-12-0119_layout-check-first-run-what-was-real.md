# The layout check's first run on a finished video: 189 findings, 6 real, and what the false ones look like

`tools/non_essential/layout_check.py` (DECISIONS #46) on the 100 prisoners video after five drafts and two owner
reviews: 189 findings at 45 moments, 242 s on the laptop without rendering.

**The 6 real ones**, all missed by eye on contact sheets of every draft (fixed in draft 6, owner: "keep them, verify"):
coins drawn above the prisoners' heads covering the numbers of the row above (90 at once), a red number touching a
ring of boxes, arrow tips ending on box numbers, a label across a y axis, a slip on a ring arrow, a label running into
a circle. Typical cause: a position typed as coordinates (`move_to([x, y, 0])`) or centred on an object instead of
placed next to it.

**The intended ones**, and how to silence each kind so the next run lists only new problems:
- a prop that always sits on its object (a slip on its box): `layout_ok = True` on the helper class;
- something that appears on top of another and then moves away (the walking prisoner over token 1):
  `self.allow_overlap(walker, beat=True)`;
- marks drawn on purpose across other objects (strike-through lines, crosses on arrows, ticks on a ring):
  `allow_overlap(mark)`;
- crowding that is part of the picture (60 or 100 tiny boxes on a ring, numbers touching neighbours' lids):
  `allow_overlap(*boxes, beat=True)`; the numbers are unreadable at that size anyway.

**Reading the output.** Grouped by moment it was 45 frames on 2 sheets instead of 189 frames on 7: one frame per
play, every text involved outlined in red and the other object in orange. Judge each from its frame. "The rule fired"
says only that two outlines meet, not that the viewer sees a problem.
