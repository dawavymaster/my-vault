---
title: "Integration 322 - Batcave as built in Studio"
tags: [maps, batcave, training-grounds, integration, studio, lighting, collision, budgets]
date: 2026-10-22
status: integrated-edit-mode
---
# Integration 322: the Batcave as built in Studio

Related: [master brief](00%20Batcave%20322%20-%20master%20brief.md) · [07 Lighting](07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md) · [08 Gameplay and acceptance](08%20Gameplay,%20tutorial,%20collision,%20performance%20and%20acceptance.md) · [Figma art](Figma%20art.md) · [Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md)

The replay log for every Studio change, with times, is `Blender/Batcave322/Integrate/INTEGRATION_LOG.md`. Every build step is a Luau file in `Blender/Batcave322/Integrate/lua/`, run from an Edit-mode `execute_luau` with `loadstring(HttpService:GetAsync("http://127.0.0.1:8322/Integrate/lua/<file>.lua"))(args)`. Port 8322 serves the `Batcave322` folder with `python -m http.server`.

## 1. How the meshes got in (the import route)

- The game Studio's **Import Preview opened blank**. This is the known symptom above about 6 GB of Studio memory ([Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md)).
- Workaround that needs no save or restart:
  1. Launch a **second Studio** on an empty place, `%TEMP%\b322i\B322Import.rbxlx`, written as a minimal rbxlx and opened with `RobloxStudioBeta.exe "<file>"`.
  2. Import each FBX there with Import 3D. It uploads the meshes and SurfaceAppearance maps to the owner's account.
  3. In that Studio, dump every MeshPart's `MeshId` and SA map ids to `Integrate/ids/<Group>.json` (POSTed to a localhost receiver on 8323).
  4. `Integrate/tools/make_build.py <Group>` merges `truth.json`, `manifest.json` and the ids into `Integrate/build/<Group>.json`.
  5. In the game Studio, `build_visual.lua (G, I0, I1)` recreates each MeshPart with **`AssetService:CreateMeshPartAsync`** (CollisionFidelity Box, RenderFidelity Automatic).
- **Per-part settings:**
  - Size = truth; CFrame = (truth centre + MapOffset) × `Angles(0, π, 0)`. The 180° yaw is still needed: without it the shell's inward normals face away.
  - Anchored; CanCollide, CanTouch and CanQuery false; CastShadow per the manifest.
  - Material and colour per the manifest. SurfaceAppearance comes from the uploaded maps; Neon and Glass parts get none.
  - Attribute `B322 = <Group>`.
- Display quads (`*_Display`) are not built. Screens get Part carriers instead.
- **Computer-use gotchas:**
  - Windows' TextInputHost grabs the foreground after a clipboard paste into a file dialog, which blocks further clicks.
  - Clicking the path autocomplete suggestion opens the file directly.
  - A mis-click on File > Recent opens another place in a new Studio process.

## 2. What is where (workspace.TrainingGrounds, MapOffset (6000, 0, 0), ModelStreamingMode Persistent)

| Child | Contents |
|---|---|
| `Anchors` | Spawn (0,11,72) -Z; ExitPortal (0,11,86) -Z; Dummy1-3 per master 15.1; Joker (0,3,14) +Z (tutorial). All KeepOnRebuild |
| `TutorialExit321` | moved with ExitPortal to world (6000,16.4,86) (KeepOnRebuild, tutorial-owned) |
| `Shell` | 35 rock MeshParts (cave, ceiling, abyss, column, spires, foreground shards, 587 stalactites, 70 stalagmites) |
| `Structure` | 74 MeshParts (deck, balcony, causeway, west wing, gantry tower, lighting truss, LEDs) |
| `Computer` | 31 MeshParts (terrace, alcove, pylons + lamp globes, console, chair, racks, crane, cables) |
| `Vehicle` | 48 MeshParts (tunnel ring + bore + ring lights, driveway, turntable with emblem, bridge, parked BM257 Batmobile; static) |
| `VaultPenny` | 73 MeshParts (44 + 29 clones: 5 pods, 2 gadget boards, cases, bench, truss, floods, the penny + cradle) |
| `Water` | 12 MeshParts (four fall lips/crests, plunge rock, W4 shelf + pool, abyss plane) with scrolling ripple Textures |
| `PennyLedge` | 7 MeshParts (rock outcrop, wet west face, steel deck Y 15, frame, railings, LEDs, stalagmites) built during integration |
| `Collision` | invisible proxies `C322_<Group>_<name>` from every group's collision.json (rotation conventions normalised in `make_collision.py`, self-checked), plus `C322_Fix_*`; attrs Group, Role; 13 carry `SwingTarget=true`; map attr `CollisionCount322` |
| `Light322` | `Lights` (26 Lights in anchor Parts, attrs LightId/Tier/BaseBrightness/Shaft) and `Shafts` (S1-S7: crack sliver, Core + Halo beams, dust on S1-S5) |
| `Screens322` | 13 Bat-Computer + 6 vault SurfaceGui carriers with the Figma art; L07 SurfaceLight on Scr_S0 |
| `WaterFX322` | W1-W4 falls (rig, attachments, 16 beams, emitters, roar loops), Abyss (reflection streaks, fog banks, glints, wash loop), Drips (shared emitters + plinks, `Tips` JSON attr) |
| `VaultMannequins` | 5 R6 Batman suits (Arkham Origins, BVS, New-52, DCAU, BTAS) in the pods, scale 1.3, static, dead hidden Humanoids, attrs B322Mannequin / NotTargetable |

