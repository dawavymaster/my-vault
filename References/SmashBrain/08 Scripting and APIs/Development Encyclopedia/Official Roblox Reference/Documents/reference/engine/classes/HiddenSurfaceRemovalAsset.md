---
title: HiddenSurfaceRemovalAsset — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/HiddenSurfaceRemovalAsset.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HiddenSurfaceRemovalAsset.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HiddenSurfaceRemovalAsset

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HiddenSurfaceRemovalAsset.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Stores the precomputed hidden surface removal (HSR) data for a
layered-clothing wrap, marking the mesh faces that are hidden by higher
clothing layers so the engine can cull them.


Engine-managed asset; its data is not exposed to scripts. Holds the hidden
surface removal (HSR) data produced by Roblox's layered-clothing deformation
pipeline. HSR identifies the faces of a wrap's mesh that are fully occluded by
clothing layers worn above it, so the engine can strip those faces from the
output geometry before rendering rather than drawing surfaces that will never
be visible.

The asset is stored and fetched by content ID: the engine deserializes it and
decodes its data into the runtime visibility information consumed by the wrap
deformer when solving a [WrapLayer](WrapLayer.md) or [WrapTarget](WrapTarget.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
