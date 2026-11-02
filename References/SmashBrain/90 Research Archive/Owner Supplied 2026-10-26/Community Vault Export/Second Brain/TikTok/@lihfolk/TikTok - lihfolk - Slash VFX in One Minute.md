> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Slash VFX in One Minute"
tags: [source/tiktok]
creator: "@lihfolk"
platform: tiktok
url: https://www.tiktok.com/@lihfolk/video/7698425250542882062
date: 2026-10-19
upload_time_utc: 2026-10-19T17:05:56Z
duration_seconds: 62
views: 15700
likes: 1146
comments: 36
shares: 161
saves: 725
music: "original sound - lihfolk - lihfolk"
hashtags: ["ai", "astra", "opus", "roblox", "robloxai", "robloxdev", "robloxgame", "robloxgames"]
video_id: "7698425250542882062"
transcript_language: "en"
---

# Slash VFX in One Minute

From [[@lihfolk Profile]] · [Watch on TikTok](https://www.tiktok.com/@lihfolk/video/7698425250542882062) · 2026-10-19 · 1:02

**Stats (as reported by TikTok):** 15,700 views · 1,146 likes · 36 comments · 161 shares · 725 saves

![[lihfolk-7698425250542882062-cover.jpg|240]]

## Summary

No-speech screen recording of Claude (Opus 5.5) rebuilding Roll A Blade's sword-swing slash VFX. The AI studies 8 reference VFX packs, checks their licenses, writes a reusable `roblox-vfx` skill (SKILL.md), then rebuilds the slash in Studio. Ends on the Roll A Blade game page.

## Key points

- Keyframes show the agent's license check: some packs are "learning and testing only" (study, don't ship parts), one "asks for credit", the rest state no terms.
- The techniques were saved as a reusable skill with exact numbers, so the AI doesn't have to rediscover them.
- The prompt asks for a Twist-style beam arc sweep, layered slash cards, an impact flash, sparks and ground wind, coloured per blade. Build and test in Edit mode first.
- The AI put the new `TwistSlash` module behind a flag and checked that all textures load before switching it on.

## Steps for a Roblox dev

1. Collect a few slash VFX references you are allowed to study, and **check each license** before reusing any part.
2. Build the slash in layers: a Beam arc with a curve, 2-3 slash cards (ParticleEmitter or Beam textures), an impact flash, sparks, and a ground-wind ring.
3. Colour each layer per weapon rarity using an attribute on the tool.
4. Put the new effect behind a feature flag, test it in Edit/Play, then enable it.
5. Write down the final numbers (widths, lifetimes, curve sizes) in a note or skill so you can reuse them.

## Caption

HOW TO MAKE INSANE SLASH VFX IN ONE MINUTE (FILES IN BIO) #roblox #robloxai #ai #robloxdev #robloxgame #opus #astra #robloxgames

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Gaps mean no speech was detected._

_(no speech detected — likely music/visual only)_

## Keyframes

**0:03**

![[lihfolk-7698425250542882062-frame_01_003s.jpg]]

**0:11**

![[lihfolk-7698425250542882062-frame_02_011s.jpg]]

**0:19**

![[lihfolk-7698425250542882062-frame_03_019s.jpg]]

**0:27**

![[lihfolk-7698425250542882062-frame_04_027s.jpg]]

**0:34**

![[lihfolk-7698425250542882062-frame_05_034s.jpg]]

**0:42**

![[lihfolk-7698425250542882062-frame_06_042s.jpg]]

**0:50**

![[lihfolk-7698425250542882062-frame_07_050s.jpg]]

**0:58**

![[lihfolk-7698425250542882062-frame_08_058s.jpg]]

## Related

- Profile: [[@lihfolk Profile]]
- [[TikTok - lihfolk - AI Model Generation with Animations and VFX]]
- [[TikTok - lihfolk - Roll A Blade Postmortem (Funnels and Tutorial)]]
- [[TikTok - lihfolk - Optimize Claude for Roblox Studio Pt1]]

**In the vault:**

- Skill - VFX and Particles
- Guide - Beam and Trail VFX
- Art - VFX and Particle Recipes
- c_hit_impact_vfx
- i_trails_setup
- Skill - AI-Assisted Dev
