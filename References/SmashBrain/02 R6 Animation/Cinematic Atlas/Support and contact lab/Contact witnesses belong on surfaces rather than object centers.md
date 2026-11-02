---
title: "Contact witnesses belong on surfaces rather than object centers"
tags: [research, animation, cinematography, contact, ai]
date: 2026-10-16
implementation_tested: false
offline_experiment: true
---

# Contact witnesses belong on surfaces rather than object centers

The second revision put the hand center at the target's front plane. Its endpoint error was effectively zero, but the hand was a sphere with radius 0.1. Half of that sphere therefore extended through the plane. This is a concrete example of a technically correct measurement answering the wrong question. The desired event was surface contact, while the test measured center coincidence.

The final revision keeps the orange box's front plane at x = 1.0 and places the hand center at x = 0.9 at the contact pose. The rightmost point of the spherical hand is then at x = 1.0. The contact check measures that point against the authored witness. The center remains approximately one radius away. This is a simple analytic sphere-to-plane construction; it is not a general mesh collision detector or a physical contact solver.

The distinction becomes especially important for props. A sword's origin may sit near the grip while its active edge is far away. A large glove may have a wrist control behind the visible knuckles. A staff held at an angle needs a meaningful point or segment on its surface, not whichever transform is easiest to query. A generator should state which surface feature represents the intended interaction and how that feature is computed from the animated object.

The camera also affected the diagnosis. The initial oblique view let the orange box hide much of the hand near contact. The final diagnostic camera moves to a more direct side relationship so the approach is easier to inspect. Both foot-placement variants use this same final camera. The camera revision is a visibility correction, not evidence that the animation became physically better. It is explicitly recorded alongside the geometry correction so a later reviewer can reconstruct why the images changed.

For a moving receiver, attach the witness to that receiver's local frame and transform it into world space each evaluation. Record the intended normal or approach direction if it matters. A contact point alone does not indicate whether the hand is on the correct side of a surface. A broad palm contact may require multiple landmarks or an orientation check. Those extensions remain proposed here; the stationary box and spherical hand only test a single, easy-to-verify relation.

An AI-generated effect should inherit this contact definition rather than invent another one. The flash origin, debris direction and camera emphasis should refer to the same authored event that the animation review accepts. That coordination does not make the visual witness authoritative for damage. A multiplayer game still needs its own validated gameplay event, and the visual effect must respond to that event's accepted outcome. This lab contains no damage logic or network state.

The recommended prompt is precise: identify the visible contacting surface, show the witness in the unlit diagnostic, report center distance separately, and inspect for penetration before effects are added. If a contact cannot be made without intersecting the partner, report it and revise the pose or spacing. The failed center-coincidence revision remains in the artifact bundle as a reminder that a small numeric error can coexist with an obvious production error.

## Evidence and related work

- [Final experiment](Artifacts/experiment.json) · [Fresh-process checks](Artifacts/verification.json) · [Preview scope](Artifacts/package.json)
- [Planted rig](Artifacts/planted.blend) · [Following control](Artifacts/following.blend) · [Original preview](Artifacts/planted-preview.mp4)
- [Comparison one](Artifacts/comparison-1.jpg) · [Comparison two](Artifacts/comparison-2.jpg)
- [Two-actor contact as a shared spatial solve](../../Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md)
- [Prop release and handoff without a jump](../../Development%20Studies/Animation%20and%20rigging/Prop%20release%20and%20handoff%20without%20a%20jump.md)
- [Integer-frame agreement can hide a subframe bake mismatch](Integer-frame%20agreement%20can%20hide%20a%20subframe%20bake%20mismatch.md)
- [Support and contact index](INDEX.md)