Removed: `TempFloor322` (the deck floor exists) and `SwingCeiling321` (the lighting truss is a swing target).

## 3. Scripts

| Script | What |
|---|---|
| `StarterPlayerScripts.BatcaveAmbience322` (NEW LocalScript) | the one client owner of the cave (section 4). Disk copy: `RobloxGames/StudioBackups322/BatcaveAmbience322.lua` |

No existing script was edited. The tutorial scripts (`Tutorial321`, `TutorialClient321`, `RS.SpiderCombat.Tutorial321`) belong to the tutorial agent.

## 4. BatcaveAmbience322 (client)

- **Zone:** local box X -210..350 (the tunnel runs to x 343), Y -110..190, Z -200..160; exit only when 8 studs outside. Polled at 4 Hz; one Heartbeat only while inside.
- **Lighting (claimed with ch07's "still ours" rule):**
  - ClockTime 0, Brightness 0.6, Ambient and OutdoorAmbient (26,30,44), ExposureCompensation 0.4, EnvironmentDiffuseScale 0.25, EnvironmentSpecularScale 0.5.
  - Low tier: Ambient (32,36,52), Exposure 0.5.
  - Values equal to `Tutorial321.Lighting` are never adopted as the restore baseline, so the two writers cannot leave cave light in the lobby.
- **Atmosphere** `B322_Atmosphere`: Color (58,52,96), Decay (26,24,44), Density 0.46, Haze 2 (Low: 0.40 / 1.6).
- **Sky:** `B322_Sky` keeps the default textures with stars and celestial bodies off.
  - Measured: a black custom skybox turns the Atmosphere black and flattens all depth.
  - The default night sky gives the navy-violet haze of ref4.
- **Post effects:**
  - `B322_Grade` (contrast 0.12, saturation -0.12, tint (235,240,255)).
  - `B322_Bloom` (0.35, size 24, threshold 1.25; Medium 0.25; off on Low).
  - Bloom, SunRays, DepthOfField, CrossroadsArtGrade, CrossroadsSoftBloom, UniverseGrade083 and TutorialGrade321 are disabled while inside and restored on exit.
- **Reverb:** AmbientReverb = Cave.
- **Cinematics:** while the camera is Scriptable or `Cinematic101Active` is set, the re-assert, flocks, drips, creeps and the failing lamp pause and the loops duck to 35%. They resume 1 s after.
- **Quality tiers:** SavedQualityLevel 1-3 Low, 4-7 Medium, 8-10 or Automatic High.
  - Emitter rates × 1 / 0.75 / 0.5; dust 1 / 0.6 / off.
  - Halo beams off on Low; water beams by their Tier attribute.
  - MedHigh lights off on Low; shadows 5 / 2 / 0.
  - Bloom off, drips off and the ripple static on Low.
- **Life:**
  - Shaft breathing and pass-over dips.
  - Bat flocks: Catmull-Rom over 4 paths, first at 25-40 s, then every 55-120 s; a flock crossing a shaft dips it.
  - Drips every 3-7 s from a tip within 80 studs, with a gravity-matched plink.
  - Creep one-shots every 14-40 s, at least 50 studs away.
  - Failing gantry lamp L16. ReducedFlashes = the player attribute `HitFlash == false`.
- **Screens:** attribute-driven animation at 30 Hz: scroll, rotate, sprite frames, sweeps, pulses (≤ 1 Hz), meters, bars, clock, satellite track.
- **Audio:**
  - Cave bed 273398061 (2D).
  - Computer hum and vault hum 4799902395.
  - Roars A03 9120550276, A04 9120550180 @0.93, A05 9120549346, A06 9116496316, abyss wash 9120549337 @0.55.
  - Drips 9126181980 / 9126179016 / 9120510269.
  - Bats 9125386815 and 117491181431951; creaks 9126282474 / 9126282061.

## 5. Lights (28 of 28; 5 shadowed of 5)

- **The 26 in `Light322`:**
  - Shaft spots L01-L06 on the shaft axes, about 40 above their targets (shadowed: L01, L04, L05).
  - L08 console glow, L09/L10 pylon lamps, L11 causeway LED fill, L12 deck fill (0,40,32) at 1.6, L13 rim from the north, L14 front fill.
  - L15/L16 gantry downlights, L17 tunnel kicker, L18/L19 tunnel inner.
  - L20 vault flood (shadowed), L21/L22/L22b pod lights, L23 penny warm fill, L24-L26 fall-mist glows.
- **L07:** screen-wall SurfaceLight on `Scr_S0` (shadowed).
- **L27:** `TutorialExit321.Glow321`.
- **Shafts S1-S7:**
  - Beams run from the Shell's modelled ceiling cracks (`light_cracks_for_ch07`) and fade out by Y 18 over the deck and turntable, Y 30 over the causeway, Y 42 over the penny.
  - Widths are 1.6× chapter 07's, because the haze swallowed the thinner ones.

## 6. Sight lines vs the references

Edit-mode captures with the zone lighting previewed (applied and restored by `preview_lighting.lua`), side by side with each reference:

| View (master 15.4) | File | Reads |
|---|---|---|
| Spawn → ref4 | `Blender/Batcave322/Integrate/compare_spawn_vs_ref4.jpg` | computer wall centred and brightest, causeway stairs leading up, light shafts from above, falls left and right, penny far left, gantry right |
| East → ref3 | `compare_east_vs_ref3.jpg` | concentric tunnel ring lit from inside, driveway into it, Batmobile on the turntable, W4 fall left of the ring, vault pods beyond |
| Vault → ref2 | `compare_vault_vs_ref2.jpg` | five glass pods with cyan rings and suits, wall screens, gadget boards, foreground railing |
| West → ref1 | `compare_west_vs_ref1.jpg` | copper penny on its ledge at left, falls behind, shafts, alcove centre, gantry right |

**PennyLedge was built during integration.** No group had built the ledge, so the West bridge ended in mid-air. A helper built it headless: `Blender/Batcave322/PennyLedge/out/`. Its textures reuse the Shell and Structure SurfaceAppearance ids by material key.

## 7. Budgets (Edit census, `Integrate/lua/census.lua`)

| Item | Used | Budget |
|---|---|---|
| Triangles (manifests) | about 660k (Shell 259k, Structure 162k, Vehicle 79k, VaultPenny 71k with clones, Computer 45k, PennyLedge 22k, Water 22k) | 650k |
| MeshParts | 280 | 260 |
| Lights / shadowed | 28 / 5 (includes TutorialExit321.Glow321) | 28 / 5 |
| ParticleEmitters / live estimate | 26 / about 806 at High | 40 / 2,500 |
| Beams | 32 | 60 |
| Looping sounds | 5 placed + 3 client | 14 |
| Collision proxies | 355 (`CollisionCount322`) | |
| Visual parts with collide, query or touch | 0 | 0 |

## 8. Known gaps

- The Structure FBX's own zfight report shows ZFIGHT 214 / NEAR 172. The areas are tiny (balcony rails, tower frame, total about 4 sq studs), but this fails the brief's 0/0 target. The Structure builder needs to fix it in Blender.
- Over budget: MeshParts 280/260 and triangles about 660k/650k. The extra 20 parts are the vault clones; the GPU cost is small, because clones share meshes.
- The Figma vault plates still to come (bench, tablets, lectern, portal glyph) show as plain dark plates. The VFX sprites P1-P8 and T6 are procedural PIL stand-ins.
- **Void safety:** the deck perimeter is guarded. Elsewhere the edge sweep still reports a handful of open samples at box corners.
- **GroundGuard311** returns any off-deck faller to their last safe ground. It triggers when the player falls faster than 40 st/s with no CanCollide ground within 400 studs; the abyss rock and water have no collision, so it fires within about 0.3 s. It does not return them to Spawn as chapter 08 asked; record this or change it if the owner wants.
- **Zone lighting:** the tutorial client still applies its own table (`Tutorial321.Lighting`, ClockTime 12 etc.). BatcaveAmbience322 overrides it and never restores to it. The tutorial agent should stop writing Lighting/Atmosphere/Grade in the Batcave.
- **Not verified:** everything above is Edit-mode only. Particles, bat flocks, audio, the tier switching and the tutorial flow still need the lead's Play test. Waterfall texture scroll direction and the drip/plink timing are also unverified.

## 9. Polish pass 322p (2026-10-22)

The owner asked for more rock contrast, visible stalactites, warm accents and a closer match to the references. Full detail is in INTEGRATION_LOG items 30-36.

- **Warm accents** (lights swapped, still 28 lights with 5 shadowed):
  - pylon lamps warm white;
  - sodium amber under the causeway stairs and the gantry;
  - a copper shaft and fill on the penny;
  - a vault bench lamp;
  - a warm tunnel far glow.
  - Matching warm Neon on the globes, lenses, floods and penny uplights.
- **Stalactites:** three cool "spike spill" point lights now sit inside the stalactite clusters over the alcove, the causeway and the tunnel mouth (they replace the abyss glint, the console glow and the second pod light). The atmosphere is thinner (0.40), so the spikes are not swallowed by haze.
- **Rock:**
  - Darker flat ambient (16,18,26) with image-based diffuse and specular at 0.8, which gives directional relief and sheen.
  - Per-chunk SurfaceAppearance tints (ceilings cooler, walls mauve, abyss darker).
- **Pending:** higher-contrast rock texture sets were uploaded but are not yet approved by Roblox. `Integrate/lua/polish_322p.lua` swaps them in only once they preload; re-run it later.
- **Bats:** a new bat flock sheet was uploaded because the first one stayed unapproved. The client picks whichever sheet loads.
- **Comparisons:** `Blender/Batcave322/Integrate/compare_polish_*_vs_ref*.jpg`.
