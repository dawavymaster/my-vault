---
title: 103 Cutscene ownership - cancellation cannot restore a stale camera
date: 2026-10-26
tags: [cutscenes, camera, scripting, testing, lifecycle]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 103 Cutscene ownership - cancellation cannot restore a stale camera

## Verified API boundary

The current official [Camera reference source](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Camera.yaml) states that Scriptable mode stops default camera movement. CameraSubject cannot be nil; normal restoration uses the current character's Humanoid. Focus is separate from position and orientation, and needs explicit updates while a script owns the camera. These selected definitions were read, not executed in Studio; [primary receipt](../Records/primary028.json) records the source hash.

An indexed author post for [CutsceneService](https://devforum.roblox.com/t/cutsceneservice-smooth-cutscenes-using-b%C3%A9zier-curves/718571) describes completion events that distinguish natural completion from cancellation through a playback state. Direct thread opening required a human check, so the full thread was not reviewed. Treat this as a library-author example, not a current engine guarantee or an instruction to install it.

## Original ownership contract

A cinematic needs one current owner for camera, input locks, temporary actors and delayed effects. Give each scene run a unique generation token. Any callback that resumes after waiting must check that its token still owns the relevant resource. Otherwise an old scene can finish loading after a new scene has started and unexpectedly move the camera or emit an effect. A boolean such as isPlaying is insufficient when two different runs can both observe true.

Use explicit terminal reasons: completed, skipped, interrupted, actor lost, readiness failed, or internal error. All paths should converge on one idempotent cleanup operation, but they need not have identical presentation. A natural finish can blend to a planned handback pose. An actor disappearing may require an immediate safe recovery. Do not play the victory flourish merely because a generic stopped event fired.

Cleanup must release only resources owned by that run. If scene B has superseded scene A, A's delayed cleanup must not restore the gameplay camera over B. The same rule applies to temporary post-processing, audio ducks, control locks and replication foci. Track ownership or reference counts deliberately; a global reset that removes another system's legitimate effect is not reliable cleanup.

Respawn creates a second identity problem. A saved Humanoid from the old character is not a valid restoration target just because it was correct when the cinematic began. Resolve the current character at handback and handle a short period when no usable character exists. Decide who owns recovery during that gap. Avoid busy loops that run forever and avoid silently leaving the camera Scriptable. The exact engine integration must be validated in a separate authorized test place.

## Isolated exercise and its limits

The accompanying [ownership model tests](../Records/cutscene-ownership028.json) test a small original Python state model. Cases cover stale cleanup, stale completion, repeated termination, current-character restoration, failed readiness and natural completion. Passing those cases validates only the model's transitions. It does not prove Roblox event ordering, network behaviour, Eclipse export compatibility or live camera correctness. The note remains implementation_tested:false for that reason.

For a real implementation review, inject interruptions at the start, during a wait, during contact, during a transition and immediately before handback. Observe camera, controls, temporary objects and delayed effects after each. Repeat with respawn and a second scene starting during cleanup. Record the final owner and terminal reason, not just whether the screen looks normal. Visual recovery can hide leaked bindings that break the next run.

Prompt: “Retrieve current rules and study103. Design a cutscene controller with per-run ownership, explicit terminal reasons and idempotent cleanup. Show what happens when A finishes after B starts and when the character respawns. Distinguish model tests from Studio tests. Do not claim completion until camera subject, controls, temporary VFX and pending callbacks are verified after each interruption.” Pair with [97 Camera damping - smooth pursuit is not a scheduled arrival](97%20Camera%20damping%20-%20smooth%20pursuit%20is%20not%20a%20scheduled%20arrival.md) for the difference between damping and a guaranteed arrival deadline.

Related production check: [104 Streamed scenery - readiness is a shot requirement](104%20Streamed%20scenery%20-%20readiness%20is%20a%20shot%20requirement.md).
