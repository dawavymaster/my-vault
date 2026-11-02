> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Stud Textures on UI Frames (Tiled ImageLabel)"
tags: [source/tiktok, lesson/video, art-assets]
creator: "@uglyydev"
platform: tiktok
url: https://www.tiktok.com/@uglyydev/video/7655900852292455702
date: 2026-06-26
upload_time_utc: 2026-06-27T02:46:00Z
duration_seconds: 49
views: 18300
likes: 572
comments: 23
shares: 48
saves: 420
music: "original sound - uglyydev - uglyydev"
hashtags: ["fyp", "gaming", "roblox", "robloxstudio", "robloxstudiogame", "robloxstudiotutorial", "tutorial", "viral"]
video_id: "7655900852292455702"
transcript_language: "en"
created: 2026-10-24
---

# Stud Textures on UI Frames (Tiled ImageLabel)

From [[@uglyydev Profile]] · [Watch on TikTok](https://www.tiktok.com/@uglyydev/video/7655900852292455702) · 2026-06-26 · 0:49

**Stats (as reported by TikTok):** 18,300 views · 572 likes · 23 comments · 48 shares · 420 saves

![[uglyydev-7655900852292455702-cover.jpg|240]]

## Summary

Adds a repeating stud (or checker or wave) pattern over a UI frame in under a minute. A full-size, transparent-background ImageLabel inside the frame gets a stud texture from the Toolbox, ScaleType Tile, and a TileSize of roughly 80–120 px.

## Steps

1. Insert an **ImageLabel** inside the frame you want to texture and set (on-screen): **AnchorPoint 0.5, 0.5**, **Position {0.5,0},{0.5,0}**, **BackgroundTransparency 1**, **Size {1,0},{1,0}**.
2. Open the **Toolbox → Images** (2D assets), search **studs texture**, right-click the first result and pick **Copy Texture ID** (the menu also has Copy Asset ID; the video uses the texture ID).
3. Paste it into the ImageLabel's image property (`Image` / `ImageContent`).
4. It looks stretched at first. Fix it with **ScaleType = Tile**.
5. Set **TileSize** to an offset between **80 and 120** px (the video uses 120) and adjust until it looks right. Tint with ImageColor3 and fade with ImageTransparency if needed.
6. Other textures work the same way (checkers, waves).

## Properties and settings taught

- ImageLabel: AnchorPoint (0.5,0.5), Position (0.5,0,0.5,0), Size (1,0,1,0), BackgroundTransparency 1.
- `ScaleType = Enum.ScaleType.Tile`, `TileSize` offset ≈ 80–120 px.
- Source: Toolbox → Images → "studs texture".

## Verified against docs

_Checked 2026-10-24 against create.roblox.com/docs (engine API reference)._

- **ImageLabel.ScaleType** defaults to `Stretch`. `Tile` makes **TileSize** active, and the docs say TileSize only applies when ScaleType is Tile. TileSize defaults to `UDim2.new(1,0,1,0)`, and tiling starts at the top-left corner. Both match the video.
- `ImageContent` (seen in the Properties panel in the video) is the newer asset-URI property next to `Image`. Both work.
- Tip: a pixel-offset TileSize keeps studs the same size on every screen. A scale TileSize stretches with the frame.
- Toolbox assets are third-party. Check the image is free to use, and remember the creator store moderates uploads.
- Nothing outdated found.

## Caption

HOW TO TEXTURE YOUR UIS IN ROBLOX STUDIO ! #robloxstudiotutorial #robloxstudio #robloxstudiogame #gaming #tutorial #roblox #viral #fyp

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected (the creator often shows code or settings on screen with music only). Discord invite links and self-promo are not reproduced as links._

- `[0:00]` How to texture your frames and roblox in in under a minute.
- `[0:03]` So first of all, just insert an image label in your frame where you want the texture and copy these.
- `[0:09]` And it should look like this for now.
- `[0:10]` Now just go to the toolbox and go to 2d assets and search studs texture
- `[0:14]` and copy the texture ID of the first one you see and then go to your imaginable properties again
- `[0:19]` and then go to td extra content ID and paste it there. I know it might look weird right now
- `[0:23]` but stay with me. To fix it just go tto scale type make it tile and now for he stud texture
- `[0:30]` just randomize the numbers between 80 and 120 and just mess up with it until it looks good.
- `[0:36]` You can also use the checker's textures or other random textures as simple as clicking the
- `[0:40]` plus button to make me famous. And you are all done. Save the video and follow me to know when
- `[0:45]` another tutorial is uploaded and join my Dicord server. Goodbye!

## Keyframes

**0:09**

![[uglyydev-7655900852292455702-frame_02_009s.jpg]]

**0:15**

![[uglyydev-7655900852292455702-frame_03_015s.jpg]]

**0:21**

![[uglyydev-7655900852292455702-frame_04_021s.jpg]]

**0:33**

![[uglyydev-7655900852292455702-frame_06_033s.jpg]]

**0:39**

![[uglyydev-7655900852292455702-frame_07_039s.jpg]]

## Related

- Profile: [[@uglyydev Profile]]
- Art - UI and GUI Design
- Art - UV Unwrapping and PBR Texturing

