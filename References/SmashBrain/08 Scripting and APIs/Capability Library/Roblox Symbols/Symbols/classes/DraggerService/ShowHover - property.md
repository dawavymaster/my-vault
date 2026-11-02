---
title: DraggerService.ShowHover — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DraggerService/properties/DraggerService.ShowHover
owner: DraggerService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DraggerService.yaml
source_sha256: 9d4b43aac51e424ce3c4fb2b495782f14b2839d0b896d8d1bb261b27248a7238
member_sha256: 52b39c19c8fa2222e25baa7377b948870574bc223631e1f7255034c22cce267d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DraggerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DraggerService.ShowHover — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DraggerService.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#draggerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DraggerService.ShowHover: boolean
```

Whether a highlight is drawn over the object currently under the cursor.

When `true`, draggers draw a highlight over the object beneath the cursor
to indicate what a drag would affect. When `false`, no hover highlight is
shown and [DraggerService.AnimateHover](AnimateHover%20-%20property.md),
[DraggerService.HoverThickness](HoverThickness%20-%20property.md), and
[DraggerService.HoverAnimateFrequency](HoverAnimateFrequency%20-%20property.md) have no visible effect.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DraggerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DraggerService#ShowHover) · [Exact member record](../../../Records/Members/234c712a221d7c778a85.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
