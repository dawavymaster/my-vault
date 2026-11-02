> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - ProfileStore Save System

**Use this for:** any game where player data matters (currency, inventory, trading). ProfileStore adds **session locking**, so two servers can't edit the same player's data at once (which is how item duping happens). It also auto-saves and handles shutdown for you.

**Use plain DataStoreService instead** ([[Guide - DataStore Save System]]) for tiny games, global/server data, or when you want zero dependencies.

## Setup
1. Get the module from the [ProfileStore repo](https://github.com/MadStudioRoblox/ProfileStore) (Creator Store or the .rbxm release), and put it in **ServerScriptService** (server only).
2. Studio > Game Settings > Security: turn on **Enable Studio Access to API Services**, or use `.Mock` (below).
3. Make one server Script `PlayerData` that owns all profiles. Other scripts read data through it (a ModuleScript API), never via their own DataStore calls.

## Full script (server)
```lua
-- ServerScriptService/PlayerData (Script)
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ProfileStore = require(game.ServerScriptService.ProfileStore)

local TEMPLATE = { Coins = 0, Stage = 1, Inventory = {} }

local PlayerStore = ProfileStore.New("PlayerStore", TEMPLATE)
if RunService:IsStudio() then
	PlayerStore = PlayerStore.Mock -- in-memory, nothing saved; remove to test real saving
end

local Profiles: { [Player]: any } = {}

local function onPlayerAdded(player: Player)
	local profile = PlayerStore:StartSessionAsync(`{player.UserId}`, {
		Cancel = function()
			return player.Parent ~= Players -- stop waiting if they left
		end,
	})

	if profile == nil then
		player:Kick("Profile load fail - please rejoin")
		return
	end

	profile:AddUserId(player.UserId) -- GDPR / right-to-erasure compliance
	profile:Reconcile() -- fills in keys added to TEMPLATE since last save

	profile.OnSessionEnd:Connect(function()
		Profiles[player] = nil
		player:Kick("Profile session end - please rejoin")
	end)

	if player.Parent == Players then
		Profiles[player] = profile
		-- build leaderstats from profile.Data here
	else
		profile:EndSession() -- left while loading
	end
end

for _, player in Players:GetPlayers() do task.spawn(onPlayerAdded, player) end
Players.PlayerAdded:Connect(onPlayerAdded)

Players.PlayerRemoving:Connect(function(player)
	local profile = Profiles[player]
	if profile then profile:EndSession() end -- saves and releases the lock
end)
```

## Reading and writing data
- Change `profile.Data.Coins += 10` directly; ProfileStore saves it on its auto-save cycle and when the session ends.
- After a **developer product** purchase, change the data and then call `profile:Save()` so the purchase is stored fast ([[Guide - Game Passes and Developer Products Shop]]).
- Check `profile:IsActive()` before writing from async code (the player may have left).

## Gotchas
- `StartSessionAsync` can return **nil**. Always handle it (kick); never assume data loaded.
- Don't keep `profile.Data` subtables after the session ends; look up `Profiles[player]` each time.
- Keep the data small and plain (numbers, strings, booleans, tables). No Instances, no Vector3/CFrame (store `{x, y, z}`).
- The key (`tostring(UserId)` here) is permanent: changing the format later "loses" everyone's data.
- Studio playtests with the real store write real data. Use `.Mock` while building.
- Extra API worth knowing: `PlayerStore:GetAsync(key)` (read without a session, e.g. an admin panel), `PlayerStore:MessageAsync(key, msg)` (gift to an offline player), `ProfileStore.OnError` (log errors), and `VersionQuery` (roll back after a bad update).

## Official / source docs
- https://madstudioroblox.github.io/ProfileStore/api/
- https://github.com/MadStudioRoblox/ProfileStore

## Related notes
- [[Guide - DataStore Save System]]
- [[Guide - Game Passes and Developer Products Shop]]
- [[Guide - Leaderstats and Leaderboards]]
- Repo - ProfileStore

## Skills
- Skill - Data Saving
- Skill - Security and Anti-Exploit
- Skill - Monetization

## In my existing vault
- DataStore Session Locking
- Data and Saving
- DataStore Limits
- ProcessReceipt
- BindToClose and Server Shutdown

Back to Second Brain Home
