---
title: MeshAttribute — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/MeshAttribute.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MeshAttribute.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MeshAttribute

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MeshAttribute.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies a mesh attribute when calling the batch methods on
[EditableMesh](../classes/EditableMesh.md).


[MeshAttribute](MeshAttribute.md) identifies a mesh attribute when calling the batch
methods on [EditableMesh](../classes/EditableMesh.md). Some methods take this enum as an argument to
identify which attribute to operate on.


## Items

### Vertex

The per-element vertex position attribute, storing a [Vector3](../datatypes/Vector3.md)
point in object space for each vertex.


**Value:** 0

### Normal

The per-element surface normal attribute, storing a [Vector3](../datatypes/Vector3.md)
direction used for lighting calculations.


**Value:** 1

### Color

The per-element color attribute, storing a [Color3](../datatypes/Color3.md) value and a
float alpha for each color entry.


**Value:** 2

### UV

The per-element UV attribute, storing a [Vector2](../datatypes/Vector2.md) texture
coordinate for each UV entry.


**Value:** 3

### Face

The face attribute channel, identifying topology elements that connect
vertex positions into triangles.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
