---
title: AdGui.FallbackImageContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AdGui/properties/AdGui.FallbackImageContent
owner: AdGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AdGui.yaml
source_sha256: 5596a996faf81c8268aaf4e18bbfadd1e805e147ef7aee2b2819ced59598a514
member_sha256: 96ab6e11abda3a95832865e3901fd3be61a263a235ce7c252c5c371dbf8f186a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AdGui.FallbackImageContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdGui.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#adgui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SurfaceGuiBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SurfaceGuiBase.md).

### Declaration

```text
AdGui.FallbackImageContent: Content
```

The [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) equivalent of [AdGui.FallbackImage](FallbackImage%20-%20property.md) that
supports asset URIs and [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) objects.

A [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)-typed property that holds the fallback image the
[AdGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdGui.md) displays when no served ad is available. It is the
content-typed backing for [AdGui.FallbackImage](FallbackImage%20-%20property.md) (a legacy
`TextureId` string); writing to either property updates the same
underlying storage. Unlike `FallbackImage`, this property accepts
[asset URIs](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/index.md) and references
to [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) objects. When empty, the [AdGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdGui.md) renders a
default Roblox fallback image instead.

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AdGui#FallbackImageContent) · [Exact member record](../../../Records/Members/1aab77e3ac1eeb601b38.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
