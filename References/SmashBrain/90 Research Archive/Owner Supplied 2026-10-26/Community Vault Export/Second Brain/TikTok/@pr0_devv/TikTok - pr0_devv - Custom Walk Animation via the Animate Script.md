> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Custom Walk Animation via the Animate Script"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7598525716308757782
source: https://www.tiktok.com/@pr0_devv/video/7598525716308757782
date: 2026-01-23
upload_time_utc: 2026-01-23T12:00:40Z
duration_seconds: 67
views: 534200
likes: 21000
comments: 638
shares: 1445
saves: 12432
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["animations", "coding", "robloxfyp", "robloxgamedev", "robloxstudio", "robloxstudiogame", "robloxstudiotutorial"]
video_id: "7598525716308757782"
transcript_language: "en"
quality: keep
quality_reason: "the standard Animate-script override: looping, Movement priority, publish, copy Animate into StarterCharacterScripts, swap ids"
---

# Custom Walk Animation via the Animate Script

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7598525716308757782) · 2026-01-23 · 1:07

**Stats (as reported by TikTok):** 534,200 views · 21,000 likes · 638 comments · 1,445 shares · 12,432 saves

![[pr0_devv-7598525716308757782-01.jpg|240]]

## Summary

How to replace the default walk and run. Make or get a looping walk cycle with Movement priority and publish it to get an asset id. Then insert a character rig from the Avatar tab, move its `Animate` LocalScript into StarterCharacterScripts (delete the rig), and change the AnimationId of the `walk` and `run` Animation objects inside it.

## Steps

1. Animate a walk cycle (he used a free toolbox one, credited). Turn on looping and set priority to Movement.
2. Publish it to Roblox and copy the asset id.
3. Avatar tab → Rig Builder: insert a rig, take its `Animate` script and put it in StarterPlayer → StarterCharacterScripts. Delete the rig.
4. Inside Animate, find `walk` → `WalkAnim` and `run` → `RunAnim` and paste your id into `AnimationId`.
5. Play to test.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Animation.AnimationId`
- `Enum.AnimationPriority.Movement`
- `AnimationTrack.Looped`
- `StarterCharacterScripts`
- `Animator`

## Gotchas

- The animation must belong to the same owner as the experience (you or the group), or it won't play for others.
- R6 and R15 animations aren't interchangeable. Match the rig type set in Avatar settings.
- With R15, `run` is used at normal speed too. Change both walk and run, or players won't see your walk.
- Toolbox animations: credit the author, and check that they allow reuse.

## Example (original Luau, not the creator's code)

```lua
-- Alternative without copying Animate: swap ids on spawn (server Script)
local Players = game:GetService("Players")
local WALK_ID = "rbxassetid://0000000000" -- your published walk
local RUN_ID = "rbxassetid://0000000000"  -- your published run

Players.PlayerAdded:Connect(function(player)
	player.CharacterAdded:Connect(function(char)
		local animate = char:WaitForChild("Animate")
		animate:WaitForChild("walk"):WaitForChild("WalkAnim").AnimationId = WALK_ID
		animate:WaitForChild("run"):WaitForChild("RunAnim").AnimationId = RUN_ID
	end)
end)
```

## Caption

HOW TO ADD CUSTOM WALK ANIMATIONS IN ROBLOX STUDIO! #robloxfyp #robloxstudio #robloxgamedev #robloxstudiogame #robloxstudiotutorial #coding #animations

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` A viewer wants to know how to change the walking animation in your Roblox game.
- `[0:05]` Let's do it.
- `[0:06]` First, animate your walk cycle.
- `[0:09]` For this example, I used a free one from the toolbox, credit to Gustaviu777, make sure
- `[0:15]` the animation is looping.
- `[0:17]` It has its priority set to movement.
- `[0:21]` Publish this to Roblox, configuring its name and description.
- `[0:31]` Once published, you're going to want to grab the ID here.
- `[0:36]` Now, let's go to the avatar tab and create a new character rig.
- `[0:42]` Take its animate script and move it to start our character scripts, deleting the rig in
- `[0:47]` the process.
- `[0:51]` Find the run and walk animations inside the animate script.
- `[0:55]` Select the animation objects and change the animation IDs to your custom ones we
- `[0:59]` copy earlier.
- `[1:04]` And that's it.
- `[1:05]` If you found this video helpful, leave a like.

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:02**

![[pr0_devv-7598525716308757782-01.jpg]]

**0:16**

![[pr0_devv-7598525716308757782-02.jpg]]

**0:23**

![[pr0_devv-7598525716308757782-03.jpg]]

**0:44**

![[pr0_devv-7598525716308757782-04.jpg]]

**0:51**

![[pr0_devv-7598525716308757782-05.jpg]]

**0:58**

![[pr0_devv-7598525716308757782-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Retro Choppy Animations (Constant Easing)]]
- [[TikTok - pr0_devv - Idle and Walk Animations for Tools]]
- [[TikTok - pr0_devv - Run Animation While Sprinting]]

**Skill hubs:**

- Skill - Animation
- Skill - Player Movement and Character Controllers

**In the vault:**

- Animator and AnimationTrack
- Animation Priority
- Animation Editor
- f_animation_editor_publish

**Other TikTok creators:** [[TikTok Creators]]
