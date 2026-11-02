> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/LugicalDev/CameraService"
---
# Repo - CameraService

**Source:** https://github.com/LugicalDev/CameraService

## What it is
A beginner-friendly custom camera system (used by 1000+ devs) as an alternative to the default camera. Docs: rduodevs.github.io/CameraService.

## Key concepts and lessons
- Preset views: first person, third person, shift-lock, plus custom ones.
- Smooth movement via lerp/damping, adjustable smoothness, zoom and offset.
- Camera tilt, and body-follows-camera effects.
- Switch views at runtime for cutscenes or vehicles.

## APIs and patterns
- `CameraService:SetCameraView("ThirdPerson")` (built-ins: "FirstPerson", "ThirdPerson", "ShiftLock")
- `CameraService:CreateNewCameraView(id, settingsTable)` then `SetCameraView(id)` for custom views
- `CameraService:Shake(intensity, duration)`, `:Tilt(degrees)`, `:TiltAllAxes(x, y, z)`, `:SetWobbling(n)`
- `CameraService:ChangeFOV(val, instant)`, `:ChangeSensitivity(val)`, `:SetCameraHost(part)`, `:LockCameraPanning(xAxis, yAxis, lockAtX, lockAtY)`

## Snippet (written for this vault, not copied)
```lua
-- LocalScript (StarterPlayerScripts); CameraService module placed in ReplicatedStorage
local CameraService = require(game.ReplicatedStorage.CameraService)
CameraService:SetCameraView("ThirdPerson")
CameraService:ChangeFOV(80, false)
-- on a hit: CameraService:Shake(1, 5)

-- Without the module, the same smooth-follow idea by hand:
-- RunService:BindToRenderStep("Cam", Enum.RenderPriority.Camera.Value + 1, function(dt)
--	cam.CFrame = cam.CFrame:Lerp(target, 1 - 0.001 ^ dt) -- frame-rate independent smoothing
-- end)
```

## Skills
- Skill - Cameras

## Related
- [[Repo - cc humanoidless character controller]]

## In my existing vault
- Current Camera
- Camera Type
- Camera Subject
- Humanoid CameraOffset

Back to Second Brain Home
