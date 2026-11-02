---
title: "Camera world transforms and parent motion"
date: 2026-10-25
tags: [smashbrain, engineering, eclipse, blender, camera, transforms]
review_state: pinned-source-reading-and-isolated-math-tests
runtime_tested: false
---

# Camera world transforms and parent motion

## Evidence and question

A camera matches on the first frame and drifts after its rig moves. The inspected Eclipse companion source samples an evaluated camera world matrix, applies its declared conversion, and transfers FOV separately. Its receiver uses restored world transforms. That describes a source contract, not the installed route's behavior. Sources: [transforms.py](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/transforms.py) and [receiver.py](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/receiver.py), commit `7a55be9f5cd29d6279c1fd65e05ae5777ee18c41`, reviewed 2026-10-25. Reuse the earlier version dossier; no installation or upgrade occurred.

## Original coordinate contract

State whether a packet contains camera-local, parent-local or world pose. State the world-axis conversion, units and camera-local forward/up convention separately. A change of world basis can multiply a pose differently from a conversion that changes both its world and local bases. The same-looking matrix formula is not universally correct. Record the meaning of each side before comparing numbers.

Parent animation must be evaluated at the sample time. Capturing a local camera transform while assuming its parent stays at the initial pose can match frame zero and fail every later frame. Constraints and drivers can add similar dependencies. Do not judge interchange from a start-frame screenshot or a single unparented camera fixture.

The original offline witness uses a camera convention of local negative Z forward and positive Y up. It models only proper rigid transforms. Its world-basis conversion retains that camera-local convention. It rejects reflected, scaled or sheared rotations instead of silently normalizing them into a plausible camera. This narrow rejection is intentional: unsupported data should not become a reassuring result.

Roblox's [CFrame reference](https://create.roblox.com/docs/reference/engine/datatypes/CFrame) identifies LookVector with the negative Z direction. This is a convention to record explicitly, not an instruction to apply the same axis correction twice across an already-converting bridge.

## Executed negative controls

The fixture uses asymmetric positions and a quarter-turned parent. Parent/local composition produces the independently expected world position `(9, 5, -2)`, and a reparenting calculation preserves that world result. A camera and landmark transformed consistently into a declared new world basis and units retain their normalized image coordinates in the pinhole model.

More importantly, a deliberately wrong basis-conjugation pair still round-trips to the original orientation while producing a large image-coordinate error. This demonstrates that a mutually consistent exporter and inverse can pass a round-trip check without preserving the intended camera image. A second negative control freezes a moving parent: it passes the initial frame and produces increasing framing error later. Exact numeric results are saved in the session's witness JSON.

These are genuine Python executions, not execution of the Eclipse code. No Blender scene, dependency graph, camera or Studio destination was opened. The tests establish the mathematical fixture and expose weak acceptance criteria; they do not certify the companion's implementation.

## Destination conformance exercise

For a later authorized transfer, use an animated parent, asymmetric camera offset, modest roll, a visible asymmetric subject and at least one moving world landmark. Record source and destination frame-rate basis, unit scale, packet revision and parent chain. Compare source and destination at start, an interior motion point and end, then watch the continuous motion. Include an off-axis landmark so incorrect basis handling cannot hide behind a centered subject.

If only the first frame matches, inspect sample-time evaluation and parent assumptions. If the whole sequence has a constant orientation offset, inspect conventions and mapping. If pose landmarks match but framing does not, isolate FOV and aspect rather than moving the camera to compensate. Corrections should target the first demonstrated failure and preserve the authored shot.

## Acceptance and prompt

Acceptance requires correct world-space motion, projected landmark agreement under matched lens conditions, meaningful negative controls, and destination playback. A round-trip score alone is insufficient. Keep Eclipse as the primary animation/camera tool and preserve the approved R6 body and locomotion. This is interchange research, not a reason to introduce a second editable master for every shot.

“Declare every camera frame and unit convention. Compare an animated-parent witness with asymmetric projected landmarks, not only a round trip or frame zero. Separate pose from lens errors. Report the source contract, the isolated math result and the actual destination evidence as three different claims.”

Related: [FOV and framing](EP19%20FOV%20conversion%20must%20preserve%20framing.md), [Key-density preservation](EP20%20Key%20density%20requires%20motion%20error%20evidence.md), [Math witness guide](Tools/Camera%20witness%20guide.md), [Index](INDEX.md)
