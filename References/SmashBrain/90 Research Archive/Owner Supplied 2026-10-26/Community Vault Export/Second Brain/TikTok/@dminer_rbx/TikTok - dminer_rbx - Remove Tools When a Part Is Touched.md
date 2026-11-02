> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Remove Tools When a Part Is Touched"
tags: [source/tiktok, lesson/video, type/technique, topic-scripting-luau]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7580060338767334668
date: 2025-12-04
duration_seconds: 18
views: 35900
likes: 770
comments: 20
shares: 60
saves: 426
video_id: "7580060338767334668"
quality: keep
quality_score: 12.1
stale_risk: true
api_checked: 2026-10-24
---

# Remove Tools When a Part Is Touched

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7580060338767334668) · 2025-12-04 · 0:18

**Stats (as reported by TikTok):** 35,900 views · 770 likes · 20 comments · 60 shares · 426 saves

**Original caption:** How to remove tools when part is touched in roblox studio tutorial #robloxstudio #robloxstudiotutorial #robloxstudiotutorials #robloxstudiogame

![[dminer_rbx-7580060338767334668-cover.jpg|240]]

## Summary

A "Remove Tools" zone: make a Part, scale it, make it see-through, turn **CanCollide off** and **Anchored on**, then add a Script inside the part with his code (behind a Discord link). When a player walks in, their tools are removed. He tests it with a few Toolbox tools.

## Key points

- CanCollide off lets players walk into the zone. Anchored keeps it in place. `CanTouch` must stay on or `Touched` never fires.
- Tools live in two places: the equipped one is inside the **character**, the rest are in the player's **Backpack**. Clear both.
- Tools in **StarterGear** come back on every respawn. Clear that too if the removal should last.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2025-12-04 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- `BasePart.Touched`, `BasePart.CanTouch`, `Players:GetPlayerFromCharacter()`, `Backpack`, `Instance:Destroy()`: current (checked 2026-10-24).
- Run this in a server Script, as he does, so the removal replicates.
- `Touched` fires many times while a player stands in the zone. That's harmless here because removing nothing twice is fine, but use a cooldown if you add effects or sounds.

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- Script inside the zone Part (original example)
local Players = game:GetService("Players")
local zone = script.Parent

local function clearTools(container)
	if not container then return end
	for _, item in container:GetChildren() do
		if item:IsA("Tool") then
			item:Destroy()
		end
	end
end

zone.Touched:Connect(function(hit)
	local player = Players:GetPlayerFromCharacter(hit.Parent)
	if not player then return end
	clearTools(player.Character)                     -- equipped tool
	clearTools(player:FindFirstChildOfClass("Backpack"))
	-- clearTools(player:FindFirstChild("StarterGear")) -- uncomment to stop them coming back
end)
```

## Keyframes

**0:02**

![[dminer_rbx-7580060338767334668-frame_01_002s.jpg]]

**0:06**

![[dminer_rbx-7580060338767334668-frame_02_006s.jpg]]

**0:11**

![[dminer_rbx-7580060338767334668-frame_03_011s.jpg]]

**0:15**

![[dminer_rbx-7580060338767334668-frame_04_015s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- Guide - Tools and Combat Hitboxes
- e_tools_and_leaderboards
- [[TikTok - dminer_rbx - Give a Tool from a ProximityPrompt]]
- Skill - Scripting (Luau)

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 8 dev terms (part, scale, script, server, toolbox, touched), 7 step cues, 58 transcript words
