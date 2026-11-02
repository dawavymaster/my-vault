---
title: "Classic R6 is a rigid silhouette system"
date: 2026-10-17
tags: [animation, r6, rigging, claude, production-guidance]
status: researched-guidance
implementation: false
---

# Classic R6 is a rigid silhouette system

## Evidence and the actual constraint

Roblox's Humanoid documentation distinguishes R6's six visible body parts from R15's fifteen. That count does not include the invisible HumanoidRootPart. Classic R6 provides a head, torso, and four rigid limbs; it does not supply articulated elbows, knees, wrists, ankles, or a segmented spine. Read the actual project's hierarchy before choosing a technique. A six-piece visual character with extra animation bones is a custom rig, not evidence that an untouched classic R6 has those joints. [Humanoid and RigType](https://create.roblox.com/docs/reference/engine/classes/Humanoid/HipHeight).

The current Motor6D page also discusses an R15 Avatar Joint Upgrade. That documentation is not an instruction to migrate SMASH's approved rig. Preserve the inspected classic R6 system unless a separate rig change is authorized. Record actual joint names, Part0/Part1 relationships, bind transforms, animation channels, and the root-motion owner. [Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D/Transform).

## Give Claude a representation contract

Before generating motion, require a short contract: six rigid visible pieces; the available joints and their axes; whether limb translations are permitted; whether visible body proportions must remain fixed; where forward and up point; which transforms travel through the export; and which system moves the character through the world. This prevents impressive prose from silently inventing anatomical capabilities.

An R6 punch should be directed through the torso's aim, shoulder-driven arm arc, body travel, head orientation, stance, and timing. A reference's bent elbow cannot be copied literally. Extract the intent of that bend: compressed silhouette before extension, stored energy, protection of the head, or a change in strike direction. Re-express that intent using the available rigid shapes. The production question is whether the strike reads correctly, not whether every anatomical coordinate matches the film.

Rigid legs create a related constraint. Rotating a leg changes both its apparent direction and the position of the bottom face. When the torso moves while that face is supposed to stay down, there may be no exact solution under fixed leg length and fixed hip placement. A useful response is to redesign the root path, release the contact, shorten the reach, or use a clearly identified stylized pose. Silently stretching or translating a limb to satisfy every demand produces a disconnected, rubbery character.

## Build a silhouette vocabulary

Create five deliberately different poses before a full action: ready, loaded, committed, contact, and recovery. For a forward punch, the loaded pose can narrow the body's presented width and place the striking arm behind the torso silhouette; the contact pose opens the chest and carries the arm toward the target; recovery returns protection without resetting to a neutral T-shaped body. Keep the off-arm purposeful. Its position can frame the head, counterbalance the torso, or prepare the next strike. Random counter-swing reads as noise.

Judge these poses at gameplay distance, from front, side, and the intended camera. A strong three-quarter render can conceal overlapping legs or an arm that passes straight through the chest. Use a flat neutral material for the first review. The pose should still communicate attack direction with effects, camera shake, glow, and facial decals removed. Add secondary motion only after this body logic survives inspection.

For anime influence, preserve clear graphic shapes and contrast between compression and extension. A held preparation and one decisive transition can read better than a constant stream of small rotations. The head and torso can lead or lag for a reason; every joint does not need a different oscillation. Deliberate asymmetry should communicate intention rather than manufacture complexity.

## Prompt and rejection rules

**Prompt:** "Inspect the exact R6 hierarchy. Translate the reference's intention into its real rigid-body controls. Show the five silhouette poses and identify support, attack direction, off-arm purpose, and root ownership. Explain any allowed translation or scale cheat. Reject poses that require nonexistent joints or hidden limb separation."

**Negative prompt:** "Do not add imaginary knees, elbows, or a flexible spine; do not call a two-bone IK demonstration an R6 solution; do not change rig type; do not compensate for weak posing with camera shake or particles; do not rework approved locomotion as part of this study."

Acceptance requires a verified rig inventory, legible poses, consistent proportions under the agreed contract, and a list of reference features intentionally adapted. This note is researched production guidance. It does not establish that any current SMASH animation has passed these checks.

Related: [Mechanics index](INDEX.md) · [Support planning](02%20Plan%20support%20before%20moving%20the%20root.md) · [Fighting footwork](05%20Fighting%20steps%20pivots%20and%20stops%20need%20contact%20intent.md) · [Animation quality workflow](../../Production%20Guides/Animation%20quality%20workflow.md)
