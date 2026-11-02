> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Retro Choppy Animations (Constant Easing)"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7598882761985838358
source: https://www.tiktok.com/@pr0_devv/video/7598882761985838358
date: 2026-01-24
upload_time_utc: 2026-01-24T14:00:00Z
duration_seconds: 33
views: 139200
likes: 5297
comments: 69
shares: 346
saves: 3028
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["animations", "coding", "retro", "retrogem", "retrosloproblox", "robloxfyp", "robloxgamedev", "robloxstudio", "robloxstudiogame", "robloxstudiotutorial"]
video_id: "7598882761985838358"
transcript_language: "en"
quality: keep
quality_reason: "one precise Animation Editor technique: set keyframe easing style to Constant for stepped retro motion"
---

# Retro Choppy Animations (Constant Easing)

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7598882761985838358) · 2026-01-24 · 0:33

**Stats (as reported by TikTok):** 139,200 views · 5,297 likes · 69 comments · 346 shares · 3,028 saves

![[pr0_devv-7598882761985838358-01.jpg|240]]

## Summary

Keyframes in the Animation Editor blend smoothly by default (linear easing). For a choppy stop-motion or retro look, select all the keyframes, right-click, and set the Easing Style to Constant. Each pose then holds until the next keyframe.

## Steps

1. Pose your keyframes as usual in the Animation Editor.
2. Select all keyframes (drag-select across the timeline).
3. Right-click → Easing Style → Constant.
4. Publish and use the id as normal (see [[TikTok - pr0_devv - Custom Walk Animation via the Animate Script]]).

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Enum.PoseEasingStyle.Constant`
- `Animation Editor`
- `KeyframeSequence`

## Gotchas

- Constant only looks good with enough poses. Add keyframes about every 2-4 frames at 30 fps for a readable step effect.
- It applies per keyframe, so newly added keys go back to the default easing.
- In the curve editor, Constant shows as flat steps. That's a quick way to check you didn't miss a key.

## Example (original Luau, not the creator's code)

```lua
-- Snap a smooth AnimationTrack to a stepped feel at runtime (no re-publish needed)
local STEP = 1 / 8 -- 8 poses per second

local function playChoppy(track: AnimationTrack)
	track:Play()
	track:AdjustSpeed(0) -- we drive time manually
	task.spawn(function()
		while track.IsPlaying do
			track.TimePosition = (track.TimePosition + STEP) % track.Length
			task.wait(STEP)
		end
	end)
end
```

## Caption

HOW TO MAKE RETRO-STYLE CHOPPY ANIMATIONS IN ROBLOX STUDIO! #robloxstudio #robloxgamedev #robloxstudiogame #robloxstudiotutorial #robloxfyp #coding #animations #retro #retrosloproblox #retrogem

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` This viewer needs help making retro style animations, let's do it!
- `[0:04]` If we animate our keyframes then play it back, you'll notice the animation is smooth.
- `[0:10]` This is because by default, we're using a linear easing function.
- `[0:14]` To get that choppy retro look, select your keyframes, right-click, and set the easing style to constant.
- `[0:20]` Do this for all your keyframes, and that's it!
- `[0:26]` Publish your animation as normal and give it a go.
- `[0:30]` If you found this video helpful, leave a like.

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:02**

![[pr0_devv-7598882761985838358-01.jpg]]

**0:12**

![[pr0_devv-7598882761985838358-02.jpg]]

**0:18**

![[pr0_devv-7598882761985838358-03.jpg]]

**0:28**

![[pr0_devv-7598882761985838358-04.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Custom Walk Animation via the Animate Script]]
- [[TikTok - pr0_devv - Idle and Walk Animations for Tools]]

**Skill hubs:**

- Skill - Animation

**In the vault:**

- Animation Editor
- e_animation_editor_curves_ik
- f_animation_editor_publish

**Other TikTok creators:** [[TikTok Creators]]
