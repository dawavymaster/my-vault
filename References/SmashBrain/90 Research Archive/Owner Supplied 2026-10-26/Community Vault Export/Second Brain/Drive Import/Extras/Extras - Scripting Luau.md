> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-scripting-luau
---
# Extras - Scripting Luau

Added on top of the Drive notes in [[skill_scripting_luau]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Verified vs create.roblox.com/docs (Oct 2026):** DataStore numbers in [[j_datastore_limits_session_locking]] are correct: 50-character names/keys/scopes, 4,194,304-character values, 25 MB/min read and 4 MB/min write per key, storage 500 MB + 1 MB × lifetime users, and per-server 60 + 40 × players for Get/Set/Remove.
- **Gap filled (missing from the notes):** there is also an **experience-wide** budget shared by all servers *and* Open Cloud: standard reads 300 + 40 × concurrent users/min, writes 300 + 20 × users, lists 300 + 2 × users. Big Open Cloud jobs can throttle your live game.
- **Gap filled:** a failed write may still have happened, so verify with a read that skips the cache (also noted in the docs).

## Original Luau example
```lua
-- Server: save with retry + backoff (UpdateAsync, never blind SetAsync)
local DataStoreService = game:GetService("DataStoreService")
local store = DataStoreService:GetDataStore("PlayerData_v1")
local function save(userId: number, data)
	for attempt = 1, 4 do
		local ok, err = pcall(store.UpdateAsync, store, "u_" .. userId, function()
			return data, { userId }
		end)
		if ok then return true end
		warn("save failed", attempt, err)
		task.wait(2 ^ attempt + math.random())
	end
	return false
end
```

## Links
Drive hub: [[skill_scripting_luau]] · Second Brain: Skill - Scripting (Luau) · Skill - Data Saving · Skill - Frameworks · Second Brain Home · Index: [[Drive Import Home]]
