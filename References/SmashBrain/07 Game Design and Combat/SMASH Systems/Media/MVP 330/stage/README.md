---
title: "MVP 330 stage: arena, five variant VFX/camera sets"
tags: [mvp, cutscene, vfx, non-mesh, stage, camera]
date: 2026-10-25
status: offline-authored, parse-and-lint-checked, not-run-in-Studio
---

# MVP 330 stage

Related: [Reference receipt](RECEIPT.md) · [MVP cutscene (314)](../../../../../01%20Cutscenes/SMASH%20Production/MVP%20cutscene.md) · [Forge non-mesh playbook](../../../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20non-mesh%20authoring%20playbook.md)

This folder holds the stage half of the owner's 2026-10-25 request ("add like 5 variations. Improve the VFX the background and the quality"). The animation half, `MVPClips330`, is being built separately. The work was done offline only: Studio, Blender and the live game were not touched.

## Files

| File | What it is |
|---|---|
| `MVPStage330.lua` | A drop-in replacement for `ReplicatedStorage.SpiderCombat.MVPStage310`, with the same API that `MatchScoreClient310` calls. |
| `make_stage_textures.py` | Generates the 13 textures with numpy and PIL. Seeds are fixed, so output is deterministic. It runs its own self-check. |
| `textures/mvp330_*.png` | The 13 textures, white or grey on transparent, for tinting in the engine. They contain no text, letters, digits or logos. |
| `preview/render_previews.py` | The offline composition mock-up renderer (PIL pinhole compositor). |
| `preview/V1..V5 release *.jpg`, `contact sheet release beats.jpg` | One still per variant at release + 0.12 s. |
| `preview/V1 impact frame 0.60s.jpg`, `preview/V4 effects-off release 2.72s.jpg` | The V1 impact frame, and V4 with the effects off. |
| `preview/texture_alpha_check.jpg` | Every texture on dark, grey and blue backgrounds. |

## Install (for the lead)

1. **Back up.** Copy `MVPStage310` to `ServerStorage.UltimateBackups.MVPStage310_pre330`.
2. **Upload textures.** Upload the 13 PNGs and put the ids into the `TEX` table near the top of `MVPStage330.lua`. Each value can be a number or `"rbxassetid://..."`. Any key left empty skips its element safely, so the stage still runs, just without that layer.
3. **Install the module.** Either:
   - paste the source into `MVPStage310` (no client change needed); or
   - add it as `MVPStage330` and change one line in `MatchScoreClient310`: `require(SC:WaitForChild("MVPStage330"))`.
4. **Clips.** `MVPClips330` must sit beside the stage in `SpiderCombat`. If it is missing or fails to load, the stage falls back to `MVPClips310`, with V1, V2 and V3 mapped to Flier, Heavy and Agile.

## TEX keys to upload

| Key | File | Used as |
|---|---|---|
| crowd | mvp330_crowd.png | Crowd silhouette band cards (13 cards) |
| rig | mvp330_lightrig.png | Stadium light truss cards (5) |
| shaft | mvp330_shaft.png | Volumetric shaft Beams (a tall strip; the top is the lamp) |
| emblem | mvp330_emblem.png | Holographic crest behind the hero |
| emblemRing | mvp330_emblemring.png | The rotating ring around the crest |
| haze | mvp330_haze.png | Glow band behind the crowd, plus drifting floor haze (tiles) |
| gloss | mvp330_gloss.png | Arena floor gloss with engraved rings |
| reflect | mvp330_reflect.png | Wet reflection strip under the hero (symmetric) |
| speedlines | mvp330_speedlines.png | V1 impact-frame card |
| crater | mvp330_crater.png | V2 crater fractures |
| swirl | mvp330_swirl.png | V3 spin streak, V4 swirl rings |
| shimmer | mvp330_shimmer.png | V5 heat shimmer Beam (scrolls vertically) |
| bokeh | mvp330_bokeh.png | Deep-background bokeh particles |

The 314 textures (flare, ring, dust, bolt x3, spark, ray, column, crack, scorch, confetti, star, wisp) and `VFXTextures165` (rocks, embers) are reused unchanged. `S.T314` now returns `{all = {...}}`, which includes the uploaded `TEX` ids, so the client's existing preload loop covers both sets.

