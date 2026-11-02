> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Icon Shake Effect with TweenService"
tags: [source/tiktok, lesson/video, art-assets]
creator: "@uglyydev"
platform: tiktok
url: https://www.tiktok.com/@uglyydev/video/7628366021274897686
date: 2026-04-13
upload_time_utc: 2026-04-13T21:56:18Z
duration_seconds: 89
views: 30800
likes: 1027
comments: 19
shares: 73
saves: 713
music: "original sound - uglydev - uglyydev"
hashtags: ["fyp", "gaming", "roblox", "robloxstudio", "robloxstudiogame", "robloxstudiotutorial", "tutorial", "viral"]
video_id: "7628366021274897686"
transcript_language: "en"
created: 2026-10-24
---

# Icon Shake Effect with TweenService

From [[@uglyydev Profile]] · [Watch on TikTok](https://www.tiktok.com/@uglyydev/video/7628366021274897686) · 2026-04-13 · 1:29

**Stats (as reported by TikTok):** 30,800 views · 1,027 likes · 19 comments · 73 shares · 713 saves

![[uglyydev-7628366021274897686-cover.jpg|240]]

## Summary

Makes a UI icon wobble back and forth forever (the "shake" you see on shop or inventory buttons in simulator games). A LocalScript under the icon builds two Rotation tweens, -13° and +13°, with an Elastic InOut TweenInfo, and plays them in a loop.

## Steps

1. Put a **LocalScript** directly inside the icon (an ImageLabel/ImageButton in a ScreenGui) and delete the default `print` line.
2. Reference the icon: `local icon = script.Parent`.
3. Get the service: `local TweenService = game:GetService("TweenService")`.
4. Make the TweenInfo: time **1.5** s, `Enum.EasingStyle.Elastic`, `Enum.EasingDirection.InOut`, then (added at the end of the video) repeatCount **0**, reverses **false**, delayTime **0**.
5. Create two tweens on the icon: `TweenService:Create(icon, info, {Rotation = -13})` and the same with `{Rotation = 13}`.
6. Loop: `while true do tween1:Play() wait(1.5) tween2:Play() wait(1.5) end`. The creator says you can lower the wait, but not below the 1.5 s tween time (otherwise the next tween cuts off the current one).

## Properties and settings taught

- Property tweened: `GuiObject.Rotation` (degrees), ±13.
- TweenInfo: `TweenInfo.new(1.5, Enum.EasingStyle.Elastic, Enum.EasingDirection.InOut, 0, false, 0)`.
- Script type and place: LocalScript as a child of the icon (client-side UI).

## Verified against docs

_Checked 2026-10-24 against create.roblox.com/docs (engine API reference)._

- **TweenService:Create(instance, tweenInfo, propertyTable)** and **TweenInfo.new(time, easingStyle, easingDirection, repeatCount, reverses, delayTime)** match the docs (defaults: 1, Quad, Out, 0, false, 0; `-1` repeats forever).
- **GuiObject.Rotation** is in degrees and always rotates around the element's **center**, not its AnchorPoint, and it doesn't work with `ClipsDescendants`. Fine for an icon.
- ⚠ **Outdated:** the loop uses the global `wait()`, which the docs mark **deprecated** ("superseded by `task.wait()`"). Use `task.wait(1.5)`.
- Simpler alternative from the same docs: one tween with `TweenInfo.new(1.5, Enum.EasingStyle.Elastic, Enum.EasingDirection.InOut, -1, true)` (repeat forever, reverse) on a starting rotation of -13 does the same back-and-forth with no loop. This is my suggestion, not shown in the video.

## Caption

HOW TO MAKE AN UI EFFECT IN ROBLOX !!! #robloxstudiotutorial #robloxstudio #robloxstudiogame #gaming #tutorial#roblox #fyp #viral

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected (the creator often shows code or settings on screen with music only). Discord invite links and self-promo are not reproduced as links._

- `[0:00]` So you've got your Roblox GUI boring and you want to find a solution on how to make them attractive?
- `[0:03]` Well, you find the right spot.
- `[0:04]` You're going to teach you how to make an icon and shake effect for your Roblox game.
- `[0:08]` Oh, you got to delete this.
- `[0:17]` Now, you're going to reference the object you want to make the effect.
- `[0:19]` The object I want to do the effect is the child of my local script.
- `[0:22]` The object I want to do the effect is the child of my local script.
- `[0:25]` Then you're going to call the tweener service.
- `[0:26]` It's really simple.
- `[0:27]` And, even, and then you're going to make a tween in slow.
- `[0:29]` For the time I want
- `[0:30]` it to tween during one dot-five seconds, and then you're going to select the elastic easing style
- `[0:34]` for this tween and easing driestation in and out.
- `[0:36]` Now we are creating the tween, so first we have to create a tween with a tween service like this.
- `[0:41]` And then you're going to select the object you want to tween, the infos we made before, and
- `[0:44]` then you're going to type what value you want to tween, and
- `[0:47]` and for that effect I want to tween the rotation of my icon.
- `[0:50]` So I'm going to put a parenthesis and we're going to put rotation is equal to the value we want to put.
- `[0:54]` And you're going to put minus 13 and close it and then close the tween to dot create.
- `[0:58]` And now you're going. And now you're going to make another one, but you just copy everything, but you're
- `[1:03]` going to change the minus 13 to positive, 13, we are going to make a loop and we're going to make it by using the.

## Keyframes

**0:05**

![[uglyydev-7628366021274897686-frame_01_005s.jpg]]

**0:27**

![[uglyydev-7628366021274897686-frame_03_027s.jpg]]

**0:50**

![[uglyydev-7628366021274897686-frame_05_050s.jpg]]

**1:12**

![[uglyydev-7628366021274897686-frame_07_072s.jpg]]

**1:23**

![[uglyydev-7628366021274897686-frame_08_083s.jpg]]

## Related

- Profile: [[@uglyydev Profile]]
- Art - UI and GUI Design
- Guide - Tweening UI
- [[TikTok - uglyydev - Shine Light Effect on UI Frames (UIGradient)]]

