> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [deep-dive, type/system, data-saving]
created: 2026-10-23
---
# Deep Dive - DataStore Session Locking and Retries

**What this is:** how to build a *session lock* yourself with plain `DataStoreService` and `UpdateAsync`, plus retries with backoff. You'll learn what ProfileStore does under the hood and why item duping happens.
**When to use it:** to understand the idea, or for a small game where you don't want a library. For a real game with trading or paid items, Guide - ProfileStore Save System is still the safer pick.

## The problem in one picture
1. A player leaves Server A. Server A starts saving (this takes a moment).
2. The player joins Server B right away. Server B loads the **old** data, because A hasn't finished.
3. A's save lands, then B saves over it later. Progress gets lost (rollback). Or, if the player traded an item away on A, the item now exists twice (dupe).

The basic guide (Guide - DataStore Save System) points this out under "No session lock". This note fills that gap.

## The idea: a lock stored next to the data
Save one table per player:

```lua
-- shape of what's stored under "Player_<UserId>"
{
	Data = { Coins = 120, Level = 4 },
	Lock = { JobId = "<server id>", Time = 1761280000 }, -- nil when nobody owns it
}
```

- **Loading** = "claim the lock". Inside `UpdateAsync`, look at `Lock`. If another *live* server holds it, cancel (return `nil`) and try again a bit later. If not, write your own `game.JobId` into it.
- **Saving** = "only if I still own the lock". If another server's JobId is there, don't write.
- **Leaving** = save and set `Lock = nil` (release).
- **Dead servers:** a crashed server never releases. Give the lock a timeout (`Time` older than N minutes counts as dead). Autosaves refresh `Time`.

## Facts this relies on (checked in the official docs)
- `GlobalDataStore:UpdateAsync(key, transformFunction)` reads the current value and passes it (plus a `DataStoreKeyInfo`) to your function. **If the function returns `nil`, the write is cancelled** and the value stays the same.
- If another server changed the key between the read and the write, Roblox **calls your function again** with the fresh value. So the function can run more than once. Reset any "result" variables at the top of it.
- The transform function **cannot yield** (no `task.wait`, no other DataStore calls inside it).
- It can return up to 3 values: new value, an array of UserIds, and a metadata table. If you leave out the UserIds or metadata, the existing ones are **cleared**. Return `{ userId }` every time so the key stays tagged to the player.
- `DataModel.JobId` is a unique id for the running server. **In Studio it's an empty string.**
- `DataModel:BindToClose` gives you **30 seconds** before shutdown.
- `UpdateAsync` counts against **both** the read and write limits. Per key: 25 MB/min read and 4 MB/min write throughput. A value can be up to 4,194,304 characters, and key names up to 50 characters.
- `GetAsync` results are cached for 4 seconds. That's one more reason to load through `UpdateAsync` instead of `GetAsync`.
- Studio testing needs **Game Settings > Security > Enable Studio Access to API Services**.

## Code (server Script, original example)
```lua
local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")

local store = DataStoreService:GetDataStore("PlayerData_v1")
local DEFAULT = { Coins = 0, Level = 1 }
local LOCK_TIMEOUT = 30 * 60 -- a lock older than 30 min belongs to a dead server
local MAX_ATTEMPTS = 5

local sessions: { [number]: any } = {} -- UserId -> Data we own

-- Retry a yielding call with exponential backoff (2, 4, 8, 16 s)
local function withRetries(label: string, fn: () -> ()): boolean
	for attempt = 1, MAX_ATTEMPTS do
		local ok, err = pcall(fn)
		if ok then
			return true
		end
		warn(label, "failed (attempt " .. attempt .. "):", err)
		if attempt < MAX_ATTEMPTS then
			task.wait(2 ^ attempt)
		end
	end
	return false
end

-- Try once to claim the lock. Returns "ok" | "locked" | "error", plus the data
local function tryClaim(userId: number)
	local outcome, loaded = "error", nil
	withRetries("claim " .. userId, function()
		store:UpdateAsync("Player_" .. userId, function(saved)
			outcome, loaded = "error", nil -- may run more than once: reset first
			saved = saved or { Data = table.clone(DEFAULT) }
			local lock = saved.Lock
			if lock and lock.JobId ~= game.JobId and os.time() - lock.Time < LOCK_TIMEOUT then
				outcome = "locked"
				return nil -- cancel: another live server owns this player
			end
			saved.Lock = { JobId = game.JobId, Time = os.time() }
			outcome, loaded = "ok", saved.Data
			return saved, { userId }
		end)
	end)
	return outcome, loaded
end

-- Save only if we still own the lock. release = true lets go of it.
local function save(userId: number, release: boolean): boolean
	local data = sessions[userId]
	if not data then
		return false
	end
	local owned = false
	local ok = withRetries("save " .. userId, function()
		store:UpdateAsync("Player_" .. userId, function(saved)
			owned = false
			if saved and saved.Lock and saved.Lock.JobId ~= game.JobId then
				return nil -- someone else took over: never overwrite their data
			end
			owned = true
			local lock = if release then nil else { JobId = game.JobId, Time = os.time() }
			return { Data = data, Lock = lock }, { userId }
		end)
	end)
	return ok and owned
end

Players.PlayerAdded:Connect(function(player)
	local userId = player.UserId
	for _ = 1, 6 do -- wait up to ~30 s for the old server to let go
		local outcome, data = tryClaim(userId)
		if outcome == "ok" then
			sessions[userId] = data
			if not player.Parent then -- they left while we were loading
				save(userId, true) -- release the lock right away
				sessions[userId] = nil
			end
			return
		elseif outcome == "error" then
			break
		end
		task.wait(5)
	end
	player:Kick("Your data is still saving on another server. Please rejoin in a minute.")
end)

Players.PlayerRemoving:Connect(function(player)
	save(player.UserId, true)
	sessions[player.UserId] = nil
end)

-- Autosave also refreshes the lock time so it never looks "dead"
task.spawn(function()
	while true do
		task.wait(120)
		for userId in sessions do
			task.spawn(save, userId, false)
		end
	end
end)

game:BindToClose(function()
	local pending = 0
	for userId in sessions do
		pending += 1
		task.spawn(function()
			save(userId, true)
			pending -= 1
		end)
	end
	while pending > 0 do
		task.wait(0.5)
	end
end)
```

