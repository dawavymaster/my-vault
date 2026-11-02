---
title: AnimationConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/animation.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/animation.md
license: CC-BY-4.0 prose; MIT code samples
---

# AnimationConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/animation.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mover constraints, including [AnimationConstraint](../../reference/engine/classes/AnimationConstraint.md), see [mover constraints](../mover-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



An [AnimationConstraint](../../reference/engine/classes/AnimationConstraint.md) constrains its [Attachments](../../reference/engine/classes/Attachment.md) by an offset [transform](#transform). It can be either [kinematic](#kinematic) for snap‑to behavior or it can follow the target trajectory using [force and torque](#force-and-torque). limited by [MaxForce](../../reference/engine/classes/AnimationConstraint.md) and [MaxTorque](../../reference/engine/classes/AnimationConstraint.md).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/AnimationConstraint-Demo.mp4)


## Transform

The constraint's [Transform](../../reference/engine/classes/AnimationConstraint.md) is the internal [CFrame](../../reference/engine/datatypes/CFrame.md) that's manipulated when the constraint is being animated. How this transform is reached depends on the constraint's [kinematic](#kinematic) setting.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/AnimationConstraint-Transform.mp4)




## Kinematic

When the constraint's [IsKinematic](../../reference/engine/classes/AnimationConstraint.md) property is `true`, the connected parts snap to the [transform](#transform) instantly and precisely without participating in physics simulation. When `false`, the connected parts follow the trajectory using [force and torque](#force-and-torque).



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/AnimationConstraint-IsKinematic.mp4)




## Force and torque

If the constraint is **not** set to [kinematic](#kinematic), the connected parts follow a trajectory toward the [transform](#transform) using a maximum force/torque limited by [MaxForce](../../reference/engine/classes/AnimationConstraint.md) and [MaxTorque](../../reference/engine/classes/AnimationConstraint.md) respectively.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
