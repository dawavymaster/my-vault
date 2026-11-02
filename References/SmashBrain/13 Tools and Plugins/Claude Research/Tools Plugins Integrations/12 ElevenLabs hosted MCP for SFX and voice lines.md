---
title: "ElevenLabs hosted MCP for SFX and voice lines"
tags: [tools, research, campaign-2026-10-25, mcp, audio, ai, voice]
date: 2026-10-25
---

# ElevenLabs hosted MCP for SFX and voice lines

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
ElevenLabs generates text-to-speech, sound effects, music and voice design. The **local** `elevenlabs-mcp` server is archived (last v0.12.2, 2026-08-04) in favour of an official **hosted** MCP. The registry entry is `io.elevenlabs/mcp` v1.0.0, it uses OAuth, and permissions are scoped to the workspace. The endpoint is reported as `api.elevenlabs.io/v1/mcp`.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [elevenlabs/elevenlabs-mcp (archived)](https://github.com/elevenlabs/elevenlabs-mcp) | v0.12.2, archived | 2026-10-25 |
| [ElevenLabs pricing](https://elevenlabs.io/pricing) | Free 10k cr / Starter / Creator / Pro $99 / Scale / Business | 2026-10-25 |

## Maintenance, license and cost
- **Pricing:** paid plan prices were read inconsistently from the page; Creator showed $11–22/mo. A sound effect costs about 200 credits; TTS about 1 credit per character.
- **Commercial licence:** listed from **Starter** upward. ElevenLabs SFX pages say the free plan requires attribution. The hosted tool list is unverified.

## How it plugs into SMASH
1. **Use:** placeholder and iteration audio for voice-line subtitles, announcer lines and impact sweeteners. Follow the owner's subtitle rule: white text, no background.
2. **Voices:** never clone a real actor's or character's voice. Licensed-character voices are an IP and ToS risk, so use designed original voices only.
3. **Audio pipeline:** export WAV, then trim and loudness-match in Audacity or REAPER (prior notes), then upload as private to the experience. See [Roblox audio rules](14%20Roblox%20audio%20upload%20rules%20and%20licensed%20music.md).
4. **Review:** the `smash-audio` agent reviews mix and meaning, and the owner listens before anything ships. The owner has already removed one obnoxious hit sound.

## Risks
- Voice cloning of real people.
- Free-tier attribution.
- Credit spend.
- Roblox audio moderation.

## Verdict
**pilot** (paid Starter+ if shipped).

## Destination witness (prove before adopting)
Generate three variants of one impact SFX. Pass when the owner picks one blind against the current sound, it uploads privately and passes moderation, and the plan's licence is recorded.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
