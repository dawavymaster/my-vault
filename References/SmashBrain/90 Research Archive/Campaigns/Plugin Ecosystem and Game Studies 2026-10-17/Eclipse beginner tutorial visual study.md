---
title: "Eclipse beginner tutorial visual study"
tags: [research, eclipse, vfx-forge, animation]
date: 2026-10-17
status: source-and-sampled-review
implementation: false
---

# Eclipse beginner tutorial visual study

Related: [Research collection](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Source and review mode

[Nisky — Eclipse Animator: Beginner's Guide](https://www.youtube.com/watch?v=3pL2B30uU4c), uploaded 2026-10-14, downloaded metadata duration 1,002 seconds. Eight sampled frames inspected at 23, 207, 299, 400, 456, 585, 728 and 956 seconds. The creator-supplied chapters were read. This is sampled visual review, not continuous viewing, audio review or a successful editor exercise.

![Eight tutorial samples](Media/eclipse-nisky-sheet.jpg)

## Observations

At 207 seconds, a scene object and a small character coexist with a timeline listing multiple channels. At 299 seconds a block rig and settings overlay are visible. At 400 seconds the arms are held in distinct directions, giving a useful asymmetric pose. At 456 seconds the character has both arms extended; this moment belongs to the chapter about flipping/mirroring poses, but the still by itself does not establish the exact operation's result. At 585 seconds the camera/frustum representation, rig and timeline are visible together. At 728 seconds a separate graph window exposes an interpolated curve while the rig is leaning and rotating. At 956 seconds the view is still on the pose/animation library near the export chapter boundary. Do not mislabel that still as proof of a completed upload.

The walkthrough is useful because it breaks basic operation into manageable tasks: rig inclusion, transforms, timeline/FPS, mirroring, camera/FOV, IK/FK, easing, parenting, library and export. It complements the creator tutorial's broader feature tour; it is not an official compatibility specification.

## Original exercise derived from the study

Author a three-pose asymmetric block-rig action in Eclipse: a grounded load, an extended strike and a recovered guard. Declare FPS before timing the poses. Keep the camera fixed for the first pass, save the editable project, reopen it and verify that the intended channels and time range persisted. Export separately and compare the same three poses. A saved project and an exported animation are different deliverables.

Next create a second version that changes only interpolation. Compare the root's speed profile, the strike's direction and the guard recovery. Do not decide that a curved graph is better simply because it looks smooth. A contact can need a deliberate hold, while a loop seam needs uninterrupted velocity. Inspect the rendered motion at normal speed when this exercise is actually run.

Use the camera chapter only after body mechanics read from a fixed gameplay-like view. A camera can strengthen a completed action but can also conceal sliding feet or a weak strike. For the final task packet, cite the exact chapter needed, rather than asking an assistant to reread the whole tutorial every time.

Related: [Community seam diagnosis](Eclipse%20community%20troubleshooting.md) · [Cross-platform production prompt](Reference%20driven%20Eclipse%20and%20Forge%20prompt.md).
