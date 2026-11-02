---
title: "03 One motion owner through a cinematic handoff"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 03 One motion owner through a cinematic handoff

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and engine boundary

Godot's rigid-body guide warns against repeatedly setting a simulated body's transform as though it were an ordinary scene object, and shows controlled integration through its physics callback. Those API names are native Godot. The broader lesson is that animation placement and simulation must have an explicit ownership handoff rather than fighting over the same transform.

## Original SMASH exercise

Study a cinematic prop held by a character and then released. Divide its life into authored attachment, release decision, simulated flight, and cleanup. State which system owns position and orientation in each phase. If the prop is kinematic while held, the release should stop the authored placement path before the simulation path takes over. If the sequence intentionally remains fully authored, do not also apply physical impulses and hope they improve realism.

Capture the hand pose, prop pose, world-space release point, intended velocity, and accepted action generation at the same transition. Define whether support velocity is inherited and ensure it is added once. A rotating platform needs point velocity at the release location, not merely the linear velocity of its center. The earlier engineering exercise on rotating supports provides a more detailed fixture for that issue.

Use three isolated cases: a stationary actor, an actor on a translating support, and an actor on a rotating support. Start with zero extra throw velocity to expose discontinuity. Then add an authored throw component and compare the first few samples after release. Review the body follow-through at normal speed as well as the numeric path.

## What must remain specific to Roblox

Do not paste `_integrate_forces` into Luau or assume Godot's body settings exist in Studio. Inspect current Roblox constraints, anchoring, assembly behavior, and ownership rules before choosing implementation. The desired outcome is continuity and a single motion owner, not API similarity.

Preserve the game's existing gravity policy, BZ1 walk/run, and unchanged flying characters. A prop study is not authorization to change every character's motion controller. R6 limbs are rigid segments: believable release depends on torso, shoulder, root, and pose timing rather than invented elbow articulation. Incorrect rig assumptions can make technically smooth motion look anatomically impossible for the actual model.

## Acceptance and Claude prompt

A pass demonstrates no transform fight, no duplicate velocity inheritance, a clear cancellation path, and an authored control handoff. The output must distinguish mathematical trajectory expectations, an executed engine fixture, and visual review. None of those automatically proves the others.

“Draw the motion-owner timeline for this specific release. Identify the coordinate frame of every sampled value and test stationary, translating, and rotating support cases in isolation. Preserve current movement and gravity. Review the release pose and follow-through against the selected reference before presenting a physically continuous but visually weak result as finished.”

Source: [Godot 4.7 reference](../Reference/tutorials/physics/rigid_body.md). Review scope: Full 602-word source page read, including examples and integration warning.

Related: [Bridge index](INDEX.md) · [10 Retargeting requires more than matching bone names](10%20Retargeting%20requires%20more%20than%20matching%20bone%20names.md) · [08 Blend graphs cannot repair unsupported poses](08%20Blend%20graphs%20cannot%20repair%20unsupported%20poses.md) · [Library index](../INDEX.md).
