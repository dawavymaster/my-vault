---
title: UIDragDetector.DragSpace — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIDragDetector/properties/UIDragDetector.DragSpace
owner: UIDragDetector
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIDragDetector.yaml
source_sha256: 63e9ff0dff42c110460a744693e3a765a2956315b8516c0a27a701b90ea8ffa1
member_sha256: b7857b64d1b44567ad7f64a14be111880234e35895965c2065f95cd001aec6dd
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIDragDetector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIDragDetector.DragSpace — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIDragDetector.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uidragdetector) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIComponent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIComponent.md).

### Declaration

```text
UIDragDetector.DragSpace: UIDragDetectorDragSpace
```

Sets the paradigm which defines the space of inputs/outputs from a custom
drag function.

Only applies if a custom drag function is registered through
[SetDragStyleFunction()](SetDragStyleFunction%20-%20method.md) or
[AddConstraintFunction()](AddConstraintFunction%20-%20method.md).
Sets the paradigm which defines the space of the registered function's
inputs/outputs.

For example, if the detector's parent [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) is a child of a
parent [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) that's rotated:

- Returning a [UDim2.fromOffset(1, 0)](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) from a registered function
  with this property set to [UIDragDetectorDragSpace.Parent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIDragDetectorDragSpace.md) will
  move the detector's parent [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) to the right by 1 pixel in
  the local space affected by its parent's rotation.

- Returning a [UDim2.fromOffset(1, 0)](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) from a registered function
  with this property set to [UIDragDetectorDragSpace.LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIDragDetectorDragSpace.md)
  will move the detector's parent [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) to the right by 1
  pixel in the space of the [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

**Type:** `UIDragDetectorDragSpace` — [UIDragDetectorDragSpace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIDragDetectorDragSpace.md)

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIDragDetector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIDragDetector#DragSpace) · [Exact member record](../../../Records/Members/a6a21167a46448c6dd49.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
