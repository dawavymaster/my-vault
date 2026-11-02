---
title: SlidingBallConstraint.Restitution — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SlidingBallConstraint/properties/SlidingBallConstraint.Restitution
owner: SlidingBallConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SlidingBallConstraint.yaml
source_sha256: b5ce698df9ec28233b836b89864812d174b1af65ed873d6b232f808a5bef5a62
member_sha256: 0b14d6f10a69d94099b7535a5f1babc5e78080c95223176b9e331c5dc657e107
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SlidingBallConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SlidingBallConstraint.Restitution — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SlidingBallConstraint.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#slidingballconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md).

### Declaration

```text
SlidingBallConstraint.Restitution: float
```

The elasticity of the constraint's [Attachments](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) when
they reach the end of the range specified by
[UpperLimit](UpperLimit%20-%20property.md) and
[LowerLimit](LowerLimit%20-%20property.md), assuming
[LimitsEnabled](LimitsEnabled%20-%20property.md) is set to true.

The elasticity of the constraint's [Attachments](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) when
they reach the end of the range specified by
[UpperLimit](UpperLimit%20-%20property.md) and
[LowerLimit](LowerLimit%20-%20property.md), assuming
[LimitsEnabled](LimitsEnabled%20-%20property.md) is set to true.
The valid range is between 0&ndash;1.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SlidingBallConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SlidingBallConstraint#Restitution) · [Exact member record](../../../Records/Members/c41db762516183ec3de3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
