---
title: "Darth Vader Ultimate 324 — C4 VFX, lighting and the aura"
tags: [darth-vader, ultimate, cutscene, phase-b, chapter, vfx, lighting, aura, non-mesh, update-324]
date: 2026-10-24
status: phase-b-chapter
implementation: false
---

# C4 — VFX, lighting and the aura

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · precedents [Spider-Man 323 C4](../../Spider-Man%20Ultimate%20323/chapters/C4%20Webs%20VFX%20and%20lighting.md) and [Battle Beast 324 C4](../../Battle%20Beast%20Ultimate%20324/chapters/C4%20VFX%20and%20lighting.md) · [Owner preferences](../../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [VFX and animation compliance checklist](../../../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md)

This chapter specifies every effect and every light in "THE HALLWAY" so that a Studio integrator can type them in without making a creative decision. It covers the dark corridor's look (Lighting, Atmosphere, post, per-shot grade), the ceiling panels dying bank by bank, the red emergency strobe programme, the door spill, the blade built from Beams and one light, and the aura as six measurable layers. It also covers the bolts and deflections, the Force pin, push, catch, hold and throw as fake distortion (low-alpha ripples plus ColorCorrection and Blur pulses), the K-05 stroke with orange-yellow sparks, the deactivation and the final image. It ends with the complete `LAYERS`/`PRESETS`, `fx`, `strobes`, `light` and `grade` data. Every effect is a ParticleEmitter or a Beam with a real 3D origin. There are no Trails, no swept arc sheets and no mesh effects. Every texture id already exists in the place. Nothing is white, nothing blooms hard, and no red particle ever lands on a body.

**How to read it.** Tables give real t (server clock, 0–25.00) and τ (body clock, brief §8.2). Bodies, the blade, the aura, bursts, streams and FX lights run on τ. The strobes, the panels, the spill, the rim light, the grade, screen frames and post pulses run on real t. Up to 12.85, τ = t. Inside the slow window: 13.00 → 12.94, 13.70 → 13.08, 13.90 → 13.20. K-01 holds τ at 13.35 for real 14.05–14.10. After 14.10, τ = t − 0.75. K-05 holds τ at 18.55 for real 19.30–19.3667. After that, τ = t − 0.8167. So real 22.80 is τ 21.9833, real 22.95 is τ 22.1333 and real 25.00 is τ 24.1833. Coordinates are in hall space H (brief §4.1: floor y 0, ceiling 14, walls x ±8, Vader advancing toward +z). Values another chapter owns carry the brief's nominal value and a hand-off mark: ⟂C1 camera, ⟂C2 Vader's body and blade track, ⟂C3 opponent, defenders, bolts and contacts, ⟂C5 audio and the breath track, ⟂C7 code and stage, ⟂C8 QA.

## 1. Palette and rules

### 1.1 What an effect may be here

1. **Every effect is spatial non-mesh** (owner 2026-10-17; brief §1.2-4). Effects are ParticleEmitters (two layers are flipbooks) and Beams on invisible anchored carrier Parts (Size 0.2, Transparency 1, CanCollide/CanQuery/CanTouch false, CastShadow false) or on Attachments of those carriers, exactly as `SpiderFX323U.carrier` builds them. The blade is three Beams and one PointLight. Each bolt is two Beams.
2. **No Trail instances and no swept arc sheets** (SaberTrailPolicy133; QA-CON-05; QA-VFX-01). The blade never leaves a smear. Its motion reads from the light it throws on the walls and the haze, not from a ribbon. This is a deliberate choice, not a gap. `Vader264Assets.FX.DV264_BladeTrail`, the 323 ribbon code and the `smear` layer are all deleted from the copy.
3. **Solid things are props** and stay parts or meshes: the hilt, the corridor, crates, the door. The only meshes this chapter places are `DarthVader189Assets.C189_DarthVader_Scorch` (bolt scorch marks) and `C189_DarthVader_WallDent` (the T3 ceiling dent, the T4/T5 wall dents). Both are solid surface damage, as brief §2 allows. `ScorchGlow`, `SaberCore/Glow`, `BoltCore/Glow`, `DeflectBurst`, `ForceRing` and every 264 mesh effect are not used.
4. **Characters never glow** (2026-10-10; LIGHT-03). There is no Highlight, no SelectionBox and no emissive shell on any actor. Vader reads as a silhouette with a narrow, motivated red rim from the blade, the strobes and one rim light.
5. **Screen layers** belong to the director: vignette, letterbox, subtitles, fade, and exactly two latched frames (the dark pulse at 14.05 and the warm-red frame at 19.30). There is no BillboardGui and no screen sticker. Force "distortion" is particles in 3D plus a ColorCorrection/Blur pulse, never a full-screen image.
6. **No comic treatment.** `HA_*`, `VFX_impact_burst`, `VFX_magic_circle`, `VFX_ground_cracks`, `VFX_slash_arc`, `star4`, `sunburst` and `impact_spikes` are banned here.

### 1.2 Red, never white; warm on bodies, never red

The cut has four colour families, and each owns one job.

| Role | RGB | Hue / sat | Where |
|---|---|---|---|
| Blade core (pale red, the brightest pixel in the cut) | 255, 200, 195 | 5.0° / 0.24 | `bladeCore` (brief cap 255, 200, 195: we sit exactly on it) |
| Blade body | 255, 40, 34 | 1.6° / 0.87 | `bladeGlow`, blade light |
| Blade halo | 196, 18, 16 | 0.7° / 0.92 | `bladeHalo` |
| Strobe lamp, peak / off | 205, 24, 18 / 34, 4, 4 | 1.9° / 0.91 | emergency neon E1–E8 |
| Strobe light | 255, 30, 24 | 1.6° / 0.91 | the three pooled PointLights |
| Rim light | 210, 30, 26 | 1.3° / 0.88 | FX-AURA-RIM |
| Bolt core / glow | 255, 168, 120 / 255, 78, 40 | 21.3° / 0.53, 10.6° / 0.84 | bolts: hotter and more orange than the blade, thinner and shorter |
| Muzzle | 255, 170, 110 | 24.8° / 0.57 | `muzzleFlare` |
| Sparks (hot → cool) | 255, 226, 150 → 255, 160, 64 → 214, 110, 40 | 43.4° → 30.2° → 24.1° | every spark layer, panel sparks, embers |
| Stroke flare / ring | 255, 196, 120 / 255, 196, 140 | 33.8° / 29.2° | K-05 |
| Force dark / Force edge | 30, 24, 28 / 120, 98, 104 | 320° / 0.20, 344° / 0.18 | pin, push, catch, hold, throw |
| Aura lit haze / shadow / feet | 72, 62, 66 / 6, 5, 7 / 64, 58, 62 | grey, sat ≤ 0.29 | FX-AURA-HAZE |
| Cold light (panels, spill) | 176, 196, 236 / 196, 214, 245 | 220° / 0.25, 218° / 0.20 | before the blackout, and the door crack |

**The blade and the bolts never share a colour.** The blade is a hue of 1–5° with a pale core. The bolts are 10–21°, a hotter orange-red with a peach core, 0.07 studs thin against the blade's 0.10, and 2.4 studs long. M2's Tantive IV samples show why that matters: the bolts there read because they are narrow and local (receipt R3).

**QA-VFX-07 was run offline on every colour in this chapter** (`check.py`, receipt R15). Every spark, ember, glint and stroke layer has a hue between 23.1° and 43.4°. That is inside the 20–50° band, so no red particle lands on or near a body. The red layers (blade, halo, strobes, deflect flare, ignition motes) belong to the blade, the walls and the emitter, never to a contact on a body. No colour has all three channels at 230 or above, so there is no white. The probe found no failure. Two inherited values failed it and are not used: v120's saber core `SABER_CORE` (255, 236, 236), which is near-white, and v120's `CutSparks` (255, 220, 200 → 255, 26, 34), which are red sparks on a body.

### 1.3 The texture bank (ids already in the place)

I read both module tables from the 2026-10-22 place (`rbxl.py` dump, receipt R12) and viewed every texture used here on one contact sheet built from the local source PNGs (`Blender/VFX181/tex`, `VFX_Textures/upload`; `c4/tex_sheet_c4.png`, receipt R11).

| Key | Id | Table | Job here |
|---|---|---|---|
| `VFX_trail_soft` | 135891064698088 | 181 | the blade's three Beams and both bolt Beams. The strip is 256 × 64 with a bright centre line that falls off softly across its height. Beam V runs across the width, so the soft falloff becomes the blade's round cross-section. |
| `VFX_smoke_puff` | 136510543292223 | 181 | aura haze, shadow, feet mist, step pushes, hall haze, Vader's fog bank, dust, smoke |
| `VFX_smoke_flip4x4` | 86117271417708 | 181 | `dustFront` (Grid4x4, OneShot) for the push sweep, catch and landing |
| `VFX_spark_streak` | 82565522853558 | 181 | every spark layer |
| `VFX_spark_dot` | 118726235410111 | 181 | embers, grit, ignition and retraction motes, final motes |
| `VFX_flare` | 112302757110696 | 181 | muzzle flares, glints (small, ≤ 0.9 studs) |
| `VFX_shockwave_ring` | 138379578608249 | 181 | floor and ceiling ripples |
| `VFX_wind_strip` | 102376697308765 | 181 | push air streaks, throw air |
| `orb` | 73349951915107 | 165 | ignition flare, deflect flare, stroke flare, blade end-on disc |
| `ring_soft` | 84375515243382 | 165 | Force dark rings, hold rings, shimmer |
| `ring_sharp` | 136952006533682 | 165 | Force edge rings, stroke ring |
| `wisp` | 99321889817381 | 165 | aura wisps curling off the shoulders |
| `smoke_b` | 76912562562643 | 165 | hold wisps (broken-up dark smoke) |
| vignette | 73347925956974 | `SpiderDirector323` | director vignette (unchanged) |

That is 13 texture keys plus the vignette. `VFXTextures165` is live in the place (Battle Beast 324 and `HeroFX324J` require it), but brief §1.2-3 names only `VFXTextures181`. Conflict 4 records the 181-only fallback mapping. `VFX_energy_strip` was viewed and rejected for the blade: its jagged electric line reads as lightning, not as a lightsaber. `cloud_puff_1024` (a cartoon cloud), `smoke_a` and `shock_ring` (an inner echo that reads as a scanner) were rejected too.

### 1.4 Spaces and clocks

| Space | Mechanism | Used for |
|---|---|---|
| **H** (hall, static) | carrier at `H * pos`; world-space emitters. ⟂C7: `space = "hall"` replaces 323's train frame, as Battle Beast's `arena` did; F = H is a constant. | hall haze, fog bank, panels, push floor sweep, catch floor, final motes |
| **Contact** | captured once at the burst τ from `C.ContactPoint(id, τ)` and held (⟂C3 defines D1–D5, K-02…K-06) | deflections, K-02, ceiling pin, wall hits, landing, stroke |
| **Body** | carrier placed at a witness every frame (`off` in the witness part's space × the actor's scale). `ground = h` projects it to the floor at height h. `aimAt` turns its −Z toward another witness. | aura, blade, step pushes, Force gestures, hold, skid, throw |

| Clock | What |
|---|---|
| τ | bursts (half-open window (prev, cur], LATE 0.25, re-arm on rewind), stream windows and rate keys, the blade track, the blade light flicker, the FX light curves, prop appearances |
| real t | strobes, panels, spill, beacon, rim light, grade, the two screen frames, post pulses, the strobe pool assignment |
| particle `TimeScale` | `C.Rate(t)`: 1 → smootherstep to 0.2 over 12.85–13.00 → 0.2 → back to 1 over 13.70–13.90, and **0.05 inside each hold**. It is written only when it changes (323 R-52, re-keyed to our rate map). |

The slow-motion contract is Battle Beast's, re-keyed:

1. **Everything physical slows together.** Bursts and streams are time-scaled. The hold rings, the opponent's strain wisps and the haze around Vader all hang in S08. Only `bladeEndOn` is exempt (it is a placement, not a simulation).
2. **Stream rates are per τ-second.** If G1 shows the engine does not slow emission with `TimeScale`, FX multiplies `Rate` by TimeScale every frame. Without that, the 1.05 s slow window would hold up to five times the aura particles (open question 7).
3. **Holds freeze the world, not the real-t lights.** At TimeScale 0.05 the K-01 and K-05 stacks hold their birth frame through the hold. The FX light holds its peak because τ is frozen. The strobes, the grade, the screen frames and the post pulses keep running on real t (brief §8.1).
4. **Rows timed one frame after a hold** (τ 13.3667 = real 14.1167; τ 18.5667 = real 19.3833) fire on the first frame after release. The catch ring and the stroke smoke use this: contact, freeze, release.

### 1.5 Phases and dissipation

The owner-liked clips (2026-10-14; Owner_02 and Owner_03 contact sheets, receipts R1–R2) show a gather, a brief release, a curved carry and a quick clear. Here the release is dark, not bright, except at K-05. The phases are:

- **gesture:** the palm's own small dark ring, 0.30–0.46 s;
- **release:** the ring or wave, 0.40–0.55 s;
- **residue:** dust, ceiling dust, smoke, 0.6–1.6 s, dimmer and slower, never re-expanding;
- **clear.**

Every impact layer is gone within 1.6 τ-seconds of its moment (CLEANUP-01). The only things that outlive their moment are props: the scorch marks and the dents stay until the restore under black at 24.60, as surface damage the final image may show. The aura is not an impact: it is a state (§3).

### 1.6 VFX Forge

Forge is an authoring bench, not a runtime. Phase C previews each PRESET in Forge in Edit mode, using only the ids of §1.3, and types the resulting native property values into `VaderFX324.PRESETS`. This chapter's counts, lifetimes, colours and transparency floors are hard limits (323 R-02; Battle Beast C4 §1.7). No Forge module ships and no `EmitModule` call is made. The installed runtime has no `Clear`, and "Finished" does not mean "residue gone" ([Forge installed-runtime compatibility](../../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)).

## 2. The blade

### 2.1 Why v264's blade read as a tube, and v120's as a lamp

I read both earlier blades in code and looked at v264's FX sheet (receipt R5).

- **v264** used `DV264_Blade`: a Neon core mesh plus a translucent Neon glow shell (t 0.5) plus a halo shell (t 0.8), scaled along the axis. A Neon cylinder has a hard silhouette edge on every side and the same width from every angle. Stacking two translucent cylinders around it gives three concentric hard edges. That is a tube, or a fluorescent lamp, not light. The brief records it as a known fault.
- **v120** used four FaceCamera Beams (widths 0.3, 0.62, 1.05, 1.7; LightEmission 1; untextured) on top of the C189 mesh core and glow. Untextured Beams are flat strips with hard long edges. The 1.7-stud outer strip, at LightEmission 1, washed a third of a close-up in red. Its core colour (255, 236, 236) was near-white. Its saber PointLight peaked at 2.7·(1 + 0.6 flare), above the 2.0 cap.

### 2.2 Construction (kind `blade`; ⟂C7)

The blade is evaluated every frame from the hilt, as brief §9.3-8 asks: no separate path, no lag. Let `E` be the emitter point (witness `emitter`: the hilt's blade-end, along the hilt's −Z; v264 measured 1.15 studs from the grip, ⟂C2/C7), `d` the blade axis (the hilt's −Z), `on` = C2's blade track value (0–1) at τ, and `L = 2.8 · sV · on` the lit length (v264's `bladeLength` 2.8, ⟂C2 owns the final length because D1–D5 and K-05 depend on it).

| Layer | Beam from → to | Width0 (studs × sV) | Width1 | Colour | Transparency along the length | LightEmission / Brightness | Job |
|---|---|---|---|---|---|---|---|
| `bladeCore` | E → E + d·L | 0.10 | 0.085 | 255, 200, 195 | 0.04 → 0.04 at 94 % → 0.6 at the tip | 1 / 1.4 | the pale-red line: the only thing above the bloom threshold |
| `bladeGlow` | E → E + d·(L + 0.10) | 0.36 | 0.306 | 255, 40, 34 | 0.30 → 0.32 at 90 % → 1 | 1 / 1.0 | the red body; runs 0.10 past the tip and fades there, so the tip is round (v120's overshoot trick, kept) |
| `bladeHalo` | E → E + d·(L + 0.18) | 0.86 | 0.69 | 196, 18, 16 | 0.80 → 0.82 at 85 % → 1 | 0.6 / 1.0 | the air around the blade: a deep, darker red, very transparent |

All three use `VFX_trail_soft` with `TextureMode = Stretch`, `TextureLength = 1`, `TextureSpeed = 0`, `FaceCamera = true`, `Segments = 12`, `LightInfluence = 0`, `ZOffset` 0 / −0.01 / −0.02 (core in front). The texture's soft vertical falloff is what removes the tube. Across the strip, brightness falls from the centre line to zero at the edges, so each layer has no hard edge. The three falloffs nest into one continuous core → body → air gradient. The faint lengthwise streaks in the texture give a living surface without any motion (`Stretch` keeps them fixed to the blade while it grows; receipt R11, and [Beam texture motion across changing lengths](../../../../03%20VFX/Development%20Studies/VFX%20production/Beam%20texture%20motion%20across%20changing%20lengths.md)).

**Hum.** Every frame, all three widths are multiplied by `1 + 0.04·n(τ)`, where `n(τ) = (sin 2π·7.3τ + sin(2π·9.1τ + 1.3) + sin(2π·10.7τ + 2.9)) / 3`. The blade light's brightness uses the same `n` (§2.4), so the visible shimmer and the light on the walls agree. The width hum is 4 % and has no rotation. v264 spun its glow shell at 9 rad/s; we do not, because a rotating texture on a straight blade reads as a drill.

**Width fit (ext).** The halo and glow widths are capped by the camera: `bladeHalo` width ≤ 0.12·H and `bladeGlow` ≤ 0.06·H, where H = 2·dist·tan(FOV/2) at the blade midpoint. This only matters in S03 (lens about 4 studs from the blade, H ≈ 2.9, so the halo is capped at 0.35). It keeps the close-up mask from being washed in red, which is the v120 failure.

**End-on blade.** A FaceCamera Beam collapses to a point when the blade points into the lens. In S02 the ignition pose angles the blade "down-forward", toward the defenders and the lens (⟂C1/C2). `bladeEndOn` is one `orb` particle, emitted once at `new()` with a 30 s life, `LockedToPart` on a carrier kept at the blade's midpoint. Its transparency is rewritten only when the end-on factor `k = |d · camLook|` changes by more than 0.05: transparency 1 for k ≤ 0.80, then 1 → 0.35 linearly to k = 0.95. Its size is 0.86·sV (the halo width). This keeps a foreshortened blade a glowing red point rather than a vanished one. **⟂C1:** keep the blade at least 25° off the lens axis at the S02 ignition frame (QA-CAM-11 wants the blade line, not a dot).

### 2.3 Ignition (4.30) and retraction (22.80)

C2's blade track grows `on` from 0 to 1 in 0.18 s (11 frames, ease out) at 4.30 and retracts it from 1 to 0 in 0.15 s (9 frames, ease in) at 22.80 (⟂C2). The Beams follow `on` exactly. Because each layer's tip fade is a fraction of its own length, the round tip travels with the growing blade.

| Row | τ = real | Where | Layers (count, size) | Job |
|---|---|---|---|---|
| IGNITE | 4.30 | witness `emitter` | `igniteFlare` 1 (0.9), `igniteMotes` 8 | a 0.12 s pale-red bloom at the emitter (0.9 studs, transparency 0.30 → 1, LightEmission 0.8) and eight red motes thrown 3–6 studs/s. It is the spark of the reveal: it fires one frame before the blade has visible length, so the eye is already on the emitter. |
| blade light ignition | 4.30–4.73 | blade light | brightness `1.6·on^1.5`, plus an overshoot to 2.0 that decays as e^(−(τ − 4.48)/0.25) | the corridor "catches": the light swells with the blade, overshoots once and settles (v120's stutter, kept but under the 2.0 cap) |
| RETRACT | 22.1333 (real 22.95) | witness `emitter` | `retractMotes` 4 | four red motes falling off the emitter as the last light goes. The blade light falls with `on^1.5` and is 0 at 22.95. |

QA-CAM-11 (the ignition frame, 4.30–4.50): the blade must be in the centre third and be the frame's brightest region. That holds by construction. `bladeCore` is pale red at LightEmission 1 and Beam Brightness 1.4, the only layer in the cut above Bloom Threshold 1.30. Before 4.30, the brightest things in S02 are strobe neon at (205, 24, 18) and the haze they light. ⟂C8 measures the luminance ranking on the 4.30–4.50 stills.

### 2.4 The blade light (FX slot `blade`)

One PointLight, `Shadows = false`, placed every frame at the blade midpoint E + d·L/2.

| Field | Value |
|---|---|
| Colour | 255, 40, 34 |
| Range | 12 (at L = 2.8 it reaches the walls from the corridor centre (8 studs) and the floor, and fades before the next lamp) |
| Brightness | `1.6 · on^1.5 · (1 + 0.12·n(τ)) · shotGain(t)`, capped at 2.0 |
| Flicker | ±12 % at an irregular 7–11 Hz: n(τ) is the three-sine sum of §2.2 (7.3, 9.1, 10.7 Hz, normalised to ±1), on τ, so it freezes in holds and slows in S08 |
| ReducedFlashes | flicker ±4 % (`bladeFlicker = 0.04`) |
| Off | `on` = 0, or the QA gate `VaderQA324FX = false` |

`shotGain(t)` (real t): S03 0.85 (close on the mask: lit from below but not flattened); S08 0.9 (the light that slides across the opponent's face must not burn it); 1.0 elsewhere. The light is what makes the blade "the light in this corridor". The haze, the walls, his cape and the opponent's face catch it, and the strobes then cut across it.

### 2.5 How it reads at 4–40 studs

| Distance (shot) | Frame height H (⟂C1 lens) | Core / glow / halo on screen | What the eye gets |
|---|---|---|---|
| ~4 (S03, FOV ~40°) | 2.9 | 3.4 % / 7.5 % (fitted) / 12 % (fitted) of H | a pale line in a red body, under the mask; halo capped |
| ~5 (S05, FOV ~50°) | 4.7 | 2.1 % / 7.7 % / 18 % | deflection moves read from the line and the light on the floor |
| ~22 (S02, FOV ~32°) | 12.6 | 0.8 % / 2.9 % / 6.8 % | at 1080p inside the letterbox (864 px) the core is ~7 px and the halo ~59 px: a thin, hot line in a red bloom of air |
| ~35 (S04 start, FOV ~40°) | 25.5 | 0.4 % / 1.4 % / 3.4 % | a small red stroke far down the hall, each deflection marked by its flare |

At every distance the core stays thinner than the glow, and the glow thinner than the halo. The silhouette edge is soft. There is no outline, and nothing in the stack is opaque.

## 3. The aura (brief §3.5)

### 3.1 What makes it chilling, and what we can build

From memory of the *Rogue One* hallway (memory/description mode: the vault has no file of the film, receipt R13), the aura is not a glow around him. It is the absence of light around him, cut by red. Smoke he walks out of. A silhouette whose edges are only ever lit from behind or below. The emergency lights stuttering as he passes. The blade as the only steady light. The breath setting a pace nothing interrupts. The owner's word is "irradiates", and the rule from 2026-10-10 is that characters must not glow. So the aura radiates darkness, which the red light reveals.

Six layers carry it. Four are mine and two are other chapters' (brief §3.5). Each mine is a measured row with a probe target.

| Layer | Carrier | Measurable target (⟂C8 probe) |
|---|---|---|
| FX-AURA-HAZE | four streams on his body and one burst per step (§3.2) | live count, reach R95 from the body surface, rise rate, per-shot visibility (QA-VFX-08) |
| FX-AURA-RIM | the blade light (§2.4) plus one rim PointLight in reveal shots (§3.3) | brightness ≤ 2, flicker band 7–11 Hz ±12 %, rim windows |
| FX-AURA-FLICKER | the strobe proximity law and scheduled failures (§4.4) | lamp gain vs his distance, dropout gaps |
| GRADE-PRESSURE | ColorCorrection term (§3.4) | contrast/saturation deltas and the exhale dip, per shot |
| AU-HUM / AU-BREATH | C5 | — (⟂C5; the grade and the step pushes listen to C5's breath track) |
| CAM-PRESSURE | C1 | — (⟂C1) |

### 3.2 FX-AURA-HAZE: four streams and the step pushes

Every stream is world-space (`space = "W"`). His walk sheds haze behind him, and it hangs in the hall where he has been. That is the "he leaves darkness in his wake" read. The carriers ride witnesses on his double. Box sizes scale with his double's scale sV (`boxScale = "vader"`), and so do particle sizes (row `scale = sV`, ⟂C7).

| Row | Carrier (in the witness part's space × sV) | Shape | Rate per τ-s (base → activated → peak) | Life | Speed / drag / accel | Size (studs × sV) | Colour, LightInfluence | Transparency (birth → mid → end) | Live (activated) |
|---|---|---|---|---|---|---|---|---|---|
| `AURA_FEET` (ground mist he walks out of) | root projected to the floor, y 0.15 | Box 3.2 × 0.2 × 3.2, emitting Top | 4 → 8 → 8 | 2.2–3.0 | 0.2–0.6 / 0.8 / +0.12 up | 2.0 → 4.2 | 64, 58, 62; 1 | 1 → 0.84 at 20 % → 0.90 at 75 % → 1 | ≈ 21 |
| `AURA_BODY` (lit haze off the body and cape) | `Torso` + (0, 0, 0.6): the cape side | Box 1.6 × 1.6 × 0.6 | 0 → 9 → 14–15 | 1.6–2.4 | 0.4–0.9, spread 70° / 0.6 / +0.35 | 1.2 → 2.8 | 72, 62, 66; 1 | 1 → 0.84 → 0.88 → 1 | ≈ 18 (30 at peaks) |
| `AURA_SHADOW` (occluding black) | `Torso` + (0, 0.7, 0.7): shoulders and cape top, behind | Box 1.8 × 0.6 × 0.6 | 3 → 6 → 10 | 1.4–2.0 | 0.3–0.7 / 0.6 / +0.30 | 1.0 → 2.4 | 6, 5, 7; **0** | 1 → 0.86 → 0.90 → 1 | ≈ 10 (17) |
| `AURA_WISP` (curls; dropped on Low) | `Torso` + (0, 0.6, 0.7): behind the shoulders | Box 1.8 × 0.4 × 0.6 | 0 → 3 → 3 | 1.2–1.6 | 0.5–1.0 / 0.8 / +0.5 | 1.0 → 1.8 | 90, 70, 74; 1 | 1 → 0.80 → 0.86 → 1 | ≈ 4 |
| `STEP_nn` (burst per planted step) | the planting sole projected to the floor, y 0.1 | Disc, Outward, Top | 6 per step | 0.6–0.9 | 3–5 / 3 / 0 | 1.6 → 3.0 | 64, 58, 62; 1 | 0.86 → 1 | ≈ 5 per step |

**Why two colours.** `AURA_BODY` and `AURA_FEET` are mid-grey with LightInfluence 1. In the dark hall (Ambient 9, 5, 6) they are invisible until a light reaches them. The blade (red, range 12) and the strobes (red, range 13) are the lights that do, so the haze appears as dark red smoke exactly where the red light falls, curling off him. `AURA_SHADOW` is near-black with LightInfluence 0 and normal blending (LightEmission 0). It is the one layer that darkens what is behind it. Against the cold door spill (S01, S12), against strobe-lit haze (S05, S10) and against the defenders' muzzle light (S04), it reads as darkness bleeding off his shoulders. In front of black it is invisible, which is correct: there is nothing to darken.

**Reach (measured target).** A body particle travels speed × life with drag 0.6: 0.4–0.9 studs/s over 1.6–2.4 s gives 0.6–1.7 studs of drift plus 0.6 studs of rise, and its radius grows to 1.4. R95 (the 95th-percentile distance of particle centres from the nearest body-part surface) must be **1.0–3.0·sV** (brief: "rising and spreading 1–3 studs"). The feet mist spreads to 3.2/2 + 0.6·2.6 ≈ 3.2 from the root and stays below y 1.4·sV: it is denser at the feet because its rate is about the body's while its volume is flat. ⟂C8: sample all aura particle positions at 6.0, 10.0, 16.5 and 21.0 (real) and report R95 and the max height above the floor.

**States (VFX-31: base, activated, brief peak).**

| State | τ (real) | Feet / body / shadow / wisp rates | What it says |
|---|---|---|---|
| Base: in the dark | 0.30–4.30 | 4 / 0 / 3 / 0 | there is something in the smoke: barely there until a strobe catches it |
| Activated: the blade is on | 4.48 onward (ramp 4.30–4.48, smooth) | 8 / 9 / 6 / 3 | the aura "wakes" with the ignition; the blade light reveals the haze already rising off him |
| Peak: Force pin | 10.40 (ramp from 10.30), back by 10.80 | 8 / 14 / 10 / 3 | the gesture pulls darkness off his body |
| Peak: Force push | 11.80 (ramp from 11.70), back by 12.20 | 8 / 15 / 10 / 3 | — |
| Peak: the catch | 13.35 (real 14.05; ramp from 13.20) to 13.90 | 8 / 15 / 10 / 3 | in the slow motion this is the haze hanging off him while the opponent hangs in front of him |
| Off | rates fall linearly to 0 over 21.9833–22.1333 (real 22.80–22.95) | 0 | the blade goes out and the aura stops being fed; residue lives out ≤ 3.0 τ-s, so by real 25.0 only the oldest feet mist remains (QA-VFX-08: "absent after 22.95 except residual haze") |

**Step pushes.** Each planted step (C2's K-07 plants, `gen = "C2.K-07"`; the nominal sole order is R, L, R… from 6.70) throws a flat ring of mist outward. Eleven steps (6.70, 7.45, 8.20, 8.95, 9.70, 10.95 and real 15.30–18.30 = τ 14.55–17.55) push six puffs each at 3–5 studs/s. It is the visual footfall of the heavy walk: no dust and no light, just the smoke parting. It is quieter than every contact (VFX-31: lower contrast than contacts).

**Faces and the read of the body (VFX-20, VFX-31).** No aura particle is born in front of the helmet or within 0.6·sV of the head centre: every body carrier sits behind the torso (+0.3 to +1.0 local z) and no box reaches above +1.0 (the head centre is +1.5); the nearest birth point is 0.64·sV away. The body haze is born on the cape side (+0.3 to +0.9 behind) and drifts up and back. In the S03 close-up the haze curls behind and around the shoulders, and the mask stays clear. The feet mist never rises above the knees. At every peak, his silhouette still reads in a grayscale still with the aura on (⟂C8 QA-VIS).

### 3.3 FX-AURA-RIM: the rim light

One PointLight, an **actor light**, not one of the three FX lights (§4.6). It is parented to a carrier at `Torso` + (0.4, 1.6, 2.6)·sV in the torso's own space. While he faces +z, local +Z is behind him, so the light sits behind his right shoulder and above.

| Field | Value |
|---|---|
| Colour / range | 210, 30, 26 / 7 |
| Brightness | 1.2 × envelope |
| Windows (real t) | S02–S03: 4.30 → 4.50 (smooth up) → 6.40 (off at the cut); S10b: 17.00 → 18.40 (⟂C1 split; on and off at the cuts); S12: 20.20 → 22.80 → 0 by 22.95 (smooth) |
| Low | dropped (the blade light and the strobes still rim him) |

The rim gives his helmet and shoulders a narrow red edge against the black in the reveal (S02), the mask close-up (S03), the frontal walk (S10b) and the final image (S12). With range 7 and the light behind him, it lights his back edge and the haze behind him, not his front: the mask stays a dark shape (LIGHT-03: a narrow motivated rim, never an outline). It is never on in lateral shots, where the strobes rim him already.

### 3.4 GRADE-PRESSURE

ColorCorrection `VaderGrade324` evaluates on real t: the per-shot key (§5.6) plus a pressure term while he is close.

- **contrast += 0.04 · prox**, **saturation −= 0.04 · prox**, where prox is the per-shot proximity in the grade table (0 to 1.0: S03 and S10b are 1.0, S08 0.8, S11 0.8, S05 0.7);
- **brightness −= 0.02 · prox · sin(π·u)** during each exhale, where u runs 0 → 1 across the exhale. It is a −0.02 dip at full proximity, synced to C5's breath track (⟂C5: `C.Breath(t)` returns the exhale phase; nominal schedule from 2.80 with 1.2 s in, 1.6 s out: exhales 4.00–5.60, 6.80–8.40, 9.60–11.20, 12.40–14.00, 15.20–16.80, 18.00–19.60, and C5's final breaths at 20.60 and 22.40 with 1.6 s exhales).

The dip is sub-perceptual on any single frame: 0.02 in ColorCorrection brightness is about 5 code values at mid-grey. Over a breath, the corridor visibly tightens with his exhale. It stacks with C1's breath dolly (⟂C1), and neither carries information alone (LIGHT-06). With ReducedFlashes the dip halves. It never runs while the screen is in a flash frame.

### 3.5 Where the aura is in every shot (QA-VFX-08)

| Shot | Aura elements visible (⟂C1 framing) | Light that reveals them |
|---|---|---|
| S01 | none (he is not framed); the far end is black | — |
| S02 | feet mist and shadow before 4.30, caught by E3/E5 strobes; from 4.30 body haze lit red by the blade, rim on | strobes, blade, rim |
| S03 | body haze and wisps curling off the shoulders behind the mask; shadow over the cape | blade from below, rim |
| S04 | feet mist and body haze far down the lane; shadow against the muzzle-lit haze | blade, strobes, muzzles |
| S05 | step pushes at each plant; body haze shed behind him (screen left); strobes sweep through it | strobes, blade |
| S06 | body haze peak at the pin gesture rising past his raised arm; shadow | blade, strobes |
| S07 | peak at the push; feet mist swept forward by the wave (a separate row, §6.6) | strobes, blade |
| S08 | haze hanging in the slow motion behind and around him; the opponent's hold wisps are separate (§6.8) | blade (gain 0.9), strobes |
| S09 | body haze and shadow behind the flick | strobes, blade |
| S10a/b | walking out of strobing haze toward the lens: feet mist, step pushes, body haze, shadow against strobe-lit haze; rim in S10b | strobes, blade, rim |
| S11 | feet mist and body haze around the wind-up (no particle crosses the blade path: the body carrier sits behind him) | blade, impact light |
| S12 | to 22.95 all layers; after that the residue thinning in the last strobes | strobes, rim, blade |

## 4. The light programme

### 4.1 The light budget: from 30 lights in the v120 builder to 8

The v120 hall builder (`VaderStage120._buildHall`, dumped as `VaderStage120.lua`, receipt R8) creates:

- **19** SurfaceLights, one per ceiling panel (z −32…40 every 4; Range 18, Angle 120);
- **8** PointLights in the emergency lamps;
- a vestibule PointLight;
- the door-spill SpotLight;
- the beacon SpotLight.

That is **30 dynamic lights**. Brief §4.4 allows 8 alive at once, at most 3 of them FX lights. The copy in `VaderStage324` (⟂C7) therefore changes five things:

1. **Panels:** the Neon panel parts all stay (they are what the eye sees), but SurfaceLights exist only on the **live banks**, one per bank (5 lights), placed on the bank's middle panel. Range 16, Angle 60, Brightness 0.9, Colour 176, 196, 236. Angle 60 (not 120) keeps each bank's pool on the floor below it: radius ≈ 13.6·tan 30° ≈ 7.9 at the floor. That matters for §4.2.
2. **Lamps:** all eight lamps keep their Neon part and strobe (§4.3). Only **three** PointLights exist, the **strobe pool**, and they are reassigned to three lamps at each cut (§4.3 pool table). A pooled light moves only on a cut frame, so no viewer sees a light jump.
3. **Vestibule:** the PointLight is removed. The vestibule ceiling panel stays Neon (150, 160, 178), so the crack still shows a lit room beyond.
4. **Beacon:** the SpotLight is removed. The beacon part keeps spinning as Neon (60, 8, 6 → 170, 24, 18), so it is a red point that sweeps over the door in S01 and S12 without lighting anything.
5. **Spill:** the SpotLight stays (the only light with `Shadows = true`, brief §4.4), re-aimed down onto the floor (§4.5).

**Live lights over time:**

| Real t | Set lights | Actor | FX (blade, bolt, impact) | Total |
|---|---|---|---|---|
| 0.30–1.10 | 5 bank + spill | — | — | 6 |
| 2.50–2.70 | 1 bank + spill + 3 strobe | — | — | 5 |
| 2.70–4.30 | spill + 3 strobe | — | — | 4 |
| 4.30–6.40 | spill + 3 strobe | rim | blade | 6 |
| 6.45–10.20 (fire) | spill + 3 strobe | — | blade, bolt, impact | **7** |
| 10.20–12.60 | spill + 3 strobe | — | blade (bolt while T4/T5 fire) | 5–6 |
| 17.00–18.40 (S10b) | spill + 3 strobe | rim | blade | 6 |
| 19.30–19.70 | spill + 3 strobe | — | blade, impact | 6 |
| 20.20–22.95 | spill + 3 strobe | rim | blade | 6 |
| 23.60–24.30 | spill (fading) + 2 strobe | — | — | ≤ 3 |

The peak is 7, under the cap of 8, with at most 3 FX lights. Every brightness is ≤ 2 and every range ≤ 18. ⟂C8 QA-VFX-04 counts enabled lights with Brightness > 0 under the stage and FX folders every frame. A light at Brightness 0 is also `Enabled = false`.

### 4.2 Ceiling panels dying (S01; real t)

**Dark from the start (z −32…8).** Brief §8.3 gives five bank deaths, 1.10…2.70, "toward the lens", and keeps Vader in the dark at V0 (z 2) "off-screen or silhouette" until the ignition. A panel over z 0–8 lit at 0.30 would light him for over a second in S01's lane. So **the eleven panels at z −32…8 are already dead at 0.30** (Neon off: SmoothPlastic 20, 21, 25, no light). The defenders aim into a black end of the corridor. The five banks cover the near half, z 12…40, and die toward the lens at 41.6. With Angle 60, the nearest live cone (bank 1, light at z 12) reaches the floor only to z ≈ 4.1 and head height (y ≈ 5) only to z ≈ 7, so V0 (z 2) is outside it and lit only by the faint ambient. ⟂C1/C7 G1 checks that his double reads as black (luminance below 8 % of the defenders') in the S01 still at 1.00. If not, bank 1 moves to the C1-measured edge. Conflict 1 records this reading of the brief.

| Bank | Panels (z) | Dies (real t) | SurfaceLight on |
|---|---|---|---|
| 1 | 12, 16 | 1.10 | z 12 |
| 2 | 20, 24 | 1.50 | z 20 |
| 3 | 28, 32 | 1.90 | z 28 |
| 4 | 36 | 2.30 | z 36 |
| 5 | 40 | 2.70 | z 40 |

**Each death** is the same 0.30 s stutter, relative to the bank's time T. Each value is a gain applied to both the Neon colour (lerp off → on) and the SurfaceLight brightness:

| u = t − T | −0.30 | −0.22 | −0.18 | −0.10 | −0.06 | 0 |
|---|---|---|---|---|---|---|
| gain | 0.7 | 0 | 1.0 | 0 | 0.5 | 0 (dead) |

The keys are held, not interpolated: a failing relay snaps. Each gain step lands on a 60 fps frame (the times are multiples of 1/60 from T). At T, `PANEL_DIE_n` fires at the underside of each panel in the bank: `panelSpark` 6–8 (orange-yellow, falling, 0.3–0.5 s) and `panelPuff` 2 (dark grey). The sparks fall toward the lens side of the frame and die above the defenders' heads (fall 40 studs/s² from y 13.55 for ≤ 0.5 s). After T the panel is SmoothPlastic and its light is disabled. ReducedFlashes replaces the stutter with a 0.20 s smooth fade and keeps the sparks at half count. C5's relay clunks land on T (⟂C5).

### 4.3 The emergency strobes (E1–E8; real t)

Lamps (brief §4.2; v120 builder +3 in y): E1 z −18 (x −7.86), E2 −10 (+), E3 −2 (−), E4 6 (+), E5 14 (−), E6 22 (+), E7 30 (−), E8 38 (+), all at y 10.2.

**The pulse.** Lamp i fires pulse k at `t_ik = 2.50 + phase_i + k·period_i` (k ≥ 0; strobesOn = 2.50). After each pulse, with u = t − t_ik, the envelope is:

- rise 0 → 1 over 0.05 s (smooth3);
- hold to 0.12;
- decay e^(−(u − 0.12)/0.22);
- floor 0.06.

The value is the larger of the current pulse's envelope and the previous pulse's tail. The lamp's Neon colour is lerp((34, 4, 4), (205, 24, 18), s). If it carries a pooled PointLight, that light's Brightness is 1.7·s with Range 13 and Colour (255, 30, 24).

| Lamp | Period (s) | Phase (s) | First pulse | Scheduled misses (k) |
|---|---|---|---|---|
| E1 | 1.40 | 0.00 | 2.50 | 5 |
| E2 | 1.36 | 0.09 | 2.59 | 3 |
| E3 | 1.44 | 0.18 | 2.68 | — |
| E4 | 1.38 | 0.27 | 2.77 | — |
| E5 | 1.42 | 0.36 | 2.86 | 6, 7 |
| E6 | 1.46 | 0.45 | 2.95 | — |
| E7 | 1.34 | 0.54 | 3.04 | 4, 9 |
| E8 | 1.40 | 0.63 | 3.13 | 8 |

**Why these numbers.** The phases run a pulse down the hall from the dark end toward the door, 0.63 s end to end: each strobe cycle "arrives" at the defenders. The nominal period of 1.40 s is half of the breath cycle (1.2 + 1.6 = 2.8 s, brief §3.5). The hall pulses twice per breath, so the light and the breath feel related without being locked. Per-lamp periods spread ±0.06 s, so the pattern drifts and never repeats within the cut: irregular, as asked, but deterministic and a pure function of t (frame-rate independent, QA-VFX-03). The pulse rate is ≈ 0.7 Hz per lamp. With eight lamps out of phase, any one frame shows two or three lamps lit. Nothing alternates the full screen light/dark (LIGHT-08), because each lamp lights a pool of about 13 studs.

**Misses.** A missed pulse k emits nothing. E5's double miss (k 6, 7: real 11.38 and 12.80) leaves E5's light dark across the push and the leap. Combined with the proximity law, that keeps Vader in near-black between flashes at the start of the clash.

**Events.**

- `PUSH_DROP`: E5 and E6 at gain 0 over 11.84–11.96. The push wave passes under them and kills them for 7 frames.
- `CATCH_DROP`: E5 and E6 at gain 0.2 over 14.06–14.20. The catch's dark ring "drains" the lamps beside the clash.

**The last strobe.** After 23.30 all lamps stop pulsing (each finishes its current decay). At **23.60**, E6 and E7 (z 22 and 30, straddling VS at z 26.9) fire one synchronised pulse at peak 1.0 that outlines him. Nothing pulses after that. Their tails fall below 0.06 by about 24.30, under the end cover.

**Strobe pool (which three lamps carry PointLights; reassigned on the cut frame):**

| From (real) | Shot | Pool | Why |
|---|---|---|---|
| 0.30 | S01 | E8, E7, E6 | the defenders' end; off until 2.50 |
| 3.30 | S02 | E5, E3, E2 | E3 at z −2 is behind V0: a strobe rim on his back; E5 lights the haze between him and the lens; E4 (z 6, in front of him) is not pooled, so he is never strobe-lit from the front before the ignition |
| 4.90 | S03 | E3, E2, E5 | the rim side of the close-up (−x) |
| 6.40 | S04 | E6, E5, E4 | over the defenders and the lane he walks up |
| 8.50 | S05 | E4, E5, E3 | they sweep across him as he passes them (z 5 → 11) |
| 10.20 | S06 | E5, E4, E6 | over the pin (T3 at 15.5) |
| 11.40 | S07 | E5, E6, E7 | the push and the far charge |
| 12.60 | S08 | E5, E6, E4 | around the clash (KC z 18.6) |
| 14.10 | S09 | E6, E7, E5 | the throw's flight to TL |
| 15.60 | S10a | E6, E5, E7 | the hall he walks out of |
| 17.00 | S10b (⟂C1 split) | E5, E6, E4 | behind him for the frontal lens: strobes rim him from the back |
| 18.40 | S11 | E6, E7, E8 | around VS and TL |
| 20.20 | S12 | E7, E6, E5 | the final image; E6/E7 fire the last strobe |

The stage applies the pool on the first frame of each shot. ⟂C1 confirms the S10 split time. ⟂C7: `stage:Update(t, tau)` evaluates the strobes before the camera and FX.

### 4.4 FX-AURA-FLICKER: strobes fail near him

For each lamp, `d = |z_lamp − z_V|`, where z_V is Vader's root z in H at `C.Tau(t)` (a function of real t through the rate map; ⟂C7 `C.PartCF("vader", "HumanoidRootPart", τ)`).

- **Gain:** g(d) = 0.35 + 0.65·smooth3((d − 2)/4). That is 0.35 when he is within 2 studs of the lamp's z, 1.0 beyond 6.
- **Stutter:** while d < 6, every pulse has a dropout gap at u ∈ [0.04, 0.07] (2 frames dark inside the rise). It reads as the lamp choking as he passes.

| Moment | Vader z | Lamps affected (d) | Gain |
|---|---|---|---|
| 2.50–6.40 at V0 | 2.0 | E3 (4), E4 (4) | 0.675 each, stuttering |
| 9.15 (D4) | ≈ 8.7 | E4 (2.7) | 0.42 |
| 11.80 (push at VB) | 13.4 | E5 (0.6) | 0.35 (and `PUSH_DROP` kills it) |
| 17.55 (walking) | ≈ 24.1 | E6 (2.1) | 0.35 |
| 20.20+ at VS | 26.9 | E6 (4.9), E7 (3.1) | 0.89, 0.56 |

The darkness travels with him. A lamp recovers as he walks away, and the recovery is visible because each lamp keeps pulsing. Both are measurable rows (⟂C8: log g per lamp per frame and compare with Vader's z).

**ReducedFlashes** replaces each lamp's envelope with a smooth cosine between floor 0.35 and peak 0.75 at the same period and phase: no misses, no stutter, no hard rise. The proximity gain stays, so the read survives as dimming. LIGHT-08 asks for no "saturated red strobes" in this mode. **Low** keeps the misses but uses the cosine shape at floor 0.25, peak 0.85 (brief §9.8: "calm the strobes").

### 4.5 The door spill (real t)

A SpotLight on an anchor at H (0, 6.2, 45.2) (v120 anchor +3), aimed at H (0, 0, 34): 29° below the corridor axis, toward −z. Angle 30, Range 18, Colour 196, 214, 245, `Shadows = true` (the only shadow-casting light; under the place's measured ShadowMap technology local-light shadows do not render, see §5.1, so this only matters under Future).

- **Brightness:** 1.6 from 0.30 to 23.60, then smooth to 0 by 24.30.
- **The crack strip** (v120 `DoorSpill`, 0.6 wide) is Neon 170, 190, 225 at Transparency 0.25: cold, not white.

Re-aimed down, the spill lights a pool of floor from z ≈ 31 to the door, the backs of T1, T2 and the opponent at TG0 (the S01 backlight; ⟂C1 backdrop audit) and the haze over them. In S12 it lights the floor where the opponent lies at TL (z 31). It does not reach Vader at VS (z 26.9; at Range 18 along the 29° axis, the light falls off before z 28). The final image is a fallen body in a cold pool, a red silhouette beyond it, and the strobes. As v120 aimed it (straight along the corridor, range 34), the spill would have lit Vader frontally in S10a and S12 and flattened the silhouette.

### 4.6 Actor and FX lights (summary)

| Light | Slot | Colour | Range | Brightness | When | Low / ReducedFlashes |
|---|---|---|---|---|---|---|
| Blade | FX `blade` | 255, 40, 34 | 12 | 1.6·on^1.5·(1 ± 0.12) ≤ 2 | 4.30–22.95 | kept / flicker ±4 % |
| Rim | actor | 210, 30, 26 | 7 | 1.2 | S02–S03, S10b, S12 (§3.3) | dropped / kept |
| Muzzle and bolt | FX `bolt` | 255, 110, 60 (muzzle); 255, 90, 50 (follow) | 8 / 6 | muzzle: 1.4 for 1 frame, then (1 − u)² over 0.08; between muzzles it follows the newest live bolt at 0.6 | 6.45 to the last bolt (⟂C3) | kept / kept |
| Impact | FX `impact` | 255, 96, 64 (deflect); 255, 150, 90 (K-02, K-05) | 8 / 9 / 14 | deflect 1.2 (dur 0.12); K-02 1.4 (0.16); K-05 2.0, held 4/60 τ, then (1 − u)² over 0.35 | D1–D5, 8.05, 19.30 | dropped / dropped (brief §9.8) |

When two curves on the same slot overlap, FX shows the larger, as 323's `_lightUpdate` does. The light moves only while its brightness is 0 or on a new curve's first frame. Because τ is frozen during the K-05 hold, the stroke peak shows for the whole 4-frame real hold, plus its authored 4/60 τ hold. The pin, push, catch, hold and throw get **no light**: the Force is dark (brief §1.2-5).

## 5. Set look, post and grade

### 5.1 Lighting (`VaderStage324`; saved and restored exactly as 323, plus GlobalShadows)

| Property | Value | Note |
|---|---|---|
| ClockTime / GeographicLatitude | 0 / 0 | an interior with no sky: no sun direction to solve (v120 did the same) |
| Brightness | 0 | no sun or moon contribution |
| Ambient | 14, 14, 18 until 2.70 → **7, 4, 5** by 3.10 (smooth) → 9, 5, 6 by 4.60 (the ignition adds a trace of red to the black) → 4, 2, 3 by 23.80 | brief cap ≤ (20, 18, 22) is met everywhere |
| OutdoorAmbient | 0, 0, 0 | — |
| ColorShift_Top / _Bottom | 0, 0, 0 / 0, 0, 0 | — |
| EnvironmentDiffuseScale / Specular | 0 / 0.35 | the steel catches strobe and blade highlights; no sky to reflect |
| ExposureCompensation | **−0.10** | brief: ≤ 0. G1 calibration knob, range −0.4…0: if the defenders vanish in the S01 still at 2.90, raise toward 0 |
| ShadowSoftness | 0.25 | — |
| FogStart / FogEnd / FogColor | 0 / 100000 / 0, 0, 0 | the Atmosphere does the depth |
| GlobalShadows | saved and restored, not written | 323 forgot to save it; Battle Beast added it to `SAVED` (⟂C7) |
| **Technology** | **read-only** | the place file reads `Technology = 3` (ShadowMap), with the `RBX_LightingTechnologyUnifiedMigration` attributes and `LightingStyle = 0`, `PrioritizeLightingQuality = true` (receipt R12, the 2026-10-22 file). G1 logs the live values. Nothing in the cut writes them. Under ShadowMap, local lights (the spill) cast no shadows and the look does not depend on them. If G1 finds Future, the spill's shadows are a bonus, and every other light already has `Shadows = false`, so the cost stays at one shadow light. |

The map's own Sky, Atmospheres and post effects are parked by reference and restored, as `SpiderStage323.Apply` does (v120 `_detachMap` did the same). The map's `Bloom`, `DepthOfField`, `SunRays`, `CrossroadsArtGrade`, `CrossroadsSoftBloom` and `UniverseGrade083` are all `Enabled = false` in the 2026-10-22 file. The 323 director disables any enabled non-ours post effect and restores it.

### 5.2 Atmosphere and sky

- **`VaderAir324`:** Density 0.36, Offset 0, Color 34, 22, 24, Decay 16, 10, 12, Glare 0, Haze 0.8. With no sun, the Atmosphere is a distance fade toward a near-black red-brown. The far end of the hall (40–70 studs from S01's lens) sinks into it, and the strobes 30 studs away read as smudged red points, not crisp lamps. G1 knob: Density 0.25–0.45. The world-design rule is that haze never swallows a defender at 20 studs in S04.
- **`VaderVoid324` (Sky):** `CelestialBodiesShown = false`, `StarCount = 0` (v120's void sky). Nothing outside the hall is ever visible. The sky exists so no map skybox leaks through the door crack or a camera-near-clip gap.

### 5.3 Bloom, depth of field, blur, sun rays

- **`VaderBloom324`:** Intensity 0.30, Size 20, **Threshold 1.30** (brief ≥ 1.25; the map's own bloom is 1.35; 323 used 1.25, Battle Beast 1.4). Exactly one thing is designed to cross the threshold: the blade core (Beam Brightness 1.4 × LightEmission 1). The strobe Neon at (205, 24, 18) may touch it at peak; G1 checks the S05 still at a strobe peak (open question 8). The stroke flare is at LightEmission 0.6. The bolt cores are Brightness 1.3, small and brief.
- **DepthOfField** belongs to C1 (⟂C1). FX's limits: FarIntensity ≤ 0.35 (the far strobes may blur into red points, which helps the depth), NearIntensity ≤ 0.25 (S04's lens sits behind T4/T5; a soft foreground silhouette is wanted, a smeared one is not), and no contact witness out of focus on its contact frame (14.05 the palm and the opponent's torso; 19.30 the blade at the chest).
- **`VaderBlur324`** (BlurEffect): Size 0 except during the Force pulses (§7.2): ≤ 3.0, decaying within 0.30 s. Off entirely with ReducedFlashes (LIGHT-08: reduced motion is separate, but a full-screen blur pulse is the kind of composite flash it warns about).
- **Sun rays:** none. ClockTime 0 and hidden celestial bodies mean a `SunRaysEffect` renders nothing. 323's director leaves `CinemaRays132` at its own 0.05; we inherit that and never raise it.

### 5.4 Light per shot (what each lens sees; ⟂C1 backdrop audit)

| Shot | Lens looks (⟂C1) | Light the shot is built on | What must read |
|---|---|---|---|
| S01 | −z from behind the opponent at the door | the door spill backlighting the opponent and the defenders; the five banks dying toward the lens; strobes from 2.50 | defenders' silhouettes against the panels, then against the strobe-lit haze; the far end black |
| S02 | −z at V0 from the defenders' line | E3 strobe behind him and E5 haze before 4.30; then the blade from below, the rim | strobe edges only, then the reveal: blade, mask, cape, haze |
| S03 | 3/4 front, low, −x side | the blade from below (gain 0.85), the rim behind, E3 | the mask as a dark shape with red edges; haze curling |
| S04 | −z behind T4/T5 | muzzles at the defenders, bolts flying away, the blade far down the lane, E4–E6 | each deflection's flare far off; T4/T5 silhouettes in the foreground |
| S05 | lateral +x, tracking with him | strobes sweeping across him (E3–E5), the blade | the walk and the wrist-led blade moves |
| S06 | up and forward behind his left shoulder | E5 over T3, the blade below | T3's silhouette against the ceiling; the ceiling ripple |
| S07 | wide lateral | E5–E7, the far spill (the opponent breaks from the door through it) | the wave travelling +z, T4/T5 thrown |
| S08 | orbit on the −x half | the blade (gain 0.9) sliding across the opponent's face; E4–E6 | the clash frame (QA-CAM-10): palm, blade, the suspended opponent |
| S09 | −x side at the opponent's height | E5–E7 | the strain, the flick, the flight |
| S10a | −z over the opponent's shoulder at TL | the spill on the opponent's back, E5–E7 behind Vader | Vader walking out of strobing haze |
| S10b | frontal low on him | E4–E6 behind him, the rim, the blade low | the silhouette growing; the mask catching strobe edges only |
| S11 | −x side, medium-wide | E6–E8, the blade, the impact light | both full bodies, the wind-up, the stroke |
| S12 | −z, low, from the door | the spill pool around the fallen opponent, E5–E7, the rim and the blade until 22.95, the last strobe at 23.60 | the final image, then black |

### 5.5 Quality tiers and settings

| Setting | Particles | Lights | Strobes | Flash 19.30 | Pulses | Dropped rows |
|---|---|---|---|---|---|---|
| Full | as specified | blade, bolt, impact, rim | pulse envelope, misses, stutter | warm-red frames | CC + Blur | — |
| Low (`SavedQualityLevel` 1–3 or `EffectsQuality == "Low"`) | burst counts × 0.5 (minimum 1 for `deflectFlare`, `strokeFlare`, `strokeRing`, `igniteFlare`, `forceDark`, `forceEdge`, `floorRipple`, `ceilRipple`, `sparks`); stream rates × 0.5; hall haze, fog bank and motes × 0.33; seeds × 0.5 | blade, bolt (impact and rim dropped) | cosine (floor 0.25, peak 0.85), misses kept, no stutter | warm-red frames | CC only, Blur halved | every `lowTier = "drop"` row: AURA_WISP, PIN_HOLD, PUSH_FLOOR_3, FINAL_MOTES |
| ReducedFlashes | as Low | blade (flicker ±4 %), bolt | cosine (floor 0.35, peak 0.75), no misses, no stutter | vignette pulse (52, 20, 16) at α 0.75, decay e^(−(t − 19.30)/0.08); no frame | CC × 0.5, **no Blur**; the catch frame is skipped | as Low; flare layers +0.2 transparency, rings +0.15 |
| `HitFlash == false` | full | full | full | vignette pulse as above | full | — |
| `CameraShake == false` / ReducedMotion | — | — | — | — | — | shake and FOV punches only (C1); effects unchanged |

Every tier keeps each effect's source, direction, timing and dominant shape ([Quality tiers that preserve phase and threat meaning](../../../../03%20VFX/Development%20Studies/VFX%20production/Quality%20tiers%20that%20preserve%20phase%20and%20threat%20meaning.md)). The aura is thinned, never removed. The blade, its light and the strobes' timing never change with tier.

### 5.6 Per-shot grade (ColorCorrection; real-t keys)

Steps at cuts are a key one frame before the cut plus one at it (Battle Beast §3.6). ColorCorrection Brightness is 0 except for the exhale dip (§3.4), the post pulses (§7.2), the flash frames (§7.1) and the last key.

| From (real) | Shot | Sat | Con | Tint | Vig | prox | Intent |
|---|---|---|---|---|---|---|---|
| 0.30 | S01 | −0.10 | +0.10 | 236, 240, 255 | 0.30 | 0 | the last cold light: steel and fluorescent |
| 2.70 → 2.90 (smooth) | S01 blackout | −0.16 | +0.14 | 246, 240, 244 | 0.36 | 0 | the cold drains out with the last bank |
| 3.30 | S02 | −0.18 | +0.18 | 248, 238, 240 | 0.40 | 0.4 | black and red only |
| 4.90 | S03 | −0.20 | +0.20 | 250, 236, 238 | 0.42 | 1.0 | the hardest frame: the mask |
| 6.40 | S04 | −0.14 | +0.14 | 248, 238, 240 | 0.34 | 0.3 | the fire opens the image a little |
| 8.50 | S05 | −0.16 | +0.16 | 248, 238, 240 | 0.36 | 0.7 | — |
| 10.20 | S06 | −0.18 | +0.18 | 248, 238, 240 | 0.38 | 0.6 | — |
| 11.40 | S07 | −0.14 | +0.14 | 248, 238, 240 | 0.34 | 0.4 | wide: legible geography |
| 12.60 | S08 | −0.12 | +0.14 | 250, 236, 238 | 0.36 | 0.8 | — |
| 12.85 → 13.00 (smooth) | S08 slow | −0.22 | +0.22 | 252, 234, 236 | 0.44 | 0.8 | time stretches: contrast up, colour pulled, the frame closes in |
| 13.70 → 13.90 (smooth) | S08 out | −0.16 | +0.16 | 250, 236, 238 | 0.38 | 0.8 | — |
| 14.10 | S09 | −0.14 | +0.16 | 248, 238, 240 | 0.36 | 0.5 | — |
| 15.60 | S10a | −0.16 | +0.18 | 248, 238, 240 | 0.38 | 0.6 | — |
| 17.00 (⟂C1) | S10b | −0.20 | +0.22 | 250, 236, 238 | 0.44 | 1.0 | maximum pressure: his walk at the lens |
| 18.40 | S11 | **−0.08** | +0.18 | 252, 236, 234 | 0.38 | 0.8 | the payoff: the least desaturated frame of the cut (LIGHT-07), so the blade and the warm sparks are at their richest |
| 20.20 | S12 | −0.18 | +0.20 | 248, 238, 240 | 0.42 | 0.5 | — |
| 22.95 → 23.60 (smooth) | S12 dark | −0.24 | +0.20 | 244, 240, 246 | 0.46 | 0 | Brightness −0.02: the dark returns |

The tints are nearly neutral on purpose. All the red in this cut comes from lights (blade, strobes, rim), so the darks stay steel-black, not maroon, and the red reads as light in a dark place. That is the M1 look from memory and the v264 corridor preview's value structure (receipt R6).

## 6. Every effect

Row ids are those of the `fx` block (§11.2). Counts are Full tier.

### 6.1 Hall air (whole cut)

- **HALL_HAZE** is the corridor's volume, the thing every light shows. Box 15 × 6 × 83 centred at H (0, 3, 8.5), so it fills the corridor to y 6 and lets the higher haze come from the rising aura and fog. Rate 6/τs, life 7–10, size 4 → 8, transparency 0.955–0.965 (v120's values, but 30 % of its rate: 20/s × 8.5 s = 170 particles was a third of our budget). LightInfluence 1 and grey 84, 80, 88: black until something lights it.
- **VADER_FOG** is the bank of smoke he stands in (v120's `VaderFog`, kept): Box 15 × 10 × 28 at H (0, 5, −4), z −18 to 10. Rate 5/τs, life 8–12, size 6 → 12, transparency 0.93–0.945.
- **Seeds.** Particles cannot be born old, so both streams would start empty at S01. Each gets a seed burst at `new()`: 44 (`hallHazeSeed`) and 40 (`vaderFogSeed`) particles with no fade-in (birth transparency 0.955 / 0.93) and sizes already at 6–8 / 9–12. They decay over their 6–10 s life as the streams take over (ext: `seed = {preset, n}`, ⟂C7).

### 6.2 Bolts and muzzles (FX-MUZZLE, FX-BOLT; gen from C3)

C3 owns the bolt table (brief §9.3-9: muzzle witness, fireτ, speed, deflect, outDir, endτ, end point, ⟂C3). FX renders it with the `BOLTS` row, a pool of six bolt rigs (two Beams each).

- **Beam bolt.** Attachment0 is the tail, Attachment1 the head, 2.4 studs apart along the path, with the head at the bolt's current position from `C.Bolt(id, τ)` (⟂C7). `boltCore`: width 0.07 at the head and 0.4× that at the tail; colour 255, 168, 120; transparency 0.6 at the tail → 0.05 from 80 % to the head; Brightness 1.3. `boltGlow`: width 0.24, colour 255, 78, 40, transparency 0.85 → 0.35. Both `VFX_trail_soft`, FaceCamera, Segments 2, LightEmission 1. The head leads, bright, and the tail tapers away (VFX-18). For the first 2.4 studs after the muzzle the tail is clamped to the muzzle, so a bolt is never drawn behind its own gun.
- **Speed** is C3's. Nominal 80 studs/s: from T4 at z 19 to Vader at z ~5, about 0.18 s, 11 frames, and a 2.4-stud bolt moves 1.3 studs per frame, so it reads as a dash, not a smear. A beam is not a Trail: it is a fixed-length segment repositioned from the analytic path each frame, so 30/60/144 Hz agree.
- **Muzzle** at fireτ, at the trooper's `muzzle` witness, aimed along the bolt: `muzzleFlare` 1 (VFX_flare, 0.9 studs, 0.05–0.06 s, 255, 170, 110 at transparency 0.30) and `muzzleSmoke` 2. The FX `bolt` light peaks at 1.4 at the muzzle for one frame and decays over 0.08 s. Between muzzles it follows the newest live bolt at 0.6, range 6, so each bolt throws a small travelling pool of orange-red on the walls and floor. This is the M2 lesson: separate muzzle, bolt, impact and residue, with local light, not the whole corridor glowing (receipt R4).
- **Ends.** At endτ the beam rig is released to the pool, and the end surface picks the impact preset (§6.4). A bolt C3 marks `far` (it passes Vader and flies into the black) simply runs out at its end point beyond the strobes.

### 6.3 Deflections D1–D5 (FX-DEFLECT)

At each deflectτ (6.95, 7.30, 7.90, 9.15, 9.55; τ = real), the contact point is C3's bolt-meets-blade point (`C.ContactPoint("Dn")`, on the blade segment hilt + 0.6 … tip, ⟂C3 ≤ 0.15). It is captured once:

| Layer | Count / size | Detail |
|---|---|---|
| `deflectFlare` | 1 / 0.9 (D3: 1.0) | `orb`, 255, 96, 80, 0.07 s, transparency 0.25 → 1, ZOffset −0.3: a red bloom on the blade itself. "Each deflection flares red at the blade" (brief S04). It is red because it is the blade's light, and it sits on the blade, not on a body. |
| `sparks` | 10 (D3: 12) | orange-yellow streaks along C3's `outDir` (cone 30°), 18–40 studs/s, 0.14–0.28 s, gravity −40: they leave with the outgoing bolt, away from his helmet |
| FX `impact` light | 1.2 peak, range 8, 0.12 s | 255, 96, 64 at the contact |

The outgoing bolt starts at the contact point on the same frame (C3's rule). The beam rig re-aims and continues, and the head never jumps. Five deflections in 2.6 s, each 0.07 s of flare: the walk is never interrupted by light (VFX-41: one brightest accent per moment; the core of the blade stays the brightest constant).

### 6.4 Impacts: walls, ceiling, the crate (FX-IMPACT-WALL; K-02)

| Surface | Layers (count) | Prop | Light |
|---|---|---|---|
| wall / floor | `sparks` 8 along the reflected direction, `glint` 1 (0.06 s, 255, 196, 120), `scorchSmoke` 3 (dark grey, rising 1.2), `embers` 4 (orange, falling, 0.6–1.0 s) | `C189_DarthVader_Scorch` at the point, along the normal, 0.6 scale, colour 24, 20, 20 (no glow mesh) | — |
| ceiling | sparks 6, glint 1, smoke 2, embers 3 | Scorch | — |
| crate C2 (K-02, 8.05) | sparks 16, glint 1, smoke 5, embers 6, `dustPuff` 3; dir (0, 0.55, 0.83): up and toward the door, away from T2 who drops behind it | Scorch on the crate top edge | FX `impact` light 1.4, range 9, 0.16 s |

The scorch marks stay to the end as surface damage (props, removed with the FX folder). Their count is C3's wall/ceiling/crate hits plus K-02: nominally ≤ 8 props, all one mesh. On Low they stay (`lowTierProp = "keep"`): a mark costs nothing per frame. The embers cool from 255, 176, 90 to 196, 100, 40 (23°): they never pass into red.

### 6.5 FX-PIN (T3; pinRaise 10.30, K-03 10.55, release 12.20)

The grammar from M4 ("a small hand movement precedes the object response", the dossier's cause-then-response) is dark ring at the palm → ripple around the victim → impact on the ceiling.

| Row | τ = real | Where | Layers (count, size) | Job |
|---|---|---|---|---|
| PIN_PALM | 10.30 | `palm_L` | `forceDark` 1 (1.6), `forceEdge` 1 (1.4) | the gesture's source: a dark ring with a faint lit edge opening from his palm, 0.30–0.46 s (VFX-06: the effect starts at the hand) |
| PIN_LIFT | 10.30–10.55 | T3 `Torso` (moving) | `forceDark` stream 12/τs, size 3.0 | dark rings left along T3's arc up to the ceiling: about three visible at once, each 0.86+ transparent |
| PIN_CEIL | 10.55 | contact K-03 (the ceiling point at T3's back, ⟂C3) | `ceilRipple` 1 (6, flat, facing down), `ceilDust` 8 (1.2), `grit` 14, `sparks` 4 | the impact: a dark flat ripple spreading across the ceiling plates, dust and flakes falling, a few orange sparks from steel on steel |
| PIN_DENT | 10.55 | K-03 | `WallDent` prop, normal (0, −1, 0), scale 0.9 | the ceiling gives where he hits it; it stays |
| PIN_HOLD (Low: drop) | 10.55–12.20 | T3 `Torso` | `holdShimmer` 2/τs, `grit` 4/τs | the Force still holding: a faint dark shimmer and flakes trickling while T3 is pinned |
| PIN_PULSE | real 10.55 | screen | `pulsePin` (§7.2) | contrast +0.06, saturation −0.08, brightness −0.02, Blur 1.5, over 0.22 s |
| T3_DROP | 12.45 (⟂C3: T3's floor contact) | T3 projected to the floor | `dustPuff` 4 (1.4) | out of focus behind him; small |

### 6.6 FX-PUSH (pushWind 11.55, push 11.80; T4/T5 walls 12.05/12.10)

The push is the one big distortion of the cut, built entirely from low-alpha ripples plus a post pulse.

| Row | τ = real | Where | Layers (count, size) | Job |
|---|---|---|---|---|
| PUSH_PALM | 11.80 | `palm_L` | `forceDark` 1 (2.2), `forceEdge` 1 (1.9) | the source ring at the palm |
| PUSH_WAVE | 11.80 | `palm_L`, dir (0, 0, 1) | `forceWave` 5, `forceWaveEdge` 3 | rings perpendicular to +z, born 3 studs wide, growing to 9, flying +z at 34–46 studs/s for 0.45 s. The spread of speeds strings them out into a travelling **corridor of ripples** about 4–5 studs deep, 15–20 studs long: the visible distortion wave down the hall. Dark rings at 0.86–0.90 transparency plus faint edges at 0.90–0.93. |
| PUSH_AIR | 11.80 | 1.5 ahead of the palm | `airStreak` 14 | wind-strip streaks at 30–45 studs/s along +z, 0.85+ transparent: the air moving with the wave |
| PUSH_FLOOR_1…4 | 11.8333, 11.8833, 11.9500 (Low: drop), 12.0167 | floor at z 14.7, 16.7, 19.4, 22.0 | `dustFront` 6 (1.6–2.2), `floorRipple` 1 (5–8) | the floor swept as the wave passes: each burst fires when the wave front (40 studs/s from VB at z 13.4) reaches that z, on real frames. Dust fronts run outward from the centreline, and a flat dark ripple widens on the deck. This is the Owner_03 ground-ripple idea in the dark (receipt R2). |
| PUSH_PULSE | real 11.80 | screen | `pulsePush` | contrast +0.10, saturation −0.12, brightness −0.03, Blur 3.0; attack 0.04, gone by 12.10 |
| PUSH_DROP (strobes) | real 11.84–11.96 | E5, E6 | gain 0 | the lamps the wave passes choke out |
| T4_WALL / T5_WALL | 12.05 / 12.10 | contacts K-04a / K-04b (⟂C3) | `sparks` 8, `dustPuff` 3, `grit` 6; dir into the hall | armour and wall: orange sparks off the wall plate, dust, flakes |
| T4_DENT / T5_DENT | 12.05 / 12.10 | K-04a / K-04b | `WallDent` props along ∓x | the walls give |

**Why it reads as distortion without a refraction shader.** A real refraction warps what is behind it. We cannot, so we draw the warp's edges. A dark ring at 0.86–0.90 transparency slightly darkens the strobe-lit haze and wall behind it, and the faint edge ring at 0.90–0.93 slightly brightens a thin circle. The eye reads a dark band with a light edge, moving, as a lens passing through the air. The Blur pulse (3.0 for a fraction of a second, decaying) and the contrast/saturation punch supply the "the air itself bent" whole-frame response for exactly the wave's travel time. **Nothing blocks the screen**: the densest point of the wave is two overlapping dark rings, 1 − (0.14 + 0.14) ≈ 0.74 transmitted (LIGHT-02).

### 6.7 FX-CATCH (K-01: real 14.05 = τ 13.35, hold 3)

| Row | τ (real) | Where | Layers (count, size) | Job |
|---|---|---|---|---|
| CATCH_PALM | 13.35 (14.05) | `palm_L`, fit | `forceDark` 1 (2.0), `forceEdge` 1 (1.8) | on the catch frame, a dark ring frozen at its birth size at the palm through the hold. The palm is the source, and the ring is behind and around it, never over it (QA-CAM-10: nothing occludes the palm; ZOffset 0 and the ring's interior is empty) |
| CATCH_RING | 13.3667 (14.1167) | `palm_L` captured at 13.35, facing the opponent's `Torso` (`aimAt`) | `forceDark` 1 (9), `forceEdge` 1 (8), `ringFadeAbove` 0.6 | **the dark ring bursts outward from the palm** on the first frame after the hold: 9 studs, in the plane between them, fading above 0.6·H |
| CATCH_FLOOR | 13.3667 (14.1167) | floor under the pair, H (0.2, 0.05, 16.0) | `dustFront` 10 (2.0), `floorRipple` 1 (8) | dust lifting off the floor: the Force pushed down as well as out |
| CATCH_FLASH | real 14.05 | screen | `flashCatch` (§7.1) | the **dark pulse**: two frames at transparency 0.80 / 0.86 in 20, 6, 8 |
| CATCH_PULSE | real 14.05 → held to 14.10 → 0 by 14.40 | screen | `pulseCatch` | contrast +0.12, saturation −0.15, brightness −0.04, Blur 2.5 |
| CATCH_DROP (strobes) | real 14.06–14.20 | E5, E6 | gain 0.2 | the lamps beside the clash dim |

During the 3-frame hold, everything of ours stays still: TimeScale 0.05, τ frozen, so the palm ring holds its first-frame size, the aura hangs and the blade light holds. Only the dark frame and the pulse move (on real t). On release the ring opens, the floor dust rises and the lamps come back: contact, freeze, release.

### 6.8 FX-HOLD (real 14.10–14.65 = τ 13.35–13.90)

| Row | Where | Layers | Job |
|---|---|---|---|
| HOLD_RINGS | `palm_L`, aimed at the opponent's `Torso` | `holdRing` 5/τs: rings 1.2 → 2.2 wide, flying toward the opponent at 5–7 studs/s, 0.88 transparent | a slow line of dark rings between palm and body: the grip made visible, with no beam and no glow (Disorder "hand gesture to threat", receipt R10b) |
| HOLD_BODY | the opponent's `Torso`, Box 2 × 1.6 × 1.2 × the opponent's scale | `holdShimmer` 5/τs (dark, 0.90), `holdWisp` 12/τs (`smoke_b`, 0.90, 0.35–0.45 s); box top at +0.8 so nothing is born at the head | the strain shimmer: dark broken smoke flickering off the suspended body, tight to it |

Both are dark, low-alpha and on the body only as darkness, never red. The opponent's micro-tremor is C3's (≤ 2°, ⟂C3). These rows end at the flick.

### 6.9 FX-THROW and the landing (throw real 14.65 = τ 13.90; K-06 real 15.00 = τ 14.25)

| Row | τ | Layers | Job |
|---|---|---|---|
| THROW_PALM | 13.90 | `forceDark` 1 (2.4), `forceEdge` 1 (2.0) at `palm_L` | the flick's ring |
| THROW_AIR | 13.90–14.25 | `windBody` 30/τs on the opponent's root, velocity-aligned, speed-gated 6–24 | the body tearing through the air left → right (screen direction holds: streaks trail toward screen left) |
| THROW_PULSE | real 14.65 | `pulseThrow`: contrast +0.05, saturation −0.04, Blur 1.5, 0.18 s | the FOV punch's partner (C1 owns the punch) |
| LAND | 14.25 at contact K-06, fit | `dustFront` 10 (2.2), `floorRipple` 1 (5), `grit` 8, `sparksDisc` 4 | the back and hip hitting the deck: low dust front, flakes, four orange sparks off the plate |
| SKID | 14.25–14.60 at the root on the floor | `dustPuff` 16/τs, `sparks` 6/τs, dir (0, 0.4, −0.92) | the declared 1.0 skid along +z (K-06): dust and a few sparks thrown back toward Vader |

### 6.10 FX-STROKE (K-05 = DamageAt: real 19.30 = τ 18.55, hold 4)

The single brightest moment of the cut, and the only warm one. It is held to the no-gore rule: the light and sparks are orange-yellow, they leave off the guard, the chest plate and the floor, and nothing red touches the body.

| Row | τ (real) | Where | Layers (count, size) | Job |
|---|---|---|---|---|
| STROKE_A | 18.55 (19.30) | contact K-05, `behind` 0.6, fit | `strokeFlare` 1 (1.2: `orb`, 255, 196, 120, 0.08 s), `strokeRing` 1 (4: `ring_sharp`, 255, 196, 140, 0.20 s), `sparks` 34 along d₅, `embers` 10 | the stroke's flash on the guard and chest, a fast warm ring, and a fan of sparks thrown along the stroke direction |
| STROKE_SMOKE | 18.5667 (19.3833) | contact K-05 captured at 18.55 | `scorchSmoke` 6 (1.3), rising | dark grey smoke lifting off the contact: residue |
| STROKE_FLOOR | 18.60 (19.4167) | `bladeTip` projected to the floor, only if the tip is ≤ 0.4 above it (⟂C2: the blade ends low, tip near the floor) | `sparksDisc` 14, `embers` 6 | the follow-through grazing the deck: a flat fan of sparks off the floor |
| LIGHT_STROKE | 18.55 | K-05 | FX `impact` light: 255, 150, 90, range 14, 2.0 held 4/60 τ, then (1 − u)² over 0.35 | the hall lit warm for a beat, from the contact |
| FLASH_STROKE | real 19.30 | screen | `flashStroke` (§7.1) | warm-red frames, 0.80 / 0.86 |

**d₅** (the spark direction) is the blade's velocity at the contact frame projected away from the opponent's head: `C.Velocity("vader:bladeMid", 18.55 − 1/60).Unit`, falling back to (0, −0.7, 0.7) (down and forward, away from both faces; ⟂C2/C7). The sparks fan in a 30° cone along it with gravity −40. They travel past the opponent's guard toward the floor, never up into his face (VFX-20). With `behind` 0.6 the flare sits behind the contact from the lens, so the blade-on-guard silhouette is the first read and the glow the second (323 R-53). During the 4-frame hold the stack is frozen at birth: a 1.2-stud warm bloom at the blade on the guard, the ring at 12 % of its size, sparks just leaving. On release it all blows out in 0.2–0.3 s, the floor sparks follow, and the smoke rises. QA-VFX-07 is met by construction: every particle in the stack has a hue of 23–43°, the flare 33.8°, the light 21.8°.

### 6.11 FX-DEACTIVATE and FX-FINAL (S12)

- **Deactivation** (real 22.80–22.95): the blade retracts with C2's track (§2.3). The blade light follows `on^1.5`. RETRACT drops four red motes from the emitter at 22.95. The aura rates fall to 0 over the same 0.15 s (§3.2). The rim fades out by 22.95. Then only the strobes, the spill and the residue remain.
- **FINAL_MOTES** (Low: drop; τ 19.3833–23.7833 = real 20.20–24.60): dust motes in a 14 × 7 × 14 box around VS, rate 6, life 3–4, grey 150, 132, 132, LightInfluence 1, emission 0. They exist only when a strobe or the blade lights them: in each strobe pulse a few dozen specks flare red in the air around him, then vanish. After 23.60 nothing lights them, so they vanish with everything else.
- **The last image** is the last strobe at 23.60 (E6/E7 outlining him), the cold pool around the fallen opponent fading 23.60 → 24.30, residual feet mist, and black. The cover starts at 24.30 (C1/C7).

## 7. Flashes, post pulses and FOV punches

### 7.1 The two latched frames (real t; QA-VFX-02)

| Frame | Real frames | Colour, transparency | ColorCorrection on those frames | ReducedFlashes / `HitFlash == false` |
|---|---|---|---|---|
| CATCH 14.05: the **dark** pulse | 843 / 844 | 20, 6, 8 at 0.80 / 0.86 | Brightness −0.04 / −0.02 | skipped (it is a darkening; `CATCH_PULSE` at half strength carries the beat) |
| STROKE 19.30: the warm-red flash | 1158 / 1159 | 255, 120, 72 at 0.80 / 0.86 | Brightness +0.03 / +0.015, Tint 255, 226, 214 | no frame; vignette pulse 52, 20, 16 at α 0.75, decay e^(−(t − 19.30)/0.08) |

Each frame latches as in 323: the first rendered frame with t ≥ its time shows it, a rewind below re-arms it, and only frames 0 and +1 from the latch draw (the list form of the latch, Battle Beast ⟂C7). Both are ≥ 0.75 transparent. Neither is white: the brightest is 255, 120, 72 at 80 % transparency over a dark frame. The stroke is the only bright frame of the cut. The catch is darker, not brighter, because the Force in this film language takes light away. The checklist's LIGHT-01 "+0.25–0.4 brightness" is overruled by the brief's transparency floor and the dark-Force rule (conflict 5).

### 7.2 Post pulses (ColorCorrection plus Blur; real t; the Force's "distortion")

A pulse adds to the grade. It rises linearly over `attack`, then falls as (1 − u)² over the rest of `dur`. `pulseCatch` holds its peak until 14.10 (the end of the real hold) and only then decays.

| Pulse | At | Contrast | Saturation | Brightness | Blur Size | Attack / dur |
|---|---|---|---|---|---|---|
| `pulsePin` | 10.55 | +0.06 | −0.08 | −0.02 | 1.5 | 0.03 / 0.22 |
| `pulsePush` | 11.80 | +0.10 | −0.12 | −0.03 | 3.0 | 0.04 / 0.30 |
| `pulseCatch` | 14.05 (hold to 14.10) | +0.12 | −0.15 | −0.04 | 2.5 | 0 / 0.30 after the hold |
| `pulseThrow` | 14.65 | +0.05 | −0.04 | 0 | 1.5 | 0.02 / 0.18 |

Only one pulse is ever active at a time (the nearest pair is 14.05 and 14.65, 0.6 s apart). Blur is ≤ 3.0 and lasts at most 0.30 s: a heave of the air, not a smear. ReducedFlashes halves the CC terms and drops Blur. Low halves Blur. `CameraShake == false` leaves pulses unchanged (they are not motion).

### 7.3 FOV punches (owned by C1; FX's timing intent)

C1 owns the camera (⟂C1). FX asks only that the punches share their frames with the pulses and flashes: S09 throw at **14.65** (a push-out with `pulseThrow`), S11 stroke at **19.30** (a punch-in with `FLASH_STROKE` and `LIGHT_STROKE`). No FOV punch at 14.05: the clash frame is held still, and the dark pulse and the frozen ring do the work.

## 8. Readability audit

**Method (323 §7, kept):** frame height at the effect is H = 2·d·tan(FOV/2), with d and FOV from C1's nominal lenses (⟂C1). With `fit = true`, FX recomputes H from the live camera at the burst and scales the row down: flare ≤ 0.45·H, opaque ring ≤ 0.55·H, dust ≤ 0.35·H. A C1 change can only shrink an effect (VFX-21). Rings that must pass 0.6·H carry `ringFadeAbove`. The Force wave is a declared exception: it is a distortion field that passes through the frame, not an impact burst, and every layer of it is ≥ 0.86 transparent.

| Moment | Shot | d | FOV | H | Peak elements (share of H) | What stays readable |
|---|---|---|---|---|---|---|
| Panel deaths 1.10–2.70 | S01 | 4–30 | ~50° | 3.7–28 | sparks ≤ 0.22 long; puffs ≤ 1.4 | the defenders' silhouettes; sparks die above their heads |
| Ignition 4.30 | S02 | ~22 | ~32° | 12.6 | flare 0.9 (7 %); blade 2.8 (22 %) | the blade line at the centre third (QA-CAM-11) |
| Mask 5.60 | S03 | ~4 | ~40° | 2.9 | halo capped at 0.35 (12 %); haze behind the mask | the helmet's shape, never covered by haze (no particle born in front of the helmet or within 0.6·sV of its centre) |
| D3 + K-02 7.90–8.05 | S04 | 6–20 | ~40° | 4.4–14.6 | deflect flare 1.0 (7 % far); crate sparks 16 near the lens, cone up and away from T2 | T2 dropping behind C2; the bolt's return line |
| D4/D5 9.15–9.55 | S05 | ~5 | ~50° | 4.7 | flare 0.9 (19 %); sparks ≤ 1.2 travel | the wrist-led blade moves; sparks leave along outDir away from the helmet |
| Pin 10.55 | S06 | ~6 | ~45° | 5.0 | ceiling ripple 6 flat (seen as an ellipse, ≥ 0.86 transparent); dust 1.2–2.0 | T3's silhouette against the ceiling; the dent |
| Push 11.80–12.10 | S07 | 6–12 | ~55° | 6.2–12.5 | wave rings 3 → 9 (to 145 % of H at 0.86–0.93, declared); floor fronts ≤ 2.2 | T4/T5 thrown along +z; the far charge |
| Catch 14.05 | S08 | ~4.5 | ~40° | 3.3 | palm ring fitted to ≤ 1.8 (55 %, hollow, behind the palm); ring after the hold 9 → fades above 2.0 (0.6·H) | **the clash frame**: palm, helmet, blade diagonal, the opponent's torso; nothing over the palm |
| Landing 15.00 | S09 | ~10 | ~50° | 9.3 | front fitted to ≤ 3.3; ripple 5 flat | the body on the deck |
| Stroke 19.30 | S11 | ~7 | ~45° | 5.8 | flare 1.2 (21 %); ring fitted to ≤ 3.2 (55 %); sparks along d₅ | the blade on the guard, both full bodies; sparks away from both faces |
| Final 23.60 | S12 | ~14 | ~45° | 11.6 | motes 0.12; residual mist ≤ 4.2 at the feet | the silhouette in the last strobe |

**Faces, hands and the hand-to-target line (VFX-20).** No layer is emitted in front of Vader's helmet or within 0.6·sV of its centre, nor within 0.6 × the opponent's scale of the opponent's head centre. The aura is born on the cape side and below the shoulders. The hold rings fly toward the opponent's torso, never the head. The stroke sparks go along d₅, down and forward. The palm rings are hollow (`ring_soft` and `ring_sharp` have empty centres), so the palm itself is never covered. Every contact reads with effects off (QA-VIS's effects-off pass; VFX-38).

**The dark scene.** The aura and Force layers are dark by design. Their failure mode is not hiding the action but vanishing. ⟂C8 checks each Force beat in the effects-on stills for a visible luminance change of ≥ 3 code values around the ring at its peak frame against the effects-off still. A ring that cannot be seen at all on the S07 still gets its edge layer's transparency lowered by 0.03 at a time (floor 0.86), never brightened in colour.

## 9. Budgets and performance

Live particles ≈ Σ burst counts still alive + Σ rate × mean life (in τ; the slow window does not inflate this, by §1.4 rule 2).

| Window (real) | Live particles (est.) | Lights | Main contributors |
|---|---|---|---|
| 0.30–2.70 S01 | ≈ 115 | 5–6 | seeds 84, hall/fog streams ~20, panel bursts 8–10, feet mist 10, shadow 5 |
| 4.30–6.40 reveal | ≈ 150 | 6 | hall/fog ~70, seeds residue ~40, aura 45, ignition 9 |
| 6.45–10.20 fire | ≈ 200 (peak ≈ 250 at 7.90–8.10) | 7 | hall/fog 100, seeds residue ≤ 30, aura 53, muzzles ~6, D3 13, K-02 31, steps 6 |
| 10.30–12.30 pin and push | **≈ 265** | 5–6 | hall/fog 100, aura at peak 75, pin ceiling 27, push 52, walls 34, holds 6 |
| 12.85–14.65 slow, catch, hold | ≈ 210 | 5 | hall/fog 100, aura peak 75, catch 15, hold 10, take-off 4 |
| 15.00–15.35 landing | ≈ 200 | 5 | hall/fog 100, aura 53, land 23, skid 8 |
| 19.30–19.70 stroke | ≈ 245 | 6 | hall/fog 100, aura 53, stroke 46, smoke 6, floor 20 |
| 20.20–24.60 final | ≈ 175 → 110 | 6 → 3 | hall/fog 100, motes 21, aura residue |

The peak, ≈ 265, is under half of the brief's 600. Low gives ≈ 120. Beams: 3 for the blade + 12 for the bolt pool = 15 (Beams are not particles, but each costs a draw: the pool is capped at 6). Props: ≤ 8 scorch marks + 3 dents. Carriers: about 70 small anchored Parts, created disabled at `new()` like 323's.

Frame-rate independence (QA-VFX-03; 30/60/144 Hz and irregular within 10 %):

- bursts count per τ crossing;
- streams use engine-timed Rate with analytic inputs;
- the blade, the bolts and the FX lights are pure functions of τ;
- the strobes, panels, spill, rim, grade, frames and pulses are pure functions of t (the proximity law reads `C.Tau(t)` analytically);
- TimeScale is `C.Rate(t)`.

FX's share of the director budget is ≤ 0.25 ms average: the blade and bolt Beams are ≤ 9 attachment writes per frame, the strobes 8 colour writes plus 3 light writes (written only when the value changes by > 0.01). That stays "unprofiled" until G1 captures it (CLEANUP-15).

## 10. What C7 must add to the engine (`VaderFX324` from `SpiderFX323U`; `VaderStage324` from `VaderStage120` + `SpiderStage323`)

1. **Delete** webs, splats, cocoon, the cab-corner wrap, the `SpiderWebs316` require, the R-47 ribbons and the `smear` layer, and the train paths (headwind, `rateFrom.actor == "train"`). `space = "hall"`: F = H constant (as Battle Beast's `arena`).
2. **Kind `blade`** (§2.2): three Beams from `emitter` along the hilt's −Z, length = 2.8·sV·`C.Blade(τ).on` (⟂C2 track), `over` per layer, the hum, the width fit, the end-on orb, the blade light slot with the ignition overshoot. `VaderQA324FX = false` hides it.
3. **Kind `bolts`** (§6.2): a pool of six two-Beam rigs driven by `C.Bolt(id, τ)` (⟂C3/C7 on the composer); muzzle, deflect and impact bursts generated from the bolt table, with `outDir` as `dir`; props on impact.
4. **Kind `prop`**: clone `DarthVader189Assets.C189_DarthVader_Scorch` / `_WallDent` from `Vader324Assets` (C7 copies them in) at a captured contact, oriented to `normal`, shown from `at` (hidden before; rewind hides it), removed with the FX folder.
5. **Kind `pulse`** (§7.2): adds to `VaderGrade324` and sets `VaderBlur324.Size` on real t; one active at a time; the tier rules.
6. **Kind `screen`** as a list with per-row latches (Battle Beast ⟂C7 generalisation); `reduced.skip` for the dark frame.
7. **Where fields**: `ground = h` (project to the floor at y h), `off` (in the witness part's space × the actor scale), `aimAt` (orient the carrier's −Z to another witness), `pts` (a list of H points for one burst), `maxAbove` (skip the burst if the witness is higher than this above the floor), `captureAt`; row fields `box` + `boxScale` (box scaled by sV or the target scale), `seed`, `ringFadeAbove` (implemented, as Battle Beast §8-6), `dir = "<contact id>"` + `dirFallback`, `gen` (generated rows from C2's K-07 plants and C3's bolt table).
8. **Lights**: three FX slots (`blade`, `bolt`, `impact`), each one PointLight, larger-wins inside a slot; the rim as the director's actor light with the real-t envelope; **all brightness ≤ 2**; a light at 0 is disabled.
9. **TimeScale** = `C.Rate(t)`, 0.05 inside holds; streams multiply `Rate` by TimeScale if G1 shows emission does not slow.
10. **Stage (`VaderStage324`)**: the v120 builder with the five light changes of §4.1; `stage:Update(t, τ)` drives panels (§4.2), strobes and pool (§4.3–4.4), spill (§4.5), beacon; `stage:Lamps()` handles for QA; the Lighting/Atmosphere/Sky/Bloom/Blur/Grade of §5 created and restored; `GlobalShadows` added to `SAVED`; `Technology` and `LightingStyle` logged at G1, never written.
11. **Tables** `FIT` (flare: `deflectFlare`, `strokeFlare`, `igniteFlare`; ring: `forceDark`, `forceEdge`, `strokeRing`, `floorRipple`; dust: `dustFront`, `dustPuff`), `MIN1` (§5.5), `REDUCED_ADD` (flare layers +0.2, ring layers +0.15) key on this chapter's layer names. `LOW_DROP` is empty: drops are `lowTier = "drop"` rows.
12. **Witnesses** used by FX, defined by C2/C3 with these names: Vader `emitter`, `bladeTip`, `palm_L`, `Torso`, `head`, `sole_L`, `sole_R`, `HumanoidRootPart`; the opponent `Torso`, `HumanoidRootPart`, `head`; T1–T5 `muzzle`, `Torso`; contacts `D1`–`D5`, `K-02`, `K-03`, `K-04a`, `K-04b`, `K-05`, `K-06`.
13. **QA gate**: `VaderQA324FX = false` (Studio only) turns particles, Beams, the FX lights and pulses off. The blade stays as a plain core only, so the effects-off pass still shows where the blade is. Props snap to their final state.

## 11. Complete data

Every block below parses (`stylua --check` reports formatting differences only, no syntax errors). `check.py` (receipt R15) confirms that every preset's layers exist, every row's layer counts belong to its preset, only the 13 texture keys of §1.3 occur, and every colour passes the QA-VFX-07 hue rule. Times in `fx` are τ unless a row says `clock = "t"`. `strobes`, `light` and `grade` are real t. Fields marked (ext) are proposals to C7 (§10).

### 11.1 `LAYERS` and `PRESETS`

```lua
-- ===== VaderFX324.LAYERS / PRESETS (C4). One layer = one emitter, beam, light, screen frame or post pulse template.
-- tex = key of T = merge(VFXTextures181, VFXTextures165) (no key collides). size = {{u, studs}} at row scale 1.
-- col = {{u, r, g, b}}; transp = {{u, value}}. space T = locked to the carrier, W = world-space particles.
-- face sets EmissionDirection on the carrier's own axes; without face, dir (H) aims the attachment (Front).
-- timeScaled defaults true (TimeScale = C.Rate(t), 0.05 inside holds); stream rates are authored per tau-second.
-- Beam layers: width in studs x sV at the hilt, taper = Width1 / Width0, over = studs the layer runs past the tip.
local LAYERS = {
	-- FX-BLADE (kind "blade": three FaceCamera Beams from the emitter along the blade axis, plus the end-on disc)
	bladeCore = { beam = true, tex = "VFX_trail_soft", width = 0.10, taper = 0.85, over = 0, col = { 255, 200, 195 },
		transp = { { 0, 0.04 }, { 0.94, 0.04 }, { 1, 0.6 } }, emission = 1, influence = 0, brightness = 1.4, segments = 12 },
	bladeGlow = { beam = true, tex = "VFX_trail_soft", width = 0.36, taper = 0.85, over = 0.10, col = { 255, 40, 34 },
		transp = { { 0, 0.30 }, { 0.90, 0.32 }, { 1, 1 } }, emission = 1, influence = 0, brightness = 1.0, segments = 12 },
	bladeHalo = { beam = true, tex = "VFX_trail_soft", width = 0.86, taper = 0.80, over = 0.18, col = { 196, 18, 16 },
		transp = { { 0, 0.80 }, { 0.85, 0.82 }, { 1, 1 } }, emission = 0.6, influence = 0, brightness = 1.0, segments = 12 },
	bladeEndOn = { tex = "orb", space = "T", life = { 30, 30 }, speed = { 0, 0 }, orient = "FacingCamera", size = { { 0, 1 }, { 1, 1 } },
		col = { { 0, 255, 60, 50 } }, transp = { { 0, 1 }, { 1, 1 } }, emission = 0.8, influence = 0, timeScaled = false },
	-- FX-IGNITE and FX-DEACTIVATE
	igniteFlare = { tex = "orb", space = "T", life = { 0.12, 0.12 }, speed = { 0, 0 }, orient = "FacingCamera",
		size = { { 0, 0.3 }, { 0.3, 1 }, { 1, 0.6 } }, col = { { 0, 255, 110, 96 } }, transp = { { 0, 0.30 }, { 1, 1 } }, emission = 0.8, influence = 0 },
	igniteMotes = { tex = "VFX_spark_dot", space = "W", life = { 0.25, 0.40 }, speed = { 3, 6 }, spread = { 60, 60 }, drag = 4,
		orient = "FacingCamera", size = { { 0, 0.12 }, { 1, 0.06 } }, col = { { 0, 255, 150, 130 }, { 1, 255, 90, 70 } },
		transp = { { 0, 0.2 }, { 1, 1 } }, emission = 0.6, influence = 0 },
	retractMotes = { tex = "VFX_spark_dot", space = "W", life = { 0.20, 0.30 }, speed = { 1, 3 }, spread = { 40, 40 }, drag = 4,
		orient = "FacingCamera", size = { { 0, 0.10 }, { 1, 0.04 } }, col = { { 0, 255, 120, 100 } },
		transp = { { 0, 0.3 }, { 1, 1 } }, emission = 0.5, influence = 0 },
	-- FX-AURA-HAZE (body-space streams; world-space particles shed behind him as he walks)
	auraBody = { tex = "VFX_smoke_puff", space = "W", life = { 1.6, 2.4 }, speed = { 0.4, 0.9 }, spread = { 70, 70 }, drag = 0.6,
		rot = { 0, 360 }, rotSpeed = { -12, 12 }, size = { { 0, 1.2 }, { 1, 2.8 } }, col = { { 0, 72, 62, 66 } },
		transp = { { 0, 1 }, { 0.25, 0.84 }, { 0.7, 0.88 }, { 1, 1 } }, emission = 0, influence = 1, accel = { 0, 0.35, 0 } },
	auraShadow = { tex = "VFX_smoke_puff", space = "W", life = { 1.4, 2.0 }, speed = { 0.3, 0.7 }, spread = { 60, 60 }, drag = 0.6,
		rot = { 0, 360 }, rotSpeed = { -10, 10 }, size = { { 0, 1.0 }, { 1, 2.4 } }, col = { { 0, 6, 5, 7 } },
		transp = { { 0, 1 }, { 0.25, 0.86 }, { 0.7, 0.90 }, { 1, 1 } }, emission = 0, influence = 0, accel = { 0, 0.30, 0 } },
	auraFeet = { tex = "VFX_smoke_puff", space = "W", life = { 2.2, 3.0 }, speed = { 0.2, 0.6 }, shape = { "Box", "Outward", "Volume" },
		face = "Top", drag = 0.8, rot = { 0, 360 }, rotSpeed = { -6, 6 }, size = { { 0, 2.0 }, { 1, 4.2 } }, col = { { 0, 64, 58, 62 } },
		transp = { { 0, 1 }, { 0.2, 0.84 }, { 0.75, 0.90 }, { 1, 1 } }, emission = 0, influence = 1, accel = { 0, 0.12, 0 } },
	auraWisp = { tex = "wisp", space = "W", life = { 1.2, 1.6 }, speed = { 0.5, 1.0 }, spread = { 40, 40 }, drag = 0.8,
		rot = { 0, 360 }, rotSpeed = { -20, 20 }, size = { { 0, 1.0 }, { 1, 1.8 } }, col = { { 0, 90, 70, 74 } },
		transp = { { 0, 1 }, { 0.3, 0.80 }, { 0.7, 0.86 }, { 1, 1 } }, emission = 0, influence = 1, accel = { 0, 0.5, 0 } },
	auraStep = { tex = "VFX_smoke_puff", space = "W", life = { 0.6, 0.9 }, speed = { 3, 5 }, shape = { "Disc", "Outward", "Surface" },
		face = "Top", drag = 3, rot = { 0, 360 }, size = { { 0, 1.6 }, { 1, 3.0 } }, col = { { 0, 64, 58, 62 } },
		transp = { { 0, 0.86 }, { 1, 1 } }, emission = 0, influence = 1 },
	-- hall air (environment; replaces the v120 hall emitters at 20/s and 16/s)
	hallHaze = { tex = "VFX_smoke_puff", space = "W", life = { 7, 10 }, speed = { 0.1, 0.4 }, spread = { 180, 40 },
		rot = { 0, 360 }, rotSpeed = { -6, 6 }, size = { { 0, 4 }, { 1, 8 } }, col = { { 0, 84, 80, 88 } },
		transp = { { 0, 1 }, { 0.35, 0.955 }, { 0.7, 0.965 }, { 1, 1 } }, emission = 0, influence = 1, accel = { 0, 0.04, 0 } },
	vaderFog = { tex = "VFX_smoke_puff", space = "W", life = { 8, 12 }, speed = { 0.1, 0.35 }, spread = { 180, 180 },
		rot = { 0, 360 }, rotSpeed = { -4, 4 }, size = { { 0, 6 }, { 1, 12 } }, col = { { 0, 96, 90, 96 } },
		transp = { { 0, 1 }, { 0.3, 0.93 }, { 0.7, 0.945 }, { 1, 1 } }, emission = 0, influence = 1, accel = { 0, 0.03, 0 } },
	hallHazeSeed = { tex = "VFX_smoke_puff", space = "W", life = { 6, 9 }, speed = { 0.1, 0.4 }, spread = { 180, 40 },
		rot = { 0, 360 }, rotSpeed = { -6, 6 }, size = { { 0, 6 }, { 1, 8 } }, col = { { 0, 84, 80, 88 } },
		transp = { { 0, 0.955 }, { 0.7, 0.965 }, { 1, 1 } }, emission = 0, influence = 1, accel = { 0, 0.04, 0 } },
	vaderFogSeed = { tex = "VFX_smoke_puff", space = "W", life = { 7, 10 }, speed = { 0.1, 0.35 }, spread = { 180, 180 },
		rot = { 0, 360 }, rotSpeed = { -4, 4 }, size = { { 0, 9 }, { 1, 12 } }, col = { { 0, 96, 90, 96 } },
		transp = { { 0, 0.93 }, { 0.7, 0.945 }, { 1, 1 } }, emission = 0, influence = 1, accel = { 0, 0.03, 0 } },
	finalMotes = { tex = "VFX_spark_dot", space = "W", life = { 3, 4 }, speed = { 0.1, 0.3 }, spread = { 180, 180 },
		orient = "FacingCamera", size = { { 0, 0 }, { 0.2, 0.12 }, { 0.8, 0.12 }, { 1, 0 } }, col = { { 0, 150, 132, 132 } },
		transp = { { 0, 1 }, { 0.3, 0.40 }, { 0.7, 0.45 }, { 1, 1 } }, emission = 0, influence = 1 },
	-- panels dying
	panelSpark = { tex = "VFX_spark_streak", space = "W", life = { 0.30, 0.50 }, speed = { 6, 14 }, spread = { 50, 50 }, face = "Bottom",
		drag = 2, orient = "VelocityParallel", size = { { 0, 0.22 }, { 1, 0.05 } }, squash = -1.5,
		col = { { 0, 255, 226, 150 }, { 1, 255, 160, 64 } }, transp = { { 0, 0 }, { 1, 1 } }, emission = 0.6, influence = 0, accel = { 0, -40, 0 } },
	panelPuff = { tex = "VFX_smoke_puff", space = "W", life = { 0.8, 1.2 }, speed = { 0.5, 1.5 }, spread = { 60, 60 }, face = "Bottom",
		rot = { 0, 360 }, size = { { 0, 0.6 }, { 1, 1.4 } }, col = { { 0, 52, 50, 54 } }, transp = { { 0, 0.6 }, { 1, 1 } },
		emission = 0, influence = 1 },
	-- bolts (kind "bolts": two FaceCamera Beams per live bolt, tail -> head; pool of 6)
	boltCore = { beam = true, tex = "VFX_trail_soft", width = 0.07, tail = 0.4, length = 2.4, col = { 255, 168, 120 },
		transp = { { 0, 0.6 }, { 0.8, 0.05 }, { 1, 0.05 } }, emission = 1, influence = 0, brightness = 1.3, segments = 2 },
	boltGlow = { beam = true, tex = "VFX_trail_soft", width = 0.24, tail = 0.4, length = 2.4, col = { 255, 78, 40 },
		transp = { { 0, 0.85 }, { 0.8, 0.35 }, { 1, 0.35 } }, emission = 1, influence = 0, brightness = 1.0, segments = 2 },
	muzzleFlare = { tex = "VFX_flare", space = "T", life = { 0.05, 0.06 }, speed = { 0, 0 }, rot = { 0, 360 }, orient = "FacingCamera",
		size = { { 0, 0.5 }, { 0.3, 1 }, { 1, 0.7 } }, col = { { 0, 255, 170, 110 } }, transp = { { 0, 0.30 }, { 1, 1 } },
		emission = 0.7, influence = 0, zoffset = 0.2 },
	muzzleSmoke = { tex = "VFX_smoke_puff", space = "W", life = { 0.4, 0.6 }, speed = { 1, 2 }, spread = { 20, 20 }, rot = { 0, 360 },
		size = { { 0, 0.3 }, { 1, 0.9 } }, col = { { 0, 70, 66, 68 } }, transp = { { 0, 0.7 }, { 1, 1 } }, emission = 0, influence = 1 },
	-- deflections and impacts
	deflectFlare = { tex = "orb", space = "T", life = { 0.07, 0.07 }, speed = { 0, 0 }, orient = "FacingCamera",
		size = { { 0, 0.5 }, { 0.25, 1 }, { 1, 0.7 } }, col = { { 0, 255, 96, 80 } }, transp = { { 0, 0.25 }, { 1, 1 } },
		emission = 0.8, influence = 0, zoffset = -0.3 },
	sparks = { tex = "VFX_spark_streak", space = "T", life = { 0.14, 0.28 }, speed = { 18, 40 }, spread = { 30, 30 }, drag = 5,
		orient = "VelocityParallel", size = { { 0, 0.32 }, { 1, 0.06 } }, squash = -2,
		col = { { 0, 255, 226, 150 }, { 0.6, 255, 160, 64 }, { 1, 214, 110, 40 } }, transp = { { 0, 0 }, { 1, 1 } },
		emission = 0.6, influence = 0, accel = { 0, -40, 0 } },
	sparksDisc = { tex = "VFX_spark_streak", space = "T", life = { 0.16, 0.30 }, speed = { 14, 30 }, shape = { "Disc", "Outward", "Surface" },
		face = "Top", drag = 5, orient = "VelocityParallel", size = { { 0, 0.30 }, { 1, 0.06 } }, squash = -2,
		col = { { 0, 255, 226, 150 }, { 0.6, 255, 160, 64 }, { 1, 214, 110, 40 } }, transp = { { 0, 0 }, { 1, 1 } },
		emission = 0.6, influence = 0, accel = { 0, -30, 0 } },
	glint = { tex = "VFX_flare", space = "T", life = { 0.06, 0.06 }, speed = { 0, 0 }, rot = { 0, 360 }, orient = "FacingCamera",
		size = { { 0, 0.6 }, { 1, 0.8 } }, col = { { 0, 255, 196, 120 } }, transp = { { 0, 0.35 }, { 1, 1 } }, emission = 0.5, influence = 0, zoffset = -0.3 },
	scorchSmoke = { tex = "VFX_smoke_puff", space = "W", life = { 0.8, 1.4 }, speed = { 1, 3 }, spread = { 40, 40 }, drag = 2,
		rot = { 0, 360 }, rotSpeed = { -20, 20 }, size = { { 0, 0.6 }, { 1, 1.6 } }, col = { { 0, 58, 54, 56 } },
		transp = { { 0, 0.55 }, { 1, 1 } }, emission = 0, influence = 1, accel = { 0, 1.2, 0 } },
	embers = { tex = "VFX_spark_dot", space = "W", life = { 0.6, 1.0 }, speed = { 2, 6 }, spread = { 45, 45 }, drag = 1,
		orient = "FacingCamera", size = { { 0, 0.14 }, { 1, 0.08 } }, col = { { 0, 255, 176, 90 }, { 1, 196, 100, 40 } },
		transp = { { 0, 0.1 }, { 0.7, 0.3 }, { 1, 1 } }, emission = 0.5, influence = 0, accel = { 0, -18, 0 } },
	-- Force (dark and low alpha: a dark body ring plus a faint lit edge, never bright)
	forceDark = { tex = "ring_soft", space = "T", life = { 0.40, 0.46 }, speed = { 0, 0 }, rot = { 0, 360 }, orient = "FacingCamera",
		size = { { 0, 0.15 }, { 0.3, 0.6 }, { 1, 1 } }, col = { { 0, 30, 24, 28 } }, transp = { { 0, 0.86 }, { 0.6, 0.90 }, { 1, 1 } },
		emission = 0, influence = 1 },
	forceEdge = { tex = "ring_sharp", space = "T", life = { 0.30, 0.34 }, speed = { 0, 0 }, rot = { 0, 360 }, orient = "FacingCamera",
		size = { { 0, 0.12 }, { 0.3, 0.55 }, { 1, 1 } }, col = { { 0, 120, 98, 104 } }, transp = { { 0, 0.90 }, { 0.5, 0.93 }, { 1, 1 } },
		emission = 0.15, influence = 0.4 },
	forceWave = { tex = "ring_soft", space = "W", life = { 0.45, 0.45 }, speed = { 34, 46 }, spread = { 0, 0 }, rot = { 0, 360 },
		orient = "VelocityPerpendicular", size = { { 0, 3 }, { 1, 9 } }, col = { { 0, 30, 24, 28 } },
		transp = { { 0, 0.86 }, { 0.6, 0.90 }, { 1, 1 } }, emission = 0, influence = 1 },
	forceWaveEdge = { tex = "ring_sharp", space = "W", life = { 0.40, 0.40 }, speed = { 36, 44 }, spread = { 0, 0 }, rot = { 0, 360 },
		orient = "VelocityPerpendicular", size = { { 0, 2.6 }, { 1, 8 } }, col = { { 0, 120, 98, 104 } },
		transp = { { 0, 0.90 }, { 0.5, 0.93 }, { 1, 1 } }, emission = 0.15, influence = 0.4 },
	holdRing = { tex = "ring_soft", space = "W", life = { 0.50, 0.50 }, speed = { 5, 7 }, spread = { 0, 0 }, rot = { 0, 360 },
		orient = "VelocityPerpendicular", size = { { 0, 1.2 }, { 1, 2.2 } }, col = { { 0, 30, 24, 28 } },
		transp = { { 0, 1 }, { 0.2, 0.88 }, { 1, 1 } }, emission = 0, influence = 1 },
	holdShimmer = { tex = "ring_soft", space = "W", life = { 0.40, 0.50 }, speed = { 0.2, 0.4 }, rot = { 0, 360 }, orient = "FacingCamera",
		size = { { 0, 2.4 }, { 1, 3.6 } }, col = { { 0, 40, 32, 36 } }, transp = { { 0, 1 }, { 0.3, 0.90 }, { 1, 1 } },
		emission = 0, influence = 1 },
	holdWisp = { tex = "smoke_b", space = "W", life = { 0.35, 0.45 }, speed = { 0.5, 1.2 }, spread = { 180, 180 }, rot = { 0, 360 },
		size = { { 0, 0.6 }, { 1, 1.2 } }, col = { { 0, 36, 30, 34 } }, transp = { { 0, 1 }, { 0.3, 0.90 }, { 1, 1 } },
		emission = 0, influence = 1 },
	floorRipple = { tex = "VFX_shockwave_ring", space = "W", life = { 0.50, 0.55 }, speed = { 0.01, 0.01 }, face = "Top",
		orient = "VelocityPerpendicular", size = { { 0, 0.1 }, { 1, 1 } }, col = { { 0, 80, 70, 74 } },
		transp = { { 0, 0.88 }, { 1, 1 } }, emission = 0, influence = 1 },
	ceilRipple = { tex = "VFX_shockwave_ring", space = "W", life = { 0.40, 0.45 }, speed = { 0.01, 0.01 }, face = "Bottom",
		orient = "VelocityPerpendicular", size = { { 0, 0.1 }, { 1, 1 } }, col = { { 0, 80, 70, 74 } },
		transp = { { 0, 0.86 }, { 1, 1 } }, emission = 0, influence = 1 },
	ceilDust = { tex = "VFX_smoke_puff", space = "W", life = { 1.0, 1.6 }, speed = { 1, 3 }, spread = { 50, 50 }, face = "Bottom", drag = 1.5,
		rot = { 0, 360 }, rotSpeed = { -20, 20 }, size = { { 0, 0.8 }, { 1, 2.0 } }, col = { { 0, 74, 70, 72 } },
		transp = { { 0, 0.60 }, { 1, 1 } }, emission = 0, influence = 1, accel = { 0, -6, 0 } },
	grit = { tex = "VFX_spark_dot", space = "W", life = { 0.6, 0.9 }, speed = { 2, 5 }, spread = { 50, 50 }, orient = "FacingCamera",
		size = { { 0, 0.10 }, { 1, 0.08 } }, col = { { 0, 90, 86, 88 } }, transp = { { 0, 0.1 }, { 1, 1 } }, emission = 0, influence = 1,
		accel = { 0, -40, 0 } },
	dustFront = { tex = "VFX_smoke_flip4x4", flipbook = { "Grid4x4", "OneShot" }, space = "W", life = { 0.6, 1.0 }, speed = { 6, 12 },
		shape = { "Disc", "Outward", "Surface" }, face = "Top", drag = 3, rot = { 0, 360 }, size = { { 0, 0.35 }, { 1, 1 } },
		col = { { 0, 80, 76, 78 } }, transp = { { 0, 0.50 }, { 1, 1 } }, emission = 0, influence = 1, accel = { 0, 0.8, 0 } },
	dustPuff = { tex = "VFX_smoke_puff", space = "W", life = { 0.6, 1.0 }, speed = { 3, 7 }, spread = { 60, 60 }, drag = 4, rot = { 0, 360 },
		rotSpeed = { -30, 30 }, size = { { 0, 0.5 }, { 1, 1 } }, col = { { 0, 80, 76, 78 } }, transp = { { 0, 0.50 }, { 0.6, 0.70 }, { 1, 1 } },
		emission = 0, influence = 1, accel = { 0, 1, 0 } },
	airStreak = { tex = "VFX_wind_strip", space = "W", life = { 0.20, 0.30 }, speed = { 30, 45 }, spread = { 8, 8 }, orient = "VelocityParallel",
		size = { { 0, 1.6 }, { 1, 0.8 } }, squash = -3, col = { { 0, 90, 82, 86 } }, transp = { { 0, 1 }, { 0.2, 0.85 }, { 1, 1 } },
		emission = 0, influence = 0.8 },
	windBody = { tex = "VFX_wind_strip", space = "W", life = { 0.16, 0.26 }, speedOfV = { 0.6, 1 }, spread = { 24, 24 }, face = "Back",
		orient = "VelocityParallel", size = { { 0, 1.4 }, { 1, 0.7 } }, squash = -3, col = { { 0, 96, 88, 92 } },
		transp = { { 0, 1 }, { 0.2, 0.75 }, { 1, 1 } }, emission = 0, influence = 0.8 },
	-- the stroke (K-05): warm, never red on the body
	strokeFlare = { tex = "orb", space = "T", life = { 0.08, 0.08 }, speed = { 0, 0 }, orient = "FacingCamera",
		size = { { 0, 0.6 }, { 0.25, 1 }, { 1, 0.75 } }, col = { { 0, 255, 196, 120 } }, transp = { { 0, 0.25 }, { 1, 1 } },
		emission = 0.6, influence = 0, zoffset = -0.5 },
	strokeRing = { tex = "ring_sharp", space = "T", life = { 0.20, 0.22 }, speed = { 0, 0 }, rot = { 0, 360 }, orient = "FacingCamera",
		size = { { 0, 0.12 }, { 0.15, 0.45 }, { 0.4, 0.8 }, { 1, 1 } }, col = { { 0, 255, 196, 140 } },
		transp = { { 0, 0.45 }, { 0.5, 0.7 }, { 1, 1 } }, emission = 0.35, influence = 0 },
	-- lights (FX slots blade / bolt / impact; the rim is the director's actor light)
	lightBlade = { light = { slot = "blade", color = { 255, 40, 34 }, range = 12 }, base = 1.6, flicker = 0.12, hz = { 7.3, 9.1, 10.7 },
		ignitePeak = 2.0, igniteDecay = 0.25 },
	lightRim = { light = { slot = "rim", color = { 210, 30, 26 }, range = 7 }, base = 1.2, off = { 0.4, 1.6, 2.6 } },
	lightMuzzle = { light = { slot = "bolt", color = { 255, 110, 60 }, range = 8 }, peak = 1.4, hold = 1 / 60, decay = "quad", dur = 0.08 },
	lightBoltFollow = { light = { slot = "bolt", color = { 255, 90, 50 }, range = 6 }, base = 0.6 },
	lightDeflect = { light = { slot = "impact", color = { 255, 96, 64 }, range = 8 }, peak = 1.2, hold = 1 / 60, decay = "quad", dur = 0.12 },
	lightCrate = { light = { slot = "impact", color = { 255, 150, 90 }, range = 9 }, peak = 1.4, hold = 1 / 60, decay = "quad", dur = 0.16 },
	lightStroke = { light = { slot = "impact", color = { 255, 150, 90 }, range = 14 }, peak = 2.0, hold = 4 / 60, decay = "quad", dur = 0.35 },
	-- screen frames (real t, latched like 323) and post pulses (real t)
	flashCatch = { screen = { color = { 20, 6, 8 }, transp = { 0.80, 0.86 }, ccBrightness = { -0.04, -0.02 } }, reduced = { skip = true } },
	flashStroke = { screen = { color = { 255, 120, 72 }, transp = { 0.80, 0.86 }, ccBrightness = { 0.03, 0.015 }, ccTint = { 255, 226, 214 } },
		reduced = { vignetteColor = { 52, 20, 16 }, vignette = 0.75, decay = 0.08 } },
	pulsePin = { pulse = { contrast = 0.06, saturation = -0.08, brightness = -0.02, blur = 1.5 }, attack = 0.03, dur = 0.22 },
	pulsePush = { pulse = { contrast = 0.10, saturation = -0.12, brightness = -0.03, blur = 3.0 }, attack = 0.04, dur = 0.30 },
	pulseCatch = { pulse = { contrast = 0.12, saturation = -0.15, brightness = -0.04, blur = 2.5 }, attack = 0, holdTo = 14.10, dur = 0.30 },
	pulseThrow = { pulse = { contrast = 0.05, saturation = -0.04, brightness = 0, blur = 1.5 }, attack = 0.02, dur = 0.18 },
}
local PRESETS = {
	blade = { "bladeCore", "bladeGlow", "bladeHalo", "bladeEndOn", light = "lightBlade" },
	ignite = { "igniteFlare", "igniteMotes" }, retract = { "retractMotes" },
	auraBody = { "auraBody" }, auraShadow = { "auraShadow" }, auraFeet = { "auraFeet" }, auraWisp = { "auraWisp" }, auraStep = { "auraStep" },
	hallHaze = { "hallHaze" }, vaderFog = { "vaderFog" }, hallSeed = { "hallHazeSeed" }, fogSeed = { "vaderFogSeed" }, finalMotes = { "finalMotes" },
	panelDie = { "panelSpark", "panelPuff" },
	bolt = { "boltCore", "boltGlow" }, muzzle = { "muzzleFlare", "muzzleSmoke" },
	deflect = { "deflectFlare", "sparks" }, impactWall = { "sparks", "glint", "scorchSmoke", "embers" },
	impactCrate = { "sparks", "glint", "scorchSmoke", "embers", "dustPuff" },
	forceGesture = { "forceDark", "forceEdge" }, forceWave = { "forceWave", "forceWaveEdge" },
	pinLift = { "forceDark" }, pinCeil = { "ceilRipple", "ceilDust", "grit", "sparks" }, pinHold = { "holdShimmer", "grit" },
	pushAir = { "airStreak" }, pushFloor = { "dustFront", "floorRipple" }, wallHit = { "sparks", "dustPuff", "grit" },
	catchFloor = { "dustFront", "floorRipple" }, holdRings = { "holdRing" }, holdBody = { "holdShimmer", "holdWisp" },
	throwAir = { "windBody" }, land = { "dustFront", "floorRipple", "grit", "sparksDisc" }, skid = { "dustPuff", "sparks" },
	puff = { "dustPuff" }, stroke = { "strokeFlare", "strokeRing", "sparks", "embers" }, strokeFloor = { "sparksDisc", "embers" },
	smoke = { "scorchSmoke" },
	lightMuzzle = { "lightMuzzle" }, lightBoltFollow = { "lightBoltFollow" }, lightDeflect = { "lightDeflect" },
	lightCrate = { "lightCrate" }, lightStroke = { "lightStroke" }, lightRim = { "lightRim" },
	flashCatch = { "flashCatch" }, flashStroke = { "flashStroke" },
	pulsePin = { "pulsePin" }, pulsePush = { "pulsePush" }, pulseCatch = { "pulseCatch" }, pulseThrow = { "pulseThrow" },
}
```

### 11.2 `fx` rows

```lua
-- ===== VaderData324 child "fx" (C4). Times: tau (body clock) unless clock = "t" (real). Positions in H (space = "hall").
-- (ext) = proposals to C7 (section 8): kinds blade, bolts, pulse, prop; where.ground, where.off, boxScale, seed, captureAt,
-- planeNormal, aimAt, dir = "<contact>", lowTier on any row, gen (generated from another chapter's table).
-- Witness names (C2/C3 define them): vader emitter, bladeTip, palm_L, Torso, head, sole_L, sole_R; target Torso, HumanoidRootPart;
-- t1..t5 muzzle, Torso. Contacts: D1..D5, K-01..K-06 (C.ContactPoint).
local fx = {
	-- hall air (whole cut; seeded at new() so S01 opens in haze)
	{ id = "HALL_HAZE", kind = "stream", t0 = 0, t1 = 24.1833, where = { space = "hall", pos = { 0, 3, 8.5 }, box = { 15, 6, 83 } },
		preset = "hallHaze", rate = { { 0, 6 } }, seed = { preset = "hallSeed", n = 44 } },
	{ id = "VADER_FOG", kind = "stream", t0 = 0, t1 = 24.1833, where = { space = "hall", pos = { 0, 5, -4 }, box = { 15, 10, 28 } },
		preset = "vaderFog", rate = { { 0, 5 } }, seed = { preset = "fogSeed", n = 40 } },
	-- FX-PANELS (real t; one point per panel of the bank, at the panel underside y 13.55)
	{ id = "PANEL_DIE_1", kind = "burst", clock = "t", at = 1.10, where = { space = "hall", pts = { { 0, 13.55, 12 }, { 0, 13.55, 16 } } },
		preset = "panelDie", layers = { panelSpark = 6, panelPuff = 2 } },
	{ id = "PANEL_DIE_2", kind = "burst", clock = "t", at = 1.50, where = { space = "hall", pts = { { 0, 13.55, 20 }, { 0, 13.55, 24 } } },
		preset = "panelDie", layers = { panelSpark = 6, panelPuff = 2 } },
	{ id = "PANEL_DIE_3", kind = "burst", clock = "t", at = 1.90, where = { space = "hall", pts = { { 0, 13.55, 28 }, { 0, 13.55, 32 } } },
		preset = "panelDie", layers = { panelSpark = 6, panelPuff = 2 } },
	{ id = "PANEL_DIE_4", kind = "burst", clock = "t", at = 2.30, where = { space = "hall", pts = { { 0, 13.55, 36 } } },
		preset = "panelDie", layers = { panelSpark = 8, panelPuff = 2 } },
	{ id = "PANEL_DIE_5", kind = "burst", clock = "t", at = 2.70, where = { space = "hall", pts = { { 0, 13.55, 40 } } },
		preset = "panelDie", layers = { panelSpark = 8, panelPuff = 2 } },
	-- FX-AURA (body space, tau). States: base 0.30-4.30, activated 4.30-21.98, peaks at pin / push / catch, off by 22.13 (real 22.95)
	{ id = "AURA_FEET", kind = "stream", t0 = 0.30, t1 = 22.1333, where = { actor = "vader", part = "HumanoidRootPart", ground = 0.15 },
		box = { 3.2, 0.2, 3.2 }, boxScale = "vader", preset = "auraFeet",
		rate = { { 0.30, 4 }, { 4.30, 4 }, { 4.48, 8, "smooth" }, { 21.9833, 8 }, { 22.1333, 0 } } },
	{ id = "AURA_BODY", kind = "stream", t0 = 4.30, t1 = 22.1333, where = { actor = "vader", witness = "Torso", off = { 0, 0, 0.6 } },
		box = { 1.6, 1.6, 0.6 }, boxScale = "vader", preset = "auraBody", rate = { { 4.30, 0 }, { 4.48, 9, "smooth" },
			{ 10.30, 9 }, { 10.40, 14, "smooth" }, { 10.80, 9, "smooth" }, { 11.70, 9 }, { 11.80, 15, "smooth" }, { 12.20, 9, "smooth" },
			{ 13.20, 9 }, { 13.35, 15, "smooth" }, { 13.90, 9, "smooth" }, { 21.9833, 9 }, { 22.1333, 0 } } },
	{ id = "AURA_SHADOW", kind = "stream", t0 = 0.30, t1 = 22.1333, where = { actor = "vader", witness = "Torso", off = { 0, 0.7, 0.7 } },
		box = { 1.8, 0.6, 0.6 }, boxScale = "vader", preset = "auraShadow", rate = { { 0.30, 3 }, { 4.30, 3 }, { 4.48, 6, "smooth" },
			{ 10.30, 6 }, { 10.40, 10, "smooth" }, { 10.80, 6, "smooth" }, { 11.70, 6 }, { 11.80, 10, "smooth" }, { 12.20, 6, "smooth" },
			{ 13.20, 6 }, { 13.35, 10, "smooth" }, { 13.90, 6, "smooth" }, { 21.9833, 6 }, { 22.1333, 0 } } },
	{ id = "AURA_WISP", kind = "stream", t0 = 4.30, t1 = 22.1333, where = { actor = "vader", witness = "Torso", off = { 0, 0.6, 0.7 } },
		box = { 1.8, 0.4, 0.6 }, boxScale = "vader", preset = "auraWisp",
		rate = { { 4.30, 0 }, { 4.60, 3, "smooth" }, { 21.9833, 3 }, { 22.1333, 0 } }, lowTier = "drop" },
	-- each planted step pushes the mist out (gen: one row per C2 K-07 plant of Vader; nominal rows below)
	{ id = "STEP_01", kind = "burst", at = 6.70, where = { actor = "vader", witness = "sole_R", ground = 0.1 }, preset = "auraStep", layers = { auraStep = 6 }, gen = "C2.K-07" },
	{ id = "STEP_02", kind = "burst", at = 7.45, where = { actor = "vader", witness = "sole_L", ground = 0.1 }, preset = "auraStep", layers = { auraStep = 6 }, gen = "C2.K-07" },
	{ id = "STEP_03", kind = "burst", at = 8.20, where = { actor = "vader", witness = "sole_R", ground = 0.1 }, preset = "auraStep", layers = { auraStep = 6 }, gen = "C2.K-07" },
	{ id = "STEP_04", kind = "burst", at = 8.95, where = { actor = "vader", witness = "sole_L", ground = 0.1 }, preset = "auraStep", layers = { auraStep = 6 }, gen = "C2.K-07" },
	{ id = "STEP_05", kind = "burst", at = 9.70, where = { actor = "vader", witness = "sole_R", ground = 0.1 }, preset = "auraStep", layers = { auraStep = 6 }, gen = "C2.K-07" },
	{ id = "STEP_06", kind = "burst", at = 10.95, where = { actor = "vader", witness = "sole_L", ground = 0.1 }, preset = "auraStep", layers = { auraStep = 6 }, gen = "C2.K-07" },
	{ id = "STEP_07", kind = "burst", at = 14.55, where = { actor = "vader", witness = "sole_R", ground = 0.1 }, preset = "auraStep", layers = { auraStep = 6 }, gen = "C2.K-07" },
	{ id = "STEP_08", kind = "burst", at = 15.30, where = { actor = "vader", witness = "sole_L", ground = 0.1 }, preset = "auraStep", layers = { auraStep = 6 }, gen = "C2.K-07" },
	{ id = "STEP_09", kind = "burst", at = 16.05, where = { actor = "vader", witness = "sole_R", ground = 0.1 }, preset = "auraStep", layers = { auraStep = 6 }, gen = "C2.K-07" },
	{ id = "STEP_10", kind = "burst", at = 16.80, where = { actor = "vader", witness = "sole_L", ground = 0.1 }, preset = "auraStep", layers = { auraStep = 6 }, gen = "C2.K-07" },
	{ id = "STEP_11", kind = "burst", at = 17.55, where = { actor = "vader", witness = "sole_R", ground = 0.1 }, preset = "auraStep", layers = { auraStep = 6 }, gen = "C2.K-07" },
	-- FX-BLADE, FX-IGNITE, FX-AURA-RIM (blade length and on come from C2's blade track; the blade light is FX slot "blade")
	{ id = "BLADE", kind = "blade", t0 = 4.30, t1 = 22.1333, where = { actor = "vader", witness = "emitter" }, preset = "blade",
		length = 2.8, lengthScale = "vader", track = "C2.blade", endOn = { from = 0.80, full = 0.95 } },
	{ id = "IGNITE", kind = "burst", at = 4.30, where = { actor = "vader", witness = "emitter" }, preset = "ignite",
		layers = { igniteFlare = 1, igniteMotes = 8 }, size = { igniteFlare = 0.9 } },
	{ id = "RETRACT", kind = "burst", at = 22.1333, where = { actor = "vader", witness = "emitter" }, preset = "retract", layers = { retractMotes = 4 } },
	{ id = "RIM", kind = "light", clock = "t", preset = "lightRim", where = { actor = "vader", witness = "Torso", off = { 0.4, 1.6, 2.6 } },
		env = { { 4.30, 0 }, { 4.50, 1, "smooth" }, { 6.38, 1 }, { 6.40, 0 }, { 17.00, 0 }, { 17.02, 1 }, { 18.38, 1 }, { 18.40, 0 },
			{ 20.20, 0 }, { 20.22, 1 }, { 22.80, 1 }, { 22.95, 0, "smooth" } } },
	-- FX-BOLTS (gen from C3's bolts table: muzzle at fire, beam travel, deflect at deflectTau, impact at endTau by surface)
	{ id = "BOLTS", kind = "bolts", gen = "C3.bolts", preset = "bolt", pool = 6,
		muzzle = { preset = "muzzle", layers = { muzzleFlare = 1, muzzleSmoke = 2 }, light = "lightMuzzle" },
		follow = { light = "lightBoltFollow" },
		deflect = { preset = "deflect", layers = { deflectFlare = 1, sparks = 10 }, size = { deflectFlare = 0.9 }, light = "lightDeflect", dir = "outDir" },
		impact = { wall = { preset = "impactWall", layers = { sparks = 8, glint = 1, scorchSmoke = 3, embers = 4 }, prop = "Scorch", lowTierProp = "keep" },
			ceiling = { preset = "impactWall", layers = { sparks = 6, glint = 1, scorchSmoke = 2, embers = 3 }, prop = "Scorch" },
			crate = { preset = "impactCrate", layers = { sparks = 16, glint = 1, scorchSmoke = 5, embers = 6, dustPuff = 3 }, prop = "Scorch", light = "lightCrate" },
			floor = { preset = "impactWall", layers = { sparks = 6, glint = 1, scorchSmoke = 2, embers = 3 }, prop = "Scorch" },
			far = false } },
	-- nominal deflection and K-02 rows (replaced by the BOLTS generator; kept so the validator can match C3's table)
	{ id = "D1", kind = "burst", at = 6.95, where = { contact = "D1" }, preset = "deflect", layers = { deflectFlare = 1, sparks = 10 }, size = { deflectFlare = 0.9 }, dir = "D1", gen = "C3.bolts" },
	{ id = "D2", kind = "burst", at = 7.30, where = { contact = "D2" }, preset = "deflect", layers = { deflectFlare = 1, sparks = 10 }, size = { deflectFlare = 0.9 }, dir = "D2", gen = "C3.bolts" },
	{ id = "D3", kind = "burst", at = 7.90, where = { contact = "D3" }, preset = "deflect", layers = { deflectFlare = 1, sparks = 12 }, size = { deflectFlare = 1.0 }, dir = "D3", gen = "C3.bolts" },
	{ id = "D4", kind = "burst", at = 9.15, where = { contact = "D4" }, preset = "deflect", layers = { deflectFlare = 1, sparks = 10 }, size = { deflectFlare = 0.9 }, dir = "D4", gen = "C3.bolts" },
	{ id = "D5", kind = "burst", at = 9.55, where = { contact = "D5" }, preset = "deflect", layers = { deflectFlare = 1, sparks = 10 }, size = { deflectFlare = 0.9 }, dir = "D5", gen = "C3.bolts" },
	{ id = "K02", kind = "burst", at = 8.05, where = { contact = "K-02" }, preset = "impactCrate",
		layers = { sparks = 16, glint = 1, scorchSmoke = 5, embers = 6, dustPuff = 3 }, dir = { 0, 0.55, 0.83 }, gen = "C3.bolts" },
	-- FX-PIN (T3; K-03 at 10.55)
	{ id = "PIN_PALM", kind = "burst", at = 10.30, where = { actor = "vader", witness = "palm_L" }, preset = "forceGesture",
		layers = { forceDark = 1, forceEdge = 1 }, size = { forceDark = 1.6, forceEdge = 1.4 } },
	{ id = "PIN_LIFT", kind = "stream", t0 = 10.30, t1 = 10.55, where = { actor = "t3", witness = "Torso" }, preset = "pinLift",
		rate = { { 10.30, 12 } }, size = { forceDark = 3.0 } },
	{ id = "PIN_CEIL", kind = "burst", at = 10.55, where = { contact = "K-03" }, preset = "pinCeil",
		layers = { ceilRipple = 1, ceilDust = 8, grit = 14, sparks = 4 }, size = { ceilRipple = 6, ceilDust = 1.2 }, dir = { 0, -1, 0 } },
	{ id = "PIN_DENT", kind = "prop", at = 10.55, where = { contact = "K-03" }, prop = "WallDent", normal = { 0, -1, 0 }, scale = 0.9 },
	{ id = "PIN_HOLD", kind = "stream", t0 = 10.55, t1 = 12.20, where = { actor = "t3", witness = "Torso" }, preset = "pinHold",
		rate = { { 10.55, 4 } }, layers = { holdShimmer = 2, grit = 4 }, lowTier = "drop" },
	{ id = "PIN_PULSE", kind = "pulse", clock = "t", at = 10.55, preset = "pulsePin" },
	{ id = "T3_DROP", kind = "burst", at = 12.45, where = { actor = "t3", witness = "Torso", ground = 0.1 }, preset = "puff",
		layers = { dustPuff = 4 }, size = { dustPuff = 1.4 }, dir = { 0, 1, 0 }, gen = "C3.T3land" },
	-- FX-PUSH (11.80; the wave travels +z at 40 studs/s from VB)
	{ id = "PUSH_PALM", kind = "burst", at = 11.80, where = { actor = "vader", witness = "palm_L" }, preset = "forceGesture",
		layers = { forceDark = 1, forceEdge = 1 }, size = { forceDark = 2.2, forceEdge = 1.9 } },
	{ id = "PUSH_WAVE", kind = "burst", at = 11.80, where = { actor = "vader", witness = "palm_L" }, preset = "forceWave",
		layers = { forceWave = 5, forceWaveEdge = 3 }, dir = { 0, 0, 1 } },
	{ id = "PUSH_AIR", kind = "burst", at = 11.80, where = { actor = "vader", witness = "palm_L", off = { 0, 0, 1.5 } }, preset = "pushAir",
		layers = { airStreak = 14 }, dir = { 0, 0, 1 } },
	{ id = "PUSH_FLOOR_1", kind = "burst", at = 11.8333, where = { space = "hall", pos = { 0, 0.05, 14.7 } }, preset = "pushFloor",
		layers = { dustFront = 6, floorRipple = 1 }, size = { dustFront = 1.6, floorRipple = 5 } },
	{ id = "PUSH_FLOOR_2", kind = "burst", at = 11.8833, where = { space = "hall", pos = { 0, 0.05, 16.7 } }, preset = "pushFloor",
		layers = { dustFront = 6, floorRipple = 1 }, size = { dustFront = 1.8, floorRipple = 6 } },
	{ id = "PUSH_FLOOR_3", kind = "burst", at = 11.9500, where = { space = "hall", pos = { 0, 0.05, 19.4 } }, preset = "pushFloor",
		layers = { dustFront = 6, floorRipple = 1 }, size = { dustFront = 2.0, floorRipple = 7 }, lowTier = "drop" },
	{ id = "PUSH_FLOOR_4", kind = "burst", at = 12.0167, where = { space = "hall", pos = { 0, 0.05, 22.0 } }, preset = "pushFloor",
		layers = { dustFront = 6, floorRipple = 1 }, size = { dustFront = 2.2, floorRipple = 8 } },
	{ id = "PUSH_PULSE", kind = "pulse", clock = "t", at = 11.80, preset = "pulsePush" },
	{ id = "T4_WALL", kind = "burst", at = 12.05, where = { contact = "K-04a" }, preset = "wallHit", layers = { sparks = 8, dustPuff = 3, grit = 6 },
		dir = { -1, 0.3, 0 } },
	{ id = "T5_WALL", kind = "burst", at = 12.10, where = { contact = "K-04b" }, preset = "wallHit", layers = { sparks = 8, dustPuff = 3, grit = 6 },
		dir = { 1, 0.3, 0 } },
	{ id = "T4_DENT", kind = "prop", at = 12.05, where = { contact = "K-04a" }, prop = "WallDent", normal = { -1, 0, 0 }, scale = 1.0 },
	{ id = "T5_DENT", kind = "prop", at = 12.10, where = { contact = "K-04b" }, prop = "WallDent", normal = { 1, 0, 0 }, scale = 1.0 },
	-- the opponent's take-off (12.75)
	{ id = "OPP_LEAP", kind = "burst", at = 12.75, where = { space = "hall", pos = { 0.4, 0.05, 33.5 } }, preset = "puff",
		layers = { dustPuff = 4 }, size = { dustPuff = 1.2 }, dir = { 0, 0.5, 0.86 } },
	-- FX-CATCH (K-01: real 14.05 = tau 13.35, hold 3; the dark ring opens on the first frame after the hold)
	{ id = "CATCH_PALM", kind = "burst", at = 13.35, where = { actor = "vader", witness = "palm_L" }, preset = "forceGesture",
		layers = { forceDark = 1, forceEdge = 1 }, size = { forceDark = 2.0, forceEdge = 1.8 }, fit = true },
	{ id = "CATCH_RING", kind = "burst", at = 13.3667, where = { actor = "vader", witness = "palm_L", captureAt = 13.35 }, preset = "forceGesture",
		layers = { forceDark = 1, forceEdge = 1 }, size = { forceDark = 9, forceEdge = 8 }, aimAt = { actor = "target", witness = "Torso" },
		ringFadeAbove = 0.6 },
	{ id = "CATCH_FLOOR", kind = "burst", at = 13.3667, where = { space = "hall", pos = { 0.2, 0.05, 16.0 } }, preset = "catchFloor",
		layers = { dustFront = 10, floorRipple = 1 }, size = { dustFront = 2.0, floorRipple = 8 } },
	{ id = "CATCH_FLASH", kind = "screen", clock = "t", at = 14.05, preset = "flashCatch" },
	{ id = "CATCH_PULSE", kind = "pulse", clock = "t", at = 14.05, preset = "pulseCatch" },
	-- FX-HOLD (real 14.10-14.65 = tau 13.35-13.90)
	{ id = "HOLD_RINGS", kind = "stream", t0 = 13.35, t1 = 13.90, where = { actor = "vader", witness = "palm_L", aimAt = { actor = "target", witness = "Torso" } },
		preset = "holdRings", rate = { { 13.35, 5 } } },
	{ id = "HOLD_BODY", kind = "stream", t0 = 13.35, t1 = 13.90, where = { actor = "target", witness = "Torso" }, box = { 2, 1.6, 1.2 },
		boxScale = "target", preset = "holdBody", rate = { { 13.35, 12 } }, layers = { holdShimmer = 5, holdWisp = 12 } },
	-- FX-THROW (real 14.65 = tau 13.90) and the landing K-06 (real 15.00 = tau 14.25)
	{ id = "THROW_PALM", kind = "burst", at = 13.90, where = { actor = "vader", witness = "palm_L" }, preset = "forceGesture",
		layers = { forceDark = 1, forceEdge = 1 }, size = { forceDark = 2.4, forceEdge = 2.0 } },
	{ id = "THROW_AIR", kind = "stream", t0 = 13.90, t1 = 14.25, where = { actor = "target", part = "HumanoidRootPart", align = "velocity" },
		preset = "throwAir", rate = { { 13.90, 30 } }, rateFrom = { actor = "target", vMin = 6, vMax = 24 } },
	{ id = "THROW_PULSE", kind = "pulse", clock = "t", at = 14.65, preset = "pulseThrow" },
	{ id = "LAND", kind = "burst", at = 14.25, where = { contact = "K-06" }, preset = "land",
		layers = { dustFront = 10, floorRipple = 1, grit = 8, sparksDisc = 4 }, size = { dustFront = 2.2, floorRipple = 5 }, fit = true },
	{ id = "SKID", kind = "stream", t0 = 14.25, t1 = 14.60, where = { actor = "target", part = "HumanoidRootPart", ground = 0.1 },
		preset = "skid", rate = { { 14.25, 22 } }, layers = { dustPuff = 16, sparks = 6 }, dir = { 0, 0.4, -0.92 } },
	-- FX-STROKE (K-05: real 19.30 = tau 18.55, hold 4) = DamageAt
	{ id = "STROKE_A", kind = "burst", at = 18.55, where = { contact = "K-05" }, preset = "stroke",
		layers = { strokeFlare = 1, strokeRing = 1, sparks = 34, embers = 10 }, size = { strokeFlare = 1.2, strokeRing = 4 },
		dir = "K-05", dirFallback = { 0, -0.7, 0.7 }, behind = 0.6, fit = true },
	{ id = "STROKE_SMOKE", kind = "burst", at = 18.5667, where = { contact = "K-05", captureAt = 18.55 }, preset = "smoke",
		layers = { scorchSmoke = 6 }, size = { scorchSmoke = 1.3 }, dir = { 0, 1, 0 } },
	{ id = "STROKE_FLOOR", kind = "burst", at = 18.60, where = { actor = "vader", witness = "bladeTip", ground = 0.05, maxAbove = 0.4 },
		preset = "strokeFloor", layers = { sparksDisc = 14, embers = 6 } },
	{ id = "LIGHT_STROKE", kind = "light", at = 18.55, where = { contact = "K-05" }, preset = "lightStroke" },
	{ id = "FLASH_STROKE", kind = "screen", clock = "t", at = 19.30, preset = "flashStroke" },
	-- FX-FINAL (S12: real 20.20-24.60 = tau 19.3833-23.7833)
	{ id = "FINAL_MOTES", kind = "stream", t0 = 19.3833, t1 = 23.7833, where = { space = "hall", pos = { 0, 3.5, 27 }, box = { 14, 7, 14 } },
		preset = "finalMotes", rate = { { 19.3833, 6 } }, lowTier = "drop" },
}
```

### 11.3 `strobes` (stage programme: panels, lamps, pool, spill, beacon)

```lua
-- ===== VaderData324 "strobes" (C4; read by VaderStage324:Update(t, tau); all keys real t unless named tau)
-- Lamp envelope after each pulse, u = t - pulse time: rise 0 -> 1 over `rise` (smooth3), hold to `hold`, then
-- exp(-(u - hold) / decay), never below `floor`. Pulse k of lamp i is at start + phase_i + k * period_i (k >= 0).
-- Proximity (FX-AURA-FLICKER): d = |z_lamp - z_vader(C.Tau(t))|; gain g = gMin + (1 - gMin) * smooth3((d - near) / (far - near)),
-- and while d < far every pulse has a dropout gap at u in [stutter[1], stutter[2]].
local strobes = {
	start = 2.50,
	envelope = { rise = 0.05, hold = 0.12, decay = 0.22, floor = 0.06 },
	light = { brightness = 1.7, range = 13, color = { 255, 30, 24 } },
	neon = { off = { 34, 4, 4 }, on = { 205, 24, 18 } },
	lamps = {
		{ id = "E1", z = -18, x = -7.86, period = 1.40, phase = 0.00 },
		{ id = "E2", z = -10, x = 7.86, period = 1.36, phase = 0.09 },
		{ id = "E3", z = -2, x = -7.86, period = 1.44, phase = 0.18 },
		{ id = "E4", z = 6, x = 7.86, period = 1.38, phase = 0.27 },
		{ id = "E5", z = 14, x = -7.86, period = 1.42, phase = 0.36 },
		{ id = "E6", z = 22, x = 7.86, period = 1.46, phase = 0.45 },
		{ id = "E7", z = 30, x = -7.86, period = 1.34, phase = 0.54 },
		{ id = "E8", z = 38, x = 7.86, period = 1.40, phase = 0.63 },
	},
	misses = { E1 = { 5 }, E2 = { 3 }, E5 = { 6, 7 }, E7 = { 4, 9 }, E8 = { 8 } },
	proximity = { near = 2, far = 6, gMin = 0.35, stutter = { 0.04, 0.07 } },
	events = {
		{ id = "PUSH_DROP", t0 = 11.84, t1 = 11.96, lamps = { "E5", "E6" }, gain = 0 },
		{ id = "CATCH_DROP", t0 = 14.06, t1 = 14.20, lamps = { "E5", "E6" }, gain = 0.2 },
	},
	last = { t = 23.60, lamps = { "E6", "E7" }, peak = 1.0, cutoff = 23.30 },
	-- the three PointLights move only at cuts; every other lamp is neon only
	pool = {
		{ 0.30, { "E8", "E7", "E6" } }, { 3.30, { "E5", "E3", "E2" } }, { 4.90, { "E3", "E2", "E5" } }, { 6.40, { "E6", "E5", "E4" } },
		{ 8.50, { "E4", "E5", "E3" } }, { 10.20, { "E5", "E4", "E6" } }, { 11.40, { "E5", "E6", "E7" } }, { 12.60, { "E5", "E6", "E4" } },
		{ 14.10, { "E6", "E7", "E5" } }, { 15.60, { "E6", "E5", "E7" } }, { 17.00, { "E5", "E6", "E4" } }, { 18.40, { "E6", "E7", "E8" } },
		{ 20.20, { "E7", "E6", "E5" } },
	},
	reduced = { floor = 0.35, peak = 0.75, shape = "cosine", misses = false, stutter = false },
	low = { floor = 0.25, peak = 0.85, shape = "cosine", misses = true, stutter = false },
	panels = {
		deadFromStart = { -32, -28, -24, -20, -16, -12, -8, -4, 0, 4, 8 },
		banks = { { t = 1.10, z = { 12, 16 } }, { t = 1.50, z = { 20, 24 } }, { t = 1.90, z = { 28, 32 } }, { t = 2.30, z = { 36 } }, { t = 2.70, z = { 40 } } },
		flicker = { { -0.30, 0.7 }, { -0.22, 0 }, { -0.18, 1 }, { -0.10, 0 }, { -0.06, 0.5 }, { 0, 0 } },
		light = { brightness = 0.9, range = 16, angle = 60, color = { 176, 196, 236 }, onePerBank = true },
		neon = { on = { 170, 186, 214 }, off = { 20, 21, 25 } },
	},
	spill = { pos = { 0, 6.2, 45.2 }, aim = { 0, 0, 34 }, angle = 30, range = 18, color = { 196, 214, 245 }, shadows = true,
		brightness = { { 0.30, 1.6 }, { 23.60, 1.6 }, { 24.30, 0, "smooth" } }, strip = { color = { 170, 190, 225 }, transparency = 0.25 } },
	beacon = { spinRadPerS = 5.03, neon = { off = { 60, 8, 6 }, on = { 170, 24, 18 } }, light = false },
	vestibule = { neonCeiling = { 150, 160, 178 }, light = false },
}
```

### 11.4 `light` (stage look, post, budget, tiers)

```lua
-- ===== VaderData324 "light" (C4): stage look, post, budget. Keys real t. Saved and restored exactly as 323 (+ GlobalShadows).
local light = {
	budget = { alive = 8, fx = 3, brightnessMax = 2, rangeMax = 18 },
	lighting = {
		ClockTime = 0, GeographicLatitude = 0, Brightness = 0, OutdoorAmbient = { 0, 0, 0 },
		ColorShift_Top = { 0, 0, 0 }, ColorShift_Bottom = { 0, 0, 0 }, EnvironmentDiffuseScale = 0, EnvironmentSpecularScale = 0.35,
		ShadowSoftness = 0.25, ExposureCompensation = -0.10, FogStart = 0, FogEnd = 100000, FogColor = { 0, 0, 0 },
		Ambient = { { 0.30, { 14, 14, 18 } }, { 2.70, { 14, 14, 18 } }, { 3.10, { 7, 4, 5 }, "smooth" }, { 4.30, { 7, 4, 5 } },
			{ 4.60, { 9, 5, 6 }, "smooth" }, { 22.95, { 9, 5, 6 } }, { 23.80, { 4, 2, 3 }, "smooth" } },
		technology = "read-only: G1 logs Lighting.Technology and LightingStyle; nothing writes them",
	},
	atmosphere = { name = "VaderAir324", Density = 0.36, Offset = 0, Color = { 34, 22, 24 }, Decay = { 16, 10, 12 }, Glare = 0, Haze = 0.8 },
	sky = { name = "VaderVoid324", CelestialBodiesShown = false, StarCount = 0 },
	bloom = { name = "VaderBloom324", Intensity = 0.30, Size = 20, Threshold = 1.30 },
	blur = { name = "VaderBlur324", Size = 0 },
	grade = { name = "VaderGrade324" },
	fxSlots = { "blade", "bolt", "impact" },
	actorLights = { "rim" },
	tiers = {
		low = { drop = { "impact", "rim" }, particles = 0.5, aura = 0.5, motes = 0.33 },
		reduced = { drop = { "impact" }, particles = 0.5, bladeFlicker = 0.04, pulses = 0.5, blurPulses = false },
	},
}
```

### 11.5 `grade` (real t)

```lua
-- ===== VaderData324 "grade" (C4): ColorCorrection keys on real t (C.Grade(t)); steps at cuts are a key one frame before the cut
-- plus one at it. prox drives GRADE-PRESSURE: contrast + 0.04 * prox, saturation - 0.04 * prox, and during each exhale of C5's
-- breath track (u in [0, 1] over the exhale) brightness - 0.02 * prox * sin(pi * u). Pulses (fx kind "pulse") add on top.
local grade = {
	{ 0.30, sat = -0.10, con = 0.10, tint = { 236, 240, 255 }, vig = 0.30, prox = 0 },
	{ 2.70, sat = -0.10, con = 0.10, tint = { 236, 240, 255 }, vig = 0.30, prox = 0 },
	{ 2.90, sat = -0.16, con = 0.14, tint = { 246, 240, 244 }, vig = 0.36, prox = 0, ease = "smooth" },
	{ 3.2833, sat = -0.16, con = 0.14, tint = { 246, 240, 244 }, vig = 0.36, prox = 0 },
	{ 3.30, sat = -0.18, con = 0.18, tint = { 248, 238, 240 }, vig = 0.40, prox = 0.4 },
	{ 4.8833, sat = -0.18, con = 0.18, tint = { 248, 238, 240 }, vig = 0.40, prox = 0.4 },
	{ 4.90, sat = -0.20, con = 0.20, tint = { 250, 236, 238 }, vig = 0.42, prox = 1.0 },
	{ 6.3833, sat = -0.20, con = 0.20, tint = { 250, 236, 238 }, vig = 0.42, prox = 1.0 },
	{ 6.40, sat = -0.14, con = 0.14, tint = { 248, 238, 240 }, vig = 0.34, prox = 0.3 },
	{ 8.4833, sat = -0.14, con = 0.14, tint = { 248, 238, 240 }, vig = 0.34, prox = 0.3 },
	{ 8.50, sat = -0.16, con = 0.16, tint = { 248, 238, 240 }, vig = 0.36, prox = 0.7 },
	{ 10.1833, sat = -0.16, con = 0.16, tint = { 248, 238, 240 }, vig = 0.36, prox = 0.7 },
	{ 10.20, sat = -0.18, con = 0.18, tint = { 248, 238, 240 }, vig = 0.38, prox = 0.6 },
	{ 11.3833, sat = -0.18, con = 0.18, tint = { 248, 238, 240 }, vig = 0.38, prox = 0.6 },
	{ 11.40, sat = -0.14, con = 0.14, tint = { 248, 238, 240 }, vig = 0.34, prox = 0.4 },
	{ 12.5833, sat = -0.14, con = 0.14, tint = { 248, 238, 240 }, vig = 0.34, prox = 0.4 },
	{ 12.60, sat = -0.12, con = 0.14, tint = { 250, 236, 238 }, vig = 0.36, prox = 0.8 },
	{ 12.85, sat = -0.12, con = 0.14, tint = { 250, 236, 238 }, vig = 0.36, prox = 0.8 },
	{ 13.00, sat = -0.22, con = 0.22, tint = { 252, 234, 236 }, vig = 0.44, prox = 0.8, ease = "smooth" },
	{ 13.70, sat = -0.22, con = 0.22, tint = { 252, 234, 236 }, vig = 0.44, prox = 0.8 },
	{ 13.90, sat = -0.16, con = 0.16, tint = { 250, 236, 238 }, vig = 0.38, prox = 0.8, ease = "smooth" },
	{ 14.0833, sat = -0.16, con = 0.16, tint = { 250, 236, 238 }, vig = 0.38, prox = 0.8 },
	{ 14.10, sat = -0.14, con = 0.16, tint = { 248, 238, 240 }, vig = 0.36, prox = 0.5 },
	{ 15.5833, sat = -0.14, con = 0.16, tint = { 248, 238, 240 }, vig = 0.36, prox = 0.5 },
	{ 15.60, sat = -0.16, con = 0.18, tint = { 248, 238, 240 }, vig = 0.38, prox = 0.6 },
	{ 16.9833, sat = -0.16, con = 0.18, tint = { 248, 238, 240 }, vig = 0.38, prox = 0.6 },
	{ 17.00, sat = -0.20, con = 0.22, tint = { 250, 236, 238 }, vig = 0.44, prox = 1.0 },
	{ 18.3833, sat = -0.20, con = 0.22, tint = { 250, 236, 238 }, vig = 0.44, prox = 1.0 },
	{ 18.40, sat = -0.08, con = 0.18, tint = { 252, 236, 234 }, vig = 0.38, prox = 0.8 },
	{ 20.1833, sat = -0.08, con = 0.18, tint = { 252, 236, 234 }, vig = 0.38, prox = 0.8 },
	{ 20.20, sat = -0.18, con = 0.20, tint = { 248, 238, 240 }, vig = 0.42, prox = 0.5 },
	{ 22.95, sat = -0.18, con = 0.20, tint = { 248, 238, 240 }, vig = 0.42, prox = 0.5 },
	{ 23.60, sat = -0.24, con = 0.20, tint = { 244, 240, 246 }, vig = 0.46, prox = 0, bri = -0.02, ease = "smooth" },
}
```

## Conflicts and open questions for the lead

1. **Ceiling panels z −32…8 are dark from the start** (§4.2). The brief has all panels "die in banks during S01". With Vader at V0 (z 2), any lit panel over z 0–8 would show him for over a second before the ignition, which breaks the withhold. *Default:* eleven panels dead at 0.30; five banks (z 12–40) die at the brief's five times; the bank lights' Angle is 60.
2. **The v120 builder carries 30 lights; the brief allows 8** (§4.1). *Default:* one SurfaceLight per live bank, a 3-light strobe pool reassigned on cuts, vestibule and beacon lights removed (both stay Neon). ⟂C7 implements it in `VaderStage324`, and C8 counts lights every frame.
3. **The rim light is an actor light, not an FX light.** Brief §4.4 names three FX lights (blade, muzzle/bolt, impact), and §3.5 adds "one rim light behind him in reveal shots". *Default:* rim = actor light (like 323's and Battle Beast's key/rim lights); the total never exceeds 7.
4. **`VFXTextures165`** (`orb`, `ring_soft`, `ring_sharp`, `wisp`, `smoke_b`) is live in the place but not named in brief §1.2-3. *Default:* use it (Battle Beast 324 does). If the lead rules 181-only: `orb` → `VFX_spark_dot` at 3× size, `ring_soft` and `ring_sharp` → `VFX_shockwave_ring` with transparency +0.04, `wisp` and `smoke_b` → `VFX_smoke_puff`.
5. **Checklist vs brief.** TIMING-03/04 (≤ 2-frame hit-stop, ≤ 1 s of slow motion), LIGHT-01 (+0.25–0.4 flash brightness) and LIGHT-05 (≤ 3 lights) conflict with the brief's 3/4-frame holds, its 1.05 s slow window, its ≥ 0.75 flash transparency and its 8-light budget. *Default:* the brief wins (§11.1), as in Battle Beast.
6. **Skin tint.** v120 recoloured the blade from `SkinVFXColor` (and a blue blade for `AnakinVader133`). Brief §1.2-5 says the blade is red. *Default:* the blade layers and the blade light honour a set `SkinVFXColor` (same transparencies and widths; core = tint lerped 75 % toward white but capped at saturation ≥ 0.24); the strobes, bolts and sparks never change. Lead to confirm.
7. **Does `TimeScale` slow emission?** If not, FX multiplies stream `Rate` by TimeScale (Battle Beast OQ). *Default:* G1 measures it in the same harness call as the light count; compensation on until proven unnecessary.
8. **Bloom on the strobe Neon.** Neon at (205, 24, 18) may cross Threshold 1.30 at peak under the place's lighting style. *Default:* G1 takes an S05 still at a strobe peak; if the lamps bloom visibly, lower the Neon peak to (170, 20, 15) before touching the threshold.
9. **Blade length** 2.8·sV (v264) is nominal and drives D1–D5 and K-05. *Default:* C2 owns it; FX reads it from the blade track and every width scales with sV.
10. **Breath interface.** GRADE-PRESSURE and the strobe rhythm reference C5's breath track. *Default:* C7 exposes `C.Breath(t)` → `{phase = "in" | "out" | "rest", u}` from C5's cue table; the nominal schedule of §3.4 is used until C5 lands.

## Hand-offs (⟂), collected

- **⟂C1:** the lens values behind every H in §8; the S10a/S10b split (nominal 17.00, used by the pool, the rim and the grade); the blade ≥ 25° off the lens axis at the ignition frame; FOV punches at 14.65 and 19.30; DOF limits (§5.3); the S01 still at 1.00 showing V0 dark.
- **⟂C2:** the blade track (`on`, 0.18 s ignition, 0.15 s retraction), blade length 2.8·sV, witnesses `emitter`, `bladeTip`, `palm_L`, `sole_L/R`; K-07 plants for the step pushes; the stroke's blade velocity for d₅; the tip near the floor after the stroke.
- **⟂C3:** the bolt table (speed nominal 80, deflect points, outDir, end surfaces); contacts D1–D5, K-02, K-03, K-04a/b, K-05, K-06; T3's floor landing time (nominal 12.45); the opponent's tremor.
- **⟂C5:** the breath track (§3.4); relay clunks on the panel deaths; the hum and the deflection pings on the same frames as §2.3 and §6.3.
- **⟂C7:** everything in §10; `Vader324Assets` gains copies of `C189_DarthVader_Scorch` and `C189_DarthVader_WallDent`; `C.Bolt`, `C.Blade`, `C.Breath`; the stage's light changes.
- **⟂C8:** QA-VFX-04 light count per frame; QA-VFX-07 on all colours (this chapter's `check.py` passes offline); QA-VFX-08 aura presence per shot and absence after 22.95; aura R95 and max height; the strobe gain log against Vader's z; the Force beats' luminance-change check (§8); zebra at 19.30/19.3167 and 4.30–4.50.

## Reference receipts

| # | Source | Mode | What was taken | What was not | Limitation |
|---|---|---|---|---|---|
| R1 | `03 VFX/References/vfx-research-20261014/studies/Owner_02_contact_sheet.jpg` (16 stills, 0.20–6.24 s) | sampled frames | the owner-liked rhythm: a curved red/black release that clears in about 1 s (1.41 → 2.62 s), then nothing | the white-hot core at 4.63 s; the red shards on a character | stills only; source assets unknown |
| R2 | `…/Owner_03_contact_sheet.jpg` (16 stills, 0.26–8.06 s) | sampled frames | thin concentric ground ripples that linger at low alpha (2.86–3.90 s) → the push and catch floor ripples, dark instead of pale | the white bloom at 1.82 s; red crystal spikes | stills only |
| R3 | `90 Research Archive/Campaigns/Intensive Research 2026-10-15/Evidence/zg7mHDRg5WY-s7-corridor-entry-sheet.jpg` (28–43 s) | sampled frames | narrow red bolts readable against the corridor (36, 38, 40 s); haze that hides and then reveals silhouettes (30–35 s); defenders low at the sides | the pink-white blowout at 28 and 32 s; the bright white corridor | fan upload, provenance unverified (the study says so) |
| R4 | `…/Studies/Stormtrooper corridor staging and blaster readability.md` | description | separate muzzle, bolt, impact and residue; local light, not the whole corridor glowing | — | the note's own limits |
| R5 | `Blender/Vader264/out/previews/fx_sheet.png` | viewed | what failed: the Neon blade tube, the BladeTrail arc sheet, the starburst with a white core, the glass push cone | all of it (mesh VFX) | render, not in-game |
| R6 | `Blender/Vader264/out/previews/corridor.png` | viewed | the value structure: near-black steel, red edge light, cold strips | the reactor set | render |
| R7 | `VaderFX120` (place file, code read) | code | the glow overshoot past the tip; the ignition stutter; the backlight idea (→ the rim) | 2.7 brightness, the 1.7-stud strip, the near-white core, red cut sparks | code reading |
| R8 | `VaderStage120._buildHall` (`%LOCALAPPDATA%/Temp/claude/vader324/VaderStage120.lua`) | code | panel, lamp, spill, beacon positions and values; the haze and fog emitters (rates cut) | 30 lights; spill aimed along the corridor | code reading |
| R9 | `VaderFX264` (place file) and `Blender/Vader264/game/data/Vader264Data.lua` | code | blade length 2.8, emitter 1.15; "two lights max" | the meshes | — |
| R10 | `Pending323/spider323/src/SpiderFX323U.lua`, `data/fx.lua`; Battle Beast 324 C4 | code + chapter | carriers, emitters, the latch, TimeScale, fit, the LAYERS/PRESETS/fx format, the slow-motion contract | webs, ribbons | — |
| R10b | `01 Cutscenes/Cinematic Atlas/Action cinematography studies/Disorder - connecting a hand gesture to an environmental threat.md`, frame `Frames/00349.250s.jpg` | sampled frame + description | the raised hand in frame while the lens looks up at the affected ceiling (→ S06 pin); the Force shown through its consequence, with no beam | the collapsing architecture | one frame viewed |
| R11 | `c4/tex_sheet_c4.png` (built from `Blender/VFX181/tex` and `VFX_Textures/upload` PNGs) | viewed | the 13 textures' shapes; `VFX_trail_soft`'s soft cross-section | `VFX_energy_strip` (lightning), `cloud_puff_1024`, `smoke_a`, `shock_ring` | local source PNGs, assumed equal to the uploaded ids |
| R12 | `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` via `rbxl.py` (`c4/dump.py`) | data | `VFXTextures181`/`165` ids; Lighting: Technology 3, unified-migration attributes, the map's disabled post effects (Bloom threshold 1.35); `DarthVader189Assets` and `Vader264Assets` contents | — | predates 2026-10-22 22:00 |
| R13 | *Rogue One* hallway | **memory / description only** (no file in the vault) | darkness, sound before image, red as the only colour, a rim-lit silhouette, smoke he walks out of, emergency light failing as he comes | the gore, the killing, shot-for-shot copying | memory only |
| R14 | `14 Studio Production/Workflows/VFX and animation compliance checklist.md`; `03 VFX/Development Studies/VFX production/` (Smoke occlusion envelopes, Lighting responses for Gotham and Metropolis effects, Quality tiers that preserve phase and threat meaning, Beam texture motion across changing lengths) | description | VFX-06/18/20/21/31/41, LIGHT-02/03/05/08; dark smoke must not vanish or block; tiers keep the meaning | — | — |
| R15 | `c4/check.py` on this chapter's data | offline probe | every colour's hue and saturation; textures in the allow-list; preset and layer references; `stylua` parse of every block | — | no runtime |

## Ledger adoptions

(Filled in reconciliation.)