## What changed compared with 314

### Variant selection

`S.PickVariant(data)` works in this order:
1. `data.variant`, if the server sends one. That would give every viewer the same variant; it is optional, and the server is unchanged.
2. `Clips.pick(lastId)`.
3. A random variant that has valid tracks and differs from the last one.

The last variant is remembered per client in module state.

### Timing

Times come from `Meta[id]`, falling back to the lead's placeholder table. The values are clamped into a sane order (land < coil < release < hold, and hold ≤ 5.2 s). `Meta.hitstop` is honoured if present.

### The set

The closed 72-stud room is gone. The arena is laid out by depth, so camera moves produce real parallax:

| Depth (studs) | Layer |
|---|---|
| 0 | Hero |
| 7-33 | God rays |
| 46 | Emblem (on the camera axis) |
| 64-88 | Floor haze |
| 100 | Bokeh |
| 112 / 124 | Crowd tiers |
| 138 | Glow band |
| 150 | Light rigs and shafts |
| 210 | Dark outer shell |

Geometry added: a 106-stud glossy floor, and a low barrier with physical LED strips at 104 studs.

Other set changes:
- The podium neon trims are now thin lips. Before, the base trim's whole top face was a neon disc, and the mid trim's top was coplanar with the tier above it, which could z-fight.
- **Lights-on reveal.** The arena starts dark. The rigs switch on from the centre outward at the first contact, with a 2-frame flicker that is off under ReducedFlashes. In V5 they switch on one by one through the walk. The shafts follow their rigs.
- **Crowd flashes.** Camera flashes in the crowd build at the release, and through the walk in V5.

### Lighting and post

- Lighting is the warm key spot, the hero-colour rim point, two new hero-colour rim SpotLights, and the cool fill. That is 7 lights in total, the same number of PointLights as 314 plus 2 spots.
- The stage owns its Bloom (0.32, with pulses), its ColorCorrection (with a slight hero tint) and a **DepthOfField** that is enabled only on close shots. The focus is the torso distance, with an in-focus radius of at least 1.8 × H, so the hero stays sharp and only the deep backdrop softens. All three are destroyed in `Destroy()`.

### Exit paths

These are unchanged: `MatchScoreClient310` calls `Destroy()` on finish, skip, error and the watchdog. `Destroy()` removes the folder (every part, card, emitter and light), the actor (and so the actor trails and attachments), Bloom, ColorCorrection, DepthOfField and the UI.

## Per-variant layer, phase and carrier sheet

**Placeholder scene times.** The hit-stop shifts every time after the impact.

| Variant | land | impact | coil | release | hold |
|---|---|---|---|---|---|
| V1 | 0.55 | 0.55 (+0.10 hit-stop) | 2.00 | 2.30 | 3.60 |
| V2 | 0.60 | 0.60 (+0.12) | 2.12 | 2.42 | 3.72 |
| V3 | 0.70 | 0.70 (+0.06) | 1.86 | 2.16 | 3.46 |
| V4 | 0.50 | none | 1.30 | 2.60 | 3.90 |
| V5 | 0.45 (first plant) | none | 2.10 | 2.40 | 3.70 |

### V1: superhero landing

| Phase | Layers |
|---|---|
| Anticipation, 0 to land | Charge-point flare card (Beam); converging streaks (inward Sphere emitter); scorch darkens; fall-streak Trail; lightning wisps from −0.32 s, flickering 2 frames on and 1 off |
| Impact, land | Lightning drop (4-Beam trunk with 2 branches, −0.07 to +0.12 s). Then a 2-frame hero tint, then a 2-frame impact frame: grey world, hero-tint Highlight fill, hero-tint speed-line card behind the hero. Contact flare, podium ring, floor ring (+0.06), dust front, sparks, column pop, glowing cracks (gone by +1.5 s), camera impulse 0.22. |
| Look and coil | God rays wake; rigs come on; streaks gather on the chest |
| Release | Shared release (below) |

Shots:
1. Low wide from yaw −22, 0 to 1.10.
2. Medium from yaw −14, 1.10 to 2.05.
3. Low 3/4 from yaw −32, arcing to −12, 2.05 to the end.

