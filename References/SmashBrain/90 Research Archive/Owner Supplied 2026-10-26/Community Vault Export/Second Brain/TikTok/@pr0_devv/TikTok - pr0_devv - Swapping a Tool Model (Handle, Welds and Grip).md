> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Swapping a Tool Model (Handle, Welds and Grip)"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7592202399893261590
source: https://www.tiktok.com/@pr0_devv/video/7592202399893261590
date: 2026-01-06
upload_time_utc: 2026-01-06T11:03:00Z
duration_seconds: 103
views: 1856
likes: 24
comments: 6
shares: 2
saves: 8
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["99nightsintheforestroblox", "coding", "freemodel", "luau", "robloxfyp", "robloxgamedev", "robloxstudio", "robloxstudiotutorial", "uncopylocked"]
video_id: "7592202399893261590"
transcript_language: "en"
quality: keep
quality_reason: "concrete tool-assembly rules: Handle part, CanCollide off, WeldConstraints, Tool.Grip and primary part"
---

# Swapping a Tool Model (Handle, Welds and Grip)

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7592202399893261590) · 2026-01-06 · 1:43

**Stats (as reported by TikTok):** 1,856 views · 24 likes · 6 comments · 2 shares · 8 saves

![[pr0_devv-7592202399893261590-01.jpg|240]]

## Summary

A viewer asked how to change the axe in his free woodcutting kit. The useful part is the general recipe for any Tool model: decorative parts get CanCollide off and are grouped into a model; you need a part named `Handle`; everything is welded to the Handle with WeldConstraints; then you fix how it's held with the tool's Grip and set the primary part to the new Handle.

## Steps

1. Model the new tool. Set `CanCollide = false` on every decorative part and group them into one Model.
2. Add a part named exactly `Handle`. That's what attaches to the character's hand.
3. Drag the model and the Handle into the Tool and delete the old Handle.
4. If it falls apart in play, add `WeldConstraint`s from each part to the Handle (Part0 = Handle, Part1 = the part).
5. If it's held wrong, adjust `Tool.Grip` (he uses a plugin; you can also set GripPos and GripForward by hand).
6. Point the tool's primary part reference at the new Handle.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Tool`
- `Tool.Grip`
- `Tool.RequiresHandle`
- `WeldConstraint`
- `BasePart.CanCollide`
- `BasePart.Anchored`
- `Model.PrimaryPart`

## Gotchas

- Anchored parts inside a tool freeze the player. Keep every tool part unanchored.
- The part must be named `Handle` (case-sensitive), or `RequiresHandle` must be off.
- Colliding decorative parts push the character around, so turn off CanCollide (and maybe CanTouch, for hitbox clarity).
- His kit link comes from the creator store and wasn't vetted. The welding recipe works on its own.

## Example (original Luau, not the creator's code)

```lua
-- Server Script: weld every part in a Tool to its Handle at runtime
local function weldTool(tool: Tool)
	local handle = tool:FindFirstChild("Handle") :: BasePart
	assert(handle, "Tool needs a part named Handle")
	for _, d in tool:GetDescendants() do
		if d:IsA("BasePart") and d ~= handle then
			d.Anchored = false
			d.CanCollide = false
			local w = Instance.new("WeldConstraint")
			w.Part0 = handle
			w.Part1 = d
			w.Parent = handle
		end
	end
	handle.Anchored = false
	tool.Grip = CFrame.new(0, -0.6, 0) * CFrame.Angles(0, math.rad(90), 0) -- tune per model
end

weldTool(game:GetService("ServerStorage").Tools.Axe)
```

## Caption

HELPING A VIEWER! #robloxfyp #robloxstudio #robloxgamedev #robloxstudiotutorial #coding #luau #99nightsintheforestroblox🔦🔨 #99nightsintheforestroblox #freemodel #uncopylocked

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` Recently, a viewer requested I show how to change the axe in my woodcutting kit.
- `[0:05]` Let's get straight into it.
- `[0:06]` First, insert my woodcutting kit, link in the description.
- `[0:10]` Then, set it up as normal, read the instructions for more detail.
- `[0:18]` Let's make sure it works.
- `[0:25]` Now, onto the main part, I'll start by modeling a simple axe.
- `[0:32]` Here's the important bit, all decorative parts need to be concoiled false, and
- `[0:36]` grouped into a single model.
- `[0:38]` You also need another part called handle, this is so that our tool can attach itself to the
- `[0:43]` player's hand.
- `[0:44]` Then, drag your model and handle into the axe tool, deleting the old handle in the meantime.
- `[0:50]` If we play now, you'll notice that the tool falls apart, this is because we haven't
- `[0:55]` welded any parts together.
- `[0:57]` Simply insert weld constraints to all parts other than the handle, and begin welding
- `[1:01]` them to the handle.
- `[1:03]` Like so.
- `[1:06]` We fixed that issue, but now our character holds the tool wrong.
- `[1:11]` To fix this, we need to change the tool's grip, personally, I use a plusion to do this.
- `[1:18]` The final step is to change the tool's primary part to the new handle, like so.
- `[1:26]` And it works.
- `[1:42]` If this helps, leave a like.

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:02**

![[pr0_devv-7592202399893261590-01.jpg]]

**0:18**

![[pr0_devv-7592202399893261590-02.jpg]]

**0:46**

![[pr0_devv-7592202399893261590-03.jpg]]

**0:57**

![[pr0_devv-7592202399893261590-04.jpg]]

**1:22**

![[pr0_devv-7592202399893261590-05.jpg]]

**1:42**

![[pr0_devv-7592202399893261590-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Random Weapon Spawner]]
- [[TikTok - pr0_devv - Idle and Walk Animations for Tools]]

**Skill hubs:**

- Skill - Blender and Model Making
- Skill - Studio Basics
- Skill - Scripting (Luau)

**In the vault:**

- Weld and WeldConstraint
- Tools
- Guide - Tools and Combat Hitboxes

**Other TikTok creators:** [[TikTok Creators]]
