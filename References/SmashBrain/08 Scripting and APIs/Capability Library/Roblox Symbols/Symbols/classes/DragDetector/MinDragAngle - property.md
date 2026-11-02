---
title: DragDetector.MinDragAngle — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DragDetector/properties/DragDetector.MinDragAngle
owner: DragDetector
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DragDetector.yaml
source_sha256: 92e6c2d5dbaadfdfd750fa1a420fee657804cccc39d4c2a7c1543f0126eb133a
member_sha256: 57d8443e6802a51ab128e7e7ce356dec8b79c116490248060b8ca3d19c8a2dfd
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DragDetector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DragDetector.MinDragAngle — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DragDetector.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#dragdetector) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [ClickDetector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ClickDetector.md).

### Declaration

```text
DragDetector.MinDragAngle: float
```

Along with [MaxDragAngle](MaxDragAngle%20-%20property.md), impedes the
drag detector's attempts to generate motion.

If this is less than [MaxDragAngle](MaxDragAngle%20-%20property.md),
translation will be clamped within that range.

This is not a constraint; it merely impedes the drag detector's attempts
to generate motion in order to remain within limits. See
[AddConstraintFunction()](AddConstraintFunction%20-%20method.md) to
add custom constraint to a drag.

Only relevant if [DragStyle](DragStyle%20-%20property.md) is
[DragDetectorDragStyle.RotateAxis](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DragDetectorDragStyle.md).

**Type:** `float`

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
  "category": "Drag Limits",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DragDetector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DragDetector#MinDragAngle) · [Exact member record](../../../Records/Members/246781890d58d504d3a6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
