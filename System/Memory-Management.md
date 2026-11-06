---
title: Memory Management
created: 2026-11-02
tags:
  - system
  - luau
  - performance
type: system
status: active
---

# Memory Management

## TL;DR
- Every connection, Instance and thread goes into a Maid; one Maid per lifetime (player, character, UI screen).
- Clear player-keyed tables on `PlayerRemoving`; a leftover `Player` key is a leak.

Rules for connections, loops and destroying objects in every Service and Controller ([[Luau-Architecture]]).

## 1. Rules
1. **Always use a Maid.** Every UI event connection, player-scoped connection, created Instance and spawned thread goes into a Maid. No `:Connect` without a Maid task, except the top-level `PlayerAdded` / `PlayerRemoving` connections in a Service's `Start()`, which live as long as the server.
2. **One Maid per lifetime:** one per player (server), one per character, one per UI screen. Clean it up when that thing ends: on `PlayerRemoving`, `CharacterRemoving` or when the screen closes.
3. **Player-keyed tables** (`profiles[player]`, cooldowns, `states`) are cleared on `PlayerRemoving`. A `Player` key left in a table is a leak.
4. **Loops** run as `task.spawn` / `task.delay` threads that check an exit condition (`player.Parent == Players`, an `alive` flag) or are cancelled through the Maid with `task.cancel`. Never write `while true do` without an exit, except the one autosave loop per Service.
5. **Destroy, don't just unparent.** Call `:Destroy()` on instances you created; it also disconnects their events. Setting `Parent = nil` keeps them in memory.
6. Prefer `:Once()` for one-shot events. Never connect inside a handler that can fire repeatedly.
7. Don't capture `Player` or `Instance` references in closures that outlive them.

## 2. Maid
Location: `src/shared/Maid.luau` (→ `ReplicatedStorage.Maid`).
Community alternatives Trove and Janitor ([[Community-Modules]]) are not used; the in-house Maid stays the standard.

```lua
--!strict
export type Task = RBXScriptConnection | Instance | thread | () -> ()

local Maid = {}
Maid.__index = Maid

export type Maid = typeof(setmetatable({} :: { _tasks: { Task } }, Maid))

function Maid.new(): Maid
	return setmetatable({ _tasks = {} }, Maid)
end

function Maid.Give<T>(self: Maid, item: T & Task): T
	table.insert(self._tasks, item)
	return item
end

function Maid.Clean(self: Maid)
	local tasks = self._tasks
	self._tasks = {}
	for i = #tasks, 1, -1 do -- reverse: undo in the opposite order to setup
		local item = tasks[i]
		if typeof(item) == "RBXScriptConnection" then
			item:Disconnect()
		elseif typeof(item) == "Instance" then
			item:Destroy()
		elseif typeof(item) == "thread" then
			if coroutine.status(item) ~= "dead" then task.cancel(item) end
		else
			item()
		end
	end
end

Maid.Destroy = Maid.Clean
return Maid
```

## 3. Cleanup on PlayerRemoving
```lua
--!strict
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local playerMaids: { [Player]: Maid.Maid } = {}
local cooldowns: { [Player]: number } = {}

local function onPlayerAdded(player: Player)
	local maid = Maid.new()
	playerMaids[player] = maid

	maid:Give(player.CharacterAdded:Connect(function(character: Model)
		-- Per-character maid would go here, cleaned on CharacterRemoving.
	end))
	maid:Give(task.spawn(function()
		while player.Parent == Players do
			task.wait(60) -- periodic per-player work
		end
	end))
	maid:Give(function()
		cooldowns[player] = nil -- clear player-keyed tables
	end)
end

Players.PlayerAdded:Connect(onPlayerAdded)
Players.PlayerRemoving:Connect(function(player: Player)
	local maid = playerMaids[player]
	if maid then
		playerMaids[player] = nil
		maid:Clean() -- runs after DataStore save; see [[DataStore-Protocol]]
	end
end)
```

---

## Related
- Bridges: [[Loop-Health-Checklist]] · [[Network-and-Technical-Requirements]]
- [[Luau-Architecture]] · [[Security-Standards]] · [[DataStore-Protocol]]
- [[Agent-Core-Directives]]

## LihFolk References
- [[Events Signals and Connections]]
- [[Memory Budgets and Leaks]]
- [[Hunting Memory Leaks Step by Step]]
