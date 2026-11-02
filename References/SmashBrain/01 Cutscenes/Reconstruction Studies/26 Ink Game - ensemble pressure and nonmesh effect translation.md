---
title: 26 Ink Game - ensemble pressure and nonmesh effect translation
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames
implementation_tested: false
---

# 26 Ink Game - ensemble pressure and nonmesh effect translation

## Source and inspected evidence

GibbsonTV's [Ink Game animation](https://www.youtube.com/watch?v=hCnsaahr2cc) credits Blender and Cycles, with additional simulation tools. That is creator-reported offline production, not proof of Roblox runtime performance. This session inspected twelve overview images and four sixteen-image regions. In 170–210 seconds, individualized contestant close-ups precede a timer, a blond runner, crowd movement and the doll. In 490–590, yellow and cyan raised platforms keep groups separated; close reactions alternate with wider confrontations. At 568.666667 a blue-lit figure carries branching light; 571.333333 shows bright arcs and sparks around the blond figure; 576.666667 returns to a wide platform view. Later samples show falling bodies. [Focus receipts](../Records/focus017.json) document the observed times; full-speed and audio review remain pending.

## Original scene grammar

The useful production problem is how to keep many characters intelligible while attention narrows to a contest between two. Establish a map of the space with distinct platform shapes or values. Assign a clear focal actor and a limited supporting group. Give each reaction a reason: someone recognizes a threat, someone commits, someone notices the consequence. Do not cut simply because a shot has lasted several seconds. Cut when the audience needs information from a different relationship.

For a SMASH cinematic, use temporary story roles rather than importing the film's game rules. An attacker, receiver and witness can produce the same attention structure without adopting elimination mechanics. Respect current owner-approved combat exceptions. A cinematic flourish must not silently change damage, immunity, hit windows or the duration of player control loss. The actual gameplay contract belongs in the move specification, separate from the presentation beat sheet.

Block the main motion using rigid R6 silhouettes. Design an exaggerated readiness pose, a committed action pose and a distinct recovery. Let the witness remain quieter. If everyone bends, swings and jumps at once, the audience loses the action leader. The environment can supply stable reference: a platform edge, a doorway or a contrasting floor region makes travel legible without adding a camera orbit. Frame a body with enough empty space to reveal the intended direction.

## Translate the look into a proposed Forge experiment

The visible lightning does not establish whether the source used meshes, curves, simulations or compositing. For an original Roblox implementation, test a nonmesh spatial design: a small set of directed Beam paths for the principal arc, short-lived particles for sparks, and a restrained surrounding glow. These are proposed components, not a reconstruction of the source's internal setup. Keep physical weapons separate from energy layers. A broad flash should punctuate a readable body pose, not erase the only frame that explains contact.

Make one layer responsible for origin, one for travel and one for consequence. Bind their timing to named events rather than starting every layer together. The primary path should remain visible against both bright and dark backgrounds. The spark layer must not create more apparent contact points than the action actually has. Test close, medium and wide cameras, plus an intentionally low-effects version. If the reduced version changes the perceived direction, the hierarchy needs redesign.

Optimization begins with a measured scene. Capture a baseline with actors and camera only, then add one effect layer at a time under the same conditions. Record device, resolution, graphics setting and the timing metric used. Avoid declaring that nonmesh is automatically cheap: transparent coverage and large numbers of particles can still be expensive. This session did not run a Roblox performance test and supplies no budget guarantee.

## Compact Claude assignment

Retrieve this study, the current owner rules and [trajectory geography and nonmesh smoke](17%20Military%20trailer%20-%20trajectory%20geography%20and%20nonmesh%20smoke.md). Make an original three-role scene with an attention map, R6 support ledger and explicit gameplay/presentation separation. Author the body and camera in Eclipse; prototype the effect in Forge. Deliver plain-body, reduced-effect and full-effect previews from the same camera. List what each layer communicates, which source images informed the choices, and which checks have actually run. Do not claim offline-film lighting or simulation cost transfers directly to Roblox.
