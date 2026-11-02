---
title: "Render and physics pass 322"
tags: [development, performance, audit, rendering, physics]
date: 2026-10-22
status: done-pending-play-check
implementation: true
---

# Render and physics pass 322 (2026-10-22, pass 322r)

Related: [Discipline index](INDEX.md) · [Memory audit 322](Memory%20audit%20322.md) · [Client heap pass 322](Client%20heap%20pass%20322.md) · [Physics collision fidelity as a contract](Physics%20collision%20fidelity%20as%20a%20contract.md) · [Render cost versus visual complexity](Render%20cost%20versus%20visual%20complexity.md) · [Streaming readiness and distant arenas](Streaming%20readiness%20and%20distant%20arenas.md) · [Batcave 08: streaming and loading](../../../06%20Maps%20and%20Worlds/SMASH%20Maps/Batcave/08%20Gameplay,%20tutorial,%20collision,%20performance%20and%20acceptance.md#7-streaming-and-loading)

## Why

The owner asked for "the biggest greatest optimization ever seen". This pass covered the GPU and physics side of the four live maps: shadow casters, collision, touch and query flags, collision fidelity and render fidelity. It measured each map, changed only what keeps the picture identical, then measured again. All work was in Edit mode. Play was never started, nothing was saved or published, and no scripts were edited.

## Before and after (Edit census, 2026-10-22)

"Shadow" means CastShadow parts, "Query" means CanQuery parts, "Precise" means RenderFidelity Precise, and "Non-Box" means MeshParts whose CollisionFidelity is not Box. Part, MeshPart, light, emitter and beam counts did not change (no instances were added or removed).

| Map | Parts / MeshParts | Shadow | Collide | Touch | Query | Precise | Non-Box | Lights (shadowed) | Emitters / Beams | Triangles (manifests) |
|---|---|---|---|---|---|---|---|---|---|---|
| UniverseLobby | 1,104 / 194 | 259 → **246** | 768 | 59 → **1** | 966 → **772** | 0 | 194 → **5** | 59 (0) | 14 / 70 | not in a manifest |
| CrossroadsCity (Metropolis) | 5,238 / 3,722 | 2,057 → **1,802** | 1,492 | 60 → **6** | 3,117 → **1,975** | 1,384 → **1,374** | 1,607 → **468** | 0 | 0 / 0 | every object < 10k, no total |
| EgyptianVillage (Kahndaq) | 4,325 / 2,069 | 1,789 → **1,431** | 2,252 | 0 | 2,247 | 1,823 → **986** | 0 | 24 (0) | 10 / 0 | not in a manifest |
| TrainingGrounds (Batcave) | 777 / 280 | 249 → **246** | 360 | 1 | 355 | 0 | 0 | 29 (5, tier-managed) | 34 / 102 | about 660k ([Integration 322](../../../06%20Maps%20and%20Worlds/SMASH%20Maps/Batcave/Integration%20322.md)) |

Totals: 629 fewer shadow casters, 112 fewer touch-enabled parts, 1,336 fewer queryable parts, 1,328 MeshParts moved to Box collision (their convex decompositions are no longer built or kept), and 847 prop meshes now drop to lower LODs at distance.

## What changed, and why it is safe

The rules below were applied map by map. Excluded everywhere: anything inside a model that has a Humanoid (mannequins, statues), the portal subtrees (`TrainingPortal`, `TutorialExit321`, `PortalFX322`, `TutorialPortalTrigger321`), SpawnLocations, Seats, and parts carrying a ProximityPrompt, ClickDetector, DragDetector, SurfaceGui or a CollectionService tag.

1. **Shadows (629 parts).** CastShadow is off on visible parts whose largest silhouette (the product of the two largest Size dimensions) is at most 4 studs², so the biggest shadow removed is about 2 × 2 studs. This catches cones, trash-bin lids, vases, mailboxes, news bundles, amphorae, sacks, baskets, herb pots, dates and Batmobile trim. It is stricter than "volume under 8 studs³" on purpose: volume let thin wide pieces through (awning cloth, table tops, door panels), and their shadows are visible. Swaying trees (tag `SwayTree310`) were left alone, because their leaf cards build the canopy shadow together. Light shadows: only the Batcave has shadowed lights (5), and BatcaveAmbience322 already tiers them. No other map light casts shadows.
2. **Touch (112 parts).** A search of all 5,087 live scripts (dumped from SSS, StarterPlayer, ReplicatedFirst, ReplicatedStorage and ServerStorage without backups) found only two `.Touched` listeners on map parts: `TutorialPortalTrigger321` and `TutorialExit321`, both in SSS.Tutorial321. Those two, SpawnLocations and Seats keep CanTouch. Nothing calls `GetTouchingParts`.
3. **Queries (1,336 parts).** Of the 180 RaycastParams/OverlapParams objects in live code, 151 set `RespectCanCollide = true`. These include Swing310 (swing anchors and landing), ZipLedgeAssist, GroundGuard311, CityShoulderCamera, CityDirectionalAnimation, CombatFX090, DashFX191 and the SpiderClient aim check. They never see a non-colliding part, so CanQuery on non-colliding decor is invisible to them. Roblox's own camera (Popper) only occludes on CanCollide parts. CanQuery went off on:
   - **Lobby, every non-colliding visual (194).** These are the 189 Hall of Justice meshes plus 5 small parts. Collision is the separate `HoJCollision` folder (764 parts). SpiderCombat refuses every action except Jump and WallInput while `InLobby`, so no combat or FX ray runs there. HoloEarth188 raycasts only into `HoJCollision`. The LobbySpawn keeps its flags.
   - **Metropolis, non-colliding props up to 12 studs (1,142).** These are benches, lamps' trim and globes, crate stacks, bins, cones, café sets, litter and signs. Collision is the separate `Collision` folder (1,462 parts). The 29 queries without RespectCanCollide are FX placement (Cues135*, stages) and the projectile preview arc. Near these props they now land on the collision proxy or the street under them. Spatial combat queries such as `GetPartBoundsInRadius` return fewer junk parts. The ground, skyline and building visuals (468 meshes) keep CanQuery, because FX rays hit them and the ForceField border does not block queries.
   - **Kahndaq and the Batcave** were already built this way.
   - **CityDestruction:** no map part carries the `CityDestructible` tag today. Tagged parts are excluded anyway.
4. **Collision fidelity Box (1,328 MeshParts).** This applies only to MeshParts that are now CanCollide, CanTouch and CanQuery false: the 189 lobby meshes (all were Default) and 1,139 Metropolis props (all were Default). Nothing can collide with these, touch them or hit them with a ray, so the collision shape has no effect except memory. Roblox's guidance: "the collision geometry is still stored in memory". Kahndaq and the Batcave were already all Box.
5. **Render fidelity Automatic (847 MeshParts, props under 25 studs).** These are Kahndaq ExtraClutter, ExtraLitter and Props (amphorae, baskets, pots, shrubs, palms, sacks, rope) and the Metropolis transit kiosk. Inside 250 studs they render exactly as before, and beyond that Roblox swaps in its lower LODs. A first pass also covered small structural pieces: Metropolis ground intersections, ground and skyline pieces and building trims, and Kahndaq buildings, ground, perimeter walls, temple and sphinx. **Those 664 were put back to Precise**: they are pieces of larger surfaces, and independent LODs could open seams or change silhouettes against the sky.

## Looked at and left as is

- **CanCollide on small props.** Anchored static collidables cost almost nothing until something is near them, and walking through cones and bins would change the game. Not changed.
- **Unanchored parts in Metropolis (225).** These are the swaying trees' leaf cards. They are welded to anchored crowns and never simulate.
- **Exact duplicates** (same mesh, material, colour, size and CFrame): none in any map.
- **Model LevelOfDetail.** StreamingMesh only shows for models that have streamed out, and every map is Persistent. SLIM needs Team Create (off) and a published place. No effect is possible.
- **Lobby lights.** 12 `Fill` PointLights at Range 60 overlap most of the hall, next to 47 small lamp lights. Shortening them changes the lighting, so this needs an owner A/B. All 70 lobby beams and 9 of the 14 emitters belong to the portal FX (PortalFX322 and TutorialPortal321). The other 5 emitters are the FountainJets (210 particles alive at most).
- **Metropolis glass:** 190 Glass parts. That is the look, so they were not changed.
- **Batcave far-away toggle.** BatcaveAmbience322 sleeps its own work (lighting, flocks, screens, audio) outside the cave, but not the authored emitters, beams or lights. No toggle was added. Six thousand studs away the beams and lights are already culled by the renderer, and the emitters hold at most about 955 live particles. Waking them on a portal arrival would make the shaft dust and mist visibly restart, which is not identical.

## Batcave streaming decision: stays Persistent (not Atomic)

What was checked:
- `SSS.WorldReady320` sets `WorldReady320` on `workspace.PersistentLoaded`, so an Atomic Batcave would simply drop out of the world-ready wait.
- `LoadingScreen310` holds the character until a downward ray hits ground, and its phase 3 preloads every workspace map's textures. That includes the Batcave's 86 SurfaceAppearance images, for every player.
- `SSS.Tutorial321` calls `place()` (first spawn and lobby portal) and `sendToLobby()`. Both call `RequestStreamAroundAsync(pos, 4)` before `PivotTo`.
- `PortalFX322` re-discovers its hosts every 2 s, and `TutorialClient321` resolves the exit portal when it is used. Both cope with streaming.

Why it is not safe today:
1. **The replay path has no cover.** A returning player who walks into the lobby TrainingPortal is moved 4 s later at most, with no loading screen. With Atomic, the 251 unique meshes and 86 textures would only start downloading then, and the player would see the cave fill in. That breaks the "never half-loaded" rule. The fix belongs in `Tutorial321.place()` (wait for a client ContentProvider acknowledgement), which is off limits to this pass.
2. `BatcaveAmbience322` takes the map once with `WaitForChild("TrainingGrounds", 120)`. A client that receives the cave later than 120 s after joining would get no cave lighting, sky or audio. This is a small fix, but only worth making together with point 1.
3. The Batcave spec ([08 §7.1](../../../06%20Maps%20and%20Worlds/SMASH%20Maps/Batcave/08%20Gameplay,%20tutorial,%20collision,%20performance%20and%20acceptance.md#71-persistent)) records Persistent as the owner-rule decision and PersistentPerPlayer as "researched only".

What it would save each returning player: about 1.6k instances, 251 unique meshes (about 660k triangles) and 86 texture downloads at every join.

The safe design, for an owner or lead decision:
- `ModelStreamingMode = PersistentPerPlayer`, with `AddPersistentPlayer` once `TutorialDone321 == false`. New players then get exactly today's behaviour.
- `place()` on the portal path calls `AddPersistentPlayer`, then waits for the client to preload the map (capped at about 10 s) behind a short fade.
- BatcaveAmbience322 tracks the model through `ChildAdded`.

## Revert

- The manifest is `RobloxGames/StudioBackups322/render322_changes.json`. It has 4,252 entries keyed `FullName|ClassName|x,y,z`, with each original value, the rules, and a paste-in `revertLua` snippet.
- A dry run on 2026-10-22 resolved all 4,252 keys to exactly one instance each, all still in the changed state.
- No instance attributes were added, so no extra replication bytes. Ctrl+Z in Studio also works until the place is closed.

## Play check (lead, not done yet)

Measure each view for 30 s at graphics level 10, then at level 4 (mobile-like). Use the Studio device emulator for a phone.
- Record: Shift+F2 render stats (draw calls and triangles, including the shadow pass), Ctrl+F6 MicroProfiler frame time (p50 and p95), and F9 Memory on the client (PhysicsParts / PhysicsCollision, GraphicsMeshParts, GraphicsTexture).

Views:
1. **Lobby:** at LobbySpawn looking at the TrainingPortal, then from the centre looking at the JUSTICE pedestal.
2. **Metropolis:** the SW spawn yard looking across the café and bench plaza, then from a rooftop looking down the avenue.
3. **Kahndaq:** the souk at ground level, then the plaza looking out across the village at 250–500 studs.
4. **Batcave:** first-spawn arrival as a new player, plus a lobby-portal replay.

What to check:
- **Shadows:** the cones, bins, vases, amphorae and sacks lose only their tiny contact shadows. Benches, tables, awnings, lamps and trees keep theirs.
- **Kahndaq distance:** walk from 600 studs out toward the clutter, with no visible LOD pop or faceting. Structural pieces are unchanged.
- **Swinging:** Spider-Man and Batman in Metropolis, with anchors and landings as before.
- **Combat hits:** melee and projectile hits next to benches, bins and lamps. Craters and dust now sit on the street under small props instead of on top of them.
- **Camera:** the shoulder camera against buildings and props.
- **Lobby interactions:** every ProximityPrompt (hero consoles, shop, deployment, spectator, map caption) and the TrainingPortal trigger.
- **Tutorial:** Batcave arrival and the exit through `TutorialExit321` back to the lobby.
- **Output:** no new warnings.

## Found during the pass (not changed)

- **Stray imports:** `workspace.B322_Water` (12 MeshParts) and `workspace.B322_Shell` (35 MeshParts) sit at the workspace root around (-100, 220 to 1320, 150), spanning about 2,100 × 1,500 × 1,600 studs over the lobby and Metropolis. They are unanchored and CanCollide, with SurfaceAppearances and fresh `RBX_ReimportId` attributes. No script references them, and they use different mesh ids from `TrainingGrounds.Shell` and `TrainingGrounds.Water`. In Play they would fall through the lobby. They are probably another agent's re-import and must be removed or placed before any playtest.
- **Batcave preload gap:** the Batcave spec's `Preload322` world-ready step (08 §7.2) is not implemented. `TrainingGrounds` has no `Preload322` attribute, and LoadingScreen310 preloads only its textures. A new player's first view can still show Batcave meshes arriving.

## Next candidates (not done)

1. **Batcave PersistentPerPlayer**, as designed above. This is the largest memory win left for returning players.
2. **Metropolis visual layer:** 468 non-colliding ground, skyline and building meshes stay queryable with Default collision, and 1,374 meshes stay Precise. CanQuery off plus Box, and Automatic, need an A/B in Play for FX placement, seams and sky silhouettes.
3. **Kahndaq draw calls:** 1,155 unique meshes for 2,069 MeshParts. Merging or reusing them is art-side work.
4. **Lobby fill lights:** 12 overlapping lights at Range 60. This needs an owner visual sign-off.
