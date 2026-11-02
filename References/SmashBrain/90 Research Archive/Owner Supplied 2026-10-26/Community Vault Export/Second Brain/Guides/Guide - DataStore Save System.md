> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - DataStore Save System

**Use this for:** learning how saving works, small games, or non-player data. For serious player data use [[Guide - ProfileStore Save System]] (session locking).

## Steps
1. Turn on **Enable Studio Access to API Services** (Game Settings > Security) to test in Studio. The place must be published.
2. `DataStoreService:GetDataStore("PlayerData")` once at the top of a **server** Script.
3. Load on `PlayerAdded` with `GetAsync` inside `pcall` and retry. If loading fails, **don't** let the game save over their data later.
4. Save with **`UpdateAsync`** (not `SetAsync`) on `PlayerRemoving` and in `game:BindToClose`.
5. Autosave every few minutes as a backup (not every second; budgets are limited).

## Code
```lua
local Players = game:GetService("Players")
local DataStoreService = game:GetService("DataStoreService")
local store = DataStoreService:GetDataStore("PlayerData_v1")

local DEFAULT = { Coins = 0 }
local sessionData: { [number]: any } = {}
local loaded: { [number]: boolean } = {}

local function retry(fn, tries)
	for i = 1, tries do
		local ok, result = pcall(fn)
		if ok then return true, result end
		warn("DataStore error:", result)
		task.wait(2 ^ i) -- exponential backoff: 2, 4, 8s
	end
	return false
end

Players.PlayerAdded:Connect(function(player)
	local key = "Player_" .. player.UserId
	local ok, data = retry(function() return store:GetAsync(key) end, 3)
	if not ok then
		player:Kick("Couldn't load your data, please rejoin")
		return
	end
	sessionData[player.UserId] = data or table.clone(DEFAULT)
	loaded[player.UserId] = true
end)

local function save(userId: number)
	if not loaded[userId] then return end -- never overwrite data we failed to load
	local data = sessionData[userId]
	retry(function()
		return store:UpdateAsync("Player_" .. userId, function(old)
			return data
		end)
	end, 3)
end

Players.PlayerRemoving:Connect(function(player)
	save(player.UserId)
	sessionData[player.UserId] = nil
	loaded[player.UserId] = nil
end)

game:BindToClose(function()
	local threads = {}
	for _, player in Players:GetPlayers() do
		table.insert(threads, task.spawn(save, player.UserId))
	end
	task.wait(3) -- give the saves time (BindToClose allows ~30s total)
end)
```

## Limits (official)
- One key's value: max **4,194,304 bytes** (4 MB). Key name: max **50 characters**.
- Throughput: 4 MB per minute per key; each request rounds up to the next KB.
- Request budgets scale with player count. Check `DataStoreService:GetRequestBudgetForRequestType(Enum.DataStoreRequestType.UpdateAsync)` before bursts.

## Gotchas
- `SetAsync` blindly overwrites. `UpdateAsync` reads the latest value first, so it's the safe default.
- Every DataStore call can fail: **always** `pcall`.
- No session lock: if a player hops servers fast, the old server's save can land after the new server's load, giving rollbacks or duplication. ProfileStore solves that.
- Version your store name (`PlayerData_v1`) so a schema change can start fresh or migrate.

## Official / source docs
- https://create.roblox.com/docs/cloud-services/data-stores
- https://create.roblox.com/docs/cloud-services/data-stores/best-practices
- https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits

## Related notes
- [[Guide - ProfileStore Save System]]
- [[Guide - Leaderstats and Leaderboards]]

## Skills
- Skill - Data Saving
- Skill - Scripting (Luau)

## In my existing vault
- DataStoreService
- DataStore UpdateAsync
- DataStore GetAsync and SetAsync
- DataStore Request Budgets
- DataStore Limits
- DataStore Error Codes
- BindToClose and Server Shutdown
- Luau Error Handling

Back to Second Brain Home
