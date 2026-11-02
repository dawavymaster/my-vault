---
title: "09 Rigging workshop as a control-design exercise"
tags: [smash-universe, research, animation, studio-practice, second-pass]
date: 2026-10-24
---

# 09 Rigging workshop as a control-design exercise

Related: [Lab index](INDEX.md) | [03 Bone axes are part of the reference contract](03%20Bone%20axes%20are%20part%20of%20the%20reference%20contract.md) | [10 Action slots need a versioned transfer fixture](10%20Action%20slots%20need%20a%20versioned%20transfer%20fixture.md) | [16 Smaller Claude context with stronger evidence](16%20Smaller%20Claude%20context%20with%20stronger%20evidence.md)

## Primary reference and inspected evidence

[Wayne Dixon, Blender Conference 2025](https://video.blender.org/videos/watch/25d99d81-026f-4007-93cc-6aee1123bbbb). The official description identifies a beginner-to-intermediate rigging workshop about practical workflow and naming. Eight sampled frames were inspected at 189.06, 567.18, 945.30, 1323.42, 1701.54, 2079.66, 2457.78, and 2835.90 seconds. They show explanatory slides, isolated bones and constraints, a bent chain, and a later character rig. The samples do not establish the exact sequence of clicks or a complete rigging procedure. Audio was not reviewed.

## Original application to a Claude-controlled rig

Separate deformation bones, animator controls, and helper mechanisms in the rig's contract. A tool should identify which controls it may key and which channels are derived. If Claude keys a mechanism bone because its name sounds anatomically relevant, it can bypass the intended behavior and produce a brittle action. A readable control map is more valuable than a large list of unexplained bone names.

For each control, record its purpose, allowed transforms, coordinate space, neutral state, constraints, and export consequence. Mark whether it is part of the animator interface or an internal dependency. Keep the record tied to the actual rig revision. A screenshot of a well-organized rig is a source for questions to investigate, not proof that the user's rig uses the same architecture.

Build a selection exercise. Ask Claude to select only the intended animator controls for a short action and list what will be keyed. Compare that list against the approved map before creating hundreds of channels. This catches accidental selection of hidden helpers, duplicate controls, or bones belonging to another character.

## Order-of-operations experiment

On a duplicate, test the proposed sequence for applying transforms, establishing rest pose, binding rigid parts, adding constraints, and authoring an action. Record which later operations invalidate earlier assumptions. For example, changing a rest orientation after keying can alter the meaning of existing local rotations. Do not solve this by repeatedly offsetting every key without identifying the cause.

For R6, the control layer may be sophisticated while the visible deformation remains six rigid parts. Rich controls do not authorize extra knees or elbows. A useful rig can simplify whole-limb posing, root placement, or camera review while preserving the required visible structure.

## Completion evidence

Deliver a short control map, one diagnostic action, and its exported comparison. The workshop is a source for a structured investigation; this note's proposed exercises are original SMASH guidance. Do not claim that the whole fifty-two-minute talk has been watched or that its presenter endorses this rig. The complete local video is available for the next targeted review when a specific rigging question arises.
