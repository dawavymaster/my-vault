> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "3 No-Script Optimization Tricks"
tags: [source/tiktok, lesson/video, guide]
creator: "@whyitsjohnny"
platform: tiktok
url: https://www.tiktok.com/@whyitsjohnny/video/7689967835489062158
date: 2026-09-26
upload_time_utc: 2026-09-26T22:03:11Z
duration_seconds: 44
views: 24100
likes: 1385
comments: 32
shares: 140
saves: 1043
music: "Gymnopedie No.1 [Piano famous song](204824) - Kamimura Mahiro"
hashtags: ["beginnerdeveloper", "gamedev", "robloxdeveloper", "robloxstudio", "whyitsjohnny"]
video_id: "7689967835489062158"
transcript_language: "en"
---

# 3 No-Script Optimization Tricks

From [[@whyitsjohnny Profile]] · [Watch on TikTok](https://www.tiktok.com/@whyitsjohnny/video/7689967835489062158) · 2026-09-26 · 0:44

**Stats (as reported by TikTok):** 24,100 views · 1,385 likes · 32 comments · 140 shares · 1,043 saves

![[whyitsjohnny-7689967835489062158-cover.jpg|240]]

## Summary

Three performance fixes that need no scripting: turn on StreamingEnabled so only nearby parts load, use collision groups or turn off collisions on small clutter parts, and anchor parts that don't need to move so physics skips them.

## Key points

- StreamingEnabled loads objects within a radius of the player instead of the whole map.
- Clutter parts don't need collisions; turn CanCollide off or put them in a non-colliding collision group.
- Unanchored parts cost physics time; anchor static geometry.

## Steps for a Roblox dev

1. Workspace > Properties: turn on StreamingEnabled and test that nothing a player needs streams out.
2. Select decorative clutter and turn off CanCollide (or set up a collision group in the Collision Groups editor).
3. Select all static map parts and tick Anchored.
4. Compare FPS / MicroProfiler before and after.

## Caption

How to optimize your roblox game in 2026 Roblox studio for Roblox studio developers/beginner developers in roblox studio 2026. How to optimize your roblox game/ future roblox game in 2026 roblox studio | #whyitsjohnny #robloxdeveloper #robloxstudio #beginnerdeveloper #gamedev

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes (for example "screen guy" = ScreenGui, "roadblock" = Roblox)._

- `[0:01]` If your Roblox game is laggy-ash, you are optimizing wrong.
- `[0:06]` Here are three optimization tricks that professional devs use that don't require any scripting.
- `[0:11]` First, turn on Streaming Enabled.
- `[0:13]` Instead of loading the entire map all at once,
- `[0:16]` this tool only loads objects within a certain radius of the player.
- `[0:21]` Next, use Collision Groups.
- `[0:23]` If your map is full of tiny clutter parts,
- `[0:25]` just turn off their collisions to save performance.
- `[0:28]` And finally, make sure that your parts are anchored.
- `[0:31]` The physics engine will spend resources calculating them,
- `[0:34]` which is a big no-no for high-quality games.
- `[0:37]` Look at our smooth FPS.
- `[0:39]` If you like the tips, make sure to follow to see me again and why it's Johnny out.

## Keyframes

**0:02**

![[whyitsjohnny-7689967835489062158-frame_01_002s.jpg]]

**0:08**

![[whyitsjohnny-7689967835489062158-frame_02_008s.jpg]]

**0:13**

![[whyitsjohnny-7689967835489062158-frame_03_013s.jpg]]

**0:19**

![[whyitsjohnny-7689967835489062158-frame_04_019s.jpg]]

**0:24**

![[whyitsjohnny-7689967835489062158-frame_05_024s.jpg]]

**0:30**

![[whyitsjohnny-7689967835489062158-frame_06_030s.jpg]]

**0:35**

![[whyitsjohnny-7689967835489062158-frame_07_035s.jpg]]

**0:41**

![[whyitsjohnny-7689967835489062158-frame_08_041s.jpg]]

## Related

- Profile: [[@whyitsjohnny Profile]]

**In the vault:**

- StreamingEnabled
- Streaming Radius Settings
- Collision Groups
- Anchored Property
- Skill - Performance
- Performance and Optimization
- MicroProfiler
