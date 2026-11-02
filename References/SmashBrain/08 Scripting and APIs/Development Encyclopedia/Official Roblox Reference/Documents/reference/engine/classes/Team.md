---
title: Team — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Team.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Team.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Team

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Team.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The [Team](Team.md) class represents a faction in a Roblox place. The only valid
parent for a Team is in the [Teams](Teams.md) service.


The [Team](Team.md) class represents a faction in a Roblox place. The only valid
parent for a Team is in the [Teams](Teams.md) service. Teams offer a range of
features that are useful to developers that can be divided into two rough
groups:

- Features that work 'out of the box'
- Features developers can program into their game.

**Built-in Team Behavior**

The following functionality of Teams exists by default and does not require
the developer to program any custom behavior.

- When part of a Team, the name above a player's character [Model](Model.md) will
  be colored to the [Team.TeamColor](Team.md)
- Changing [Player.TeamColor](Player.md) will cause [Player.Team](Player.md) to switch
  to the Team with the corresponding [Team.TeamColor](Team.md)
- When using the default player list users will be grouped and displayed
  together as a team
- Setting [Player.Neutral](Player.md) to true will cause the [Player](Player.md) to be
  disassociated with the team, but it will not change [Player.Team](Player.md) or
  [Player.TeamColor](Player.md)
- When a [Player](Player.md) joins a game, they will be allocated to the team with
  [Team.AutoAssignable](Team.md) set to true that has the fewest players. If no
  auto assignable team is available, [Player.Neutral](Player.md) will be set to
  true
- When [SpawnLocation.Neutral](SpawnLocation.md) is set to false, only players whose
  [Player.TeamColor](Player.md) matches [SpawnLocation.TeamColor](SpawnLocation.md) can spawn
  on that [SpawnLocation](SpawnLocation.md)
- When [SpawnLocation.AllowTeamChangeOnTouch](SpawnLocation.md) is set to true, a player's
  [Player.TeamColor](Player.md) will change to [SpawnLocation.TeamColor](SpawnLocation.md) when
  their character touches the [SpawnLocation](SpawnLocation.md)

**Optional Extended Team Behaviors**

Many developers chose to add the following features to teams in their own
code.

- Implement checks in weapon code to prevent friendly fire.
- Implement checks in doors or other features that allow only certain teams to
  use them
- Periodically reassign teams to maintain team balance


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

**Code Samples:** ["Team-Rebalance", "Team-Kill-Check", "Team-Only-Door", "Party-Team-Integration"]

## Properties

### Team.AutoAssignable

This property determines whether [Players](Player.md) will be
automatically placed onto the [Team](Team.md) when joining. If multiple teams
have this property set to true, Roblox will attempt to even the teams out
when [Players](Player.md) are added.


This property determines whether [Players](Player.md) will be
automatically placed onto the [Team](Team.md) when joining. If multiple teams
have this property set to true, Roblox will attempt to even the teams out
when [Players](Player.md) are added.

When a [Player](Player.md) joins a game they will be assigned to the
[Team](Team.md) with [Team.AutoAssignable](Team.md) set to true that has the
fewest players. If no such team is available, [Player.Neutral](Player.md) will
be set to true.

Note while using this property will help even out teams when players are
added, it will not do anything when players are removed. For this reason
developers may wish to implement their own team balancing system.


