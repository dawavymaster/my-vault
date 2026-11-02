---
title: Teams — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Teams.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Teams.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Teams

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Teams.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The Teams service holds a game's [Team](Team.md) objects. [Team](Team.md) objects
must be parented to the Teams service.


The Teams service holds a game's [Team](Team.md) objects. [Team](Team.md) objects
must be parented to the Teams service.

Teams offer a range of features that are useful to developers. These can
broadly be divided into features that work out-of-the-box and features
developers can program into their game.

**Built-in team behavior** The following functionality of Teams exists by
default and does not require the developer to program any custom behavior.

- When part of a Team, the name above a player's character [Model](Model.md) will
  be colored to the [Team.TeamColor](Team.md)
- Changing [Player.TeamColor](Player.md) will cause [Player.Team](Player.md) switch to
  the Team with the corresponding [Team.TeamColor](Team.md)
- When using the default player list users will be grouped and displayed by
  team
- Setting [Player.Neutral](Player.md) to true will cause the [Player](Player.md) to be
  dis-associated with the team, but will not change [Player.Team](Player.md) or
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

**Optional extended team behavior** Many developers chose to add the following
features to teams in their own code.

- Implement checks for team in weapon code to prevent team killing
- Implement doors or other features that only certain teams can use
- Periodically reassign teams to maintain team balance


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

**Code Samples:** ["Team-Rebalance", "Team-Only-Door", "Team-Kill-Check"]

## Methods

### Teams:GetTeams

Returns a table containing the game's [Team](Team.md) objects. Will only
return [Team](Team.md) objects that are parented to the [Teams](Teams.md)
service.


The GetTeam function returns a table containing the game's [Team](Team.md)
objects.

Note this will only return Team objects that are directly parented to the
[Teams](Teams.md) service. For this reason it is recommended developers only
parent [Team](Team.md) objects to the [Teams](Teams.md) service and not to other
[Instances](Instance.md) (or to each other).


**Code Samples:** ["Teams-GetTeams"]

**Returns**

- result (`List<Team>`): An array of [Teams](Team.md) in the game.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Teams:RebalanceTeams

Evens the number of people on each team. This function does not work
correctly and should not be used.


Evens the number of people on each team. This function does not work
correctly and should not be used.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been deprecated and no longer functions correctly. It
should not be used. Developers should instead implement their own team
sorting systems.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#teams) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
