---
title: Implement teams — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: players/teams.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/teams.md
license: CC-BY-4.0 prose; MIT code samples
---

# Implement teams

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/teams.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

You can divide players in your game into multiple teams using the [Teams](../reference/engine/classes/Teams.md) service. By [configuring](#add-teams) the [Teams](../reference/engine/classes/Teams.md) service and [assigning teams](#assign-players-to-teams), players are automatically differentiated by their [display name](../characters/name-health-display.md) color, as well as their name in the default player list.

## Add teams

By default, no teams are configured. To add teams:

1. In the [Explorer](../studio/explorer.md) hierarchy, hover over the [Teams](../reference/engine/classes/Teams.md) object and click the **&CirclePlus;** icon to show a list of objects.
2. Insert a new [Team](../reference/engine/classes/Team.md) object under the [Teams](../reference/engine/classes/Teams.md) service.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Teams-Team.png)

3. Select the new [Team](../reference/engine/classes/Team.md) object and, in the [Properties](../studio/properties.md) window, change the team [Name](../reference/engine/classes/Team.md) and assign a unique matching [TeamColor](../reference/engine/classes/Team.md). A team's name and color both appear in the game's player list.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Team-Name-TeamColor.png)

4. Repeat these steps to add more teams.

## Assign players to teams

By default, Roblox **auto-assigns** new players joining the game to the team with the fewest members, and you can still use the following steps to assign players to a specific team.

1. Select each [Team](../reference/engine/classes/Team.md) object in the [Teams](../reference/engine/classes/Teams.md) service to display its properties.

2. Uncheck the [AutoAssignable](../reference/engine/classes/Team.md) checkbox.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Team-AutoAssignable-Disabled.png)

3. Assign a player to a specific team by changing their [Player.Team](../reference/engine/classes/Player.md) property to the team name in the format of `Teams[TEAM_NAME]`, such as 
`Teams["Blue Team"]`
.

## Team spawn locations

You can use [SpawnLocation](../reference/engine/classes/SpawnLocation.md) objects to spawn players of different teams at specific locations when they join or respawn. By default, [SpawnLocations](../reference/engine/classes/SpawnLocation.md) are **neutral** and any player can spawn upon them, so you need to lock each one to the team that can occupy it using the following steps:

1. Using the [Explorer](../studio/explorer.md), insert a new [SpawnLocation](../reference/engine/classes/SpawnLocation.md) into the workspace.
2. With the new [SpawnLocation](../reference/engine/classes/SpawnLocation.md) selected, uncheck its [Neutral](../reference/engine/classes/SpawnLocation.md) checkbox in the [Properties](../studio/properties.md) window.
3. Set the spawn's [TeamColor](../reference/engine/classes/SpawnLocation.md) property to the [TeamColor](../reference/engine/classes/Team.md) of an existing [team](#add-teams). For example, if the intended team's [Team.TeamColor](../reference/engine/classes/Team.md) is `Lapis`, set the spawn's [SpawnLocation.TeamColor](../reference/engine/classes/SpawnLocation.md) to `Lapis` as well.

   

	 

	 

	 [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Team-Name-TeamColor.png)
	 
[Team.TeamColor](../reference/engine/classes/Team.md)

   

	 

	 

   

	 [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/SpawnLocation-TeamColor.png)
   
[SpawnLocation.TeamColor](../reference/engine/classes/SpawnLocation.md)

   

	 

	 




Note that the [SpawnLocation.TeamColor](../reference/engine/classes/SpawnLocation.md) property is different from [SpawnLocation.BrickColor](../reference/engine/classes/SpawnLocation.md) and [SpawnLocation.Color](../reference/engine/classes/SpawnLocation.md) which represent the **visual** color of the spawn object and are not related to team functionality.

Related: [Subject index](../../Indexes/players.md) · [Reference home](../../INDEX.md)
