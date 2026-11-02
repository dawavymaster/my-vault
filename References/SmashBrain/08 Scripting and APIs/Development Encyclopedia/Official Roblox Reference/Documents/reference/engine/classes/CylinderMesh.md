---
title: CylinderMesh — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CylinderMesh.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylinderMesh.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CylinderMesh

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylinderMesh.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The CylinderMesh object applies a 'cylinder' mesh to the [BasePart](BasePart.md) it
is parented to.


The CylinderMesh object applies a 'cylinder' mesh to the [BasePart](BasePart.md) it
is parented to.

## What does a CylinderMesh do?

A CylinderMesh gives the [BasePart](BasePart.md) it was applied to a cylinder shaped
mesh.

The mesh applied gives the same appearance as that due to the
[SpecialMesh.MeshType](SpecialMesh.md) of a [SpecialMesh](SpecialMesh.md) being set to 'Cylinder'
or [Part.Shape](Part.md) being set to 'Cylinder'. However, unlike those two
cases, it is orientated so that the height of the cylinder is along the
[BasePart](BasePart.md) Y axis.

The dimensions of the mesh scale relative to the [BasePart.Size](BasePart.md) of the
[BasePart](BasePart.md). This scale is uniformly along the [BasePart](BasePart.md) Y axis
and maintaining a 1:1 ratio for the part's X and Z axis, using the lowest
value. This means the [BasePart](BasePart.md) can be resized normally, but the cross
section of the cylinder will always remain a circle and cannot be stretched or
compressed.

Note as the CylinderMesh object does not include a texture the
[DataModelMesh.VertexColor](DataModelMesh.md) property does not do anything.

## Why use a CylinderMesh?

The advantage of using a mesh over setting the [Part.Shape](Part.md) property of
a part to 'Cylinder' is that the [DataModelMesh.Scale](DataModelMesh.md) and
[DataModelMesh.Offset](DataModelMesh.md) properties are exposed. These allow the position
and dimensions of the mesh that is displayed to be changed without changing
the [BasePart.Position](BasePart.md) or [BasePart.Size](BasePart.md) of the [Part](Part.md) the
mesh is parented to.

The key difference between a CylinderMesh or a [SpecialMesh](SpecialMesh.md) with
[SpecialMesh.MeshType](SpecialMesh.md) set to 'Cylinder' is the orientation of the
cylinder mesh. With a CylinderMesh, the height of the cylinder is aligned with
the height (Y axis) of the part. With a [SpecialMesh](SpecialMesh.md) (or [Part](Part.md)
with [Part.Shape](Part.md) set to 'Cylinder'), the height of the cylinder is
aligned with the X axis.


**Inherits:** [BevelMesh](BevelMesh.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This class is deprecated, and `Class.CylinderMesh|CylinderMeshes` are no
longer supported. Do not use it for new work.


**Memory Category:** BaseParts

**Code Samples:** ["CylinderMesh-Instantiation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
