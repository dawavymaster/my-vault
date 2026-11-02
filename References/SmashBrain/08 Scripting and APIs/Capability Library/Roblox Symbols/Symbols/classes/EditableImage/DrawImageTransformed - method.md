---
title: EditableImage:DrawImageTransformed — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EditableImage/methods/EditableImage:DrawImageTransformed
owner: EditableImage
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EditableImage.yaml
source_sha256: 3b0b5c47634272300b9c4cf9e547706057b1189de8871af167ed381569c99067
member_sha256: 40543b0ba37190af133b74ac7cd89c1cfefa82cafda8e277cd22d0bf5b45f6ff
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableImage.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EditableImage:DrawImageTransformed — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#editableimage) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
EditableImage:DrawImageTransformed(position: Vector2, scale: Vector2, rotation: float, image: EditableImage, options: Dictionary?) -> ()
```

Draws an image into this `EditableImage` with transformations including
scaling and rotation, placing it at the specified position.

This method lets you draw an `EditableImage` into this `EditableImage`
with transformations applied, such as scaling and rotation. The position
parameter specifies where the pivot point of the source image will be
placed on this image after transformations. Positions outside the canvas
bounds are allowed such that only part of the new image is drawn.

### Parameters

**position** — `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Position in pixels where the pivot point of the source image will be
placed on this image.

**scale** — `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Scaling factors for the source image along the X and Y axes.

**rotation** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The rotation angle in degrees, applied around the pivot point of the
source image.

**image** — `EditableImage` — [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The source `EditableImage` to be drawn into this image.

**options** — `Dictionary?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional dictionary for additional configuration:

- `CombineType`: Specifies how the pixels of the source image blend
  with those of the destination. Default is
  [ImageCombineType.AlphaBlend](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ImageCombineType.md).
- `SamplingMode`: Specifies the sampling method (e.g. `Default` for
  bilinear or `Pixelated` for nearest neighbor). Default is
  [ResamplerMode.Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ResamplerMode.md).
- `PivotPoint`: Specifies the pivot point within the source image for
  scaling and rotation. Default is the center of the source image
  (i.e. `Image.Size / 2`).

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "EditableImage-DrawImageTransformed",
  "EditableImage-DrawImageTransformed-Crop"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EditableImage.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EditableImage#DrawImageTransformed) · [Exact member record](../../../Records/Members/f1693fb23dd5fdcf5697.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
