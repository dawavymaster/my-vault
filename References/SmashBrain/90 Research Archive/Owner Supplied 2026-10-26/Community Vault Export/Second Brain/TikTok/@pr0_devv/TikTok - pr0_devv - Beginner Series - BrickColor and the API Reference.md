> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Beginner Series - BrickColor and the API Reference"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7658595285718830358
source: https://www.tiktok.com/@pr0_devv/video/7658595285718830358
date: 2026-07-04
upload_time_utc: 2026-07-04T17:00:00Z
duration_seconds: 80
views: 2304
likes: 37
comments: 8
shares: 2
saves: 20
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["coding", "gamedev", "howtocode", "luau", "roblox", "robloxdev", "robloxedit", "robloxfyp", "robloxstudio", "robloxstudiotips"]
video_id: "7658595285718830358"
transcript_language: "en"
quality: keep
quality_reason: "teaches looking up a property type in the API reference and using a constructor (BrickColor.new)"
---

# Beginner Series - BrickColor and the API Reference

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7658595285718830358) · 2026-07-04 · 1:20

**Stats (as reported by TikTok):** 2,304 views · 37 likes · 8 comments · 2 shares · 20 saves

![[pr0_devv-7658595285718830358-01.jpg|240]]

## Summary

The last snippet of the leaves exercise. To make the leaves orange he sets the `BrickColor` property, but you need to know what value it takes. He shows how to search the Creator Hub API reference for BrickColor, finds the `BrickColor.new(name)` constructor, and assigns `BrickColor.new("Deep orange")`, followed by another wait before the leaves disappear.

## Steps

1. Look at the part's Properties to find the property you want (BrickColor).
2. Search create.roblox.com/docs/reference for its data type.
3. Read the constructors. `BrickColor.new("Deep orange")` returns a BrickColor value.
4. Assign it: `leaves.BrickColor = BrickColor.new("Deep orange")`, then `task.wait` and hide the leaves.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `BrickColor.new`
- `BasePart.BrickColor`
- `BasePart.Color`
- `Color3.fromRGB`

## Gotchas

- BrickColor names must match the palette exactly (`"Deep orange"`). An unknown name silently falls back to a default color.
- `BasePart.Color` with `Color3` gives any color, while BrickColor is limited to a palette.
- The API reference is the habit being taught here. Check the type of every property you set.

## Example (original Luau, not the creator's code)

```lua
local leaves = workspace:WaitForChild("Tree"):WaitForChild("Leaves")

local stages = {
	{ wait = 5, apply = function() leaves.BrickColor = BrickColor.new("Deep orange") end },
	{ wait = 5, apply = function() leaves.Transparency = 1 end },
}
for _, stage in stages do
	task.wait(stage.wait)
	stage.apply()
end
```

## Caption

Roblox studio for the Absolute Beginner | Snippet 4 #roblox #robloxstudio #robloxdev #coding #gamedev #luau ##robloxfyp #robloxstudiotips #howtocode #robloxedit #robloxstudio

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` The final thing to do is make the leaves turn orange before disappearing.
- `[0:05]` If you're feeling daring, give this a go yourself.
- `[0:08]` Like before, we need to refer to leaves.
- `[0:12]` Looking at the leaves properties, we can see it has a brick color.
- `[0:16]` So I'll write dot brick color to refer to this property.
- `[0:20]` But now we're at a problem.
- `[0:21]` For the value what do I write?
- `[0:24]` To find the answer to this, we can look at the documentation.
- `[0:28]` This API reference documents all of the classes, data types, enumerations, functions,
- `[0:34]` events, callbacks, and properties that you can use when creating on Roblox.
- `[0:37]` Essentially, it's a user manual for the programmer.
- `[0:41]` Any question you have will be answered here if you know how to look for it.
- `[0:46]` I'm going to search up brick color.
- `[0:51]` Now we can see that brick color has a constructor called new, that we can give a name, such
- `[0:56]` as orange.
- `[0:58]` What this means is if we run this code, we will receive a brick color type.
- `[1:03]` We can then assign this value to our brick color property to give the leaves color.
- `[1:11]` Adding another delay will finalize our code.
- `[1:14]` Let's test it.

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:08**

![[pr0_devv-7658595285718830358-01.jpg]]

**0:24**

![[pr0_devv-7658595285718830358-02.jpg]]

**0:36**

![[pr0_devv-7658595285718830358-03.jpg]]

**0:45**

![[pr0_devv-7658595285718830358-04.jpg]]

**1:02**

![[pr0_devv-7658595285718830358-05.jpg]]

**1:10**

![[pr0_devv-7658595285718830358-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Beginner Series - Fall Leaves Script (Parent and task.wait)]]

**Skill hubs:**

- Skill - Studio Basics
- Skill - Scripting (Luau)

**In the vault:**

- Studio and Tooling

**Other TikTok creators:** [[TikTok Creators]]
