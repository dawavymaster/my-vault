---
title: Rod — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/rod.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/rod.md
license: CC-BY-4.0 prose; MIT code samples
---

# Rod

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/rod.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

For an overview on creating, visualizing, and simulating mechanical constraints, including [RodConstraint](../../reference/engine/classes/RodConstraint.md), see [Mechanical constraints](../mechanical-constraints.md). Also see [Roblox&nbsp;units](../units.md) to understand how Roblox units compare to metric units.



A [RodConstraint](../../reference/engine/classes/RodConstraint.md) keeps two attachments separated by its defined [Length](../../reference/engine/classes/RodConstraint.md). By default, both attachments can rotate freely, although you can enable limits to restrict rotational tilt.

[Upstream media: Demo video of RodConstraint](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/constraints/Rod-Demo.mp4)


## Limits

You can limit rotation of the attachments within a cone, independently of each other, by enabling the [LimitsEnabled](../../reference/engine/classes/RodConstraint.md) property and setting [LimitAngle0](../../reference/engine/classes/RodConstraint.md) and [LimitAngle1](../../reference/engine/classes/RodConstraint.md) respectively.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
