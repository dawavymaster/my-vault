---
title: Players.PlayerAdded — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Players/events/Players.PlayerAdded
owner: Players
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Players.yaml
source_sha256: c7a3719b9687885cd322b592f941378d666b7dac7e6ffa475567b60820526362
member_sha256: 1d3c695a32902b108514a509aa5a2ef051763ff8373a601383138c5c02c12b89
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Players.PlayerAdded — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Players.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#players) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Players.PlayerAdded(player: Player)
```

Fires when a player enters the experience.

This event fires when a player enters the experience, such as loading the
player's saved [GlobalDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) data.

This can be used alongside the [Players.PlayerRemoving](PlayerRemoving%20-%20event.md) event, which
fires when a player is about to leave the experience. For instance, if you
would like print a message every time a new player joins or leaves:

```lua
local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
	print(player.Name .. " joined the experience!")
end)

Players.PlayerRemoving:Connect(function(player, reason)
	print(player.Name .. " left the experience! Reason: " .. tostring(exitReason))
end)
```

If you want to track when a player's character is added or removed from
the experience, such as when a player respawns or dies, you can use the
[Player.CharacterAdded](../Player/CharacterAdded%20-%20event.md) and [Player.CharacterRemoving](../Player/CharacterRemoving%20-%20event.md)
functions.

Note that this event does not work as expected in a solo playtest mode
because the player is created before scripts run that connect to
[PlayerAdded](PlayerAdded%20-%20event.md). To handle this case, as well as
cases in which the script is added into the experience after a player
enters, create an `onPlayerAdded()` function that you can call to handle a
player's entrance.

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An instance of the player that joined the experience.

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
  "Players-PlayerAdded1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Players#PlayerAdded) · [Exact member record](../../../Records/Members/2a024265d81de5d37e6a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