**Code Samples:** ["Team-Rebalance"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### Team.AutoColorCharacters

Deprecated and no longer functional. Historically set whether or not
[Player](Player.md) character models on a team would be colored to
[Team.TeamColor](Team.md).


Historically set whether or not [Player](Player.md) character models on a team
would be colored to [Team.TeamColor](Team.md).

Developers are advised not to use this property as the script which
changed the team colors has since been removed from the default character.
This property is deprecated and should not be used for new work.


**Type:** boolean

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated and no longer functions, it should not be used
for new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Players"]

### Team.Score

This property can be used to store an integer value associated with the
team. This property offers no additional functionality and is not used by
any game services.


This property can be used to store an integer value associated with the
team. This property offers no additional functionality and is not used by
any game services.

This property is deprecated and should not be used by developers for new
work.


**Type:** int

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated and should not be used in new work. For more
information on how to handle leaderboards and scoring please see
[this tutorial](../../../players/leaderboards.md).


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Players"]

### Team.TeamColor

This property sets the color of the [Team](Team.md). Determines the
[Player.TeamColor](Player.md) property of players who are a member of the team.
Also determines the color displayed on the player list and above player's
heads.


This property sets the color of the [Team](Team.md). Determines the
[Player.TeamColor](Player.md) property of players who are a member of the team.

A lot of Roblox's default team functionality is based on the team color,
rather than the name or object. For example,
[SpawnLocations](SpawnLocation.md) can be assigned to a team via
[SpawnLocation.TeamColor](SpawnLocation.md). For this reason it is recommended that
developers ensure each [Team](Team.md) has a unique TeamColor.

Any player which is a part of a team will have their name color changed to
the team's TeamColor property. They will also be put underneath the team
heading on the player list.


**Code Samples:** ["Team-Only-Door"]

**Type:** BrickColor

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

## Methods

### Team:GetPlayers

Returns a list of [Players](Player.md) who are assigned to the
[Team](Team.md). A [Player](Player.md) is considered assigned if their
[Player.Team](Player.md) property is equal to the [Team](Team.md) and
[Player.Neutral](Player.md) is false.


Returns a list of [Players](Player.md) who are assigned to the
[Team](Team.md). A [Player](Player.md) is considered assigned if their
[Player.Team](Player.md) property is equal to the [Team](Team.md) and
[Player.Neutral](Player.md) is false.

This function has a number of potential uses, including counting the
number of players on a [Team](Team.md) or giving every [Player](Player.md) on a
[Team](Team.md) a [Tool](Tool.md).


**Code Samples:** ["Teams-GetTeams"]

**Returns**

- result (`List<Player>`): An array of [Players](Player.md) in the [Team](Team.md).


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Players"]

## Events

### Team.PlayerAdded

Fires whenever a [Player](Player.md) is assigned to the [Team](Team.md). A player
is considered assigned if their [Player.Team](Player.md) property is equal to
the [Team](Team.md) and [Player.Neutral](Player.md) is false.


Fires whenever a [Player](Player.md) is assigned to the [Team](Team.md). A player
is considered assigned if their [Player.Team](Player.md) property is equal to
the [Team](Team.md) and [Player.Neutral](Player.md) is false.

This event is team specific and will only fire when a [Player](Player.md)
joints the specific [Team](Team.md). Any function connected to this event
will be passed the [Player](Player.md) object of the player who joined the
team. For example:

    Team.PlayerAdded:Connect(function(player)
    	print(player.Name.." has joined the team")
    end)


**Code Samples:** ["Team-Rebalance"]

**Parameters**

- player (`Player`): The [Player](Player.md) that was added.


**Security:** None

**Capabilities:** ["Players"]

### Team.PlayerRemoved

Fires whenever a [Player](Player.md) is removed from a [Team](Team.md). This can
be due to the [Player](Player.md) leaving the game, [Player.Neutral](Player.md)
being set to true or the [Player](Player.md) joining a different team.


Fires whenever a [Player](Player.md) is removed from a [Team](Team.md). This can
be due to the [Player](Player.md) leaving the game, [Player.Neutral](Player.md)
being set to true or the [Player](Player.md) joining a different team.

This event is team specific and will only fire when a [Player](Player.md)
leaves the specific [Team](Team.md). Any function connected to this event
will be passed the [Player](Player.md) object of the player who left the team.
For example:

    Team.PlayerRemoved:Connect(function(player)
    	print(player.Name.." has left the team")
    end)


**Code Samples:** ["Team-Rebalance"]

**Parameters**

- player (`Player`): The [Player](Player.md) removed.


**Security:** None

**Capabilities:** ["Players"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#team) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
