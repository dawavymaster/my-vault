> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Claude Code Roblox Workflow (Rojo)"
tags: [source/tiktok, type/technique]
creator: "@andythropic"
platform: tiktok
url: https://www.tiktok.com/@andythropic/video/7638783229322939679
date: 2026-05-11
upload_time_utc: 2026-05-11T23:40:37Z
duration_seconds: 154
views: 378800
likes: 18200
comments: 245
shares: 1712
saves: 8879
music: "sonido original - ROSSI"
hashtags: ["claudecode", "robloxdev", "robloxdeveloper", "robloxstudio", "vibecoding"]
video_id: "7638783229322939679"
transcript_language: "en"
quality_score: 9.2
stale_risk: false
---

# Claude Code Roblox Workflow (Rojo)

From [[@andythropic Profile]] · [Watch on TikTok](https://www.tiktok.com/@andythropic/video/7638783229322939679) · 2026-05-11 · 2:34

**Stats (as reported by TikTok):** 378,800 views · 18,200 likes · 245 comments · 1,712 shares · 8,879 saves

![[andythropic-7638783229322939679-cover.jpg|240]]

## Summary

His actual setup for building a Roblox game with an AI coding agent over about 3 months: sync Studio to an external editor with **Rojo**, open the project in VS Code (or Cursor), run **Claude Code** (or Codex / Gemini) in the terminal, and give it small, specific tasks that name where each script belongs. When something breaks, paste the error back with what you clicked and what you expected.

## Key points

- Not a one-shot: about 3 months of debugging, testing and building system by system on the Claude Pro plan (his claim).
- Setup: **Rojo** lets you code a Roblox Studio project from any IDE such as VS Code or Cursor. He doesn't show the setup.
- Run the agent in the project folder's terminal: Claude Code, but Codex or Gemini CLI work too.
- Prompt small and specific (e.g. one UI element or one system), not "make me a UI system".
- Why: Roblox splits code across client scripts, server scripts, RemoteEvents, ReplicatedStorage, StarterGui and ServerScriptService, and the agent has to put each piece in the right place.
- Loop: describe what you want → agent writes a first version → test in Studio → on error, paste the error plus what you did and what should happen → repeat.
- Treat it as a fast coding partner: you still need to understand the code well enough to test, guide and debug it.
- Beginners: start with one button, one UI, one system at a time.

## Steps for a Roblox dev

1. Install Rojo and create a project so your scripts live as files (see Repo - Rojo and Skill - Tooling (Rojo, CI, Testing)).
2. Open the project in VS Code or Cursor, start `rojo serve`, and connect the Rojo plugin in Studio.
3. Start your AI agent (Claude Code, Codex, Gemini CLI) in the project terminal.
4. Write one small task per prompt and say where code goes, e.g. "server Script in ServerScriptService that grants 10 coins on touch, RemoteEvent in ReplicatedStorage, LocalScript in StarterGui updates the coin label".
5. Playtest in Studio. If it breaks, paste the Output error plus what you clicked and what you expected.
6. Read the diff before accepting it. Keep the server authoritative for currency and purchases.

> [!warning] Vault Keeper note
> Promo: the caption and video plug his free "Agentic Coding for Beginners" GitHub repo, linked from his personal site, with "follow the GitHub and Star". Not vetted and not linked here. The site address is left out because it contains his real name.

## Caption

how I used claude code to vibe code a roblox game not a one shot thing, literally took 3 months of prompting w claude pro lol free agentic coding repo linked on my site (follow the GitHub and Star 😛😛) #robloxdev #vibecoding #claudecode #robloxdeveloper #robloxstudio

## Transcript

_Re-transcribed from the audio (faster-whisper small, no VAD, merged with the package transcript), so expect mistakes. Gaps in the timestamps are spans where background music drowned the speech or there was none. Obvious mishearings were corrected (e.g. "Roho" → Rojo, "cloud code" → Claude Code)._

- `[0:00]` I've been using this game, using Claude Code, and when I say vibe coded typed out make me
- `[0:05]` a a Roblox game, and it magically appeared.
- `[0:08]` For this game, it took me about three months of debugging, testing, breaking things, fixing
- `[0:12]` things things and slowly building system by system.
- `[0:15]` But also disclaimer, I'm not making Roblox games anymore because of a certain agreement
- `[0:20]` that I have with the company that I'm going to be interning at for this summer.
- `[0:23]` I'm just showing you how I used to do it because a lot of people from my last
- `[0:27]` video asked me how I was the AI for my development.
- `[0:30]` Rojo basically lets you set up so that you can code in Roblox Studio via any IDE like
- `[0:35]` VS Code or Cursor.
- `[0:37]` I'm not going to show you how I set it up, but it's really easy and there's a lot of
- `[0:41]` great tutorials like here or here.
- `[0:43]` And once I set up Rojo, you can open up your project inside of VS Code, go in the terminal
- `[0:47]` and run Claude Code, but it can be Codex, it can be Gemini, whatever you want.
- `[0:50]` And from there, I didn't ask it to build the whole, whole game game at once.
- `[0:54]` That's probably the
- `[0:57]` a small specific task, like for example, you could say something like, like this.
- `[1:00]` And that kind of prompt works a lot better than
- `[1:02]` just saying, make me a UI system.
- `[1:04]` Because Roblox has client scripts, server scripts, remote events, replicated storage,
- `[1:09]` starter GUI, server script service, and all things have to be in the right place.
- `[1:14]` So my workflow is basically, I would tell Claude what I wanted, I
- `[1:18]` I would write a first version, I would test it in Roblox and then on the occasion
- `[1:21]` that it would break, I would copy the error and put it back into Claude, explain
- `[1:25]` what I clicked or what happened that caused that error and tell it what to fix and what
- `[1:28]` to do right.
- `[1:36]` (approx. time) It's more like having an AI coding partner that can write code faster than you, but you
- `[1:38]` still need to understand what's going on enough to test it, guide it, and debug it.
- `[1:44]` Again, like I said, you don't have to use Claude Code.
- `[1:46]` You can use codex, you can use Gemini, cursor.
- `[1:50]` I just use Claude Code personally, but if you're a beginner, my biggest advice is to
- `[1:54]` not make the game all in one huge prompt.
- `[1:55]` one huge prompt, start small, start with one button, one UI, one system at
- `[2:02]` by piece.
- `[2:03]` If you want to learn more about this style of coding, I made a free
- `[2:05]` free GitHub repo called Agentic Coding for Beginners.
- `[2:09]` I'm not selling a course or anything, it's just a free resource page explaining how
- `[2:25]` made a roblox game using Claude Code drop a follow if I should do more content
- `[2:29]` like this because I'm not sure if this is helpful for you guys or not

## Keyframes

**0:09**

![[andythropic-7638783229322939679-frame_01_009s.jpg]]

**0:28**

![[andythropic-7638783229322939679-frame_02_028s.jpg]]

**0:48**

![[andythropic-7638783229322939679-frame_03_048s.jpg]]

**1:07**

![[andythropic-7638783229322939679-frame_04_067s.jpg]]

**1:26**

![[andythropic-7638783229322939679-frame_05_086s.jpg]]

**1:45**

![[andythropic-7638783229322939679-frame_06_105s.jpg]]

**2:05**

![[andythropic-7638783229322939679-frame_07_125s.jpg]]

**2:24**

![[andythropic-7638783229322939679-frame_08_144s.jpg]]

## Related

- Profile: [[@andythropic Profile]]
- Hub: [[TikTok Creators]]
- [[TikTok - andythropic - Claude Tips Dont One-Shot the Game]]
- [[TikTok - andythropic - Sponsored Ads Budget to Front Page]]

**In the vault:**

- Skill - AI-Assisted Dev
- Skill - Tooling (Rojo, CI, Testing)
- Repo - Rojo
- [[TikTok - lihfolk - Optimize Claude for Roblox Studio Pt1]]
- [[TikTok - lihfolk - Claude Opus Roblox Studio Cheat Sheet]]
- [[TikTok - lihfolk - Roll A Blade Devlog Pt1 (AI Workflow)]]
- [[TikTok - cuhfilme - Link Claude Code to Roblox Studio (MCP)]]
