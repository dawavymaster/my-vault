---
title: Smoke.RiseVelocity — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Smoke/properties/Smoke.RiseVelocity
owner: Smoke
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Smoke.yaml
source_sha256: 21816e30108a250581646e7a9740929d957cb9f68ff63e8473a6bfcc7e5d9cc1
member_sha256: baa3fd3a7754582b2432a50b2ad1f6eff46d82869cc18ba6a2327786a2c8e360
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Smoke.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Smoke.RiseVelocity — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Smoke.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#smoke) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Smoke.RiseVelocity: float
```

Determines the velocity of the smoke particles.

RiseVelocity behaves similarly to [ParticleEmitter.Speed](../ParticleEmitter/Speed%20-%20property.md) and
[Fire.Heat](../Fire/Heat%20-%20property.md): it determines how fast the smoke particles move during
their lifetime. It must be in the range [-25, 25]. Negative values will
cause particles to emit in the bottom (-Y) direction of the parent
[BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md).

When using a [Smoke](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Smoke.md) effect to create fog, set this property to 0.
For large smoke effects, make the rise subtle (2 to 8). For chimneys and
smokestacks, higher values are appropriate.

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": [
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Add-Smoke-to-Fire"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Smoke.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Smoke#RiseVelocity) · [Exact member record](../../../Records/Members/9642f8436f355196f714.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
