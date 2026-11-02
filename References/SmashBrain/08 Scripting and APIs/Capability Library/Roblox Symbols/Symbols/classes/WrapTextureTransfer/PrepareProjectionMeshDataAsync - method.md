---
title: WrapTextureTransfer:PrepareProjectionMeshDataAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WrapTextureTransfer/methods/WrapTextureTransfer:PrepareProjectionMeshDataAsync
owner: WrapTextureTransfer
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WrapTextureTransfer.yaml
source_sha256: 5c4dc3c59155879f5aa910800097f9acb99a211db1d5720cb607cf06e6586f93
member_sha256: 1cb4edf8b1ece2bd76260ad157b521597a16049a3bc9e647e2ab0e33fde7f1a9
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapTextureTransfer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WrapTextureTransfer:PrepareProjectionMeshDataAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#wraptexturetransfer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
WrapTextureTransfer:PrepareProjectionMeshDataAsync() -> ()
```

Prepares and caches projection data for using this
[WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md) with projected [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md)
operations.

Prepares this [WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md) for use as the
`projectionSource` in [EditableImage:DrawImageProjected()](../EditableImage/DrawImageProjected%20-%20method.md) and
[EditableImage:SampleImageProjected()](../EditableImage/SampleImageProjected%20-%20method.md). This method takes no
parameters, yields until preparation completes, and returns no value.

This allows projected texture editing, such as painting makeup on a
player's current head, without creating an [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) from the
target asset or requiring permission to create one. The prepared data is
cached internally; it is not returned to scripts and cannot be inspected,
converted to [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md), or published.

The [WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md) must be parented to a [Decal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Decal.md) whose
parent is a [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) with mesh content and a valid
[WrapTarget](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTarget.md) child. This hierarchy must be in the data model.
Configure [WrapTextureTransfer.ReferenceCageMeshContent](ReferenceCageMeshContent%20-%20property.md),
[WrapTextureTransfer.UVMinBound](UVMinBound%20-%20property.md), and
[WrapTextureTransfer.UVMaxBound](UVMaxBound%20-%20property.md) as needed before calling this
method.

The prepared data combines the target mesh's positions, normals, and
triangle connectivity within the region covered by the transfer with the
transferred UVs computed from the current cage configuration and UV
bounds. The geometry is scaled to match the target [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md)'s
current [BasePart.Size](../BasePart/Size%20-%20property.md). Projection positions and directions use the
target MeshPart's local space.

Preparation is reused across projected image operations while the data
remains valid. Changes to the target mesh or its size, cage configuration,
UV bounds, or hierarchy invalidate the cached data. Call this method again
after such a change. Both projection methods raise an error if preparation
has not completed successfully or the cached data has been invalidated.
Passing an [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) to those methods does not require this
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

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "AvatarAppearance",
    "DynamicGeneration"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapTextureTransfer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WrapTextureTransfer#PrepareProjectionMeshDataAsync) · [Exact member record](../../../Records/Members/5557251a2e01229eeb60.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
