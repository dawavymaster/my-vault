> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Save Leaderstats with DataStore"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-scripting-luau]
creator: "@killedblox"
platform: tiktok
url: https://www.tiktok.com/@killedblox/video/7690341202566171917
date: 2026-09-27
upload_time_utc: 2026-09-27T22:11:50Z
duration_seconds: 128
views: 2499
likes: 103
comments: 3
shares: 12
saves: 52
music: "original sound - killedblox - killedblox"
hashtags: ["leaderstats", "roblox", "robloxstudio", "tutorials"]
video_id: "7690341202566171917"
transcript_language: "en"
---

# Save Leaderstats with DataStore

From [[@killedblox Profile]] · [Watch on TikTok](https://www.tiktok.com/@killedblox/video/7690341202566171917) · 2026-09-27 · 2:08

**Stats (as reported by TikTok):** 2,499 views · 103 likes · 3 comments · 12 shares · 52 saves

![[killedblox-7690341202566171917-cover.jpg|240]]

## Summary

A single server Script that creates a `leaderstats` folder with a `Cash` IntValue, loads it with `GetAsync(UserId)` inside `pcall`, saves `{Cash.Value}` with `SetAsync` inside `pcall` on PlayerRemoving, and loops over all players in `game:BindToClose`. It starts by turning on Enable Studio Access to API Services, and the test is done in a published game (leave and rejoin, then shut down the server).

## Key points

- Turn on Experience Settings > Security > Enable Studio Access to API Services, or DataStore calls fail in Studio.
- The folder must be named exactly `leaderstats` (lowercase) to show on the player list.
- Wrap every DataStore call in `pcall` and warn on failure.
- Save on PlayerRemoving and again in BindToClose so a server shutdown doesn't lose data.

## Steps for a Roblox dev

_Code below is copied from the on-screen editor in the video (lightly condensed)._

1. File > Experience Settings > Security: enable Studio access to API Services, then Save.
2. ServerScriptService > Script:

   ```lua
   local DatastoreService = game:GetService("DataStoreService")
   local myData = DatastoreService:GetDataStore("myData")
   local Players = game:GetService("Players")

   Players.PlayerAdded:Connect(function(Player)
   	local leaderstats = Instance.new("Folder")
   	leaderstats.Name = "leaderstats"
   	leaderstats.Parent = Player

   	local Cash = Instance.new("IntValue")
   	Cash.Name = "Cash"
   	Cash.Value = 0
   	Cash.Parent = leaderstats

   	local plrData
   	local success, err = pcall(function()
   		plrData = myData:GetAsync(Player.UserId)
   	end)
   	if success then
   		if plrData then Cash.Value = plrData[1] end
   	else
   		warn(err)
   	end
   end)

   local function saveData(Player)
   	local plrData = {Player.leaderstats.Cash.Value}
   	local success, err = pcall(function()
   		myData:SetAsync(Player.UserId, plrData)
   	end)
   	if not success then warn(err) end
   end

   Players.PlayerRemoving:Connect(function(Player)
   	saveData(Player)
   end)

   game:BindToClose(function()
   	for _, Player in Players:GetPlayers() do
   		saveData(Player)
   	end
   end)
   ```
3. Publish, join the live game, change Cash, leave and rejoin (or shut down the server from the game page) and check the value stuck.

## Code check

_Checked on import (2026-10-24) for correctness and best practice._

- Good: pcall around both calls, saves on PlayerRemoving and in BindToClose, API access enabled first. That is more than many beginner tutorials cover.
- **Data-loss bug:** if `GetAsync` fails, the player keeps the default `Cash = 0` and the PlayerRemoving save then overwrites their real data with 0. Track whether loading succeeded (for example a `loaded[player] = true` table or an attribute) and skip saving, or kick or retry, when it didn't.
- No retries: one failed `SetAsync` just warns. Retry a few times with a short wait (see DataStore Error Codes).
- BindToClose saves players one after another, and each save yields. With a full server this can run past the shutdown time limit (about 30 seconds). Save each player in its own `task.spawn` and wait for all to finish. PlayerRemoving also fires during shutdown, so players can get saved twice; a per-player "saving" flag avoids double writes.
- Prefer `UpdateAsync` over `SetAsync` for player data, and use session locking (or ProfileStore) so two servers can't overwrite each other (see DataStore UpdateAsync, DataStore Session Locking).
- Minor: a table with named fields (`{Cash = 100}`) is easier to extend than `plrData[1]`. A string key like `"Player_" .. UserId` is the usual convention, though a numeric UserId works.

## Caption

How to Save Leaderstats with ROBLOX DataStore! #roblox #robloxstudio #tutorials #leaderstats

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes (e.g. "ShopTogger" = Shop Toggle, "Printella world" = print hello world)._

- `[0:00]` Here's how to make saveable leader stats
- `[0:01]` using Roblox DataStore.
- `[0:03]` First, head to File and select Experience Settings.
- `[0:06]` From there, locate the Security tab in the new window
- `[0:08]` and enable API services.
- `[0:10]` When done, click Save.
- `[0:11]` Next, go to Service Script Service and insert a script.
- `[0:14]` Let's go ahead and name a data store
- `[0:15]` and remove the Printella world line.
- `[0:17]` First, let's go ahead and reference our data store service,
- `[0:19]` create a new data store,
- `[0:21]` and then also reference our player service.
- `[0:23]` Next, let's check to see if a player has joined the game.
- `[0:26]` And if they have, let's create a new folder
- `[0:27]` called Leader Stats and place it into the player's instance.
- `[0:30]` And then next, let's also create an integer value
- `[0:32]` called Cache and place that value
- `[0:34]` into the Leader Stats folder.
- `[0:36]` Let's go ahead and then create a blank variable
- `[0:38]` called PLRData.
- `[0:39]` We'll set up a protected call function
- `[0:40]` so that we can continue through the script
- `[0:42]` without running into potential errors.
- `[0:44]` Inside the function, we'll set our PLRData variable
- `[0:47]` to whatever data the player has stored.
- `[0:49]` If the call is successful and there is saved data,
- `[0:52]` we can overwrite the newly created cache value
- `[0:54]` with the value saved in the data store.
- `[0:56]` Otherwise, let's report the error to the output.
- `[0:58]` Next, let's create a local function called SaveData.
- `[1:01]` This time, instead of leaving the PLRData blank,
- `[1:03]` we'll set it to a table containing
- `[1:05]` our player's most recent cache value.
- `[1:07]` We'll then use a protected call function again
- `[1:09]` to prevent errors while saving.
- `[1:10]` Inside the function, we'll save the player's new cache value
- `[1:14]` to the data store.
- `[1:15]` If the call is unsuccessful,
- `[1:16]` then let's of course report the error.
- `[1:18]` Next, let's check for when the player has left the game.
- `[1:20]` When they leave, we'll call the SaveData function
- `[1:23]` and pass our player instance.
- `[1:24]` Finally, after that, let's check to see
- `[1:26]` if the server has shut down using game call and bind to close.
- `[1:30]` We're gonna have to find our players in a different way,
- `[1:31]` so we're gonna have to set up a for loop.
- `[1:33]` Once we get our player instance,
- `[1:34]` we'll then call the SaveData function
- `[1:36]` and pass the player instance through it.
- `[1:38]` Now, we can test it out.
- `[1:39]` Go ahead and publish your game
- `[1:40]` and join into the game
- `[1:41]` inside of the actual Roblox client.
- `[1:43]` Let's first give ourselves
- `[1:44]` a starting balance of 500 cache.
- `[1:46]` We can leave the game, then join back,
- `[1:48]` and as you can see, we still have the 500 cache.
- `[1:51]` Now let's change it to 9999 cache.
- `[1:54]` We'll head over to the game page on Roblox,
- `[1:57]` find the server that we're in,
- `[1:58]` and then shut down the server.
- `[2:00]` Once we join back, we can see that we still have
- `[2:02]` the 9999 cache from our previous play session.
- `[2:06]` And that's it.
- `[2:07]` Like, subscribe, and follow for more.

## Keyframes

**0:08**

![[killedblox-7690341202566171917-frame_01_008s.jpg]]

**0:24**

![[killedblox-7690341202566171917-frame_02_024s.jpg]]

**0:40**

![[killedblox-7690341202566171917-frame_03_040s.jpg]]

**0:56**

![[killedblox-7690341202566171917-frame_04_056s.jpg]]

**1:12**

![[killedblox-7690341202566171917-frame_05_072s.jpg]]

**1:28**

![[killedblox-7690341202566171917-frame_06_088s.jpg]]

**1:44**

![[killedblox-7690341202566171917-frame_07_104s.jpg]]

**2:00**

![[killedblox-7690341202566171917-frame_08_120s.jpg]]

## Related

- Profile: [[@killedblox Profile]]

**In the vault:**

- Guide - DataStore Save System
- Guide - Leaderstats and Leaderboards
- Leaderstats Convention
- DataStore GetAsync and SetAsync
- DataStore UpdateAsync
- DataStore Session Locking
- BindToClose and Server Shutdown
- DataStore Error Codes
- Deep Dive - DataStore Session Locking and Retries
- Guide - ProfileStore Save System
