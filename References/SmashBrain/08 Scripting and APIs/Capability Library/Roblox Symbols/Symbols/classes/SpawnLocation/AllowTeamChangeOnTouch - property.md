---
title: SpawnLocation.AllowTeamChangeOnTouch — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SpawnLocation/properties/SpawnLocation.AllowTeamChangeOnTouch
owner: SpawnLocation
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SpawnLocation.yaml
source_sha256: 615e7c2d7b714235679e113c0216bb71fbfd24c03a0595e4b4a17d5a31c9748d
member_sha256: 68b5097048801598b60319c2012c3f2ba3ceaf6ca30c8250d6656526bd2b34a4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpawnLocation.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SpawnLocation.AllowTeamChangeOnTouch — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpawnLocation.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#spawnlocation) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md).

### Declaration

```text
SpawnLocation.AllowTeamChangeOnTouch: boolean
```

Allows a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) to join the team by touching the
[SpawnLocation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpawnLocation.md). When set to true, if a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) character
comes into contact with the [SpawnLocation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpawnLocation.md), the player's
[Player.TeamColor](../Player/TeamColor%20-%20property.md) will be set to [SpawnLocation.TeamColor](TeamColor%20-%20property.md).

Allows a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) to join the team by touching the
[SpawnLocation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpawnLocation.md). When set to true, if a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) character
comes into contact with the [SpawnLocation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpawnLocation.md), the player's
[Player.TeamColor](../Player/TeamColor%20-%20property.md) will be set to [SpawnLocation.TeamColor](TeamColor%20-%20property.md).
[Player.Neutral](../Player/Neutral%20-%20property.md) will also be set to [SpawnLocation.Neutral](Neutral%20-%20property.md)
upon contact, meaning a player can also become neutral by touching a spawn
location.

This will not function when [SpawnLocation.Enabled](Enabled%20-%20property.md) is set to false.

#### Making Checkpoints

This feature is often used to make checkpoints in obstacle courses or
similar games.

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
  "category": "Teams",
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
  "SpawnLocation-Checkpoints"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpawnLocation.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SpawnLocation#AllowTeamChangeOnTouch) · [Exact member record](../../../Records/Members/4ce9d3d40a73968bd909.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
