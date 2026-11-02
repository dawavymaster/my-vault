---
title: BlockMesh — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BlockMesh.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BlockMesh.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BlockMesh

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BlockMesh.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The BlockMesh object applies a 'brick' mesh to the [BasePart](BasePart.md) it is
parented to. It behaves identically to a [SpecialMesh](SpecialMesh.md) with
[SpecialMesh.MeshType](SpecialMesh.md) set to 'Brick'.


The BlockMesh object applies a 'brick' mesh to the [BasePart](BasePart.md) it is
parented to. It behaves identically to a [SpecialMesh](SpecialMesh.md) with
[SpecialMesh.MeshType](SpecialMesh.md) set to 'brick'.

## What does a BlockMesh do?

A BlockMesh gives the [BasePart](BasePart.md) it was applied to a brick shaped mesh.
It is identical in appearance to a standard Roblox [Part](Part.md).

The dimensions of the mesh will scale linearly in all directions with
[BasePart.Size](BasePart.md), this means a part containing a BlockMesh can be resized
the same way as any other part.

The additional functionality a BlockMesh brings however, is the ability to set
the [DataModelMesh.Scale](DataModelMesh.md) and [DataModelMesh.Offset](DataModelMesh.md) properties.
These allow the position and dimensions of the mesh that is displayed to be
changed without changing the [BasePart.Position](BasePart.md) or
[BasePart.Size](BasePart.md) of the [BasePart](BasePart.md) the mesh is parented to.

Note as the [BlockMesh](BlockMesh.md) object does not include a texture the
[DataModelMesh.VertexColor](DataModelMesh.md) property does not do anything.


**Inherits:** [BevelMesh](BevelMesh.md)

**Memory Category:** BaseParts

**Code Samples:** ["BlockMesh-Instantiation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
