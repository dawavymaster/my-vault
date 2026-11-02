> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Connect Claude to Blender and Make Good Models"
tags: [source/tiktok, lesson/video, art-assets]
creator: "@cuhfilme"
platform: tiktok
url: https://www.tiktok.com/@cuhfilme/video/7692972841637055774
date: 2026-10-04
upload_time_utc: 2026-10-05T00:23:53Z
duration_seconds: 96
views: 64600
likes: 4262
comments: 125
shares: 937
saves: 2569
music: "original sound - cuhfilme - cuhfilme"
hashtags: ["chatgpt", "claude", "robloxdev"]
video_id: "7692972841637055774"
transcript_language: "en"
---

# Connect Claude to Blender and Make Good Models

From [[@cuhfilme Profile]] · [Watch on TikTok](https://www.tiktok.com/@cuhfilme/video/7692972841637055774) · 2026-10-04 · 1:36

**Stats (as reported by TikTok):** 64,600 views · 4,262 likes · 125 comments · 937 shares · 2,569 saves

![[cuhfilme-7692972841637055774-cover.jpg|240]]

## Summary

Shows a sci-fi orrery cutscene he says Claude Opus 5.5 modelled, textured and animated in Blender from one short prompt (about 30 minutes), then played in Roblox Studio. His method for better models: give the AI screenshots of a popular game's style, have it recreate them, and use sub-agents to grade the result against the photo until it matches.

## Key points

- Prompt was only "make something cool and make it a cutscene".
- Bad AI models usually mean missing references or weak prompts.
- Reference loop: screenshot a model you like in a popular game → ask the AI to recreate it and learn the style → sub-agents score the match → repeat.
- Setup claim: install the latest Blender (also on Steam) and use Claude Code or Codex. They drive Blender through command-line/bash, so **no MCP is required**.
- Keyframes show a bright stud-style simulator map as the style reference, plus the Blender download page.

## Steps for a Roblox dev

1. Pick 1-3 reference shots per model and state the target style (stud, low-poly, realistic).
2. Ask for a grading pass against the reference (silhouette, proportions, colour palette) and iterate.
3. Export with the settings in Art - Blender to Roblox Export Workflow and check triangle count and texture size before import.
4. Use references for style only. Don't rip or copy another game's meshes or textures.

> [!warning] Vault Keeper note
> Letting an AI run Blender from the shell means it can run any Python inside Blender. Only do this on a project folder you have backed up, and review scripts before running add-ons.

## Caption

ig: cuhfilme #robloxdev #claude #chatgpt

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected._

- `[0:00]` This cutscene that you guys are watching right now
- `[0:01]` was made completely by Claude Opus 5.5.
- `[0:04]` And it only took like 30 minutes, I believe.
- `[0:06]` But yeah, I mean, this is just insane.
- `[0:08]` Like this is all running in Roblox Studio as well.
- `[0:10]` Like you can literally see this is in Roblox Studio.
- `[0:12]` It has like the Roblox UI right here.
- `[0:14]` Yeah, all this, it was just completely made by Claude.
- `[0:17]` I mean, just look at like the amount of detail
- `[0:19]` it put into this.
- `[0:20]` This was made using Blender as well, by the way.
- `[0:22]` Claude used Blender to make it.
- `[0:23]` As you can see, model textured animated in Blender.
- `[0:26]` One prompt to make that.
- `[0:27]` And yeah, it's in Roblox.
- `[0:29]` So this is basically just proof that Opus 5.5 is capable
- `[0:32]` of making really good models for your Roblox game.
- `[0:34]` And if you aren't getting good results,
- `[0:36]` you're probably just not giving it the right references
- `[0:38]` or using the right prompts.
- `[0:39]` Cause for the prompt for this one,
- `[0:40]` I literally just told it to make something cool
- `[0:43]` and make it a cutscene.
- `[0:43]` That's all I told it to do.
- `[0:45]` So anyways, to get your Claude to make good looking models,
- `[0:47]` you wanna hop into a popular Roblox game
- `[0:49]` where you like their style of models
- `[0:51]` and you just take a screenshot of whatever you want.
- `[0:54]` So you could like screenshot this, give it to Claude.
- `[0:57]` And then you could tell Claude to try to recreate it
- `[0:59]` and learn like the style of how it was made in
- `[1:01]` as best as it can.
- `[1:02]` And then what you could tell it to do
- `[1:03]` is to deploy sub agents to grade how well the model is
- `[1:06]` compared to the photo you gave it.
- `[1:08]` And then it'll just keep improving the model
- `[1:10]` until it's like almost the exact same.
- `[1:12]` And yeah, now it knows exactly how to model
- `[1:13]` and you know, this sort of game design.
- `[1:15]` And then if you wanna know
- `[1:16]` how to actually connect Claude to Blender,
- `[1:18]` it's really simple.
- `[1:19]` All you need to do is just download Blender.
- `[1:20]` You can also get it on Steam.
- `[1:21]` Yeah, make sure it's the most recent version.
- `[1:23]` And then make sure you're using Claude code as well
- `[1:25]` or Codex and it'll use Blender with bash commands.
- `[1:27]` So you don't even need to get an MCP.
- `[1:29]` Like it can just automatically start using Blender.
- `[1:31]` So yeah, if you guys have any questions,
- `[1:32]` follow me so you can DM me
- `[1:34]` or join my Discord to my bio and peace.

## Keyframes

_5 of the 8 package keyframes, resized to 640px. Frames showing a friends list or account names were left out._

**0:06**

![[cuhfilme-7692972841637055774-frame_01_006s.jpg]]

**0:30**

![[cuhfilme-7692972841637055774-frame_03_030s.jpg]]

**0:42**

![[cuhfilme-7692972841637055774-frame_04_042s.jpg]]

**0:54**

![[cuhfilme-7692972841637055774-frame_05_054s.jpg]]

**1:18**

![[cuhfilme-7692972841637055774-frame_07_078s.jpg]]

## Related

- Profile: [[@cuhfilme Profile]]
- [[TikTok - cuhfilme - Set Up an Obsidian Vault for Claude]]
- [[TikTok - cuhfilme - How to Make a Roblox Game in One Prompt (Setup)]]

**In the vault:**

- Art - Blender to Roblox Export Workflow
- Art - UV Unwrapping and PBR Texturing
- Skill - Blender and Model Making
- Importing 3D Models from Blender
- [[TikTok - lihfolk - AI Model Generation with Animations and VFX]]
- Extras - Cutscenes Camera
