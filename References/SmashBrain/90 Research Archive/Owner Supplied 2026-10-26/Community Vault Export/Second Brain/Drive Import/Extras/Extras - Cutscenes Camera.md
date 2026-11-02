> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-cutscenes-camera
---
# Extras - Cutscenes Camera

Added on top of the Drive notes in [[skill_cutscenes_camera]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** "set `CameraType = Scriptable` before moving the camera, and restore `Custom` after" is correct.
- **Gap filled:** tween the camera with TweenService for simple cutscenes, and let players skip. Always restore the camera if the player dies or resets mid-scene.

## Original Luau example
```lua
-- LocalScript: two-shot cutscene, skippable
local TweenService = game:GetService("TweenService")
local cam = workspace.CurrentCamera
local function play(shots: {CFrame}, t: number)
	cam.CameraType = Enum.CameraType.Scriptable
	cam.CFrame = shots[1]
	for i = 2, #shots do
		local tw = TweenService:Create(cam, TweenInfo.new(t, Enum.EasingStyle.Sine), { CFrame = shots[i] })
		tw:Play(); tw.Completed:Wait()
	end
	cam.CameraType = Enum.CameraType.Custom
end
```

## Links
Drive hub: [[skill_cutscenes_camera]] · Second Brain: Skill - Cameras · Second Brain Home · Index: [[Drive Import Home]]
