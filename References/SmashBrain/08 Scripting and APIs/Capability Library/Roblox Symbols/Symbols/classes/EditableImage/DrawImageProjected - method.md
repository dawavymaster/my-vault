---
title: EditableImage:DrawImageProjected — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EditableImage/methods/EditableImage:DrawImageProjected
owner: EditableImage
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EditableImage.yaml
source_sha256: 3b0b5c47634272300b9c4cf9e547706057b1189de8871af167ed381569c99067
member_sha256: e12b6ab3b7bf9f408d620f5831470751e6da4632b6328ac1356bc46f7e1bb49a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableImage.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EditableImage:DrawImageProjected — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#editableimage) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
EditableImage:DrawImageProjected(projectionSource: Object, projection: Dictionary, brushConfig: Dictionary) -> ()
```

Projects another `EditableImage` onto a surface using an
[EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) or prepared [WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md) and stores
the result on this `EditableImage`.

Projects another `EditableImage` onto the surface defined by
`projectionSource` and stores the result on this `EditableImage` using the
source's UV mapping and the specified projection and brush configuration.
`projectionSource` accepts an [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) or a
[WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md).

When passing a [WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md), first call
[WrapTextureTransfer:PrepareProjectionMeshDataAsync()](../WrapTextureTransfer/PrepareProjectionMeshDataAsync%20-%20method.md) and wait for
it to complete successfully.

### Parameters

**projectionSource** — `Object` — [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) or prepared [WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md) that
provides the geometry and UV mapping for projection.

**projection** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Projection configuration dictionary including the following key-value
pairs:

- `Direction` ([Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)) where the projector is facing.
- `Position` ([Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)) as the position in local space with
  respect to the mesh.
- `Size` ([Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)) as the size of the projector.
- `Up` ([Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)) as the up vector of the projector in local
  space with respect to the mesh.

**brushConfig** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Brush configuration dictionary including the following key-value
pairs:

- `AlphaBlendType` ([ImageAlphaType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ImageAlphaType.md)) which determines how this
  projection will blend alpha values.
- `ColorBlendType` ([ImageCombineType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ImageCombineType.md)) which determines how this
  projection will blend color values.
- `Decal` (`EditableImage`) as the image used for projection.
- `FadeAngle` (number) as the angle in degrees for the projection
  edges to start to fall off. The projection will be fully faded out
  at 90 degrees. An angle of 0 means fading starts immediately at 0
  degrees and an angle of 90 means no fading but instead a hard edge
  at 90 degrees. An angle of 70 degrees would mean the projection
  starts to fade at 70 degrees and is fully faded out at 90 degrees.
- `BlendIntensity` (number) as the value between `0` and `1` which
  controls how much of the projection is blended into the resulting
  image.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableImage.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EditableImage#DrawImageProjected) · [Exact member record](../../../Records/Members/19f713ddd1203f2b23f7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
