---
title: DragDetector.PermissionPolicy — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DragDetector/properties/DragDetector.PermissionPolicy
owner: DragDetector
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DragDetector.yaml
source_sha256: 92e6c2d5dbaadfdfd750fa1a420fee657804cccc39d4c2a7c1543f0126eb133a
member_sha256: 75d49148d3b6eacbcb92ded1ac1636800bd316b2c311608ce826f07fac3b623a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DragDetector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DragDetector.PermissionPolicy — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DragDetector.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#dragdetector) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ClickDetector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ClickDetector.md).

### Declaration

```text
DragDetector.PermissionPolicy: DragDetectorPermissionPolicy
```

Controls the permission level for which players can interact with the
[DragDetector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DragDetector.md).

Controls the permission level for which players can interact with the
[DragDetector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DragDetector.md). Default is
[DragDetectorPermissionPolicy.Everybody](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DragDetectorPermissionPolicy.md).

**Type:** `DragDetectorPermissionPolicy` — [DragDetectorPermissionPolicy](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DragDetectorPermissionPolicy.md)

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
  "category": "Behavior",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Physics",
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DragDetector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DragDetector#PermissionPolicy) · [Exact member record](../../../Records/Members/daa97f6f62528ea033bf.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
