> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Owner Welcome Message"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7568789969947495682
source: https://www.tiktok.com/@pr0_devv/video/7568789969947495682
date: 2025-11-04
upload_time_utc: 2025-11-04T16:00:00Z
duration_seconds: 68
views: 4219
likes: 89
comments: 8
shares: 5
saves: 48
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["coding", "lua", "luau", "robloxfyp", "robloxgamedev", "robloxstudio", "robloxstudiotutorial"]
video_id: "7568789969947495682"
transcript_language: "en"
quality: keep
quality_reason: "shows comparing Player.UserId with a stored owner id to branch a join message; small but concrete"
---

# Owner Welcome Message

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7568789969947495682) · 2025-11-04 · 1:08

**Stats (as reported by TikTok):** 4,219 views · 89 likes · 8 comments · 5 shares · 48 saves

![[pr0_devv-7568789969947495682-01.jpg|240]]

## Summary

Builds on his earlier welcome-message script. He adds a separate owner message: store the owner's user id (copied from the number in your roblox.com profile URL), and when someone joins, compare `player.UserId` to it. One `displayMessage` function then picks the owner or the normal greeting. Rich-text tags style the text.

## Steps

1. Start from a script that shows a welcome message when a player joins.
2. Write a second function for the owner's message (rich text tags are allowed for styling).
3. Save the owner id in a variable. It's the number in your profile URL, `roblox.com/users/<id>/profile`.
4. Add a `displayMessage(player)` that checks `player.UserId == OWNER_ID` and calls the matching function. Call it everywhere instead of calling the message functions directly.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Players.PlayerAdded`
- `Player.UserId`
- `game.CreatorId`
- `TextChannel:DisplaySystemMessage`
- `TextChatService`

## Gotchas

- Compare `UserId` (a number), not `Name` or `DisplayName`, because those can change or be copied.
- For a group-owned game, `game.CreatorId` is the group id. Use `player:GetRankInGroup()` instead.
- `TextChannel:DisplaySystemMessage` only works from a LocalScript. Do the identity check on the server if the message unlocks anything.
- His VIP version wasn't out yet at import time.

## Example (original Luau, not the creator's code)

```lua
-- LocalScript in StarterPlayerScripts
local Players = game:GetService("Players")
local TextChatService = game:GetService("TextChatService")

local OWNER_ID = game.CreatorId -- works for user-owned places; hard-code for groups
local general = TextChatService:WaitForChild("TextChannels"):WaitForChild("RBXGeneral")

local function greet(player: Player)
	if player.UserId == OWNER_ID then
		general:DisplaySystemMessage(`<font color="#FFD54F"><b>The owner {player.DisplayName} has arrived!</b></font>`)
	else
		general:DisplaySystemMessage(`Welcome, {player.DisplayName}!`)
	end
end

Players.PlayerAdded:Connect(greet)
for _, p in Players:GetPlayers() do greet(p) end
```

## Caption

Owner welcome message in ROBLOX STUDIO #robloxfyp #robloxstudio #robloxgamedev #coding #robloxstudiotutorial #lua #luau

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` Hello everyone, ProDev here. In a previous video, I made this welcome message.
- `[0:06]` Someone requested I add a separate message for the owner. I will do the VIP message in another
- `[0:12]` video. Ready, let's begin. We'll start with the code from the previous video.
- `[0:18]` Let's define a new function for displaying the owner message.
- `[0:23]` You can customize this however you like, use tags for fancy graphics.
- `[0:28]` To test this works, we will use this function no matter what.
- `[0:35]` And it works. Next we'll define a variable to hold the owner's id.
- `[0:40]` To get your id, go to your profile and copy this number from the URL.
- `[0:45]` Paste it, now add some changes to the script. I added this display message function,
- `[0:51]` which decides which message to use. We also call this function here, and here,
- `[0:56]` instead of the message functions directly. And you're done.
- `[1:04]` VIP messages will come in a later video. Thanks for watching.

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:06**

![[pr0_devv-7568789969947495682-01.jpg]]

**0:16**

![[pr0_devv-7568789969947495682-02.jpg]]

**0:28**

![[pr0_devv-7568789969947495682-03.jpg]]

**0:45**

![[pr0_devv-7568789969947495682-04.jpg]]

**0:52**

![[pr0_devv-7568789969947495682-05.jpg]]

**1:00**

![[pr0_devv-7568789969947495682-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - RemoteEvents in Two Minutes]]
- [[TikTok - pr0_devv - Make the Character Face the Mouse]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - UI and GUI

**In the vault:**

- TextChatService
- Text Chat Commands
- Chat

**Other TikTok creators:** [[TikTok Creators]]
