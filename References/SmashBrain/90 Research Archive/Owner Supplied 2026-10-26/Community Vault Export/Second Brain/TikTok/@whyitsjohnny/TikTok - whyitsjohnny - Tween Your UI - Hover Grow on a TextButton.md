> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Tween Your UI - Hover Grow on a TextButton"
tags: [source/tiktok, lesson/video, guide]
creator: "@whyitsjohnny"
platform: tiktok
url: https://www.tiktok.com/@whyitsjohnny/video/7617977611037297933
date: 2026-03-16
upload_time_utc: 2026-03-16T22:04:03Z
duration_seconds: 82
views: 36900
likes: 2006
comments: 58
shares: 135
saves: 1010
music: "original sound - whyitsjohnny"
hashtags: ["beginnerdeveloper", "robloxdev", "robloxdeveloper", "robloxstudio", "whyitsjohnny"]
video_id: "7617977611037297933"
transcript_language: "en"
---

# Tween Your UI - Hover Grow on a TextButton

From [[@whyitsjohnny Profile]] · [Watch on TikTok](https://www.tiktok.com/@whyitsjohnny/video/7617977611037297933) · 2026-03-16 · 1:22

**Stats (as reported by TikTok):** 36,900 views · 2,006 likes · 58 comments · 135 shares · 1,010 saves

![[whyitsjohnny-7617977611037297933-cover.jpg|240]]

## Summary

Beginner TweenService tutorial: insert a TextButton in a ScreenGui with a LocalScript inside, tween the button bigger on MouseEnter and back on MouseLeave, and remember to call :Play() on the tween. Code is shown on screen.

## Key points

- A tween smoothly changes a property from one value to another over time.
- Use a LocalScript for UI.
- Create the tween with TweenService:Create, then call :Play().

## Steps for a Roblox dev

1. StarterGui > ScreenGui > TextButton, then a LocalScript inside the button.
2. Get TweenService and make a TweenInfo.
3. On MouseEnter, tween Size up; on MouseLeave, tween it back.
4. Call :Play() on each tween.

## Caption

How to improve and tweej your Roblox Studio Ui for Begineers in roblox studio. Tutorial. #robloxstudio #beginnerdeveloper #robloxdeveloper #robloxdev #whyitsjohnny

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes (for example "screen guy" = ScreenGui, "roadblock" = Roblox)._

- `[0:00]` GUI looks bad.
- `[0:01]` Not because it's looks are bad,
- `[0:03]` you're just not animating it.
- `[0:06]` Today I'm gonna show you how to tween your UI in Roblox.
- `[0:09]` Follow so you see me again and let's go.
- `[0:12]` First, what is a tween?
- `[0:14]` A tween is a smooth animation
- `[0:16]` that automatically changes a property
- `[0:18]` from one value to another over time.
- `[0:21]` Confused?
- `[0:22]` I'll show you, just stay with me.
- `[0:25]` Now that we know that, let's start.
- `[0:27]` To betten, insert a text button inside a screen guy.
- `[0:31]` Now insert a local script inside the button.
- `[0:34]` At the top of the script, type this.
- `[0:36]` Now when the mouse enters the button, it smoothly grows.
- `[0:40]` Let's add the reverse animation.
- `[0:42]` To break it down simply,
- `[0:44]` this just restores the button to its original form
- `[0:47]` after the mouse leaves the area.
- `[0:49]` And now when the mouse leaves, the button shrinks back.
- `[0:52]` Don't forget to put play at the end of the tween
- `[0:54]` or else it just won't play.
- `[0:56]` And just like that, your UI instantly
- `[0:58]` feels more professional.
- `[1:00]` Here's my code and UI structure side by side.
- `[1:03]` My code is very beginner friendly
- `[1:05]` and not too advanced for comprehension.
- `[1:08]` So for my pros, cut me some slack today.
- `[1:11]` I'm pushing for 10,000, so if this helped, drop a follow.
- `[1:15]` Save this for later, DM me any questions.
- `[1:18]` They're always open.
- `[1:19]` And follow for more Roblox scripting tips.

## Keyframes

**0:05**

![[whyitsjohnny-7617977611037297933-frame_01_005s.jpg]]

**0:15**

![[whyitsjohnny-7617977611037297933-frame_02_015s.jpg]]

**0:25**

![[whyitsjohnny-7617977611037297933-frame_03_025s.jpg]]

**0:35**

![[whyitsjohnny-7617977611037297933-frame_04_035s.jpg]]

**0:46**

![[whyitsjohnny-7617977611037297933-frame_05_046s.jpg]]

**0:56**

![[whyitsjohnny-7617977611037297933-frame_06_056s.jpg]]

**1:06**

![[whyitsjohnny-7617977611037297933-frame_07_066s.jpg]]

**1:16**

![[whyitsjohnny-7617977611037297933-frame_08_076s.jpg]]

## Related

- Profile: [[@whyitsjohnny Profile]]

**In the vault:**

- TweenService
- TextLabel and TextButton
- ScreenGuis
- Script vs LocalScript vs ModuleScript
- Skill - UI and GUI
