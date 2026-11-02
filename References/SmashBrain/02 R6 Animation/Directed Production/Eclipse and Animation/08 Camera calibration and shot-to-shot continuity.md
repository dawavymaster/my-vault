---
title: "Camera calibration and shot-to-shot continuity"
tags: [research, eclipse, animation, r6, directed-production]
date: 2026-10-19
status: researched-guidance
---

# Camera calibration and shot-to-shot continuity

Related: [Animation index](INDEX.md) · [Directed production](../../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md) · [Existing plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Calibrate framing, not just a numeric lens

A camera's vertical FOV, aspect ratio, position and look direction jointly determine the image. Copying a Blender lens value in millimeters into a Roblox FOV field does not preserve framing. The tested companion derives vertical FOV from Blender's camera frame and rejects lens shift and orthographic projection. See the [measured report](03%20Measured%20Blender%20bridge%20checks%20and%20limits.md) before choosing extreme settings.

Use a calibration stage with a centered vertical marker, two side markers and a floor grid. Record the render aspect ratio and pixel aspect alongside the camera. Compare where markers fall on the image, not only the reported FOV. A matched center with mismatched edges suggests a projection or aspect issue. A matching field of view with shifted framing suggests position, orientation or target-space differences.

For a future exchange, use ordinary interior FOV values first, such as 35 or 70 degrees, which passed the isolated calculation test. These are calibration values rather than artistic recommendations for every shot. A close camera with a wide angle can distort rigid limbs dramatically. That may be intentional for an impact, but an unplanned switch can make a character seem to change proportions between shots.

## Give each camera move a verb

Reveal the threat, accompany the jump, discover the target, wait for the reaction, or inspect the consequence. A continuous orbit is not automatically cinematic. If the orbit crosses the action axis while a punch travels, the attack may appear to reverse direction. Establish the geography again when the viewpoint changes significantly.

A camera following the head inherits head motion. If the animator deliberately snaps the head toward a threat, the camera may also snap unless the tracking relationship is designed to absorb or ignore it. Use a stable world or torso-related target when the shot calls for steadiness, and a motivated shift when the audience should notice a new subject. Do not stack an authored camera with an unrelated follow script.

## A cut has continuity obligations

Record the outgoing pose, facing, support foot, prop position, dominant light and motion direction. The incoming shot can change scale and angle while preserving enough of those facts for the audience to connect the action. If it intentionally hides time, show a resulting state that makes the jump understandable. If it depicts the same moment, a hand should not change grip or an effect change origin without explanation.

The widest shot should establish useful space; the closest shot should reveal useful information. A wide shot that shows only empty ground may waste time, while an extreme close-up that hides the contact can weaken the action. Judge each framing choice against its job. Use the [shot contract](../../../01%20Cutscenes/Directed%20Production/Direction%20and%20Trailers/02%20Shot%20contracts%20and%20continuity%20ledgers.md) to keep these decisions explicit.

## Return control cleanly

For future runtime implementation, define the starting camera owner, cinematic owner and restoration conditions. Completion, interruption, character removal and replay may take different paths through the code but should return the player to a valid view. Research and storyboard work cannot prove those paths. Keep camera beauty review separate from runtime ownership verification; both are necessary for a delivered interactive cutscene.

## Tested parent-transform caveat

The [receiver experiment](03%20Measured%20Blender%20bridge%20checks%20and%20limits.md) preserved its static-parent camera but failed world-space parity when the parent animated independently. Use a simple output camera for the first transfer witness. Treat camera rig controls and the final exported camera as distinct roles; compare evaluated world framing at matched times before accepting a bake or transfer.
