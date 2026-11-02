---
title: SpawnLocation — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SpawnLocation.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpawnLocation.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SpawnLocation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SpawnLocation.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

[SpawnLocations](SpawnLocation.md), or "spawns" determine where a
[Player](Player.md) respawns when they die. They can be configured to allow only
certain players to use each spawn, using [Teams](Team.md). They also control
how [ForceFields](ForceField.md) are set up for newly-spawned players.


SpawnLocations, or "spawns" determine where a [Player](Player.md) respawns when
they die. They can be configured to allow only certain players to use each
spawn, using [Teams](Team.md). They also control how
[ForceFields](ForceField.md) are set up for newly-spawned players.

SpawnLocations can be used as checkpoints, such as in an obstacle course,
using the [SpawnLocation.AllowTeamChangeOnTouch](SpawnLocation.md) property, so that when
a player touches it, they will change teams to the SpawnLocation's team. In
this case, only the first [Team](Team.md) should have [Team.AutoAssignable](Team.md)
set to true, else players will not start at the first checkpoint.

Note if a SpawnLocation is added to the [Workspace](Workspace.md) in Studio with
[SpawnLocation.Neutral](SpawnLocation.md) set to false a Team will be created
corresponding to [SpawnLocation.TeamColor](SpawnLocation.md) if it does not already exist.
This behavior does not occur when spawns are created in-game using a
[Script](Script.md) or if the properties of the SpawnLocation are changed after
already being added. It is recommended that developers always set up their
teams manually and not rely on this behavior.

## Spawning Rules

There are several rules that come into play for a given SpawnLocation when a
player respawns:

- When [SpawnLocation.Neutral](SpawnLocation.md) is set to false only
  [Players](Player.md) with [Player.TeamColor](Player.md) matching
  [SpawnLocation.TeamColor](SpawnLocation.md) will respawn above it
- When [SpawnLocation.Neutral](SpawnLocation.md) is set to true any Player can spawn above
  it regardless of [SpawnLocation.TeamColor](SpawnLocation.md)
- If multiple eligible spawns are available to a [Player](Player.md), a random one
  will be chosen
- Players will spawn at different points on top of a SpawnLocation, but
  currently, they may still spawn on top of each other if they spawn right
  after one and other

See also:

- If you'd like to configure how long it takes for a player to respawn, take a
  look at the [RespawnTime](Players.md) property


**Inherits:** [Part](Part.md)

**Memory Category:** BaseParts

**Code Samples:** ["SpawnLocation-Checkpoints"]

## Properties

### SpawnLocation.AllowTeamChangeOnTouch

Allows a [Player](Player.md) to join the team by touching the
[SpawnLocation](SpawnLocation.md). When set to true, if a [Player](Player.md) character
comes into contact with the [SpawnLocation](SpawnLocation.md), the player's
[Player.TeamColor](Player.md) will be set to [SpawnLocation.TeamColor](SpawnLocation.md).


Allows a [Player](Player.md) to join the team by touching the
[SpawnLocation](SpawnLocation.md). When set to true, if a [Player](Player.md) character
comes into contact with the [SpawnLocation](SpawnLocation.md), the player's
[Player.TeamColor](Player.md) will be set to [SpawnLocation.TeamColor](SpawnLocation.md).
[Player.Neutral](Player.md) will also be set to [SpawnLocation.Neutral](SpawnLocation.md)
upon contact, meaning a player can also become neutral by touching a spawn
location.

This will not function when [SpawnLocation.Enabled](SpawnLocation.md) is set to false.

#### Making Checkpoints

This feature is often used to make checkpoints in obstacle courses or
similar games.


**Code Samples:** ["SpawnLocation-Checkpoints"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Teams

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "Players"]

### SpawnLocation.Duration

The length of time, in seconds, that a [ForceField](ForceField.md) will be applied
to a [Player](Player.md) character spawning at this [SpawnLocation](SpawnLocation.md). If
Duration is zero, the [ForceField](ForceField.md) is never created, and it will not
trigger the [Instance.DescendantAdded](Instance.md) or
[Instance.ChildAdded](Instance.md) events.


The length of time, in seconds, that a [ForceField](ForceField.md) will be applied
to a [Player](Player.md) character spawning at this [SpawnLocation](SpawnLocation.md). If
Duration is zero, the [ForceField](ForceField.md) is never created, and it will not
trigger the [Instance.DescendantAdded](Instance.md) or
[Instance.ChildAdded](Instance.md) events.

This default value of this property is 10 seconds.

The duration feature allows developers to easily give
[Players](Player.md) protection from 'spawn killing' which can be a
frustrating experience for players. Note, [ForceFields](ForceField.md)
will only protect users from [Explosions](Explosion.md) and weapons that
use [Humanoid:TakeDamage()](Humanoid.md) to deal damage or otherwise check for a
[ForceField](ForceField.md).


**Code Samples:** ["SpawnLocation-ForceField"]

**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Forcefield

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "Players"]

### SpawnLocation.Enabled

Sets whether or not the [SpawnLocation](SpawnLocation.md) is enabled. When disabled
players cannot spawn at the [SpawnLocation](SpawnLocation.md) and the
AllowTeamChangeOnTouch functionality is disabled.


Sets whether or not the [SpawnLocation](SpawnLocation.md) is enabled. When disabled
players cannot spawn at the [SpawnLocation](SpawnLocation.md) and the
[SpawnLocation.AllowTeamChangeOnTouch](SpawnLocation.md) functionality is disabled.

This property provides the most convenient way of preventing
[Players](Player.md) from spawning at a spawn.

Note, although team changing on touch using
[SpawnLocation.AllowTeamChangeOnTouch](SpawnLocation.md) is disabled when Enabled is
set to false, other touched events using [BasePart.Touched](BasePart.md) will
still fire.


**Code Samples:** ["SpawnLocation-Enabled"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "Players"]

### SpawnLocation.Neutral

Whether or not a [SpawnLocation](SpawnLocation.md) is affiliated with a specific team.
This means that any [Player](Player.md), of any [Team](Team.md), can spawn on it
if this property is set to true.


Whether or not a spawn is affiliated with a specific team. This means that
any [Player](Player.md), of any [Team](Team.md), can spawn on it if this property
is set to true.

If Neutral is set to false, only players whose [Player.TeamColor](Player.md) is
equal to [SpawnLocation.TeamColor](SpawnLocation.md) can use the
[SpawnLocation](SpawnLocation.md).

If [SpawnLocation.AllowTeamChangeOnTouch](SpawnLocation.md) is true
[Player.Neutral](Player.md) will be set to this property upon contact with the
spawn.


**Code Samples:** ["SpawnLocation-Checkpoints"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Teams

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "Players"]

### SpawnLocation.TeamColor

Sets what team the [SpawnLocation](SpawnLocation.md) is affiliated to. If
[SpawnLocation.Neutral](SpawnLocation.md) property is false, only
[Players](Player.md) with the same [Player.TeamColor](Player.md) as the
spawn's TeamColor will be able to spawn there.


The TeamColor property sets what team the [SpawnLocation](SpawnLocation.md) is
affiliated to. If [SpawnLocation.Neutral](SpawnLocation.md) property is false, only
[Players](Player.md) with the same [Player.TeamColor](Player.md) as the
spawn's TeamColor will be able to spawn there.

If [SpawnLocation.AllowTeamChangeOnTouch](SpawnLocation.md) is true
[Player.Neutral](Player.md) will be set to this property upon contact with the
spawn.


**Code Samples:** ["SpawnLocation-Checkpoints"]

**Type:** BrickColor

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Teams

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "Players"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#spawnlocation) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
