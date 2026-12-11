# Animating one part of a group draws it again on top: the box numbers disappeared

**Symptom.** In draft 3 of the 100 prisoners video, after the boxes "flicked" open, the room's boxes had no numbers
(at 0:17 half of them, at 0:57 all of them). The same happened to the prisoners' numbers after their jumpsuits were
recoloured and to a slip's number when the paper turned red.

**Cause.** `self.play(box.body.animate.set_fill(...))` animates a submobject. `Scene.play` adds an animation's mobject to
the scene's top-level list if it is not already there, and a submobject never is, so the body is added again as a
separate mobject at the end of the list: it is drawn after (over) its own number, which stays drawn at the group's old
place in the order. With an opaque fill the number is simply gone.

**Fix.** Animate the whole group and do the change inside a method of the group: `Box.fill_body`, `Box.stroke_body`,
`Figure.fill_body`, `Slip.fill_paper` in `animations/scenes/_prisoners.py`, used as `box.animate.fill_body(RED, 0.55)`.
`.animate` on the parent keeps the submobjects in their order. Same for `Succession` inside `Box.flick`.

**How to catch it.** Grep a scene for `\.body\.animate`, `\[0\]\.animate` and similar before rendering; look at a frame
right after any recolouring step on the contact sheet. `Indicate` on a whole group is fine (it animates the parent),
but it floods a filled shape with the colour; `Circumscribe` is the cleaner highlight for a box.
