---
title: PluginDragEvent.MimeType — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginDragEvent/properties/PluginDragEvent.MimeType
owner: PluginDragEvent
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginDragEvent.yaml
source_sha256: 1d6381c9c49d682d3e9ea3cc0e4541392063faa6bcaf7e5444138bb70357a763
member_sha256: 2f10fa7340260e63e35e904d384434967481603f6ee6c34b49c894442d98daa5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginDragEvent.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginDragEvent.MimeType — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginDragEvent.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#plugindragevent) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PluginDragEvent.MimeType: string
```

The MIME type describing the format of the dragged data, such as
`text/plain`.

Identifies the format of [PluginDragEvent.Data](Data%20-%20property.md), corresponding to
the `MimeType` value passed to [Plugin:StartDrag()](../Plugin/StartDrag%20-%20method.md) when the drag
began. This property is read-only and defaults to an empty string.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginDragEvent.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginDragEvent#MimeType) · [Exact member record](../../../Records/Members/34d9876eace8bafb8ca4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
