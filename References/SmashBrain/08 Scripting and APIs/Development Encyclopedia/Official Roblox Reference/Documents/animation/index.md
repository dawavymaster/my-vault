---
title: Animation in Roblox — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: animation/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Animation in Roblox

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

**Animation** is the process of applying motion to your characters, objects, and environments to create an engaging and dynamic game. While there are many ways to make objects move and interact, animation in Roblox typically refers to customizing an expressive movement of a specific character or group of parts.

Animation can apply to any Roblox part or group of parts. Different types of objects can utilize various animation features. The following are the general categories of animatable objects:

- **Simple objects**, such as a basic part, can only animate changes across the part's single position or rotation property.
- **Rigs**, or parts connected by joints like [AnimationConstraints](../reference/engine/classes/AnimationConstraint.md) or [Bones](../reference/engine/classes/Bone.md), can articulate positional and rotational movement between their joints, like elbows and wrists. Rigged models can take advantage of animation features like [inverse kinematics](#inverse-kinematics) to quickly and programmatically apply movement in response to environments and events.
- [Standard](../avatar/character-bodies/specifications.md#standard-r15-rigs) and [advanced](../avatar/character-bodies/specifications.md#advanced-r15-rigs) R15 rigs can use animations from Roblox's character animation library and other movement features, regardless of if it's a player or non-player character model.

## Animation Editor

The [Animation Editor](editor.md) allows you to design and publish custom animations on rigs. You can move the joints that connect individual sections of a rig to create poses, and the editor smoothly animates the rig from pose-to-pose.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/inverse-kinematics/IK-Body-Part.mp4)


## Inverse kinematics

You can use [inverse kinematics](inverse-kinematics.md) APIs to automatically create animations and poses based on environmental and external events. With inverse kinematics, you can procedurally generate various animation events, such as having a character's head track a bird flying in the sky, or making a character's arm automatically reach for a door knob when nearby.

## Animation events

An [animation event](events.md) is a specific point in an animation that triggers an action. You can define animation event markers across the [Animation Editor](editor.md) timeline span, then use [AnimationTrack:GetMarkerReachedSignal()](../reference/engine/classes/AnimationTrack.md) to detect those markers as the animation runs to perform specific actions, such as playing a sound effect whenever the user's foot touches the ground.

Related: [Subject index](../../Indexes/animation.md) · [Reference home](../../INDEX.md)
