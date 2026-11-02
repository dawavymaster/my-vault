---
title: Audio asset license ledger
tags: [research, audio, ledger, licensing, production]
date: 2026-10-25
status: template
implementation: false
---

# Audio asset license ledger

**Purpose:** a single template for recording every SMASH audio asset's job, source, licence, uploader and status, so permission, legal and mix questions can be answered quickly.

## Mechanism
Professional teams keep an asset manifest because three questions arise constantly: *can we use this?* (licence, uploader, permissions), *what is it for?* (job, category, tier) and *is it right?* (loudness, variants, status). Roblox adds a fourth: *will it load?* (owner of the upload vs owner of the experience). A Sound Effect's audio design document guide recommends feature documents listing events (create, play, stop, destroy); the ledger is the asset-level counterpart.

## Template (one row per uploaded asset)
| Field | Example |
|---|---|
| Asset ID | 123456789 |
| Name (neutral) | SFX_M1_T0_Flesh_A |
| Category / bus | Combat / OthersCombat |
| Job | Confirm |
| Tier | T0 |
| Hero / family | shared, balanced class |
| Variants group | M1_T0_Flesh (A-F) |
| Source | Sonniss GDC 2023 layers (file names), edited |
| Licence | Sonniss GDC licence; no attribution; no raw redistribution; no AI training |
| Attribution needed | no |
| AI tool / prompt | n/a |
| Voice source and consent (VO only) | n/a |
| Uploader account/group | (experience owner) |
| Experience grant needed | no |
| Loudness (file) | -13 LUFS short-term max, peak -1.5 dBFS |
| Duration / leading silence | 0.21 s / 0 ms |
| Status | approved / in game / replaced / removed |
| Owner feedback | e.g. 2026-10-25 "obnoxious" (Battle Beast sledge) |
| Notes | |

Store the ledger as a markdown table in the vault (e.g. a future `Game/Audio asset ledger.md`) or a CSV beside the upload folders; link it from [Hero voice lines](../../SMASH%20Production/Hero%20voice%20lines.md).

## Application to Smash Universe
Seed it with: the 207 `HeroVO_*` IDs (source ElevenLabs, ivc tag where applicable, measured loudness from [37](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md)), the Sound135 cue bank, Cues135F, CinemaCues264 entries, and the `nil` gaps listed in Open issues (as rows with status "missing").

## Failure checklist
- [ ] Assets uploaded without a row.
- [ ] Licence recorded as "free" (free is a price, not a licence).
- [ ] Removed assets deleted from the ledger (keep them with status and reason).
- [ ] Owner feedback not tied to an asset name.

## Sources
- [A Sound Effect: Game audio design document](https://www.asoundeffect.com/game-audio-design-document/): read via fetch summary.
- [Roblox Asset privacy](https://create.roblox.com/docs/projects/assets/privacy) and [audio assets](https://create.roblox.com/docs/audio/assets): read.
- Vault: [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md), [Timeline](../../../99%20Vault%20Administration/History/Timeline.md).

## Evidence limits
Template only; no ledger has been populated in this session.

## Next exercise
Populate the ledger for one hero end to end (VO, M1, X/C/V, G, footsteps) to test whether the fields are enough.

Related: [Index](INDEX.md) · [63 Free and licensed SFX sources](63%20Free%20and%20licensed%20SFX%20sources.md) · [59 Upload limits](59%20Audio%20upload%20formats%20limits%20and%20quotas.md) · [R2 Hero sound identity template](R2%20Hero%20sound%20identity%20template.md)
