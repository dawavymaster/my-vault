> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Bezier Curves for VFX"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7679364442194234646
source: https://www.tiktok.com/@pr0_devv/video/7679364442194234646
date: 2026-08-29
upload_time_utc: 2026-08-29T08:16:14Z
duration_seconds: 53
views: 124100
likes: 13200
comments: 126
shares: 1003
saves: 6431
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["bezierscarbo", "coding", "gamedev", "howtocode", "luau", "roblox", "robloxdev", "robloxfyp", "robloxstudio", "robloxstudiotips", "vfx"]
video_id: "7679364442194234646"
transcript_language: "en"
quality: keep
quality_reason: "clear lerp-to-quadratic-Bezier theory plus placing parts along the curve in a loop"
---

# Bezier Curves for VFX

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7679364442194234646) · 2026-08-29 · 0:53

**Stats (as reported by TikTok):** 124,100 views · 13,200 likes · 126 comments · 1,003 shares · 6,431 saves

![[pr0_devv-7679364442194234646-01.jpg|240]]

## Summary

The theory behind curved VFX paths. A lerp (linear interpolation) picks a point between A and B using an alpha from 0 to 1: `A + (B - A) * alpha`. With three points you lerp P0→P1 and P1→P2, then lerp between those two results. That's a quadratic Bezier, and P1 bends the curve. Looping alpha from 0 to 1 and placing parts traces the curve.

## Steps

1. Write `lerp(a, b, t) = a + (b - a) * t` (or use `Vector3:Lerp`).
2. Quadratic Bezier: `l1 = lerp(p0, p1, t)`, `l2 = lerp(p1, p2, t)`, `point = lerp(l1, l2, t)`.
3. In a `for` loop, step t from 0 to 1 and place or move a part at each point.
4. For a projectile or slash, move one part (or attachment) along the curve over time instead of spawning many.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Vector3:Lerp`
- `CFrame:Lerp`
- `Instance.new`
- `RunService.Heartbeat`
- `task.wait`

## Gotchas

- Equal t steps aren't equal distances along the curve, so the motion speeds up and slows down near the middle control point. Sample the arc length if you need constant speed.
- Spawning parts per step on the server is expensive. Run cosmetic VFX on the client.
- For cubic curves (two control points), chain one more level of lerps.

## Example (original Luau, not the creator's code)

```lua
local function bezier(p0: Vector3, p1: Vector3, p2: Vector3, t: number): Vector3
	return p0:Lerp(p1, t):Lerp(p1:Lerp(p2, t), t)
end

-- Client-side: fly an orb along a curve over 0.6 s
local RunService = game:GetService("RunService")
local function flyOrb(from: Vector3, to: Vector3)
	local control = (from + to) / 2 + Vector3.new(0, 12, 0)
	local orb = Instance.new("Part")
	orb.Shape = Enum.PartType.Ball
	orb.Size = Vector3.one
	orb.Anchored, orb.CanCollide, orb.Material = true, false, Enum.Material.Neon
	orb.Parent = workspace
	local elapsed, duration = 0, 0.6
	local conn
	conn = RunService.Heartbeat:Connect(function(dt)
		elapsed += dt
		local t = math.min(elapsed / duration, 1)
		orb.Position = bezier(from, control, to, t)
		if t >= 1 then conn:Disconnect(); orb:Destroy() end
	end)
end
```

## Caption

HOW DO BEZIER CURVES WORK IN ROBLOX STUDIO? | Make awesome VFX! #roblox #robloxstudio #robloxdev #gamedev #coding #luau #robloxfyp #robloxstudiotips #howtocode #bezierscarbo #vfx

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` Bezier curves are a powerful powerful technique that
- `[0:02]` that lets you make super awesome effects, so let's learn the theory.
- `[0:06]` To understand Bezier curves, you must first understand Lerps,
- `[0:10]` short for linear interpolation. Take two points, and an alpha value.
- `[0:15]` Using this function,, we can pick a position along the line,
- `[0:18]` between those two points by adjusting the alpha value.
- `[0:21]` Now, let's expand this to three points, for the first
- `[0:24]` pair, we'll Lerp these, same with the second pair.
- `[0:28]` However, what if we took the Lerps, and Lerp them?
- `[0:31]` What we, bezier curve, specifically a quadratic bezier of curve.
- `[0:44]` To make a part.
- `[0:45]` Long said curve, we can use a for loop

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:08**

![[pr0_devv-7679364442194234646-01.jpg]]

**0:13**

![[pr0_devv-7679364442194234646-02.jpg]]

**0:19**

![[pr0_devv-7679364442194234646-03.jpg]]

**0:35**

![[pr0_devv-7679364442194234646-04.jpg]]

**0:41**

![[pr0_devv-7679364442194234646-05.jpg]]

**0:52**

![[pr0_devv-7679364442194234646-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Run Animation While Sprinting]]

**Skill hubs:**

- Skill - VFX and Particles
- Skill - Scripting (Luau)

**In the vault:**

- CFrame Lerp
- k_tween_procedural_effects

**Other TikTok creators:** [[TikTok Creators]]
