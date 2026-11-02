---
title: Free and licensed SFX sources
tags: [research, audio, sourcing, licensing, sfx]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Free and licensed SFX sources

**Purpose:** list where SMASH can legally get sound effects and music, with the licence terms that matter for a monetised Roblox game.

## Mechanism and terms
| Source | Cost | Licence summary | Attribution | Notes |
|---|---|---|---|---|
| **Roblox Creator Store audio** | free | usable in Roblox experiences; Roblox says 100,000+ professionally produced SFX and music tracks from partners (2022: APM, Monstercat, Pro Sound Effects, Nettwerk, Position Music) | not required in-game | stays public; works in any experience; Roblox-only |
| **Sonniss GDC Game Audio Bundle** (yearly, 2015-2024 archive) | free | royalty-free, commercially usable, unlimited projects, no expiry | **not required** | no redistribution as sound effects (raw or edited, including in packs); **AI/ML training prohibited**; tens of GB per year |
| **Freesound CC0** | free | public-domain dedication | not required (don't claim authorship) | quality varies |
| **Freesound CC-BY** | free | commercial use allowed | **required** (title, username, link, licence; a credits page is acceptable) | track in Freesound's attribution list |
| **Freesound CC-BY-NC** | free | **non-commercial only** | required | **not usable** in a monetised game |
| **Freesound Sampling+** (legacy) | free | treated like NC plus no ads | required | avoid |
| **ElevenLabs sound effects** | free/paid | royalty-free, commercial use | free plan requires crediting elevenlabs.io; paid plans don't | no selling the tool or building competing products ([64](64%20AI%20SFX%20generators%20and%20licenses.md)) |
| Paid libraries (A Sound Effect marketplace, Pro Sound Effects, etc.) | paid | per-library EULA | usually none | purchase is the owner's decision; Claude never buys |

Kenney and OpenGameArt were not fetched this session (known CC0-heavy sources; verify each asset's licence).

## Application to Smash Universe
Priority order for new SMASH sounds:
1. Roblox Creator Store audio (zero friction, permission-safe).
2. Sonniss GDC bundles (best quality-to-cost; edit and layer into SMASH composites, then upload the composite - allowed because it's used inside a game, not redistributed as SFX).
3. Freesound CC0, then CC-BY with credits.
4. AI generation with a paid plan or attribution handled.
Downloads require the owner's approval per file set (track rule: no downloads without permission; this track did not download any).

Every asset gets a ledger row with source URL and licence ([65](65%20Audio%20asset%20license%20ledger.md)).

## Failure checklist
- [ ] CC-BY-NC sound in the game.
- [ ] CC-BY sound with no credit.
- [ ] Sonniss files re-shared raw in a model or pack.
- [ ] Sonniss material used to train an AI model.
- [ ] Licence not recorded at download time.

## Sources
- [Sonniss GDC bundle page](https://sonniss.com/gameaudiogdc): read via fetch summary; licence at https://sonniss.com/gdc-bundle-license/ (not opened).
- [Freesound FAQ](https://freesound.org/help/faq/): read via fetch summary.
- [ElevenLabs commercial sound effects FAQ](https://elevenlabs.io/sound-effects/commercial): read via fetch summary.
- [Roblox audio assets guide](https://create.roblox.com/docs/audio/assets) and [DevForum 2022 announcement](https://devforum.roblox.com/t/1701697): read.

## Evidence limits
Licence summaries come from the providers' pages via a summariser; read each full licence before relying on it.

## Next exercise
Pick the 10 most-needed missing cutscene sounds from Open issues (glass, rain, crowd, engine...) and find a Creator Store or Sonniss candidate for each, recording only names and licences (no downloads without approval).

Related: [Index](INDEX.md) · [64 AI SFX generators](64%20AI%20SFX%20generators%20and%20licenses.md) · [65 Audio asset license ledger](65%20Audio%20asset%20license%20ledger.md) · [60 Audio privacy and ownership](60%20Audio%20privacy%20and%20ownership.md)
