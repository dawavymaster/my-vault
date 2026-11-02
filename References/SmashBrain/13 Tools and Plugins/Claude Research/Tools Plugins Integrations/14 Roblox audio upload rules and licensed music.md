---
title: "Roblox audio upload rules and licensed music"
tags: [tools, research, campaign-2026-10-25, audio, roblox, licensing]
date: 2026-10-25
---

# Roblox audio upload rules and licensed music

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
These are the destination rules any SMASH audio must meet.

**Uploads:**
- ID-verified accounts get **2,000 free uploads per 30 days**; unverified accounts get 100.
- Formats: mp3, ogg, wav or flac, up to 20 MB and 7 minutes, sample rate 48 kHz or lower.
- New audio is **private** by default and shared to specific experiences.

**Roblox licensed music (APM):**
- Only usable on Roblox, up to 250 licensed tracks per game.
- No music-streaming features, and no charging players to hear a track.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Audio assets docs](https://create.roblox.com/docs/audio/assets) | current docs | 2026-10-25 |
| [Licensed music help](https://en.help.roblox.com/hc/en-us/articles/360000927163) | help article (read via summary) | 2026-10-25 |

## Maintenance, license and cost
Maintained by Roblox and free, within the limits above.

## How it plugs into SMASH
1. **Destination check:** use these rules as the acceptance check in the `smash-audio` workflow.
2. **Uploads:** every SFX upload is private and granted only to the SMASH universe.
3. **Music:** for cutscene and lobby music, prefer the licensed library, and record the asset id and track name.

## Risks
- Uploading copyrighted music or anime SFX rips triggers moderation and account strikes.
- Monstercat has no official Roblox policy, so avoid it.

## Verdict
**adopt-candidate** (it is a rule set, not a tool).

## Destination witness (prove before adopting)
Upload one SFX as private and grant it to a disposable experience. Pass when it plays there and fails to load in an ungranted place.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
