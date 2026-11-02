---
title: AlignOrientation.PrimaryAxisOnly — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AlignOrientation/properties/AlignOrientation.PrimaryAxisOnly
owner: AlignOrientation
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AlignOrientation.yaml
source_sha256: 747e15c75eaebece0f6807b983e50fac48d58e02867590bb6c17f9870d755981
member_sha256: 0a0e85d4933dd996a8fe951f4cd81069b0d07abe6a43cc29650a3f0fae435097
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignOrientation.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AlignOrientation.PrimaryAxisOnly — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AlignOrientation.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#alignorientation) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
AlignOrientation.PrimaryAxisOnly: boolean
```

Determines how the constraint's axes are affected by torque.

Determines how the constraint's axes are affected by torque. If `false`
(default), the constraint will apply torque about all 3&nbsp;axes to
achieve alignment. If `true`, torque will only occur when the primary axes
become misaligned.

Enabling [PrimaryAxisOnly](PrimaryAxisOnly%20-%20property.md) also
enables the [AlignType](AlignType%20-%20property.md) property.

### Deprecation notice

This property is deprecated. Depending on your usage case, set
[AlignType](AlignType%20-%20property.md) directly to
[PrimaryAxisParallel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AlignType.md),
[PrimaryAxisPerpendicular](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AlignType.md) or
[PrimaryAxisLookAt](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AlignType.md) instead.

**Type:** `boolean`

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
  "category": "AlignOrientation",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Physics"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AlignOrientation.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AlignOrientation#PrimaryAxisOnly) · [Exact member record](../../../Records/Members/8049c14ba07d4e092ce5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
