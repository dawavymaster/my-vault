---
title: AnimationNodeBlendMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnimationNodeBlendMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnimationNodeBlendMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnimationNodeBlendMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnimationNodeBlendMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies how an [AnimationNodeType.OneShotNode](AnimationNodeType.md) combines its one-shot
pose with its base pose.


Used by the [AnimationNodeType.OneShotNode](AnimationNodeType.md) to choose the blend operation
applied to its one-shot input as it layers over the base input. Mirrors the
behavior of the [AnimationNodeType.OverNode](AnimationNodeType.md),
[AnimationNodeType.AddNode](AnimationNodeType.md), and [AnimationNodeType.SubtractNode](AnimationNodeType.md)
nodes.


## Items

### Over

Composites the one-shot pose on top of the base pose, replacing it by the
current blend weight.


**Value:** 0

### Add

Adds the one-shot pose to the base pose as an additive layer scaled by the
current blend weight.


**Value:** 1

### Subtract

Subtracts the one-shot pose from the base pose scaled by the current blend
weight.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
