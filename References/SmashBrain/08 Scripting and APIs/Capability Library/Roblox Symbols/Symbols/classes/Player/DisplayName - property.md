---
title: Player.DisplayName — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Player/properties/Player.DisplayName
owner: Player
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Player.yaml
source_sha256: dae0d1a8e201b3469af11dc317e077b3e08a45245ac7ceb20b777d96c1e7e5f9
member_sha256: c2e65499a4ddd9dbeea347be3911e84f646e787f0c84477cd6006ee78d3330d1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Player.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Player.DisplayName — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#player) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Player.DisplayName: string
```

The display name of the authenticated user associated with the
[Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md).

This property contains the display name of the authenticated user
associated with the [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) object. Unlike
[UserId](UserId%20-%20property.md), display names are non-unique names a player
displays to others.

#### Usage Notes

- Since display names are non-unique, it's possible for two players in a
  single instance to have identical names. If you need a globally unique
  identifier for a player, use [UserId](UserId%20-%20property.md) instead.

- Characters generated with
  [LoadCharacterAsync()](LoadCharacterAsync%20-%20method.md) or by the
  Roblox engine will have their [Humanoid.DisplayName](../Humanoid/DisplayName%20-%20property.md) property
  assigned to the [Player.DisplayName](DisplayName%20-%20property.md) property.

- Display names may have unicode characters in the string. See
  [UTF-8](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/utf8.md) for more information on how to work with strings
  with unicode characters.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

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
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Players"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Player.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Player#DisplayName) · [Exact member record](../../../Records/Members/6ddf7e5711c559b3f664.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