### V2: ground-pound roar

| Phase | Layers |
|---|---|
| Anticipation | Charge point; meteor fall-streak Trail |
| Impact | Crater card (glowing fractures pop from 0.6 to 0.9 scale in 0.08 s, cool from hot to hero colour, clear by about 1.4 s); rock debris (TX.rocks); a 2-frame hero tint; 3 rings (podium, then floor at +0.06 and +0.16); radial dust (8 podium puffs + 22 floor puffs); 46 sparks; wide column; camera impulse 0.32 |
| Release (roar) | 3 camera-facing ring pulses from the head at +0, +0.09 and +0.18; a podium dust push; no shake |

Shots:
1. Worm's-eye wide from yaw −28, 0 to 1.27.
2. Close on the hunched rise from yaw −12, 1.27 to 2.22 (DOF on).
3. Low wide from yaw −26, arcing to −12, for the roar rings.

### V3: acrobat flip

| Phase | Layers |
|---|---|
| Flip | Hand and foot arc Trails (lifetime 0.26 s); spin-streak crescents emitted every 0.045 s at the torso and rotated to the torso's on-screen up vector, so they mark the arc |
| Landing | Small ring, 4 dust puffs, 18 sparks, camera impulse 0.1 (smallest) |
| Release (point at the lens) | A flare glint at the right fist, more stars, a lighter spark burst, no chest flare |

Shots:
1. Side pan from yaw −58 that follows the flip, 0 to 1.26.
2. Low 3/4 on the perch from yaw −30, 1.26 to 1.86.
3. Frontal from yaw −10, arcing to −4, for the point (DOF on).

### V4: power-up charge and release

| Phase | Layers |
|---|---|
| Touch-down | A light touch-down: ring, 4 puffs, 10 sparks |
| Charge, coil to release | Vortex: 3 attachments orbit the feet at 2.6 studs, accelerating; their streak emitters use LockedToPart, so the particles orbit and rise in a helix. Flat swirl rings at several heights (Box line, VelocityPerpendicular). Aura column widens. Pebbles rise (TX.rocks, upward acceleration). Floor charge ring spins up. Aura and chest gather build; rays and emblem brighten. |
| Release | Sphere shock ring at the chest, growing from 2 to 26 studs; floor rings at +0 and +0.12; 46 sparks; 16 floor dust puffs; column burst to 1.3× width; a 2-frame hero tint; camera impulse 0.26 |

Shots:
1. Medium from yaw −20, 0 to 1.45.
2. Close low push-in from yaw −34, 1.45 to 2.54 (DOF on).
3. Wide from yaw −16, arcing to −8, on the shockwave.

### V5: swagger walk-in

| Phase | Layers |
|---|---|
| Walk | Footstep dust and a tiny ring at **detected** foot plants: each frame the sole height above the tiered podium floor is measured, with hysteresis (lift above 0.35 studs, land below 0.12). A soft thud per step. A fallback ring fires at land + 0.25 if no plant was detected. A heat-shimmer Beam behind the hero (warm hero tint, about 22% opacity, scrolling). Rigs switch on one by one; crowd flashes build. |
| Release | Shared release; the shimmer fades over 0.8 s |

Shots:
1. Slow low telephoto dolly from yaw −16, FOV 26 to 24, travelling with the walk and pushing in from 6.4 H to 5.2 H, 0 to 2.10 (DOF on).
2. Low 3/4 from yaw −30, arcing to −14.

There is no time dilation: the "slow-motion dolly" is a slow camera move.

### Shared release

| Time | Event |
|---|---|
| release | Rim pop (Highlight); chest flare; 34 radial sparks; stars; chest halo ring; aura wisps; hand Trails on the swing |
| release + 0.05 | Banner wipe |
| hold − 0.3 | Confetti |

Bloom pulses on the signature hit and the release.

### Axis rule and impulses

Every shot in every variant uses a negative yaw, so the camera stays front-left and never crosses the axis. There is a camera impulse only on the signature hit, and none for V5.

## ReducedFlashes and Low

