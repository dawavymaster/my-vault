> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Press C to Sit (Animation Toggle)"
tags: [source/tiktok, lesson/video, type/technique, topic-animation, topic-scripting-luau]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7586738978385038648
date: 2025-12-22
duration_seconds: 23
views: 34800
likes: 1062
comments: 51
shares: 98
saves: 542
video_id: "7586738978385038648"
quality: keep
quality_score: 10.7
stale_risk: true
api_checked: 2026-10-24
---

# Press C to Sit (Animation Toggle)

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7586738978385038648) · 2025-12-22 · 0:23

**Stats (as reported by TikTok):** 34,800 views · 1,062 likes · 51 comments · 98 shares · 542 saves

**Original caption:** How to make press C to seat in roblox studio tutorial #robloxstudio #robloxstudiotutorial #robloxstudiotutorials #robloxstudiogame

![[dminer_rbx-7586738978385038648-cover.jpg|240]]

## Summary

A LocalScript in StarterCharacterScripts with an **Animation** object inside it. Pressing **C** toggles a sitting animation: on, it plays the track and sets WalkSpeed, JumpPower and JumpHeight to 0; off, it stops the track and puts back 16 / 50 / 7.2. He gets a sitting animation from the Toolbox (or makes one), publishes it to Roblox, and pastes the animation ID into the Animation object.

## Key points

- Toggle pattern: one boolean, flip it on each key press, play or stop the track.
- Freezing movement while seated: set speed and jump to 0, then restore them.
- The animation must be **published** and its ID set on the Animation object's `AnimationId`.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2025-12-22 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- **Deprecated in his code:** the video loads the track with `Humanoid:LoadAnimation()`. The docs mark that deprecated. Use the **`Animator`** inside the Humanoid: `humanoid:WaitForChild("Animator"):LoadAnimation(anim)`.
- Restoring hard-coded values (16 / 50 / 7.2) overwrites any sprint, slow or upgrade system. Save the current values before sitting and put those back.
- `JumpPower` only applies when `Humanoid.UseJumpPower` is true. By default, StarterPlayer uses **JumpHeight** (7.2), so setting `JumpHeight = 0` alone is enough there.
- Animation ownership: an animation only plays for everyone if the account or group that owns the experience owns it. Publish it under the same owner.
- `UserInputService.InputBegan` with `gameProcessedEvent` is still the simple route. For mobile and console, see g_input_action_system / Guide - Mobile and Console Input. Roblox also has a real seat mechanic (`Humanoid.Sit`, `Seat`) if you want a chair, not just a pose.

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- LocalScript in StarterCharacterScripts, with an Animation named "SitAnim" inside (original example)
local UserInputService = game:GetService("UserInputService")
local character = script.Parent
local humanoid = character:WaitForChild("Humanoid")
local animator = humanoid:WaitForChild("Animator")
local track = animator:LoadAnimation(script:WaitForChild("SitAnim"))

local seated = false
local saved = {}

local function setSeated(on)
	seated = on
	if on then
		saved.WalkSpeed, saved.JumpHeight = humanoid.WalkSpeed, humanoid.JumpHeight
		humanoid.WalkSpeed, humanoid.JumpHeight = 0, 0
		track:Play(0.2)
	else
		track:Stop(0.2)
		humanoid.WalkSpeed, humanoid.JumpHeight = saved.WalkSpeed, saved.JumpHeight
	end
end

UserInputService.InputBegan:Connect(function(input, gameProcessedEvent)
	if gameProcessedEvent or input.KeyCode ~= Enum.KeyCode.C then return end
	setSeated(not seated)
end)
```

## Keyframes

**0:02**

![[dminer_rbx-7586738978385038648-frame_01_002s.jpg]]

**0:06**

![[dminer_rbx-7586738978385038648-frame_02_006s.jpg]]

**0:16**

![[dminer_rbx-7586738978385038648-frame_04_016s.jpg]]

**0:20**

![[dminer_rbx-7586738978385038648-frame_05_020s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- Skill - Animation
- f_animation_editor_publish
- i_scripting_animations_defaults
- n_animation_audio_gotchas
- g_input_action_system
- Guide - Mobile and Console Input
- Skill - Player Movement and Character Controllers

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 7 dev terms (animation, local script, rig, script, server, toolbox), 6 step cues, 73 transcript words
