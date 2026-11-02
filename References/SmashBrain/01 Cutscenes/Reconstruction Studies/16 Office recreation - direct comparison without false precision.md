---
title: Office recreation - direct comparison without false precision
date: 2026-10-26
tags: [cutscenes, direction, reference-study, original-production-guidance]
evidence: sampled-frames
implementation_tested: false
---

# Office recreation - direct comparison without false precision

## Evidence and narrow observation

Barrier Four's [Office parkour recreation](https://www.youtube.com/watch?v=fFEHAf36lyc) places live-action reference in a small inset beside its Roblox recreation. The creator describes animating the scene in Roblox. This session inspected twelve overview images and sixteen decoded samples from 9.0–13.5 seconds. It did not continuously watch the performance or review audio. The inset supports direct comparison, but its small size cannot establish pixel-perfect matches, lens parameters or exact joint rotations. The visible articulated hands also do not establish a rigid R6 production rig.

At 9.0–10.5, three figures occupy a vehicle roof: the left figure is lower, while the middle and right figures look toward the space below. At 10.8 the framing moves closer. The left figure enters the foreground at 11.1–11.7. By 12.3 the black-shirted figure dominates the image; his head faces downward and to the side. At 13.2 his body is partially cropped, followed by a fence/sign view at 13.5. The reference inset retains corresponding action, rather than merely presenting the same costume. These are observed samples, not inferred shot-boundary timestamps.

## Production adaptation: compare decisions, then coordinates

Use a comparison sheet with five rows: information revealed, primary actor, supporting actor, destination of attention, and support surface. Match those before trying to match every edge. Here the roof establishes height and the downward looks establish a destination. A closer face becomes useful after the audience understands that destination. Reversing that order would make an anxious expression readable but leave its cause unclear.

For an R6 recreation, record head center, shoulder line, torso angle, visible foot centers, roof edge and intended look point in normalized image coordinates. Those are image observations. Store world positions separately as reconstruction choices. A single rendered frame does not reveal a unique three-dimensional scene: focal length, camera distance and model proportions can produce similar silhouettes. Do not label the chosen camera solution as the recovered original camera.

Build the roof, the destination and three rigid block rigs in a plain diagnostic scene. Preserve six rigid body segments; do not insert elbows or knees to chase the articulated reference. Lower the left character through root height, torso pitch and whole-leg placement while retaining plausible support. If the reference pose cannot fit the rigid anatomy cleanly, change the pose and camera together. The acceptance criterion is understandable attention and weight, not a hidden deformation that only works in one screenshot.

Keep each actor's intention distinct. One can assess the gap, another can prepare to move, and the third can watch. Do not key all three heads and torsos on identical beats. Their differences make the ensemble readable. Secondary reactions should remain subordinate to the current leader, so the viewer does not have to choose between three equally forceful motions. A short stillness can provide anticipation if the next change has a clear destination.

## Authoring exercise

In Eclipse, block a short roof-to-destination sequence using only actor roots, rigid limbs, heads and camera. First show a wide configuration that establishes the gap. Next isolate the actor making the decision. Then show the target or landing area. Finish with a reaction that confirms whether the attempt worked. These are original exercise beats, not a claim about the source's entire narrative or timing.

Create two versions with the same poses. In the first, start the camera close. In the second, establish geography first. Ask a reviewer to identify where each actor stands, what they are considering and where the action will travel. Record the answer rather than awarding yourself a numerical similarity score without a rubric. If geography is unclear, repair framing or sequencing before adding facial changes, particles or camera shake.

Compare frame samples at matching semantic moments, such as decision, departure and reaction. Do not use a single constant offset unless the two edits demonstrably share timing. Annotate uncertainty when an inset frame is too small. A reference sheet should expose what remains unknown, not turn guesses into exact measurements.

## Failure checks and compact Claude brief

Reject feet drifting across the roof during a held weight-bearing pose, a look point that jumps across the action axis, and a close-up that crops away the only useful reaction. Check motion at normal speed, then inspect problem intervals. A contact sheet can reveal staging errors but cannot certify smooth motion, deliberate pauses or absence of twitching. Run the plain-body version before effects and preserve the approved locomotion assets outside this isolated exercise.

Claude brief: Read this study and inspect the paired source images. State the actor intentions and support surfaces. Produce a rigid R6 blocking pass with semantic comparison frames, an explicit camera solution and an uncertainty list. Report normal-speed review separately from sampled inspection. Do not claim exact recovery of the original scene or modify the live game's movement to imitate the reference.

[Local source](../Media/Creator%20Showcases%202026-10-26/fFEHAf36lyc.mp4) · [Detailed samples](../Study%20Frames/Session016/fFEHAf36lyc-detail.jpg) · [Timestamp receipts](../Records/details016.json) · [Evidence reconstruction method](01%20Evidence-based%20scene%20reconstruction.md) · [Decoded timestamp discipline](14%20Decoded%20timestamps%20and%20reconstruction%20data.md).
