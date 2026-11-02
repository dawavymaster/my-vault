---
title: ImageButton.ScaleType — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ImageButton/properties/ImageButton.ScaleType
owner: ImageButton
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ImageButton.yaml
source_sha256: a759144ea458d57ceacd82724571b2370e299c670c8123af1031b8e82e5f40c9
member_sha256: 217ca82246fe980090bbb6c46ade4c8a575959550ccff115a9cd85b004f20aac
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageButton.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ImageButton.ScaleType — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageButton.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#imagebutton) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md).

### Declaration

```text
ImageButton.ScaleType: ScaleType
```

Determines how an image will scale if displayed in a UI element whose size
differs from the source image.

This property determines in what way the [Image](Image%20-%20property.md)
property is rendered when the UI element's absolute size differs from the
source image's size.

By default, this property is
[Enum.ScaleType.Stretch](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScaleType.md) which will simply
stretch/compact the image dimensions so it fits the UI element's space
exactly. Since transparent pixels are set to black when uploading to
Roblox, transparent images should apply alpha blending to avoid a blackish
outline around scaled images.

For [ScaleType.Slice](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScaleType.md), when scaling up, the corners will remain the
source image size. The edges of the image will stretch to the width/height
of the image. Finally, the center of the image will stretch to fill the
center area of the image. To learn more about 9‑sliced images, see
[UI 9‑Slice Design](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/9-slice.md).

For [ScaleType.Tile](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScaleType.md), the size of each image tile is determined by
the [TileSize](TileSize%20-%20property.md) property.

**Type:** `ScaleType` — [ScaleType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScaleType.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Image",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageButton.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ImageButton#ScaleType) · [Exact member record](../../../Records/Members/3cb3e4629661860445bd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
