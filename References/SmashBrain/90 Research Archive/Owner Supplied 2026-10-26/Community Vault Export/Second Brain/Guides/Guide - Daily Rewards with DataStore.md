> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Daily Rewards with DataStore

**Use this for:** "claim your daily reward" with a streak (day 1 → day 7 gets bigger), using server time so changing your PC clock can't cheat it.

## Steps
1. Put a **RemoteFunction** named `ClaimDaily` in ReplicatedStorage. The client only *asks*; the server decides.
2. On the server, store per player `{ LastClaim = os.time(), Streak = 1 }` (a number of seconds and a day count).
3. Use `os.time()` **on the server** (Unix seconds, UTC). Never accept a time from the client.
4. Claim with `GlobalDataStore:UpdateAsync()` so the check and the write happen together. Inside the callback:
   - not ready yet (less than ~20 h since `LastClaim`) → `return nil` (cancels the write)
   - more than 48 h → streak resets to 1; otherwise `Streak + 1`
   - return the new table
5. Only after the write succeeds, give the reward (coins, item).
6. Client: a button calls `ClaimDaily:InvokeServer()` and shows the result; show the time left with the same rule.

## Code (server Script)
```lua
local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local dailyStore = DataStoreService:GetDataStore("DailyReward_v1")
local claimRemote = ReplicatedStorage:WaitForChild("ClaimDaily") -- RemoteFunction

local COOLDOWN = 20 * 60 * 60      -- claim again after 20 h
local STREAK_RESET = 48 * 60 * 60  -- skip 48 h and the streak restarts
local REWARDS = { 50, 75, 100, 150, 200, 300, 500 } -- day 1..7, then loops
local busy: { [Player]: boolean } = {}

claimRemote.OnServerInvoke = function(player)
	if busy[player] then return false, "Busy" end
	busy[player] = true

	local now = os.time()
	local reward = 0
	local ok, err = pcall(function()
		dailyStore:UpdateAsync("Player_" .. player.UserId, function(old)
			reward = 0 -- the callback can run more than once: reset every time
			old = old or { LastClaim = 0, Streak = 0 }
			local since = now - old.LastClaim
			if since < COOLDOWN then
				return nil -- not ready: cancel the write
			end
			local streak = if since > STREAK_RESET then 1 else old.Streak + 1
			reward = REWARDS[(streak - 1) % #REWARDS + 1]
			return { LastClaim = now, Streak = streak }
		end)
	end)
	busy[player] = nil

	if not ok then
		warn("Daily claim failed:", err)
		return false, "Try again in a minute"
	end
	if reward == 0 then return false, "Come back later" end

	local stats = player:FindFirstChild("leaderstats")
	local coins = stats and stats:FindFirstChild("Coins")
	if coins then coins.Value += reward end
	return true, reward
end

Players.PlayerRemoving:Connect(function(player) busy[player] = nil end)
```

## Gotchas
- The `UpdateAsync` callback **must not yield** and may run several times if another server wrote the key at the same moment. Keep it pure and reset outputs (like `reward`) at the top.
- Returning `nil` from the callback cancels the write; that's how "not ready yet" avoids wasting a write.
- Two stores = two saves that can disagree: if the claim is saved but the coin save later fails, the player loses that reward. For a real game, put `LastClaim`/`Streak` **inside your main player data** ([[Guide - ProfileStore Save System]] or [[Guide - DataStore Save System]]) and update both together.
- Rate-limit with the `busy` flag: spam clicks would otherwise queue many DataStore requests and burn your budget.
- `os.time()` is UTC. A "resets at midnight" design should compute the day with `os.date("!*t", now)` and compare dates, not a 24 h timer.
- Test in Studio needs **Enable Studio Access to API Services** and a published place.

## Official / source docs
- https://create.roblox.com/docs/cloud-services/data-stores
- https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits
- https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore

## Related notes
- [[Guide - DataStore Save System]]
- [[Guide - ProfileStore Save System]]
- [[Guide - Leaderstats and Leaderboards]]
- [[Guide - RemoteEvent Security and Server Validation]]

## Skills
- Skill - Data Saving
- Skill - Game Design
- Skill - Monetization

## In my existing vault
- DataStore UpdateAsync
- DataStore Request Budgets
- RemoteFunctions
- Progression and Balance

Back to Second Brain Home
