> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Highlight Objects on Hover"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-ui-gui, topic-scripting-luau]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7638678879728651538
date: 2026-05-11
duration_seconds: 15
views: 44400
likes: 2078
comments: 54
shares: 170
saves: 1253
video_id: "7638678879728651538"
quality: keep
quality_score: 8.1
stale_risk: false
api_checked: 2026-10-24
---

# Highlight Objects on Hover

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7638678879728651538) · 2026-05-11 · 0:15

**Stats (as reported by TikTok):** 44,400 views · 2,078 likes · 54 comments · 170 shares · 1,253 saves

**Original caption:** How to Highlight an Object on hovering in Roblox Studio tutorial #robloxstudiotutorial #robloxstudiotutorials #robloxstudio

![[dminer_rbx-7638678879728651538-cover.jpg|240]]

## Summary

Hover outlines for interactable objects. Put the models in a Folder in Workspace (his is named "Objects"), then a LocalScript in StarterPlayerScripts, with his code behind a Discord link, checks what the mouse is over every frame. If it's inside that folder, the script moves a single **Highlight** onto the model. You set the folder name and highlight colour at the top of the script. From the visible code: it uses `Player:GetMouse()`, `RunService`, a `HoverHighlight` instance, `FindFirstAncestorOfClass("Model")` and `IsDescendantOf(folder)`.

## Key points

- Limit hover to one folder so the whole map doesn't light up.
- Climb from the hovered part to its Model with `FindFirstAncestorOfClass("Model")` so the whole object highlights, not one part.
- Reuse **one** Highlight and just change its `Adornee`. Don't create a new one per object.

## API check and corrections (Creator Docs, 2026-10-24)

- `Highlight` (Adornee, OutlineColor, FillTransparency, DepthMode), `Player:GetMouse()`, `Mouse.Target`, `Instance:IsDescendantOf()`, `FindFirstAncestorOfClass()`: current, none deprecated (checked 2026-10-24).
- Docs limit: only **255 Highlights** can show at once on a client. That's another reason to reuse a single one.
- `GetMouse()` still works. The docs point to **UserInputService** for devices without a mouse. The modern equivalent is `UserInputService:GetMouseLocation()` → `Camera:ViewportPointToRay()` → `workspace:Raycast()`, which also lets you filter with RaycastParams.
- Touch screens have no hover. On mobile, show the highlight on tap or when the player is in range (see Guide - ProximityPrompts).

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- LocalScript in StarterPlayerScripts (original example)
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local folder = Workspace:WaitForChild("Interactables")
local camera = Workspace.CurrentCamera

local highlight = Instance.new("Highlight")
highlight.FillTransparency = 1          -- outline only
highlight.OutlineColor = Color3.fromRGB(255, 220, 90)
highlight.Parent = Workspace

local params = RaycastParams.new()
params.FilterType = Enum.RaycastFilterType.Include
params.FilterDescendantsInstances = { folder }

RunService.RenderStepped:Connect(function()
	local mouse = UserInputService:GetMouseLocation()
	local ray = camera:ViewportPointToRay(mouse.X, mouse.Y)
	local result = Workspace:Raycast(ray.Origin, ray.Direction * 200, params)
	local target = result and (result.Instance:FindFirstAncestorOfClass("Model") or result.Instance)
	highlight.Adornee = target
end)
```

## Keyframes

**0:01**

![[dminer_rbx-7638678879728651538-frame_01_001s.jpg]]

**0:05**

![[dminer_rbx-7638678879728651538-frame_02_005s.jpg]]

**0:13**

![[dminer_rbx-7638678879728651538-frame_04_013s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- d_highlight_object_properties
- Guide - Raycasting and Projectiles
- i_raycasting_params
- Guide - ProximityPrompts
- Guide - Mobile and Console Input
- Skill - UI and GUI

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 5 dev terms (local script, script, server, tutorial, workspace), 5 step cues, 61 transcript words
