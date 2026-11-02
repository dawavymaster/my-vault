---
title: LineForce.ApplyAtCenterOfMass — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LineForce/properties/LineForce.ApplyAtCenterOfMass
owner: LineForce
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LineForce.yaml
source_sha256: 3621b2529d3621bfa5615a33b80a305b76a3a2a823124d8f7ffa02905e14c38d
member_sha256: aac33c6f08ec990fc0e41866fbbcc63a465a250a70f1e4e594993f5f8b61f8b3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LineForce.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LineForce.ApplyAtCenterOfMass — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LineForce.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#lineforce) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
LineForce.ApplyAtCenterOfMass: boolean
```

Whether force is applied at the center of mass of the parent assembly.

When `true`, force is applied at the center of mass of the parent assembly
of [Attachment0](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LineForce.md), and the line determining the
direction of the force will start at the said center of mass. When
`false`, force is applied at [Attachment0](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LineForce.md) and
the line determining the direction will also start at
[Attachment0](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LineForce.md).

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
  "category": "LineForce",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LineForce.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LineForce#ApplyAtCenterOfMass) · [Exact member record](../../../Records/Members/bb1d02c83e6aade4cc62.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
