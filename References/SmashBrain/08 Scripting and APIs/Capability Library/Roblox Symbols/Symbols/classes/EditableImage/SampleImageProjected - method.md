---
title: EditableImage:SampleImageProjected — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EditableImage/methods/EditableImage:SampleImageProjected
owner: EditableImage
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EditableImage.yaml
source_sha256: 3b0b5c47634272300b9c4cf9e547706057b1189de8871af167ed381569c99067
member_sha256: 5d35de3a2ad74fb4e2e9395c546d189f613a8593c932446f9df983fb36c9b82d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableImage.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EditableImage:SampleImageProjected — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#editableimage) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
EditableImage:SampleImageProjected(projectionSource: Object, sourceTexture: EditableImage, projectionConfig: Dictionary, brushConfig: Dictionary) -> ()
```

Projects pixels from a texture into this `EditableImage` using an
[EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) or prepared [WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md).

Projects the pixels in `sourceTexture`, using the geometry and UV mapping
of `projectionSource`, onto this `EditableImage`. `projectionSource`
accepts an [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) or a [WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md). This is
the inverse of
[DrawImageProjected()](DrawImageProjected%20-%20method.md): it reads
from the mesh texture and writes the sampled pixels into this image in
place.

Only mesh surfaces facing the projector and within the projection volume
are sampled. When multiple mesh surfaces project to the same destination
pixel, the closest surface is used. This makes the method suitable for
sampling a brush-sized region, modifying it in place, and then using
[DrawImageProjected()](DrawImageProjected%20-%20method.md) to write
it back onto a texture.

When passing a [WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md), first call
[WrapTextureTransfer:PrepareProjectionMeshDataAsync()](../WrapTextureTransfer/PrepareProjectionMeshDataAsync%20-%20method.md) and wait for
it to complete successfully.

### Parameters

**projectionSource** — `Object` — [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) or prepared [WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md) that
maps `sourceTexture` onto the surface being sampled.

**sourceTexture** — `EditableImage` — [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The `EditableImage` from which pixels are sampled.

**projectionConfig** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Projection configuration dictionary containing the following key-value
pairs:

- `Direction` ([Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)) where the projector is facing.
- `Position` ([Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)) as the projector position in local
  space with respect to the mesh.
- `Size` ([Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)) as the size of the projector. The **X**
  and **Y** components specify its dimensions, while the **Z**
  component specifies the projection depth.
- `Up` ([Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)) as the up vector of the projector in local
  space with respect to the mesh.

**brushConfig** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Brush configuration dictionary containing the following key-value
pairs:

- `AlphaBlendType` ([ImageAlphaType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ImageAlphaType.md)) which determines how the
  sampled alpha values are blended.
- `ColorBlendType` ([ImageCombineType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ImageCombineType.md)) which determines how the
  sampled color values are blended.
- `FadeAngle` (number) as the angle in degrees at which the projection
  begins to fade based on the surface normal. A value of `180` applies
  no normal-angle fade.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "DynamicGeneration"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableImage.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EditableImage#SampleImageProjected) · [Exact member record](../../../Records/Members/3a1f9d54c4222fc60a76.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
