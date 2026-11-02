---
title: ImageHandleAdornment.ImageContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ImageHandleAdornment/properties/ImageHandleAdornment.ImageContent
owner: ImageHandleAdornment
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ImageHandleAdornment.yaml
source_sha256: 1450c9202589d19cabd7c3f367f7d951e2e64543be76145d6816e2755289286b
member_sha256: d8537ae8574eb1fff7e0f06ea7ffdc756056979a9cd576c0d90ec30a456ec8db
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageHandleAdornment.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ImageHandleAdornment.ImageContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageHandleAdornment.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#imagehandleadornment) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [HandleAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md).

### Declaration

```text
ImageHandleAdornment.ImageContent: Content
```

The image content displayed by this adornment.

Sets the image displayed by this adornment as a [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) value.
It is the backing content for [ImageHandleAdornment.Image](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageHandleAdornment.md) and
defaults to `rbxasset://textures/SurfacesDefault.png`. The rendered image
is tinted by the inherited [HandleAdornment.Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md) property and
affected by [HandleAdornment.Transparency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md).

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
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic",
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ImageHandleAdornment.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ImageHandleAdornment#ImageContent) · [Exact member record](../../../Records/Members/0b4e50bbc09174eb7c63.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
