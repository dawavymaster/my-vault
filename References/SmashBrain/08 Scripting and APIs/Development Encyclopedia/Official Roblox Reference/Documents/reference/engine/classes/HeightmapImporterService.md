---
title: HeightmapImporterService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/HeightmapImporterService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HeightmapImporterService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HeightmapImporterService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HeightmapImporterService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A Studio-only service that backs the Terrain Editor's heightmap import tool,
converting heightmap and colormap images into voxel [Terrain](Terrain.md).


Studio-only Terrain Editor service; members require elevated security and are
not callable from experience scripts. Powers **Import Heightmap**: given a
[Region3](../datatypes/Region3.md) and the asset IDs of a grayscale heightmap plus an optional
colormap, samples the images and generates smooth-voxel [Terrain](Terrain.md) in
that region — heightmap luminance drives height; colormap colors map to the
nearest terrain [Material](../enums/Material.md), falling back to a supplied default and
warning when too many pixels are unmatched.


**Inherits:** [Instance](Instance.md)

**Tags:** ["Service", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
