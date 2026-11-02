---
title: BallSocket — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/ball-socket.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/ball-socket.md
license: CC-BY-4.0 prose; MIT code samples
---

# BallSocket

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/ball-socket.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mechanical constraints, including [BallSocketConstraint](../../reference/engine/classes/BallSocketConstraint.md), see [Mechanical constraints](../mechanical-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [BallSocketConstraint](../../reference/engine/classes/BallSocketConstraint.md) forces its two attachments into the same position and allows them to freely rotate about all three axes. However, you can enable limits to restrict both tilt and twist.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/BallSocket-Demo.mp4)


## Limits

You can set limits to restrict both **tilt** and **twist** of a ball socket, similar to how a human's head can tilt and turn within a limited axial range. Enabling the [LimitsEnabled](../../reference/engine/classes/BallSocketConstraint.md) property exposes the [UpperAngle](../../reference/engine/classes/BallSocketConstraint.md) value to restrict **tilt** within a cone; it also exposes the [TwistLimitsEnabled](../../reference/engine/classes/BallSocketConstraint.md) property which, when enabled, lets you restrict **twist** rotation through the [TwistLowerAngle](../../reference/engine/classes/BallSocketConstraint.md) and [TwistUpperAngle](../../reference/engine/classes/BallSocketConstraint.md) limits.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/BallSocket-Limits-Tilt.mp4)


Constraint with [LimitsEnabled](../../reference/engine/classes/BallSocketConstraint.md) set to `true` and [UpperAngle](../../reference/engine/classes/BallSocketConstraint.md) set to `15`






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/BallSocket-Limits-Twist.mp4)


Constraint with [LimitsEnabled](../../reference/engine/classes/BallSocketConstraint.md) and [TwistLimitsEnabled](../../reference/engine/classes/BallSocketConstraint.md) set to `true`, [TwistLowerAngle](../../reference/engine/classes/BallSocketConstraint.md) set to `-60`, and [TwistUpperAngle](../../reference/engine/classes/BallSocketConstraint.md) set to `0`






Enabling [LimitsEnabled](../../reference/engine/classes/BallSocketConstraint.md) also exposes the [Restitution](../../reference/engine/classes/BallSocketConstraint.md) value which defines the elasticity of the attachments at their tilt and/or twist limits.





When [LimitsEnabled](../../reference/engine/classes/BallSocketConstraint.md) is enabled, orientation of a ball socket's attachments affects how it rotates. To ensure rotation occurs around the desired axis, each attachment's [Axis](../../reference/engine/classes/Attachment.md), visualized by the yellow arrow, should point in the same direction.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
