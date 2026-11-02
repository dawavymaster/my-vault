---
title: PhysicalConstraintType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PhysicalConstraintType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PhysicalConstraintType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PhysicalConstraintType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PhysicalConstraintType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the type of physical joint created when importing a rigged asset.


Controls which joint class connects bones in an imported rig skeleton.


## Items

### AnimationConstraint

Import creates [AnimationConstraint](../classes/AnimationConstraint.md) instances to connect the rig's
bone joints.


**Value:** 0

### Motor6D

Import creates [Motor6D](../classes/Motor6D.md) instances to connect the rig's bone joints.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
