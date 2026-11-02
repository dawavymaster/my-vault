> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Shift to Sprint with the Input Action System"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7679801599887183126
source: https://www.tiktok.com/@pr0_devv/video/7679801599887183126
date: 2026-08-30
upload_time_utc: 2026-08-30T12:32:38Z
duration_seconds: 73
views: 8422
likes: 287
comments: 24
shares: 17
saves: 188
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["coding", "gamedev", "howtocode", "luau", "roblox", "robloxdev", "robloxfyp", "robloxstudio", "robloxstudiotips"]
video_id: "7679801599887183126"
transcript_language: "en"
quality: keep
quality_reason: "uses the new InputContext/InputAction/InputBinding instances with keyboard, gamepad and mobile bindings to drive WalkSpeed"
---

# Shift to Sprint with the Input Action System

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7679801599887183126) · 2026-08-30 · 1:13

**Stats (as reported by TikTok):** 8,422 views · 287 likes · 24 comments · 17 shares · 188 saves

![[pr0_devv-7679801599887183126-01.jpg|240]]

## Summary

Sprinting built on Roblox's Input Action System instead of UserInputService. In ReplicatedStorage he nests InputContext → InputAction → InputBinding, sets the binding's `KeyCode` to LeftShift, renames them, and optionally adds more bindings for controller and mobile. A LocalScript reads config values, gets the Humanoid and the InputAction, and switches `Humanoid.WalkSpeed` between a sprint and a default speed on the action's Pressed and Released events.

## Steps

1. In ReplicatedStorage create `InputContext` (for example Gameplay), a child `InputAction` (Sprint) and a child `InputBinding`.
2. On the InputBinding set `KeyCode = LeftShift`. Add extra bindings for a gamepad button (such as ButtonL3) or a mobile UI button.
3. LocalScript: get ReplicatedStorage, your config (SPRINT_SPEED and DEFAULT_SPEED), the Humanoid and the InputAction.
4. Connect `action.Pressed` to set `WalkSpeed = SPRINT_SPEED`, and `action.Released` to set `DEFAULT_SPEED`.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `InputContext`
- `InputAction`
- `InputAction.Pressed`
- `InputAction.Released`
- `InputAction:GetState`
- `InputBinding`
- `InputBinding.KeyCode`
- `Humanoid.WalkSpeed`

## Gotchas

- The InputContext must be enabled, and it needs to be somewhere the client replicates (ReplicatedStorage works).
- The Humanoid is replaced on respawn. Re-fetch it on CharacterAdded, or put the script in StarterCharacterScripts.
- The transcript repeats itself near the end, so follow the code in the keyframes.
- InputActions are also the input path the server authority model expects (see [[TikTok - pr0_devv - Server Authority and Better Hitboxes]]).

## Example (original Luau, not the creator's code)

```lua
-- StarterCharacterScripts/Sprint (LocalScript)
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SPRINT_SPEED, DEFAULT_SPEED = 26, 16

local humanoid = script.Parent:WaitForChild("Humanoid")
local sprint = ReplicatedStorage:WaitForChild("Gameplay"):WaitForChild("Sprint") :: InputAction

local function apply(isDown: boolean)
	humanoid.WalkSpeed = if isDown then SPRINT_SPEED else DEFAULT_SPEED
end

sprint.Pressed:Connect(function() apply(true) end)
sprint.Released:Connect(function() apply(false) end)
apply(sprint:GetState() == true) -- correct state if already held at spawn
```

## Caption

Shift to Sprint / Run in Roblox Studio | HOW TO #roblox #robloxstudio #robloxdev #gamedev #coding #luau #robloxfyp #robloxstudiotips #howtocode

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` to shift to sprint system for your Roblox game. I'll show you.쒸
- `[0:04]` Then, Inside replicate add the following.
- `[0:09]` Input context, input action, input binding in a nested structure like so.
- `[0:13]` Select the input binding and head over to the properties window,
- `[0:16]` change the keycode now to shift. Next, rename the input objects like so.
- `[0:21]` Additionally, if you want to add controller and use only the keycode,
- `[0:25]` like so.
- `[0:27]` Additionally, if you want to add controller and mobile support, add more input bindings and configure them.
- `[0:33]` Finally, we'll add the following code to the local script.
- `[0:37]` I'll explain each section in detail.
- `[0:39]` First, we'll create some variables to allow easy access to replicated
- `[0:43]` replicated storage as well as our configuration options.
- `[0:47]` We'll do the same but this time specifying the location of our humanoid
- `[0:51]` which controls our walk speed as well as the input action.
- `[0:54]` Next, we'll do the same.
- `[0:56]` Next, we'll do the same as we did before.
- `[1:18]` Next, we'll do the same as we did before.

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:10**

![[pr0_devv-7679801599887183126-01.jpg]]

**0:24**

![[pr0_devv-7679801599887183126-02.jpg]]

**0:33**

![[pr0_devv-7679801599887183126-03.jpg]]

**0:48**

![[pr0_devv-7679801599887183126-04.jpg]]

**0:56**

![[pr0_devv-7679801599887183126-05.jpg]]

**1:03**

![[pr0_devv-7679801599887183126-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Run Animation While Sprinting]]
- [[TikTok - pr0_devv - Server Authority and Better Hitboxes]]
- [[TikTok - pr0_devv - Make the Character Face the Mouse]]

**Skill hubs:**

- Skill - Player Movement and Character Controllers
- Skill - Scripting (Luau)

**In the vault:**

- Guide - Custom Sprint and Stamina
- Input Action System
- InputContext
- InputBinding
- InputAction Events
- g_input_action_system
- Guide - Mobile and Console Input

**Other TikTok creators:** [[TikTok Creators]]
