---
title: "Battle Beast Ultimate 324 — C4 VFX and lighting"
tags: [battle-beast, thragg, ultimate, cutscene, phase-b, chapter, vfx, lighting, non-mesh, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C4 — VFX and lighting

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · precedent [Spider-Man 323 C4](../../Spider-Man%20Ultimate%20323/chapters/C4%20Webs%20VFX%20and%20lighting.md) · [Owner preferences](../../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [VFX and animation compliance checklist](../../../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md) · [Invincible 324 upgrade](../../Invincible/Upgrade%20324.md)

This chapter specifies every effect, every prop motion and every light in "WORTHY ADVERSARY" so that a Studio integrator can type it in without a creative decision. It covers the sun (where it sits, how G1 finds the `ClockTime` and latitude that put it there, and the far non-mesh flare that stands for it on screen), the lighting, atmosphere, post and per-shot grade, the two actor lights and the one FX light, the two warm flashes, and all fifteen effect families the chapter plan names (FX-SUN, FX-VAULT, FX-LAND1, FX-WIND, FX-SPRINT, FX-LAUNCH, FX-DIVE, FX-SLOW, FX-CLASH, FX-BOOM, FX-PILLAR, FX-CRASH, FX-LAND2, FX-ROAR, FX-SETTLE). It also covers the solid props that move (torn rocks, heaved slabs, the cracked column, the two craters) and gives the complete `LAYERS`, `PRESETS`, `fx`, `props`, `sky`, `grade`, `light` and stage-lighting data. Every effect is a ParticleEmitter or Beam with a real 3D origin. Every texture id already exists in the place. Nothing is white and nothing reads as red.

**How to read it.** Each table gives real t (the server clock, 0–18.00) and τ (the body clock of brief §8.2). Bodies, bursts, streams, prop tracks and the FX light run on τ. Cuts, the flashes, the grade, FX-SUN's per-shot size and the screen layers run on real t. Up to 6.40, τ = t. In the slow window, τ follows the rate map: 6.60 → 6.5100, 8.25 → 6.6750, 8.50 → 6.7000, 8.75 → 6.8375. The hit-stops are τ 7.0875 (real 9.0000–9.0500) and 7.3375 (real 9.3000–9.3667). After 9.3667, τ = t − 2.029167. That offset is 121.75 frames, so τ values after the holds sit on quarter frames. This is exact, not rounding, and C7's conversion table carries the same numbers. Coordinates are in arena space A (brief §4.1), with K = (0, 28, 0), L = (0, 0, 16), X = (0, 0, −24), L2 = (1.0, 0, −11.5) and Rim = (0.6, 0, −18.5). Values that another chapter owns carry the brief's nominal value and a hand-off mark: ⟂C1 camera, ⟂C2 Battle Beast's body, ⟂C3 the opponent and contacts, ⟂C5 audio, ⟂C7 code, ⟂C8 QA.

## 1. Palette and rules

### 1.1 What an effect may be here

1. **Every effect is spatial non-mesh** (owner 2026-10-17; brief §1.2-4). Effects are ParticleEmitters (some flipbook) and Beams on invisible anchored carrier Parts (Size 0.2, Transparency 1, CanCollide, CanQuery and CanTouch false, CastShadow false), or on Attachments of those carriers, exactly as `SpiderFX323U.carrier`. No Trail instances: 323 R-47 replaced them with composer-sampled Beam ribbons, and this cut needs no limb smear at all (§4.9 explains why).
2. **Solid things are props and stay meshes.** These are the 281 `BB281_Slab*`, `BB281_Debris1/3/4`, the two `BB281_PillarCrack` variants and the `BB281_Crater` group. They move only along authored τ tracks (§5) and never stand in for an effect. The 281 mesh effects (RoarCone, ShockRing, ImpactStar, DustWall, SandBlast, HeatShimmer, RageEyes, Dust, ShatterRing) are not used. Their manifest "non_mesh" notes were mined for colours and speeds (receipt R6).
3. **Lights.** Only PointLights, at most three at once: Battle Beast's warm key, the opponent's sun rim and one FX light. Brightness never exceeds 2, range never exceeds 28 and shadows are off.
4. **Screen layers.** Only the director's: vignette, the two warm flash frames, letterbox, subtitles and fade. There is no BillboardGui and no screen-space flare. FX-SUN is a 3D particle far along the sun direction (§2.4), not a GUI sticker.
5. **No comic treatment.** No halftone, star, crack-squiggle or word textures. `HA_*`, `VFX_impact_burst`, `VFX_magic_circle`, `VFX_ground_cracks`, `sunburst`, `star4` and `impact_spikes` are banned here.

### 1.2 Warm, never white, never red

The brightest colour on screen is pale tawny (255, 232, 190). The sun disc is drawn with normal blending (LightEmission 0) in exactly that colour, so it can never add up to white (§2.4). Hit cores use LightEmission ≤ 0.35 at transparency ≥ 0.2. Against the bright sky behind K, each ring has a **darker warm twin** (rim brown 112, 84, 56, LightEmission 0). This gives value contrast without adding light. It is the "bright thin ring plus darker soft ring" that the Invincible 324 air boom already uses, recoloured from cold air into sand ([Invincible 324 upgrade](../../Invincible/Upgrade%20324.md), the 274.00 and 276.00 receipts).

| Role | RGB | Hue / sat | Where |
|---|---|---|---|
| Sun core, hit core | 255, 232, 190 | 38.8° / 0.25 | FX-SUN core, `flareCore` |
| Flare, flash frame | 255, 214, 160 | 34.1° / 0.37 | `flareRays`, sun halo, the 9.00 and 9.30 frames |
| Pale ring | 255, 226, 180 | 36.8° / 0.29 | `ringBright`, `ringAcross` |
| Dark warm rim | 112, 84, 56 | 30.0° / 0.50 | `ringDark`, `ringAcrossDark` |
| Warm air | 246, 226, 196 | 36.0° / 0.20 | crescents, wakes, roar sky ring |
| Sand-light sparks | 255, 226, 170 → 232, 176, 104 | 39.5° → 33.8° | `sparkSand`, `sparkDisc` |
| Sand dust | 214, 170, 118 | 32.5° / 0.45 | every dust layer (the manifest's SandDust) |
| Airborne dust | 226, 196, 150 | 36.3° / 0.34 | `domeShell` |
| Grains | 232, 204, 160 | 36.7° / 0.31 | `grain`, roar grains |
| Stone grit | 199, 153, 107 | 30.0° / 0.46 | `grit`, `chips` (the manifest's Stone) |
| Stone dust | 210, 172, 128 | 32.2° / 0.39 | column peels, pillar burst |
| Sand dark | 150, 108, 72 | 27.7° / 0.52 | `ringGroundDark` |
| Motes, haze, drift | 255, 220, 170 / 220, 190, 150 / 226, 200, 160 | 35.3° / 34.3° / 36.4° | ambient air |

**QA-VFX-07, run offline on every colour in this chapter** (`check.py`, receipt R12): every emitter colour, light colour, flash frame, vignette tint and atmosphere colour has a hue between 24° and 40°, or a saturation below 0.35. None fails. The probe did fail four inherited values, and none of them is used:

- 281 `Debris2` red-brown rock, 158, 87, 56 (18.2°, 0.65);
- 323 `metal`/`shed` spark tails, 220, 90, 40 (16.7°, 0.82);
- 323's ReducedFlashes vignette pulse, 60, 20, 20 (0°, 0.67);
- 281's Atmosphere Decay, 160, 64, 46 (9.5°, 0.71).

### 1.3 The texture bank (ids already in the place)

Only two module tables are used. I read both from the 2026-10-22 place audit dump (`Blender/_audit/src/ReplicatedStorage.SpiderCombat.VFXTextures181.module.lua` and `…VFXTextures165.module.lua`; same content as `Blender/Cine189/src/`). `VFXTextures165` is live: `HeroFX324J` requires it for the Invincible booms installed today. I viewed every texture below on one contact sheet (`tex_sheet_c4.jpg`, receipt R5).

| Key | Id | Table | Job here |
|---|---|---|---|
| `VFX_flare` | 112302757110696 | 181 | `flareRays`, sun rays (four soft spikes) |
| `VFX_shockwave_ring` | 138379578608249 | 181 | `ringGround`, `ringGroundBig`, `shockFront`, `roarRing` |
| `VFX_smoke_flip4x4` | 86117271417708 | 181 | `dustFront`, `dustWall`, `dustColumn`, `roarSheet` (1024², Grid4x4, OneShot) |
| `VFX_smoke_puff` | 136510543292223 | 181 | `dustPuff`, `domeShell`, `peel`, `stoneDust`, `haze` |
| `VFX_spark_dot` | 118726235410111 | 181 | `grain`, `motes`, `trickle`, `sandShed` |
| `VFX_spark_streak` | 82565522853558 | 181 | `sparkSand`, `sparkDisc`, `roarGrains` |
| `VFX_wind_strip` | 102376697308765 | 181 | `windBody`, `drift` |
| `orb` | 73349951915107 | 165 | sun core and halo, `flareCore` (soft disc, no spikes) |
| `ring_sharp` | 136952006533682 | 165 | `ringBright`, `ringAcross` (bright thin rim) |
| `ring_soft` | 84375515243382 | 165 | `ringDark`, `ringAcrossDark`, `wakeRing`, `roarSky` |
| `crescent_thin` | 101608434478989 | 165 | `crescent`, `crescentDisc`, `wakeCres` (the owner's curved shapes) |
| `rocks` | 132643335378332 | 165 | `grit`, `chips` (a cluster of pebbles per particle: the fine debris family) |
| vignette | 73347925956974 | `SpiderDirector323` | director vignette (unchanged) |

These total 13 ids. `cloud_puffs_2x2` (cartoon cumulus), `smoke_a/b` (too wispy for sand) and `shock_ring` (an inner echo that reads as a scanner) were viewed and rejected.

### 1.4 Spaces

| Space | Mechanism | Used for |
|---|---|---|
| **A** (arena, static) | The carrier sits at `A * pos` and its emitters are world-space. A replaces 323's train frame, so the train headwind and the T/W split collapse into one static frame (⟂C7: `F = A` constant, `space = "arena"`). | landings, launch, crater, ground rings, column peels, pillar, wind, motes |
| **Contact** | Captured once at the burst τ from C3's contact point (`C.ContactPoint("K-05"/"K-06", τ)`) and held | clash and boom stacks |
| **Body** | The carrier is placed at a witness every frame; `align = "velocity"` uses `C.Velocity` (analytic, never a frame difference). Particles are world-space and do not inherit velocity. | vault air, rise and dive air, wakes, fall streak, skids |
| **Sky** | Placed every frame at `camera.Position + Ŝ·D` (§2.4) | FX-SUN only |

A burst captures its anchor once (323 rule). The boom sparks therefore stay at K while the opponent is driven to X. Every `dir` in the data is a direction in A.

### 1.5 Clocks, slow motion and hit-stops (the FX-SLOW contract)

| Runs on | What |
|---|---|
| τ | bursts (half-open window (prev, cur], LATE 0.25, re-arm on rewind), stream windows and rate keys, prop tracks, the FX light curves |
| real t | cuts, the grade (§3.6), the two flashes, FX-SUN size keys, the vignette and fade |
| particle `TimeScale` | `C.Rate(t)`: 1, then the smootherstep ramp to 0.1 over 6.40–6.60, 0.1 to 8.50, the ramp back over 8.50–8.75, **0.05 inside each hold**, written only on change (323 R-52, re-keyed to our rate map) |

Four rules make the slow motion one consistent world:

1. **Everything physical slows together.** Every burst and stream is time-scaled by default. Particle gravity (`Acceleration`) and drag act on particle time, so a grain thrown at 6.20 freezes on the same arc as the rock beside it (§4.5). Only FX-SUN is exempt (`timeScaled = false`): the sun does not slow down.
2. **Stream rates are authored per τ-second.** If G1 shows that the engine does not slow emission with `TimeScale` (the official reference only says TimeScale "controls the speed of the particle effect"; receipt R11), FX multiplies `Rate` by TimeScale every frame. Without that, the 2.35 s slow window would hold ten times the particles and break §7's budget (323 OQ8 / R-52).
3. **Holds freeze the world, not the light.** At TimeScale 0.05, each hit stack holds its birth frame through the 3- or 4-frame hold, then blows out on release. The FX light holds its peak, because τ is frozen. The flash and the shake run on real t (brief §8.1). Prop tracks are functions of τ and do not move during holds, as QA-ANI-19 requires for bodies.
4. **Some rows wait for the hold to end.** A row timed one frame after a hold (τ 7.1042 and 7.3542) fires on the first frame after release. The dark rings use this, so they open as the hold ends: contact, freeze, then release.

The checklist's TIMING-03 and TIMING-04 (hit-stop ≤ 2 frames; slow motion ≤ 1 s) conflict with the brief's locked 3/4-frame holds and 2.35 s window. The brief wins (§11.1). Conflict 3 records it.

### 1.6 Phases and dissipation

The owner-liked construction (2026-10-14: layered curved shapes, expanding rings, a brief bright release, quick dissipation) maps onto five phases with unequal lengths. I took the ranges from the VFX research library's proposed recipe and checked them against the owner contact sheets (receipts R1 and R2):

- **gather:** the dive wakes and the rise wakes, 0.1–0.4 s;
- **release:** flare and ring, 0.07–0.12 s and 0.20–0.36 s;
- **carry:** crescents and sparks, 0.14–0.26 s;
- **residue:** dust, 0.6–1.8 s, dimmer and slower, never re-expanding;
- **clear.**

Every impact layer is gone within 2.0 τ-seconds of its moment (CLEANUP-01). Two kinds of thing live longer, and both are props: the craters stay until the restore under black at 17.80 (CLEANUP-01's exception for a crater framed by the aftermath shot), and so do the torn rocks once they have landed (§5.6). The longest particle residue is the arena dust wall (1.3–1.8 s from τ 7.5708).

### 1.7 VFX Forge

Forge is an authoring bench, not a runtime. Phase C previews each PRESET in Forge in Edit mode using only the ids of §1.3, then types the resulting native property values into `BeastFX324.PRESETS`, keeping this chapter's counts, lifetimes and colours as limits (323 R-02). No Forge module ships and no `EmitModule` call is made. The installed runtime has no `Clear`, and "Finished" does not mean "residue gone" (`13 Tools and Plugins/Plugin Training/Forge installed-runtime compatibility.md`).

## 2. The sun

### 2.1 Direction (locked by the brief)

Toward the sun: **Ŝ_A = (−0.891, 0.454, −0.023)** in A; **Ŝ_R = Ŝ_W = (−0.741, 0.454, −0.494)** in R and world. R is unrotated, so the world direction equals the R direction. Elevation is 27.0°. The azimuth is the A −x side, 1.5° toward A −z, so the sun stands behind the clash for every lens on the +x side (brief §4.1 screen-direction law). Shadows fall toward A +x, which is toward those lenses: the fighters are backlit. That is the comic's light, and §3.3's key light exists because of it.

### 2.2 `ClockTime` and `GeographicLatitude`: the plan

Roblox places the sun from ClockTime and GeographicLatitude; there is no date property, and `Lighting:GetSunDirection()` returns the result (official reference, receipt R11). The vault has exactly one measurement of that model: 323's G1 read **(−0.948, 0.100, 0.301) at ClockTime 17.6 and latitude 41** (323 build log, "Measured constants"). I fitted the standard spherical sun to it (east = −cos δ sin H; up and north are the latitude rotation of (sin δ, cos δ cos H)). It gives a fixed declination δ ≈ −9.3° and hour angle H ≈ 73.9° at 17.6. Solving that model for Ŝ_W gives:

- H = 48.7°, so **ClockTime ≈ 15.9** if the hour angle advances 15° per hour;
- **GeographicLatitude ≈ −61.3** (a southern latitude).

A northern latitude cannot put a 27° sun on the north side of the sky (R −z is north in Roblox, as 323's measurement confirms), whatever the hour, because the fitted declination is negative.

This is a **planning estimate from one data point**. Neither the 15°/h assumption nor the fixed declination has been verified, so G1 searches instead of trusting it. Each value is also a calibration knob: G1 may move both freely, and the brief's 5° gate is the only acceptance. If the engine clamps or rejects negative latitudes, G1 searches 0 to 90 as well, and the fallback below applies.

### 2.3 G1 sun-measurement procedure (Edit harness, one atomic call, no Play)

1. Snapshot the 14 Lighting properties of §9.4 (`SAVED`).
2. **Coarse sweep:** latitude −90 to 90 in steps of 2, ClockTime 0 to 24 in steps of 0.1 (21,931 samples). Set both, read `GetSunDirection()`, and convert it to A with `CFrame.Angles(0, math.rad(-33.69), 0):VectorToObjectSpace(d)`. Score the angle to Ŝ_A.
3. **Fine sweep** around the best coarse cell: latitude ±2 in steps of 0.25, ClockTime ±0.2 in steps of 0.01.
4. Prefer, in this order: angle ≤ 5° (the brief's gate); then elevation within 25–30°; then ClockTime in 13–18. The last preference keeps the "late afternoon" story honest if two solutions tie.
5. Restore the snapshot in the same call. Log to `06 Build log.md`: best (ClockTime, latitude), the measured Ŝ_A, the angle error, the elevation and the azimuth, plus the result at the planning estimate (15.9, −61.3), which tests the fitted model.
6. **Pass** if the error is ≤ 5°. Write the two values into `BeastStage324`'s look (§9.4: `ClockTime = G1`, `GeographicLatitude = G1`).
7. **Fallback** if no setting reaches 5°:
   - FX-SUN keeps the authored Ŝ_A, because the S04 composition and QA-CAM-10 are built on it.
   - The Lighting sun takes the closest setting found.
   - If the shadow direction is more than 10° off, Battle Beast's key light is re-aimed so his front still reads.
   - Report it under FOUND. Brief §11.3 makes the measured value win for shadows, not for the flare.

The same harness call also records three facts the chapter depends on. Each is open until measured:

- whether `SunRaysEffect` renders with `Sky.CelestialBodiesShown = false` (§2.5);
- whether `TimeScale` slows emission (§1.5);
- whether a particle at the FX-SUN distance is visible through the Atmosphere (§2.4).

### 2.4 FX-SUN: the far non-mesh flare

**Why our own sun.** The Battle Beast 281 sky was never uploaded (`BeastStage281.lua` header: "the manifest's 6-face two-moon skybox (tex/BB281_Sky*) is not uploaded"; `filer281.lua` maps no sky texture). The stock sky's own sun disc is `rbxasset://sky/sun.jpg` at a 21° default angular size, a white disc. So the stage hides Roblox's sun and moon (`CelestialBodiesShown = false`, as 281 did) and draws the sun as three camera-facing particles placed along Ŝ.

| Layer | Texture | Angular diameter | Colour | Transparency | LightEmission | Job |
|---|---|---|---|---|---|---|
| `sunCore` | `orb` | 2.4° | 255, 232, 190 | 0.12 | **0** (normal blend) | the disc: the brightest thing in the cut, and it cannot exceed its own colour |
| `sunHalo` | `orb` | 10° | 255, 214, 160 | 0.72 | 0.15 | the warm glow that makes the sky "hot" around it |
| `sunRays` | `VFX_flare` | 16° | 255, 226, 184 | 0.80 | 0.10 | four faint spikes: the comic's flare, kept quiet |

**Placement.** A new FX row kind `sky` (⟂C7). After the composer sets the camera each frame, FX places one carrier at `cam.CFrame.Position + Ŝ_W·D`, with **D = 300 studs**. The three particles are emitted once at `new()`:

- lifetime 30 s, speed 0;
- `LockedToPart = true`, `timeScaled = false`;
- Studio-only QA gate `BeastQA324FX = false` hides them.

Because the distance is fixed, the angular size is constant on every lens. Sizes are 2·D·tan(θ/2): core 12.6, halo 52.5 and rays 84.3 studs. The carrier is depth-tested at 300, so the colosseum arcade (r ≤ 86 from the centre, at most 144 from any lens) and the column tops pass in front of it. The colosseum occludes the sun naturally, which gives the S04 orbit real parallax. No mesa reaches 27°: the nearest along the azimuth, R (−645, 150 high, −403), subtends 11°.

**Per-shot size (real t keys).** These multiply all three layers; the official reference says Size changes apply to live particles (receipt R11).

| Shot | Sun in frame? (⟂C1) | Size × | Why |
|---|---|---|---|
| S01 | no (lens looks +z) | 1.0 | — |
| S02 | yes, beside the apex | 0.85 | authority; the foe must not sit in the halo (keep ≥ 6° between the halo edge and his head, ⟂C1) |
| S03 | at the frame edge while pulling back | 1.0 | — |
| S04 | **yes, between them (QA-CAM-10)** | 1.15 | the comic flare; the core stays 2.8° wide and the gap between the fists stays readable |
| S05 | near the top edge | 1.0 | — |
| S06–S08 | usually out of frame | 1.0 | — |
| S09 | behind his shoulder | 1.0 | the final image |

**Readability.** The core is 2.8° wide in S04: about 6 % of a 50° frame height. The halo at transparency 0.72 tints the sky; it does not block it. QA-CAM-10's probe uses Ŝ_A projected through the lens (⟂C8). On Low the rays layer is dropped. With ReducedFlashes nothing changes, because the sun does not flash.

**If G1 finds the particle invisible at 300** (atmospheric fade, or an unknown distance cull): first try D = 160. If that still fails, replace the three particles with three FaceCamera Beams. Each Beam is two attachments on the carrier, 2·size apart along the camera's up axis, with `TextureMode = Stretch`, `TextureLength = 1` and the same texture and colours. That is still non-mesh. Open question 2.

### 2.5 Sky, atmosphere, sun rays

- **Sky `BeastSky324`:** `CelestialBodiesShown = false`, `StarCount = 0`, with stock skybox faces. If G1 finds a `Sky` filed under `BattleBeast281Assets` (or `…/Ruins`), it is cloned instead, still with celestial bodies hidden. Only then do the two baked moons exist, over A +x (R (0.55, 0.44, 0.71) gives A (0.85, 0.44, 0.29)), behind the +x lenses. **Without that Sky there are no moons**, and C1's backdrop audit must not plan on them (conflict 1).
- **Atmosphere `BeastAir324`:** Density 0.38, Offset 0.20, Color (232, 170, 112), Decay (184, 120, 76), Glare 0.25, Haze 2.0. It follows 281's denser "no-skybox" warm haze, which turned the stock blue sky into an orange haze, but with hues ≥ 24°. The Glare is lower than 281's 0.4/0.5 because FX-SUN already supplies the glare. G1 may scale Density ±0.1 if the far colosseum fades too much: the world-design rule is that haze never swallows a fighter or the arcade at 120 studs.
- **Sun rays:** we add none. 323's director deliberately leaves `CinemaRays132` enabled at its own 0.05 (323 C4 §6.1). We inherit that, and never raise it. If G1 shows the rays do not render with the celestial bodies hidden, nothing is lost: FX-SUN carries the glare.

## 3. Lighting and grade

### 3.1 Stage values (`BeastStage324`, saved and restored exactly as 323)

| Property | Value | Note |
|---|---|---|
| ClockTime / GeographicLatitude | G1 (planning 15.9 / −61.3) | §2.2 |
| Brightness | 2.3 | a high, hot sun; 281 used 2.2 at 17.7 |
| Ambient | 128, 112, 100 | warm, low saturation (281's 112, 62, 48 was red, 13°) |
| OutdoorAmbient | 156, 136, 118 | the shaded side of a backlit fighter stays readable |
| ColorShift_Top | 255, 216, 170 | the sun's tint on lit faces |
| ColorShift_Bottom | 110, 104, 120 | a cool, low bounce; the separation opposite the warm key (281's 60, 20, 20 was red) |
| EnvironmentDiffuseScale / Specular | 0.5 / 0.6 | from 281 |
| ExposureCompensation | 0 | saved and restored; the map's value never leaks in (323 conflict 7) |
| GlobalShadows | true | 281 saved it; 323 did not. **Add it to `SAVED`** (⟂C7) |
| FogStart / FogEnd / FogColor | 0 / 100000 / saved | the atmosphere does the haze |

The map's own Sky, Atmosphere and Clouds are parked by reference, never inside our folder (`SpiderStage323.Apply`). `BeastSky324` and `BeastAir324` go under Lighting.

### 3.2 Light per shot

| Shot | Camera looks (⟂C1) | Sun relative to the lens | What the light must do |
|---|---|---|---|
| S01 | +z, up at the ruin wall | from screen right, high | Battle Beast in silhouette at the crest against the sky (0.55), then lit by the warm key as he lands and rises toward the lens |
| S02 | up toward −x | **into the sun** | the opponent rimmed and nearly silhouetted beside FX-SUN, reading by outline (the Thragg study: one dominant silhouette) |
| S03 | −z behind his shoulder, then wide | side-back | both bodies on one line, the sun at the frame edge |
| S04 | up toward −x (worm's-eye) | **into the sun**, 14° under the axis | the comic: two backlit silhouettes framing the flare; the key light keeps Battle Beast's face from going black |
| S05 | −x, perpendicular | high behind | contact read by the stack and the FX light, not by the sun |
| S06 | wide, high | side | the dome and ring read against the sand floor |
| S07 | low near the floor | side-back | dust rolling backlit, glowing at its edges |
| S08a | up from inside the crater | variable | Battle Beast against the sky at the rim |
| S08b | frontal-low on him | behind him | the roar silhouette; the key light lights his face and mane |
| S09 | low, wide, +x side | behind his shoulder | the final image: rim-lit mane, haze, motes |

### 3.3 Actor lights (two of the three)

| Light | Colour | Brightness / range | Offset (in the double's torso space, × its scale) | Window |
|---|---|---|---|---|
| Battle Beast warm key | 255, 212, 168 | 0.8 / 9 | (1.6, 1.4, −2.6): front and to his right, which is the +x lens side while he faces −z | whole cut, steady |
| Opponent sun rim | 255, 224, 178 | 1.0 / 8 | (1.8, 2.0, 1.2): behind, above, and toward the sun side while he faces +z (his right is world −x) | 0.30 to the crash |
| Opponent, lying | same | 0.8 / 8 | (0, 0.6, −2.4): a top light 2.4 above the supine chest (323 R-50) | from τ 8.1708 (real 10.20) |

Neither light flickers. Both keep their offsets × the double's scale (sB, and the opponent's s). Both stay on Low: lights are not the expensive part, and the key light is what makes a backlit Battle Beast readable. The 281 manifest's rule of ≤ 3 PointLights, range ≤ 30, also holds.

### 3.4 The FX light (the third light; τ curves)

One PointLight, `Shadows = false`. It is moved only while its brightness is 0. It is dropped on Low and with ReducedFlashes. Each curve is a pure function of τ: the peak until `at + hold`, then peak·(1 − u)² to 0 at `at + dur`. When two curves overlap (the clash tail and the boom), FX shows the larger one, as 323 `_lightUpdate` does.

| Use | τ (real) | Place | Colour | Range | Peak | Hold | Dur |
|---|---|---|---|---|---|---|---|
| CLASH | 7.0875 (9.00) | K-05 contact point | 255, 206, 150 | 22 | 1.6 | 3/60 τ (shows the whole real hold) | 0.28 |
| BOOM | 7.3375 (9.30) | K-06 contact point | 255, 206, 150 | 28 | 2.0 | 4/60 τ | 0.36 |
| CRASH | 8.1708 (10.20) | X + (0, 2, 0) | 255, 214, 170 | 20 | 1.3 | 2/60 τ | 0.30 |

Because τ is frozen during each hold, each peak shows for the whole real hold (3 or 4 frames) plus the authored hold. Range 28 at the boom lights the underside of both fighters and nothing of the ground (K is 28 up), so the ground glow at the boom comes from the dust, not the light. LIGHT-05 (≤ 3 lights, range ≤ 30, faded within about 0.3 s) passes.

### 3.5 The two warm flashes (real t, latched like 323)

| Flash | Frames (real) | Frame colour, transparency | ColorCorrection |
|---|---|---|---|
| CLASH 9.00 | 540 / 541 | 255, 214, 160 at 0.86 / 0.90 | Brightness +0.02 / +0.01, Tint 255, 232, 206 |
| BOOM 9.30 | 558 / 559 | 255, 214, 160 at 0.78 / 0.84 | Brightness +0.04 / +0.02, Tint 255, 232, 206 |

Each flash latches: the first rendered frame with t ≥ its time always shows it, a rewind below that time re-arms it, and only frames 0 and +1 from the latch draw. That is 323's latch, generalised from the hard-coded 17.0 to a list (⟂C7). The clash is the lesser beat (VFX-41: only the first connect and the finisher get the full accent; here the finisher gets the bigger one). With **ReducedFlashes or `HitFlash == false`** there is no frame. Instead the vignette pulses to **72, 52, 30** (warm umber, not 323's red 60, 20, 20) at alpha 0.7 at 9.00 and 0.8 at 9.30, decaying as e^(−(t − t₀)/0.08). This is QA-VFX-02 (flashes only at 9.00 and 9.30, transparency ≥ 0.75, warm). The checklist's LIGHT-01 "+0.25–0.4 brightness" is overruled by the brief's transparency floor (conflict 4).

### 3.6 Per-shot grade (ColorCorrection; **real-t keys**)

323 keyed its grade on τ. Here every cut and the slow-motion ramp are real-t events, so the grade runs on real t (⟂C7: `C.Grade(t)`, the director passes t, with the key format of 323's `_top.lua`). Steps at cuts are a key one frame before the cut plus one at it.

| From (real) | Shot | Sat | Con | Tint | Vig | Intent |
|---|---|---|---|---|---|---|
| 0.30 | S01 | +0.10 | +0.12 | 255, 238, 218 | 0.30 | heat; the crest silhouette has punch |
| 2.60 | S02 | +0.06 | +0.14 | 255, 236, 212 | 0.34 | into the sun: harder and less saturated, so the rival reads as a shape |
| 4.40 | S03 | +0.10 | +0.10 | 255, 240, 222 | 0.28 | open, legible geography |
| 6.40 → 6.60 (smooth) | S03 → S04 | +0.04 | +0.16 | 255, 232, 204 | 0.40 | time stretches: contrast up, colour pulled down, a framed splash |
| 8.50 → 8.75 (smooth) | S04 → S05 | +0.12 | +0.12 | 255, 238, 218 | 0.30 | snap back to full speed |
| 9.55 | S06 | +0.10 | +0.10 | 255, 240, 224 | 0.26 | wide and airy, so the dust reads |
| 10.55 | S07 | +0.10 | +0.12 | 255, 238, 218 | 0.32 | low and close |
| 11.75 | S08 | +0.12 | +0.12 | 255, 238, 218 | 0.30 | — |
| 13.05 → 13.30 (smooth) | roar | +0.12 | +0.15 | 255, 238, 218 | 0.34 | the roar's pressure |
| 14.20 → 14.58 (smooth) | settle | +0.12 | +0.12 | 255, 238, 218 | 0.30 | — |
| 14.60 → 16.40 (smooth3) | S09 | +0.12 → **+0.16** | +0.12 | 255, 236, 212 → 255, 234, 208 | 0.28 | the payoff: peak saturation in the final image (LIGHT-07) |

ColorCorrection Brightness is 0 except in the flash frames. The letterbox stays at 10 %.

### 3.7 Bloom and DOF

- `BeastBloom324`: Intensity 0.25, Size 24, **Threshold 1.4** (QA-VFX-04 ≥ 1.25; 281 used 0.4 / 24 / 1.6; 323 used 0.3 / 22 / 1.25). Nothing in this chapter is designed to bloom: the sun is normal-blended and the hit cores sit at ≤ 0.35 emission.
- DOF belongs to C1. FX's limits: FarIntensity ≤ 0.3; NearIntensity 0 (near blur would smear the torn rocks into the lens in S04); no contact witness blurred on its contact frame (323 §6.7).

### 3.8 Quality tiers and settings

| Setting | Particles | FX light | Flash | FX-SUN | Props | Dropped rows |
|---|---|---|---|---|---|---|
| Full | as specified | on | warm frames | 3 layers | 12 torn rocks, 4 slabs, 3 shards, 5 crash rocks | — |
| Low (`SavedQualityLevel` 1–3 or `EffectsQuality == "Low"`) | burst counts × 0.5, rounded down with a minimum of 1 for `flareCore`, `ringBright`, `ringAcross`, `ringGround`, `shockFront`, `sparkSand`, `sparkDisc`; stream rates × 0.5; motes and haze × 0.33 | off | warm frames | core and halo | 8 torn rocks (R01, R02, R04, R06, R07, R09, R10, R12), 4 slabs, 1 shard, 3 crash rocks | every `lowTier = "drop"` row (§9.3) |
| ReducedFlashes | as Low | off | vignette pulse (§3.5) | unchanged | as Low | as Low; also `flareCore`/`flareRays` transparency +0.2 and every ring +0.15 |
| `HitFlash == false` | full | on | vignette pulse | full | full | — |
| `CameraShake == false` / ReducedMotion | — | — | — | — | — | the shake and FOV punch (C1); effects unchanged |

Every tier keeps each contact's source, direction, timing and dominant shape (§6's essential layers), plus every causal prop: the rocks that hang are thinned but never removed ([Quality tiers that preserve phase and threat meaning](../../../../03%20VFX/Development%20Studies/VFX%20production/Quality%20tiers%20that%20preserve%20phase%20and%20threat%20meaning.md); CLEANUP-14).

## 4. Every effect

Row ids are those of the `fx` block (§9.3). Each family names its layers (§9.1), where it sits, when it fires, what it must say and what it must never cover. Counts are Full-tier; §3.8 gives the lower tiers.

### 4.1 FX-VAULT: wind and sand off his body (0.30–1.43)

Battle Beast crests the arcade at about 30 studs/s and then falls into the arena, reaching about −66 studs/s vertically at the landing (from P0 at 0.30 to L1 at 1.43 with gCine 60). The effect is about air, not energy:

- **VAULT_AIR**: a `windBody` stream on his root, aligned to velocity. Its rate is 36 per τ-second, scaled by clamp((v − 20)/40, 0, 1), so it is quiet at the crest where the silhouette must be clean (0.55, ⟂C1) and full in the fall. Streaks leave opposite his motion at (0.6–1.0)·v, live 0.16–0.26 s and stay ≥ 0.55 transparent.
- **VAULT_SHED** (dropped on Low): sand grains (`sandShed`) falling off his chest and head witnesses (mane) at 14/s, world-space, accelerating at −30. He came over a desert wall, and the falling grains sell the weight of the drop without adding a glow.

Nothing is emitted within 1.5 studs of his face (VFX-20). The mane's own motion belongs to C2; the wind direction it should agree with is §4.3's +x drift (⟂C2).

### 4.2 FX-LAND1: the sand burst at the feet and the mace head (1.43)

K-01 is a three-point landing on both soles and the mace head, after a fall at roughly 66 studs/s: the heaviest ground contact before the crash. It is a **low dust front**, the owner's "sand impacts are a low dust front with no lingering glow" (VFX-35), in three layers with three jobs:

| Row | τ = real | Where | Layers (count, size ×) | dir | Job |
|---|---|---|---|---|---|
| LAND1 | 1.4333 | A (0, 0, 55.6): between his soles at L1 (⟂C2 exact) | `ringGround` 1 (9.0), `dustFront` 12 (3.0), `grain` 24, `grit` 6 (0.8) | (0, 0.45, −0.89) | the ring shows the weight; the front is the sand thrown out; grains and grit go forward and up in his direction of travel (−z) |
| LAND1_MACE | 1.4333 | witness `maceHead` (⟂C2/C7: the mace head's tip, new witness) | `dustPuff` 4 (1.3), `grain` 10 | (0, 0.8, −0.6) | the third contact gets its own small spray, so the mace visibly bites the sand |
| LAND1_SKID | 1.4333–1.5500 | witnesses `sole_L`, `sole_R` | `dustPuff` 20/s, `grain` 30/s | (0, 0.4, −0.92) | the declared skid ≤ 0.6 (K-01) |
| MACE_TRICKLE (Low: drop) | 1.80–2.40 | `maceHead` | `trickle` 8/s | down | as he lets go (1.80), sand runs off the planted mace head: the prop is still and the world settles around it |

Fit is on for LAND1. S01's lens is low and close (⟂C1). If H at the burst is smaller than nominal, the front shrinks; it never exceeds 0.35·H (§6).

### 4.3 FX-WIND: arena air and motes (0.30–17.80)

Two world-space streams in A run for the whole cut and slow with the world in S04:

- **WIND_DRIFT**: a ground sand drift. `wind_strip` streaks in a box of 110 × 1.2 × 110 centred on A (0, 0.6, 0), at 14/s, moving toward **+x** at 5–9 studs/s. The wind blows from the sun side toward the lenses: sand skims past the camera low in the frame, and the mane in S09 blows toward camera (⟂C2: the mane noise layer agrees with +x). Transparency is ≥ 0.78, so it reads as texture on the floor, never as fog.
- **WIND_MOTES**: warm motes (`motes`) in a box of 90 × 30 × 90 centred at A (0, 14, 0), at 10/s, life 1.6–2.4 s, size 0.16 and transparency ≥ 0.5. They are about 20 alive, sub-pixel in the wides and depth sparkles in the close shots. In S04 they hang (TimeScale 0.1).

### 4.4 FX-SPRINT: a puff per plant (3.40–6.20)

Every K-03 sprint plant gets one small burst at the planting sole the moment it lands. The rows are generated from C2's plant table, not typed: `{id = "SPRINT_" .. i, at = plant.t, where = {actor = "beast", witness = plant.sole}, preset = "puff", layers = {dustPuff = 2, grain = 4}, size = {dustPuff = 0.9}, dir = {0, 0.5, 0.86}}` (⟂C7 generator; ⟂C2 plant list). §9.3 types ten nominal rows from a 0.25 s Run2 cadence (3.45 … 5.70, alternating L/R) that C2 replaces. The `dir` throws sand back (+z) and up, behind a runner moving −z. The crouch-load at 5.85 adds LOAD (one burst per sole: `dustPuff` 2, `grain` 3): the sand compresses before the launch. In S02 (3.40–4.40) the plants are off-screen and the puffs are invisible but harmless.

### 4.5 FX-LAUNCH: the launch crater and the rocks that hang (6.20)

This is the effect the comic's floating debris depends on. **The debris hangs in the slow motion because Battle Beast's launch tears it out of the ground 0.20 s before time slows.** At 6.20 he leaves L with v ≈ (0, 58, −18) (brief §7.1), a jump strong enough to reach K in 0.89 τ-seconds. The ground under him gives way:

- four paving slabs heave around the pit;
- twelve chunks of sandstone and clotted sand fly up beside him at 30–63 studs/s;
- a crown of dust and grit rises after them.

From 6.40 the rate map slows everything with a single law (§1.5): the rocks are τ-tracks, the grit and dust are time-scaled particles. When S04 opens at 6.60, the debris has already been thrown and is **still rising, slowly**, around and below him: at rate 0.1 a rock rising at 30 studs/s drifts at 3 studs/s and turns at 12–32°/s. That is the frozen splash. The ramp out at 8.50–8.75 lets the same arcs resume. The K-06 boom then blows the nearest rocks outward (§5.4), and every rock lands by real 10.53. Nothing floats without a cause, and nothing defies the gravity it had a moment earlier (the pre-slow frames establish it).

**The three velocity families (VFX-29: heavy carriers set direction; medium fragments; fine agitation that never outshines the contact):**

| Family | What | Count (Full / Low) | Motion |
|---|---|---|---|
| Heavy | four `BB281_Slab1/3/5/7` props at 0.8 scale, flush paving around L at r 4.5 | 4 / 4 | heave from flat to tilted 55–68° and +1.6 high in 0.12 τ (ease out), hang through the slow, settle to a 25–36° tilt by τ 7.80 (§5.2) |
| Medium | twelve chunks: `BB281_Debris1` ×5, `Debris3` ×4, `Debris4` ×3 at 0.7–1.5 scale | 12 / 8 | ballistic τ-tracks from the pit at vy 30–63, outward 5.5–13.5 and −2 to −18 in z (following him), spinning 120–320°/τs (§5.3) |
| Fine | `grit` (the pebble-cluster texture) 22 at 1.1 and `grain` 40, born at L | 62 / 31 | particles at 20–50 and 14–34 studs/s in a 35° cone up and slightly −z, with particle gravity −60 and drag 0.4/0.8, life 0.9–1.4 τ-s: they hang in a looser cloud below the rocks |

`Debris2` (the red-brown rock) is excluded: a dark red chunk tumbling past a punch is the one object here that could read as gore (conflict 5).

**The other launch layers:**

| Row | τ = real | Where | Layers | Job |
|---|---|---|---|---|
| LAUNCH_PIT (prop) | 6.20 | A (0, 0, 16) | the `BB281_Crater` group at 0.6 scale, scaling in from (0.6, 0.2, 0.6)× over 0.08 τ | the ground he broke; stays to the end (§5.5) |
| LAUNCH_BLAST | 6.20 | A (0, 0, 16) | `ringGround` 1 (10), `dustFront` 14 (3.4), `dustPuff` 6 (2.0, rising crown), `grit` 22 (1.1), `grain` 40 | dir (0, 0.95, −0.30): the fine family follows him up |
| LAUNCH_BOOM | 6.2167 (one frame after toe-off) | A (0, 2.5, 15.6) | `ringAcross` 1 (9), `ringAcrossDark` 1 (11) | dir = his launch direction (0, 0.955, −0.296): a horizontal pressure ring around his legs, the Invincible 324 bright/dark boom in sand colours |
| RISE_AIR | 6.20–7.0875 | his root, velocity-aligned | `windBody` 40/τs | air tearing past him |

The pit (rim r ≈ 3.5) sits inside the slab ring (r 4.5). Every slab position is off his approach line (bearings 60°, 140°, 220°, 300° from L; his run comes in at 0°), so his sprint passes at least 2.5 studs from any slab edge (⟂C2 confirms against his final path).

### 4.6 FX-DIVE: air pressure on the opponent (3.40–7.0875)

The opponent dives along (0, −0.632, 0.775) from the Apex, accelerating from 0 to about 40 studs/s (⟂C3). Three body streams sit on his lead fist (`fist_R`) and his root, all aligned to his velocity and gated by his speed (`rateFrom`, vMin 12–15, vMax 40). Nothing shows during the authority hold at the apex (2.60–3.40): stillness is the point (the Thragg study).

| Row | Carrier | Layer | Rate (at full speed) | Reads as |
|---|---|---|---|---|
| DIVE_AIR | root | `windBody` | 40/τs | streaks peeling off his body |
| DIVE_SHEAR | `fist_R` | `wakeCres` (crescent_thin, 28° cone backward) | 26/τs | the cone of sheared air around his fist, made of the owner's curved shapes |
| DIVE_WAKE | `fist_R` | `wakeRing` (ring_soft, plane ⟂ travel, shed backward at 1–2 studs/s) | 8/τs | pressure rings left behind along the dive: a corridor of rings in S03 and a frozen stack in S04 |

The rings are 0.5 → 5 studs across, transparency ≥ 0.55 and live 0.36–0.42 τ-s. When he passes C1's S02 lens at 4.30, a ring born near the lens is at most 5 studs wide at 2–3 studs distance, and it is 0.55+ transparent and gone in 0.4 s. It is a whoosh, not a wall (⟂C1 checks the lens is ≥ 2 from his path).

### 4.7 FX-SLOW: the bullet-time wakes (6.40–8.75)

FX-SLOW is mainly the §1.5 contract (TimeScale = rate, streams per τ, holds at 0.05). It adds one layer that exists only because time slows: **RISE_WAKE**. This is Battle Beast's own pressure-ring stream (`wakeRing`, 9 per τ-second on his root, velocity-aligned, τ 6.22–7.05). At full speed it would be a flicker. In the slow window it becomes a stack of three or four rings hanging under his feet along the path he has risen. DIVE_WAKE does the same along the opponent's path. Seen from S04's worm's-eye lens, the two stacks converge on the gap between the fists, where the sun sits. The rings put the two speeds into the frozen image: two diagonal corridors meeting at the flare. Both are 0.55+ transparent and lie in planes across each path, so neither hides a fist or a face (VFX-20). On Low they halve; they are never dropped, because they are the slow motion's motion.

### 4.8 FX-CLASH: K-05, fist on fist (real 9.00, τ 7.0875, hold 3)

Two fists meet at K, Battle Beast's left against the foe's right, along the action axis (A ±z). The stack is compact and **asymmetric about the axis**: the energy has nowhere to go but out sideways, so it squirts out radially in the plane between the fists. That is the classic clash image, and it reads from the S05 side lens as a pale shock sheet standing between two fists.

| Row | τ (real) | Where | Layers (count, size ×) | Orientation | Job |
|---|---|---|---|---|---|
| CLASH_A | 7.0875 (9.00) | contact K-05, `behind` 0.6, `fit` | `flareCore` 1 (2.6), `flareRays` 1 (4.2), `ringBright` 1 (9), `crescentDisc` 10, `sparkDisc` 20 | `planeNormal` = (0, 0, 1) (the axis): crescents and sparks fan out in the plane between the fists | contact flash, the round pale ring, the curved sheet |
| CLASH_B | 7.1042 (9.0667, first frame after the hold) | the same captured point | `ringDark` 1 (12), `dustPuff` 4 (1.6) | camera-facing | the dark warm ring opening behind the pale one (the M2 276.00 dark ring), and a little sand that came up with them |
| LIGHT_CLASH | 7.0875 | K-05 | §3.4 | — | — |
| FLASH_CLASH | real 9.00 | screen | §3.5 | — | — |

During the hold (real 9.00–9.05) the stack holds its birth frame: a 2.6-stud pale core behind the knuckles, a ring at 14 % of its final size, the sparks just leaving. On release it blows out in 0.2 s. It is the lesser of the two beats: smaller flare, no dome, no ground. The opponent's arm being driven back (⟂C3) is what says "he lost this one".

### 4.9 FX-BOOM: K-06, the blow that wins (real 9.30, τ 7.3375, hold 4)

Battle Beast's right fist drives through the guard into the chest. This is the damage frame and the cut's single brightest moment (VFX-41). The stack's force direction d₆ is **where the blow sends the body**, not the path of the fist. C3 (§2.7) has the fist travel 12.7° from the chest normal, rising into a foe who is above and in front of Battle Beast, while the body leaves at 29.7 studs/s, 32° below horizontal, along −z. VFX-07 asks for "the force direction", and the viewer reads force from where the body goes, so d₆ is the opponent's root velocity on the first frame after the hold: nominal (0, −0.53, −0.85). FX reads it as `C.Velocity("target", 7.3375 + 1/60)`.Unit at bind time (⟂C3, ⟂C7).

**At the contact (wedges plus one trailing mass; never a symmetric starburst, VFX-07):**

| Row | τ (real) | Layers (count, size ×) | Orientation | Job |
|---|---|---|---|---|
| BOOM_A | 7.3375 (9.30) | `flareCore` 1 (3.4), `flareRays` 1 (6.0), `ringAcross` 1 (13), `crescent` 12, `sparkSand` 28, `dustPuff` 8 (2.2) | `dir` = d₆; `behind` 0.8; `fit` | the core behind the fist; a pale ring standing across the punch; crescents and sparks thrown along the blow in a 40° cone; sand dust off the foe's chest (force told in dust, never anything else) |
| BOOM_B | 7.3542 (9.3833) | `ringAcrossDark` 1 (18), `ringDark` 1 (16) | across d₆ / camera-facing | the double ring: the dark twin opens behind the pale one as the hold releases |
| BOOM_FRONT | 7.3375 | `shockFront` 1 (133) | camera-facing, `ringFadeAbove` 0.6 | the shock front itself |
| BOOM_DOME | 7.3542 | `domeShell` 56 | sphere surface, outward | the dust dome |
| LIGHT_BOOM | 7.3375 | §3.4 | — | — |
| FLASH_BOOM | real 9.30 | §3.5 | — | — |

**The shock front and the dome.** A sphere's silhouette from any lens is a circle, so the true outline of a spherical shock front is a camera-facing ring, and BOOM_FRONT is exactly that. It grows linearly at **120 studs per τ-second**: size 133 at its 0.5 τ-s life (the ring art fills about 90 % of the quad, so the radius ≈ 0.45·size). It starts at transparency 0.4, reaches 0.6 at 15 % of its life and 0.82 at half. **`ringFadeAbove = 0.6`** clamps it to ≥ 0.75 transparency once it is wider than 0.6 of the frame height (⟂C7: 323 wrote this field in its data but `SpiderFX323U` never implemented it). From S05's lens (about 22 studs) it sweeps past the frame edges within 0.1 s, a faint pale circle leaving the screen. From S06's high wide it is a ring reaching the column tops.

The dust follows the front, as dust does. BOOM_DOME emits 56 soft airborne-dust puffs from a 2-stud sphere at K-06, at 95–125 studs/s with drag 1.2, life 0.9–1.2 τ-s, transparency ≥ 0.62 rising to 1. They decelerate and thin, so the shell lags the front and loses density as it grows: a hemisphere over the arena, because K is only 28 above the floor and everything below y 0 is hidden by the sand. It is a frontier, not a wall (the Atlas's "apparent thickness" rule: a firm rim, a softer inside, ground contact). Sphere-shaped emission needs a BasePart parent, so this row's emitter parents to its carrier Part, not an Attachment (⟂C7).

**The ground ring (arrival from above).** The front reaches the floor under K after 28/120 = 0.2333 τ-s:

| Row | τ (real) | Where | Layers | Job |
|---|---|---|---|---|
| BOOM_GROUND | 7.5708 (9.60) | A (0, 0.05, 0) | `ringGroundBig` 1 (120), `ringGroundDark` 1 (40), `dustWall` 40 (4.0) | the sand wall rolling over the ruins: Disc outward at 70–95 studs/s with drag 1.5, so it reaches about 46 studs (the column bases) about 1 s later and stops near 60, life 1.3–1.8 τ-s. The S06 shot opens on its first frame (9.55 cut, ring at 9.60) |

**Sand peeling off the column tops.** Each top is hit when the front arrives (τ = 7.3375 + distance/120, rounded to real frames). The puffs leave the top along the direction away from K:

| Row | Top (A) | Distance | τ (real) | dir |
|---|---|---|---|---|
| PEEL_LINTEL | NW lintel centre (5.0, 24.6, 45.1) | 45.5 | 7.7208 (9.75) | (0.11, −0.08, 0.99) |
| PEEL_NW | (−5.1, 23.7, 45.7) | 46.2 | 7.7208 (9.75) | (−0.11, −0.09, 0.99) |
| PEEL_NE | (44.2, 23.7, 12.9) | 46.2 | 7.7208 (9.75) | (0.96, −0.09, 0.28) |
| PEEL_NNW | (15.1, 23.7, 44.5) | 47.2 | 7.7375 (9.7667) | (0.32, −0.09, 0.94) |
| PEEL_SW | (−45.1, 21.7, −13.2) | 47.4 | 7.7375 (9.7667) | (−0.95, −0.13, −0.28) |
| PEEL_SE | (5.3, 23.7, −47.7) | 48.2 | 7.7375 (9.7667) | (0.11, −0.09, −0.99) |

Each peel is `peel` 6 (2.2) and `grain` 8. The stone dust lifts off the top, slides away from the blast and starts to fall. On Low, PEEL_SW, PEEL_SE and PEEL_NE are dropped: the three nearest the S06 frame stay (⟂C1 confirms which are framed).

**FX-PILLAR: the cracked column.** The free column stands at the 281 pillar spot, A (17.2, 0, 25.8) (`_hero.pillar_crack_spot`, R (0, 0, 31)). It is rotated so its struck face (local −Z) looks toward K's ground point, along (−0.555, 0, −0.832), and stands intact from the start of the cut. The front reaches its dent (A (16.09, 3.4, 24.14), 38.0 from K) at **τ 7.6542 (real 9.6833)**. On that frame the intact variant hides and the cracked variant shows (prop swap, §5.5), and three things fire at the dent:

- PILLAR_BURST: `stoneDust` 8 (2.0) and `chips` 10 (the pebble texture at 0.5), dir (−0.53, 0.30, −0.79), out of the struck face;
- three `BB281_Debris4` drum shards (§5.4) drop out of the dent and land at its foot by τ 8.10;
- the column top's own peel (the front has passed it by then).

The dent sits low on the shaft although the front comes from above. I keep the 281 dent rather than invent a new mesh: a column failing at its base under lateral pressure is believable, and the swap is a prop already in the place (conflict 8).

**Fall streaks.** The opponent is driven from K to X (τ 7.3375–8.1708):

- **FALL_TG**: `windBody` 50/τs on his root, velocity-aligned;
- **FALL_WAKE** (Low: drop): `wakeRing` 6/τs, two or three rings left along the line he was hit down;
- **RECOIL_BB** (Low: drop): `windBody` 24/τs while Battle Beast recoils and falls to L2 (τ 7.3375–8.6708).

**No limb smear.** Both punches are 4–8-frame strikes against a full stack, a flash and a hit-stop. A ribbon on the fist would draw on top of the very contact the hold is showing, and 323 kept its smear only because its strikes lacked a stack. If C1's normal-speed review finds the haymaker's whip (9.05–9.30) unreadable, the fix is a pose fix (C2), not a ribbon (VFX-38: no effect hides weak motion).

### 4.10 FX-CRASH: the crater at X (real 10.20, τ 8.1708)

The foe hits the floor at X at about 45 studs/s, 50° below horizontal, travelling −z (⟂C3).

| Row | τ (real) | Where | Layers / prop | Job |
|---|---|---|---|---|
| CRATER_X (prop) | 8.1708 (10.20) | A (0, 0, −24), yaw so the crack spray faces −z | the `BB281_Crater` group (rim, bowl, cracks, stone) at 1.0, from (0.6, 0.2, 0.6)× to 1 over 0.12 τ (281's crater1 use) | the consequence; stays to 17.80 |
| CRASH_A | 8.1708 | A (0, 0.1, −24) | `ringGround` 1 (14), `dustFront` 16 (3.6), `dustPuff` 6 (2.4), `grit` 16 (1.0), `grain` 30 | dir (0, 0.6, −0.8): sand and grit thrown forward and up, the way he was going |
| CRASH_COLUMN | 8.1708 | A (0, 0.5, −24) | `dustColumn` 8 (3.2) | a short dust column rising to about 12 studs, so the hit reads from S06's wide |
| CRASH_ROCKS (props) | 8.1708 | from X | five Debris chunks (§5.4) toward −z, landing at z −29 to −39 by τ 9.17 | heavy family for the crash |
| LIGHT_CRASH | 8.1708 | X + (0, 2, 0) | §3.4 | — |

Every debris vector points away from L2 and the Rim (both on the +z side), so nothing lands where Battle Beast will step. The dust is clear of the bowl by τ 9.6 (real 11.6), before S08a's lens inside the crater at 11.75 (⟂C1: the lens must not need a clear crater earlier). The crater's rim crest is r ≈ 4.6 at y ≈ 1.18 (manifest: radius 4.6, rim object 11.6 × 1.18 × 11.1). The Rim key point is 5.5 from X, so Battle Beast stands on the outer slope of the rim, not on flat sand: **⟂C2/C3: K-09…K-12 sole heights come from a G1 raycast onto the copied crater meshes**, not y 0. The opponent's lying pose must fit a bowl of r ≈ 3 (the SandDark plate is 5.9 wide). At scale 2.0 his body is about 10 long and will overlap the rim (open question 4).

### 4.11 FX-LAND2: the feral landing at L2 (real 10.70, τ 8.6708) and the steps

| Row | τ (real) | Where | Layers | Job |
|---|---|---|---|---|
| LAND2 | 8.6708 (10.70) | A (1.0, 0.05, −11.5) (⟂C2: centroid of palm_R and the soles) | `ringGround` 1 (7), `dustFront` 10 (2.8), `dustPuff` 4 (1.6), `grain` 16 | K-08: a lower, heavier front; the dust rolls outward on the floor and past S07's low lens (brief S07), at most 0.35·H and below y 1.5 |
| LAND2_SKID | 8.6708–8.80 | `palm_R`, `sole_L`, `sole_R` | `dustPuff` 18/s, `grain` 24/s | the declared skid ≤ 0.4 |
| RISE2_GRAINS (Low: drop) | 9.1708–9.70 | `palm_R` | `trickle` 6/s | sand falls from the hand that took the landing as he rises |
| STEP_1/2/3 | 9.9208 / 10.4208 / 10.9208 (11.95 / 12.45 / 12.95) | the planting sole (⟂C2) | `dustPuff` 2 (0.8), `grain` 3 | K-09…K-11: three planted steps onto the rim, each kicking a little sand into the crater |

### 4.12 FX-ROAR: pressure along the ground (real 13.30–14.20, τ 11.2708–12.1708)

Battle Beast's signature move as an effect is pressure that pushes the world away, all of it **at ground level and above his head, never across his face**. He roars up to the sky (head back, ⟂C2). It is built from four layers:

| Row | τ (real) | Where | Layers | Job |
|---|---|---|---|---|
| ROAR_BRACE | 11.0208 (13.05) | `sole_L`, `sole_R` | `dustPuff` 2 each (1.0) | the inhale: feet dig in |
| ROAR_SHEET | 11.2708 (13.30) | A (0.6, 0.1, −18.5) | `roarSheet` 20 (2.6) | a ground-hugging sheet of sand thrown outward in a disc at 26–34 studs/s, drag 2.4, no upward acceleration: it skims the floor |
| ROAR_RING_1…6 | 11.2708 + 0.15k, k = 0…5 (13.30, 13.45, 13.60, 13.75, 13.90, 14.05) | same | `roarRing` 1 each, size 12 + 2k | flat expanding rings along the sand, one per pulse of the roar: the owner's expanding rings, made of pressure |
| ROAR_GRAINS | 11.2708–12.0208 | same | `roarGrains` 60/τs (disc outward, 30–48 studs/s) | grains streaking away across the floor in every direction |
| ROAR_CRATER | 11.3208 (13.35) | A (0, 0.3, −22) | `dustFront` 8 (2.4), dir (0, 0.2, −1) | the loose sand in the bowl slides away from him, past the beaten foe |
| ROAR_SKY (Low: drop) | 11.30–12.05 | `head` + 2.5 along his head-up axis | `roarSky` 6/τs (ring_soft rising, transparency ≥ 0.82) | faint rings climbing above his head: the sound going to the sky. Born behind and above the head, so from S08b's frontal-low lens they sit over his crown, never over his face |

Everything is gone by τ 12.6 (real 14.6), the S09 cut. The roar settles to a held frame: the dust doesn't persist (CLEANUP-01).

### 4.13 FX-SETTLE: haze and motes for S09 (real 14.60–17.80)

| Row | τ | Where | Layers | Job |
|---|---|---|---|---|
| SETTLE_MOTES | 12.5708–15.7708 | box 30 × 10 × 30 at A (0, 4, −20) | `motes` 8/s | warm motes over the rim and crater |
| SETTLE_HAZE (Low: drop) | 12.5708–15.7708 | box 60 × 6 × 60 at A (0, 2, −16) | `haze` 2/s, big soft puffs at transparency ≥ 0.86, drifting +x | the hot air lying over the floor |
| CRATER_WISP | 12.5708–15.7708 | A (0, 0.4, −24), r 2 | `dustPuff` 3/s, rising 1–2 studs/s, transparency ≥ 0.6 | the crater still breathing dust: the fight just ended |
| STIR_TG | 13.4708 (15.50) | foe `head` | `dustPuff` 2 (0.8) | the weak head lift dislodges a little sand: alive, beaten, no gore |

WIND_DRIFT and WIND_MOTES continue. Everything stops emitting at τ 15.7708 (real 17.80, restore under black) and is destroyed in the teardown steps.

## 5. Props that move (the solid half of the effects)

### 5.1 Track kinds and rules (⟂C7: new in `BeastFX324`)

Every moving prop is a copy of a 281 FX-group mesh in `Beast324Assets` (copied, never uploaded). C7 finds the parts in `BattleBeast281Assets` and copies them with Offset and Role attributes. The props are dressed like the set: Sand and Sandstone materials, the manifest role colours, CanCollide, CanQuery and CanTouch false, CastShadow true. CastShadow stays on because the rocks hanging in front of the sun throw real shadows onto the floor in S04, which sells their depth. Each prop is driven by a **pure function of τ**, so scrubbing, rewinds and holds behave exactly like the bodies: frozen in holds, slowed in the slow window, and reproduced by random-order sampling (QA-FPS-03). Four kinds of track:

| Kind | Data | Evaluation |
|---|---|---|
| `keys` | CFrame keys in A `{τ, pos, yaw, tilt, ease}` | interpolate position and the two angles (yaw about A up, then tilt about the slab's local X, the 281 manifest's `tilt_axis` convention); hold before the first key and after the last |
| `ballistic` | `t0, p0, v0, g, spin = {axis, deg/s}, impulses = {{τ, from, k, reach}}, rest` | hidden before t0. Then p = p0 + v0·Δ + ½·(0, −g, 0)·Δ², solved per segment. At each impulse τ the velocity gains k·max(0, 1 − d/reach) along (p − from)/d. At the first τ where y ≤ rest while falling, the prop stops: y = rest and spin stops (no bounce; 281's "clear within 1.5 s" became "rest as rubble", §5.6). All closed form per segment |
| `appear` | `at, pos, yaw, scale, from = {sx, sy, sz}, over` | hidden before `at`; then the whole group scales from `from`× to 1 (ease out) about its origin on the sand. Parts keep their relative Offsets × scale. The bowls sit above y 0, so no floor cut is needed (manifest) |
| `swap` | `at, show, hide` (variant tags from the manifest: `intact` / `cracked`) | before `at`: `hide` visible, `show` hidden; from `at`, the reverse; one frame, no blend |

Every prop gets `Transparency` written only on its visibility frames, and its `CFrame` (via `workspace:BulkMoveTo` on reused arrays, as `SpiderStage323:Train` does) only while it moves. At most 28 props move at once, at the launch. `Destroy` removes them under black with the stage.

### 5.2 Heaved slabs (heavy family; FX-LAUNCH)

Four 281 slabs at 0.8 scale, laid flush around L at r 4.5, sand cap up, visible from 0.30 as part of the floor. They use the manifest's `tilt_outward` convention: the tilt raises the inner edge, so the sand cap faces outward, the "earth-spike ring" look. The yaw is their bearing + 90°, so the long side runs tangential.

| Id | Source | Position (A) | Rest (τ 0–6.20) | Lifted (6.32, ease out; held to 6.95) | Settled (7.80, ease in; to the end) |
|---|---|---|---|---|---|
| SLAB_1 | `BB281_Slab1` | (3.90, —, 18.25), bearing 60° | y 0.10, tilt 6° | y 1.60, tilt 66° | y 0.35, tilt 29° |
| SLAB_2 | `BB281_Slab3` | (2.89, —, 12.55), 140° | y 0.10, tilt 6° | y 1.40, tilt 58° | y 0.32, tilt 34° |
| SLAB_3 | `BB281_Slab5` | (−2.89, —, 12.55), 220° | y 0.10, tilt 6° | y 1.50, tilt 55° | y 0.30, tilt 25° |
| SLAB_4 | `BB281_Slab7` | (−3.90, —, 18.25), 300° | y 0.10, tilt 6° | y 1.70, tilt 68° | y 0.36, tilt 36° |

The lift takes 0.12 τ-s (real 6.20–6.32). The slabs then hang through the slow window, a broken ring standing up around the pit in the bottom of S04's frame, and settle after the boom.

### 5.3 Torn rocks (medium family; FX-LAUNCH)

Twelve tracks from τ 6.20, born at y 0.3 in the pit. They were solved offline (`rocks.py`, receipt R12) against Battle Beast's root path and the opponent's dive. The path model is his ballistic root from L with v (0, 58, −18), gCine 60, as a capsule of ±3 studs along the velocity with radius 2.5 at sB 1.5. The rocks run under gCine 60 and one boom impulse at τ 7.3375 from K (k 30, reach 45). The columns are: spin as an A-space axis and °/τs; the splash position at τ 6.675 (real 8.25); the boom kick; and the landing.

| Id | Mesh, scale | p0 (x, z) | v0 | Spin | At the splash, τ 6.675 | Boom dv | Lands τ (real) at (x, z) |
|---|---|---|---|---|---|---|---|
| R01 | Debris1 1.3 | (1.6, 15.0) | (7.5, 52, −9) | (0.3, 0.2, 0.93) 220 | (5.2, 18.2, 10.7) | 21.1 | 7.816 (9.85) (21.3, 4.0) |
| R02 | Debris1 0.9 | (−1.8, 16.6) | (−8.0, 58, −12) | (0.8, 0.1, 0.59) 260 | (−5.6, 21.1, 10.9) | 22.5 | 8.118 (10.15) (−34.1, −1.9) |
| R03 | Debris4 1.2 | (2.4, 17.2) | (9.5, 44, −4) | (0.1, 0.9, 0.42) 160 | (6.9, 14.4, 15.3) | 13.6 | 7.604 (9.63) (17.7, 13.4) |
| R04 | Debris3 1.0 | (−2.6, 14.6) | (−10.0, 40, −14) | (0.6, 0.6, 0.53) 240 | (−7.4, 12.5, 7.9) | 13.1 | 7.489 (9.52) (−16.6, −3.6) |
| R05 | Debris1 1.5 | (3.0, 16.0) | (12.0, 30, −6) | (0.2, 0.3, 0.93) 120 | (8.7, 7.8, 13.2) | (landed first) | 7.194 (9.17) (14.9, 10.0) |
| R06 | Debris4 0.9 | (−1.4, 17.6) | (−6.5, 63, −16) | (0.9, 0.3, 0.31) 300 | (−4.5, 23.5, 10.0) | 23.2 | 8.495 (10.52) (−39.5, −20.7) |
| R07 | Debris3 0.8 | (1.2, 14.2) | (5.5, 61, −17) | (0.4, 0.8, 0.45) 280 | (3.8, 22.5, 6.1) | 23.7 | 8.345 (10.37) (31.7, −35.2) |
| R08 | Debris1 1.1 | (−3.0, 15.6) | (−11.5, 33, −8) | (0.7, 0.0, 0.71) 150 | (−8.5, 9.2, 11.8) | (landed first) | 7.298 (9.33) (−15.6, 6.8) |
| R09 | Debris4 1.4 | (2.0, 13.8) | (8.0, 36, −15) | (0.0, 0.6, 0.8) 140 | (5.8, 10.6, 6.7) | 11.3 | 7.380 (9.41) (11.6, −4.0) |
| R10 | Debris3 0.7 | (−2.2, 13.6) | (−7.0, 49, −18) | (0.5, 0.5, 0.71) 320 | (−5.5, 16.8, 5.0) | 19.1 | 7.727 (9.76) (−17.5, −17.0) |
| R11 | Debris1 0.8 | (2.8, 18.0) | (13.0, 55, −2) | (0.9, 0.4, 0.17) 260 | (9.0, 19.7, 17.1) | 14.0 | 8.005 (10.03) (33.2, 20.6) |
| R12 | Debris3 1.2 | (−3.2, 17.8) | (−13.5, 47, −3) | (0.2, 0.9, 0.39) 180 | (−9.6, 15.9, 16.4) | 12.1 | 7.715 (9.74) (−26.8, 15.7) |

(Spin axes are normalised by C7 at load.)

**What these numbers guarantee:**

- **The splash.** At τ 6.675 Battle Beast's root is at (0, 20.8, 7.45). The twelve rocks sit at y 7.8–23.5, from 4.5 to 9.6 studs either side of his plane (x = 0) and 5–17 in z: a loose cloud around and below him, thickest at his height. The three fastest (R06, R07, R02) are still rising past the clash height when the slow window ends. **⟂C1:** S04's worm's-eye lens near (30, 1.5, 2) sees the +x rocks (R01, R03, R05, R07, R09, R11) in the foreground and the −x rocks against the sky behind. At the C1 lens, any rock that crosses the line from the lens to either torso, or to the FX-SUN core, during 8.10–8.40 is reported and moved by Phase C: ±2 studs in x0 or ±4 in vy, keeping the family spread.
- **Clearance.** The smallest surface clearance to Battle Beast's capsule is 1.72 studs (R01, at τ 6.32, as it leaves beside his legs). Every other rock clears by ≥ 1.85. No rock comes near the opponent's path, which arrives from above, along +z, on x = 0. **⟂C8:** a new probe checks the props against both doubles' parts over τ 6.20–7.40 at every target scale, with ≥ 0.5 surface clearance. **⟂C3** owns the arms: if a fist's arc at the larger scales sweeps through x ±5, the nearest rock moves.
- **The boom.** R01, R02, R06, R07 and R10 are within 9.5–16.4 of K at 7.3375 and are flung outward at 19–24 studs/s. In S05 the hanging debris visibly scatters on the winning blow: the cause is visible, and so is the result.
- **The landings.** All are inside the flat floor (r < 50) and clear of the crater (≥ 18 from X), L2 (≥ 13), the Rim, the column bases (≥ 12 from the NE column) and the free pillar (≥ 12). The last rock lands at τ 8.495 (real 10.52), before S07. Battle Beast's landing at 10.70 has no rock within 13 studs.

### 5.4 Pillar shards and crash rocks

| Id | Mesh, scale | t0 (τ) | p0 | v0 | Lands τ at (x, z) |
|---|---|---|---|---|---|
| SHARD_1 | Debris4 0.9 | 7.6542 | (16.09, 3.4, 24.14) | (−4.88, 3, −5.82) | 8.041 (14.3, 22.0) |
| SHARD_2 (Low: drop) | Debris4 0.7 | 7.6542 | same | (−1.28, 6, −4.16) | 8.103 (15.5, 22.3) |
| SHARD_3 (Low: drop) | Debris4 0.8 | 7.6542 | same | (−6.00, 1, −7.49) | 8.004 (14.1, 21.6) |
| CRASH_R1 | Debris1 1.0 | 8.1708 | (0, 0.3, −24) | (−7, 26, −12) | 9.036 (−6.1, −34.4) |
| CRASH_R2 | Debris3 0.9 | 8.1708 | same | (6, 30, −15) | 9.169 (6.0, −39.0) |
| CRASH_R3 (Low: drop) | Debris1 0.8 | 8.1708 | same | (−3, 22, −17) | 8.902 (−2.2, −36.4) |
| CRASH_R4 | Debris3 1.1 | 8.1708 | same | (9, 20, −8) | 8.835 (6.0, −29.3) |
| CRASH_R5 (Low: drop) | Debris1 0.9 | 8.1708 | same | (−10, 24, −6) | 8.969 (−8.0, −28.8) |

Spins are 180–260°/τs about varied axes (§9.6).

### 5.5 The craters and the column swap

- **PIT_L:** the `BB281_Crater` group at **0.6** at L, appearing at τ 6.20 over 0.08 (from 0.6/0.2/0.6). Rim crest r ≈ 2.8, the hole he jumped out of.
- **CRATER_X:** the group at **1.0** at X, appearing at τ 8.1708 over 0.12, yawed 180° so the stone chunks lie on the −z side (the crack layer's off-centre −0.5 in z points the way he was travelling).
- **PILLAR:** the `BB281_PillarCrack` group at A (17.2, 0, 25.8), facing (−0.555, 0, −0.832); intact until τ 7.6542, then cracked to the end.

All three stay until the restore at 17.80, framed by the aftermath shots (CLEANUP-01's exception). They are the consequence the S09 final image needs. The brief's "craters clear fast" is met because the cut ends before they would need to (brief §1.2-5).

### 5.6 Why landed rocks stay

The 281 notes said "clear within 1.5 s" for flung debris. That rule exists so gameplay arenas don't fill with litter. Here the rocks are part of a set that is destroyed under black 7–8 s later. They lie on a floor that already carries 255 pieces of 281 rubble, and removing them would need a pop (a solid object vanishing on screen) or a sink (a rock sliding into sand), both worse than rubble. They rest still from landing to 17.80 (open question 5).

### 5.7 The mace

C2 and C7 own the mace: it is detached from the double's fist at 1.80 and anchored at its world CFrame (brief §7.4). FX owns only the two sand rows that touch it (LAND1_MACE at the plant, MACE_TRICKLE after the release). FX needs the new witness `maceHead`. Before 1.80 it rides the fist; after 1.80 it is a fixed point on the anchored mace, computed once by C7 from the mace's world CFrame at release. With the **fallback** (mace hidden, palm three-point), LAND1_MACE moves to `palm_R` and MACE_TRICKLE is skipped (⟂C7: `where.fallback = {witness = "palm_R"}`).

## 6. Readability audit

**Method (323 §7, kept):** frame height at the effect is H = 2·d·tan(FOV/2), with d (lens to effect) and FOV from C1's nominal lenses (⟂C1). With `fit = true`, FX recomputes H from the live camera at the burst and scales the row down (§9.8 `FIT`): flare ≤ 0.45·H, an opaque ring ≤ 0.55·H, dust ≤ 0.35·H. A C1 change can only shrink effects (VFX-21: < 60 % of H at the peak). Growing rings that must pass 0.6·H carry `ringFadeAbove`.

| Moment | Shot | d | FOV | H | Peak elements (share of H) | What stays readable |
|---|---|---|---|---|---|---|
| LAND1 1.43 | S01 | ~16 | ~46° | 13.6 | ring 9 flat (edge-on band, ≥ 0.45 transparent); front 3.0 (22 %) | soles and the mace head; the front is low and thrown away from the lens |
| Launch 6.20 | S03 (wide) | ~45 | 70° | 63 | ring 10 (16 %); crown 2.0; rocks 0.7–2.7 | his legs leaving the ground above the pit |
| Splash 8.10–8.40 | S04 | ~30 | ~50° | 28 | sun core 2.8° (6 %); halo 11.5° (23 %, at 0.72); rocks ≤ 2.7 (10 %); wake rings ≤ 5 (18 %, 0.55+) | both torsos, both fists, the gap between them, the sun core in the gap (QA-CAM-10) |
| CLASH 9.00 | S05 | ~22 | ~45° | 18.2 | flare 2.6 (14 %); rays 4.2 (23 %, 0.35+); pale ring fitted to 10 (55 %); dark ring fitted to 10 | both fists, knuckle to knuckle; sparks leave in the plane between, away from both faces |
| BOOM 9.30 | S05 (punched in) | ~22 | ~40° | 16.0 | flare 3.4 (21 %); rays 6 (37 %, 0.35+); rings fitted to 8.8; front > 0.6·H only above 0.75 transparency | the fist in the chest; the sparks and crescents fly along d₆, away from his face, and the opponent leaves frame along the same line |
| Ground ring 9.60 | S06 | ~90 | ~60° | 104 | ring 120 flat (ellipse, ≥ 0.5 → 0.75 by 40 % of its life); dust wall elements 4 (4 %) | the arena, the columns, the falling foe |
| CRASH 10.20 | S06 | ~70 | ~60° | 81 | column 3.2 rising to ~12 (15 %); front 3.6 | the impact point and the crater rim |
| LAND2 10.70 | S07 | ~6 | ~50° | 5.6 | front fitted to 1.96 (35 %), below y 1.5 | palm and soles; his head above the dust |
| ROAR 13.30 | S08b | ~10 | ~45° | 8.3 | sheet 2.6 below knee height; rings flat at y 0.1 | his face, open mouth and mane; nothing above the knees except ROAR_SKY behind the crown |

**Faces and silhouettes.** Nothing is emitted within 1.5 studs of either head at any time:

- the vault air and shed come from the chest, and the roar sky rings are born above and behind the crown;
- the hit sparks leave in the plane between the fists (K-05) or along d₆, away from both heads (K-06);
- the flares sit behind the contact (`behind` 0.6/0.8, ZOffset −0.5), so the fist silhouette, not the glow, is the first read (323 R-53).

Every contact reads with effects off (QA-VIS's effects-off pass; VFX-38).

**On the bright sky.** K-05 and K-06 happen at y 28 against the sky, beside the sun. Each pale layer has a dark warm twin (§1.2), and the cores are only lightly additive. The comic's "blinding" flare is therefore told by size, timing and the warm frame, never by pushing pixels to white. **⟂C8:** run QA-VFX-06 (zebra ≤ 0.5 %) on the S05 stills at 9.00, 9.0167, 9.30 and 9.3167, and on the S04 splash still with FX-SUN in frame.

## 7. Budgets and performance

Live particles ≈ Σ burst counts still alive + Σ rate × mean life (in τ; the slow window does not inflate this, by §1.5's compensation rule). Counts are Full; Low is about half.

| Window (real) | Live particles (est.) | Moving props | Lights | Main contributors |
|---|---|---|---|---|
| 0.30–1.40 vault | ≈ 45 | 0 | 2 | vault air 8, shed 10, wind 15, motes 20 |
| 1.43–1.60 landing | ≈ 110 | 0 | 2 | LAND1 43, mace 14, skid 9, air 35 |
| 3.40–6.20 sprint and dive | ≈ 60 | 0 | 2 | dive streams 17, puffs 6, air 35 |
| 6.20–6.40 launch | ≈ 175 | 16 | 2 | blast 83, launch boom 2, rise air 8, dive 17, air 35, pit, slabs, 12 rocks |
| 6.60–8.50 slow (splash) | ≈ 150 | 16 | 2 | blast residue 82 (frozen), wakes 7, rise and dive air 22, motes and drift 35 |
| 9.00–9.10 clash | ≈ 130 | 16 | 3 | clash 37, slow residue ~40, streams 22, air 35 |
| **9.70–9.80 boom aftermath** | **≈ 270** | 31 | 3 | dome 56, wall 42, peels 84, pillar 18, boom dust 8, fall streams 17, air 35, clash residue 4 |
| 10.20–10.40 crash | ≈ 160 | 9 | 3 | crash 77, wall residue ~30, peel residue ~20, air 35 |
| 10.70–10.90 landing 2 | ≈ 95 | 0 | 2 | LAND2 31, skid 8, crash residue 20, air 35 |
| 13.30–14.20 roar | ≈ 95 | 0 | 2 | sheet 20, grains 24, rings 2, crater 8, sky 4, air 35 |
| 14.60–17.80 settle | ≈ 55 | 0 | 2 | motes 16, haze 8, wisp 4, air 35 |

The peak, about 270 particles, is under half of the brief's 600. Low gives about 140. The lights peak at 3 with brightness ≤ 2. Moving props peak at 31: 12 rocks, 4 slabs, 3 shards, the pillar swap and the pit (a group of 4 parts), plus 5 crash rocks after 8.17. Carriers: about 70 small anchored Parts, one per row and point, created disabled at `new()` like 323's.

Frame-rate independence (QA-VFX-03; 30/60/144 Hz and irregular agree within 10 %):

- bursts count per τ crossing;
- streams use engine-timed Rate with analytic inputs;
- the lights and the props are pure functions of τ;
- TimeScale is `C.Rate(t)`;
- FX-SUN is a placement, not a simulation.

FX's share of the director budget is ≤ 0.2 ms on average, inside `BeastDirector324`'s MicroProfiler label. The prop tracks add about 0.05 ms at the launch (31 CFrames into one `BulkMoveTo`). This stays "unprofiled" until captured (CLEANUP-15).

## 8. What C7 must add to the engine (`BeastFX324` from `SpiderFX323U`, smallest diff)

1. **Spaces.** `space = "arena"`: F = the A frame, a constant (`C.Train(τ)` becomes `C.Arena`); delete the train-only paths (headwind, `rateFrom.actor == "train"`, the cab wrap, every `SpiderWebs316` call, the webs build, splats and the cocoon). `space = "city"` is not used.
2. **Kind `sky`** (FX-SUN, §2.4): a carrier placed at `cam.Position + Ŝ_W·D` after the camera update; the three layers emitted once at `new()` with long life, `LockedToPart`, not time-scaled; per-shot size keys on real t write `Size` for live particles. Plus the Beam fallback.
3. **Kind `prop`** with tracks `keys`, `ballistic` (impulses, floor stop, spin), `appear` and `swap` (§5.1), evaluated from τ every frame; hidden before start; `BulkMoveTo`; teardown with the FX folder. Props come from `Beast324Assets` via the stage (`stage:Prop(src)` returns a fresh clone of the copied group).
4. **Emitter orientation fields.** `planeNormal` (orient the emitter's attachment so its +Y is the given A direction, for Disc fans across an axis); rows whose layer uses `shape[1] == "Sphere"` parent the emitter to the carrier Part, not an Attachment. G1 confirms the Disc/Outward behaviour: it emits radially in the attachment's XZ plane, which 323's `dustFlip` already assumed (open question 6).
5. **`dir` from the contact.** `dir = "K-06"` resolves to the opponent's launch direction, `C.Velocity("target", 7.3375 + 1/60).Unit` (§4.9); `dirFallback` is the literal vector used if that is degenerate.
6. **`ringFadeAbove`** actually implemented. At the burst: H from the live camera; for each ring layer, find u* where size(u) > ringFadeAbove·H and rewrite that emitter's Transparency sequence so it is ≥ 0.75 from u*.
7. **TimeScale** = `C.Rate(t)`, with 0.05 inside holds (`C.HoldAt(t)`), replacing the `timeScale` keys; streams multiply `Rate` by TimeScale when G1 shows the engine does not slow emission.
8. **Lights.** `lightValue` treats any preset with `peak` as a hit curve (not only `"lightHit"`); presets `lightClash`, `lightBoom`, `lightCrash` (§9.1). The light position for `where.space = "arena"` comes from the A frame.
9. **Flashes.** The director's single 17.0 latch becomes a list read from `fx` rows of kind `screen` (`at`, preset), each with its own latch and its own frame transparencies and ColorCorrection bump. ReducedFlashes uses the warm vignette colour (72, 52, 30) and per-flash alpha.
10. **The grade** evaluates on real t (`C.Grade(t)`).
11. **The tables** `FIT`, `MIN1` and `REDUCED_ADD` key on this chapter's layer names (§9.8). `LOW_DROP` is empty: all drops are `lowTier = "drop"` rows. The Low prop list is `lowTier = "drop"` on props.
12. **Generated rows:** SPRINT_* from C2's K-03 plant list (§4.4). LAND1_MACE's fallback witness.
13. **Witnesses** used by FX, to be defined by C2/C3 with these names:
    - Battle Beast: `HumanoidRootPart`, `head`, `chest`, `sole_L`, `sole_R`, `palm_R`, `maceHead`;
    - the opponent: `HumanoidRootPart`, `fist_R`, `head`;
    - the contacts `K-05` and `K-06`.
14. **QA gate:** `BeastQA324FX = false` (Studio only) turns particles, props-in-motion and the FX light off. Props snap to their final pose, so the effects-off review still sees the set.
15. **Stage lighting** (`BeastStage324`): the §9.4 values; `GlobalShadows` added to `SAVED`; `BeastSky324` and `BeastAir324`; the G1 sun search (§9.9) in the harness, never in the runtime.

## 9. Complete data

Every block below is parse-checked: `stylua --check` reports formatting differences only, no syntax errors. A reference check (`refcheck.py`, receipt R12) confirms that:

- every preset's layers exist;
- every row's layer counts belong to its preset;
- only the 12 texture keys of §1.3 occur;
- all 41 emitter colours pass the QA-VFX-07 hue probe.

Times in `fx` and `props` are τ unless a row says `clock = "t"`. `grade` and FX-SUN's `scaleKeys` are real t. Fields marked (ext) are proposals to C7 (§8).

### 9.1 `LAYERS` and `PRESETS` (§9.2 is the `PRESETS` table at the end of this block)

```lua
-- ===== BeastFX324.LAYERS / PRESETS (C4). One layer = one emitter, light or screen template; PRESETS name the layers a row uses.
-- tex = key of T = merge(VFXTextures181, VFXTextures165) (no key collides); size = {{u, studs}} at row scale 1;
-- col = {{u, r, g, b}}; transp = {{u, value}}; space T = locked to the carrier, W = world-space particles, S = sky carrier.
-- face sets EmissionDirection on the carrier's own axes (overrides dir); without face, dir (A) aims the attachment (Front).
-- timeScaled defaults true for bursts and streams (TimeScale = C.Rate(t), 0.05 in holds); false only for the sun.
local LAYERS={
  -- FX-SUN (kind "sky"; emitted once at new(); sizes come from the row, studs at D = 300)
  sunCore={tex="orb",space="S",life={30,30},speed={0,0},orient="FacingCamera",size={{0,1},{1,1}},col={{0,255,232,190}},
    transp={{0,0.12},{1,0.12}},emission=0,influence=0,timeScaled=false},
  sunHalo={tex="orb",space="S",life={30,30},speed={0,0},orient="FacingCamera",size={{0,1},{1,1}},col={{0,255,214,160}},
    transp={{0,0.72},{1,0.72}},emission=0.15,influence=0,timeScaled=false},
  sunRays={tex="VFX_flare",space="S",life={30,30},speed={0,0},rot={0,0},orient="FacingCamera",size={{0,1},{1,1}},
    col={{0,255,226,184}},transp={{0,0.80},{1,0.80}},emission=0.10,influence=0,timeScaled=false},
  -- contact accents (K-05, K-06)
  flareCore={tex="orb",space="T",life={0.07,0.09},speed={0,0},orient="FacingCamera",size={{0,0.6},{0.25,1},{1,0.75}},
    col={{0,255,232,190}},transp={{0,0.2},{1,1}},emission=0.25,influence=0,zoffset=-0.5},
  flareRays={tex="VFX_flare",space="T",life={0.10,0.12},speed={0,0},rot={0,360},orient="FacingCamera",size={{0,0.5},{0.3,1},{1,0.8}},
    col={{0,255,214,160}},transp={{0,0.35},{1,1}},emission=0.3,influence=0,zoffset=-0.5},
  ringBright={tex="ring_sharp",space="T",life={0.20,0.22},speed={0,0},rot={0,360},orient="FacingCamera",
    size={{0,0.12},{0.15,0.45},{0.4,0.8},{1,1}},col={{0,255,226,180}},transp={{0,0.3},{0.5,0.65},{1,1}},emission=0.35,influence=0},
  ringDark={tex="ring_soft",space="T",life={0.32,0.36},speed={0,0},rot={0,360},orient="FacingCamera",
    size={{0,0.15},{0.2,0.5},{0.5,0.85},{1,1}},col={{0,112,84,56}},transp={{0,0.45},{1,1}},emission=0,influence=0.4},
  ringAcross={tex="ring_sharp",space="T",life={0.24,0.26},speed={0.01,0.01},rot={0,360},orient="VelocityPerpendicular",
    size={{0,0.12},{0.15,0.45},{0.4,0.8},{1,1}},col={{0,255,226,180}},transp={{0,0.35},{0.5,0.7},{1,1}},emission=0.3,influence=0},
  ringAcrossDark={tex="ring_soft",space="T",life={0.34,0.38},speed={0.01,0.01},rot={0,360},orient="VelocityPerpendicular",
    size={{0,0.15},{0.2,0.5},{0.5,0.85},{1,1}},col={{0,112,84,56}},transp={{0,0.5},{1,1}},emission=0,influence=0.4},
  shockFront={tex="VFX_shockwave_ring",space="T",life={0.5,0.5},speed={0,0},orient="FacingCamera",size={{0,0.03},{1,1}},
    col={{0,255,232,200}},transp={{0,0.4},{0.15,0.6},{0.5,0.82},{1,1}},emission=0.2,influence=0},
  crescent={tex="crescent_thin",space="T",life={0.14,0.20},speed={22,36},spread={40,40},drag=6,orient="VelocityParallel",
    size={{0,1.4},{1,3.2}},col={{0,246,226,196}},transp={{0,0.25},{1,1}},emission=0.35,influence=0.2},
  crescentDisc={tex="crescent_thin",space="T",life={0.14,0.20},speed={22,36},shape={"Disc","Outward","Surface"},drag=6,
    orient="VelocityParallel",size={{0,1.4},{1,3.2}},col={{0,246,226,196}},transp={{0,0.25},{1,1}},emission=0.35,influence=0.2},
  sparkSand={tex="VFX_spark_streak",space="T",life={0.14,0.26},speed={30,60},spread={35,35},drag=6,orient="VelocityParallel",
    size={{0,0.38},{1,0.08}},squash=-2,col={{0,255,226,170},{1,232,176,104}},transp={{0,0},{1,1}},emission=0.45,influence=0,accel={0,-30,0}},
  sparkDisc={tex="VFX_spark_streak",space="T",life={0.14,0.26},speed={30,60},shape={"Disc","Outward","Surface"},drag=6,
    orient="VelocityParallel",size={{0,0.38},{1,0.08}},squash=-2,col={{0,255,226,170},{1,232,176,104}},transp={{0,0},{1,1}},
    emission=0.45,influence=0,accel={0,-30,0}},
  -- dust, sand, grit (normal blend, lit by the scene)
  dustPuff={tex="VFX_smoke_puff",space="W",life={0.6,1.0},speed={6,12},spread={60,60},drag=4,rot={0,360},rotSpeed={-30,30},
    size={{0,0.5},{1,1}},col={{0,214,170,118}},transp={{0,0.4},{0.6,0.65},{1,1}},emission=0,influence=1,accel={0,1.2,0}},
  dustFront={tex="VFX_smoke_flip4x4",flipbook={"Grid4x4","OneShot"},space="W",life={0.7,1.1},speed={8,14},
    shape={"Disc","Outward","Surface"},face="Top",drag=3.5,rot={0,360},size={{0,0.35},{1,1}},col={{0,214,170,118}},
    transp={{0,0.35},{1,1}},emission=0,influence=1,accel={0,0.8,0}},
  dustWall={tex="VFX_smoke_flip4x4",flipbook={"Grid4x4","OneShot"},space="W",life={1.3,1.8},speed={70,95},
    shape={"Disc","Outward","Surface"},face="Top",drag=1.5,rot={0,360},size={{0,0.4},{0.4,0.85},{1,1}},col={{0,214,170,118}},
    transp={{0,0.4},{0.5,0.6},{1,1}},emission=0,influence=1,accel={0,1.5,0}},
  domeShell={tex="VFX_smoke_puff",space="W",life={0.9,1.2},speed={95,125},shape={"Sphere","Outward","Surface"},drag=1.2,
    rot={0,360},rotSpeed={-20,20},size={{0,0.3},{1,1}},col={{0,226,196,150}},transp={{0,0.62},{0.5,0.78},{1,1}},emission=0,influence=0.8},
  dustColumn={tex="VFX_smoke_flip4x4",flipbook={"Grid4x4","OneShot"},space="W",life={1.0,1.4},speed={10,22},spread={12,12},drag=1.6,
    rot={0,360},size={{0,0.5},{1,1}},col={{0,214,170,118}},transp={{0,0.4},{0.6,0.6},{1,1}},emission=0,influence=1,accel={0,2,0}},
  peel={tex="VFX_smoke_puff",space="W",life={0.8,1.2},speed={8,14},spread={30,30},drag=2.5,rot={0,360},rotSpeed={-25,25},
    size={{0,0.6},{1,1}},col={{0,210,172,128}},transp={{0,0.45},{1,1}},emission=0,influence=1,accel={0,-2,0}},
  stoneDust={tex="VFX_smoke_puff",space="W",life={0.6,1.0},speed={6,12},spread={50,50},drag=3,rot={0,360},rotSpeed={-30,30},
    size={{0,0.5},{1,1}},col={{0,210,172,128}},transp={{0,0.4},{1,1}},emission=0,influence=1,accel={0,-1,0}},
  grit={tex="rocks",space="W",life={0.9,1.4},speed={20,50},spread={35,35},drag=0.4,rot={0,360},rotSpeed={-90,90},orient="FacingCamera",
    size={{0,1},{1,0.9}},col={{0,199,153,107}},transp={{0,0.05},{0.85,0.1},{1,1}},emission=0,influence=1,accel={0,-60,0}},
  chips={tex="rocks",space="W",life={0.8,1.2},speed={8,16},spread={40,40},drag=0.5,rot={0,360},rotSpeed={-120,120},orient="FacingCamera",
    size={{0,0.5},{1,0.45}},col={{0,199,153,107}},transp={{0,0.05},{1,1}},emission=0,influence=1,accel={0,-60,0}},
  grain={tex="VFX_spark_dot",space="W",life={0.6,1.0},speed={14,34},spread={35,35},drag=0.8,orient="FacingCamera",
    size={{0,0.22},{1,0.16}},col={{0,232,204,160}},transp={{0,0.1},{1,1}},emission=0.1,influence=0.8,accel={0,-60,0}},
  trickle={tex="VFX_spark_dot",space="W",life={0.5,0.8},speed={1,2},spread={20,20},face="Bottom",orient="FacingCamera",
    size={{0,0.14},{1,0.12}},col={{0,214,170,118}},transp={{0,0.2},{1,1}},emission=0,influence=0.8,accel={0,-40,0}},
  sandShed={tex="VFX_spark_dot",space="W",life={0.5,0.8},speed={1,3},spread={180,180},orient="FacingCamera",
    size={{0,0.16},{1,0.12}},col={{0,214,170,118}},transp={{0,0.3},{1,1}},emission=0,influence=0.8,accel={0,-30,0}},
  -- ground rings
  ringGround={tex="VFX_shockwave_ring",space="W",life={0.36,0.42},speed={0.01,0.01},face="Top",orient="VelocityPerpendicular",
    size={{0,0.2},{1,1}},col={{0,205,170,128}},transp={{0,0.45},{1,1}},emission=0,influence=1},
  ringGroundBig={tex="VFX_shockwave_ring",space="W",life={0.9,0.9},speed={0.01,0.01},face="Top",orient="VelocityPerpendicular",
    size={{0,0.05},{0.4,0.6},{1,1}},col={{0,205,170,128}},transp={{0,0.5},{0.4,0.75},{1,1}},emission=0,influence=1},
  ringGroundDark={tex="ring_soft",space="W",life={0.5,0.5},speed={0.01,0.01},face="Top",orient="VelocityPerpendicular",
    size={{0,0.2},{1,1}},col={{0,150,108,72}},transp={{0,0.55},{1,1}},emission=0,influence=1},
  -- air: body streaks, wakes, shear
  windBody={tex="VFX_wind_strip",space="W",life={0.16,0.26},speedOfV={0.6,1},spread={24,24},face="Back",orient="VelocityParallel",
    size={{0,1.4},{1,0.7}},squash=-3,col={{0,246,230,204}},transp={{0,1},{0.2,0.55},{1,1}},emission=0.25,influence=0.3},
  wakeRing={tex="ring_soft",space="W",life={0.36,0.42},speed={1,2},face="Back",orient="VelocityPerpendicular",
    size={{0,0.1},{1,1}},col={{0,246,226,196}},transp={{0,0.55},{1,1}},emission=0.2,influence=0.3},
  wakeCres={tex="crescent_thin",space="W",life={0.18,0.26},speed={14,24},spread={28,28},face="Back",drag=3,orient="VelocityParallel",
    size={{0,1.2},{1,2.6}},col={{0,246,226,196}},transp={{0,0.45},{1,1}},emission=0.3,influence=0.2},
  -- the roar
  roarRing={tex="VFX_shockwave_ring",space="W",life={0.5,0.5},speed={0.01,0.01},face="Top",orient="VelocityPerpendicular",
    size={{0,0.1},{0.3,0.55},{1,1}},col={{0,226,200,160}},transp={{0,0.5},{1,1}},emission=0,influence=1},
  roarSheet={tex="VFX_smoke_flip4x4",flipbook={"Grid4x4","OneShot"},space="W",life={0.7,1.0},speed={26,34},
    shape={"Disc","Outward","Surface"},face="Top",drag=2.4,rot={0,360},size={{0,0.6},{1,1}},col={{0,214,170,118}},
    transp={{0,0.45},{1,1}},emission=0,influence=1},
  roarGrains={tex="VFX_spark_streak",space="W",life={0.3,0.5},speed={30,48},shape={"Disc","Outward","Surface"},face="Top",drag=2,
    orient="VelocityParallel",size={{0,0.22},{1,0.06}},squash=-1.5,col={{0,232,204,160}},transp={{0,0.1},{1,1}},emission=0.1,influence=0.8},
  roarSky={tex="ring_soft",space="W",life={0.6,0.6},speed={4,6},face="Top",orient="VelocityPerpendicular",size={{0,0.15},{1,1}},
    col={{0,246,226,196}},transp={{0,0.82},{1,1}},emission=0.1,influence=0.2},
  -- ambient air
  motes={tex="VFX_spark_dot",space="W",life={1.6,2.4},speed={0.3,0.9},spread={180,180},orient="FacingCamera",
    shape={"Box","Outward","Volume"},size={{0,0},{0.2,0.16},{0.8,0.16},{1,0}},col={{0,255,220,170}},
    transp={{0,1},{0.3,0.5},{0.7,0.55},{1,1}},emission=0.3,influence=0.2},
  drift={tex="VFX_wind_strip",space="W",life={0.8,1.4},speed={5,9},spread={6,6},face="Right",orient="VelocityParallel",
    shape={"Box","Outward","Volume"},size={{0,1.6},{1,1.0}},squash=-3,col={{0,226,200,160}},transp={{0,1},{0.25,0.78},{0.75,0.8},{1,1}},
    emission=0,influence=0.9},
  haze={tex="VFX_smoke_puff",space="W",life={3.0,4.0},speed={0.5,1.5},spread={20,20},face="Right",shape={"Box","Outward","Volume"},
    rot={0,360},rotSpeed={-5,5},size={{0,6},{1,9}},col={{0,220,190,150}},transp={{0,1},{0.3,0.86},{0.7,0.88},{1,1}},emission=0,influence=0.8},
  -- the FX light (one PointLight; tau curves) and the two screen flashes (real t)
  lightClash={light={color={255,206,150},range=22},peak=1.6,hold=3/60,decay="quad",dur=0.28},
  lightBoom={light={color={255,206,150},range=28},peak=2.0,hold=4/60,decay="quad",dur=0.36},
  lightCrash={light={color={255,214,170},range=20},peak=1.3,hold=2/60,decay="quad",dur=0.30},
  flashClash={screen={color={255,214,160},transp={0.86,0.90},ccBrightness={0.02,0.01},ccTint={255,232,206}},
    reduced={vignetteColor={72,52,30},vignette=0.7,decay=0.08}},
  flashBoom={screen={color={255,214,160},transp={0.78,0.84},ccBrightness={0.04,0.02},ccTint={255,232,206}},
    reduced={vignetteColor={72,52,30},vignette=0.8,decay=0.08}},
}
local PRESETS={
  sun={"sunCore","sunHalo","sunRays"},
  clash={"flareCore","flareRays","ringBright","crescentDisc","sparkDisc"},clashAfter={"ringDark","dustPuff"},
  boom={"flareCore","flareRays","ringAcross","crescent","sparkSand","dustPuff"},boomAfter={"ringAcrossDark","ringDark"},
  shockFront={"shockFront"},dome={"domeShell"},groundBoom={"ringGroundBig","ringGroundDark","dustWall"},
  peel={"peel","grain"},pillar={"stoneDust","chips"},column={"dustColumn"},legBoom={"ringAcross","ringAcrossDark"},
  landBig={"ringGround","dustFront","grain","grit"},landHeavy={"ringGround","dustFront","dustPuff","grain"},
  launch={"ringGround","dustFront","dustPuff","grit","grain"},crash={"ringGround","dustFront","dustPuff","grit","grain"},
  puff={"dustPuff","grain"},front={"dustFront"},wisp={"dustPuff"},
  windBody={"windBody"},wake={"wakeRing"},shear={"wakeCres"},trickle={"trickle"},shed={"sandShed"},
  roarSheet={"roarSheet"},roarRing={"roarRing"},roarGrains={"roarGrains"},roarSky={"roarSky"},
  drift={"drift"},motes={"motes"},haze={"haze"},
  lightClash={"lightClash"},lightBoom={"lightBoom"},lightCrash={"lightCrash"},flashClash={"flashClash"},flashBoom={"flashBoom"},
}
```

### 9.3 `fx` rows (§9.5: the SUN row at the top is FX-SUN)

```lua
-- ===== BeastData324 child "fx" (C4). Times: tau (body clock) unless clock = "t" (real). Positions in A (space = "arena").
-- (ext) fields for C7: kind "sky", planeNormal, dir = "K-06", ringFadeAbove (implemented), where.fallback, lowTier on any row.
local fx={
  -- FX-SUN (kind sky: carrier at camera + S_W * D every frame; sizes in studs at D; scale keys on real t)
  {id="SUN",kind="sky",preset="sun",dirA={-0.891,0.454,-0.023},D=300,size={sunCore=12.6,sunHalo=52.5,sunRays=84.3},
    scaleKeys={{0,1},{2.5833,1},{2.60,0.85},{4.3833,0.85},{4.40,1},{6.5833,1},{6.60,1.15},{8.7333,1.15},{8.75,1}},
    lowLayers={"sunCore","sunHalo"}},
  -- FX-WIND (whole cut)
  {id="WIND_DRIFT",kind="stream",t0=0.30,t1=15.7708,where={space="arena",pos={0,0.6,0},box={110,1.2,110}},preset="drift",rate={{0.30,14}}},
  {id="WIND_MOTES",kind="stream",t0=0.30,t1=15.7708,where={space="arena",pos={0,14,0},box={90,30,90}},preset="motes",rate={{0.30,10}}},
  -- FX-VAULT
  {id="VAULT_AIR",kind="stream",t0=0.30,t1=1.4333,where={actor="beast",part="HumanoidRootPart",align="velocity"},preset="windBody",
    rate={{0.30,36}},rateFrom={actor="beast",vMin=20,vMax=60}},
  {id="VAULT_SHED",kind="stream",t0=0.30,t1=1.40,where={actor="beast",witness={"chest","head"}},preset="shed",rate={{0.30,7}},lowTier="drop"},
  -- FX-LAND1 (K-01)
  {id="LAND1",kind="burst",at=1.4333,where={space="arena",pos={0,0,55.6}},preset="landBig",
    layers={ringGround=1,dustFront=12,grain=24,grit=6},size={ringGround=9.0,dustFront=3.0,grit=0.8},dir={0,0.45,-0.89},fit=true},
  {id="LAND1_MACE",kind="burst",at=1.4333,where={actor="beast",witness="maceHead",fallback={witness="palm_R"}},preset="puff",
    layers={dustPuff=4,grain=10},size={dustPuff=1.3},dir={0,0.8,-0.6}},
  {id="LAND1_SKID",kind="stream",t0=1.4333,t1=1.55,where={actor="beast",witness={"sole_L","sole_R"}},preset="puff",
    rate={{1.4333,30}},layers={dustPuff=20,grain=30},dir={0,0.4,-0.92}},
  {id="MACE_TRICKLE",kind="stream",t0=1.80,t1=2.40,where={actor="beast",witness="maceHead"},preset="trickle",rate={{1.80,8}},
    lowTier="drop",skipOnFallback=true},
  -- FX-SPRINT (generated from C2's K-03 plants; nominal rows below are replaced)
  {id="SPRINT_01",kind="burst",at=3.45,where={actor="beast",witness="sole_L"},preset="puff",layers={dustPuff=2,grain=4},size={dustPuff=0.9},dir={0,0.5,0.86}},
  {id="SPRINT_02",kind="burst",at=3.70,where={actor="beast",witness="sole_R"},preset="puff",layers={dustPuff=2,grain=4},size={dustPuff=0.9},dir={0,0.5,0.86}},
  {id="SPRINT_03",kind="burst",at=3.95,where={actor="beast",witness="sole_L"},preset="puff",layers={dustPuff=2,grain=4},size={dustPuff=0.9},dir={0,0.5,0.86}},
  {id="SPRINT_04",kind="burst",at=4.20,where={actor="beast",witness="sole_R"},preset="puff",layers={dustPuff=2,grain=4},size={dustPuff=0.9},dir={0,0.5,0.86}},
  {id="SPRINT_05",kind="burst",at=4.45,where={actor="beast",witness="sole_L"},preset="puff",layers={dustPuff=2,grain=4},size={dustPuff=0.9},dir={0,0.5,0.86}},
  {id="SPRINT_06",kind="burst",at=4.70,where={actor="beast",witness="sole_R"},preset="puff",layers={dustPuff=2,grain=4},size={dustPuff=0.9},dir={0,0.5,0.86}},
  {id="SPRINT_07",kind="burst",at=4.95,where={actor="beast",witness="sole_L"},preset="puff",layers={dustPuff=2,grain=4},size={dustPuff=0.9},dir={0,0.5,0.86}},
  {id="SPRINT_08",kind="burst",at=5.20,where={actor="beast",witness="sole_R"},preset="puff",layers={dustPuff=2,grain=4},size={dustPuff=0.9},dir={0,0.5,0.86}},
  {id="SPRINT_09",kind="burst",at=5.45,where={actor="beast",witness="sole_L"},preset="puff",layers={dustPuff=2,grain=4},size={dustPuff=0.9},dir={0,0.5,0.86}},
  {id="SPRINT_10",kind="burst",at=5.70,where={actor="beast",witness="sole_R"},preset="puff",layers={dustPuff=2,grain=4},size={dustPuff=0.9},dir={0,0.5,0.86}},
  {id="LOAD",kind="burst",at=5.85,where={actor="beast",witness={"sole_L","sole_R"}},preset="puff",layers={dustPuff=2,grain=3},size={dustPuff=0.9},dir={0,0.6,0.8}},
  -- FX-DIVE (the opponent; speed-gated)
  {id="DIVE_AIR",kind="stream",t0=3.40,t1=7.0875,where={actor="target",part="HumanoidRootPart",align="velocity"},preset="windBody",
    rate={{3.40,40}},rateFrom={actor="target",vMin=12,vMax=40}},
  {id="DIVE_SHEAR",kind="stream",t0=3.40,t1=7.0875,where={actor="target",witness="fist_R",align="velocity"},preset="shear",
    rate={{3.40,26}},rateFrom={actor="target",vMin=15,vMax=40}},
  {id="DIVE_WAKE",kind="stream",t0=3.40,t1=7.0875,where={actor="target",witness="fist_R",align="velocity"},preset="wake",
    rate={{3.40,8}},rateFrom={actor="target",vMin=15,vMax=40},size={wakeRing=5}},
  -- FX-LAUNCH (6.20) and FX-SLOW (the rise wake)
  {id="LAUNCH_BLAST",kind="burst",at=6.20,where={space="arena",pos={0,0,16}},preset="launch",
    layers={ringGround=1,dustFront=14,dustPuff=6,grit=22,grain=40},size={ringGround=10,dustFront=3.4,dustPuff=2.0,grit=1.1},
    dir={0,0.95,-0.30}},
  {id="LAUNCH_BOOM",kind="burst",at=6.2167,where={space="arena",pos={0,2.5,15.6}},preset="legBoom",
    layers={ringAcross=1,ringAcrossDark=1},size={ringAcross=9,ringAcrossDark=11},dir={0,0.955,-0.296}},
  {id="RISE_AIR",kind="stream",t0=6.20,t1=7.0875,where={actor="beast",part="HumanoidRootPart",align="velocity"},preset="windBody",
    rate={{6.20,40}}},
  {id="RISE_WAKE",kind="stream",t0=6.22,t1=7.05,where={actor="beast",part="HumanoidRootPart",align="velocity"},preset="wake",
    rate={{6.22,9}},size={wakeRing=5}},
  -- FX-CLASH (K-05, real 9.00, hold 3)
  {id="CLASH_A",kind="burst",at=7.0875,where={contact="K-05"},preset="clash",
    layers={flareCore=1,flareRays=1,ringBright=1,crescentDisc=10,sparkDisc=20},size={flareCore=2.6,flareRays=4.2,ringBright=9},
    planeNormal={0,0,1},behind=0.6,fit=true},
  {id="CLASH_B",kind="burst",at=7.1042,where={contact="K-05",captureAt=7.0875},preset="clashAfter",layers={ringDark=1,dustPuff=4},
    size={ringDark=12,dustPuff=1.6},dir={0,0.6,0},fit=true},
  {id="LIGHT_CLASH",kind="light",at=7.0875,where={contact="K-05"},preset="lightClash"},
  {id="FLASH_CLASH",kind="screen",at=9.00,clock="t",preset="flashClash"},
  -- FX-BOOM (K-06, real 9.30, hold 4) = DamageAt
  {id="BOOM_A",kind="burst",at=7.3375,where={contact="K-06"},preset="boom",
    layers={flareCore=1,flareRays=1,ringAcross=1,crescent=12,sparkSand=28,dustPuff=8},
    size={flareCore=3.4,flareRays=6.0,ringAcross=13,dustPuff=2.2},dir="K-06",dirFallback={0,-0.53,-0.85},behind=0.8,fit=true},
  {id="BOOM_B",kind="burst",at=7.3542,where={contact="K-06",captureAt=7.3375},preset="boomAfter",layers={ringAcrossDark=1,ringDark=1},
    size={ringAcrossDark=18,ringDark=16},dir="K-06",dirFallback={0,-0.53,-0.85},fit=true},
  {id="BOOM_FRONT",kind="burst",at=7.3375,where={contact="K-06"},preset="shockFront",layers={shockFront=1},size={shockFront=133},
    ringFadeAbove=0.6},
  {id="BOOM_DOME",kind="burst",at=7.3542,where={contact="K-06",captureAt=7.3375},preset="dome",layers={domeShell=56},size={domeShell=9},
    carrierSize={2,2,2}},
  {id="LIGHT_BOOM",kind="light",at=7.3375,where={contact="K-06"},preset="lightBoom"},
  {id="FLASH_BOOM",kind="screen",at=9.30,clock="t",preset="flashBoom"},
  {id="BOOM_GROUND",kind="burst",at=7.5708,where={space="arena",pos={0,0.05,0}},preset="groundBoom",
    layers={ringGroundBig=1,ringGroundDark=1,dustWall=40},size={ringGroundBig=120,ringGroundDark=40,dustWall=4.0}},
  -- column tops (front arrival = 7.3375 + d / 120, on real frames)
  {id="PEEL_LINTEL",kind="burst",at=7.7208,where={space="arena",pos={5.0,25.5,45.1}},preset="peel",layers={peel=6,grain=8},size={peel=2.2},dir={0.11,-0.08,0.99}},
  {id="PEEL_NW",kind="burst",at=7.7208,where={space="arena",pos={-5.1,23.9,45.7}},preset="peel",layers={peel=6,grain=8},size={peel=2.2},dir={-0.11,-0.09,0.99}},
  {id="PEEL_NE",kind="burst",at=7.7208,where={space="arena",pos={44.2,23.9,12.9}},preset="peel",layers={peel=6,grain=8},size={peel=2.2},dir={0.96,-0.09,0.28},lowTier="drop"},
  {id="PEEL_NNW",kind="burst",at=7.7375,where={space="arena",pos={15.1,23.9,44.5}},preset="peel",layers={peel=6,grain=8},size={peel=2.2},dir={0.32,-0.09,0.94}},
  {id="PEEL_SW",kind="burst",at=7.7375,where={space="arena",pos={-45.1,21.9,-13.2}},preset="peel",layers={peel=6,grain=8},size={peel=2.2},dir={-0.95,-0.13,-0.28},lowTier="drop"},
  {id="PEEL_SE",kind="burst",at=7.7375,where={space="arena",pos={5.3,23.9,-47.7}},preset="peel",layers={peel=6,grain=8},size={peel=2.2},dir={0.11,-0.09,-0.99},lowTier="drop"},
  -- FX-PILLAR (the swap and the shards are props)
  {id="PILLAR_BURST",kind="burst",at=7.6542,where={space="arena",pos={16.09,3.4,24.14}},preset="pillar",layers={stoneDust=8,chips=10},
    size={stoneDust=2.0},dir={-0.53,0.30,-0.79}},
  -- the knock-down and the recoil
  {id="FALL_TG",kind="stream",t0=7.3375,t1=8.1708,where={actor="target",part="HumanoidRootPart",align="velocity"},preset="windBody",rate={{7.3375,50}}},
  {id="FALL_WAKE",kind="stream",t0=7.3375,t1=8.1708,where={actor="target",part="HumanoidRootPart",align="velocity"},preset="wake",
    rate={{7.3375,6}},size={wakeRing=5},lowTier="drop"},
  {id="RECOIL_BB",kind="stream",t0=7.3375,t1=8.6708,where={actor="beast",part="HumanoidRootPart",align="velocity"},preset="windBody",
    rate={{7.3375,24}},lowTier="drop"},
  -- FX-CRASH (K-07, real 10.20)
  {id="CRASH_A",kind="burst",at=8.1708,where={space="arena",pos={0,0.1,-24}},preset="crash",
    layers={ringGround=1,dustFront=16,dustPuff=6,grit=16,grain=30},size={ringGround=14,dustFront=3.6,dustPuff=2.4,grit=1.0},dir={0,0.6,-0.8},fit=true},
  {id="CRASH_COLUMN",kind="burst",at=8.1708,where={space="arena",pos={0,0.5,-24}},preset="column",layers={dustColumn=8},size={dustColumn=3.2},dir={0,1,0}},
  {id="LIGHT_CRASH",kind="light",at=8.1708,where={space="arena",pos={0,2,-24}},preset="lightCrash"},
  -- FX-LAND2 (K-08, real 10.70) and the steps
  {id="LAND2",kind="burst",at=8.6708,where={space="arena",pos={1.0,0.05,-11.5}},preset="landHeavy",
    layers={ringGround=1,dustFront=10,dustPuff=4,grain=16},size={ringGround=7,dustFront=2.8,dustPuff=1.6},dir={0,0.5,0.87},fit=true},
  {id="LAND2_SKID",kind="stream",t0=8.6708,t1=8.80,where={actor="beast",witness={"palm_R","sole_L","sole_R"}},preset="puff",
    rate={{8.6708,24}},layers={dustPuff=18,grain=24},dir={0,0.4,-0.92}},
  {id="RISE2_GRAINS",kind="stream",t0=9.1708,t1=9.70,where={actor="beast",witness="palm_R"},preset="trickle",rate={{9.1708,6}},lowTier="drop"},
  {id="STEP_1",kind="burst",at=9.9208,where={actor="beast",witness="sole_L"},preset="puff",layers={dustPuff=2,grain=3},size={dustPuff=0.8},dir={0,0.5,-0.86}},
  {id="STEP_2",kind="burst",at=10.4208,where={actor="beast",witness="sole_R"},preset="puff",layers={dustPuff=2,grain=3},size={dustPuff=0.8},dir={0,0.5,-0.86}},
  {id="STEP_3",kind="burst",at=10.9208,where={actor="beast",witness="sole_L"},preset="puff",layers={dustPuff=2,grain=3},size={dustPuff=0.8},dir={0,0.5,-0.86}},
  -- FX-ROAR (real 13.05-14.20)
  {id="ROAR_BRACE",kind="burst",at=11.0208,where={actor="beast",witness={"sole_L","sole_R"}},preset="puff",layers={dustPuff=2,grain=0},size={dustPuff=1.0},dir={0,0.5,0.86}},
  {id="ROAR_SHEET",kind="burst",at=11.2708,where={space="arena",pos={0.6,0.1,-18.5}},preset="roarSheet",layers={roarSheet=20},size={roarSheet=2.6}},
  {id="ROAR_RING_1",kind="burst",at=11.2708,where={space="arena",pos={0.6,0.1,-18.5}},preset="roarRing",layers={roarRing=1},size={roarRing=12}},
  {id="ROAR_RING_2",kind="burst",at=11.4208,where={space="arena",pos={0.6,0.1,-18.5}},preset="roarRing",layers={roarRing=1},size={roarRing=14}},
  {id="ROAR_RING_3",kind="burst",at=11.5708,where={space="arena",pos={0.6,0.1,-18.5}},preset="roarRing",layers={roarRing=1},size={roarRing=16}},
  {id="ROAR_RING_4",kind="burst",at=11.7208,where={space="arena",pos={0.6,0.1,-18.5}},preset="roarRing",layers={roarRing=1},size={roarRing=18}},
  {id="ROAR_RING_5",kind="burst",at=11.8708,where={space="arena",pos={0.6,0.1,-18.5}},preset="roarRing",layers={roarRing=1},size={roarRing=20}},
  {id="ROAR_RING_6",kind="burst",at=12.0208,where={space="arena",pos={0.6,0.1,-18.5}},preset="roarRing",layers={roarRing=1},size={roarRing=22}},
  {id="ROAR_GRAINS",kind="stream",t0=11.2708,t1=12.0208,where={space="arena",pos={0.6,0.15,-18.5}},preset="roarGrains",rate={{11.2708,60}}},
  {id="ROAR_CRATER",kind="burst",at=11.3208,where={space="arena",pos={0,0.3,-22}},preset="front",layers={dustFront=8},size={dustFront=2.4},
    dir={0,0.2,-1}},
  {id="ROAR_SKY",kind="stream",t0=11.30,t1=12.05,where={actor="beast",witness="head",off={0,2.5,0.4}},preset="roarSky",rate={{11.30,6}},
    size={roarSky=4},lowTier="drop"},
  -- FX-SETTLE (S09)
  {id="SETTLE_MOTES",kind="stream",t0=12.5708,t1=15.7708,where={space="arena",pos={0,4,-20},box={30,10,30}},preset="motes",rate={{12.5708,8}}},
  {id="SETTLE_HAZE",kind="stream",t0=12.5708,t1=15.7708,where={space="arena",pos={0,2,-16},box={60,6,60}},preset="haze",rate={{12.5708,2}},lowTier="drop"},
  {id="CRATER_WISP",kind="stream",t0=12.5708,t1=15.7708,where={space="arena",pos={0,0.4,-24},box={4,0.5,4}},preset="wisp",rate={{12.5708,3}},
    dir={0,1,0}},
  {id="STIR_TG",kind="burst",at=13.4708,where={actor="target",witness="head"},preset="puff",layers={dustPuff=2,grain=0},size={dustPuff=0.8},dir={0,1,0}},
}
```

### 9.4 Stage lighting, sky, atmosphere, post and actor lights (`BeastStage324`, director)

`SUN_G1` is replaced by the G1 result (§2.3). The grade instance starts at the S01 key and is then driven by `grade`. The two flashes are the `screen` rows of §9.3, applied as in §3.5.

```lua
-- ===== BeastStage324 look (C4): Lighting, sky, atmosphere, post, actor lights. Saved and restored exactly as SpiderStage323
-- (Lighting properties in SAVED; the map's Atmosphere / Sky / Clouds parked by reference; our instances destroyed at restore).
local RGB = Color3.fromRGB
local SAVED = { "ClockTime", "Brightness", "Ambient", "OutdoorAmbient", "FogStart", "FogEnd", "FogColor", "EnvironmentDiffuseScale",
	"EnvironmentSpecularScale", "GeographicLatitude", "ColorShift_Top", "ColorShift_Bottom", "ExposureCompensation", "GlobalShadows" }
local SUN_G1 = { clock = 15.9, lat = -61.3 }
local LOOK = {
	ClockTime = SUN_G1.clock,
	GeographicLatitude = SUN_G1.lat,
	Brightness = 2.3,
	Ambient = RGB(128, 112, 100),
	OutdoorAmbient = RGB(156, 136, 118),
	ColorShift_Top = RGB(255, 216, 170),
	ColorShift_Bottom = RGB(110, 104, 120),
	EnvironmentDiffuseScale = 0.5,
	EnvironmentSpecularScale = 0.6,
	ExposureCompensation = 0,
	GlobalShadows = true,
	FogStart = 0,
	FogEnd = 100000,
}
local AIR = { Name = "BeastAir324", Density = 0.38, Offset = 0.20, Color = RGB(232, 170, 112), Decay = RGB(184, 120, 76), Glare = 0.25, Haze = 2.0 }
local SKY = { Name = "BeastSky324", CelestialBodiesShown = false, StarCount = 0 }
local POST = {
	bloom = { Name = "BeastBloom324", Intensity = 0.25, Size = 24, Threshold = 1.4 },
	grade = { Name = "BeastGrade324", Saturation = 0.10, Contrast = 0.12, Brightness = 0, TintColor = RGB(255, 238, 218) },
	rays = "keep CinemaRays132 as found (0.05); add none",
}
local ACTOR_LIGHTS = {
	beastKey = { actor = "beast", part = "Torso", off = { 1.6, 1.4, -2.6 }, color = { 255, 212, 168 }, brightness = 0.8, range = 9 },
	targetRim = { actor = "target", part = "Torso", off = { 1.8, 2.0, 1.2 }, color = { 255, 224, 178 }, brightness = 1.0, range = 8,
		from = 8.1708, offDown = { 0, 0.6, -2.4 }, brightnessDown = 0.8 },
}
return { SAVED = SAVED, LOOK = LOOK, AIR = AIR, SKY = SKY, POST = POST, ACTOR_LIGHTS = ACTOR_LIGHTS }
```

### 9.6 `props`

```lua
-- ===== BeastData324 child "props" (C4, kind "prop"; ext for C7). src = group in Beast324Assets (copied from BattleBeast281Assets FX).
-- keys: {tau, pos, yaw, tilt, ease}; ballistic: hidden before t0, gCine 60, impulses {tau, from, k, reach}, rest = y at rest.
local K={0,28,0}
local props={
  {id="SLAB_1",src="BB281_Slab1",kind="keys",scale=0.8,pos={3.90,0,18.25},yaw=150,
    keys={{0,0.10,6},{6.20,0.10,6},{6.32,1.60,66,"out2"},{6.95,1.60,66},{7.80,0.35,29,"in2"}}},
  {id="SLAB_2",src="BB281_Slab3",kind="keys",scale=0.8,pos={2.89,0,12.55},yaw=230,
    keys={{0,0.10,6},{6.20,0.10,6},{6.32,1.40,58,"out2"},{6.95,1.40,58},{7.80,0.32,34,"in2"}}},
  {id="SLAB_3",src="BB281_Slab5",kind="keys",scale=0.8,pos={-2.89,0,12.55},yaw=310,
    keys={{0,0.10,6},{6.20,0.10,6},{6.32,1.50,55,"out2"},{6.95,1.50,55},{7.80,0.30,25,"in2"}}},
  {id="SLAB_4",src="BB281_Slab7",kind="keys",scale=0.8,pos={-3.90,0,18.25},yaw=30,
    keys={{0,0.10,6},{6.20,0.10,6},{6.32,1.70,68,"out2"},{6.95,1.70,68},{7.80,0.36,36,"in2"}}},
  {id="PIT_L",src="BB281_Crater",kind="appear",at=6.20,pos={0,0,16},yaw=0,scale=0.6,from={0.6,0.2,0.6},over=0.08},
  {id="R01",src="BB281_Debris1",kind="ballistic",scale=1.3,t0=6.20,p0={1.6,0.3,15.0},v0={7.5,52,-9},spin={{0.3,0.2,0.93},220},rest=0.40,impulses={{7.3375,K,30,45}}},
  {id="R02",src="BB281_Debris1",kind="ballistic",scale=0.9,t0=6.20,p0={-1.8,0.3,16.6},v0={-8.0,58,-12},spin={{0.8,0.1,0.59},260},rest=0.28,impulses={{7.3375,K,30,45}}},
  {id="R03",src="BB281_Debris4",kind="ballistic",scale=1.2,t0=6.20,p0={2.4,0.3,17.2},v0={9.5,44,-4},spin={{0.1,0.9,0.42},160},rest=0.48,impulses={{7.3375,K,30,45}}},
  {id="R04",src="BB281_Debris3",kind="ballistic",scale=1.0,t0=6.20,p0={-2.6,0.3,14.6},v0={-10.0,40,-14},spin={{0.6,0.6,0.53},240},rest=0.32,impulses={{7.3375,K,30,45}}},
  {id="R05",src="BB281_Debris1",kind="ballistic",scale=1.5,t0=6.20,p0={3.0,0.3,16.0},v0={12.0,30,-6},spin={{0.2,0.3,0.93},120},rest=0.46,impulses={{7.3375,K,30,45}},lowTier="drop"},
  {id="R06",src="BB281_Debris4",kind="ballistic",scale=0.9,t0=6.20,p0={-1.4,0.3,17.6},v0={-6.5,63,-16},spin={{0.9,0.3,0.31},300},rest=0.36,impulses={{7.3375,K,30,45}}},
  {id="R07",src="BB281_Debris3",kind="ballistic",scale=0.8,t0=6.20,p0={1.2,0.3,14.2},v0={5.5,61,-17},spin={{0.4,0.8,0.45},280},rest=0.26,impulses={{7.3375,K,30,45}}},
  {id="R08",src="BB281_Debris1",kind="ballistic",scale=1.1,t0=6.20,p0={-3.0,0.3,15.6},v0={-11.5,33,-8},spin={{0.7,0.0,0.71},150},rest=0.34,impulses={{7.3375,K,30,45}},lowTier="drop"},
  {id="R09",src="BB281_Debris4",kind="ballistic",scale=1.4,t0=6.20,p0={2.0,0.3,13.8},v0={8.0,36,-15},spin={{0.0,0.6,0.8},140},rest=0.56,impulses={{7.3375,K,30,45}}},
  {id="R10",src="BB281_Debris3",kind="ballistic",scale=0.7,t0=6.20,p0={-2.2,0.3,13.6},v0={-7.0,49,-18},spin={{0.5,0.5,0.71},320},rest=0.22,impulses={{7.3375,K,30,45}}},
  {id="R11",src="BB281_Debris1",kind="ballistic",scale=0.8,t0=6.20,p0={2.8,0.3,18.0},v0={13.0,55,-2},spin={{0.9,0.4,0.17},260},rest=0.25,impulses={{7.3375,K,30,45}},lowTier="drop"},
  {id="R12",src="BB281_Debris3",kind="ballistic",scale=1.2,t0=6.20,p0={-3.2,0.3,17.8},v0={-13.5,47,-3},spin={{0.2,0.9,0.39},180},rest=0.38,impulses={{7.3375,K,30,45}}},
  {id="PILLAR",src="BB281_PillarCrack",kind="swap",at=7.6542,pos={17.2,0,25.8},face={-0.555,0,-0.832},hide="intact",show="cracked"},
  {id="SHARD_1",src="BB281_Debris4",kind="ballistic",scale=0.9,t0=7.6542,p0={16.09,3.4,24.14},v0={-4.88,3,-5.82},spin={{0.6,0.3,0.74},200},rest=0.36},
  {id="SHARD_2",src="BB281_Debris4",kind="ballistic",scale=0.7,t0=7.6542,p0={16.09,3.4,24.14},v0={-1.28,6,-4.16},spin={{0.2,0.9,0.39},240},rest=0.28,lowTier="drop"},
  {id="SHARD_3",src="BB281_Debris4",kind="ballistic",scale=0.8,t0=7.6542,p0={16.09,3.4,24.14},v0={-6.00,1,-7.49},spin={{0.9,0.1,0.42},180},rest=0.32,lowTier="drop"},
  {id="CRATER_X",src="BB281_Crater",kind="appear",at=8.1708,pos={0,0,-24},yaw=180,scale=1.0,from={0.6,0.2,0.6},over=0.12},
  {id="CRASH_R1",src="BB281_Debris1",kind="ballistic",scale=1.0,t0=8.1708,p0={0,0.3,-24},v0={-7,26,-12},spin={{0.5,0.5,0.71},220},rest=0.31},
  {id="CRASH_R2",src="BB281_Debris3",kind="ballistic",scale=0.9,t0=8.1708,p0={0,0.3,-24},v0={6,30,-15},spin={{0.8,0.2,0.56},260},rest=0.29},
  {id="CRASH_R3",src="BB281_Debris1",kind="ballistic",scale=0.8,t0=8.1708,p0={0,0.3,-24},v0={-3,22,-17},spin={{0.1,0.7,0.71},180},rest=0.25,lowTier="drop"},
  {id="CRASH_R4",src="BB281_Debris3",kind="ballistic",scale=1.1,t0=8.1708,p0={0,0.3,-24},v0={9,20,-8},spin={{0.7,0.6,0.39},200},rest=0.35},
  {id="CRASH_R5",src="BB281_Debris1",kind="ballistic",scale=0.9,t0=8.1708,p0={0,0.3,-24},v0={-10,24,-6},spin={{0.3,0.9,0.31},240},rest=0.28,lowTier="drop"},
}
```

### 9.7 `grade` (real t) and `light`

`light` is empty: no Lighting property changes mid-cut. 323's open question 6 (an ExposureCompensation key if the sun blooms) is not needed, because the sun disc is normal-blended. If G1's zebra check still finds clipping in S04, the single allowed key is `{{6.51, ExposureCompensation = -0.15}, {6.8375, ExposureCompensation = 0}}` (τ), inside the ±0.5 whitelist.

```lua
-- ===== top-level keys owned by C4: grade (REAL t; C7 evaluates C.Grade(t)), light (Lighting keys, tau; none needed)
local grade={
  {0.00,sat=0.10,con=0.12,bri=0,tint={255,238,218},vig=0.30},
  {2.5833,sat=0.10,con=0.12,bri=0,tint={255,238,218},vig=0.30},{2.60,sat=0.06,con=0.14,bri=0,tint={255,236,212},vig=0.34},
  {4.3833,sat=0.06,con=0.14,bri=0,tint={255,236,212},vig=0.34},{4.40,sat=0.10,con=0.10,bri=0,tint={255,240,222},vig=0.28},
  {6.40,sat=0.10,con=0.10,bri=0,tint={255,240,222},vig=0.28},{6.60,"smooth",sat=0.04,con=0.16,bri=0,tint={255,232,204},vig=0.40},
  {8.50,sat=0.04,con=0.16,bri=0,tint={255,232,204},vig=0.40},{8.75,"smooth",sat=0.12,con=0.12,bri=0,tint={255,238,218},vig=0.30},
  {9.5333,sat=0.12,con=0.12,bri=0,tint={255,238,218},vig=0.30},{9.55,sat=0.10,con=0.10,bri=0,tint={255,240,224},vig=0.26},
  {10.5333,sat=0.10,con=0.10,bri=0,tint={255,240,224},vig=0.26},{10.55,sat=0.10,con=0.12,bri=0,tint={255,238,218},vig=0.32},
  {11.7333,sat=0.10,con=0.12,bri=0,tint={255,238,218},vig=0.32},{11.75,sat=0.12,con=0.12,bri=0,tint={255,238,218},vig=0.30},
  {13.05,sat=0.12,con=0.12,bri=0,tint={255,238,218},vig=0.30},{13.30,"smooth",sat=0.12,con=0.15,bri=0,tint={255,238,218},vig=0.34},
  {14.20,sat=0.12,con=0.15,bri=0,tint={255,238,218},vig=0.34},{14.5833,"smooth",sat=0.12,con=0.12,bri=0,tint={255,238,218},vig=0.30},
  {14.60,sat=0.12,con=0.12,bri=0,tint={255,236,212},vig=0.28},{16.40,"smooth3",sat=0.16,con=0.12,bri=0,tint={255,234,208},vig=0.28},
  {18.00,sat=0.16,con=0.12,bri=0,tint={255,234,208},vig=0.28},
}
local light={}
```

### 9.8 Tier tables

```lua
-- ===== BeastFX324 tier tables (C4 names)
local FIT={flareCore=0.45,flareRays=0.45,ringBright=0.55,ringDark=0.55,ringAcross=0.55,ringAcrossDark=0.55,
  ringGround=0.55,dustFront=0.35,dustPuff=0.35}
local MIN1={flareCore=true,ringBright=true,ringAcross=true,ringGround=true,shockFront=true,sparkSand=true,sparkDisc=true}
local REDUCED_ADD={flareCore=0.2,flareRays=0.2,ringBright=0.15,ringDark=0.15,ringAcross=0.15,ringAcrossDark=0.15,shockFront=0.15}
local LOW_MUL={motes=0.33,haze=0.33}

return {LAYERS=LAYERS,PRESETS=PRESETS,fx=fx,props=props,grade=grade,light=light,FIT=FIT,MIN1=MIN1,REDUCED_ADD=REDUCED_ADD,LOW_MUL=LOW_MUL}
```

### 9.9 G1 sun search (Edit harness snippet)

```lua
-- G1 sun search (C4 section 2.3). Edit harness only, one atomic call, never in Play, never in the runtime modules.
local Lighting = game:GetService("Lighting")
local SA = Vector3.new(-0.891, 0.454, -0.023).Unit
local YAW = CFrame.Angles(0, math.rad(-33.69), 0)
local KEYS = { "ClockTime", "GeographicLatitude" }
local snap = {}
for _, k in KEYS do
	snap[k] = Lighting[k]
end
local function err(clock, lat)
	Lighting.ClockTime = clock
	Lighting.GeographicLatitude = lat
	local d = YAW:VectorToObjectSpace(Lighting:GetSunDirection())
	return math.deg(math.acos(math.clamp(d:Dot(SA), -1, 1))), d
end
local best = { e = 1e9 }
for lat = -90, 90, 2 do
	for c = 0, 240 do
		local e = err(c / 10, lat)
		if e < best.e then
			best = { e = e, clock = c / 10, lat = lat }
		end
	end
end
local fine = { e = 1e9 }
for lat = best.lat - 2, best.lat + 2, 0.25 do
	for c = -20, 20 do
		local clock = (best.clock + c / 100) % 24
		local e, d = err(clock, lat)
		local elev = math.deg(math.asin(d.Y))
		local score = e + ((elev < 25 or elev > 30) and 0.5 or 0) + ((clock < 13 or clock > 18) and 0.25 or 0)
		if score < (fine.score or 1e9) then
			fine = { e = e, score = score, clock = clock, lat = lat, d = d, elev = elev }
		end
	end
end
local eModel = err(15.9, -61.3)
for _, k in KEYS do
	Lighting[k] = snap[k]
end
print(("[G1 sun] best clock %.2f lat %.2f err %.2f deg elev %.1f dirA %s | model(15.9,-61.3) err %.2f | pass %s"):format(
	fine.clock, fine.lat, fine.e, fine.elev, tostring(fine.d), eModel, tostring(fine.e <= 5)))
```

## Conflicts with the brief, other chapters and vault rules

| # | Source | Finding | C4 resolution |
|---|---|---|---|
| 1 | Brief §3.5 / §4.2: "the 281 sky (orange-red gradient, two moons)" | The six `BB281_Sky*` faces were never uploaded (`BeastStage281.lua` header; `filer281.lua` maps no sky; C7 finding F4 agrees). | Stock skybox under `BeastAir324` (§2.5), celestial bodies hidden, FX-SUN as the sun. No moons unless G1 finds a filed Sky. C1's backdrop audit must not plan on the moons. |
| 2 | Brief §3.5 "the 281 … sunset grade is the starting point"; C7 §3 copies 281's atmosphere | 281's Ambient (112, 62, 48), ColorShift_Bottom (60, 20, 20) and Decay (160, 64, 46) are reds (9–13° hue), which the new QA-VFX-07 spirit and the "no red reading" rule reject. | Every lighting colour has a hue ≥ 24° (§3.1, §2.5); C4 owns these numbers (brief §4.4). |
| 3 | Checklist TIMING-03 (hit-stop ≤ 2 frames) and TIMING-04 (slow motion ≤ 1 s) | The brief locks holds of 3 and 4 frames and a 2.35 s slow window. | The brief wins (§11.1); particles follow the locked rate map (§1.5), as 323 conflict 10. |
| 4 | Checklist LIGHT-01 ("+0.25–0.4 brightness for 2–3 frames") | QA-VFX-02 requires frame transparency ≥ 0.75. | +0.02–0.04 ColorCorrection brightness and frames at 0.78–0.90 (§3.5). |
| 5 | Brief §4.2 lists `BB281_Debris1–4` as props | `Debris2` is a red-brown rock (158, 87, 56; 18°, 0.65 saturation). Tumbling past a punch, it is the one object that could read as gore. | Excluded; Debris1/3/4 only (§4.5). |
| 6 | 323 LAYERS reuse (C7's FX copy) | 323's `metal` and `shed` spark tails (220, 90, 40), `arc`, and the reduced-flash vignette (60, 20, 20) fail the -07 probe. | Not reused; new layers (§9.1); vignette pulse (72, 52, 30) (§3.5). |
| 7 | C7 §1.3 / §2 clock table: "grade(tau)" | Every grade change here is a cut or the slow ramp, both real-t events. On τ, a cut's step would land on the wrong frame inside the slow window. | The grade runs on real t (§3.6). C7 passes t to `C.Grade` (one line). Reconciliation to decide. |
| 8 | 281 PillarCrack dent at local (0, 3.4, −2.0) | The dent is low on the shaft, while the shock comes from K above. | Kept: a base failure under lateral pressure; no new mesh (§4.9). |
| 9 | C3 §2.7: the K-06 fist travels 12.7° from the chest normal (rising), and the body leaves 32° below horizontal | The fist path and the body path differ by about 60°. | FX orients the boom stack along the body's launch (the visible force), not the fist path (§4.9). |
| 10 | C7 §2.4: sB nominal 1.12 (brief §9.6 said about 1.5) | My rock clearance capsule assumed radius 2.5 at sB 1.5. | Conservative at 1.12. The clearances in §5.3 only grow. The probe (⟂C8) uses the measured sB. |

## Conflicts and open questions for the lead

1. **TimeScale and emission.** If `TimeScale` does not slow `Rate`-driven emission, streams would emit ten times too many particles per τ in the slow window. *Default:* FX multiplies `Rate` by TimeScale every frame when G1 shows it is needed (§1.5); the harness counts births per τ to decide.
2. **FX-SUN visibility at D = 300.** The Atmosphere's effect on distant particles is undocumented (agent search of the official reference, receipt R11). *Default:* D = 300, then 160, then the FaceCamera Beam fallback (§2.4); G1 checks the visible size and colour against the halo in a still.
3. **SunRays with the celestial bodies hidden.** *Default:* keep `CinemaRays132` as found; if it does not render, accept that (FX-SUN carries the glare).
4. **Crater scale and the Rim stance.** At crater scale 1.0 the rim crest is r ≈ 4.6 and y ≈ 1.18; the Rim key point (5.5 from X) is on the outer slope. A 2.0-scale foe (about 10 long) overlaps the rim. *Default:* scale 1.0 always; C2/C3 take the K-09…K-12 sole heights from a G1 raycast on the copied crater; the foe's lying pose may rest partly on the rim at large scales (reported, not fixed).
5. **Landed rocks stay to the end** (§5.6). *Default:* yes, as rubble, removed under black at 17.80.
6. **Disc fans across an arbitrary axis** (`planeNormal`, K-05 crescents and sparks). It assumes Disc/Outward emits radially in the attachment's XZ plane, as 323's `dustFlip` already assumed. *Default:* G1 confirms with one test emitter. If Disc emits along the normal instead, CLASH_A swaps to `crescent`/`sparkSand` with `spread = {90, 0}` about the S05 camera's up axis (a vertical fan that reads the same from the side lens).
7. **The launch pit** (a second crater copy at L, scale 0.6). *Default:* yes. The brief names a "sand crater puff"; a pit gives the torn slabs and rocks a hole to come from, and stays in the background of S09.
8. **Rocks crossing the splash composition.** Exact rock-versus-lens conflicts depend on C1's final S04 lens. *Default:* Phase C moves an offending rock ±2 in x0 or ±4 in vy and logs it (§5.3); the families and timing stay.
9. **Grade clock** (conflict 7). *Default:* real t.
10. **The `maceHead` fallback.** If the mace detach fails QA and the palm three-point fallback plays, *default:* LAND1_MACE moves to `palm_R` and MACE_TRICKLE is skipped (§5.7).

## Hand-offs (⟂), collected

- **⟂C1:** lens distances and FOVs of §6; that S02's halo edge stays ≥ 6° from the foe's head; the S04 lens and the rock check of §5.3; that S06 frames the pillar spot (17.2, 25.8) and which peels; that S07's dust may reach the lens at ≤ 0.35·H; S08a's lens needs the crater clear only from 11.75.
- **⟂C2:** the K-03 plant list (SPRINT rows); LAND1's centroid; wind +x for the mane; the head-back roar (ROAR_SKY sits above the crown); his approach line clear of the slabs.
- **⟂C3:** K-05 and K-06 contact witnesses; the launch velocity at τ 7.3542; the opponent's lying pose in a crater of scale 1.0; arm sweeps against the hanging rocks.
- **⟂C5:** sound for 6.20 (stone tearing), 9.60 (ground ring), 9.6833 (column crack), 9.75 (peel patter), rock landings 9.17–10.52, 10.20 (crash), 13.30–14.05 (roar ring pulses every 0.15 s).
- **⟂C7:** §8 items 1–15.
- **⟂C8:** the prop clearance probe (≥ 0.5, τ 6.20–7.40, every scale); the QA-VFX-07 hue probe over LAYERS, light and screen colours; zebra stills at 9.00, 9.0167, 9.30, 9.3167 and the splash; QA-CAM-10 with Ŝ_A; the FX-SUN angular size in S04 (2.8° ± 0.3).

## Reference receipts

| Id | Source | Review mode | Taken | Not taken / limitation |
|---|---|---|---|---|
| R1 | `03 VFX/References/vfx-research-20261014/studies/Owner_01_contact_sheet.jpg` and `Owner_03_contact_sheet.jpg` (owner-liked clips) | sampled frames (viewed) | curved pale arcs wrapping the release (Owner_01, 1.28–2.02 s); concentric flat ground rings resolving at different speeds (Owner_03, 2.34–3.38 s); everything clear in about 1–2 s | the purple and red palettes, the white peak frames (1.28 s; 3.85 s), the dark red shards |
| R2 | `Owner_02_contact_sheet.jpg` | sampled frames (viewed) | the dark layer keeps texture through a bright centre (the dark warm ring twins) | the red/black colour, which would read as blood here |
| R3 | `01 Cutscenes/Cinematic Atlas/Character motion evidence/Frames/R7N_dKZyetI-flight-1.jpg` (Prime Video "Invincible vs. Omni-Man", 270–275.5 s) | sampled frames (viewed) | 274.00: a thin pale shock ring with a streaked, broken rim around a punch (`ringBright`/`ringAcross`); the warm cloud backlight | blood and injury in most frames |
| R4 | `R7N_dKZyetI-flight-2.jpg` (276–278.5 s) | sampled frames (viewed) | 276.00: a dark, ragged curved ring tearing across a bright warm sky (`ringDark`, the value-contrast rule against the sky behind K) | the gore |
| R5 | my contact sheet `tex_sheet_c4.jpg` of `Blender/VFX181/tex/*.png` and `VFX_Textures/upload/*.png` (the 181 and 165 sources) | static images (viewed) | the twelve textures of §1.3 | `cloud_puffs_2x2`, `smoke_a/b`, `shock_ring` (viewed, rejected); comic textures banned |
| R6 | `Blender/BattleBeast281/out/BB281_FX_manifest.json`, `BB281_Ruins_manifest.json` | offline data read, full | prop sizes, frames, slab poses and tilt convention, crater radius 4.6, the pillar spot and dent, palette, the `non_mesh` recipes (sand blast 214, 170, 118, speeds, drags), `_lighting` (the starting point, the reds rejected), the camera-safe rule | the mesh effects themselves |
| R7 | `Blender/BattleBeast281/game/BeastStage281.lua`, `filer281.lua` | offline code read, full | the sky was never uploaded; the no-skybox haze recipe; `GlobalShadows` in the saved list | — |
| R8 | `04 Characters and Pop Culture/SMASH Roster/Invincible/Upgrade 324.md`; `Blender/Kit324J/game/HeroFX324J.lua` (lines 22–31, 164–176, 629, 931) | text plus offline code read | the bright ring + dark soft ring boom (`ring_sharp` 1.2 → 9 in 0.22 s; `ring_soft` 1.6 → 11 in 0.34 s, LightEmission 0); crescents; rings across the punch; `VFXTextures165` live use | the cold air palette, Neon, the gold glint |
| R9 | `Pending323/spider323/src/SpiderFX323U.lua`, `data/fx.lua`, `data/_top.lua`, `SpiderStage323.lua`, `SpiderDirector323.lua`; 323 C4, 05 (B7, B8), 06 | offline code and notes, full for C4 and the engine | the engine contract (bursts, streams, ribbons, LAYERS, FIT, tiers, the light curve, the flash latch, TimeScale, teardown), the lighting save list; 323's measured sun (−0.948, 0.100, 0.301) at 17.6/41 | the train, the webs, the cab wrap; 323's red and orange layers |
| R10 | `14 Studio Production/Workflows/VFX and animation compliance checklist.md` (O-, VFX-, LIGHT-, TIMING-, CLEANUP- rules); `14 Studio Production/Agents/VFX Production Specialist.md`; all of `03 VFX/Development Studies/VFX production/` (19 notes); `14 Studio Production/Knowledge/Development/World design/` (19 notes, atmosphere and horizon notes applied); `03 VFX/SMASH Production/VFX pipeline.md`; `91 Shared References/Reference Collections/VFX and cinematic research library.md` | text, read in full (checklist by rule) | layer-job ledger, velocity families, ring curves, phase ranges (0.03–0.08 s accent, 0.25–0.70 s support), quick dissipation, tiers that keep meaning, haze must not hide fighters | — |
| R11 | Agent-read in full (three helpers; I read their reports, not every note myself): `03 VFX/Non-mesh Production/` (53 notes); `03 VFX/R6 Production/Direction and VFX/` (9); `90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/` VFX labs (79 notes); `03 VFX/Development Encyclopedia/Spatial Non-mesh VFX/` (13) and its official reference mirror; `03 VFX/Directed Production/Modeling and Cinematic VFX/` (11); `13 Tools and Plugins/Plugin Training/` (11); `03 VFX/Production Guides/VFX deep dive.md`; `91 Shared References/Reference Collections/VFX visual reference hunt.md` | text via delegated full reads; official-doc facts quoted with paths | particle property changes apply to live particles (Size, Transparency, Color); TimeScale's documented scope; Sphere shapes need a BasePart parent; SunRays and CelestialBodiesShown semantics; Forge is authoring-only; one hit-stop contract per layer; the dust dome as a frontier; a pressure front starting dust where it arrives | delegated reading is weaker evidence than my own; no engine test ran; TimeScale versus emission and Atmosphere versus particles are undocumented |
| R12 | my offline scripts, `%LOCALAPPDATA%/Temp/claude/bb324/c4/`: `calc.py` (the τ map), `rocks.py` (12 tracks, clearance, boom, landings), `crash.py` (shards, crash rocks, shock arrival times), `check.py` and `refcheck.py` (hue probe, references, textures), `stylua --check` | executed numeric checks | every number in §1.2, §4.9, §5 and §9 | numbers only; nothing rendered |
| R13 | The comic splash (brief M1) | description | debris hanging around both fighters; the sun between them | no file exists; C6 owns the breakdown |

## Ledger adoptions

To be filled in the reconciliation pass (01 §2; 02 ledger plan). It will list every ledger entry whose "how it applies" line names C4, each marked adopted (with the section) or rejected (with the authority rule).
