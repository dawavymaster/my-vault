---
title: "Plan support before moving the root"
date: 2026-10-17
tags: [animation, r6, footwork, contact, root-motion, claude]
status: researched-guidance
implementation: false
---

# Plan support before moving the root

## A foot needs a defined promise

The phrase "keep the feet planted" is incomplete. Specify which part of the leg's bottom surface touches what, for which interval, and whether that contact permits rotation or translation. A flat plant, a pivot around a corner, a sliding stop, and an airborne leg make different promises. An intentional skid is not automatically a defect; an unexplained skid during a supposedly stationary support is.

The project already has a [contact ledger](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md). For classic R6, adapt it to rigid legs rather than assuming articulated ankles. Roblox identifies HumanoidRootPart as the principal part driving the Humanoid's world movement, but the real implementation can also apply authored body offsets. Inventory both so that travel is not applied twice. [Humanoid root documentation](https://create.roblox.com/docs/reference/engine/classes/Humanoid/HipHeight).

## Draft the contact ledger first

For an original short stepping punch, use a ledger with these fields: start and end seconds, left contact state, right contact state, intended root travel, torso direction, visible action, and handoff condition. A proposed sequence is right-leg support while the left leg travels; left touchdown; transfer toward the left; strike; release of the rear contact if rotation needs it; then recovery. These are semantic events, not mandated durations. Fit them to the chosen character and approved move timing.

Add a world marker at each intended contact. If the platform moves, track the marker in that platform's local space and transform it into world space for display. Comparing only world coordinates would incorrectly label a foot carried by a moving surface as sliding. Conversely, parenting every marker to the character root makes actual sliding disappear from the measurement. The coordinate frame is part of the evidence.

For each leg, choose two or three points on the bottom face, not the part center. A center can remain stable while the bottom corner cuts into the floor. Name these witnesses consistently, such as front-inner, rear-inner, and outer. During a flat plant, inspect their height and horizontal movement. During a pivot, expect movement of most points while the declared pivot region stays near its intended support. During a deliberate skid, compare to the authored sliding path rather than demanding zero movement.

## Coordinate the torso with rigid legs

The root path is a design variable. If moving it forward makes the support leg stretch, shorten the travel, rotate the body around a valid contact, move the next step earlier, or release the old support. Do not begin by adding dense keys. Extra keys reproduce the impossible demand more precisely without making it physically coherent.

A double-support pose can be particularly restrictive. With both leg bottoms locked and rigid lengths, the torso cannot perform an arbitrary bob, lean, twist, and translation simultaneously. Keep the supported interval short when the action needs large body travel. Distinguish visual body compression from literal knee bending. A torso tilt with a stance change can suggest loading; a deeply lowered torso connected to unchanged straight legs may create visible hip separation or floor penetration.

Contact quality has three levels: numerical agreement of selected points, plausible transfer of weight through the visible body, and clear intention at the final camera. Passing the first does not imply the other two. A statue with perfectly fixed feet can still deliver a weak punch. A successful anime exaggeration may depart from literal biomechanics while retaining an intelligible support change.

## Measurement without invented pass results

Define tolerances in scene units and in the intended shot. A hypothetical 0.01-stud drift threshold is not a universal production standard: its visibility depends on character size, camera scale, duration, and surface contrast. Set the threshold before comparing candidates, record the worst interval, and include a ground-grid capture. Evaluate intermediate times around touchdown and release, not just authored keyframes. Record floor penetration separately from horizontal drift.

**Prompt:** "Before moving the root, produce a contact ledger and support witnesses for this exact R6 rig. Explain the contact frame and whether each interval is flat support, pivot, slide, swing, or flight. Revise an impossible root path instead of silently extending legs. Return the worst observed contact interval and an equivalent camera view."

**Negative prompt:** "Do not lock both legs throughout a traveling action; do not parent the measurement frame to the moving root; do not measure the leg center as a sole contact; do not treat artistic intent as a measured fact."

In SMASH, contact polish must preserve approved locomotion and the G-only rule for stun, knockdown, anchoring, dragging, and other control denial. A prettier foot plant does not authorize freezing a real opponent. These procedures remain proposed until exercised on the actual exported and runtime rig.

Related: [Mechanics index](INDEX.md) · [Rigid R6 constraints](01%20Classic%20R6%20is%20a%20rigid%20silhouette%20system.md) · [Frame and timing diagnosis](06%20Use%20time-based%20rhythm%20without%20smoothing%20away%20impact.md) · [Contact witness study](../../Cinematic%20Atlas/Support%20and%20contact%20lab/Contact%20witnesses%20belong%20on%20surfaces%20rather%20than%20object%20centers.md)
