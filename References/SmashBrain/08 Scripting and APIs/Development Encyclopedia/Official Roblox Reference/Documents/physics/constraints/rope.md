---
title: Rope — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/rope.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/rope.md
license: CC-BY-4.0 prose; MIT code samples
---

# Rope

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/rope.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mechanical constraints, including [RopeConstraint](../../reference/engine/classes/RopeConstraint.md), see [Mechanical constraints](../mechanical-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [RopeConstraint](../../reference/engine/classes/RopeConstraint.md) prevents two attachments from separating further than a defined [Length](../../reference/engine/classes/RopeConstraint.md). The attachments can move closer together than this length and both can freely rotate. [Restitution](../../reference/engine/classes/RopeConstraint.md) defines the elasticity of the attachments when they reach the separation limit specified by [Length](../../reference/engine/classes/RopeConstraint.md).

This constraint can also be powered to behave as a [motorized winch](#winch).

[Upstream media: Demo video of RopeConstraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Rope-Demo.mp4)


## Winch

If a rope's [WinchEnabled](../../reference/engine/classes/RopeConstraint.md) property is enabled, it attempts to translate the attachments to a set separation specified by [WinchTarget](../../reference/engine/classes/RopeConstraint.md), effectively the target length of the rope in studs. This translation is controlled by [WinchSpeed](../../reference/engine/classes/RopeConstraint.md), [WinchResponsiveness](../../reference/engine/classes/RopeConstraint.md), and [WinchForce](../../reference/engine/classes/RopeConstraint.md).



[WinchSpeed](../../reference/engine/classes/RopeConstraint.md) must be a **positive** value, used to either contract or extend the rope length to [WinchTarget](../../reference/engine/classes/RopeConstraint.md). Setting a negative speed will revert to&nbsp;0, not reverse the winch servo direction.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
