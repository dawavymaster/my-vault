---
title: CylindricalConstraint.CurrentAngle — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CylindricalConstraint/properties/CylindricalConstraint.CurrentAngle
owner: CylindricalConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CylindricalConstraint.yaml
source_sha256: 3ec78c8c985476f1e87848f058574cf5a7b58f9eeec6ccf4713834ad15096f10
member_sha256: cf7ce71626be4185ebd9d05167da48258fdc5ad1983c11530ceb223f40d5e963
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylindricalConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CylindricalConstraint.CurrentAngle — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CylindricalConstraint.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#cylindricalconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SlidingBallConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SlidingBallConstraint.md).

### Declaration

```text
CylindricalConstraint.CurrentAngle: float
```

Signed angle (in degrees) between the reference axis and the secondary
axis of [Attachment1](../Constraint/Attachment1%20-%20property.md) around the rotation
axis.

Signed angle (in degrees) between the reference axis and the secondary
axis of [Attachment1](../Constraint/Attachment1%20-%20property.md) around the rotation
axis. Valid range between -180 and 180.

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Derived",
  "serialization": {
    "can_load": false,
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylindricalConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CylindricalConstraint#CurrentAngle) · [Exact member record](../../../Records/Members/bed24b4c2e1572348362.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
