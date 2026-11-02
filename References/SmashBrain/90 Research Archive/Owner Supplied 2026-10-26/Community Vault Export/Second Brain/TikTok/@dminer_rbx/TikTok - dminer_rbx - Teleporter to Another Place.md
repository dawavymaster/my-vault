> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Teleporter to Another Place"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-scripting-luau]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7647965672714128648
date: 2026-06-05
duration_seconds: 24
views: 557100
likes: 28400
comments: 348
shares: 3509
saves: 20514
video_id: "7647965672714128648"
quality: keep
quality_score: 7.9
stale_risk: false
api_checked: 2026-10-24
---

# Teleporter to Another Place

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7647965672714128648) · 2026-06-05 · 0:24

**Stats (as reported by TikTok):** 557,100 views · 28,400 likes · 348 comments · 3,509 shares · 20,514 saves

**Original caption:** How to make teleporter to another place in Roblox Studio Tutorial #robloxstudio #robloxstudiotutorial #robloxstudiotutorials #robloxstudiogame

![[dminer_rbx-7647965672714128648-cover.jpg|240]]

## Summary

A queue-pad teleporter ("Players: 0/4 · 15s") that sends a group to a second place in the same experience. Open **Asset Manager → Places** and add a new place, then open and **publish** it. Next, import his teleporter model (link in his comments), drag its folders into the right services and Ungroup. Set **max players** and **wait time** in its config, duplicate the pad for more teleporters, and paste the new place's **Place ID** into the script.

## Key points

- Places inside one experience share DataStores and can send players back and forth, which suits a lobby → match setup.
- A queue pad groups players, counts down, then teleports them all together.
- The new place must be published, or the teleport fails.

## API check and corrections (Creator Docs, 2026-10-24)

- **Use `TeleportService:TeleportAsync(placeId, players, teleportOptions)`** on the server (checked 2026-10-24). The docs mark `TeleportPartyAsync` and `TeleportToPlaceInstance` deprecated, and say not to use client-side `Teleport()` for new work. If his model calls one of the old methods, update it.
- `TeleportAsync` is **server-only**, handles at most **50 players per call**, and can only group-teleport within one experience.
- Per the docs, **teleports don't work in Studio playtests**. Publish and test in the Roblox client.
- Teleporting to a *different* experience you don't own needs **Allow Third Party Teleports** (Experience Settings → Security). It isn't needed between places you own.
- Wrap the call in `pcall` and retry on failure. Teleports can fail from server load or a full destination.
- His model is a third-party asset. Check it for `require(` calls before use (see the security notes linked below).

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- Script inside the pad Part: simple 15s queue (original example)
local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")

local PLACE_ID = 0  -- your published sub-place
local MAX, WAIT = 4, 15
local pad = script.Parent
local queue = {}

local function count() local n = 0 for _ in queue do n += 1 end return n end

pad.Touched:Connect(function(hit)
	local player = Players:GetPlayerFromCharacter(hit.Parent)
	if player and not queue[player] and count() < MAX then
		queue[player] = true
	end
end)

Players.PlayerRemoving:Connect(function(p) queue[p] = nil end)

while true do
	task.wait(WAIT)
	local group = {}
	for player in queue do table.insert(group, player) end
	table.clear(queue)
	if #group > 0 then
		local ok, err = pcall(function()
			TeleportService:TeleportAsync(PLACE_ID, group)
		end)
		if not ok then warn("Teleport failed:", err) end
	end
end
```

A real version also removes players who step off the pad (`TouchEnded` or a distance check) and shows the count on a BillboardGui.

## Keyframes

**0:07**

![[dminer_rbx-7647965672714128648-frame_02_007s.jpg]]

**0:12**

![[dminer_rbx-7647965672714128648-frame_03_012s.jpg]]

**0:16**

![[dminer_rbx-7647965672714128648-frame_04_016s.jpg]]

**0:21**

![[dminer_rbx-7647965672714128648-frame_05_021s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- n_teleport_gotchas
- Guide - Round System
- f_rounds_teams_loop
- Guide - DataStore Save System
- [[TikTok - dminer_rbx - How require() Backdoors Break Your Game]]

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 2 dev terms (script, tutorial), 10 step cues, 88 transcript words
