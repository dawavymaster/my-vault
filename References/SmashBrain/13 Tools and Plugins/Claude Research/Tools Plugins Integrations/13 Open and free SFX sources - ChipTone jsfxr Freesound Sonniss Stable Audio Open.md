---
title: "Open and free SFX sources - ChipTone jsfxr Freesound Sonniss Stable Audio Open"
tags: [tools, research, campaign-2026-10-25, audio, licensing]
date: 2026-10-25
---

# Open and free SFX sources - ChipTone jsfxr Freesound Sonniss Stable Audio Open

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Five free or low-cost sound sources with clear licences:
- **ChipTone:** a generator whose output is all **CC0**.
- **jsfxr / sfxr.me:** retro SFX generator. The code is Unlicense; the licence of generated sounds is not stated, but they are normally treated as the creator's.
- **Freesound:** a CC library. Use CC0 and CC BY only.
- **Sonniss #GameAudioGDC bundle:** licence v2.0. Commercial use allowed, no attribution required, but no redistribution and **no AI training**.
- **Stable Audio Open 1.0:** open weights, clips up to 47 seconds, good at SFX.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [ChipTone](https://sfbgames.itch.io/chiptone) | 0.5.1 | 2026-10-25 |
| [jsfxr](https://github.com/chr15m/jsfxr) | repo (Unlicense) | 2026-10-25 |
| [Freesound FAQ](https://freesound.org/help/faq/) | CC0 / CC BY / CC BY-NC | 2026-10-25 |
| [Sonniss GDC licence](https://sonniss.com/gdc-bundle-license/) | v2.0 effective 2026-08-27 | 2026-10-25 |
| [Stability AI licence](https://stability.ai/license) | Community licence (<$1M revenue) | 2026-10-25 |

## Maintenance, license and cost
- **Cost:** all free. ChipTone is name-your-own-price.
- **Stable Audio Open:** under the Stability Community licence, free commercial use applies below $1M annual revenue.
- **Freesound API:** a token is needed for API use, at 60 requests/min and 2,000/day.

## How it plugs into SMASH
1. **Sound library:** build a `References/Audio/SFX library` with one licence row per file. Prefer CC0 and Sonniss for impacts, whooshes and UI ticks.
2. **Uploads:** keep Sonniss-derived uploads **private to the SMASH experience**. Distributing them on the Creator Store could count as redistribution.
3. **Original layers:** use ChipTone or jsfxr for short UI blips. Stable Audio Open can make original layers locally only if the owner approves a local model install.

## Risks
- CC BY-NC slipping in.
- Sonniss redistribution.
- Unknown-licence packs from YouTube or Discord.

## Verdict
**adopt-candidate** (ChipTone, Freesound CC0/BY, Sonniss). **pilot** for Stable Audio Open.

## Destination witness (prove before adopting)
Assemble one hit layered from a Sonniss impact and a ChipTone transient. Pass when it uploads privately, passes moderation, and its ledger row names both licences.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
