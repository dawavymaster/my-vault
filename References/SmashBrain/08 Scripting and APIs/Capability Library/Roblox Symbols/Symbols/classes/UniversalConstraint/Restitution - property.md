---
title: UniversalConstraint.Restitution — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UniversalConstraint/properties/UniversalConstraint.Restitution
owner: UniversalConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UniversalConstraint.yaml
source_sha256: a5c8535dfbf89da65ddaa2f2a6bb42dec1318ac1ceebe6e96cfb5522771c162f
member_sha256: 127eb84d675e72535f5d4adeaa645190b1467caf138d141f4c18eb8bbafaf738
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniversalConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UniversalConstraint.Restitution — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UniversalConstraint.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#universalconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
UniversalConstraint.Restitution: float
```

The restitution coefficient of the cone constraint.

This property determines the restitution of the two
[Attachments](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) connected by the
[UniversalConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UniversalConstraint.md) when they reach the end of the range specified
by [MaxAngle](MaxAngle%20-%20property.md). The value defaults to 0
and can be any floating number in the range of 0 to 1. Only applies when
[LimitsEnabled](LimitsEnabled%20-%20property.md) is set to true.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniversalConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UniversalConstraint#Restitution) · [Exact member record](../../../Records/Members/bc45c1ab4b02c2e8f73c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
