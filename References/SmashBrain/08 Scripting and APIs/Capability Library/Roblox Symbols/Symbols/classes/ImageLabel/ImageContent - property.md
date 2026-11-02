---
title: ImageLabel.ImageContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ImageLabel/properties/ImageLabel.ImageContent
owner: ImageLabel
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ImageLabel.yaml
source_sha256: c6d304503c990788624a92f8a2f389e2133a1b573748bbb8fa4a894aa43f33c5
member_sha256: ed29f814df733a5fb6daf5ec536bdc29945ce5d6099af80521b26d936eea8554
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageLabel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ImageLabel.ImageContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageLabel.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#imagelabel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiLabel.md).

### Declaration

```text
ImageLabel.ImageContent: Content
```

The image content displayed by the UI element. Supports
[asset URIs](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/index.md) and
[EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) objects.

This property should hold an
[asset URI](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/index.md) or a reference
to an [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) object.

The asset URI can reference a decal or image uploaded to Roblox. It
functions identically to [Decal.Texture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Decal.md) with regards to loading the
image.

The rendered image will be colorized using
[ImageButton.ImageColor3](../ImageButton/ImageColor3%20-%20property.md). It is possible to make the image render
as tiled, scaled to fit, or 9-sliced, by adjusting the
[ImageButton.ScaleType](../ImageButton/ScaleType%20-%20property.md) property.

**Type:** `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageLabel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ImageLabel#ImageContent) · [Exact member record](../../../Records/Members/b68b4b20da3507e00582.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
