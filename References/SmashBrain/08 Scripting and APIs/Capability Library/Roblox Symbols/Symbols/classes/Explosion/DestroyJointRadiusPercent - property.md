---
title: Explosion.DestroyJointRadiusPercent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Explosion/properties/Explosion.DestroyJointRadiusPercent
owner: Explosion
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Explosion.yaml
source_sha256: 7dbfbf638c1d190e0fbc8de99092b9ab43a01ee379166d357df8c7110fa67b05
member_sha256: 45dee60c4ac1f1329dd9864d8a93fbb6506913ac81135c0e17f54695465e99fa
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Explosion.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Explosion.DestroyJointRadiusPercent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Explosion.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#explosion) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Explosion.DestroyJointRadiusPercent: float
```

Used to set the proportion of the [Explosion.BlastRadius](BlastRadius%20-%20property.md), between 0
and 1, within which all joints will be destroyed. Anything outside of this
range will only have the [Explosion](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Explosion.md) force applied to it.

Used to set the proportion of the [Explosion.BlastRadius](BlastRadius%20-%20property.md), between 0
and 1, within which all joints will be destroyed. Anything outside of this
range will only have the [Explosion](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Explosion.md) force applied to it.

For example, if [Explosion.BlastRadius](BlastRadius%20-%20property.md) is set to 100 and
DestroyJointRadiusPercent is set to 0.5, any joints within a radius of 50
studs would be broken. Any joints between the ranges of 50 and 100 studs
wouldn't be destroyed, but the [Explosion](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Explosion.md) force would still be
applied to the [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md).

This property allows developers to make [Explosions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Explosion.md)
'non-lethal' to [Humanoids](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) by setting
DestroyJointRadiusPercent to 0. This means the neck joint will not be
broken when characters come into contact with the [Explosion](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Explosion.md).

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
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "AvatarBehavior"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Explosion-DestroyJointRadiusPercent",
  "Custom-Explosion"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Explosion.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Explosion#DestroyJointRadiusPercent) · [Exact member record](../../../Records/Members/e949c226ae848744b459.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
