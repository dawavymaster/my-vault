> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Train Claude to Make Good UI"
tags: [source/tiktok, lesson/video, art-assets]
creator: "@cuhfilme"
platform: tiktok
url: https://www.tiktok.com/@cuhfilme/video/7691488330835332383
date: 2026-09-30
upload_time_utc: 2026-10-01T00:23:11Z
duration_seconds: 150
views: 152900
likes: 12900
comments: 179
shares: 2368
saves: 8586
music: "original sound - cuhfilme - cuhfilme"
hashtags: ["chatgpt", "claude", "robloxdev"]
video_id: "7691488330835332383"
transcript_language: "en"
---

# Train Claude to Make Good UI

From [[@cuhfilme Profile]] · [Watch on TikTok](https://www.tiktok.com/@cuhfilme/video/7691488330835332383) · 2026-09-30 · 2:30

**Stats (as reported by TikTok):** 152,900 views · 12,900 likes · 179 comments · 2,368 shares · 8,586 saves

![[cuhfilme-7691488330835332383-cover.jpg|240]]

## Summary

How he gets Claude to produce decent Roblox UI: give it good references first. Play a popular game in your genre (he uses Steal an Egg-style stud-textured UI), screenshot its shop/HUD, or better, build one screen yourself so the AI can inspect the real ScreenGui objects. Then insist on **Scale, never Offset** for Position/Size, and check every screen in Studio's device simulation.

## Key points

- Untrained, Claude's UI is "really not that intuitive"; it needs examples of good UI that already exists.
- Reference route: screenshots of a top game's shop icons and panels (clean stud-texture style).
- Better route: hand-build one ScreenGui yourself so the AI copies the structure, not just the look.
- Rule to give the AI: UI elements must use the **Scale** part of UDim2 for Position and Size, never Offset, or layouts break across devices.
- He demos device simulation (iPad vs iPhone 7): Scale-based buttons stay in place; Offset ones grow and drift.
- When the AI messes up, tell it exactly what's wrong and iterate. Once results are good, have it save the rules to an Obsidian vault (see the next video).

## Steps for a Roblox dev

1. Collect 5-10 screenshots of UI from successful games in your genre (for reference only, don't copy their art).
2. Build one panel yourself (shop or HUD) and point the AI at it as the template.
3. Add a hard rule to your AI prompt/notes: Scale-only Position and Size, plus `UIAspectRatioConstraint` / `UISizeConstraint` where shapes must hold.
4. Test each screen with the Device Emulator on phone, tablet and desktop before accepting it.
5. Save the final look rules (colours, stroke sizes, button shapes) into your vault so the AI reuses them.

## Caption

DM me on IG for questions: cuhfilme #robloxdev #claude #chatgpt

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected._

- `[0:00]` Claude sucks at making UI for Roblox games unless you know how to do it correctly.
- `[0:04]` So in this video, I'm just going to show you guys how to basically train your Claude to make good UI for your Roblox game.
- `[0:09]` Like if you're looking in here, all this, I mean Claude just made all of it.
- `[0:12]` Obviously it's not like perfectly refined yet, but I mean, it's pretty good.
- `[0:16]` Like it's a lot better than what you'd get if you just asked Claude to make a UI before you trained it at least.
- `[0:21]` But yeah, so how you get, you know, like good looking UI like this.
- `[0:24]` Again, like I didn't make any of this. It was all made by Claude.
- `[0:27]` Basically you need to train your Claude on good UI that already exists because Claude isn't going to automatically know like what is a good UI for your Roblox game.
- `[0:35]` And so it's going to end up generating something that's like really not that intuitive at all.
- `[0:39]` So what you're going to want to do is you're going to want to load into like whatever popular Roblox game there is right now that's somewhat similar to your game.
- `[0:45]` It's like obviously SteelNeg is the most popular game on the platform right now.
- `[0:48]` So yeah, once we're in this game, you know, you can just check out the UI that they use and you'll notice that they use like this stud texture for a lot of their UI.
- `[0:57]` And obviously they're not the first game to do that, but it works like this is the most popular game.
- `[1:01]` So obviously it works and you know, all the shop icons and all that, like everything's just really clean.
- `[1:05]` So what you can do is you could just like take screenshots of all this and give it to Claude or chat, GBT or whatever.
- `[1:12]` But what I would recommend you do is to make your own UI.
- `[1:15]` It's really not difficult.
- `[1:16]` You kind of just have to, you know, learn how to use screen GUIs and all that because then, you know,
- `[1:20]` you could actually show it to Claude and then it'll actually see how you did it.
- `[1:22]` And so you'll know how to do it, but you could also just like take screenshots and tell it to do it and it'll probably be fine.
- `[1:27]` Yeah, once you do that, hopefully it'll start making a lot better UI.
- `[1:30]` And obviously, if it messes up or anything, you can just tell it what it did wrong and then it will kind of just correct it until it finally gets it right.
- `[1:37]` So another important thing that you need to make sure you do is for all your UI, like tell Claude to do this,
- `[1:42]` you need to make sure in like the scale here, under position and size, you want to make sure it's always changing the scale, never the offset for UI elements.
- `[1:52]` Because, basically, if it uses
- `[1:54]` offset, then it's going to look different on different devices.
- `[1:57]` Like if you go here and if you click device simulation, like here I am on an iPad and everything looks the same.
- `[2:03]` If I change it to a like an iPhone seven, like every button is still where it's supposed to be.
- `[2:08]` But if you use offset, everything is just going to be all over the place.
- `[2:11]` Like this button is going to be way bigger than it should be.
- `[2:13]` And it's going to be down here.
- `[2:15]` And yeah, once you start to get like actual good results and, you know, like the UI is looking good,
- `[2:19]` definitely tell Claude to save all that information into an obsidian vault.
- `[2:23]` If you don't know what that is, I'm probably going to make my next video after this one about that.
- `[2:27]` See, I make sure you follow so you don't miss that.
- `[2:28]` And yeah, that's about it for this video.

## Keyframes

_5 of the 8 package keyframes, resized to 640px. Frames showing a friends list or account names were left out._

**0:09**

![[cuhfilme-7691488330835332383-frame_01_009s.jpg]]

**0:46**

![[cuhfilme-7691488330835332383-frame_03_046s.jpg]]

**1:05**

![[cuhfilme-7691488330835332383-frame_04_065s.jpg]]

**1:24**

![[cuhfilme-7691488330835332383-frame_05_084s.jpg]]

**2:01**

![[cuhfilme-7691488330835332383-frame_07_121s.jpg]]

## Related

- Profile: [[@cuhfilme Profile]]
- [[TikTok - cuhfilme - Set Up an Obsidian Vault for Claude]]

**In the vault:**

- Art - UI and GUI Design
- Skill - UI and GUI
- UDim2 Scale vs Offset
- Device Emulator
- UIAspectRatioConstraint
- a_stud_ui_kit_themes
- [[TikTok - lihfolk - Shop GUI Tutorial with AI Polish]]
