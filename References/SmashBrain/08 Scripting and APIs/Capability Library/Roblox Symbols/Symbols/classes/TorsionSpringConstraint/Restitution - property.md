---
title: TorsionSpringConstraint.Restitution — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TorsionSpringConstraint/properties/TorsionSpringConstraint.Restitution
owner: TorsionSpringConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TorsionSpringConstraint.yaml
source_sha256: b6c5f64d531e64e7452942b99afbb2be72a689cb0cb2b2434d08d9401ede55d7
member_sha256: 7401f3b28215422767f52211fa8107c8d0857710b971505626c84c330b87196a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TorsionSpringConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TorsionSpringConstraint.Restitution — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TorsionSpringConstraint.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#torsionspringconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
TorsionSpringConstraint.Restitution: float
```

The restitution coefficient of the cone constraint.

This property defines how elastic [Attachments](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) connected
by a [TorsionSpringConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TorsionSpringConstraint.md) are when they reach the end of the
range specified by [MaxAngle](MaxAngle%20-%20property.md), when
[LimitEnabled](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TorsionSpringConstraint.md) is true. The
value defaults to 0 and can be any floating number within the range of 0
and 1.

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
  "category": "Limits",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TorsionSpringConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TorsionSpringConstraint#Restitution) · [Exact member record](../../../Records/Members/0c2c0616f1a40c3fa6a5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
