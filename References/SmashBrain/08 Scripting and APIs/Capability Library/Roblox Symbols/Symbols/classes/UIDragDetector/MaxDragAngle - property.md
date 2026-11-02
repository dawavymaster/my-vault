---
title: UIDragDetector.MaxDragAngle — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIDragDetector/properties/UIDragDetector.MaxDragAngle
owner: UIDragDetector
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIDragDetector.yaml
source_sha256: 63e9ff0dff42c110460a744693e3a765a2956315b8516c0a27a701b90ea8ffa1
member_sha256: b543930be64b81dbac00d51fcb0835fa4c488757fc097d4cc882141ed077bdc7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIDragDetector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIDragDetector.MaxDragAngle — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIDragDetector.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uidragdetector) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIComponent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIComponent.md).

### Declaration

```text
UIDragDetector.MaxDragAngle: float
```

Along with [MinDragAngle](MinDragAngle%20-%20property.md), impedes the
detector's attempts to generate rotational motion.

If this property is greater than
[MinDragAngle](MinDragAngle%20-%20property.md), rotation will be clamped
within the range of [MinDragAngle](MinDragAngle%20-%20property.md) and
[MaxDragAngle](MaxDragAngle%20-%20property.md). Positive values impede
clockwise rotation while negative values impede counterclockwise rotation.

This is not a constraint; it merely impedes the detector's attempts to
generate motion in order to remain within limits. See
[AddConstraintFunction()](AddConstraintFunction%20-%20method.md) to
add custom constraint to a drag.

Only relevant if [DragStyle](DragStyle%20-%20property.md) is
[UIDragDetectorDragStyle.Rotate](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIDragDetectorDragStyle.md).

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIDragDetector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIDragDetector#MaxDragAngle) · [Exact member record](../../../Records/Members/7c1991dd3f7cd57844ac.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
