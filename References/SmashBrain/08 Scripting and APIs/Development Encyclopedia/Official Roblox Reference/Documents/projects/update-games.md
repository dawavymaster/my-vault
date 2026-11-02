---
title: Release game updates — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: projects/update-games.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/update-games.md
license: CC-BY-4.0 prose; MIT code samples
---

# Release game updates

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/update-games.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

When you publish an updated version of a game to Roblox, players aren't immediately removed from old versions of the game. Instead, you can migrate players to the updated version by restarting all of your outdated servers.

If you don't restart servers, players transition to the new version of the game as the servers running old versions eventually empty and shut down. This option is non‑disruptive, but your player base might be playing different versions of the game for a prolonged period of time; if your underlying player data format changes, you should probably restart servers.

For time-sensitive updates, you might prefer to deploy early, hide content behind a [config](../production/configs.md), and then change the config value to release your new content.

## Restart servers

To restart servers for release updates:

1. Go to [Creations](https://create.roblox.com/dashboard/creations) and select the game you want to restart servers for.
1. In the left-hand navigation, navigate to **Configurations** > **Server management**.
1. Select the places you want to restart.
1. Click **Restart Servers**.
1. In the **Confirm Server Restart** dialog:
   1. Select one or both of the following restart options:
      - **Restart only servers with outdated versions** to avoid restarting servers that are running the latest published place version.
      - **Delay server restart** to delay the shutdown of servers and allow players a set time between 1 and 60 minutes to leave the game on their own instead of being temporarily disconnected. This is also known as server bleed-off.
   1. Click **Restart**.



Unless you have a game update workflow that is independent of place version, it's recommended that you always select **Restart only servers with outdated versions** to avoid unnecessarily disconnecting players.



After you restart servers, Roblox:

1. Stops all matchmaking to servers designated for shutdown. Players who join your game by clicking the **Play** button will not be matched to these servers, but they can still join them by accepting invites, teleporting, or joining another user from their profile.
1. Waits for the configured delay time, if you selected the **Delay server restart** option.
1. Automatically teleports players to the updated version of the game. All players on the same old server are sent to the same replacement server running the new version.



If you want to completely shut down your game and not allow players to reconnect after you restart your servers, you must revoke access to your game from the [public](../production/publishing/publish-games-and-places.md#target-audience).



## Notifications on servers

When you launch a delayed server restart, the [DataModel.ServerRestartScheduled](../reference/engine/classes/DataModel.md) event will fire on affected servers with the following arguments:

- `restartTime` — A [DateTime](../reference/engine/datatypes/DateTime.md). The earliest time the server is scheduled to shut down.
- `source` — This will always be [CloseReason.DeveloperUpdate](../reference/engine/enums/CloseReason.md) for your published updates.
- `attributes` — An optional JSON object you can use to provide custom information about the restart, such as the update reason, urgency, etc.

In your server scripts, you can subscribe to this event to provide players with information about the upcoming restart. You might choose to provide a countdown timer in your UI, prompt players to save their progress, or teleport them to updated servers at the most convenient time.

Servers will also be notified when Roblox needs to restart servers for infrastructure maintenance reasons. The same [DataModel.ServerRestartScheduled](../reference/engine/classes/DataModel.md) event fires, with `source` as [CloseReason.RobloxMaintenance](../reference/engine/enums/CloseReason.md) and `attributes` as an empty dictionary.

Related: [Subject index](../../Indexes/projects.md) · [Reference home](../../INDEX.md)
