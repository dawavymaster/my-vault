> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Shine Light Effect on UI Frames (UIGradient)"
tags: [source/tiktok, lesson/video, art-assets]
creator: "@uglyydev"
platform: tiktok
url: https://www.tiktok.com/@uglyydev/video/7629110485362920707
date: 2026-04-15
upload_time_utc: 2026-04-15T22:05:16Z
duration_seconds: 68
views: 57400
likes: 3065
comments: 39
shares: 364
saves: 2158
music: "original sound - uglydev - uglyydev"
hashtags: ["fyp", "gaming", "roblox", "robloxstudio", "robloxstudiogame", "robloxstudiotutorial", "tutorial", "viral"]
video_id: "7629110485362920707"
transcript_language: "en"
created: 2026-10-24
---

# Shine Light Effect on UI Frames (UIGradient)

From [[@uglyydev Profile]] · [Watch on TikTok](https://www.tiktok.com/@uglyydev/video/7629110485362920707) · 2026-04-15 · 1:08

**Stats (as reported by TikTok):** 57,400 views · 3,065 likes · 39 comments · 364 shares · 2,158 saves

![[uglyydev-7629110485362920707-cover.jpg|240]]

## Summary

The light streak that sweeps across buttons in games like Pet Simulator X. A child "shiny" frame gets a UIGradient whose transparency curve is clear at both ends and solid in the middle, and a LocalScript tweens that frame's Position across the button while fading it. Most settings are shown on screen with music, not spoken.

## Steps

1. Inside the button/frame that should shine, insert a new **Frame** and name it (e.g. `Shiny`).
2. Make it the **same size** as the parent frame and place it at a corner of the parent. The voice-over says bottom-left; the on-screen diagram says its middle sits at the parent's bottom-right. Either way it starts off to one side.
3. Insert a **UIGradient** into the shiny frame and open its **Transparency** NumberSequence editor. Make a V shape: transparent (1) at the left, opaque (0) at the middle, transparent (1) at the right (keyframe at 0:29).
4. Add a LocalScript (`ShinyEffectClient` in the video) that tweens the shiny frame: Position to `UDim2.new(0.89, 0, 0.5, 0)` with a Quad / In TweenInfo, plus `TweenInfo.new(1, Enum.EasingStyle.Linear)` tweens of **BackgroundTransparency** to 0.4 and then 1 (fade in, then out).
5. Play it (in a loop or on hover) and the streak sweeps across.

## Properties and settings taught

- `UIGradient.Transparency`: NumberSequence 1 → 0 → 1.
- Tweened: `GuiObject.Position` → `UDim2.new(0.89,0,0.5,0)` (Quad, In) and `GuiObject.BackgroundTransparency` → 0.4 → 1 (Linear, 1 s).
- Shiny frame size = parent size.

## Verified against docs

_Checked 2026-10-24 against create.roblox.com/docs (engine API reference)._

- **UIGradient** properties `Color`, `Enabled`, `Offset`, `Rotation`, `Scale`, `TileMode`, `Transparency`, `Type` are current. `Transparency` is a NumberSequence that sets how opaque the parent element is along the gradient. The docs note that **envelope values are ignored**, so the "Envelope" box in the editor does nothing here.
- **Tip (from the docs, not the video):** `UIGradient.Offset` is a scalar shift relative to the parent's size (e.g. `(1, 0)` moves it one full width right). Tweening `Offset` from `Vector2.new(-1,0)` to `Vector2.new(1,0)` on a gradient placed straight on the button gives the same sweep with no extra frame and no clipping problems. `UIGradient.Rotation` angles the streak (clockwise degrees).
- To keep a separate shiny frame from showing outside the button, set **ClipsDescendants = true** on the parent. Don't rotate the shiny frame itself: the docs say `GuiObject.Rotation` isn't compatible with ClipsDescendants. Rotate the UIGradient instead.
- Nothing outdated found in what's shown.

## Caption

HOW TO MAKE A SHINE/LIGHT EFFECT IN ROBLOX STUDIO! #robloxstudiotutorial #robloxstudiotutorial #robloxstudio #robloxstudiogame #gaming #tutorial #roblox #fyp #viral

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected (the creator often shows code or settings on screen with music only). Discord invite links and self-promo are not reproduced as links._

- `[0:00]` how to make a shiny look tutorial in Roblox Studio
- `[0:02]` like in every big game as Pet Simulator X or Big Studios
- `[0:05]` and follow for more.
- `[0:07]` Okay, so first of all, you're gonna insert a new frame in the frame or anything you want
- `[0:11]` and then you're gonna name it anything you want, I'm gonna name it, shiny effect
- `[0:14]` but, I want to make it fast so,-
- `[0:17]` you just have to put the, the shiny frame in the bottom left.
- `[0:20]` Left of the frame where you want your shiny effect to play.
- `[0:23]` Simple and also you have to make the shiny frame the same size as the frame you want,
- `[0:27]` then you are gonna insert a UI,
- `[0:58]` As you can see, the shiny effect is working.
- `[1:00]` And guys, I'm making a discord server and it's going out soon.
- `[1:04]` Join it to support me as more as you can.

## Keyframes

**0:12**

![[uglyydev-7629110485362920707-frame_02_012s.jpg]]

**0:29**

![[uglyydev-7629110485362920707-frame_04_029s.jpg]]

**0:46**

![[uglyydev-7629110485362920707-frame_06_046s.jpg]]

**0:55**

![[uglyydev-7629110485362920707-frame_07_055s.jpg]]

**1:03**

![[uglyydev-7629110485362920707-frame_08_063s.jpg]]

## Related

- Profile: [[@uglyydev Profile]]
- Art - UI and GUI Design
- Guide - Tweening UI
- [[TikTok - uglyydev - Icon Shake Effect with TweenService]]