- **ReducedFlashes:** no tint flash; no impact frame or speed lines; no crowd flashes; no rig flicker; steady lightning; slower shaft sweep; emblem at 70%; lights, bloom and particles lower.
- **Low:**
  - removed: dust, debris, pebbles, haze cards, bokeh, shimmer and DOF;
  - reduced: 2 shafts instead of 4, 8 rays instead of 12, 2 vortex arms instead of 3, 1 flash carrier instead of 3, 2 confetti colours, half the particle counts.
- **Skip safety:** unchanged, in `MatchScoreClient310`.

## Checks actually run

- **StyLua parse.** `stylua --syntax luau --check` reports no parse errors.
- **Selene lint.** `selene` with the Roblox std reports 0 errors: no undefined globals and no misspelled Roblox APIs that it knows. The remaining warnings are style warnings (multiple statements per line) and 3 unused locals.
- **Texture self-check.** `make_stage_textures.py` checks 13 RGBA files, all ≤ 1024 px, with fully transparent borders on the round textures. The alpha check sheet was inspected by eye.
- **Composition stills.** One still per variant at release + 0.12 s, plus the V1 impact frame and V4 with the effects off. I inspected them myself, and they led to these fixes:
  1. The emblem drifted to the frame edge and out-shouted the hero, so it now follows the camera axis at about 55% peak.
  2. The V3 frontal shot cut off the feet, so it is now 2.9 H at FOV 42.
  3. The V4 wide shot made the hero tiny, so it is now 3.8 H at FOV 50.
  4. The black speed lines disappeared on the dark arena once graded, so they are now hero-tint lines, and the impact grade brightness went from −0.28 to −0.15.
  5. The podium trim discs read as a giant neon floor ring, so they were thinned.

## Not run, and risks the lead must check in Play

The stills are a pinhole mock-up: no engine lighting, a hand-posed grey R6 stand-in, and hand-placed particles. They are not proof of quality or fluidity.

1. **No Studio run at all.** Nothing has been executed: Edit, Play, the real client, or `loadstring`. Check the Output for errors on the first cutscene of each variant.
2. **Clips contract.** The `MVPClips330` shape is assumed. `Variants[id]` can be either a tracks table or `{tracks=, length=}`, and `Meta` fields are in clip seconds. Check that all 5 variants actually get picked, and that V4 and V5 are not silently skipped because their tracks failed `okTracks`.
3. **Hit-stop.** The stage holds the clip clock for 0.06-0.12 s at `Meta.impact` for V1-V3. If the animator already baked a hold, set `Meta.hitstop = 0`.
4. **SurfaceGui orientation.**
   - Backdrop cards use `Face=Front` on parts facing the centre. If any card shows mirrored or blank, flip its Face to Back.
   - The floor reflection texture is symmetric, so its orientation does not matter.
   - The haze tile scroll relies on `ScaleType.Tile` inside a clipping Frame.
5. **V4 vortex.** This assumes `LockedToPart` on an Attachment-parented emitter makes the particles follow the rotating attachment. If they do not, the streaks just rise in a ring, which is acceptable but less spiral.
6. **V5 footsteps.** The detection depends on the walk's real foot heights. Check that the puffs land on the plants with no double fires, and that the walk stays on the podium tiers (the floor heights are hard-coded per tier).
7. **Busiest moment.** For performance, the busiest moment is the V4 release: shock, floor rings, sparks, column, aura, swirls fading, rays, shafts, haze and bokeh together. Profile it on a low-end device and on Low. By my reading of the code (estimated, not profiled), Update does about 60-90 property writes per frame, most of them guarded by `_set` or quantised.
8. **DOF.** Check that the close shots don't blur the hero when the costume is large. The in-focus radius is at least 1.8 × H.
9. **Visual quality.** Check in Play, at normal speed and per variant:
   - that the crowd cards read as people at about 112 studs;
   - the shaft brightness against the crowd;
   - the emblem opacity;
   - that no white clipping appears on white costumes (key peak 2 and bloom are as in 315).
10. **Banner.** The Arcade310 name card is unchanged. The owner's 2026-10-25 "no AI-look thin rounded borders" note may apply to its chips; that is out of this stage pass.
11. **Vault records.** I did not touch the vault records (Timeline, Open issues, MVP cutscene note), because they are outside the paths I own. The lead should record the install.
