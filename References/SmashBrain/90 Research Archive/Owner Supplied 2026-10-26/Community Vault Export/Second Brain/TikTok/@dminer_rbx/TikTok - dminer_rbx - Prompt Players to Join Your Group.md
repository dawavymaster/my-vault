> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Prompt Players to Join Your Group"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-publishing-growth, topic-scripting-luau]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7582270133138246968
date: 2025-12-10
duration_seconds: 20
views: 256400
likes: 11400
comments: 120
shares: 1340
saves: 7076
video_id: "7582270133138246968"
quality: keep
quality_score: 11.7
stale_risk: true
api_checked: 2026-10-24
---

# Prompt Players to Join Your Group

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7582270133138246968) · 2025-12-10 · 0:20

**Stats (as reported by TikTok):** 256,400 views · 11,400 likes · 120 comments · 1,340 shares · 7,076 saves

**Original caption:** How to prompt player to join the group in roblox studio tutorial #robloxstudio #robloxstudiotutorial #robloxstudiotutorials #robloxstudiogame

![[dminer_rbx-7582270133138246968-cover.jpg|240]]

## Summary

His most-viewed how-to in this set (256K views). Make a see-through Part, insert a **ProximityPrompt** and a Script into it, set the Script's **RunContext to Client**, paste his code (behind a Discord link), then copy your group (community) ID from its roblox.com page and paste it into the script. Triggering the prompt opens Roblox's built-in "Join community" dialog.

## Key points

- `GroupService:PromptJoinAsync(groupId)` shows the official join dialog to the local player, so it must run on the client.
- Using a Script with `RunContext = Client` lets the code live in the Part in Workspace instead of in StarterPlayerScripts.
- The group ID is the number in the community page URL. Roblox now calls groups "communities" in the UI.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2025-12-10 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- `GroupService:PromptJoinAsync(groupId)`: current, yields (checked 2026-10-24). It returns an `Enum.GroupMembershipStatus`, and returns `None` if the player can't join.
- **Deprecated nearby:** `Player:IsInGroup()` is now deprecated. Use **`Player:IsInGroupAsync()`** to skip the prompt for players who are already members.
- `Script.RunContext = Client` and `ProximityPrompt.Triggered` are both current.
- Growth tie-in: a group-join prompt pairs well with a small in-game reward for members, verified on the server with `IsInGroupAsync`. See Guide - Growing a Roblox Game (Rasdevblox Playbook).

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- Script (RunContext = Client) inside a ProximityPrompt (original example)
local GroupService = game:GetService("GroupService")
local Players = game:GetService("Players")

local GROUP_ID = 0 -- your community ID from its URL
local prompt = script.Parent
local player = Players.LocalPlayer

prompt.Triggered:Connect(function(who)
	if who ~= player then return end
	local ok, inGroup = pcall(function()
		return player:IsInGroupAsync(GROUP_ID)
	end)
	if ok and inGroup then
		prompt.ActionText = "Already a member"
		return
	end
	pcall(function()
		GroupService:PromptJoinAsync(GROUP_ID)
	end)
end)
```

## Keyframes

**0:02**

![[dminer_rbx-7582270133138246968-frame_01_002s.jpg]]

**0:06**

![[dminer_rbx-7582270133138246968-frame_02_006s.jpg]]

**0:10**

![[dminer_rbx-7582270133138246968-frame_03_010s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- Guide - ProximityPrompts
- h_creator_hub_assets_groups
- d_buttons_world_guis_prompts
- Guide - Growing a Roblox Game (Rasdevblox Playbook)
- Skill - Scripting (Luau)

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 7 dev terms (client, part, prompt, scale, script, server), 8 step cues, 66 transcript words
