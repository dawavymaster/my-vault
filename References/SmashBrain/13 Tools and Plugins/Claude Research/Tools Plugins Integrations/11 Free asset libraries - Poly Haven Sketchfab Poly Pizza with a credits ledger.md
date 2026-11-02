---
title: "Free asset libraries - Poly Haven Sketchfab Poly Pizza with a credits ledger"
tags: [tools, research, campaign-2026-10-25, assets, licensing, blender]
date: 2026-10-25
---

# Free asset libraries - Poly Haven Sketchfab Poly Pizza with a credits ledger

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
blender-mcp's `search_assets` and `import_asset` reach three libraries:
- **Poly Haven:** HDRIs, textures and models, all **CC0**.
- **Sketchfab:** per-model Creative Commons licences.
- **Poly Pizza:** low-poly models, CC0 or CC BY per model.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Poly Haven licence](https://polyhaven.com/license) | CC0 assets; API free non-commercial, commercial integration needs custom licence | 2026-10-25 |
| [Sketchfab Download API](https://sketchfab.com/developers/download-api) | needs authenticated user; per-model CC | 2026-10-25 |
| [Poly Pizza](https://poly.pizza/) | CC0/CC-BY per model; API docs URL 404 (unverified) | 2026-10-25 |

## Maintenance, license and cost
- **Free.** Poly Haven *assets* may be used commercially. Its *API* terms cover tool integration, not shipping assets, so downloading for the game is fine.
- **Keys:** Sketchfab needs an account and API key; Poly Pizza needs a free key.

## How it plugs into SMASH
1. **Textures:** use Poly Haven CC0 textures as base material inputs for Blender-to-Studio material work. No attribution is needed, but record the source anyway.
2. **Attribution:** for CC BY models, keep a `References/Asset credits.md` ledger with title, author, URL and licence, plus an in-game Credits panel entry.
3. **Reject NC and ND licences** automatically. A monetized Roblox game is commercial use.

## Risks
- **Licence drift:** a Sketchfab author can change a model's licence later, so save a snapshot of the licence page.
- **Moderation:** textures containing text or logos (memory: texture moderation incident).

## Verdict
**adopt-candidate** for Poly Haven CC0. **pilot** for the others, under the ledger.

## Destination witness (prove before adopting)
Import one Poly Haven texture and one CC BY Poly Pizza model into a disposable scene. Pass when both ledger rows exist, and the licence pages are archived into the vault References folder.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
