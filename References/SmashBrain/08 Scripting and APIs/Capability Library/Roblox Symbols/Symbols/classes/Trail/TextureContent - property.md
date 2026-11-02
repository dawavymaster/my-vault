---
title: Trail.TextureContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Trail/properties/Trail.TextureContent
owner: Trail
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Trail.yaml
source_sha256: ab793ac5eec5ddb20b1a08e4cdbd599e1a7d30146794c3064d2a37542ef161d9
member_sha256: aea1cb38d1df6a1d2cd3ff16e4b5143c39febf30e7d411fa2f71f365450f3e52
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Trail.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Trail.TextureContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Trail.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#trail) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Trail.TextureContent: Content
```

The texture displayed on the trail. Supports
[asset URIs](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/index.md).

The texture displayed on the trail. Supports
[asset URIs](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/index.md).

This property is the [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) equivalent of
[Texture](Texture%20-%20property.md). Assigning `TextureContent` updates
`Texture`.

If this property is set to [Content.none](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md), the trail displays as
a solid plane colored by its [Color](Color%20-%20property.md) property. The
appearance of the texture can be further modified by
[Color](Color%20-%20property.md) and [Transparency](Transparency%20-%20property.md).
Scaling of the texture is determined by the distance between
[Attachment0](Attachment0%20-%20property.md) and
[Attachment1](Attachment1%20-%20property.md), as well as
[TextureMode](TextureMode%20-%20property.md),
[TextureLength](TextureLength%20-%20property.md), and
[WidthScale](WidthScale%20-%20property.md).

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
  "category": "Appearance",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Trail.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Trail#TextureContent) · [Exact member record](../../../Records/Members/ec01e53636e8a2949a4e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
