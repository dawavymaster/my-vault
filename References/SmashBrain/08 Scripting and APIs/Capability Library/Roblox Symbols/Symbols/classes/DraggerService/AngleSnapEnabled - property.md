---
title: DraggerService.AngleSnapEnabled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DraggerService/properties/DraggerService.AngleSnapEnabled
owner: DraggerService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DraggerService.yaml
source_sha256: 9d4b43aac51e424ce3c4fb2b495782f14b2839d0b896d8d1bb261b27248a7238
member_sha256: 9be2931cf81917cc1e5bcdeef1a6b7b6db78b3b0ae9eb9735639423f4caea890
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DraggerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DraggerService.AngleSnapEnabled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DraggerService.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#draggerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DraggerService.AngleSnapEnabled: boolean
```

Whether rotation drags snap to multiples of
[DraggerService.AngleSnapIncrement](AngleSnapIncrement%20-%20property.md).

When `true`, rotating an object with a dragger snaps the rotation to
multiples of [DraggerService.AngleSnapIncrement](AngleSnapIncrement%20-%20property.md). When `false`,
rotation is continuous and the increment has no effect.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DraggerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DraggerService#AngleSnapEnabled) · [Exact member record](../../../Records/Members/d07b15df96c92bb3eb15.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
