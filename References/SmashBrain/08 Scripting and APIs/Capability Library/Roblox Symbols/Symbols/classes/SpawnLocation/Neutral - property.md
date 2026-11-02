---
title: SpawnLocation.Neutral — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SpawnLocation/properties/SpawnLocation.Neutral
owner: SpawnLocation
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SpawnLocation.yaml
source_sha256: 615e7c2d7b714235679e113c0216bb71fbfd24c03a0595e4b4a17d5a31c9748d
member_sha256: 37f1f7946332183c2ea026de04232095e1e20b625dc8ae6547a9729b079dc1d8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpawnLocation.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SpawnLocation.Neutral — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpawnLocation.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#spawnlocation) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md).

### Declaration

```text
SpawnLocation.Neutral: boolean
```

Whether or not a [SpawnLocation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpawnLocation.md) is affiliated with a specific team.
This means that any [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md), of any [Team](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Team.md), can spawn on it
if this property is set to true.

Whether or not a spawn is affiliated with a specific team. This means that
any [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md), of any [Team](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Team.md), can spawn on it if this property
is set to true.

If Neutral is set to false, only players whose [Player.TeamColor](../Player/TeamColor%20-%20property.md) is
equal to [SpawnLocation.TeamColor](TeamColor%20-%20property.md) can use the
[SpawnLocation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpawnLocation.md).

If [SpawnLocation.AllowTeamChangeOnTouch](AllowTeamChangeOnTouch%20-%20property.md) is true
[Player.Neutral](../Player/Neutral%20-%20property.md) will be set to this property upon contact with the
spawn.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpawnLocation.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SpawnLocation#Neutral) · [Exact member record](../../../Records/Members/bc2d73930e66076986e9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
