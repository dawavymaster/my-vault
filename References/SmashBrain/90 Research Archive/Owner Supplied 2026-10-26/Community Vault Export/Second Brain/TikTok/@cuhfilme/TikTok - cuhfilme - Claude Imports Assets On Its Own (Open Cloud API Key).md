> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Claude Imports Assets On Its Own (Open Cloud API Key)"
tags: [source/tiktok, lesson/video, art-assets]
creator: "@cuhfilme"
platform: tiktok
url: https://www.tiktok.com/@cuhfilme/video/7691100637794192671
date: 2026-09-29
upload_time_utc: 2026-09-29T23:24:01Z
duration_seconds: 110
views: 132400
likes: 9779
comments: 176
shares: 1366
saves: 5959
music: "оригинальный звук - Frutiger_Aero"
hashtags: ["chatgpt", "claude", "robloxdev"]
video_id: "7691100637794192671"
transcript_language: "en"
---

# Claude Imports Assets On Its Own (Open Cloud API Key)

From [[@cuhfilme Profile]] · [Watch on TikTok](https://www.tiktok.com/@cuhfilme/video/7691100637794192671) · 2026-09-29 · 1:50

**Stats (as reported by TikTok):** 132,400 views · 9,779 likes · 176 comments · 1,366 shares · 5,959 saves

![[cuhfilme-7691100637794192671-cover.jpg|240]]

## Summary

Mostly visual video (the auto-transcript caught only the first and last line over background music). On-screen title: "Claude Opus 5.5 can import ON ITS OWN". He shows his AI-built ocean game in Studio, then walks through creating a Roblox **Open Cloud API key** on the Creator Hub (Credentials / API Extensions page) so the AI assistant can upload and import assets without him clicking through Studio.

## Key points

- Keyframes show the API key form: Name, Description, **Access Permissions** with the `assets` system (read / write operations) and `asset-permissions`, then a **Security** section (IP restriction toggle, expiration).
- The page itself warns to "set the minimum permissions for your application to minimize impact in case your key gets compromised".
- Ends back in Studio with the coding assistant open next to the game, implying the key is handed to the assistant for uploads.
- No exact prompt or config is shown in the frames, so the hand-off details are not documented here.

## Steps for a Roblox dev

1. Create the key on the Creator Hub (Open Cloud API keys) and add only the `assets` read/write operations the uploads need.
2. Turn on IP restriction and set an expiration date if you can. Rotate or delete the key when the project is done.
3. Store the key in an environment variable or secret store, **never** in a script, a note, a screenshot or a git repo.
4. Have the assistant upload one test asset first and check it in the Asset Manager before batch uploads.

> [!warning] Vault Keeper note
> An Open Cloud API key with asset write access can upload content to your account. Treat it like a password: least privilege, expiry, and keep it out of the vault.

## Caption

DM me on IG for questions: cuhfilme #robloxdev #claude #chatgpt

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected._

- `[0:00]` Clod opus 5.5 is genuinely insane at using Bl
- `[1:34]` I hope this video helped you guys.

_(Only two lines were transcribed; the rest of the speech is under background music, so this note relies on the keyframes.)_

## Keyframes

_5 of the 8 package keyframes, resized to 640px. Frames showing a friends list or account names were left out._

**0:06**

![[cuhfilme-7691100637794192671-frame_01_006s.jpg]]

**0:20**

![[cuhfilme-7691100637794192671-frame_02_020s.jpg]]

**0:48**

![[cuhfilme-7691100637794192671-frame_04_048s.jpg]]

**1:01**

![[cuhfilme-7691100637794192671-frame_05_061s.jpg]]

**1:15**

![[cuhfilme-7691100637794192671-frame_06_075s.jpg]]

## Related

- Profile: [[@cuhfilme Profile]]
- [[TikTok - cuhfilme - How to Make a Roblox Game in One Prompt (Setup)]]
- [[TikTok - cuhfilme - Link Claude Code to Roblox Studio (MCP)]]

**In the vault:**

- Open Cloud API Keys
- Open Cloud APIs
- Asset Manager
- Art - Blender to Roblox Export Workflow
- Art - Asset Optimization
- Skill - AI-Assisted Dev
