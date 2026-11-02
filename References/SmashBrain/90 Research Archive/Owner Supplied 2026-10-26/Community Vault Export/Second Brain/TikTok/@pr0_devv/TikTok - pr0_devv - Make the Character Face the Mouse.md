> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Make the Character Face the Mouse"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7575863953868262678
source: https://www.tiktok.com/@pr0_devv/video/7575863953868262678
date: 2025-11-23
upload_time_utc: 2025-11-23T10:21:25Z
duration_seconds: 54
views: 3523
likes: 80
comments: 7
shares: 2
saves: 44
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["coding", "freemodel", "luau", "robloxfyp", "robloxgamedev", "robloxstudio", "robloxstudiotutorial", "uncopylocked"]
video_id: "7575863953868262678"
transcript_language: "en"
quality: keep
quality_reason: "clean AlignOrientation + RenderStepped pattern for mouse-facing characters"
---

# Make the Character Face the Mouse

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7575863953868262678) · 2025-11-23 · 0:54

**Stats (as reported by TikTok):** 3,523 views · 80 likes · 7 comments · 2 shares · 44 saves

![[pr0_devv-7575863953868262678-01.jpg|240]]

## Summary

A LocalScript in StarterCharacterScripts creates an `AlignOrientation` (a physics constraint mover) on the HumanoidRootPart. Every `RenderStepped` it sets the constraint's `CFrame` so the character turns toward the mouse's world position.

## Steps

1. Put a LocalScript in StarterCharacterScripts so it runs for every respawn.
2. Cache the services (Players, RunService), the player, the character, the HumanoidRootPart and the mouse.
3. Create an `Attachment` on the root part plus an `AlignOrientation` with `Mode = OneAttachment`, `Attachment0` set to it, and tuned `Responsiveness` and `MaxTorque`.
4. In `RunService.RenderStepped`, build a look CFrame from the root to the mouse hit point (keep Y flat) and assign `align.CFrame`.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `AlignOrientation`
- `AlignOrientation.CFrame`
- `Enum.OrientationAlignmentMode.OneAttachment`
- `RunService.RenderStepped`
- `Player:GetMouse`
- `Mouse.Hit`
- `CFrame.lookAt`

## Gotchas

- Flatten the target's Y, or the character tilts up and down toward the mouse.
- Set `Humanoid.AutoRotate = false`, or the humanoid fights the constraint whenever you walk.
- Clients own their character physics, so this replicates without a remote. Under the new server authority mode, test it again (see [[TikTok - pr0_devv - Server Authority and Better Hitboxes]]).
- On mobile there's no hover mouse. Use the camera's look vector, or the touch position.

## Example (original Luau, not the creator's code)

```lua
-- StarterCharacterScripts/FaceMouse (LocalScript)
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local character = script.Parent
local root = character:WaitForChild("HumanoidRootPart")
local humanoid = character:WaitForChild("Humanoid")
local mouse = Players.LocalPlayer:GetMouse()

humanoid.AutoRotate = false
local att = Instance.new("Attachment")
att.Parent = root
local align = Instance.new("AlignOrientation")
align.Mode = Enum.OrientationAlignmentMode.OneAttachment
align.Attachment0 = att
align.Responsiveness = 40
align.MaxTorque = math.huge
align.Parent = root

RunService.RenderStepped:Connect(function()
	local target = Vector3.new(mouse.Hit.Position.X, root.Position.Y, mouse.Hit.Position.Z)
	if (target - root.Position).Magnitude > 0.1 then
		align.CFrame = CFrame.lookAt(root.Position, target)
	end
end)
```

## Caption

HOW TO MAKE THE PLAYER FACE THE MOUSE IN ROBLOX STUDIO! #robloxfyp #robloxstudio #robloxgamedev #robloxstudiotutorial #coding #uncopylocked #luau #freemodel

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` Hello everyone, ProDev here.
- `[0:03]` Today, I will show you how to make the character face the mouse.
- `[0:07]` Ready, let's begin.
- `[0:09]` Start by creating a new local script
- `[0:11]` inside of starter character scripts.
- `[0:14]` Now, we'll start coding.
- `[0:16]` First, I save some services inside of variables
- `[0:18]` to make them easy to access.
- `[0:21]` I do the same, but for the player
- `[0:23]` and character related objects.
- `[0:25]` Then, we create a new align orientation object.
- `[0:29]` This is aRoblox body mover,
- `[0:31]` which allows us to apply forces to our character.
- `[0:34]` Finally, we can function,
- `[0:36]` hooking into the render stepped event.
- `[0:39]` Here, we simply update the C frame of our align orientation.
- `[0:43]` And that's it.
- `[0:48]` You can get the free model and code here.
- `[0:52]` Thanks for watching.
- `[0:53]` What should I make next?

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:02**

![[pr0_devv-7575863953868262678-01.jpg]]

**0:11**

![[pr0_devv-7575863953868262678-02.jpg]]

**0:24**

![[pr0_devv-7575863953868262678-03.jpg]]

**0:30**

![[pr0_devv-7575863953868262678-04.jpg]]

**0:44**

![[pr0_devv-7575863953868262678-05.jpg]]

**0:47**

![[pr0_devv-7575863953868262678-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Run Animation While Sprinting]]
- [[TikTok - pr0_devv - Shift to Sprint with the Input Action System]]
- [[TikTok - pr0_devv - Idle and Walk Animations for Tools]]

**Skill hubs:**

- Skill - Player Movement and Character Controllers
- Skill - Cameras
- Skill - Scripting (Luau)

**In the vault:**

- Mouse Location
- User Input Service
- k_sprint_stamina_head_look

**Other TikTok creators:** [[TikTok Creators]]
