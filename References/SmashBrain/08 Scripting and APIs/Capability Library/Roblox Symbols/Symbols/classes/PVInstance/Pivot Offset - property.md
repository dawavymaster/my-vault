---
title: PVInstance.Pivot Offset — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PVInstance/properties/PVInstance.Pivot Offset
owner: PVInstance
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PVInstance.yaml
source_sha256: b185af51e4554fd56cd25968c160248123330fed488d4a602901d78d9de30687
member_sha256: 1ab3e04ac1e83baed8f2e4a56667ff04c211bbcdee96496e55a9f6ba638514d3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PVInstance.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PVInstance.Pivot Offset — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVInstance.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#pvinstance) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PVInstance.Pivot Offset: CFrame
```

Editor-only property that displays and edits the pivot's [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)
relative to the instance, moving only the pivot and leaving the instance
in place.

Editor-only property, shown in the Studio Properties window as **Pivot
Position** and **Pivot Orientation** under **Pivot**. It is the
[CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) of the pivot relative to the instance's own frame.

Changing it from the Properties window moves the pivot relative to the
instance while leaving the instance in place, unlike `Origin`, which moves
the whole instance. For a [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md), the offset defaults to the
identity [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md), so the pivot coincides with the part's center.
For a [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md), this property appears only when the model has a
[PrimaryPart](../Model/PrimaryPart%20-%20property.md); it then reflects and edits that
part's [PivotOffset](../BasePart/PivotOffset%20-%20property.md), and
[Model:GetPivot()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) aliases the primary part's pivot.

Not available to scripts; scripts read and write the equivalent through
the concrete class, such as [BasePart.PivotOffset](../BasePart/PivotOffset%20-%20property.md).

**Type:** `CFrame` — [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated",
    "NotScriptable"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Pivot",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PVInstance.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PVInstance#Pivot%20Offset) · [Exact member record](../../../Records/Members/238eb4de77c8091a4a72.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
