> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Finding and Making 3D Icons for UI (Photopea and Asset Manager)"
tags: [source/tiktok, lesson/video, art-assets]
creator: "@uglyydev"
platform: tiktok
url: https://www.tiktok.com/@uglyydev/video/7629884750513098006
date: 2026-04-17
upload_time_utc: 2026-04-18T00:09:51Z
duration_seconds: 96
views: 44200
likes: 1783
comments: 44
shares: 146
saves: 1422
music: "original sound - uglydev - uglyydev"
hashtags: ["fyp", "gaming", "roblox", "robloxstudio", "robloxstudiogame", "robloxstudiotutorial", "tutorial", "viral"]
video_id: "7629884750513098006"
transcript_language: "en"
created: 2026-10-24
---

# Finding and Making 3D Icons for UI (Photopea and Asset Manager)

From [[@uglyydev Profile]] · [Watch on TikTok](https://www.tiktok.com/@uglyydev/video/7629884750513098006) · 2026-04-17 · 1:36

**Stats (as reported by TikTok):** 44,200 views · 1,783 likes · 44 comments · 146 shares · 1,422 saves

![[uglyydev-7629884750513098006-cover.jpg|240]]

## Summary

Workflow for the glossy 3D-style icons on shop/inventory buttons: find a 3D icon image with a transparent background, add a thick outline in the free Photopea web editor, export a PNG, bulk-import it through Studio's Asset Manager, and show it with an ImageLabel.

## Steps

1. Search for the icon you need with "3D icon" in the query (e.g. *shopping basket 3D icon*). Adding "3D" matters if you want this style.
2. In the image search tools, set **Color → Transparent** so you only get images with a transparent background. Download the one you want.
3. Open **Photopea** (free browser editor), make a new project, then **File → Open & Place** the icon and scale it.
4. Right-click the layer → **Blending Options → Stroke**, size **10–15 px** (to taste). This is the outlined "sticker" look.
5. **File → Export as → PNG**.
6. In Studio: **Window → Asset Manager → Images**, click the import button and pick the PNG.
7. When it finishes uploading, right-click it → **Copy Asset ID**.
8. Insert an **ImageLabel** where you want the icon, paste the ID into its image property, and set the remaining properties to match the video (they're shown on screen, not read out).

## Properties and settings taught

- Photopea stroke: 10–15 px.
- Export: PNG with transparency.
- Studio: Asset Manager → Images → import → Copy Asset ID → ImageLabel image property.

## Verified against docs

_Checked 2026-10-24 against create.roblox.com/docs (engine API reference)._

- **Asset Manager** is opened from Studio's **Window** menu or **Home** tab, and its import button bulk-imports images (and meshes, audio, models). Imported assets go through **moderation** before they show up. Right-click → **Copy Asset ID** matches the docs.
- **ImageLabel** shows the image from `Image` (asset ID) or the newer `ImageContent` (asset URI or EditableImage). Both are current, and `Image` is not deprecated.
- The ImageLabel docs warn that transparent pixels are set to black on upload, so scaled images can get a dark fringe. Keep the stroke inside the canvas, and leave a little transparent padding.
- Alternative: Roblox's **UIStroke** can add an outline in Studio, but it outlines the element's box or text, not the shape of an image's alpha. The Photopea stroke is still the right tool for icon art. Upload size limits are in Art - Icons Thumbnails and Logos (keep icons ≤1024 px).
- Licensing: icons found by image search may be copyrighted. Use free-licensed packs or make your own, and note that the video doesn't cover this.

## Caption

HOW TO FIND ICONS FOR YOUR UI DESIGNS ! (ROBLOX STUDIO) #robloxstudiotutorial #robloxstudio #robloxstudiogame #gaming #tutorial #roblox #viral #fyp

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected (the creator often shows code or settings on screen with music only). Discord invite links and self-promo are not reproduced as links._

- `[0:00]` How To Make is my new series where I'm going to help you
- `[0:02]` guys on how to make things that you can't do, that I can do.
- `[0:05]` Also, I made a Discord server where I put the scripts of my recent tutorials I made
- `[0:08]` because TikTok doesn't let me put code in the comments.
- `[0:11]` The first thing is that someone asked me that, how do I find the icons and where do I stylize them?
- `[0:15]` So it's pretty simple.
- `[0:16]` So first, go to your navigator and just search Photopia.
- `[0:19]` It's one of the best free editors, it's completely free,
- `[0:21]` and also Photopia if you want to make a collab with me.
- `[0:23]` You know where I'm at, alright?
- `[0:25]` Now you are going to search the icon you need.
- `[0:27]` For example, I want to make a shop frame.
- `[0:29]` So I'm going to search shopping basket 3D icon.
- `[0:31]` It's really important to put 3D.
- `[0:33]` Well, the style I use is 3D, but you can search without 3D text.
- `[0:37]` Now, just select the image you want, make sure it has a transparent background.
- `[0:40]` Well, here's a tip.
- `[0:41]` Click this thing in here, click color and put transparent and here you go.
- `[0:45]` You have everything you want with transparent background.
- `[0:48]` Now, select the icon you want and save it as the name you want.
- `[0:51]` Now, go back to Photopia, then select file, then select open and place
- `[0:55]` and just place the icon you just downloaded, simple.
- `[0:57]` And now just scale your image like I do and then right click on the image
- `[1:00]` and select bending options and then select stroke and make it between 10 or 15.
- `[1:04]` It's your likings.
- `[1:06]` After that, just go to file and select export and export it as a PNG.
- `[1:10]` Now, go back to Roblox Studio, click the window tab and click on asset manager
- `[1:14]` and then select images, click the download button
- `[1:16]` and select the project we made before with the stroke.
- `[1:18]` And when it's downloaded, right click on it and copy asset ID to clipboard.
- `[1:22]` Now, just insert an imagile bell anywhere you want and copy these settings.
- `[1:25]` When you're done, don't forget to join my discord server to have every script you need
- `[1:30]` and to hire or to be a hire to get Robux or even money.
- `[1:33]` Everything has been prepared for you to be immersed in it. See ya.

## Keyframes

**0:42**

![[uglyydev-7629884750513098006-frame_04_042s.jpg]]

**0:54**

![[uglyydev-7629884750513098006-frame_05_054s.jpg]]

**1:06**

![[uglyydev-7629884750513098006-frame_06_066s.jpg]]

**1:18**

![[uglyydev-7629884750513098006-frame_07_078s.jpg]]

## Related

- Profile: [[@uglyydev Profile]]
- Art - UI and GUI Design
- Art - Icons Thumbnails and Logos
- Thumbnails and Icons

