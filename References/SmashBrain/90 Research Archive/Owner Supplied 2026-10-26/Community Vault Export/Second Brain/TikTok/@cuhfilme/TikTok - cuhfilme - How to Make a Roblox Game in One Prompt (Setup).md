> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Make a Roblox Game in One Prompt (Setup)"
tags: [source/tiktok, lesson/video, art-assets]
creator: "@cuhfilme"
platform: tiktok
url: https://www.tiktok.com/@cuhfilme/video/7693372146055122206
date: 2026-10-05
upload_time_utc: 2026-10-06T02:13:18Z
duration_seconds: 121
views: 152400
likes: 8758
comments: 172
shares: 1391
saves: 6220
music: "original sound - cuhfilme - cuhfilme"
hashtags: ["chatgpt", "claude", "robloxdev"]
video_id: "7693372146055122206"
transcript_language: "en"
---

# How to Make a Roblox Game in One Prompt (Setup)

From [[@cuhfilme Profile]] · [Watch on TikTok](https://www.tiktok.com/@cuhfilme/video/7693372146055122206) · 2026-10-05 · 2:01

**Stats (as reported by TikTok):** 152,400 views · 8,758 likes · 172 comments · 1,391 shares · 6,220 saves

![[cuhfilme-7693372146055122206-cover.jpg|240]]

## Summary

The setup behind his one-prompt city game: Claude Code (Opus 5.5) or Codex as the agent, Blender for every model, and a Roblox **API key** so the agent can create developer products and game passes, upload their images, and import Blender assets automatically. UI images were generated through Codex via a plugin that lets Claude use his Codex subscription.

## Key points

- Prefers Claude Code ("Opus 5.5 is just so good"); Codex can generate images, and can be used alone if you don't want two subscriptions.
- Models: Blender driven by the agent (no MCP server needed if Blender is installed); Claude Design is an alternative.
- API key = the piece that lets the agent create dev products/game passes, upload images and import assets.
- Keyframes show the Roblox Creator Docs *Create API keys* page.
- His view: a few days of bug testing and it could ship, then run ads and see how it does.

## Steps for a Roblox dev

1. Agent + Blender + Studio MCP + a scoped Open Cloud API key is the whole stack. Set each up separately and test it.
2. Give the API key only the systems it needs (assets; product/pass creation only if you really want the agent doing that), with an expiry.
3. Review every AI-created dev product and game pass before the game is public.
4. Bug test and soft-launch before spending on ads.

> [!warning] Vault Keeper note
> The on-screen plugin that shares a Codex subscription with Claude is unvetted third-party code. Recorded as information only; nothing installed or run.

## Caption

ig: cuhfilme #robloxdev #claude #chatgpt

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected._

- `[0:00]` Alright, so a lot of you guys have been asking me how I was able to make this entire Roblox game with just one prompt using Claude code.
- `[0:05]` This was made using Opus 5.5 as well, if you're wondering.
- `[0:08]` Basically, again, like if we look at all the UI in here, all this, all the images, everything, it was completely made by Claude.
- `[0:14]` All of these, if we go to the dev products, this was made by Claude as well.
- `[0:17]` I didn't even have to make the dev product.
- `[0:19]` Then if we just look at the map here, it just made like this giant map.
- `[0:23]` Obviously, every model made in Blender, everything.
- `[0:25]` I think it looks like pretty good for one prompt.
- `[0:27]` Obviously, I could refine it and make it an actual game if I wanted to, and it probably wouldn't even take that long.
- `[0:32]` See what you did, obviously you want it to use either codecs or Claude.
- `[0:35]` I use Claude code.
- `[0:36]` The thing with codecs is Claude code is definitely better, in my opinion, like Opus 5.5 is just so good.
- `[0:41]` Codecs, you are going to be able to generate images, which you can do with Claude as well if you connect it to your codec subscription.
- `[0:48]` But if you don't want to subscriptions, you could just use codecs.
- `[0:51]` And then obviously you're going to want Blender because Blender is going to be what the Claude code uses or codecs.
- `[0:57]` To make models, you can use like the regular for Claude, it's like Claude design, you can use that as well.
- `[1:02]` I like to just use Blender, like it really doesn't use that much usage, and I think it's really good.
- `[1:05]` And you don't even need to set up an MCP or anything, you can literally just tell it to use Blender and it will do that.
- `[1:10]` Like you don't need to set up an MCP server or anything as long as it's installed on your computer, it'll work.
- `[1:15]` And then obviously the most important, you need an API key.
- `[1:17]` So an API key, what it's going to let you do is it's going to let Claude or codecs automatically create dev products and game passes and upload images for them.
- `[1:25]` And it's going to allow it to automatically import assets and everything that it makes in Blender.
- `[1:30]` That's how I was able to get all these images right here that obviously were generated by codecs,
- `[1:34]` which by the way, I use a plugin that allows Claude to use my codecs subscription to generate images.
- `[1:39]` And it was able to connect the dev products and everything like that to the game.
- `[1:43]` And yeah, it's basically like a fully functioning game.
- `[1:45]` You know, obviously I'd have to do some bug testing if I actually wanted to release this, but it really would not take that long.
- `[1:50]` I think I could get this game out within like a few days probably.
- `[1:53]` And then I could just run ads on it and then see how it does.
- `[1:56]` Yeah, if you guys have any more questions, follow me so you can DM me or join the Discord.
- `[1:59]` It's in my bio and yeah, peace.

## Keyframes

_5 of the 8 package keyframes, resized to 640px. Frames showing a friends list or account names were left out._

**0:07**

![[cuhfilme-7693372146055122206-frame_01_007s.jpg]]

**0:37**

![[cuhfilme-7693372146055122206-frame_03_037s.jpg]]

**0:52**

![[cuhfilme-7693372146055122206-frame_04_052s.jpg]]

**1:23**

![[cuhfilme-7693372146055122206-frame_06_083s.jpg]]

**1:53**

![[cuhfilme-7693372146055122206-frame_08_113s.jpg]]

## Related

- Profile: [[@cuhfilme Profile]]
- [[TikTok - cuhfilme - Claude Imports Assets On Its Own (Open Cloud API Key)]]
- [[TikTok - cuhfilme - Connect Claude to Blender and Make Good Models]]

**In the vault:**

- Open Cloud API Keys
- Roblox Assistant and Studio MCP
- Art - Blender to Roblox Export Workflow
- Art - Icons Thumbnails and Logos
- Skill - AI-Assisted Dev
- Guide - Game Passes and Developer Products Shop
- Sponsored Ads
