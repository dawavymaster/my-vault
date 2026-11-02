---
title: DataModelMesh — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DataModelMesh.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModelMesh.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataModelMesh

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModelMesh.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The DataModelMesh is an abstract class from which mesh classes descend.


The DataModelMesh is an abstract class from which mesh classes descend.

Mesh classes are objects that, when parented to [BaseParts](BasePart.md)
alter the appearance of the part to that of a predefined mesh. Note, they only
alter the appearance of the part and not the physics/collision boundaries of
the part. Developers looking to apply a mesh to a part that alters the part's
collision should use [MeshParts](MeshPart.md).

Note the [MeshPart](MeshPart.md) and [CharacterMesh](CharacterMesh.md) classes do not descend
from DataModelMesh.


**Inherits:** [Instance](Instance.md)

**Descendants:** [BevelMesh](BevelMesh.md), [FileMesh](FileMesh.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

## Properties

### DataModelMesh.Offset

The Offset of a mesh determines the relative position from the
[BasePart.Position](BasePart.md) of a [BasePart](BasePart.md) that the mesh will be
displayed at.


The Offset of a mesh determines the distance from the
[BasePart.Position](BasePart.md) of a [BasePart](BasePart.md) that the mesh will be
displayed.

#### How to use mesh offset

The Offset property changes the relative position the mesh will be
rendered at. For example, an offset of 0, 5, 0 will cause the mesh to be
displayed 5 studs above the position of the [BasePart](BasePart.md).

The position of the [BasePart](BasePart.md) remains unchanged, meaning the
physics collision box of the part will remain in the same location. This
is demonstrated in the image below where the green outline (a
[SelectionBox](https://create.roblox.com/docs/reference/engine/classes/SelectionBox.md%29) shows the extents of the [BasePart](BasePart.md).

#### Other uses for mesh offset

There are a number of interesting uses for the mesh offset property.

- Offset and [DataModelMesh.Scale](DataModelMesh.md) can be animated using
  [TweenService](TweenService.md) relatively inexpensively as the engine does not
  need to make any physics/collision calculations as the [BasePart](BasePart.md)
  is not moved.
- Changing the relationship between the mesh and its collision extents
  (determined by the [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29)


**Code Samples:** ["Mesh-Offset-and-Scale"]

**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### DataModelMesh.Scale

The Scale of a mesh determines the size of the mesh relative to its
original dimensions.


The Scale of a mesh determines the size of the mesh relative to its
original dimensions.

#### How to use mesh scale

The scale property works slightly differently depending on the type of
mesh being used. Note the size of the [BasePart](BasePart.md) remains unchanged,
meaning the physics collision box of the part will remain the same.

- [SpecialMesh](SpecialMesh.md) objects with [SpecialMesh.FileType](SpecialMesh.md) set to
  'FileMesh' scale relative to the original dimensions of the mesh when it
  was uploaded to Roblox
- [BlockMesh](BlockMesh.md) objects or [SpecialMesh](SpecialMesh.md) objects with
  [SpecialMesh.FileType](SpecialMesh.md) set to 'Brick', 'Wedge' or 'Sphere' scale
  uniformly relative to the [BasePart.Size](BasePart.md) of their parent
- [CylinderMesh](CylinderMesh.md) objects or [SpecialMesh](SpecialMesh.md) objects with
  [SpecialMesh.FileType](SpecialMesh.md) set to 'Cylinder' scale relative to the
  [BasePart.Size](BasePart.md) of their parent. Uniformly for the cylinders
  height axis and maintaining a 1:1 ratio for the length and width of the
  cylinder, using the lowest value.
- [SpecialMesh](SpecialMesh.md) objects with [SpecialMesh.FileType](SpecialMesh.md) set to
  'Head' currently scale in a non standard manner. Developers should not
  rely on this as there are plans to change this behavior.
- [SpecialMesh](SpecialMesh.md) objects with [SpecialMesh.FileType](SpecialMesh.md) set to
  'Torso' scale in a non standard manner. Developers should not rely on
  this as there are plans to deprecate this mesh type.

#### Mesh scale demonstration

The above behavior can be seen in the following demonstration images.

Linear scaling relative to part size for 'Brick', 'Wedge' and 'Sphere'
meshes.

Linear scaling relative to original uploaded mesh for 'FileMesh' meshes

Non-uniform constrained scaling for 'Cylinder' meshes

#### Other uses for mesh scale

There are a number of interesting uses for the mesh offset property.

- [DataModelMesh.Offset](DataModelMesh.md) and Scale can be animated using
  [TweenService](TweenService.md) relatively inexpensively as the engine does not
  need to make any physics/collision calculations as the [BasePart](BasePart.md)
  is not changed.
- Changing the relationship between the mesh and its collision extents
  (determined by the [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29)


**Code Samples:** ["Mesh-Offset-and-Scale"]

**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### DataModelMesh.VertexColor

Changes the hue of a mesh's texture, used with [FileMesh.TextureId](FileMesh.md).


**VertexColor** determines the hue change of the
[Texture](FileMesh.md) of a [FileMesh](FileMesh.md). Note that this
property is a [Vector3](../datatypes/Vector3.md) rather than a [Color3](../datatypes/Color3.md); to
convert, use the [Color3.R](../datatypes/Color3.md), [Color3.G](../datatypes/Color3.md), and
[Color3.B](../datatypes/Color3.md) properties.

Although this property allows basic modification of a texture, changing a
texture entirely provides more control. See [MeshPart](MeshPart.md) for more
details.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#datamodelmesh) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
