> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Claude Tips: Don't One-Shot the Game"
tags: [source/tiktok, type/technique]
creator: "@andythropic"
platform: tiktok
url: https://www.tiktok.com/@andythropic/video/7632072838253530398
date: 2026-04-23
upload_time_utc: 2026-04-23T21:40:44Z
duration_seconds: 117
views: 451900
likes: 30500
comments: 319
shares: 4769
saves: 14676
music: "sonido original - ROSSI"
hashtags: ["claudecode", "robloxdev", "robloxdeveloper", "robloxstudio", "vibecoding"]
video_id: "7632072838253530398"
transcript_language: "en"
quality_score: 13.5
stale_risk: true
---

# Claude Tips: Don't One-Shot the Game

From [[@andythropic Profile]] · [Watch on TikTok](https://www.tiktok.com/@andythropic/video/7632072838253530398) · 2026-04-23 · 1:57

**Stats (as reported by TikTok):** 451,900 views · 30,500 likes · 319 comments · 4,769 shares · 14,676 saves

![[andythropic-7632072838253530398-cover.jpg|240]]

## Summary

Answering "which Claude model do you use for Roblox and any tips?": he drops Claude Code to an older Opus model to stretch his usage limits, plans each system before prompting (what it does, where it goes, how the player interacts, code structure), and builds one system at a time (currency, UI, shop) with a build → test → fix loop instead of asking for the whole game.

## Key points

- Model choice: he has newer Opus versions but downgrades to Opus 4.5 in Claude Code to get more usage out of his plan (his choice, model names as he says them).
- Even with Claude writing the code it was constant debugging, planning and reprompting on the Pro plan.
- Tip 1: plan before you prompt. Say what the system should do, where it goes, how the player interacts with it and the code structure you want. He shows one of his prompts on screen (not legible in the keyframes).
- Tip 2: don't one-shot the whole game. Whole-game prompts give messy code, systems that don't connect, and bugs you can't locate.
- Go piece by piece: one system (currency, UI, shop...) at a time. Build it, test it, fix it until done.
- Sometimes the code works but feels bad in game, or needs a different structure for future features. Describing exactly what's wrong and what to change is the core skill.

## Steps for a Roblox dev

1. List your game's systems (currency, data saving, UI, shop, etc.) and pick one.
2. Write a short spec: purpose, location (server/client, which service), player interaction, and how future features will plug in.
3. Prompt for that one system only, then playtest it in Studio.
4. Report issues precisely (what you did, what happened, what should happen) until the system feels right, then move to the next one.
5. If you hit usage limits, try a cheaper or smaller model for routine edits.

## Caption

i made this roblox game with claude scripting, but it was not just one prompt and magically done. it was a ton of testing, debugging, reprompting, and slowly getting each system how i wanted it #robloxdev #vibecoding #claudecode #robloxdeveloper #robloxstudio

## Transcript

_Re-transcribed from the audio (faster-whisper small, no VAD, merged with the package transcript), so expect mistakes. Gaps in the timestamps are spans where background music drowned the speech or there was none. Obvious mishearings were corrected (e.g. "Roho" → Rojo, "cloud code" → Claude Code)._

- `[0:00]` I've I've, I've coded
- `[0:07]` this Roblox game, using only Claude, so someone asked me what Claude model do I use for my Roblox development, and do I have any specific tips?
- `[0:09]` For me personally, even though I have access to opus 4.6 and 4.7,
- `[0:12]` on Claude Code, you can downgrade to opus 4.5 and is what I do to get more usage out of my prompts.
- `[0:18]` Because when you're making a game like this, it's not something that can be one-shotted,
- `[0:22]` and that AI can do perfectly the first time, even though Claude scripted the game,
- `[0:26]` the normal pro plan, it was still a constant debugging planning and
- `[0:31]` prompting until
- `[0:55]` you want the system to do where it should go how the player interacts with it and what
- `[0:56]` how the player interacts with it and what kind of structure you want. For example,
- `[1:01]` here's one of my prompts that I use for one of my games. The second-biggest tip I
- `[1:06]` can give is, do not try to one-shot the a the whole game. That's probably where a lot
- `[1:10]` of people mess up the most. If you ask it for a whole game at once, the code
- `[1:14]` gets really messy fast, the systems don't connect well, and when something
- `[1:18]` breaks, you don't even know where it messed up. It's way better to go piece
- `[1:21]` by piece, for example. Do one system at a time, whether, it's currency, UI, shop,
- `[1:27]` systems, whatever your game needs. Build one, test it, fix it, until it's done. Sometimes
- `[1:33]` the logic works. Sometimes the code works, but it feels bad in-game. Sometimes you want
- `[1:38]` the code structure differently for future features. And that's why prompting matters
- `[1:42]` so much. The better you are at describing what's wrong and what you want changed, then the
- `[1:47]` the better results you're going to get. I hope this was helpful, if

## Keyframes

**0:07**

![[andythropic-7632072838253530398-frame_01_007s.jpg]]

**0:21**

![[andythropic-7632072838253530398-frame_02_021s.jpg]]

**0:36**

![[andythropic-7632072838253530398-frame_03_036s.jpg]]

**0:51**

![[andythropic-7632072838253530398-frame_04_051s.jpg]]

**1:05**

![[andythropic-7632072838253530398-frame_05_065s.jpg]]

**1:20**

![[andythropic-7632072838253530398-frame_06_080s.jpg]]

**1:35**

![[andythropic-7632072838253530398-frame_07_095s.jpg]]

**1:49**

![[andythropic-7632072838253530398-frame_08_109s.jpg]]

## Related

- Profile: [[@andythropic Profile]]
- Hub: [[TikTok Creators]]
- [[TikTok - andythropic - Claude Code Roblox Workflow (Rojo)]]
- [[TikTok - andythropic - Sponsored Ads Budget to Front Page]]

**In the vault:**

- Skill - AI-Assisted Dev
- [[TikTok - lihfolk - Optimize Claude for Roblox Studio Pt1]]
- [[TikTok - lihfolk - Claude Opus Roblox Studio Cheat Sheet]]
- [[TikTok - lihfolk - Stop Overusing Claude Cutscenes]]
- [[TikTok - lihfolk - Roll A Blade Devlog Pt1 (AI Workflow)]]
- [[TikTok - cuhfilme - Link Claude Code to Roblox Studio (MCP)]]
