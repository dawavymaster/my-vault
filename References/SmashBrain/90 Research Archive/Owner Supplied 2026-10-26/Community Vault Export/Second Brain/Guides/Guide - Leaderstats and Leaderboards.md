> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Leaderstats and Leaderboards

**Leaderstats** = the in-server player list on the top right. **Global leaderboards** (all-time top players) need an OrderedDataStore.

## Leaderstats steps
1. Server Script, on `PlayerAdded`: create a `Folder` named exactly **`leaderstats`** (lowercase) parented to the Player.
2. Add value objects to it: `IntValue` / `NumberValue` / `StringValue` / `BoolValue`. Their **Name** is the column title.
3. Load the starting values from your save data. Change `.Value` only on the server.

```lua
local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
	local leaderstats = Instance.new("Folder")
	leaderstats.Name = "leaderstats"

	local coins = Instance.new("IntValue")
	coins.Name = "Coins"
	coins.Value = 0 -- set from saved data

	local isPrimary = Instance.new("BoolValue") -- makes Coins the first column
	isPrimary.Name = "IsPrimary"
	isPrimary.Value = true
	isPrimary.Parent = coins
	coins.Parent = leaderstats

	local wins = Instance.new("IntValue")
	wins.Name = "Wins"
	local priority = Instance.new("NumberValue") -- higher = further left; default 0
	priority.Name = "Priority"
	priority.Value = 1
	priority.Parent = wins
	wins.Parent = leaderstats

	leaderstats.Parent = player -- parent last, after children are set up
end)
```

## Official details
- Column order: a child `BoolValue` named **IsPrimary** (true) shows that stat first; otherwise a child `NumberValue` named **Priority** orders stats (higher first; default 0). IsPrimary wins over Priority.
- Hide the list: `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.PlayerList, false)` from a LocalScript.
- Big numbers: keep the IntValue raw; for display use a custom UI with abbreviations (1.2K).

## Global leaderboard (OrderedDataStore)
```lua
local DataStoreService = game:GetService("DataStoreService")
local winsBoard = DataStoreService:GetOrderedDataStore("GlobalWins")

-- when saving a player
pcall(winsBoard.SetAsync, winsBoard, tostring(player.UserId), wins.Value)

-- every 60s or so, refresh the board
local ok, pages = pcall(winsBoard.GetSortedAsync, winsBoard, false, 10) -- descending, top 10
if ok then
	for rank, entry in pages:GetCurrentPage() do
		local name = Players:GetNameFromUserIdAsync(tonumber(entry.key))
		print(rank, name, entry.value)
	end
end
```
- OrderedDataStore values must be integers. Wrap `GetNameFromUserIdAsync` in `pcall` and cache the names.
- Roblox also has built-in persistent **Friends/Global leaderboards** (beta) backed by an OrderedDataStore that you register in Creator Hub: one active per experience, one numeric score per player.

## Gotchas
- A typo like `Leaderstats` or `leaderStats` won't show up at all.
- Client changes to `.Value` don't replicate and don't count. Exploiters can only fake their own screen.
- leaderstats is not saving. Save the numbers with ProfileStore/DataStore.

## Official / source docs
- https://create.roblox.com/docs/players/leaderboards

## Related notes
- [[Guide - ProfileStore Save System]]
- [[Guide - DataStore Save System]]
- [[Guide - Round System]]
- Video - BrawlDev Scripting 16 Playerstats

## Skills
- Skill - Data Saving
- Skill - UI and GUI
- Skill - Game Design

## In my existing vault
- Leaderstats Convention
- Leaderboard Design
- Ordered DataStores
- Instance.new and Parent

Back to Second Brain Home
