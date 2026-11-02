---
title: DraggerService.PivotSnapToGeometry — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DraggerService/properties/DraggerService.PivotSnapToGeometry
owner: DraggerService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DraggerService.yaml
source_sha256: 9d4b43aac51e424ce3c4fb2b495782f14b2839d0b896d8d1bb261b27248a7238
member_sha256: cbc9d627ada0c6fe269b99507b44fcd20afa6407dec24eed0e3ef00d05b72813
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DraggerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DraggerService.PivotSnapToGeometry — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DraggerService.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#draggerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DraggerService.PivotSnapToGeometry: boolean
```

Whether an object's pivot snaps to points on nearby geometry while it is
being edited.

When `true`, dragging an object's pivot snaps it to points on surrounding
geometry (for example vertices, edges, and face centers). When `false`,
the pivot moves freely.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "RobloxScriptSecurity",
    "write": "RobloxScriptSecurity"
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DraggerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DraggerService#PivotSnapToGeometry) · [Exact member record](../../../Records/Members/e4979522639edef926fb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
