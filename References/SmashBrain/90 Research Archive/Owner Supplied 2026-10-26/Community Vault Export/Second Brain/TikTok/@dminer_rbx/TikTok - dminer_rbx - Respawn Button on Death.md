> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Respawn Button on Death"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-ui-gui, topic-scripting-luau]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7573354858598763832
date: 2025-11-16
duration_seconds: 34
views: 47400
likes: 1408
comments: 18
shares: 153
saves: 804
video_id: "7573354858598763832"
quality: keep
quality_score: 10.5
stale_risk: true
api_checked: 2026-10-24
---

# Respawn Button on Death

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7573354858598763832) · 2025-11-16 · 0:34

**Stats (as reported by TikTok):** 47,400 views · 1,408 likes · 18 comments · 153 shares · 804 saves

**Original caption:** How to make respawn button in roblox studio tutorial #robloxstudiotutorial #robloxstudiotutorials #robloxstudiogame #robloxstudio

![[dminer_rbx-7573354858598763832-cover.jpg|240]]

## Summary

A death screen with a **Respawn** button instead of auto-respawn. He builds a ScreenGui with a full-screen Frame (size 1,1, black, partly transparent), a TextButton and an optional TextLabel. Then he turns off **CharacterAutoLoads** on the Players service, adds two RemoteEvents (one to show the death screen, one to ask for a respawn), writes a server Script in ServerScriptService and a LocalScript inside the Frame, and sets the Frame to hidden by default. His scripts are behind a Discord link, so the steps here come from the voiceover and the visible Explorer and code.

## Key points

- `Players.CharacterAutoLoads = false` stops automatic respawning, so the server decides when a character loads.
- Server: on `Humanoid.Died`, fire the client to show the screen. Client: the button fires a RemoteEvent. Server: load the character again.
- Keep the death Frame hidden by default and only show it when the server says the player died.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2025-11-16 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- `Players.CharacterAutoLoads`, `Humanoid.Died`, `RemoteEvent`, `GuiButton.Activated`: current (checked 2026-10-24).
- **Deprecated:** `Player:LoadCharacter()` is now marked deprecated in the docs and replaced by **`Player:LoadCharacterAsync()`**. Use the Async version in new code.
- **Missing from the video:** with `CharacterAutoLoads` off, nobody spawns at all, *even on join*, until you call `LoadCharacterAsync()`. You have to spawn players yourself in `PlayerAdded`.
- **Validate on the server:** treat the respawn remote as a request. Only respawn if the player's character is actually dead, and rate-limit it. Otherwise an exploiter can spam it to reset at will. See Guide - RemoteEvent Security and Server Validation.
- UI note: a ScreenGui in StarterGui is re-cloned on every respawn while `ResetOnSpawn` is true (the default). Set `ResetOnSpawn = false` on this GUI so the death screen's script isn't recreated each life. Set `IgnoreGuiInset = true` if the black overlay should also cover the top bar area.

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- Script in ServerScriptService (original example)
-- Needs two RemoteEvents in ReplicatedStorage: ShowDeathScreen, RequestRespawn
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local showDeath = ReplicatedStorage:WaitForChild("ShowDeathScreen")
local requestRespawn = ReplicatedStorage:WaitForChild("RequestRespawn")

Players.CharacterAutoLoads = false

local function spawnPlayer(player)
	player:LoadCharacterAsync()
	local humanoid = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.Died:Once(function()
			showDeath:FireClient(player)
		end)
	end
end

Players.PlayerAdded:Connect(spawnPlayer)

local lastRequest = {}
requestRespawn.OnServerEvent:Connect(function(player)
	local now = os.clock()
	if lastRequest[player] and now - lastRequest[player] < 1 then return end
	lastRequest[player] = now

	local humanoid = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if humanoid and humanoid.Health > 0 then return end -- only dead players may respawn
	spawnPlayer(player)
end)

Players.PlayerRemoving:Connect(function(player)
	lastRequest[player] = nil
end)
```

The LocalScript in the Frame only needs two things. On `ShowDeathScreen.OnClientEvent`, set the Frame's `Visible = true`. On the button's `Activated`, hide the Frame and call `RequestRespawn:FireServer()`.

## Keyframes

**0:02**

![[dminer_rbx-7573354858598763832-frame_01_002s.jpg]]

**0:07**

![[dminer_rbx-7573354858598763832-frame_02_007s.jpg]]

**0:17**

![[dminer_rbx-7573354858598763832-frame_04_017s.jpg]]

**0:21**

![[dminer_rbx-7573354858598763832-frame_05_021s.jpg]]

**0:31**

![[dminer_rbx-7573354858598763832-frame_07_031s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- Guide - RemoteEvent Security and Server Validation
- j_server_security_validation
- Skill - UI and GUI
- Extras - UI GUI
- Guide - Round System
- Skill - Scripting (Luau)

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 6 dev terms (frame, local script, script, server, text label, tutorial), 6 step cues, 98 transcript words
