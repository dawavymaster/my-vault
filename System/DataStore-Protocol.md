---
title: DataStore Protocol
created: 2026-11-02
tags:
  - system
  - luau
  - datastore
  - security
type: system
status: active
---

# DataStore Protocol

## TL;DR
- One Service owns all DataStore calls; session locking is required (`game.JobId`, stale-lock takeover).
- Every call goes through `withRetry` in `pcall` with exponential backoff; save everyone on shutdown.

Rules for saving and loading player data. Data is only ever changed by the server, as set out in [[Security-Standards]]. It is owned by a Service ([[Luau-Architecture]]).

## 1. Rules
1. **One owner.** A single Service (for example `DataService`) is the only code that calls DataStore APIs. Other Services read and change the profile through its API.
2. **Session locking is required.** A profile is loaded only if it has no lock, its lock belongs to this server (`game.JobId`), or its lock is stale (older than `LOCK_TTL`). Every save refreshes the lock, and the final save releases it.
3. **Retries with exponential backoff.** Every `GetAsync` / `UpdateAsync` / `SetAsync` call runs inside `pcall` through `withRetry`: delays of 1, 2, 4, 8 s… plus random jitter, up to `MAX_RETRIES`.
4. **`UpdateAsync` only** for writes, never `SetAsync`, so the lock and the version can be checked inside the transform.
5. **Never save unloaded data.** If loading fails after every retry, kick the player. A profile that never loaded is never saved, because saving it would wipe their real data.
6. **Save triggers:** autosave every 60–120 s, on `PlayerRemoving` (save and release), and in `game:BindToClose()` (save every profile at once and wait for all of them, within the 30 s shutdown limit).
7. **Sanitize on load:** check the type and range of every field and migrate by `version` before use ([[Security-Standards#2. Type-Check Every Remote Argument]] applies to stored data too).
8. Clean up memory after the final save ([[Memory-Management#3. Cleanup on PlayerRemoving]]).

## 2. Retry with Backoff
```lua
--!strict
local MAX_RETRIES = 5

local function withRetry<T>(label: string, fn: () -> T): (boolean, T?)
	for attempt = 1, MAX_RETRIES do
		local ok, result = pcall(fn)
		if ok then
			return true, result
		end
		warn(`[DataService] {label} attempt {attempt} failed: {result}`)
		if attempt < MAX_RETRIES then
			task.wait(2 ^ (attempt - 1) + math.random()) -- 1, 2, 4, 8 s + jitter
		end
	end
	return false, nil
end
```

## 3. Session-Locked Load & Save
```lua
--!strict
local LOCK_TTL = 1800 -- seconds; autosave refreshes the lock well before this

type Stored = { lock: { jobId: string, time: number }?, data: { [string]: any } }

local function load(store: DataStore, key: string): { [string]: any }?
	local acquired = false
	local ok, stored = withRetry("Load", function()
		return store:UpdateAsync(key, function(old: Stored?): Stored?
			local current: Stored = old or { data = {} }
			local lock = current.lock
			if lock and lock.jobId ~= game.JobId and os.time() - lock.time < LOCK_TTL then
				acquired = false
				return nil -- another server owns it; abort without writing
			end
			acquired = true
			current.lock = { jobId = game.JobId, time = os.time() }
			return current
		end)
	end)
	if not ok or not acquired or stored == nil then
		return nil -- caller kicks the player and never saves
	end
	return (stored :: Stored).data
end

local function save(store: DataStore, key: string, data: { [string]: any }, release: boolean): boolean
	return (withRetry("Save", function()
		return store:UpdateAsync(key, function(old: Stored?): Stored?
			if old and old.lock and old.lock.jobId ~= game.JobId then
				return nil -- lost the lock; never overwrite another server's session
			end
			return { data = data, lock = if release then nil else { jobId = game.JobId, time = os.time() } }
		end)
	end))
end
```
If the lock is held, `load` returns `nil` without retrying. Callers retry it a few times, a few seconds apart, before kicking, because the previous server may still be saving.

## 4. Shutdown
```lua
game:BindToClose(function()
	local pending = 0
	for player, data in profiles do
		pending += 1
		task.spawn(function()
			save(STORE, keyFor(player), data, true)
			pending -= 1
		end)
	end
	while pending > 0 do task.wait() end
end)
```

---

## Related
- Bridges: [[Currencies-and-Resources]] · [[Player-Level]] · [[Gear-Tiers]]
- [[Security-Standards]] · [[Luau-Architecture]] · [[Memory-Management]]
- [[Agent-Core-Directives]]

## LihFolk References
- [[Session Locking and Profile Libraries]]
- [[Saving Correctly - Autosave and BindToClose]]
- [[Data Loss Prevention and Recovery]]
- [[DataStore Fundamentals]]
