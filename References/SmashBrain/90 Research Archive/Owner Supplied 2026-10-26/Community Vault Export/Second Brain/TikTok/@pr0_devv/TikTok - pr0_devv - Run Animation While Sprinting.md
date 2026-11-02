> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Run Animation While Sprinting"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7681324775800655126
source: https://www.tiktok.com/@pr0_devv/video/7681324775800655126
date: 2026-09-03
upload_time_utc: 2026-09-03T15:03:15Z
duration_seconds: 68
views: 19600
likes: 429
comments: 13
shares: 44
saves: 276
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["coding", "gamedev", "howtocode", "luau", "roblox", "robloxdev", "robloxfyp", "robloxstudio", "robloxstudiotips"]
video_id: "7681324775800655126"
transcript_language: "en"
quality: keep
quality_reason: "extends the sprint system: load a run track via Animator and play or stop it based on sprint state"
---

# Run Animation While Sprinting

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7681324775800655126) · 2026-09-03 · 1:08

**Stats (as reported by TikTok):** 19,600 views · 429 likes · 13 comments · 44 shares · 276 saves

![[pr0_devv-7681324775800655126-01.jpg|240]]

## Summary

Adds a run animation on top of his shift-to-sprint script. Export or publish a run animation, add an Animation object with its id to the script, load it once through the character's Animator, and write an `updateAnimation` function. If sprinting and the track isn't playing, play it. If not sprinting and it is playing, stop it. Call it whenever shift changes.

## Steps

1. Get a run animation (his was from the toolbox, credited) and publish it to Roblox.
2. Add an Animation object to the sprint script and paste the id into `AnimationId`.
3. In code: `animator = humanoid:WaitForChild("Animator")`, then `runTrack = animator:LoadAnimation(runAnim)`.
4. `updateAnimation(isSprinting)`: play if sprinting and `not runTrack.IsPlaying`, stop if not sprinting and `runTrack.IsPlaying`.
5. Call it from the sprint press and release handlers.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Animator:LoadAnimation`
- `AnimationTrack:Play`
- `AnimationTrack:Stop`
- `AnimationTrack.IsPlaying`
- `Humanoid.MoveDirection`
- `Enum.AnimationPriority`

## Gotchas

- Holding shift while standing still would play the run in place. Also check `humanoid.MoveDirection.Magnitude > 0`.
- Load the track once, not on every key press. Repeated `LoadAnimation` calls pile up tracks.
- Give it Movement or Action priority so it overrides the default run from the Animate script.
- Toolbox animations need to be re-published under your account or group.

## Example (original Luau, not the creator's code)

```lua
-- Add to the Sprint LocalScript from the previous note
local animator = humanoid:WaitForChild("Animator")
local runAnim = script:WaitForChild("RunAnim") -- Animation object with your id
local runTrack = animator:LoadAnimation(runAnim)
runTrack.Priority = Enum.AnimationPriority.Movement
local sprinting = false

local function refresh()
	local shouldRun = sprinting and humanoid.MoveDirection.Magnitude > 0
	if shouldRun and not runTrack.IsPlaying then
		runTrack:Play(0.2)
	elseif not shouldRun and runTrack.IsPlaying then
		runTrack:Stop(0.2)
	end
end

sprint.Pressed:Connect(function() sprinting = true; refresh() end)
sprint.Released:Connect(function() sprinting = false; refresh() end)
humanoid:GetPropertyChangedSignal("MoveDirection"):Connect(refresh)
```

## Caption

How to add a running animation in Roblox Studio #roblox #robloxstudio #robloxdev #gamedev #coding #luau #robloxfyp #robloxstudiotips #howtocode

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` I'll be using the sprinting system and walk animation from
- `[0:06]` from my previous videos, but they aren't necessary to follow along. I'll start by getting a run animation.
- `[0:12]` I took this one from the toolbox, so full credit to the original creator.
- `[0:17]` You'll need to export your animation to Roblox, like so.
- `[0:21]` Once exported, add an animation to your script. Select it,
- `[0:31]` then head over to the properties window. Paste in your animation ID.
- `[0:35]` Finally, modify the code like so.
- `[0:41]` The first new addition is to get a reference to our character animator
- `[0:45]` and load in the animation animation, then we define this function.
- `[0:49]` If we are sprinting, then we start the animation if it isn't already played, otherwise we do the opposite.
- `[0:55]` Finally, we make sure to call this animation whenever the player presses shift,
- `[1:01]` and that's it.
- `[1:04]` Like, and follow along.

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:09**

![[pr0_devv-7681324775800655126-01.jpg]]

**0:16**

![[pr0_devv-7681324775800655126-02.jpg]]

**0:31**

![[pr0_devv-7681324775800655126-03.jpg]]

**0:39**

![[pr0_devv-7681324775800655126-04.jpg]]

**0:52**

![[pr0_devv-7681324775800655126-05.jpg]]

**0:59**

![[pr0_devv-7681324775800655126-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Shift to Sprint with the Input Action System]]
- [[TikTok - pr0_devv - Custom Walk Animation via the Animate Script]]
- [[TikTok - pr0_devv - Idle and Walk Animations for Tools]]

**Skill hubs:**

- Skill - Animation
- Skill - Player Movement and Character Controllers

**In the vault:**

- Animator and AnimationTrack
- Animation Priority
- Load Animation
- Guide - Custom Sprint and Stamina

**Other TikTok creators:** [[TikTok Creators]]
