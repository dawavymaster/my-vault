---
title: Player.CharacterRemoving — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Player/events/Player.CharacterRemoving
owner: Player
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Player.yaml
source_sha256: dae0d1a8e201b3469af11dc317e077b3e08a45245ac7ceb20b777d96c1e7e5f9
member_sha256: 440285df70ca0d2208f8054c0144c639178b1fa76448b4d31a2247da4ab9e5a4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Player.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Player.CharacterRemoving — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#player) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Player.CharacterRemoving(character: Model)
```

Fires right before a player's character is removed.

This event fires right before a player's
[Character](Character%20-%20property.md) is removed, such as when the player is
respawning. This can be used alongside the
[CharacterAdded](CharacterAdded%20-%20event.md) event which fires when a
player's character spawns or respawns.

If you instead need to track when a player joins/leaves the experience,
use the events [Players.PlayerAdded](../Players/PlayerAdded%20-%20event.md) and
[Players.PlayerRemoving](../Players/PlayerRemoving%20-%20event.md).

### Parameters

**character** — `Model` — [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An instance of the character that is being removed.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Players"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "spawns-and-despawns"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Player.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Player#CharacterRemoving) · [Exact member record](../../../Records/Members/efe9f3a64b6048d097aa.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
