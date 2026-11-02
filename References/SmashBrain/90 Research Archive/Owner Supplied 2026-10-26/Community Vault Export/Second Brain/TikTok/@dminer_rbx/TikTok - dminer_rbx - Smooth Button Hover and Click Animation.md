> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Smooth Button Hover and Click Animation"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-ui-gui, topic-scripting-luau]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7669149955197652242
date: 2026-08-01
duration_seconds: 17
views: 204900
likes: 13700
comments: 203
shares: 1871
saves: 10329
video_id: "7669149955197652242"
quality: keep
quality_score: 9.6
stale_risk: false
api_checked: 2026-10-24
---

# Smooth Button Hover and Click Animation

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7669149955197652242) · 2026-08-01 · 0:17

**Stats (as reported by TikTok):** 204,900 views · 13,700 likes · 203 comments · 1,871 shares · 10,329 saves

**Original caption:** ✨How to make Smooth Button Animation in Roblox Studio Tutorial #robloxdev #robloxstudio #robloxstudiotutorial #robloxdevelopment

![[dminer_rbx-7669149955197652242-cover.jpg|240]]

## Summary

Juice for any Text or Image button. Insert a **UIScale** in the button, add two Sounds named **Click** and **Hover** (IDs from Toolbox audio), and add a LocalScript (code in his comments) with a config block at the top: HOVER_SCALE 1.08, CLICK_SCALE 0.9, HOVER_TIME 0.15, CLICK_DOWN_TIME 0.08, CLICK_UP_TIME 0.1, plus easing style and direction. The script tweens `UIScale.Scale` on hover, press and release, and cancels the running tween before starting a new one.

## Key points

- Animate a **UIScale**, not the button's Size. It scales everything inside evenly and doesn't fight your layout.
- Good default feel: grow about 8% on hover, shrink to about 90% on press, spring back quickly.
- Always cancel the previous tween so fast hovers don't stack.

## API check and corrections (Creator Docs, 2026-10-24)

- `UIScale.Scale`, `TweenService:Create`, `TweenInfo`, `GuiObject.MouseEnter/MouseLeave`, `GuiButton.Activated`: current (checked 2026-10-24).
- `MouseEnter` and `MouseLeave` don't fire on **touch**, and the docs warn their x/y arguments are unreliable. Use them only for hover visuals. Do the press animation from `InputBegan`/`InputEnded` (which work for touch too) and real actions from **`Activated`**.
- UI sounds: setting `SoundService:PlayLocalSound(sound)` or the Sound's parent to a GUI keeps it 2D (no 3D falloff).

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- LocalScript inside a TextButton or ImageButton that contains a UIScale (original example)
local TweenService = game:GetService("TweenService")
local button = script.Parent
local scale = button:WaitForChild("UIScale")

local SIZES = { idle = 1, hover = 1.06, press = 0.92 }
local INFO = TweenInfo.new(0.12, Enum.EasingStyle.Back, Enum.EasingDirection.Out)

local current
local hovering = false
local function tweenTo(size)
	if current then current:Cancel() end
	current = TweenService:Create(scale, INFO, { Scale = size })
	current:Play()
end

button.MouseEnter:Connect(function() hovering = true tweenTo(SIZES.hover) end)
button.MouseLeave:Connect(function() hovering = false tweenTo(SIZES.idle) end)

button.InputBegan:Connect(function(input)
	if input.UserInputType == Enum.UserInputType.MouseButton1
		or input.UserInputType == Enum.UserInputType.Touch then
		tweenTo(SIZES.press)
	end
end)
button.InputEnded:Connect(function(input)
	if input.UserInputType == Enum.UserInputType.MouseButton1
		or input.UserInputType == Enum.UserInputType.Touch then
		tweenTo(hovering and SIZES.hover or SIZES.idle)
	end
end)
```

## Keyframes

**0:02**

![[dminer_rbx-7669149955197652242-frame_01_002s.jpg]]

**0:06**

![[dminer_rbx-7669149955197652242-frame_02_006s.jpg]]

**0:14**

![[dminer_rbx-7669149955197652242-frame_04_014s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- Guide - Tweening UI
- [[TikTok - whyitsjohnny - Tween Your UI - Hover Grow on a TextButton]]
- [[TikTok - dminer_rbx - Build a Clean Button (CanvasGroup, UICorner, UIStroke)]]
- k_tween_procedural_effects
- f_audio_api_2d_3d
- Skill - UI and GUI

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 7 dev terms (animation, local script, scale, script, toolbox, tutorial), 4 step cues, 64 transcript words
