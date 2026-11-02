> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Instances and a Simple Rain System"
tags: [source/tiktok, lesson/video, guide]
creator: "@whyitsjohnny"
platform: tiktok
url: https://www.tiktok.com/@whyitsjohnny/video/7569007548037156110
date: 2025-11-04
upload_time_utc: 2025-11-04T22:55:25Z
duration_seconds: 152
views: 90100
likes: 6217
comments: 121
shares: 248
saves: 2473
music: "original sound - whyitsjohnny"
hashtags: ["beginnerdeveloper", "robloxdev", "robloxdeveloper", "robloxstudio", "whyitsjohnny"]
video_id: "7569007548037156110"
transcript_language: "en"
---

# Instances and a Simple Rain System

From [[@whyitsjohnny Profile]] · [Watch on TikTok](https://www.tiktok.com/@whyitsjohnny/video/7569007548037156110) · 2025-11-04 · 2:32

**Stats (as reported by TikTok):** 90,100 views · 6,217 likes · 121 comments · 248 shares · 2,473 saves

![[whyitsjohnny-7569007548037156110-cover.jpg|240]]

## Summary

Explains Instances (any object: part, script, sound, model) and builds a beginner rain: a `while true do` loop that creates parts with Instance.new, gives them random positions over an area, parents them to workspace and waits each loop. The creator says the code is inefficient and for learning only.

## Key points

- Instance.new creates any object; it must be parented (e.g. to workspace) to appear.
- Random X/Z positions spread the drops.
- A wait in the loop stops it freezing Studio.

## Steps for a Roblox dev

1. Insert a Script.
2. In a `while true do` loop: Instance.new("Part"), set Size and a random Position, parent to workspace, then `task.wait(0.1)`.
3. Clean up old drops (Debris or Destroy) so the part count doesn't grow forever.

## Caption

How to make a rain system inside of roblox studio, what are Instances in roblox studio. #whyitsjohnny #beginnerdeveloper #robloxstudio #robloxdev #robloxdeveloper

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes (for example "screen guy" = ScreenGui, "roadblock" = Roblox)._

- `[0:00]` Bro, you don't need a million dollar PC to pursue Game Dev?
- `[0:04]` Just start here.
- `[0:05]` Today we'll be making a rain system in your game.
- `[0:08]` But first, we must go over instances.
- `[0:11]` But what is an instance?
- `[0:12]` An instance is any object that exists in the game,
- `[0:16]` like a part, script, sound, or model.
- `[0:19]` Don't understand?
- `[0:20]` I, I'll explain it.
- `[0:20]` Just stay with me.
- `[0:22]` As you will open up Roblox Studio
- `[0:24]` and load into a previously made or new experience.
- `[0:27]` Insert a part into your game.
- `[0:29]` Boom.
- `[0:30]` You just spawned an instance I to your game.
- `[0:33]` Insert a script into your part.
- `[0:36]` Boom.
- `[0:46]` That's an instance. Starting to get it? An instance is any object like a local script, part, effect, tool, anything. And the coolest part is that you can modify it within a script.
- `[0:49]` With that being said, open the script you just created.
- `[0:53]` Now, in order to make a script,
- `[0:55]` copy my code exactly word for word.
- `[0:58]` You want to make a script,
- `[1:00]` you want to make a script.
- `[1:02]` Then type instance.new,
- `[1:04]` then parenthesis.
- `[1:06]` Then, inside of the quotations,
- `[1:16]` select the instance you want to insert into your game.
- `[1:20]` I choose part, since we'll be making a rain.
- `[1:22]` Make sure that you're part-is-a-child of
- `[1:24]` the workspace, or it won't spawn in.
- `[1:27]` Now, we'll be making the rain system now, so if you don't understand something, DM me and I'll get back to you as I'll get back to.
- `[1:35]` Copy this script,
- `[1:37]` and for my more, more experienced devs,
- `[1:39]` this is very inefficient code.
- `[1:41]` This is for learning purposes,
- `[1:43]` so don't fry me.
- `[1:45]` I'll break this down step-by-step.
- `[1:47]` First, I copied the instance creation script
- `[1:49]` into a conditional true.
- `[1:51]` What this does is make the script
- `[1:53]` run while true is true,
- `[1:55]` and true will always be
- `[1:57]` true, so it will run forever.
- `[1:59]` We can modify this later.
- `[2:01]` Next, I made random number
- `[2:03]` variables, which will dictate
- `[2:05]` the parameters of the spawning area of the rain.
- `[2:07]` Lastly, I put a
- `[2:09]` wait function, because if not,
- `[2:12]` all of the code would execute and
- `[2:14]` once and crash my computer.
- `[2:16]` Now, run your game and run the fireworks.
- `[2:18]` Voila, it worked.
- `[2:20]` Pat yourself on the back,
- `[2:22]` you can of course expand on this.
- `[2:24]` Let me know in the comments how yours turned out.
- `[2:26]` Like and favorite to save it for later.
- `[2:28]` And follow me for more life-changing advice.

## Keyframes

**0:09**

![[whyitsjohnny-7569007548037156110-frame_01_009s.jpg]]

**0:28**

![[whyitsjohnny-7569007548037156110-frame_02_028s.jpg]]

**0:47**

![[whyitsjohnny-7569007548037156110-frame_03_047s.jpg]]

**1:06**

![[whyitsjohnny-7569007548037156110-frame_04_066s.jpg]]

**1:25**

![[whyitsjohnny-7569007548037156110-frame_05_085s.jpg]]

**1:44**

![[whyitsjohnny-7569007548037156110-frame_06_104s.jpg]]

**2:03**

![[whyitsjohnny-7569007548037156110-frame_07_123s.jpg]]

**2:22**

![[whyitsjohnny-7569007548037156110-frame_08_142s.jpg]]

## Related

- Profile: [[@whyitsjohnny Profile]]

**In the vault:**

- Instance.new and Parent
- Luau Deprecated wait spawn delay
- Instance Destroy and Cleanup
- Skill - Scripting (Luau)
