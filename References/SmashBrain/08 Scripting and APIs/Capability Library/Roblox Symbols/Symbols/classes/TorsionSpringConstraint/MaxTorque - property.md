---
title: TorsionSpringConstraint.MaxTorque — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TorsionSpringConstraint/properties/TorsionSpringConstraint.MaxTorque
owner: TorsionSpringConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TorsionSpringConstraint.yaml
source_sha256: b6c5f64d531e64e7452942b99afbb2be72a689cb0cb2b2434d08d9401ede55d7
member_sha256: a9d9eafbc2e3a53dc9fbd6b2f869fe63734bb35b0896bb66dac0a2ea9e35fc2f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TorsionSpringConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TorsionSpringConstraint.MaxTorque — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TorsionSpringConstraint.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#torsionspringconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
TorsionSpringConstraint.MaxTorque: float
```

The maximum allowable torque provided by the torsion spring.

This property determines the maximum torque supported by the torsion
spring. Defaults to 1000.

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
  "category": "Spring",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TorsionSpringConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TorsionSpringConstraint#MaxTorque) · [Exact member record](../../../Records/Members/473c7eae1e07b44a1ad7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
