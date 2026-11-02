---
title: AlignOrientation.LookAtPosition — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AlignOrientation/properties/AlignOrientation.LookAtPosition
owner: AlignOrientation
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AlignOrientation.yaml
source_sha256: 747e15c75eaebece0f6807b983e50fac48d58e02867590bb6c17f9870d755981
member_sha256: 3ea0a6e4ca3bc2accbfbe787804197c6d93c59f1fe11a9d353f79547fb5738e8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignOrientation.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AlignOrientation.LookAtPosition — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AlignOrientation.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#alignorientation) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
AlignOrientation.LookAtPosition: Vector3
```

A [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) world space location toward which the primary axis
will attempt to align.

A [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) world space location toward which the primary axis
will attempt to align. This is only active when
[AlignType](AlignType%20-%20property.md) is set to
[PrimaryAxisLookAt](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AlignType.md) and [Mode](Mode%20-%20property.md)
is set to [OneAttachment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/OrientationAlignmentMode.md).

**Type:** `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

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
  "category": "TargetOrientation",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Physics"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignOrientation.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AlignOrientation#LookAtPosition) · [Exact member record](../../../Records/Members/6f63c84581f08cda1bfc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
