---
title: WrapTextureTransfer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/WrapTextureTransfer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapTextureTransfer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WrapTextureTransfer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapTextureTransfer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

[WrapTextureTransfer](WrapTextureTransfer.md) allows a parent [Decal](Decal.md) to be wrapped around
its parent [MeshPart](MeshPart.md) based on the cage of its [WrapTarget](WrapTarget.md).


WrapTextureTransfer provides an alternative projection mode for [Decal](Decal.md)
where this [Decal](Decal.md) is fit to the parent [MeshPart](MeshPart.md) based on it's
CageMesh provided in [WrapTarget](WrapTarget.md).

This is useful as it allows fitting of Decals to a wide variety of differently
shaped MeshParts that share a similar WrapTarget CageMesh topology. By
authoring textures that are in the WrapTarget UV space, these textures can be
reused across many different MeshParts with different texture layouts.

- DataModel Structure
  - [MeshPart](MeshPart.md)
    - [WrapTarget](WrapTarget.md)
    - [Decal](Decal.md)
      - [WrapTextureTransfer](WrapTextureTransfer.md)

A way to visualize how this works is to imagine the Decals textures on the
WrapTarget CageMesh, which is wrapped around the MeshPart. These textures are
then projected from the CageMesh onto the MeshPart surface. Geometry that is
internal to the MeshPart, or that is not covered by the CageMesh, will not
receive any projected decal textures. Segmented regions of the target
[MeshPart](MeshPart.md) are used to improve projection quality near holes or
boundaries in the CageMesh.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### WrapTextureTransfer.ReferenceCageMeshContent

An optional reference mesh used for pruning and validating the target
cage.


The reference cage mesh is the cage mesh that the texture was authored
for. This target cage mesh defined in [WrapTarget](WrapTarget.md) is pruned against
this `ReferenceCageMeshContent`. If the target cage mesh contains vertices
or faces that are not present in the reference cage mesh, these vertices
and faces are removed from the target cage mesh before performing the
texture transfer. If there are no shared UVs between
`ReferenceCageMeshContent` and cage mesh defined in [WrapTarget](WrapTarget.md),
the texture transfer fails.

When not defined, the cage in [WrapTarget](WrapTarget.md) in ancestor
[MeshPart](MeshPart.md) is used for transfer without any pruning or validation.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### WrapTextureTransfer.UVMaxBound

Determines the maximum bound of the UV space to include in the transfer.


Determines the maximum bound of the UV space to include in the transfer.
Areas of the cage mesh with UV values greater than the maximum bound
aren't included when applying the texture.

The Decal textures apply to the parent [MeshPart](MeshPart.md) with the textures
scaling linearly between UVMinBound and UVMaxBound.

When set to default -inf, the maximum UV value is used from WrapTarget's
cage.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### WrapTextureTransfer.UVMinBound

Determines the minimum bound of the UV space to include in the transfer.


Determines the minimum bound of the UV space to include in the transfer.
Areas of the cage mesh with UV values smaller than the minimum bound
aren't included when applying the texture.

The Decal textures apply to the parent [MeshPart](MeshPart.md) with the textures
scaling linearly between UVMinBound and UVMaxBound.

When set to default inf, uses the minimum UV value from WrapTarget's cage.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

## Methods

### WrapTextureTransfer:PrepareProjectionMeshDataAsync

Prepares and caches projection data for using this
[WrapTextureTransfer](WrapTextureTransfer.md) with projected [EditableImage](EditableImage.md)
operations.


Prepares this [WrapTextureTransfer](WrapTextureTransfer.md) for use as the
`projectionSource` in [EditableImage:DrawImageProjected()](EditableImage.md) and
[EditableImage:SampleImageProjected()](EditableImage.md). This method takes no
parameters, yields until preparation completes, and returns no value.

This allows projected texture editing, such as painting makeup on a
player's current head, without creating an [EditableMesh](EditableMesh.md) from the
target asset or requiring permission to create one. The prepared data is
cached internally; it is not returned to scripts and cannot be inspected,
converted to [Content](../datatypes/Content.md), or published.

The [WrapTextureTransfer](WrapTextureTransfer.md) must be parented to a [Decal](Decal.md) whose
parent is a [MeshPart](MeshPart.md) with mesh content and a valid
[WrapTarget](WrapTarget.md) child. This hierarchy must be in the data model.
Configure [WrapTextureTransfer.ReferenceCageMeshContent](WrapTextureTransfer.md),
[WrapTextureTransfer.UVMinBound](WrapTextureTransfer.md), and
[WrapTextureTransfer.UVMaxBound](WrapTextureTransfer.md) as needed before calling this
method.

The prepared data combines the target mesh's positions, normals, and
triangle connectivity within the region covered by the transfer with the
transferred UVs computed from the current cage configuration and UV
bounds. The geometry is scaled to match the target [MeshPart](MeshPart.md)'s
current [BasePart.Size](BasePart.md). Projection positions and directions use the
target MeshPart's local space.

Preparation is reused across projected image operations while the data
remains valid. Changes to the target mesh or its size, cage configuration,
UV bounds, or hierarchy invalidate the cached data. Call this method again
after such a change. Both projection methods raise an error if preparation
has not completed successfully or the cached data has been invalidated.
Passing an [EditableMesh](EditableMesh.md) to those methods does not require this
preparation.

Use `pcall()` to handle preparation errors, including invalid hierarchy,
unavailable mesh or cage data, failed UV transfer, or inputs changing
during preparation. Only perform projected image operations after the call
succeeds.

For example, with the head, decal, images, reference cage content, UV
bounds, and brush configurations already defined:

```lua
local projectionTransfer = Instance.new("WrapTextureTransfer")
projectionTransfer.ReferenceCageMeshContent = referenceCageContent
projectionTransfer.UVMinBound = makeupUVMin
projectionTransfer.UVMaxBound = makeupUVMax
projectionTransfer.Parent = makeupDecal
makeupDecal.Parent = playerHead

local success, errorMessage = pcall(function()
    projectionTransfer:PrepareProjectionMeshDataAsync()
end)

if not success then
    warn("Failed to prepare makeup projection: " .. tostring(errorMessage))
    return
end

makeupTexture:DrawImageProjected(projectionTransfer, projection, brushConfig)
sampledBrush:SampleImageProjected(
    projectionTransfer,
    makeupTexture,
    projection,
    sampleBrushConfig
)
```


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance", "DynamicGeneration"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#wraptexturetransfer) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