How to use it: game code reads and changes `sessions[player.UserId].Coins`. Never touch data for a player whose entry is `nil`; that means the load hasn't finished or failed.

## Why each piece matters
| Piece | What breaks without it |
|---|---|
| Lock check on load | Two servers edit the same player → rollbacks and dupes |
| Ownership check on save | A slow old server overwrites newer progress |
| `LOCK_TIMEOUT` | A crashed server locks the player out forever |
| Autosave refreshing `Time` | Long sessions look "dead" and get stolen |
| Kick after waiting | A player plays with unsaved default data and loses everything when it saves |
| Reset variables at top of transform | A retried transform reports the wrong outcome |
| `{ userId }` as 2nd return | The key loses its UserId tag (used for data-removal requests) |

## Gotchas
- **Studio:** `JobId` is `""`. If a live server holds a player's lock, a Studio test waits and then kicks. Use a separate test data store name in Studio, e.g. `"PlayerData_v1_Studio"`.
- **Shutdown race:** `PlayerRemoving` and `BindToClose` can both save the same player. That's fine here: the second save sees no lock (we released it) and writes the same data again. If it bothers you, track a "saving" flag.
- **Budget:** under heavy load, check `DataStoreService:GetRequestBudgetForRequestType(Enum.DataStoreRequestType.UpdateAsync)` before big save bursts.
- **Don't save every change.** Change the `sessions` table in memory; save on autosave, leave and shutdown.
- **Rollbacks after a bad update:** standard data stores keep versions (`DataStore:ListVersionsAsync`, `DataStore:GetVersionAsync`). It's worth knowing they exist before you need them.

## What ProfileStore adds on top
From Guide - ProfileStore Save System and Repo - ProfileStore: messages to offline players, `OnError` logging, version queries, and a well-tested lock that handles edge cases this example skips. Writing your own is good for learning. Use the library for anything players pay for.

## Practice tasks
1. Add a `Version = 1` field and a function that upgrades old saves (e.g. renames `Gold` to `Coins`).
2. Print the outcome of every `tryClaim` and test by joining two Studio-published servers quickly.
3. Add a "saving" flag so `BindToClose` skips players already being saved by `PlayerRemoving`.

## Related
- Skill - Data Saving
- Guide - DataStore Save System
- Guide - ProfileStore Save System
- Guide - Daily Rewards with DataStore
- n_datastore_rules_gotchas
- [[Deep Dives Index]]

## Sources
- https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore (UpdateAsync, GetAsync caching)
- https://create.roblox.com/docs/reference/engine/classes/DataStoreKeyInfo
- https://create.roblox.com/docs/reference/engine/classes/DataStoreService (GetDataStore, GetRequestBudgetForRequestType)
- https://create.roblox.com/docs/reference/engine/enums/DataStoreRequestType
- https://create.roblox.com/docs/reference/engine/classes/DataModel (JobId, BindToClose)
- https://create.roblox.com/docs/cloud-services/data-stores (Studio access toggle)
- https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits (throughput, size, key length, backoff)
