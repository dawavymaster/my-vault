> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Give a Tool from a ProximityPrompt"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-scripting-luau]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7601209675945823508
date: 2026-01-30
duration_seconds: 18
views: 41100
likes: 1262
comments: 23
shares: 159
saves: 798
video_id: "7601209675945823508"
quality: keep
quality_score: 7.1
stale_risk: true
api_checked: 2026-10-24
---

# Give a Tool from a ProximityPrompt

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7601209675945823508) · 2026-01-30 · 0:18

**Stats (as reported by TikTok):** 41,100 views · 1,262 likes · 23 comments · 159 shares · 798 saves

**Original caption:** How to give tool when key is pressed in roblox studio tutorial #robloxstudiotutorial #robloxstudiotutorials #robloxdev #robloxstudio

![[dminer_rbx-7601209675945823508-cover.jpg|240]]

## Summary

A pick-up stand for a tool. Duplicate your tool and move the copy into **ReplicatedStorage** as the template. On the original in Workspace, delete everything except the **Handle** and anchor it, so it becomes a display prop. Put a ProximityPrompt and a Script inside it. On `Triggered`, the script clones the template into the player's Backpack. Enter your tool's name in the script. (The caption says "when key is pressed", meaning the prompt's E key.)

## Key points

- Display prop plus stored template is a clean pattern. The world object is just visuals, and the real tool is cloned on demand.
- `ProximityPrompt.Triggered` passes the player who used it, so no character lookup is needed.
- Change the prompt's ActionText and ObjectText ("Pick Up" / tool name) so players know what they get.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2026-01-30 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- `ProximityPrompt.Triggered(player)`, `Instance:Clone()`, `Backpack`: current (checked 2026-10-24).
- Store templates in **ServerStorage** instead of ReplicatedStorage. The server script is the only thing that needs them, and clients can't see ServerStorage.
- **Missing from the video:** nothing stops a player from mashing E and getting 20 copies. Check the Backpack and the character for an existing copy first.
- The same pattern covers his gift-box video ("gift that gives tool", skipped as a duplicate). Only the prop model is different.

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- Script inside a ProximityPrompt on the display prop (original example)
local ServerStorage = game:GetService("ServerStorage")
local TOOL_NAME = "ClassicSword"
local template = ServerStorage:WaitForChild("Tools"):WaitForChild(TOOL_NAME)
local prompt = script.Parent

prompt.ActionText = "Pick Up"
prompt.ObjectText = TOOL_NAME

prompt.Triggered:Connect(function(player)
	local backpack = player:FindFirstChildOfClass("Backpack")
	local character = player.Character
	if not backpack then return end
	if backpack:FindFirstChild(TOOL_NAME) or (character and character:FindFirstChild(TOOL_NAME)) then
		return -- already has one
	end
	template:Clone().Parent = backpack
end)
```

## Keyframes

**0:02**

![[dminer_rbx-7601209675945823508-frame_01_002s.jpg]]

**0:06**

![[dminer_rbx-7601209675945823508-frame_02_006s.jpg]]

**0:11**

![[dminer_rbx-7601209675945823508-frame_03_011s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- Guide - ProximityPrompts
- Guide - Tools and Combat Hitboxes
- e_tools_and_leaderboards
- d_buttons_world_guis_prompts
- [[TikTok - dminer_rbx - Remove Tools When a Part Is Touched]]
- Skill - Scripting (Luau)

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 4 dev terms (prompt, script, server, tutorial), 5 step cues, 59 transcript words
