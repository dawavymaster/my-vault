---
title: 110 R6 twitch diagnosis - authored snaps versus animation blending
date: 2026-10-26
tags: [cutscenes, R6, scripting, animation, diagnostics]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 110 R6 twitch diagnosis - authored snaps versus animation blending

## Verified engine facts

The current [AnimationPriority documentation](https://create.roblox.com/docs/reference/engine/enums/AnimationPriority) describes per-joint evaluation from higher to lower priority until accumulated weight reaches one. Same-priority tracks blend by weight; their weights normalize when the sum exceeds one. Core remains the lowest priority despite its numeric enum value of1000. Sorting raw numeric values is therefore an unsafe way to infer animation precedence.

[AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) documents that current weight approaches target weight over the fade time. Compare weights with a tolerance. Stop fades influence toward zero; Ended includes completion of fade-out, whereas Stopped is not proof that influence has disappeared. The documentation specifically cautions about zero fade with Motor6D motors whose MaxVelocity is zero. This is not a universal ban on immediate stopping. Selected official definitions and their hashes are in [primary029](../Records/primary029.json). No Studio reproduction was run.

## Original diagnostic procedure

When an animation looks twitchy, preserve a small repeatable reproduction before editing the asset. Capture the same move from a fixed witness camera. Record the intended timeline, active track names, priorities, time positions, current and target weights, and the state transition that triggered each track. Also record which system is allowed to move the root and which system supplies the body pose. This evidence separates several visually similar failure classes.

First examine the animation alone in the authoring workflow. If the arm reverses unexpectedly there, inspect its spacing, tangent behaviour and pose ordering. If the isolated animation is clean but the runtime version twitches, compare active tracks at the first bad frame. Two legitimate tracks can create an unintended compromise. A restart loop can repeatedly return to the first pose. A root correction can move an otherwise clean planted foot. The camera can amplify any of these without being their original cause.

Test only one hypothesis at a time in an isolated test place when implementation work is authorized. A useful sequence is: the move alone; the move with intended idle transition; the move while locomotion is active; cancellation during anticipation; cancellation near contact; repeated input; and respawn during recovery. Retain identical camera and playback conditions. Do not “fix” the symptom by increasing every track to the highest priority or deleting the approved locomotion pack.

For R6, track ownership should be understandable at the six rigid body parts and their joints. A full-body action may need a different blending contract from an upper-body gesture. Document which joints each asset actually keys. An unkeyed joint and a keyed neutral joint are not interchangeable design choices. Verify the result in Studio rather than assuming an exported curve or authoring preview proves runtime precedence.

## Animation quality after the runtime is stable

Once the blend is predictable, return to the performance principles. Strong pose contrast, anticipation and a clear recovery give the movement intention. Exaggeration can include a sharply changed silhouette or a brief pose hold. It does not require random high-frequency rotation. Use [106 Two-on-one anime combat - deliberate holds and readable turns](106%20Two-on-one%20anime%20combat%20-%20deliberate%20holds%20and%20readable%20turns.md) to compare visible pose grouping with involuntary jitter; the reference's export cadence does not establish a rule to animate everything on the same step interval.

Check support in world space. A camera-relative foot coordinate can look fixed while the body slides through the floor plane. Record both the maximum sample-to-sample drift and total displacement across the planted interval at the declared sampling rate. Apply the current owner's threshold and report units. Check root corrections separately so the animator is not asked to compensate for a networking or controller error by distorting poses.

## Compact Claude instruction

“Retrieve current owner rules, study110 and the relevant move specification. Reproduce the twitch with a fixed camera and a track/weight/state log. Classify it as authored curve, blend, restart, root ownership or camera amplification before changing anything. Repair one cause, repeat the same capture, then evaluate all twelve principles and support footwork. Preserve approved locomotion and rigid R6; provide measured before/after evidence and untested cases.”

Use [103 Cutscene ownership - cancellation cannot restore a stale camera](103%20Cutscene%20ownership%20-%20cancellation%20cannot%20restore%20a%20stale%20camera.md) for generation-safe cancellation of cinematic ownership. A clean Ended callback alone does not solve stale camera restoration or a competing gameplay controller.

Related production check: [107 Dojo sparring and street impact - contact before spectacle](107%20Dojo%20sparring%20and%20street%20impact%20-%20contact%20before%20spectacle.md).
