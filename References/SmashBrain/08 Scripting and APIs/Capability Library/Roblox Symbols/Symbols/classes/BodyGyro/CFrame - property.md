---
title: BodyGyro.CFrame — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BodyGyro/properties/BodyGyro.CFrame
owner: BodyGyro
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BodyGyro.yaml
source_sha256: 0cdc577067c8393c0cc37a663099f9b36ffe902a9e35183147e58c2e9e6acae0
member_sha256: b3fd0eafeb11c0eb530e162d2d43ec8c9e30b1d92885f37c9dfbe4de877449a5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyGyro.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BodyGyro.CFrame — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BodyGyro.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#bodygyro) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Deprecated"]`.

**Owner deprecation notice:**

This object is deprecated and should not be used for new work. Use
[AlignOrientation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AlignOrientation.md) instead, and see the
[legacy conversion notes](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/physics/mover-constraints.md).

Owner declared inheritance: [BodyMover](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BodyMover.md).

### Declaration

```text
BodyGyro.CFrame: CFrame
```

Determines the target orientation (translational component ignored).

This property (not to be confused with [BasePart.CFrame](../BasePart/CFrame%20-%20property.md)) determines
the target orientation towards which torque will be exerted. Since
[BodyGyro](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BodyGyro.md) does not apply translational force, the
translational/positional component of the [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) is ignored.
Consider using one of the following CFrame constructors in setting this
property: [CFrame.fromAxisAngle()](../../datatypes/CFrame/fromAxisAngle%20-%20constructor.md),
[CFrame.fromEulerAnglesXYZ()](../../datatypes/CFrame/fromEulerAnglesXYZ%20-%20constructor.md), or
[CFrame.fromEulerAnglesYXZ()](../../datatypes/CFrame/fromEulerAnglesYXZ%20-%20constructor.md).

**Type:** `CFrame` — [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)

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
  "category": "Goals",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Physics"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyGyro.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BodyGyro#CFrame) · [Exact member record](../../../Records/Members/eb7e0e281bf6e3413402.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
