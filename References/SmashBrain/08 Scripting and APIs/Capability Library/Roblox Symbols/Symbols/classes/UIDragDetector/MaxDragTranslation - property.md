---
title: UIDragDetector.MaxDragTranslation — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIDragDetector/properties/UIDragDetector.MaxDragTranslation
owner: UIDragDetector
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIDragDetector.yaml
source_sha256: 63e9ff0dff42c110460a744693e3a765a2956315b8516c0a27a701b90ea8ffa1
member_sha256: 54fa5bd093d1b427d384e5ef36094e7468f616177aa30122933219d5d4a62194
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIDragDetector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIDragDetector.MaxDragTranslation — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIDragDetector.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uidragdetector) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIComponent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIComponent.md).

### Declaration

```text
UIDragDetector.MaxDragTranslation: UDim2
```

Along with [MinDragTranslation](MinDragTranslation%20-%20property.md),
impedes the detector's attempts to generate linear/planar motion.

If the corresponding [Offset](../../datatypes/UDim/Offset%20-%20property.md) and/or
[Scale](../../datatypes/UDim/Scale%20-%20property.md) values are greater than those of
[MinDragTranslation](MinDragTranslation%20-%20property.md) in all
dimensions, linear/planar translation will be clamped within the range of
[MinDragTranslation](MinDragTranslation%20-%20property.md) and
[MaxDragTranslation](MaxDragTranslation%20-%20property.md).

This is not a constraint; it merely impedes the detector's attempts to
generate motion in order to remain within limits. See
[AddConstraintFunction()](AddConstraintFunction%20-%20method.md) to
add custom constraint to a drag.

Only relevant if [DragStyle](DragStyle%20-%20property.md) is
[UIDragDetectorDragStyle.TranslateLine](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIDragDetectorDragStyle.md) or
[UIDragDetectorDragStyle.TranslatePlane](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIDragDetectorDragStyle.md).

**Type:** `UDim2` — [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIDragDetector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIDragDetector#MaxDragTranslation) · [Exact member record](../../../Records/Members/837f6a0f366c29392b6f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
