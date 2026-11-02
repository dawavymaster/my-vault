---
title: BasePart.Position — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BasePart/properties/BasePart.Position
owner: BasePart
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BasePart.yaml
source_sha256: f5d0f480c5d10d86fd1a197ce1594cc54e5f6308679975e1a28235704c4f4e1e
member_sha256: 86db449d608f2aa624310ef94ec42fc1382a6051d082e14f23f05680c024d7fc
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePart.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BasePart.Position — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#basepart) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [PVInstance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVInstance.md).

### Declaration

```text
BasePart.Position: Vector3
```

Describes the position of the part in the world.

The `Position` property describes the coordinates of a part using a
[Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md). It reflects the position of the part's
[CFrame](CFrame%20-%20property.md), however it can also be set.

When setting this property, any [Welds](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Weld.md) or
[Motor6Ds](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Motor6D.md) connected to this part will have the matching
[C0](../JointInstance/C0%20-%20property.md) or [C1](../JointInstance/C1%20-%20property.md) property
updated to allow the part to move relative to any other parts it is joined
to. [WeldConstraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WeldConstraint.md) will also be temporarily
disabled and re-enabled during the move.

**Type:** `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Hidden",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Transform",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePart.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BasePart#Position) · [Exact member record](../../../Records/Members/9377d1601e14fc83621b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
