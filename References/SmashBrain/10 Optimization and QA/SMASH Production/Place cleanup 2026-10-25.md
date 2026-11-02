---
title: Place cleanup and optimization pass (2026-10-25)
tags: [optimization, cleanup, studio]
date: 2026-10-25
---
# Place cleanup and optimization pass (2026-10-25)

Owner (2026-10-25): "delete anything useless in roblox studio, anything that takes up memory… make things load faster and memory is freer. improve optimization."

## Measured (Edit-mode census, before → after)
| Service | Instances | Scripts | Script source |
|---|---|---|---|
| ServerStorage | 74,601 → 71,404 | 5,234 → 3,847 | 112.6 → 54.3 MB |
| Workspace | 17,244 → 16,220 | 0 | 0 |
| ReplicatedStorage | 2,087 (unchanged) | 845 | 33.5 MB |
| ServerScriptService | 350 (unchanged) | 274 | 6.4 MB |

## What was removed
1. **1,085 old backups** (`*_pre…`, `*_prefluid`, `*_old`, `Parked*`, `Unused*` at the ServerStorage root, plus the older children of `UltimateBackups`): 2,284 instances, 58.2 MB of script source. **Today's backups were kept** (names containing 326/327/328, preLantern, preYaw, preGold, ui327) so today's work can still be rolled back. Script: `Blender/_audit/cleanup1026.lua`.
2. **9 unreferenced ServerStorage items.** A plain-text search of all live code found 0 references to any of them: CombatStyle172_staleDup223, Theme089_staleDup223, Metro186RetiredGround, SinestroReference184, Realistic-Rock-Cliff, AvatarAssetsCodexR6, Gotham182Templates, Metro186StreetLife and JokerVO323.
3. **6 duplicate VFX Forge caches** under `workspace.Terrain` (the plugin had saved 4 copies of each cache; one of each kept). EmitModule creates its own cache at runtime. This removed about 1,000 instances that every client downloaded at join.

**Safety:**
- Every removed script's source is exported to `RobloxGames/StudioBackups1026_cleanup/` (1,385 scripts, 58 MB, as JSON).
- Manifests of all removed instances, including the Sound and Mesh ids of the pass-2 models, are in the same folder.
- Roblox place version history is the second net.

## Checked and kept (live content)
- **Live content:**
  - `OnDemand310`: per-hero ultimate data streamed on demand by AssetStreaming310.
  - `UniverseMaps`: stored maps Watchtower, Safehouse, Gotham and Egypt's reset copy.
  - `Roster133/134/157Assets` and the skin templates.
  - The workspace `Folder`: invisible lobby walls.
- **ReplicatedStorage is all live.** BlenderClips177/178 (15 MB) are core locomotion and motion data required at module load. Only 39 modules had no direct name reference (2.2 MB). Most of those are Duel170H modules loaded by built names, so they were left alone.

## Effect, honestly stated
- **Smaller place.** The place file holds about 58 MB less script source and about 4,200 fewer instances. That speeds up Studio open/save/publish, and the server loads and holds less at startup.
- **Smaller client join.** About 1,000 fewer instances are downloaded by every client at join (the duplicate Forge caches).
- **Not measured.** Join time, client memory and frame time were not captured, so there is no MicroProfiler or device data. These are counts, not timings.
- **Not touched.** Owner rule: "everything should load and stay loaded" (maps stay Persistent).

## Next candidates (not done)
1. Measure join time and client memory (Developer Console memory, MicroProfiler) on a real client before and after.
2. Track N findings:
   - Gotham light Range above 60 now renders (a cost);
   - mesh instancing and transparency overdraw audit per map.
3. Per-map Scene Analysis to find the heaviest meshes and textures.

Related: [Code map](../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md) · [Loading screen](../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md) · [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Track N optimisation notes](../../06%20Maps%20and%20Worlds/Claude%20Research/Arena%20Maps%20Lighting/INDEX.md)
