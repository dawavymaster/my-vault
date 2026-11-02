---
title: 25 Weapon pickup - decoded frames and honest timing evidence
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames
implementation_tested: false
---

# 25 Weapon pickup - decoded frames and honest timing evidence

## A closer look changes the diagnosis

The prior [Survival weapon study](22%20Survival%20fight%20-%20weapon%20pickup%20and%20causal%20continuity.md) used separated images. This follow-up inspected every decoded frame in the selected 37.4–38.2-second interval of [Survival for the Fittest](https://www.youtube.com/watch?v=51fcPUuLo4E): 24 images from 37.4 through 38.167 seconds. At 37.4–37.633 the weapon is on the ground while feet approach. The arm descends toward the hilt around 37.667–37.833. By approximately 37.867–38.0 the weapon lifts and turns with the arm. A changed view appears at 38.033. A visible reach and lift therefore exist between the earlier samples. The underlying attachment event remains unknown. See [dense receipt](../Records/dense017.json).

## Three clocks must stay separate

The downloaded file has presentation timestamps. The source editor had an animation timeline that is unavailable. An original reconstruction has its own timeline, rig scale, frame rate and gameplay constraints. Do not convert a decoded timestamp directly into a claimed source keyframe. A rendered image can include exposure over an interval, interpolation, compositing or duplicated frames. Conversely, two adjacent frames can differ because of a camera cut rather than a sudden joint movement.

For a new reconstruction, choose a local event clock with named stages: attention, approach, reach, grip, clearance, carry and recovery. Define the desired visible result for each stage. The transition to carry must keep the object continuous in world space. If the object changes parent or attachment, calculate the new local transform from the current world transform; do not silently reset it to a default offset. This is an implementation design requirement to verify in a diagnostic project, not a claim about how the reference was authored.

Rigid R6 makes reach design a whole-body problem. A straight block arm cannot solve every floor pickup from a standing root. Lower and pitch the torso, place the legs to create support, and choose a camera that shows the relationship between arm end and handle. Avoid using a hidden elbow to compensate. For a physical sword, a mesh prop is reasonable; the user's preference for nonmesh energy effects does not prohibit physical props. Model or place the grip consistently, then verify it in the exported animation rather than trusting the authoring viewport alone.

The object should remain owned by exactly one motion source during each stage. A floor constraint, hand-following transform and cinematic tween acting simultaneously can create twitching that looks like poor animation. Separate transform ownership from visual interpolation. Log the owner at each stage, and test cancellation while the prop is on the floor, during the reach, and after it is held. A cancelled scene should neither duplicate the prop nor leave an invisible collision object behind.

## Acceptance exercise

Review a side view and the intended camera. Check whether the hand visibly reaches the handle before the object rises, whether the object penetrates the floor during clearance, and whether the receiver or opponent keeps a coherent intention while the pickup occurs. Pause the view change and compare the prop's location relative to the hand on both sides. A new camera angle can conceal an inconsistency; it does not repair it.

Then review at normal speed without sound, followed by an audio-enabled pass when audio is available. The first pass tests whether the visual action is legible alone. The second checks whether the contact accent supports the visible moment. Do not infer either result from the current frame-by-frame study: no audio was reviewed here. Preserve uncertainty until actual previews exist.

## Compact Claude assignment

Use the source-time receipt to understand visible order, then author an original rigid R6 pickup in Eclipse with explicit floor-to-hand ownership. Provide a table of local reconstruction times, supporting foot, prop owner and intended screen-space result. Include early cancellation, interrupted export and changed playback rate as proposed checks. Do not label the original source as twitchy or teleporting from sparse samples. Compare the actual exported preview and report any untested boundary. Link the result to [prop ownership and effect hierarchy](19%20Narrator%20hands%20-%20prop%20ownership%20and%20effect%20hierarchy.md).
