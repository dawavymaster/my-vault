---
title: UniversalConstraint.MaxAngle — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UniversalConstraint/properties/UniversalConstraint.MaxAngle
owner: UniversalConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UniversalConstraint.yaml
source_sha256: a5c8535dfbf89da65ddaa2f2a6bb42dec1318ac1ceebe6e96cfb5522771c162f
member_sha256: e95649609910899f2747720e5b0af0cd51fda86c6a9ee8c33253fda3eeffb0dd
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniversalConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UniversalConstraint.MaxAngle — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UniversalConstraint.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#universalconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
UniversalConstraint.MaxAngle: float
```

The max angle, in degrees, of the constraint's limiting cone.

This property determines the max angle, in degrees, of the constraint's
limiting cone, formed from [Attachment0](../Constraint/Attachment0%20-%20property.md) and
its primary axis. The default value is 45 degrees.

In order for this property to take affect, the constraint's
[LimitsEnabled](LimitsEnabled%20-%20property.md) property must be
set to true.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniversalConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UniversalConstraint#MaxAngle) · [Exact member record](../../../Records/Members/6dbd3646b4f51ed65e15.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
