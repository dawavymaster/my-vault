> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "@killedblox Profile"
tags: [source/tiktok, type/hub]
creator: "@killedblox"
platform: tiktok
url: https://www.tiktok.com/@killedblox
followers: 150
following: 0
total_likes: 2391
video_count: 4
date_range: [2026-09-12, 2026-09-27]
fetched_at: 2026-10-24T08:50:43-07:00
---

# @killedblox (TikTok)

[Profile on TikTok](https://www.tiktok.com/@killedblox) · Roblox developer posting short narrated beginner tutorials ("How To in Under 1 Minute"): UI toggles, kill bricks, a respawn screen and DataStore saving. Code is simple and mostly correct; each note has a **Code check** section with the fixes worth making.

## Bio

> How To in Under 1 Minute!
> Roblox Developer
> Follow for More Content!

- The bio also lists a Roblox username (left out). No bio link.
- Account created: 2021-06-13 · Verified: no

## Stats (as reported, fetched 2026-10-24)

- Followers: 150 · Following: 0 · Total likes: 2,391
- Videos imported: 4 of 5 downloaded (profile reports 5) · Package date range: 2026-09-12 → 2026-09-27
- Totals across the 4 imported videos: 49,445 views · 2,023 likes · 73 comments · 161 shares · 1,353 saves

## Themes

- **Beginner UI**: ScreenGui/Frame/TextButton setup, AnchorPoint and Scale sizing, show/hide with Visible or Enabled.
- **Client-server basics**: a RemoteEvent from a death screen to a server respawn.
- **Saving data**: leaderstats with DataStore, pcall, PlayerRemoving and BindToClose.
- **Fixing mistakes in public**: a follow-up video fixing a leaky kill-brick script.

## Start here (most useful for Roblox dev)

1. [[TikTok - killedblox - Save Leaderstats with DataStore]]: DataStore saving (read the Code check: there is a data-loss bug to fix)
2. [[TikTok - killedblox - Fixing the Kill Brick Memory Leak]]: why nested connections leak
3. [[TikTok - killedblox - Click to Respawn GUI with a RemoteEvent]]: RemoteEvent respawn (add a server-side check)
4. [[TikTok - killedblox - Shop Toggle UI with a LocalScript]]: simplest UI toggle

## Video index

| Date | Note | Views | Likes | Saves | Length | Link |
|---|---|---|---|---|---|---|
| 2026-09-12 | [[TikTok - killedblox - Shop Toggle UI with a LocalScript]] | 39,000 | 1,709 | 1,243 | 1:06 | [open](https://www.tiktok.com/@killedblox/video/7684800915152358670) |
| 2026-09-20 | [[TikTok - killedblox - Click to Respawn GUI with a RemoteEvent]] | 2,536 | 52 | 26 | 1:29 | [open](https://www.tiktok.com/@killedblox/video/7687718069312982286) |
| 2026-09-21 | [[TikTok - killedblox - Fixing the Kill Brick Memory Leak]] | 5,410 | 159 | 32 | 0:55 | [open](https://www.tiktok.com/@killedblox/video/7688110446427000078) |
| 2026-09-27 | [[TikTok - killedblox - Save Leaderstats with DataStore]] | 2,499 | 103 | 52 | 2:08 | [open](https://www.tiktok.com/@killedblox/video/7690341202566171917) |

## Cover images

Covers and keyframes are in `attachments/` (files named `killedblox-VIDEOID-....jpg`). A keyframe showing other users' comments was left out.

- [[TikTok - killedblox - Shop Toggle UI with a LocalScript]]: ![[killedblox-7684800915152358670-cover.jpg|120]]
- [[TikTok - killedblox - Click to Respawn GUI with a RemoteEvent]]: ![[killedblox-7687718069312982286-cover.jpg|120]]
- [[TikTok - killedblox - Fixing the Kill Brick Memory Leak]]: ![[killedblox-7688110446427000078-cover.jpg|120]]
- [[TikTok - killedblox - Save Leaderstats with DataStore]]: ![[killedblox-7690341202566171917-cover.jpg|120]]

## Skipped videos

Not imported on review. 1 skipped:

- 2026-09-19 · Make a Kill Brick in Under 1 Minute ([7687484646027742478](https://www.tiktok.com/@killedblox/video/7687484646027742478)): package marked keep but dropped on review: the code is wrong. It nests a `Touched` connection inside PlayerAdded > CharacterAdded (a new, never-disconnected connection per player per respawn, so it leaks) and shows `Humanoid.Health = nil`, which errors. The creator replaced it with [[TikTok - killedblox - Fixing the Kill Brick Memory Leak]].

## Related in the vault

- Skill - Scripting (Luau)
- Skill - UI and GUI
- Skill - Data Saving
- Guide - DataStore Save System
- Guide - Leaderstats and Leaderboards
- Script Memory Leaks
- RemoteEvents
- [[@._zgoat Profile]]
- [[@whyitsjohnny Profile]]
- Second Brain Home

## Import notes

- Imported 2026-10-24 from a TikTok package (captions, auto-transcripts, up to 8 keyframes per video). Video files were not imported.
- 5 videos downloaded, no failures, all marked keep by the package scorer. On review 4 held up and 1 was dropped (the original kill brick, wrong code). 4 imported.
- Code was read from the on-screen editor (extra frames pulled from the videos where needed) and checked; issues are listed in each note's Code check section.
- Personal details left out: the Roblox username in the bio and a keyframe showing other users' comments.
