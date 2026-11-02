---
title: "Twitch diagnosis by the first failing stage"
tags: [research, eclipse, animation, r6, directed-production]
date: 2026-10-19
status: researched-guidance
---

# Twitch diagnosis by the first failing stage

Related: [Animation index](INDEX.md) · [Directed production](../../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md) · [Existing plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Diagnose the symptom before changing curves

“Twitchy” can mean a changing pose, a moving root, a camera target jump, a duplicated event or an uneven capture. Preserve a short failing clip with timestamps. State which object moves unexpectedly, whether the defect repeats at the same authored time, and whether it appears in the editor, export, runtime or recording. Changing all curves to smooth interpolation before answering those questions can bury the cause.

Roblox documents that an Animator can overwrite Motor6D.Transform during its evaluation interval. A procedural writer on the wrong schedule or a second owner can therefore fight animation. Check the actual rig and runtime before applying that diagnosis; newer avatar configurations may use different joint types. Do not migrate SMASH's rig based on a general documentation change. [Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D), [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator).

## Isolate in this order

| Stage | Smallest useful comparison | Likely area if defect first appears here |
|---|---|---|
| Authored keys | Static camera, effects off, one action | Unintended keys, bad spacing, parent switch or rotation representation |
| Exported action | Same rig and matched timestamps | Mapping, FPS, conversion, missing tracks or interpolation |
| Runtime actor | One controlled action in a scratch test | Track blending, root ownership, procedural writers, network correction |
| Final camera | Compare fixed diagnostic camera | Target-space discontinuity, multiple camera writers, clipping or shake |
| Final capture | Compare actual playback and recorded output | Frame pacing, capture encoding or delivery |

This is a diagnostic plan, not an executed live-game test. It protects the good source motion from being repeatedly rebuilt when the failure is elsewhere.

## Rotation boundaries deserve their own witness

A torso turning from 179 to 181 degrees should not unexpectedly turn the long way around. A full spin should not collapse into a short orientation change. Quaternion sign continuity can prevent some representation flips, but it does not infer an intended extra revolution from two identical orientations. Give a spin enough intermediate directional evidence and test the actual transfer path. The reviewed receiver contains continuity handling, but that is not a full-spin acceptance result. [Receiver source](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/receiver.py).

Inspect keys around the first bad frame. Check duplicate keys, an unintended auto-key on another layer, an abrupt parent-space change and a tangent that overshoots. Preserve the intended strong pose while fixing the local relationship. Counter-animating a bad transform with another bad transform creates a fragile result that can fail after retiming.

## A planted foot can look stable locally and still slide

Measure world-space support while root travel is active. Then compare the camera. A fixed foot seen through a violently moving camera can seem unstable; a sliding foot hidden by a tight crop can appear acceptable. Keep both actor-space diagnosis and final-view acceptance. The [support study](05%20R6%20support%20contacts%20and%20meaningful%20footwork.md) explains cumulative drift and pivots.

## Performance reports are hypotheses

A Reddit creator reported increasing slowdown and graph-editor crashes while using Eclipse. That is a useful reproduction lead, not proof of a memory leak or a universal key-count limit. For a future authorized test, record plugin/build versions, project size, undo history, other applications, memory trend and the smallest clip that reproduces the issue. Save revisions before extensive edits and compare a short isolated take with the large project. Do not install unknown fixes or change application settings based on a comment. [First-person report](https://www.reddit.com/r/Robloxanimation/comments/1x70031/second_time_using_eclipse_animator/).

The final defect report should name the first failing stage, minimal reproduction, exact correction and a repeat check. “Made it smoother” is insufficient if the exported contact still jumps.
