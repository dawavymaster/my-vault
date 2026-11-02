---
title: BallSocketConstraint.Restitution — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BallSocketConstraint/properties/BallSocketConstraint.Restitution
owner: BallSocketConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BallSocketConstraint.yaml
source_sha256: eae2d5f44a4bdd19eed2b1d8e12ebce3e43581e19d8457dca7a6cc1e9154209e
member_sha256: b1c3f1d71a861887fe04cd4a0d43b3593bbb275da67b20d564ded7554eb599eb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BallSocketConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BallSocketConstraint.Restitution — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BallSocketConstraint.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#ballsocketconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
BallSocketConstraint.Restitution: float
```

How elastic [Attachments](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) connected by a
`BallSocketConstraint` will be when they reach the end of the range
specified by [UpperAngle](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BallSocketConstraint.md) when
[LimitsEnabled](LimitsEnabled%20-%20property.md) is `true`.

How elastic [Attachments](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) connected by a
`BallSocketConstraint` will be when they reach the end of the range
specified by [UpperAngle](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BallSocketConstraint.md) when
[LimitsEnabled](LimitsEnabled%20-%20property.md) is `true`.
Constrained between 0 and 1.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BallSocketConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BallSocketConstraint#Restitution) · [Exact member record](../../../Records/Members/434ef9a060c7377429e0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
