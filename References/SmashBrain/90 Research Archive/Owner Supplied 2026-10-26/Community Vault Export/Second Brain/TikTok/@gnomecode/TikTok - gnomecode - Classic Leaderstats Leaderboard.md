> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Classic Leaderstats Leaderboard"
tags: [source/tiktok, lesson/video, type/technique, guide]
creator: "@gnomecode"
platform: tiktok
url: https://www.tiktok.com/@gnomecode/video/7621354986936470786
date: 2026-03-25
duration_seconds: 59
views: 3731
likes: 122
comments: 9
shares: 12
saves: 43
video_id: "7621354986936470786"
quality: keep
quality_score: 10.6
stale_risk: true
api_checked: 2026-10-24
---

# Classic Leaderstats Leaderboard

From [[@gnomecode Profile]] · [Watch on TikTok](https://www.tiktok.com/@gnomecode/video/7621354986936470786) · 2026-03-25 · 0:59

**Stats (as reported by TikTok):** 3,731 views · 122 likes · 9 comments · 12 shares · 43 saves

**Original caption:** How to create a classic Roblox leaderboard

![[gnomecode-7621354986936470786-cover.jpg|240]]

## Summary

A 59-second walkthrough of the built-in player-list leaderboard. A server Script listens for `Players.PlayerAdded`, makes a `Folder` named `leaderstats` inside each player, adds a value object (he uses a `NumberValue` called Gold with a starting value of 10), then a touch pad adds 1 Gold to whoever steps on it via `Players:GetPlayerFromCharacter()`.

## Key points

- The leaderboard is driven entirely by a folder called `leaderstats` parented to the Player. Each value object inside it becomes a column, and its `Name` is the column title.
- Set the value, parent the stat into the folder, then parent the folder to the player.
- To award points from a part, get the player from the touching part's character with `Players:GetPlayerFromCharacter(hit.Parent)` and add to `.Value` on the server.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2026-03-25 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- **Name must be all lowercase `leaderstats`.** The transcript spells it "LeaderStats", but the code on screen correctly uses `leaderstats`. The Creator Docs say Roblox won't show the board under any other name.
- `Players.PlayerAdded`, `Players:GetPlayerFromCharacter()`, `BasePart.Touched`, `Instance.new("Folder")`, `NumberValue`/`IntValue`: all current, none deprecated (checked 2026-10-24).
- He uses `NumberValue`. The docs example uses `IntValue`, which is the better fit for whole-number currency. `NumberValue` allows decimals.
- **Missing from the video:** `Touched` fires many times per step, so a pad with no cooldown pays out many times a second. Add a per-player cooldown, as in the example below.
- **New since the video (stale_risk):** the PlayerList now has **Here / Friends / Global** views. `leaderstats` feeds *Here* (this server). *Friends* and *Global* read an ordered data store you register in Creator Hub (beta). Column order can be set with a child `BoolValue` named `IsPrimary` or a `NumberValue` named `Priority`. See Guide - Leaderstats and Leaderboards for persistent boards.

## Example (original, written for this vault)

_Not the creator's code. A fresh example of the same idea._

```lua
-- Script in ServerScriptService (original example, not the video's code)
local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
	local stats = Instance.new("Folder")
	stats.Name = "leaderstats" -- exact, all lowercase

	local coins = Instance.new("IntValue")
	coins.Name = "Coins"       -- column title
	coins.Parent = stats

	stats.Parent = player
end)
```

```lua
-- Script inside a coin pad Part: pays each player at most once per second
local Players = game:GetService("Players")
local pad = script.Parent
local COOLDOWN = 1
local lastPaid = {}

pad.Touched:Connect(function(hit)
	local player = Players:GetPlayerFromCharacter(hit.Parent)
	if not player then return end
	local now = os.clock()
	if lastPaid[player] and now - lastPaid[player] < COOLDOWN then return end
	lastPaid[player] = now

	local stats = player:FindFirstChild("leaderstats")
	local coins = stats and stats:FindFirstChild("Coins")
	if coins then
		coins.Value += 1
	end
end)

Players.PlayerRemoving:Connect(function(player)
	lastPaid[player] = nil
end)
```

## Keyframes

**0:11**

![[gnomecode-7621354986936470786-frame_02_011s.jpg]]

**0:18**

![[gnomecode-7621354986936470786-frame_03_018s.jpg]]

**0:33**

![[gnomecode-7621354986936470786-frame_05_033s.jpg]]

**0:47**

![[gnomecode-7621354986936470786-frame_07_047s.jpg]]

**0:55**

![[gnomecode-7621354986936470786-frame_08_055s.jpg]]

## Related

- Profile: [[@gnomecode Profile]]

**In the vault:**

- Guide - Leaderstats and Leaderboards
- Leaderstats Convention
- Leaderboard Design
- Video - BrawlDev Scripting 16 Playerstats
- e_tools_and_leaderboards
- Guide - DataStore Save System
- Skill - Scripting (Luau)

## Source notes

- Summary written from the auto-transcript (faster-whisper small, which has some speech-to-text errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- Package quality_reason: substantive: 5 dev terms (leaderboard, leaderstats, part, script, touched), 7 step cues, 207 transcript words
