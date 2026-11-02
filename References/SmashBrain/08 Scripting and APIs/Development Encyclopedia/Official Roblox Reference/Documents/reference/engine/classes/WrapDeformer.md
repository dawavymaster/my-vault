---
title: WrapDeformer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/WrapDeformer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapDeformer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WrapDeformer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapDeformer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Allows for the real-time deformation of a [MeshPart](MeshPart.md).


The [WrapDeformer](WrapDeformer.md) object provides a low-resolution cage mesh that pairs
with a [WrapTarget](WrapTarget.md) sibling to deform a parent [MeshPart](MeshPart.md). The
[MeshPart](MeshPart.md) geometry is deformed according to the displacement between
pairs of [WrapTarget](WrapTarget.md) cage mesh vertices and [WrapDeformer](WrapDeformer.md) cage
mesh vertices. Cage mesh vertices are paired based on UV equivalence.

[WrapDeformer](WrapDeformer.md) may be used with avatars or on distinct
[MeshParts](MeshPart.md), as long as [WrapTarget](WrapTarget.md) children are present
for the parent [MeshParts](MeshPart.md). [WrapDeformer](WrapDeformer.md) is similar to
[WrapLayer](WrapLayer.md) but doesn't require layered clothing and can directly deform
[MeshParts](MeshPart.md) for publishing.


**Inherits:** [BaseWrap](BaseWrap.md)

**Memory Category:** Instances

## Methods

### WrapDeformer:CreateEditableMeshAsync

Returns an [EditableMesh](EditableMesh.md) (currently unskinned) equivalent to the
deformed parent mesh.


Constructs and returns an [EditableMesh](EditableMesh.md) corresponding to the
deformed parent mesh geometry. This method respects all updates made to
the deformation inputs prior to the request. It also sets the returned
result's [FixedSize](EditableMesh.md) to `true`.


**Returns**

- result (`EditableMesh`): An [EditableMesh](EditableMesh.md) matching the deformed parent mesh geometry,
with its [FixedSize](EditableMesh.md) set to `true`.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### WrapDeformer:GetDeformedCFrameAsync

Returns a [CFrame](../datatypes/CFrame.md) deformed comparably to the [MeshPart](MeshPart.md).


Returns a [CFrame](../datatypes/CFrame.md) deformed by the same deformation field used
for the geometry of the parent [MeshPart](MeshPart.md). This method is useful for
the placement of accessories.

The input and output [CFrame](../datatypes/CFrame.md) are both in the space of the parent
[MeshPart](MeshPart.md); only position (not rotation) will be deformed. This
method respects all updates made to the deformation inputs prior to the
request.


**Parameters**

- originalCFrame (`CFrame`): The [CFrame](../datatypes/CFrame.md), expressed in the local space of the parent
[MeshPart](MeshPart.md), whose position is deformed.


**Returns**

- result (`CFrame`): A [CFrame](../datatypes/CFrame.md) in the parent [MeshPart](MeshPart.md) space with its
position displaced by the same deformation field applied to the parent
mesh; rotation is unchanged.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### WrapDeformer:SetCageMeshContent

Sets the cage mesh used to deform against a sibling [WrapTarget](WrapTarget.md)
cage mesh.


Sets the cage mesh used to deform the parent [MeshPart](MeshPart.md) in
conjunction with a sibling [WrapTarget](WrapTarget.md) cage mesh. The `content`
parameter should represent a Roblox mesh asset ID or an
[EditableMesh](EditableMesh.md) reference in your [DataModel](DataModel.md).


**Parameters**

- content (`Content`): A Roblox mesh asset ID or an [EditableMesh](EditableMesh.md) reference specifying
the cage mesh to deform against the sibling [WrapTarget](WrapTarget.md).


- cageOrigin (`CFrame?`): An optional [CFrame](../datatypes/CFrame.md), in the parent [MeshPart](MeshPart.md) space,
that sets the cage's [CageOrigin](BaseWrap.md). When
omitted, the existing [CageOrigin](BaseWrap.md) is left
unchanged.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#wrapdeformer) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
