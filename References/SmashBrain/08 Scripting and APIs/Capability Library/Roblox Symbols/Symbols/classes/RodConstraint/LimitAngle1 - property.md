---
title: RodConstraint.LimitAngle1 — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RodConstraint/properties/RodConstraint.LimitAngle1
owner: RodConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RodConstraint.yaml
source_sha256: 7adfa83863da663efc1cd4215932ff55aaf5243ca76ffa8ae51c56c3238bab25
member_sha256: 7672a4939c7731b9886939064a2e1b035fc30569052833bb8accd8410c5160a5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RodConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RodConstraint.LimitAngle1 — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RodConstraint.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#rodconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
RodConstraint.LimitAngle1: float
```

The maximum angle between the rod and
[Attachment1](../Constraint/Attachment1%20-%20property.md) when
[LimitsEnabled](LimitsEnabled%20-%20property.md) is true.

This property determines the maximum angle between the rod and
[Attachment1](../Constraint/Attachment1%20-%20property.md) when
[LimitsEnabled](LimitsEnabled%20-%20property.md) is true.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RodConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RodConstraint#LimitAngle1) · [Exact member record](../../../Records/Members/6445cac0865ba97f3000.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
