> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Optimize Claude for Roblox Studio Pt1"
tags: [source/tiktok]
creator: "@lihfolk"
platform: tiktok
url: https://www.tiktok.com/@lihfolk/video/7691853598929603853
date: 2026-10-01
upload_time_utc: 2026-10-02T00:01:48Z
duration_seconds: 205
views: 68100
likes: 5789
comments: 64
shares: 1013
saves: 5052
music: "original sound - lihfolk - lihfolk"
hashtags: ["ai", "astra", "opus", "roblox", "robloxai", "robloxdev", "robloxgame", "robloxgames"]
video_id: "7691853598929603853"
transcript_language: "en"
---

# Optimize Claude for Roblox Studio Pt1

From [[@lihfolk Profile]] · [Watch on TikTok](https://www.tiktok.com/@lihfolk/video/7691853598929603853) · 2026-10-01 · 3:25

**Stats (as reported by TikTok):** 68,100 views · 5,789 likes · 64 comments · 1,013 shares · 5,052 saves

![[lihfolk-7691853598929603853-cover.jpg|240]]

## Summary

No-speech walkthrough of his "CLAUDE ROBLOX SETUP" text doc (offered on his Discord). The simple rule: **Skills** teach Claude how to do things, **MCP** lets Claude control apps like Roblox Studio or Blender, and **Plugins** add extra features. The doc lists each tool with what it does and a prompt that tells Claude to install it without removing existing setup.

## Key points

- Agent Skills: picked automatically when a request matches ("Build me an arena" → map-building skill, "Create an inventory UI" → UI skill).
- Ponytail: a plugin that "stops Claude from overcomplicating code".
- Graphify: "helps Claude understand your whole game" (useful for big games, bug hunting).
- Roblox Dev / Roblox Claude Skills: skill pack (rojo-sync, luau-lint, roblox-api, script-scaffold, world-builder, studio-debug, scene-architect, game-bootstrap, ui-builder).
- Roblox Studio Skill and Roblox Studio MCP: lets Claude build and test inside Studio.
- Skill Creator (make your own skills), Superpowers (big coding jobs), Blender MCP (control Blender).
- Every install prompt ends with: verify it installed, tell me if a restart is needed, and don't remove my existing plugins/skills/MCPs/settings.
- Keyframe detail: Claude moved 8 skills that didn't fit the project into a `skills_removed` folder instead of deleting them.

## Steps for a Roblox dev

1. Write your own setup doc: one section per tool with *what it does*, *when it activates* and the install prompt.
2. Install only what the project needs, and move unused skills aside rather than deleting them.
3. Read each third-party plugin/skill repo before installing. Treat them as unvetted code.
4. Connect the Roblox Studio MCP so the assistant can inspect and test in Studio, and keep a Rojo/git copy of scripts.

> [!warning] Vault Keeper note
> On-screen install prompts point at unvetted third-party Claude plugins/skill repos (e.g. a 'ponytail' marketplace plugin and a 'roblox-claude-skills' GitHub repo). Recorded as information only; nothing installed or run.

## Caption

OPTIMIZE CLAUDE FOR ROBLOX STUDIO PT. 1 DISCORD IN BIO FOR TEXT DOC! #roblox #ai #robloxai #robloxdev #robloxgame #opus #astra #robloxgames

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected._

_(no speech detected — likely music/visual only)_

## Keyframes

**0:12**

![[lihfolk-7691853598929603853-frame_01_012s.jpg]]

**0:38**

![[lihfolk-7691853598929603853-frame_02_038s.jpg]]

**1:04**

![[lihfolk-7691853598929603853-frame_03_064s.jpg]]

**1:29**

![[lihfolk-7691853598929603853-frame_04_089s.jpg]]

**1:55**

![[lihfolk-7691853598929603853-frame_05_115s.jpg]]

**2:20**

![[lihfolk-7691853598929603853-frame_06_140s.jpg]]

**2:46**

![[lihfolk-7691853598929603853-frame_07_166s.jpg]]

**3:12**

![[lihfolk-7691853598929603853-frame_08_192s.jpg]]

## Related

- Profile: [[@lihfolk Profile]]
- [[TikTok - lihfolk - Connect Obsidian Vault and Graphify]]
- [[TikTok - lihfolk - Claude Opus Roblox Studio Cheat Sheet]]
- [[TikTok - lihfolk - Slash VFX in One Minute]]

**In the vault:**

- Skill - AI-Assisted Dev
- Skill - Tooling (Rojo, CI, Testing)
- Repo - roblox-suite (AI skills)
- Repo - sentinelcore roblox-skills
- Repo - TabooHarmony roblox-brain
- Repo - Rojo
- Extras - Studio Workflow
