> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Head Follows the Camera"
tags: [source/tiktok, lesson/video, type/technique, topic-avatar-characters, topic-cutscenes-camera]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7643888233243331848
date: 2026-05-25
duration_seconds: 13
views: 35500
likes: 1376
comments: 34
shares: 147
saves: 822
video_id: "7643888233243331848"
quality: keep
quality_score: 7.5
stale_risk: false
api_checked: 2026-10-24
---

# Head Follows the Camera

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7643888233243331848) · 2026-05-25 · 0:13

**Stats (as reported by TikTok):** 35,500 views · 1,376 likes · 34 comments · 147 shares · 822 saves

**Original caption:** How to make Character’s Head follow the Camera in Roblox Studio tutorial #robloxstudio #robloxstudiotutorial #robloxstudiotutorials #robloxstudiogame

![[dminer_rbx-7643888233243331848-cover.jpg|240]]

## Summary

Make the character's head turn to look where the camera points. Step 1: in **StarterPlayer**, set **AvatarJointUpgrade** to **Disabled**. Step 2: add a LocalScript in StarterPlayerScripts with his code, which is behind a Discord link and rotates the neck joint toward the camera's look direction.

## Key points

- He disables AvatarJointUpgrade so characters spawn with old **Motor6D** joints, which the usual neck-C0 scripts depend on.
- The effect is local. Only you see your head turn unless you send the angle to the server.
- Clamp the angles so the head can't spin past natural limits.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] AvatarJointUpgrade (important, changed recently)
> The docs say `StarterPlayer.AvatarJointUpgrade` controls the rollout of **AnimationConstraint** joints, which replace Motor6D in R15 avatars and are **the default for new experiences**. The Avatar Joint Upgrade is now live. Turning it off, as the video does, is a compatibility opt-out and may not stay available. Under the upgrade, `C0/C1/Part0/Part1` on the new joints are **read-only** aliases. Old "set Neck.C0" scripts break, which is why the video turns the upgrade off.
>
> The docs' migration advice works on **both** rig types: leave the upgrade on, find the joint, and multiply your rotation into its **`Transform`** during **`RunService.PreSimulation`**. That stacks on top of playing animations. The example below does that.

- `Camera.CFrame`, `RunService.PreSimulation`, `CFrame.Angles`, `Motor6D.Transform`, `AnimationConstraint`: current (checked 2026-10-24).
- To let others see it, send the angles to the server through an *unreliable* remote a few times a second and have each client apply them. Never use a per-frame reliable remote.

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- LocalScript in StarterCharacterScripts (original example, R15)
-- Works with the Avatar Joint Upgrade ON (AnimationConstraint) or OFF (Motor6D).
local RunService = game:GetService("RunService")
local character = script.Parent
local torso = character:WaitForChild("UpperTorso")
local camera = workspace.CurrentCamera

local neck = character:WaitForChild("Head"):FindFirstChild("Neck")
	or character:FindFirstChild("Neck", true) -- default R15 joint name; check Explorer if renamed

local MAX_YAW, MAX_PITCH = math.rad(70), math.rad(45)

RunService.PreSimulation:Connect(function()
	if not (neck and (neck:IsA("Motor6D") or neck:IsA("AnimationConstraint"))) then return end
	local look = torso.CFrame:VectorToObjectSpace(camera.CFrame.LookVector)
	local yaw = math.clamp(math.atan2(-look.X, -look.Z), -MAX_YAW, MAX_YAW)
	local pitch = math.clamp(math.asin(look.Y), -MAX_PITCH, MAX_PITCH)
	neck.Transform = neck.Transform * CFrame.Angles(pitch, yaw, 0) -- flip signs if your rig turns the wrong way
end)
```

## Keyframes

**0:02**

![[dminer_rbx-7643888233243331848-frame_01_002s.jpg]]

**0:06**

![[dminer_rbx-7643888233243331848-frame_02_006s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- k_sprint_stamina_head_look
- Skill - Cameras
- i_camera_settings_scripting
- n_camera_scripting_rules
- Skill - Animation
- d_avatar_body_rig_specs
- Extras - Avatar Characters

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 5 dev terms (camera, local script, script, server, tutorial), 4 step cues, 47 transcript words
