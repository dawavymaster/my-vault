> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Custom Keybinds with UserInputService"
tags: [source/tiktok, lesson/video, type/technique, guide]
creator: "@gnomecode"
platform: tiktok
url: https://www.tiktok.com/@gnomecode/video/7617842764096474390
date: 2026-03-16
duration_seconds: 52
views: 12700
likes: 158
comments: 2
shares: 4
saves: 62
video_id: "7617842764096474390"
quality: keep
quality_score: 8.3
stale_risk: true
api_checked: 2026-10-24
---

# Custom Keybinds with UserInputService

From [[@gnomecode Profile]] · [Watch on TikTok](https://www.tiktok.com/@gnomecode/video/7617842764096474390) · 2026-03-16 · 0:52

**Stats (as reported by TikTok):** 12,700 views · 158 likes · 2 comments · 4 shares · 62 saves

**Original caption:** How to make Custom Keybinds #robloxdev

![[gnomecode-7617842764096474390-cover.jpg|240]]

## Summary

Shows how to detect key presses. Put a **LocalScript** in StarterPlayer > StarterPlayerScripts, get `UserInputService`, and connect to `InputBegan` and `InputEnded`. Both pass an `InputObject` and a "processed" flag that is true when something else (like typing in chat) already used the input, so exit early. Check `input.KeyCode == Enum.KeyCode.E` and print. For fun, pressing E sets the character's `Humanoid.Sit = true`.

## Key points

- Input detection is client-side: LocalScript in StarterPlayerScripts.
- Always bail out when the second argument (`gameProcessedEvent`) is true, or your key fires while the player types in chat.
- `InputBegan` = key down, `InputEnded` = key up, so you can do hold-to-sprint by pairing them.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2026-03-16 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- `UserInputService.InputBegan(input, gameProcessedEvent)` and `InputEnded` are current and not deprecated (checked 2026-10-24). He names the second argument `processed`, and the docs call it `gameProcessedEvent`.
- `Humanoid.Sit` is current. Setting it true with no seat makes the character "trip over" until they jump (docs).
- **Key conflict:** **E is the default `ProximityPrompt.KeyboardKeyCode`**, so an E keybind will also trigger nearby prompts. Pick another key or change the prompt's key.
- **Newer option (stale_risk):** the Creator Docs now describe the **Input Action System** (`InputContext` > `InputAction` > `InputBinding`), set up at edit time with keyboard, gamepad and touch bindings plus `Pressed`/`Released` events. The UIS docs point to `InputBinding`/`InputAction` as the cross-platform route. For context-dependent actions with a touch button, `ContextActionService:BindAction()` is also current. UIS is fine for quick PC-only binds. The InputActionLabel and Input Action Manager tools are still beta.

## Example (original, written for this vault)

_Not the creator's code. A fresh example of the same idea._

```lua
-- LocalScript in StarterPlayerScripts (original example)
local Players = game:GetService("Players")
local UserInputService = game:GetService("UserInputService")
local player = Players.LocalPlayer

local function getHumanoid()
	local character = player.Character
	return character and character:FindFirstChildOfClass("Humanoid")
end

-- one table of binds, so adding a key is one line
local binds = {
	[Enum.KeyCode.G] = function() print("Emote!") end,
	[Enum.KeyCode.X] = function()
		local humanoid = getHumanoid()
		if humanoid then humanoid.Sit = true end
	end,
}

UserInputService.InputBegan:Connect(function(input, gameProcessedEvent)
	if gameProcessedEvent then return end -- chat, UI buttons, etc.
	local action = binds[input.KeyCode]
	if action then action() end
end)
```

## Keyframes

**0:09**

![[gnomecode-7617842764096474390-frame_02_009s.jpg]]

**0:16**

![[gnomecode-7617842764096474390-frame_03_016s.jpg]]

**0:35**

![[gnomecode-7617842764096474390-frame_06_035s.jpg]]

**0:42**

![[gnomecode-7617842764096474390-frame_07_042s.jpg]]

**0:48**

![[gnomecode-7617842764096474390-frame_08_048s.jpg]]

## Related

- Profile: [[@gnomecode Profile]]

**In the vault:**

- Guide - Mobile and Console Input
- ContextActionService
- Input Action System
- g_input_action_system
- Humanoid Sit
- Guide - Custom Sprint and Stamina
- Skill - Scripting (Luau)

## Source notes

- Summary written from the auto-transcript (faster-whisper small, which has some speech-to-text errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- Package quality_reason: substantive: 4 dev terms (humanoid, local script, parameter, script), 5 step cues, 181 transcript words
