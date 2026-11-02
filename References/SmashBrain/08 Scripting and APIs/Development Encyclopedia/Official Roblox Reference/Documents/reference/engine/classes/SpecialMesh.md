---
title: SpecialMesh — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SpecialMesh.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpecialMesh.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SpecialMesh

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpecialMesh.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The [SpecialMesh](SpecialMesh.md) object applies a mesh to a [BasePart](BasePart.md) depending
on the [MeshType](SpecialMesh.md) property.


The [SpecialMesh](SpecialMesh.md) object applies a mesh to a [BasePart](BasePart.md) depending
on the [MeshType](SpecialMesh.md) property. A number of options are
available.

- **Brick** - A block shape, equivalent to a [BlockMesh](BlockMesh.md)
- **Cylinder** - A cylinder, identical to a [Part](Part.md) with a
  [Part.Shape](Part.md) of 'Cylinder'
- **FileMesh** - A user uploaded Mesh, equivalent to [FileMesh](FileMesh.md) that a
  texture can be applied to using the [FileMesh.TextureId](FileMesh.md) property
- **Head** - A character head shape
- **Sphere** - A sphere shape, similar to a [Part](Part.md) with a
  [Part.Shape](Part.md) of 'Ball' but can be freely resized on all axis
- **Wedge** - A wedge shape, identical to a [WedgePart](WedgePart.md)
- **Torso** - A block with sloped sides, due to be deprecated

Note, each [SpecialMesh.MeshType](SpecialMesh.md) will scale differently when using
[DataModelMesh.Scale](DataModelMesh.md), for more information on this please see the page
on [DataModelMesh.Scale](DataModelMesh.md). The SpecialMesh object also exposes the
[DataModelMesh.Offset](DataModelMesh.md) property.

It is important to remember that when using a SpecialMesh, only the appearance
of a part changes. The collision model of the part remains the same. For
example, a character will not be able to walk correctly over a mesh as the
mesh geometry is not taken into account.

#### SpecialMesh vs MeshPart

There are currently two ways of using a developer created mesh. They are using
a SpecialMesh with the [SpecialMesh.FileType](SpecialMesh.md) set to 'FileMesh', or by
using a [MeshPart](MeshPart.md). Although, on the whole, the [MeshPart](MeshPart.md) object
has superseded the SpecialMesh there are some differences developers should be
aware of.

- [BasePart.Material](BasePart.md) displays correctly on the mesh when using a
  [MeshPart](MeshPart.md) and not when using a SpecialMesh
- [MeshParts](MeshPart.md) include the [MeshPart.CollisionFidelity](MeshPart.md)
  property, meaning the collision model of a [MeshPart](MeshPart.md) can be set to
  resemble the geometry of the mesh. The SpecialMesh object by contrast, uses
  the parent [BaseParts](BasePart.md) collision model
- The mesh of a [MeshPart](MeshPart.md) scales on all axis depending on the
  [Size](BasePart.md) property of the [MeshPart](MeshPart.md), the mesh of a
  SpecialMesh does not
- The SpecialMesh object includes the [Offset](DataModelMesh.md) and
  [Scale](DataModelMesh.md) properties whereas
  [MeshParts](MeshPart.md) do not
- The [MeshId](FileMesh.md) property of a [SpecialMesh](SpecialMesh.md) can be
  changed by a [Script](Script.md) or [LocalScript](LocalScript.md) during runtime. The
  [MeshId](MeshPart.md) property of a [MeshPart](MeshPart.md) can not.


**Inherits:** [FileMesh](FileMesh.md)

**Memory Category:** BaseParts

**Code Samples:** ["Mesh-Offset-and-Scale", "Mesh-VertexColor"]

## Properties

### SpecialMesh.MeshType

Determines the type of mesh that will be applied to the [BasePart](BasePart.md)
the [SpecialMesh](SpecialMesh.md) is parented to.


The mesh that the [SpecialMesh](SpecialMesh.md)object applies to the
[BasePart](BasePart.md) depends on the MeshType property. A number of options are
available.

- **Brick** - A block shape, equivalent to a [BlockMesh](BlockMesh.md)
- **Cylinder** - A cylinder, identical to a [Part](Part.md) with a
  [Part.Shape](Part.md) of 'Cylinder'
- **FileMesh** - A user uploaded Mesh, equivalent to [FileMesh](FileMesh.md) that
  a texture can be applied to using the [FileMesh.TextureId](FileMesh.md)
  property
- **Head** - A character head shape
- **Sphere** - A sphere shape, similar to a [Part](Part.md) with a
  [Part.Shape](Part.md) of 'Ball' but can be freely resized on all axis
- **Wedge** - A wedge shape, identical to a [WedgePart](WedgePart.md)
- **Torso** - A block with sloped sides, due to be deprecated

Note, each MeshType will scale differently when using
[DataModelMesh.Scale](DataModelMesh.md), for more information on this please see the
page on [DataModelMesh.Scale](DataModelMesh.md).


**Code Samples:** ["Mesh-VertexColor"]

**Type:** MeshType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#specialmesh) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
