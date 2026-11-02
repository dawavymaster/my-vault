> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Health Bar from Figma to Studio"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-ui-gui, topic-scripting-luau]
creator: "@._zgoat"
platform: tiktok
url: https://www.tiktok.com/@._zgoat/video/7601064359753780493
date: 2026-01-30
upload_time_utc: 2026-01-30T08:12:05Z
duration_seconds: 77
views: 18200
likes: 595
comments: 18
shares: 33
saves: 367
music: "Metallic madness ha gravity jacobs - gravity jacobs"
hashtags: ["coding", "development", "figma", "robloxstudio", "tutorial"]
video_id: "7601064359753780493"
transcript_language: "en"
---

# Health Bar from Figma to Studio

From [[@._zgoat Profile]] · [Watch on TikTok](https://www.tiktok.com/@._zgoat/video/7601064359753780493) · 2026-01-30 · 1:17

**Stats (as reported by TikTok):** 18,200 views · 595 likes · 18 comments · 33 shares · 367 saves

![[zgoat-7601064359753780493-cover.jpg|240]]

## Summary

Making a health bar: design it in Figma and export the red bar, the tab and the back bar as separate images; enter Figma's pixel sizes as Offset in Studio, then convert to Scale with a plugin. Make the back bar the parent, add a Frame holding the tab and bar, set the bar ImageLabel's ScaleType from Stretch to Crop, and add a UIListLayout (Wraps on) so the tab follows. In a LocalScript in StarterCharacterScripts, listen to Humanoid.HealthChanged, turn health into a percent, multiply by the bar's full X scale and tween the bar's size.

## Key points

- Export each moving piece as its own image.
- ScaleType Crop stops the bar texture squashing as it shrinks.
- UIListLayout keeps the end tab attached to the bar.
- Size = (Health / MaxHealth) * fullXScale, tweened for smooth shrinking.

## Steps for a Roblox dev

1. In Figma, export the bar, tab and back bar separately as PNG.
2. Import the images and build: back bar ImageLabel > Frame > bar ImageLabel + tab ImageLabel; give them unique names.
3. Enter the Figma pixel sizes as Offset, then convert to Scale with a scaling plugin.
4. Set the bar's ScaleType to Crop; add a UIListLayout (Wraps on) inside the Frame.
5. LocalScript in StarterPlayer > StarterCharacterScripts: on `Humanoid.HealthChanged`, compute `health / humanoid.MaxHealth * fullX` and tween the bar's Size X to it.

## Caption

how to make a health bar #tutorial #robloxstudio #development #coding #figma

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes (e.g. "untimed" = untyped, "Raps" = Wraps)._

- `[0:00]` how to make a simple health bar.
- `[0:01]` First, you need to create your health bar.
- `[0:04]` So let's quickly create one.
- `[0:05]` If you want the assets used in this video,
- `[0:07]` you can join my Discord server from my bio.
- `[0:10]` You must export these elements separately
- `[0:13]` if you want them to move.
- `[0:14]` So export the red bar as one element,
- `[0:17]` the tab as another,
- `[0:18]` and the back bar as the last element.
- `[0:20]` Figma will give you the size of each element in pixels.
- `[0:23]` All you have to do is enter those sizes
- `[0:25]` as offset in Roblox.
- `[0:27]` Then convert that size into scale
- `[0:29]` with a plugin.
- `[0:30]` Follow my exact setup,
- `[0:32]` name the important elements something unique.
- `[0:34]` You want the back bar as the parent
- `[0:36]` of the rest of the elements.
- `[0:38]` You want a frame that will contain
- `[0:39]` both the tab and the bar.
- `[0:41]` Its width will be the size of the tab and bar combined.
- `[0:44]` Ensure to change the bar's image label
- `[0:46]` from stretch to crop.
- `[0:48]` Insert a UI list layout so the tab moves properly.
- `[0:51]` Make sure Raps is enabled.
- `[0:52]` Now for the code.
- `[0:54]` In a local script in Character Scripts,
- `[0:56]` listen to the player's health changed event.
- `[0:59]` Turn their health into a percent.
- `[1:01]` Then multiply that by your bar's full X scale size.
- `[1:04]` So look at your bar's X scale.
- `[1:06]` Use that as the max and tween the bar to the new X scale
- `[1:09]` so it shrinks smoothly.
- `[1:11]` Here are the results.

## Keyframes

**0:04**

![[zgoat-7601064359753780493-frame_01_004s.jpg]]

**0:14**

![[zgoat-7601064359753780493-frame_02_014s.jpg]]

**0:24**

![[zgoat-7601064359753780493-frame_03_024s.jpg]]

**0:33**

![[zgoat-7601064359753780493-frame_04_033s.jpg]]

**0:43**

![[zgoat-7601064359753780493-frame_05_043s.jpg]]

**0:52**

![[zgoat-7601064359753780493-frame_06_052s.jpg]]

**1:02**

![[zgoat-7601064359753780493-frame_07_062s.jpg]]

**1:12**

![[zgoat-7601064359753780493-frame_08_072s.jpg]]

## Related

- Profile: [[@._zgoat Profile]]

**In the vault:**

- Humanoid Health
- ImageLabel and ImageButton
- Image ScaleType and 9-Slice
- UIListLayout
- TweenService
- Guide - Tweening UI
- UDim2 Scale vs Offset
- Skill - UI and GUI
