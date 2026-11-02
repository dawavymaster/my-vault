---
title: SpawnLocation.Duration — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SpawnLocation/properties/SpawnLocation.Duration
owner: SpawnLocation
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SpawnLocation.yaml
source_sha256: 615e7c2d7b714235679e113c0216bb71fbfd24c03a0595e4b4a17d5a31c9748d
member_sha256: 07ec6ae17398704774d1e191b12297f2cad4fe8954b52bb5c3545808df233430
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpawnLocation.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SpawnLocation.Duration — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpawnLocation.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#spawnlocation) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md).

### Declaration

```text
SpawnLocation.Duration: int
```

The length of time, in seconds, that a [ForceField](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ForceField.md) will be applied
to a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) character spawning at this [SpawnLocation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpawnLocation.md). If
Duration is zero, the [ForceField](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ForceField.md) is never created, and it will not
trigger the [Instance.DescendantAdded](../Instance/DescendantAdded%20-%20event.md) or
[Instance.ChildAdded](../Instance/ChildAdded%20-%20event.md) events.

The length of time, in seconds, that a [ForceField](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ForceField.md) will be applied
to a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) character spawning at this [SpawnLocation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpawnLocation.md). If
Duration is zero, the [ForceField](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ForceField.md) is never created, and it will not
trigger the [Instance.DescendantAdded](../Instance/DescendantAdded%20-%20event.md) or
[Instance.ChildAdded](../Instance/ChildAdded%20-%20event.md) events.

This default value of this property is 10 seconds.

The duration feature allows developers to easily give
[Players](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) protection from 'spawn killing' which can be a
frustrating experience for players. Note, [ForceFields](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ForceField.md)
will only protect users from [Explosions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Explosion.md) and weapons that
use [Humanoid:TakeDamage()](../Humanoid/TakeDamage%20-%20method.md) to deal damage or otherwise check for a
[ForceField](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ForceField.md).

**Type:** `int`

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
  "category": "Forcefield",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic",
    "Players"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "SpawnLocation-ForceField"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpawnLocation.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SpawnLocation#Duration) · [Exact member record](../../../Records/Members/e442c2d18c26fb12a3f2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
