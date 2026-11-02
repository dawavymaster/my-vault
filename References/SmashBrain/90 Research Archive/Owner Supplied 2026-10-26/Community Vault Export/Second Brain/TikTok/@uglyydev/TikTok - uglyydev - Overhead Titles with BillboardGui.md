> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Overhead Titles with BillboardGui"
tags: [source/tiktok, lesson/video, art-assets]
creator: "@uglyydev"
platform: tiktok
url: https://www.tiktok.com/@uglyydev/video/7638035321342397718
date: 2026-05-09
upload_time_utc: 2026-05-09T23:18:10Z
duration_seconds: 71
views: 9233
likes: 230
comments: 6
shares: 26
saves: 161
music: "original sound - [discord link] - uglyydev"
hashtags: ["devblog", "fyp", "gaming", "rlbxdev", "roblox", "robloxstudio", "robloxstudiogame", "robloxstudiotutorial", "trend", "viral"]
video_id: "7638035321342397718"
transcript_language: "en"
created: 2026-10-24
---

# Overhead Titles with BillboardGui

From [[@uglyydev Profile]] · [Watch on TikTok](https://www.tiktok.com/@uglyydev/video/7638035321342397718) · 2026-05-09 · 1:11

**Stats (as reported by TikTok):** 9,233 views · 230 likes · 6 comments · 26 shares · 161 saves

![[uglyydev-7638035321342397718-cover.jpg|240]]

## Summary

Overhead name titles that don't grow or shrink wrongly when the camera zooms. A Part holds a template BillboardGui with a TextLabel at Size 1,0,1,0 and TextScaled on. A server Script clones the BillboardGui onto each player's Head and writes their name. The second half of the video only says to download a ready-made `.rbxm` from the creator's Discord, which was not followed.

## Steps

1. Insert a **Part**, then a **BillboardGui** inside it (the BillboardGui settings are shown on screen and not read out).
2. Inside the BillboardGui insert a **TextLabel**, set **Size = {1,0},{1,0}** and **TextScaled = true** (on-screen: "ALWAYS SIZE 1,0,1,0 AND MAKE THE TEXT TEXTSCALED TRUE!").
3. Add a **Script** under the Part and move the Part into **ServerScriptService**.
4. Script (shown on screen): on `Players.PlayerAdded`, get the character (`player.Character or player.CharacterAdded:Wait()`), wait for `"Head"`, clone `script.Parent.BillboardGui`, parent the clone to the head, and set `TextLabel.Text = player.Name`.
5. (Skipped: the "skip to 0:43" path downloads `title template roblox.rbxm` from his Discord. That's unvetted third-party content, so it isn't covered here.)

## Properties and settings taught

- TextLabel: Size `UDim2.new(1,0,1,0)`, `TextScaled = true`.
- BillboardGui cloned to `Character.Head`.
- Server Script in ServerScriptService (template lives in a Part next to the script).

## Verified against docs

_Checked 2026-10-24 against create.roblox.com/docs (engine API reference)._

- **Why it works (docs):** for a BillboardGui, the **scale** part of `Size` is in **studs** in 3D space, while offset is in pixels. A billboard sized with scale (e.g. `{4,0},{1,0}`) stays the same size in the world and looks smaller as you zoom out. One sized with offset stays a fixed pixel size on screen. Then a TextLabel at `{1,0},{1,0}` with **TextScaled** fills the billboard at any distance. The docs say TextScaled "is useful for rendering text elements within BillboardGuis".
- Other useful BillboardGui properties: `StudsOffset` (e.g. `0, 2, 0` to sit above the head), `MaxDistance` (hide it when far away), `AlwaysOnTop`, `LightInfluence` (set 0 so lighting doesn't darken text). `DistanceLowerLimit` and `DistanceUpperLimit` are **deprecated**.
- ⚠ **Bug in the shown script:** it only handles the **first** character. After a player dies and respawns, the title is gone. Connect `player.CharacterAdded` and clone the title each time a character spawns.
- ⚠ Uses `player.Name` (username). Most games show `player.DisplayName`. Both are current properties; DisplayName is not unique.
- Keeping the template inside a Part in ServerScriptService works, but storing the BillboardGui directly in ServerStorage (or as a child of the Script) is tidier. That's my suggestion, not from the video.

## Caption

How to make TITLES in Roblox Studio! Easy way, no useless information. Just how it is supposed to be! Discord link in my bio :D! #robloxstudiotutorial #robloxstudiogame #robloxstudio #roblox #fyp #viral #gaming #rlbxdev #devblog #trend

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected (the creator often shows code or settings on screen with music only). Discord invite links and self-promo are not reproduced as links._

- `[0:00]` So, one of the biggest problems of titles in Roblox is that when you zoom in or zoom out,
- `[0:04]` the text score frames become smaller, bigger, but if you do these settings, it will not happen
- `[0:10]` never again.
- `[0:11]` And that deserves a follow and to join my discord.
- `[0:14]` Skip to 043 if you don't want to see the tutorial and directly get the template
- `[0:17]` for free.
- `[0:18]` Okay, so first of all, insert a part, simple, and then insert a billboard GUI in the
- `[0:22]` part and copy these settings.
- `[0:26]` And then insert a text label or whatever you want, make it the size 1010 and then
- `[0:30]` make it text Kyle to true.
- `[0:32]` And then add a script under the part and place the part in the server script search and in
- `[0:36]` the script copy all of it.
- `[0:43]` Did you just skipped?
- `[0:44]` All right, so first of all, join my discord, link in my bio, and then go to the scripts
- `[0:49]` for use channel and download the Roblox template named title template roblox.rbxm.
- `[0:55]` And then go to Roblox Studio, open your Roblox Studio game and then click File.
- `[0:59]` Import from Roblox and open what you just downloaded.
- `[1:02]` Place it in server script service and customize it as you're wanting.
- `[1:05]` Now you have a title system in your game.
- `[1:07]` Presided and customizable.
- `[1:08]` Don't forget to follow and to join my discord.

## Keyframes

**0:22**

![[uglyydev-7638035321342397718-frame_03_022s.jpg]]

**0:31**

![[uglyydev-7638035321342397718-frame_04_031s.jpg]]

**0:39**

![[uglyydev-7638035321342397718-frame_05_039s.jpg]]

**0:57**

![[uglyydev-7638035321342397718-frame_07_057s.jpg]]

**1:06**

![[uglyydev-7638035321342397718-frame_08_066s.jpg]]

## Related

- Profile: [[@uglyydev Profile]]
- Art - UI and GUI Design
- Guide - Leaderstats and Leaderboards

