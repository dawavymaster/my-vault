---
title: Installation and setup — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/battle-royale/installation-and-setup.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/battle-royale/installation-and-setup.md
license: CC-BY-4.0 prose; MIT code samples
---

# Installation and setup

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/battle-royale/installation-and-setup.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

To setup the Battle Royale game, you must download [Studio](../../studio/setup.md) and the project [reference files](#reference-files).

Additional configuration of the [place IDs](#copy-and-paste-place-ids), [server](#adjust-server-fill), and [publishing](#publish-additional-places) settings are also required before continuing on to [running the game](run-the-game.md).

## Reference files

[RobloxBattleRoyale.zip](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/RobloxBattleRoyale.zip) consists of easily accessible `.rbxl` files which you can open in Roblox Studio and experiment with immediately.

<table>
<thead>
  <tr>
    <th>Name</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Lobby.rbxl</td>
    <td>Entrance lobby where players choose the game mode.</td>
  </tr>
  <tr>
    <td>Gameplay.rbxl</td>
    <td>Where the battle match takes place.</td>
  </tr>
  <tr>
    <td>Queue.rbxl</td>
    <td>Queue place where players gather before being teleported to battle map.</td>
  </tr>
</tbody>
</table>

## Create a new game

Roblox Battle Royale must be structured as a game with six unique places. To begin:

1. Open `Lobby.rbxl` in Roblox Studio.

   [Upstream media: Lobby View.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Battle-Royale-Lobby-View.jpeg)

2. Select **File** → **Publish As…** to open the publishing window.
3. Near the bottom of the window, click **Create new experience**.
4. Type in **Lobby** for the place name.

   [Upstream media: Set Lobby Name](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Battle-Royale-Lobby-Set-Name.png)

5. For the **Creator** field, select "Me" to publish the place to your personal account, or select a group.
6. When ready, click the **Create** button.

## Add additional places

Once the lobby place is published, you'll need to add **five additional places** to the game:

1. If it's not already visible, open the **Asset Manager** window.
2. Double-click the **Places** folder.

   [Upstream media: Select Places](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Battle-Royale-AM-Select-Places-1.png)

3. Right-click in any empty region of the window (not over a place name/tile) and select **Add New Place**. Repeat this a total of five times so that you have six places.
4. Right-click each of the **new** places, select **Rename**, and name them as follows:

   [Upstream media: Battle royale Place Names](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Battle-Royale-Place-Names.png)

5. Publish the game again (**File** → **Publishx**).

## Copy and paste place IDs

Each place must be cross-associated so that players can teleport from the lobby to various play mode queues and vice-versa. To achieve this, you'll need to gather the place IDs of the places you created above.

1. In the **Asset Manager** window, right-click **Lobby** and select **Copy ID to Clipboard**.

   [Upstream media: Copy Lobby ID](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Battle-Royale-Lobby-Copy-ID.png)

2. If it's not already visible, open the **Explorer** window.
3. Open the **MainConfiguration** script within **ReplicatedFirst** → **Configurations**.

   [Upstream media: MainConfiguration Script](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Battle-Royale-Place-MainConfiguration.png)

4. Locate the `_places` table and paste the copied ID from step #1 as the value of the `lobby` key.

   ```lua title="Lobby-MainConfiguration"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")
   local RunService = game:GetService("RunService")
   local Players = game:GetService("Players")


   local isServer = RunService:IsServer()
   local ConfigEvent = nil

   local _placeOverrides = {}
   local _overrides = {}

   ---

   -- List of named places in the game
   local _places = {
    lobby = 0123456789,
    gameplay_development = 0,
    queue_default = 0,
    queue_deathmatch = 0,
    queue_teamDeathmatch = 0,
    queue_freePlay = 0
   }

   ---
   ```

5. Repeat the **Copy ID to Clipboard** process for the other five places and paste them into the associated `_places` table key value.

    <table>
   <thead>
     <tr>
       <th>Place</th>
       <th>Table key</th>
     </tr>
   </thead>
   <tbody>
     <tr>
       <td>Lobby</td>
       <td>lobby</td>
     </tr>
     <tr>
       <td>Gameplay</td>
       <td>gameplay_development</td>
     </tr>
     <tr>
       <td>Queue (Default)</td>
       <td>queue_default</td>
     </tr>
     <tr>
       <td>Queue (Deathmatch)</td>
       <td>queue_deathmatch</td>
     </tr>
     <tr>
       <td>Queue (Team Deathmatch)</td>
       <td>queue_teamDeathmatch</td>
     </tr>
     <tr>
       <td>Queue (Free Play)</td>
       <td>queue_freePlay</td>
     </tr>
   </tbody>
   </table>

   ```lua
   -- List of named places in the game
   local _places = {
    lobby = 0123456789,
    gameplay_development = 0987654321,
    queue_default = 0123459876,
    queue_deathmatch = 0987651234,
    queue_teamDeathmatch = 0132457689,
    queue_freePlay = 0678912345
   }
   ```

6. Publish the game again (**File** → **Publish**).

## Adjust server fill

By default, Roblox balances players/servers for an optimal social gameplay experience, but a battle royale should allow for bigger and more intense battles. To achieve this:

1. Open Studio's **File** ⟩ **Experience Settings** window.
2. Select the **Places** tab.
3. For each of the six places, click the button and select **Edit**.

   [Upstream media: Edit Place Settings](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Battle-Royale-Edit-Place.png)

4. For **Server Fill**, select **Maximum**.

   [Upstream media: Set Server Fill to Maximum.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Place-Server-Fill-Maximum.png)

5. Click **Save** at the bottom of the window.

## Publish additional places

Now you'll need to open the remaining `.rbxl` files from the downloaded bundle, modify their `_places` tables, and publish them.

### Copy places table

1. Refer to the `_places` table in the lobby's **MainConfiguration** script:

```lua
--------------------------------------
-- List of named places in the game
local _places = {
	lobby = 0123456789,
	gameplay_development = 0987654321,
	queue_default = 0123459876,
	queue_deathmatch = 0987651234,
	queue_teamDeathmatch = 0132457689,
	queue_freePlay = 0678912345
}
--------------------------------------
```

1. Select the **entire table** and copy it to the clipboard with <kbd>Ctrl</kbd><kbd>C</kbd> (<kbd>⌘</kbd><kbd>C</kbd> on Mac).
2. Close the lobby place by clicking the X in its tab.

   [Upstream media: Close Lobby Tab.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Battle-Royale-Lobby-Close.png)

### Replace tables

1. Open the `Gameplay.rbxl` file.
2. Open its **MainConfiguration** script within **ReplicatedFirst** → **Configurations**.

   [Upstream media: MainConfiguration Script](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Battle-Royale-Place-MainConfiguration.png)

3. Paste the `_places` table you copied above over the existing `_places` table (<kbd>Ctrl</kbd><kbd>V</kbd>; <kbd>⌘</kbd><kbd>V</kbd>) so that each place's tables are identical.

   ```lua
   --------------------------------------
   -- List of named places in the game
   local _places = {
    lobby = 0123456789,
    gameplay_development = 0987654321,
    queue_default = 0123459876,
    queue_deathmatch = 0987651234,
    queue_teamDeathmatch = 0132457689,
    queue_freePlay = 0678912345
   }
   --------------------------------------
   ```

4. Select **File** → **Publish As…** to open the publishing window.
5. Near the bottom of the window, click **Update existing experience…**.
6. Locate and click the **Lobby** place that you published earlier.
7. On the next screen, you should see a list of the places you added earlier. From the list, select the **Gameplay** place and click the **Overwrite** button.

   [Upstream media: Overwrite Existing Place](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Battle-Royale-Place-Overwrite.png)

8. Once the place is published, close it by clicking the X in its tab.

   [Upstream media: Close the place tab.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/battle-royale/installation-and-setup/Battle-Royale-Gameplay-Close.png)

9. Open the `Queue.rbxl` file and repeat this process, using **File** → **Publish As…** to publish it to all four queue places. Essentially, `Queue.rbxl` should be published to the **Queue (Default)**, **Queue (Deathmatch)**, **Queue (Team Deathmatch)**, and **Queue (Free Play)** slots.

   <table>
   <thead>
   <tr>
     <th>File</th>
     <th>Publish Slot</th>
   </tr>
   </thead>
   <tbody>
   <tr>
     <td>Lobby.rbxl</td>
     <td>Lobby</td>
   </tr>
   <tr>
     <td>Gameplay.rbxl</td>
     <td>Gameplay</td>
   </tr>
   <tr>
     <td>Queue.rbxl</td>
     <td>Queue (Default)</td>
   </tr>
   <tr>
     <td>Queue.rbxl</td>
     <td>Queue (Deathmatch)</td>
   </tr>
   <tr>
     <td>Queue.rbxl</td>
     <td>Queue (Team Deathmatch)</td>
   </tr>
   <tr>
     <td>Queue.rbxl</td>
     <td>Queue (Free Play)</td>
   </tr>
   </tbody>
   </table>

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
