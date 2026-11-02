---
title: "08 Animation interchange is not animation direction"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 08 Animation interchange is not animation direction

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [Animations](../glTF/Animations.md), [Spherical Linear Interpolation](../glTF/Spherical%20Linear%20Interpolation.md), [Cubic Spline Interpolation](../glTF/Cubic%20Spline%20Interpolation.md).

The glTF animation source describes channels, samplers and interpolation while explicitly leaving runtime playback behavior to implementations. This distinction is essential for Claude: successfully transferring keys does not establish correct acting, weight, footwork, transitions or event ownership.

Before exporting, define the action's poses and timing in the intended animation workflow. For SMASH, R6 limbs remain rigid and Eclipse is the animation route. Do not invent elbow or knee deformation to compensate for unclear posing. Preserve BZ1 as the ordinary walk/run base and leave fliers unchanged unless the owner later authorizes a specific change.

Create an animation transfer sheet with duration, key times, target transforms, interpolation choices and intended start/end states. State whether the action is in place or contains root travel. Identify contact intervals that must remain stable and describe what should happen when the action is interrupted. The file format does not decide those policies for the game.

A twitch can originate before export, during curve conversion, through overlapping animation control, or during runtime transitions. Compare the authored clip, transferred clip and actual playback at the same times. Do not smooth the entire action blindly: a sharp intentional accent can be removed while a separate ownership conflict remains.

For a punch, preserve the relationship among support, torso commitment, arm path, contact and recovery. Inspect the supporting foot across several frames. If it slides in the source clip, the export is not the primary problem. If the source is stable but the runtime foot jumps, investigate the transfer or blending boundary.

Acceptance requires continuous playback at normal speed, a slowed diagnostic pass and a check of interruption/re-entry behavior in the actual target system. State which of those were performed. Claude should distinguish format validity, transfer fidelity and animation quality as separate verdicts. This note is a production plan; no animation was imported, played or judged from a still image here.

Related: [09 Hierarchy transforms and attachment ownership](09%20Hierarchy%20transforms%20and%20attachment%20ownership.md), [10 Asset validation that protects artistic intent](10%20Asset%20validation%20that%20protects%20artistic%20intent.md), [12 Reference retrieval without imaginary APIs](12%20Reference%20retrieval%20without%20imaginary%20APIs.md), [Study index](INDEX.md).
