---
title: "Cascadeur - physics-assisted keyframing with a Roblox export"
tags: [tools, research, campaign-2026-10-25, animation, ai, mocap, external-app]
date: 2026-10-25
---

# Cascadeur - physics-assisted keyframing with a Roblox export

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Cascadeur is a standalone keyframe animation app with AI-assisted posing:
- **AutoPosing:** in 2026.2 it respects the environment.
- **AutoPhysics:** physics-plausible correction of keyed motion.
- **2026.1:** added Motion Generation, the Filament renderer and UE Live Link.
- **2026.2 (about August 2026):** added animation layers (alpha) and easing.

Its help centre documents an **"Export to Roblox Studio"** command and ships **pre-rigged R6 and R15 characters**. Import goes through Rig Builder, and an extra end key must be added because Roblox can drop the last pose.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Cascadeur plans](https://cascadeur.com/plans) | Free / Indie $19 mo ($8 annual) / Pro $49 ($33 annual) | 2026-10-25 |
| [Cascadeur Roblox help](https://cascadeur.com/help/category/280) | Roblox export docs | 2026-10-25 |

## Maintenance, license and cost
- **Proprietary.**
- **Free:** non-commercial, 300 frames and 120 joints per scene, no FBX export.
- **Indie:** commercial use allowed under $100k/yr revenue or funding.
- **Pro:** unlimited.
- Actively developed.

## How it plugs into SMASH
1. **Owner preference:** Eclipse is the animation tool. Cascadeur would be a **physics plausibility checker** for jumps, knockback arcs and heavy landings, not the authoring home.
2. **Pilot flow:** author one landing in Cascadeur on its R6 rig, export to a disposable Studio place, and compare it against the same move authored in Eclipse. Judge it with the `smash-animation-evidence` skill: support and contact ledger, centre-of-mass arc, normal-speed capture.
3. **If useful:** keep it as a reference-generation step. Eclipse remains the source of truth for shipped clips.

## Risks
- A paid licence is required to ship (Indie).
- Another animation source of truth.
- Physics correction can fight intentionally anime-stylized timing.
- R6 rigid limbs reduce AutoPosing benefits.

## Verdict
**pilot** (Free tier for evaluation only; Indie if shipped). This is the strongest new AI-animation candidate because it is R6-aware.

## Destination witness (prove before adopting)
Author a 1-second heavy landing on Cascadeur's R6 rig and import it to a disposable place with the extra end key. Pass when it plays at runtime with no foot slide in the contact ledger, and the last pose is not dropped.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
