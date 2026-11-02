---
title: Universal — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/universal.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/universal.md
license: CC-BY-4.0 prose; MIT code samples
---

# Universal

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/universal.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mechanical constraints, including [UniversalConstraint](../../reference/engine/classes/UniversalConstraint.md), see [Mechanical constraints](../mechanical-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [UniversalConstraint](../../reference/engine/classes/UniversalConstraint.md) ensures two axes on two assemblies remain perpendicular. Example applications include vehicle power transmission to the rear drive shafts, robotics, and more.

[Upstream media: Demo video of UniversalConstraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Universal-Demo.mp4)


## Orientations

Orientation of a universal's two attachments affects how it will move. To ensure it behaves correctly, the [SecondaryAxis](../../reference/engine/classes/Attachment.md) of the attachments, visualized by the orange arrows, should be **perpendicular** to each other. Note that a green L-shaped indicator appears when the axes are properly oriented.



  

### Axes Perpendicular


    [Upstream media: Secondary axes perpendicular for correct behavior](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Universal-Attachments-Correct.jpg)
  

  

### Axes Misoriented


    [Upstream media: Secondary axes misoriented](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Universal-Attachments-Incorrect.jpg)
  




## Limits

Enabling the [LimitsEnabled](../../reference/engine/classes/UniversalConstraint.md) property exposes the [MaxAngle](../../reference/engine/classes/UniversalConstraint.md) limit to restrict tilt within a cone, as well as [Restitution](../../reference/engine/classes/UniversalConstraint.md) which defines the elasticity of the attachments when they reach the limit.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
