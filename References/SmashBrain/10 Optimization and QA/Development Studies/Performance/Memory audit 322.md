---
title: "Memory audit 322"
tags: [development, performance, audit]
date: 2026-10-21
status: in-progress
implementation: partial
---

# Memory audit 322 (2026-10-21)

Related: [Discipline index](INDEX.md) · [Texture memory and reuse decisions](Texture%20memory%20and%20reuse%20decisions.md) · [Streaming readiness and distant arenas](Streaming%20readiness%20and%20distant%20arenas.md) · [Client and server bottleneck separation](Client%20and%20server%20bottleneck%20separation.md)

## Why

On 2026-10-21 two Studio play-tests ran a 32 GB PC out of RAM. Studio held 19–21 GB with the place open in Edit mode, and starting Play pushed free RAM to 0.4 GB within 30 s. The first hang needed a PC restart. The owner asked for a professional-level optimisation pass before more play-tests: "find what is eating the memory and cut it down (textures, duplicate SurfaceAppearances, maps loaded at once)".

## Measured inventory (Edit, 2026-10-21)

| Container | Instances | MeshParts | Unique meshes | SurfaceAppearances | Who loads it |
|---|---|---|---|---|---|
| Workspace | 22,091 | 8,876 | 2,099 | 868 | every client and the server |
| ReplicatedStorage | 2,652 | 680 | 679 | 13 | every client and the server |
| ServerStorage | 115,251 | 29,384 | 19,286 | 1,664 | every server and Studio, twice in Play |
| Total (game) | ≈157,000 | | | | |

Workspace by map:

| Map | Instances | MeshParts | Unique meshes | SurfaceAppearances | Unique SA texture sets |
|---|---|---|---|---|---|
| CrossroadsCity | 7,482 | 3,722 | 585 | 683 | 11 |
| GothamCity | 7,181 | 2,891 | 165 | 58 | 12 |
| EgyptianVillage | 4,988 | 2,069 | 1,155 | 0 | — |
| UniverseLobby | 1,348 | 194 | 194 | 127 | 29 |

Heavy ServerStorage children:

| Child | Instances | MeshParts | Live use |
|---|---|---|---|
| UltimateBackups | 37,534 | 5,190 | none: script backups plus 6 old map copies (UniverseMaps_pre188 14.3k, CrossroadsCity_pre186 15.3k, GothamBaked185_pre188, two lobby copies, Border191_pre192) |
| OnDemand310 | 26,267 | 14,281 | hero assets, copied to clients on demand (AssetStreaming310) |
| UniverseMaps | 17,321 | 4,964 | arena templates (GothamCity, EgyptianVillage, Watchtower, Safehouse) |
| Roster133/134/157Assets | 20,724 | 1,822 | wardrobe/costume sources |
| Parked_1019 | 6,236 | 1,262 | parked modes (Backstretch, Ricochet) and old lobby trees |

## Findings

1. **Textures are not the problem.** The whole game uses only 113 unique SurfaceAppearance textures. CrossroadsCity's 683 SurfaceAppearances share 11 texture sets, because the importer already deduplicates by asset id. Nothing to merge.
2. **ServerStorage is 73% of all instances and 90% of all unique meshes.** Clients never receive it, but every live server and every Studio session loads it. A Studio play-test copies it a second time into the Play server. In the 2026-10-21 play-test the server probe read about 5.9 GB of server memory, which is close to the Roblox server memory cap.
3. **About 44k instances (UltimateBackups' map copies plus Parked_1019) serve no live purpose.** A runtime strip for known snapshots already exists (UniverseRounds lines 696–707) but does not cover these.
4. **Unreleased arenas already leave live servers** (`SSS.ReleaseMaps192`), so players do not download Gotham. Clients hold the lobby, CrossroadsCity, EgyptianVillage and TrainingGrounds at once. This is deliberate since update 188 (no wait between matches) and matches the owner's "everything stays loaded" rule.
5. **The 322 loading-screen bug:** mesh ids were preloaded as image strings, so they failed with "Asset type does not match" and never preloaded. Fixed so the lobby, UI and the selected hero preload as instances; arenas preload only their textures. Preloading every arena mesh at once was tried first and abandoned.

## Plan

| Step | Change | Gain | Risk | Status |
|---|---|---|---|---|
| A | Runtime strip: `SSS.RuntimeStrip322` destroys UltimateBackups, Parked_1019, LanternBackup184, Sinestro183Backup, Ultimate101Update132 and the loose `_pre`/`_stale`/`_old` script backups at server start; Edit keeps them. Live-code check on 2026-10-21: only comments name these. Result in `workspace.RuntimeStrip322Freed` | server memory | low | **done** |
| B | Owner approved 2026-10-21: the 14 map/model backups in UltimateBackups (CrossroadsCity_pre186, UniverseMaps_pre188, GothamBaked185_pre188, two lobby copies, Border191_pre192, BlenderClips178_pre190 a–d, ProjectileProps166_pre167, VFXLibrary165_pre167, FemaleBody181_pre182, WhiteLanternSuperman_Clothing_pre313) plus all of Parked_1019 were saved to `RobloxGames/Archive/Archive322_backups.rbxm` (12 MB, header count 43,110 instances, matching) and removed. The 592 script backups stay in UltimateBackups. **Restore:** Studio, right-click ServerStorage, Insert from File | the place went from 157k to 106k instances (−32%); ServerStorage from 115k to 72k | low: reversible | **done** |
| C | Hero assets still in ReplicatedStorage: 680 MeshParts in small shared prop sets (`*189Assets`, Spider197Assets, Ash188/Aquaman188/247, ProjectileProps166). Moving them to OnDemand310 saves little, and many heroes share them | client memory | medium | parked: low value |
| D | Arena on demand: the voted arena loads during the 10 s vote and preloads before reveal, and the other one unloads | client memory | high: map references, spectator, cinematics; needs measurement first | proposal |
| E | Baseline and after numbers from a real client (F9 Memory: PlaceMemory and CoreMemory by category, Server tab) | evidence | none | to do |

## Client heap pass 322

Full report: [Client heap pass 322](Client%20heap%20pass%20322.md) (2026-10-22, Edit-mode measurements; the Play check is still to do).

| Metric | Before | After |
|---|---|---|
| ModuleScripts in ReplicatedStorage | 1,419 | 799 |
| Module source in ReplicatedStorage | 61.4 MB | 31.6 MB |
| Modules / source required at client boot | 973 / 40.65 MB | 165 / 5.50 MB |
| Decoded Lua heap of boot requires (retained, 71% measured) | ~153 MB | ~26 MB |

- Cinematic directors (UltimateClient101) now load on demand and are prefetched for the heroes seen in the server (attribute `Heroes322`).
- 39 per-hero ultimate `*Data` modules (23.5 MB) stream with their hero through AssetStreaming310.
- Unreleased Gotham no longer loads at boot: WeaponVisuals175 is lazy and uses the new GothamLayoutLite322; GothamClient175 waits for the map; 188 map mesh modules (4.7 MB) moved to OnDemand310.GothamMeshes179.
- 46 dead modules (1.62 MB) moved to `ServerStorage.UnusedRS322`.
- BlenderMotion174 decodes clips into flat CFrame arrays: 64% less allocation per frame, with identical poses.
- Kill switches: `LazyHeroData322` (AssetStreaming310), `LazyGotham322` (WeaponVisuals175, GothamClient175), `LazyLayout322` (GothamGeometry175). Backups are named `*_pre322h`.
