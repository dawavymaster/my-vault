---
title: "Darth Vader Ultimate 324 — Ledger 09 (B09 engine reference)"
tags: [darth-vader, ultimate, cutscene, phase-b, ledger, update-324, b09]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 09 — engine reference for the features the 324 modules call

Related: [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · batch [`ledger_batches/batch_09.txt`](../ledger_batches/batch_09.txt)

**Batch:** B09, 386 paths (61 imported Roblox documentation pages, then 325 per-member symbol stubs). No prior ledger exists for these paths (Battle Beast's `ledger_09.md` is a stub), so every gist is new.

**Method.** Offline only. Every documentation page whose feature a 324 module calls was read in full (Beam, ParticleEmitter, Lighting, Atmosphere, PointLight, SpotLight, post effects, ContentProvider, Motor6D, RunService, Sound, SoundEffect, SoundGroup, SoundService, the sound guides, the lighting tutorials, the camera guide); each symbol stub was read for its declaration, description, tags and security. Where a value depends on how the 323 engine already uses the API, the staged 323 sources (`RobloxGames/Pending323/spider323/src/`) were grepped: `SpiderFX323U` writes `TimeScale` only on change and 0.05 in holds (R-52), sets `LightInfluence`, `Squash`, `ZOffset`, `FlipbookLayout`, Beam `Segments`/`FaceCamera`; `SpiderDirector323` calls `ContentProvider:PreloadAsync` in `pcall`, sets `Camera.Focus` every frame and creates Bloom (Threshold 1.25) / CC / DOF in Lighting; `SpiderStage323` moves parts with `workspace:BulkMoveTo` and saves/restores 13 Lighting properties plus Atmosphere/Sky; `UltimateClient101` binds the director at `RenderPriority.Camera + 20`; the doubles are anchored and posed by part CFrames (Animators destroyed, Highlights destroyed, Trails/Beams/Lights disabled). No Studio, no web. Nothing in this batch was runtime-tested; every entry is "documented behaviour", and the checks name the QA id that would catch a wrong assumption.

**Ids used.** Shots S00–S12, beats B0–B7, contacts K-xx, deflections D1–D5, effects FX-* (FX-BLADE is used for the blade's own Beam stack and light, which C4 owns inside FX-IGNITE/FX-AURA-RIM), cues AU-*, the aura layers of brief 3.5, modules of brief 9.1, chapters C1–C8, QA ids of brief 10.

**Verdict counts (386 entries = 386 batch lines, batch order verified):**

| Verdict | Count |
|---|---|
| APPLIED | 129 |
| CONSTRAINT | 43 |
| REFERENCE | 2 |
| SUPERSEDED | 0 |
| NOT-APPLICABLE | 212 (NA-API 191, NA-DUPLICATE 21) |
| **Total** | **386** |

## Code Examples\Subjects

### L09-0001 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects\06 VFX lighting and surface appearance.md`
- **Gist:** Catalogue page routing to imported code fences for beams, lighting, sky and particle recipes; it holds no facts of its own.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — an index of fences; the substantive pages it points to are carried at L09-0004 (beams), L09-0012 (Beam), L09-0055 (flicker) and L09-0059 (bursts).
- **Check:** —

## Documents\creator-programs

### L09-0002 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs\spotlights.md`
- **Gist:** Describes the "Creator Spotlights" DevForum article programme and its eligibility; it is not about SpotLight objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a community programme page that only shares a word with the SpotLight light class (that class is L09-0036).
- **Check:** —

## Documents\education\build-it-play-it-mansion-of-wonder

### L09-0003 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-mansion-of-wonder\making-an-explosion.md`
- **Gist:** Beginner lesson recolouring an explosion particle and pasting one of a dozen catalogue texture numbers into its Texture field.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the listed texture ids are not on our allow-list (`VFXTextures181`, existing banks, brief 1.2 rule 3); no technique beyond L09-0059.
- **Check:** QA-VFX-01

## Documents\effects

### L09-0004 · S02, S04, S05, FX-BLADE, FX-BOLT, FX-IGNITE
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\effects\beams.md`
- **Gist:** Guide to Beams: a texture drawn between two Attachments, tinted and faded by sequences, widened per end, repeated by length/mode, optionally camera-facing, curved by a Bézier.
- **Verdict:** APPLIED
- **Applies to:** S02; S04; S05; S11; FX-BLADE; FX-IGNITE; FX-BOLT; FX-DEFLECT; C4; VaderFX324; QA-VFX-01; QA-CAM-11
- **How:** The blade is a stack of Beams between a hilt-emitter Attachment and a tip Attachment (core plus two glow layers), the bolts are two-attachment Beams; both use `FaceCamera = true` so the blade never goes edge-on in the S08 orbit or the S05 tracking, and `CurveSize0/1 = 0` (straight). The guide's warning that quality changes with graphics level means C8 reviews the blade at the lowest and highest quality levels. A beam stops rendering if either attachment is removed: the tip attachment must exist from `new()`, at length 0, not be created at ignition.
- **Check:** QA-VFX-01; QA-CAM-11; QA-VIS (ignition still at low and high quality)

### L09-0005 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\effects\highlighting.md`
- **Gist:** Guide to the Highlight effect (outline plus fill over a model), its 255-instance client cap, depth modes and performance costs.
- **Verdict:** CONSTRAINT
- **Applies to:** global; VaderStage324; ActorsShim324V; QA-VFX-01; QA-CON-05
- **How:** Owner rule "characters must not glow" and brief 4.4 ban Highlight on actors; the 323 shim and `UltimateClient101` already destroy Highlights on doubles and hide external ones. No Highlight is created for the silhouette or the aura (the rim comes from light, FX-AURA-RIM). A Highlight left on a double would also break the dark-silhouette read of S02/S03.
- **Check:** QA-VFX-01 (census: 0 Highlight under our folders and doubles)

## Documents\environment

### L09-0006 · S01–S12, FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\environment\atmosphere.md`
- **Gist:** Guide to Atmosphere: Density obscures objects, Offset sets sky silhouette, Haze and Color tint the air, Glare and Decay only act around the sun.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; FX-AURA-HAZE; C4; VaderStage324; QA-LIF-02; QA-VFX-06
- **How:** The hall's depth comes from `Atmosphere.Density` (brief 4.4) on an Atmosphere we create after parking the map's, exactly as 323. Glare and Decay need a sun and Haze is mostly horizon-visible, so in a closed sunless corridor only Density and Color matter: Color must be near black (≤ 20, 18, 22) or the density veil lifts the blacks and greys the silhouette. Glare 0, Haze ≤ 0.5.
- **Check:** QA-LIF-02 (Atmosphere restored by reference); QA-VIS (S02 blacks stay black)

### L09-0007 · S01–S12, global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\environment\lighting.md`
- **Gist:** Guide to the Lighting service's colour, intensity, shadow, appearance and environment properties with example values for each.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324; QA-LIF-02; QA-VFX-06
- **How:** Defines the dark-hall writes: `Ambient` and `OutdoorAmbient` ≤ (20, 18, 22), `ExposureCompensation` ≤ 0 (C4 picks the value; −1 halves exposure), `EnvironmentDiffuseScale` 0 so the map's sky cannot fill the corridor, `EnvironmentSpecularScale` low so steel glints come only from strobes and the blade. `ShadowSoftness` is only valid in the Realistic style; `LightingStyle` is read, not changed (L09-0040). Every written property joins the 323 save/restore list.
- **Check:** QA-LIF-02 (Lighting equals the snapshot after teardown)

## Documents\reference\engine\classes

### L09-0008 · S01–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Atmosphere.md`
- **Gist:** Class reference for Atmosphere's six properties (Color, Decay, Density, Glare, Haze, Offset); fog properties are hidden while an Atmosphere exists.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324; QA-LIF-02
- **How:** Because Lighting fog is inert while any Atmosphere is parented to Lighting, the stage must not rely on `FogEnd` for the dark-end fade: depth fall-off is `Atmosphere.Density` plus the strobe pattern. When restoring, the map's Atmosphere goes back by reference (323 parks it) and fog values are restored even though they were hidden.
- **Check:** QA-LIF-02

### L09-0009 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AtmosphereSensor.md`
- **Gist:** A physics sensor that reports air density and relative wind velocity at its position.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — an aerodynamics sensor; the cutscene runs no physics simulation and reads no wind.
- **Check:** —

### L09-0010 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AudioEqualizer.md`
- **Gist:** Three-band equaliser for the wire-based advanced audio graph, with Input/Output pins and movable crossovers.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire-graph audio; the `CinemaCues264` bank plays legacy `Sound` objects, whose equaliser is EqualizerSoundEffect (L09-0018).
- **Check:** —

### L09-0011 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AudioReverb.md`
- **Gist:** Reverb processor for the advanced audio wire graph with decay, density, diffusion, delays, shelf and wet/dry levels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire-graph audio; the Sound-based equivalent is ReverbSoundEffect (L09-0027).
- **Check:** —

### L09-0012 · S02–S12, FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Beam.md`
- **Gist:** Full Beam class reference: it renders only as a Workspace descendant with both attachments in Workspace; members cover colour, width, segments, texture, light blending and z-offset.
- **Verdict:** APPLIED
- **Applies to:** S02–S12; FX-BLADE; FX-IGNITE; FX-BOLT; FX-DEFLECT; FX-DEACTIVATE; C4; VaderFX324; QA-VFX-01; QA-VFX-06; QA-CAM-11
- **How:** Blade and bolt Beams live under our Workspace folder at O, with attachments on the welded hilt (blade) or on anchored bolt carriers. `LightEmission` does not light the world, so the blade's red light is a separate PointLight (FX-AURA-RIM, L09-0026). Segments must be ≥ keypoints − 1 for the blade's transparency/colour sequences. Core and glow layers between the same attachments are separated with `ZOffset`. Ignition is the tip attachment moving out over 0.18 s; retraction the reverse over 0.15 s; `Enabled` false outside 4.30–22.95.
- **Check:** QA-VFX-01; QA-VFX-08 (blade light alive while on); QA-CAM-11

### L09-0013 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\BloomEffect.md`
- **Gist:** Bloom makes bright colours glow; several BloomEffects compose; it only works enabled under Lighting or the camera and varies by quality level.
- **Verdict:** APPLIED
- **Applies to:** global; FX-BLADE; C4; VaderDirector324; QA-VFX-04; QA-VFX-06
- **How:** Our bloom copies 323 (`Intensity 0.3, Size 22, Threshold 1.25`), parented to Lighting. Because blooms compose, the map's own BloomEffect must be parked or disabled during the cut, or its lower threshold makes the red blade bleed (owner: no heavy bloom). Threshold 1 means only pure white blooms, so ≥ 1.25 keeps the pale-red core from flaring.
- **Check:** QA-VFX-04 (bloom threshold ≥ 1.25 including any composed map bloom); QA-VFX-06

### L09-0014 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\CacheableContentProvider.md`
- **Gist:** Internal caching base class for the mesh, HSR, SLIM and solid-model content services; not used directly.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — internal service; preloading goes through ContentProvider (L09-0016).
- **Check:** —

### L09-0015 · S01–S12, GRADE-PRESSURE
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ColorCorrectionEffect.md`
- **Gist:** Colour correction with Brightness (−1 black to 1 white), Contrast, Saturation (−1 grey) and multiplicative TintColor; several effects compose.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; GRADE-PRESSURE; FX-PUSH; FX-CATCH; C4; VaderDirector324; QA-VFX-02; QA-LIF-02
- **How:** GRADE-PRESSURE is one CC under Lighting: Contrast up, Saturation down, Brightness −0.02 per exhale while he is close; the push and catch pulses ride the same instance. Because CCs compose, the map's weather grade (which `UltimateClient101` already detects) must be disabled for the cut, or our −0.02 dip stacks on an unknown base. TintColor is multiplicative: a red tint would crush the cold door spill, so the grade avoids tint and lets lights carry colour.
- **Check:** QA-VFX-02; QA-LIF-02

### L09-0016 · S00, S02, FX-BLADE
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ContentProvider.md`
- **Gist:** Assets stream on demand; PreloadAsync yields until listed instances' content loads, reports per-asset status, never errors; texture packs are not preloadable.
- **Verdict:** APPLIED
- **Applies to:** S00; S02; FX-BLADE; FX-AURA-HAZE; AU-HUM; C7; VaderDirector324; QA-LIF-01; QA-LIF-06
- **How:** The director preloads the blade/bolt/haze textures and the cue sounds under the S00 black (323 does it in `pcall`). PreloadAsync can yield past the brief's 1.00 s readiness cap, so it runs in its own thread and readiness gives up at 1.00 s; unloaded items are reported, not awaited. This matters most for the blade: an unloaded Beam texture renders as a solid line (L09-0119), which is exactly v264's "tube" fault.
- **Check:** QA-LIF-01; QA-LIF-06; QA-VIS (ignition still)

### L09-0017 · S01–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\DepthOfFieldEffect.md`
- **Gist:** Depth of field blurs near and far fields around a focus distance and in-focus radius; it may render differently on low-end devices.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; S07 (T3 out of focus); C1; C4; VaderDirector324; QA-VIS
- **How:** The director's DOF is the 323 instance (Far/Near 0 by default, FocusDistance/InFocusRadius driven per shot by C1). S07's "T3 falls behind him out of focus" and S06's background softening are DOF values, not blur particles. Because low-end devices may not render it, no beat's legibility may depend on DOF alone.
- **Check:** QA-VIS (effects-off pass also on Low quality)

### L09-0018 · AU-BREATH, AU-HUM
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\EqualizerSoundEffect.md`
- **Gist:** Three-band equaliser for a Sound or SoundGroup: Low 0–400 Hz, Mid 400–4000 Hz, High above 4000 Hz, each −80 to +10 dB.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; AU-HUM; C5; CinemaCues264.Q.Vader324; QA-AUD-01
- **How:** The breath approximation (no breathing asset: `B.vaderBreath = nil`) is a bank layer such as slowed `steam`/`airyHum` through an EqualizerSoundEffect: High cut hard (about −20 to −30 dB) to remove hiss, Mid lifted a few dB for the mask-resonance band, Low trimmed so it does not muddy the hum bed. The same effect on the hum bed (Low +3..+6) gives the rising proximity weight without a louder sample.
- **Check:** QA-AUD-01 (bank ids only); listening pass (C5 §8)

### L09-0019 · FX-STROKE, FX-IMPACT-WALL
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Explosion.md`
- **Gist:** Explosion instances push parts, break joints and welds and kill unshielded Humanoids within BlastRadius; the visual is fixed-size; they auto-unparent after detonating.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-STROKE; FX-IMPACT-WALL; C4; VaderFX324; QA-CON-05; QA-VFX-01
- **How:** No Explosion instance anywhere in the cut: it would break the doubles' and troopers' joints (and could kill a real Humanoid if one sat inside the radius), and its stock visual is a white blast (owner: no blinding white). Impact sparks, embers and smoke are ParticleEmitter bursts (L09-0059 recipe).
- **Check:** QA-CON-05 / QA-VFX-01 (census: 0 Explosion instances)

### L09-0020 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Highlight.md`
- **Gist:** Highlight class reference: outline and fill over an adornee, depth modes, a 255-slot client limit, disabled instances still holding a slot.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the no-Highlight rule is carried at L09-0005; this page adds only the slot cap, which never matters when we create none.
- **Check:** QA-VFX-01

### L09-0021 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\HSRDataContentProvider.md`
- **Gist:** Internal service caching hidden-surface-removal data for layered clothing; not usable by developers.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — engine-internal; nothing for the cut to call.
- **Check:** —

### L09-0022 · S01–S12, FX-AURA-FLICKER
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Lighting.md`
- **Gist:** Lighting service reference: ambient, colour shifts, exposure, fog, shadows, style, time of day; light Range is always clamped to 120; Technology is Roblox-script-only.
- **Verdict:** CONSTRAINT
- **Applies to:** S01–S12; FX-AURA-FLICKER; C4; C7; VaderStage324; QA-LIF-02; QA-LIF-03
- **How:** Three hard facts for C4/C7. (1) `Technology` has RobloxScriptSecurity for **read and write**: the stage may not read it for the snapshot nor set it; "Lighting.Technology handling" (chapter plan C4 §4) means read `LightingStyle` instead and design for both styles. (2) Every PointLight/SpotLight/SurfaceLight `Range` clamps at 120 (the hall is 89 long; the door spill reaching z −36 needs ≈ 81, fine). (3) With `GlobalShadows` false, `OutdoorAmbient` is ignored and `Ambient` applies everywhere; set both dark so either map setting gives the same hall.
- **Check:** QA-LIF-02; QA-LIF-03 (no error from a Technology read during interrupts)

### L09-0023 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\MeshContentProvider.md`
- **Gist:** Internal service that fetches, parses and caches meshes; not usable by developers.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — engine-internal; the hilt and dressing meshes already exist in the place.
- **Check:** —

### L09-0024 · K-01, K-05, T1–T5
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Motor6D.md`
- **Gist:** Motor6D joins two parts animatably via Transform; upgraded R15 avatars spawn with AnimationConstraint instead, so code assuming Motor6D finds no joints.
- **Verdict:** CONSTRAINT
- **Applies to:** K-01; K-05; T1–T5; C3; C7; ActorsShim324V; VaderChoreography324; QA-ANI-10; QA-LIF-01
- **How:** The 323 double pipeline collects each joint's `C0/C1` (flagging `IsA("Motor6D")`) and poses anchored parts by CFrame. A target whose avatar uses the Avatar Joint Upgrade carries AnimationConstraints, which have no `C0/C1`: the double would bind no joints and K-01/K-05 would fail silently. C7 adds a bind-time check (count of bound joints = 5 for R6) with the brief 9.7 fallback; trooper rigs from `StarterCharacter` are R6 and unaffected.
- **Check:** QA-LIF-01; QA-ANI-10 (scales sweep reports bound-joint count)

### L09-0025 · FX-AURA-HAZE, FX-DEFLECT, FX-STROKE, FX-PUSH, FX-CATCH
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ParticleEmitter.md`
- **Gist:** Full ParticleEmitter reference: emits from a part or attachment, Rate or Emit, lifetime-driven colour/size/squash, drag, acceleration, flipbooks, light blending, time scale.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; FX-MUZZLE; FX-DEFLECT; FX-IMPACT-WALL; FX-PIN; FX-PUSH; FX-CATCH; FX-HOLD; FX-STROKE; FX-FINAL; C4; VaderFX324; QA-VFX-03; QA-VFX-04; QA-VFX-07; QA-VFX-08
- **How:** The governing facts for the aura: with `LightEmission > 0` dark colours turn transparent, so the near-black haze must use `LightEmission = 0`; `LightInfluence` defaults to 0 under `Instance.new` (self-lit), so the haze sets it explicitly near 1, making it black in darkness and visible only where the blade and strobes light it, which is the brief's "lit red by the blade". `Squash` (negative = wide) gives spark streaks; `Brightness` acts only at LightInfluence 0 (sparks). `TimeScale` 0–1 carries the τ rate (L09-0260). Emitters parent to attachments so direction comes from attachment orientation.
- **Check:** QA-VFX-08 (haze visible in S02–S12); QA-VFX-07 (spark hue 20–50°); QA-VFX-04

### L09-0026 · FX-AURA-RIM, FX-BLADE
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\PointLight.md`
- **Gist:** PointLight emits spherically from its parent part's position or attachment's world position; it lights only as a direct child of a part or attachment in Workspace.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-RIM; FX-BLADE; FX-MUZZLE; FX-STROKE; E1–E8 strobes; C4; VaderFX324; VaderStage324; QA-VFX-04; QA-VFX-08
- **How:** The blade light is a red PointLight parented directly to a mid-blade Attachment on the hilt (not to the hilt part, whose position is the grip), so it rides the blade; during ignition that attachment's Position follows half the current length. Brightness ≤ 2 with the ±12 % 7–11 Hz flicker; Range C4. Emergency lamps E1–E8 keep v120's PointLights. This page omits Brightness/Shadows (inherited from Light, not in the batch): `Shadows = false` on every FX light, as 323 does.
- **Check:** QA-VFX-04 (≤ 8 lights, ≤ 3 FX, brightness ≤ 2); QA-VFX-08

### L09-0027 · AU-BREATH, FX-BOLT
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ReverbSoundEffect.md`
- **Gist:** Reverb for a Sound or SoundGroup: DecayTime 0.1–20 s, Density and Diffusion 0–1, DryLevel and WetLevel −80 to +10 dB.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; AU-HUM; bolt fire and deflection cues; C5; CinemaCues264.Q.Vader324; QA-AUD-01
- **How:** The steel corridor's tail is a ReverbSoundEffect on our cue group, not the global AmbientReverb (L09-0349): DecayTime about 1.2–1.8 s (a hard metal hall), Diffusion high so bolt echoes blend, WetLevel well below Dry on the breath so the in/out rhythm stays crisp. The tail must be short enough that the hush before 19.30 is real silence.
- **Check:** QA-AUD-03 (beds silent in [19.18, 19.30), reverb tail included)

### L09-0028 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\RunService.md`
- **Gist:** RunService reference: context tests (client, server, Studio, edit), the frame events, render-step binding by priority, and simulation run/pause/stop controls.
- **Verdict:** APPLIED
- **Applies to:** global; C7; UltimateClient101; VaderDirector324; VaderUltPreview324; QA-FPS-01; QA-LIF-03
- **How:** The cut runs inside `UltimateClient101`'s existing `BindToRenderStep("UltimateDirector101", Camera + 20)`: per frame t → τ → stage → actors → camera → FX, all before the frame renders, so all work must fit the 0.6 ms average budget (render waits on bound code). Same-priority bindings run in random order, so nothing of ours may depend on order against another binding at Camera + 20. `IsStudio`/`IsEdit` gate the Edit-mode harness; Run/Pause/Stop are plugin-only and never called (owner rule: agents never start Play).
- **Check:** QA-FPS-01; QA-LIF-03; brief 9.8 timings

### L09-0029 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SelectionHighlightManager.md`
- **Gist:** Studio-only service drawing selection outlines for the user and Team Create collaborators.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — editor chrome, not runtime; no effect on the cut.
- **Check:** —

### L09-0030 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SlimContentProvider.md`
- **Gist:** Internal service fetching and caching SLIM model representations and level-of-detail metadata.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — engine-internal model streaming; nothing to call.
- **Check:** —

### L09-0031 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SolidModelContentProvider.md`
- **Gist:** Internal content provider for preloading solid models; no developer functionality.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — engine-internal; the hall is built from Parts at runtime.
- **Check:** —

### L09-0032 · AU-BREATH, AU-HUM, AU-*
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Sound.md`
- **Gist:** Sound reference: 3D when parented to a part or attachment (distance and Doppler from the listener), global otherwise; playback speed, regions, looping, loading state.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; AU-HUM; all AU cues; C5; CinemaCues264.Q.Vader324; QA-AUD-01; QA-AUD-04
- **How:** Cues are global (not parented to parts) so their level does not jump at every cut: the listener is the camera, which cuts across the hall. `PlaybackSpeed` changes speed and pitch together (no time-stretch), so the breath's 1.2 s in / 1.6 s out is fitted from `TimeLength` with an acceptable pitch, and slow motion uses pre-slowed copies rather than live speed changes. `PlaybackRegion` (with `PlaybackRegionsEnabled`) carves inhale/exhale segments out of a longer bank sound.
- **Check:** QA-AUD-01; QA-AUD-04 (one-shots within one frame); QA-AUD-05

### L09-0033 · AU-BREATH
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SoundEffect.md`
- **Gist:** Base class of the Sound effects (chorus, compressor, distortion, echo, equaliser, flange, pitch shift, reverb, tremolo); several stack on one Sound or group in Priority order.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; AU-HUM; C5; CinemaCues264.Q.Vader324
- **How:** The breath chain is ordered with explicit Priority (equaliser first, then reverb) because equal priorities run in undetermined order. The list names PitchShiftSoundEffect and TremoloSoundEffect, which exist but have no page in this batch: C5 may use PitchShift to restore pitch on slowed copies and Tremolo is not used (a mechanical wobble would cheapen the breath).
- **Check:** listening pass (C5 §8)

### L09-0034 · AU-*
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SoundGroup.md`
- **Gist:** SoundGroup multiplies the volume of member Sounds and applies its child effects to them; membership is the Sound's SoundGroup property, not parenting.
- **Verdict:** APPLIED
- **Applies to:** AU-*; C5; CinemaCues264.Q.Vader324; QA-AUD-03; QA-LIF-02
- **How:** If C5 uses a `Vader324` group for the breath/reverb chain or the slow-motion duck, each cue Sound must be assigned via `Sound.SoundGroup` (parenting under the group does nothing) and the group is created and destroyed by us, never an edit of a shared group. Group volume × sound volume is the effective level, so the hush at 19.18 can be a group volume of 0.
- **Check:** QA-AUD-03; QA-LIF-02 (no group left behind)

### L09-0035 · AU-*
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SoundService.md`
- **Gist:** SoundService reference: global ambient reverb preset, Doppler and rolloff scales, listener selection, local playback, plus advanced-audio switches.
- **Verdict:** CONSTRAINT
- **Applies to:** AU-*; C5; CinemaCues264.Q.Vader324; QA-LIF-02
- **How:** `AmbientReverb` applies to every Sound in the experience (other players' combat and voice too) and the listener defaults to the current camera. So the cut never writes AmbientReverb, DopplerScale, RolloffScale or the listener; the hall's acoustics live on our own Sounds (L09-0027). With the camera at O, map sounds attenuate naturally; that is expected, not a bug.
- **Check:** QA-LIF-02 (SoundService properties unchanged)

### L09-0036 · S01, S04, S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SpotLight.md`
- **Gist:** SpotLight emits a cone (Angle, Range) from a part face or an attachment axis, where −Z is the attachment's front.
- **Verdict:** APPLIED
- **Applies to:** S01; S04; S12; the door spill; C4; VaderStage324; QA-VFX-04
- **How:** The cold door spill (the only shadowed light, brief 4.4) is a SpotLight on an attachment in the vestibule aimed −z through the 0.6-stud crack; with an attachment parent the cone points along the attachment's −Z, so the attachment is oriented to face down the corridor. Angle narrow (C4; the crack defines the slit, the cone just must cover it), Range ≤ 120 (L09-0022).
- **Check:** QA-VFX-04; QA-VIS (S01 rims the defenders)

### L09-0037 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SunRaysEffect.md`
- **Gist:** Sun rays render a halo around the sun shaped by occluders; only under Lighting or the camera; may not render on low-end devices.
- **Verdict:** APPLIED
- **Applies to:** global; C4; VaderStage324; QA-LIF-02
- **How:** Chapter plan C4 §7 says "SunRays off": the map's SunRaysEffect is disabled (and restored) for the cut. Inside the closed hall the sun is occluded anyway, but disabling removes any halo leak at the door crack or through a missing ceiling face.
- **Check:** QA-LIF-02

## Documents\reference\engine\enums

### L09-0038 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ExplosionType.md`
- **Gist:** Enum choosing whether an Explosion craters terrain.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Explosion is banned in the cut (L09-0019) and the hall has no terrain.
- **Check:** —

### L09-0039 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\HighlightDepthMode.md`
- **Gist:** Enum for whether a Highlight draws on top of occluders or only where visible.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight is used (L09-0005).
- **Check:** —

### L09-0040 · S01, S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\LightingStyle.md`
- **Gist:** LightingStyle enum: Realistic (most advanced lights and shadows) or Soft (flat, retro look with softer lights and shadows).
- **Verdict:** CONSTRAINT
- **Applies to:** S01; S12; the door spill; C4; C7; VaderStage324; QA-VIS
- **How:** The map's style is read, never changed (changing a place-wide render style mid-match is out of scope and Technology is unreadable, L09-0022). Under Soft the door spill's local shadows may not draw; S01's silhouettes then rely on rim and backlight, not cast shadows. G1 records the live style and C4 states both looks.
- **Check:** QA-VIS (S01 and S12 stills under the live style)

### L09-0041 · FX-PUSH, FX-CATCH, FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleEmitterShape.md`
- **Gist:** Emitter shapes: Box, Sphere, Cylinder, Disc.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; FX-CATCH; FX-PUSH; C4; VaderFX324
- **How:** Disc at his feet for the ground mist (FX-AURA-HAZE), Disc on the palm attachment for the K-01 ring burst, Cylinder along the corridor for the push wave's floor dust; Box for ceiling dust at the pin.
- **Check:** QA-VIS

### L09-0042 · FX-CATCH, FX-PUSH
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleEmitterShapeInOut.md`
- **Gist:** Whether shaped emitters push particles outward, inward or both; default Outward.
- **Verdict:** APPLIED
- **Applies to:** FX-CATCH; FX-PUSH; FX-HOLD; C4; VaderFX324
- **How:** Outward for the catch ring and push dust (power leaving the palm); Inward for FX-HOLD's strain shimmer around the suspended opponent, so the hold reads as pressure closing on them.
- **Check:** QA-VIS (clash frame and S09)

### L09-0043 · FX-CATCH, FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleEmitterShapeStyle.md`
- **Gist:** Emit from the whole volume of the shape (default) or only its surface.
- **Verdict:** APPLIED
- **Applies to:** FX-CATCH; FX-AURA-HAZE; C4; VaderFX324
- **How:** Surface on the K-01 ring so the ring is a clean expanding edge; Volume for haze so it fills the space around his legs and cape.
- **Check:** QA-VIS

### L09-0044 · FX-IMPACT-WALL, FX-STROKE
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleFlipbookLayout.md`
- **Gist:** Flipbook layouts None, 2×2, 4×4, 8×8 or a custom grid.
- **Verdict:** APPLIED
- **Applies to:** FX-IMPACT-WALL; FX-STROKE; FX-FINAL; C4; VaderFX324; QA-VFX-01
- **How:** Smoke puffs and embers that use `VFXTextures181` flipbooks set the layout matching the sheet (323 does `Enum.ParticleFlipbookLayout[...]`); the layout must divide the 1024 sheet exactly (L09-0046).
- **Check:** QA-VFX-01

### L09-0045 · FX-IMPACT-WALL, FX-STROKE
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleFlipbookMode.md`
- **Gist:** Flipbook modes Loop, OneShot (frame rate set by lifetime), PingPong, Random.
- **Verdict:** APPLIED
- **Applies to:** FX-IMPACT-WALL; FX-STROKE; C4; VaderFX324; QA-VFX-03
- **How:** OneShot for smoke puffs so the animation spans exactly the particle's life and therefore follows TimeScale in slow motion; Random for the faint final motes (FX-FINAL).
- **Check:** QA-VFX-03

### L09-0046 · FX-IMPACT-WALL, FX-STROKE, FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleFlipbookTextureCompatible.md`
- **Gist:** Engine-set compatibility state: flipbook playback needs a 1024×1024 texture, otherwise it is marked NotCompatible and flipbook playback is suppressed.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-* using flipbooks; C4; C7; VaderFX324; QA-VFX-01; QA-VIS
- **How:** Any flipbook row may only use a `VFXTextures181` sheet confirmed 1024×1024; a smaller sheet silently plays as a static image (smoke that does not evolve). G1 reads each candidate's compatibility state before C4's PRESETS are frozen. No new sheet may be uploaded to fix it.
- **Check:** QA-VFX-01; QA-VIS

### L09-0047 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ReservedHighlightId.md`
- **Gist:** Enum of Studio-reserved Highlight roles (selection, hover, active, CSG).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio-internal Highlight roles; no Highlight is used.
- **Check:** —

### L09-0048 · AU-*
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ReverbType.md`
- **Gist:** Reverb presets for SoundService ambient reverb, including Hallway, StoneCorridor and Hangar; some presets reportedly have no audible effect.
- **Verdict:** REFERENCE
- **Applies to:** AU-*; C5
- **How:** Hallway or StoneCorridor are the natural acoustic targets, but they apply only through the global AmbientReverb (L09-0035), which the cut does not touch. C5 uses them as a listening reference when tuning the per-cue ReverbSoundEffect.
- **Check:** listening pass

## Documents\resources\beyond-the-dark

### L09-0049 · AU-BREATH, AU-HUM, S01–S12
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\resources\beyond-the-dark\sound-design.md`
- **Gist:** Roblox's own spaceship showcase audio: a 2D bed plus 3D spot ambiences, layered loops for variety, pitched-down sources with reverb for scale, EQ and sidechain ducking.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; AU-HUM; S01–S12; C5; CinemaCues264.Q.Vader324; QA-AUD-05
- **How:** The most directly transferable audio page in the batch: a starship interior built from a 2D bed (our ship hum and tension bed), pitched-down everyday recordings plus reverb to imply mass (the method for the breath and Force thumps from bank sounds), EQ to remove highs (L09-0018), and two loops of coprime length for free variation (the hum bed: two bank loops so the 25 s never audibly repeats). Sidechain ducking is how VO, if C5 chooses a line, sits over the breath without overlapping its peaks.
- **Check:** QA-AUD-05; listening pass

## Documents\sound

### L09-0050 · AU-BREATH, AU-HUM
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\sound\dynamic-effects.md`
- **Gist:** Overview of the Sound effects (equaliser, compressor, reverb, chorus, distortion, echo, flange, pitch shift, tremolo) with typical uses.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; AU-HUM; slow-motion treatment; C5; CinemaCues264.Q.Vader324
- **How:** Confirms PitchShiftSoundEffect changes pitch without changing speed: the slow-motion window (rate 0.2) can play a bed at reduced PlaybackSpeed and pitch it back up partially, so "slowed low copies" stay musical. Flange on a bank hum is the documented sci-fi engine trick for AU-HUM's bed; chorus is avoided on the breath (it would read as several breathers).
- **Check:** listening pass

### L09-0051 · AU-*
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\sound\groups.md`
- **Gist:** SoundGroups as mixers: assignment by property, nesting, volume multipliers, and ducking with a sidechained compressor; groups are now discouraged in favour of audio objects.
- **Verdict:** APPLIED
- **Applies to:** AU-*; C5; CinemaCues264.Q.Vader324; QA-AUD-03; QA-AUD-05
- **How:** If `CinemaAudio264` already routes cues without groups, C5 keeps that; a `Vader324` group is added only for the breath/reverb chain and the slow-motion duck, created and destroyed by our module. Compressor sidechain attack/release 0.001–1 s gives the duck of the beds under the clash slow-motion and under any VO line.
- **Check:** QA-AUD-03; QA-AUD-05

### L09-0052 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\sound\index.md`
- **Gist:** Landing page summarising sound objects, groups and dynamic effects and pointing at the newer audio objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — its content is carried in full at L09-0050, L09-0051 and L09-0053.
- **Check:** —

### L09-0053 · AU-*, AU-BREATH
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\sound\objects.md`
- **Gist:** Where a Sound lives decides how it is heard (part surface, single point, or global); rolloff modes; PlaybackSpeed 2 = one octave up, 0.5 = one octave down.
- **Verdict:** APPLIED
- **Applies to:** AU-*; AU-BREATH; C5; CinemaCues264.Q.Vader324; QA-AUD-04
- **How:** Cues are global sounds (no positional jumps at cuts, L09-0032). The octave rule sizes the breath fit: fitting a 2.0 s source to the 1.6 s exhale needs speed 1.25 (≈ +4 semitones), acceptable; a slow-motion copy at 0.2 would drop 2.3 octaves, so slow-motion layers come from different, already-low bank sounds. Volume above 2 is rarely needed; loud bank sources stay ≤ 1.
- **Check:** QA-AUD-04; listening pass

## Documents\tutorials\curriculums\core\building

### L09-0054 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\core\building\customize-global-lighting.md`
- **Gist:** Island-sample lesson setting ambient, colour shift, latitude, clock and Atmosphere density/offset for a cool ocean daylight look.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — outdoor daylight values for another sample; our dark-hall values come from L09-0007 and C4.
- **Check:** —

## Documents\tutorials\use-case-tutorials\lighting

### L09-0055 · FX-AURA-FLICKER, S01, E1–E8
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\lighting\create-flickering-lights.md`
- **Gist:** Flicker technique: a brightness NumberSequence sampled over a loop duration every frame, multiplying light brightness, beam brightness and bulb colour together.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-FLICKER; S01 (panels dying); E1–E8; FX-AURA-RIM; C4; VaderStage324; VaderFX324; QA-VFX-03; QA-FPS-03
- **How:** Adopt the shape (curve × base brightness, applied to the light and to its emissive lens together so lamp and light never disagree) but not the clock: the tutorial samples `Heartbeat` wall time, while our strobes and panel deaths are pure functions of real t sampled on the render step, so 30/60/144 Hz and random-order sampling agree. The blade's ±12 % 7–11 Hz flicker is the same pattern on the blade PointLight.
- **Check:** QA-VFX-03; QA-FPS-03 (random-order sampling)

### L09-0056 · S01–S12, FX-AURA-RIM
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\lighting\enhance-indoor-environments.md`
- **Gist:** Realistic-style interior lighting: walls at least 1 stud thick to stop outdoor light leaking, point lights costlier than other types, exposure compensation versus brightness, spot, point and surface light recipes.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; FX-AURA-RIM; the door spill; C4; C7; VaderStage324; QA-VFX-04
- **How:** Two facts for the hall: (1) Realistic lighting detects interiors from enclosing parts; walls, ceiling and floor of the v120 hall must be ≥ 1 stud thick (G1 measures the copied builder) or sky light leaks into the "dark" corridor. (2) PointLights cost more than spot or surface lights on low-end devices, so the ≤ 8 live-light budget favours SpotLight for the door spill and bank-level SurfaceLights for the panels. Exposure, not Lighting.Brightness, sets the overall darkness (it keeps contrast).
- **Check:** QA-VFX-04; QA-VIS (no leak in S02 black)

### L09-0057 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\lighting\enhance-outdoor-environments.md`
- **Gist:** Realistic-style outdoor lighting: time of day, skybox, atmosphere density, haze and colour, and a shadowed point light.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — exterior daylight and sky work; the hall is enclosed and sunless (brief 4.4).
- **Check:** —

### L09-0058 · E1–E8, S01, FX-AURA-FLICKER
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\lighting\light-with-props.md`
- **Gist:** Prop lighting: Neon makes a part look lit but emits nothing; point, spot (Angle up to 180) and surface lights (Angle 0 straight out to 180) with face selection.
- **Verdict:** APPLIED
- **Applies to:** E1–E8; ceiling panels P1…; S01; FX-AURA-FLICKER; C4; VaderStage324; QA-VFX-04
- **How:** Each emergency lamp is a Neon lens (visible strobe) plus a light (actual illumination), driven by one curve. The ceiling panels' SurfaceLights light from the whole face; one SurfaceLight per **bank** on a long bank part keeps the look with 5 lights instead of one per panel. Proposal for C4: the v120 hall carries one SurfaceLight per panel (z −32…42 every 4 ≈ 19) plus 8 lamp PointLights, a spill and a beacon, which exceeds the brief's ≤ 8 live lights; collapse panels to 5 bank lights that die at 1.10…2.70, run E1–E8 as Neon lenses with at most 4 real PointLights alive (nearest the lens) after 2.50, and drop the beacon light.
- **Check:** QA-VFX-04 (≤ 8 alive at every frame, census over t)

## Documents\tutorials\use-case-tutorials\vfx

### L09-0059 · FX-DEFLECT, FX-STROKE, FX-IMPACT-WALL
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\vfx\use-particles-for-explosions.md`
- **Gist:** Burst recipe: a disabled emitter fired with Emit(count); sparks with Drag 10, Lifetime 0.2–0.6, Speed 20–40, Spread 180, colour and fade sequences.
- **Verdict:** APPLIED
- **Applies to:** FX-DEFLECT; FX-STROKE; FX-IMPACT-WALL; K-02; K-05; C4; VaderFX324; QA-VFX-04; QA-VFX-07
- **How:** Starting values for the deflection and stroke sparks: disabled emitter, `Emit(n)` at D1–D5 and K-05, short life 0.2–0.6 s, high speed with Drag ≈ 10 so they stop fast (owner: quick dissipation), but a cone (Spread ~40–70°) along the blade's deflection normal rather than 180°, and orange-yellow hues (QA-VFX-07). The tutorial's texture id is not on our allow-list; use `VFXTextures181`. Its kill-on-touch script is irrelevant.
- **Check:** QA-VFX-07; QA-VFX-04 (burst counts inside ≤ 600)

## Documents\workspace\camera

### L09-0060 · S00–S12, CAM-PRESSURE
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\workspace\camera\index.md`
- **Gist:** Camera guide: player camera settings, and for scripted cameras set CameraType Scriptable and drive CFrame, FieldOfView and Focus, updating Focus every frame.
- **Verdict:** APPLIED
- **Applies to:** S00–S12; CAM-PRESSURE; C1; VaderDirector324; QA-CAM-01; QA-LIF-02
- **How:** The director (323 copy) sets `CameraType = Scriptable`, CFrame, FieldOfView and `Focus` every render step and restores the saved type, subject, FOV and focus. The guide's reason for Focus each frame ("visuals are more detailed close to the focus point") makes Focus a content decision, not bookkeeping (L09-0135).
- **Check:** QA-LIF-02; QA-CAM-01

## Indexes

### L09-0061 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Indexes\sound.md`
- **Gist:** Four-link index to the sound creator guides.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — links only; the pages are carried at L09-0050 to L09-0053.
- **Check:** —

## Symbols\classes\Atmosphere

### L09-0062 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Color - property.md`
- **Gist:** Atmosphere hue, best combined with raised Haze.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324; QA-VIS
- **How:** Near black (≤ 20, 18, 22) so Density deepens the dark rather than greying it (L09-0006).
- **Check:** QA-VIS (S02 blacks)

### L09-0063 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Decay - property.md`
- **Gist:** Hue away from the sun; needs Haze and Glare above 0.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sun-relative colour; the hall is sunless and Glare stays 0.
- **Check:** —

### L09-0064 · S01–S12, FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Density - property.md`
- **Gist:** Amount of air particles obscuring objects; affects the sky only through objects.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; FX-AURA-HAZE; C4; VaderStage324; QA-VIS
- **How:** The corridor's depth fall-off toward the dark end (brief 4.4); C4 picks the value (323 used 0.30 outdoors), checked against the blacks.
- **Check:** QA-VIS

### L09-0065 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Glare - property.md`
- **Gist:** Glow around the sun; needs Haze above 0.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no sun in the hall; set 0 and left there.
- **Check:** —

### L09-0066 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Haze - property.md`
- **Gist:** Haziness above the horizon and into the distance.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324
- **How:** Kept low (≤ 0.5); the visible haze around him is particles (FX-AURA-HAZE), not this global value.
- **Check:** QA-VIS

### L09-0067 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Offset - property.md`
- **Gist:** Light transmission between camera and sky background; low values can ghost the skybox through objects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no sky is visible inside the closed hall; the 323 default value is kept.
- **Check:** —

## Symbols\classes\Attachment

### L09-0068 · FX-DEFLECT, FX-MUZZLE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\Axis - property.md`
- **Gist:** Unit X axis of the attachment; with SecondaryAxis it defines orientation.
- **Verdict:** APPLIED
- **Applies to:** FX-DEFLECT; FX-MUZZLE; C4; VaderFX324
- **How:** Emitters on attachments emit along attachment orientation; deflection spark attachments are aimed along each bolt's outgoing direction (brief 9.3 bolts.outDir).
- **Check:** QA-VIS (each deflection still)

### L09-0069 · FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\CFrame - property.md`
- **Gist:** The attachment's offset CFrame relative to its parent; mirrors Position and Orientation.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-IGNITE; FX-BOLT; C4; VaderFX324
- **How:** Blade tip attachment CFrame = hilt emitter offset × (0, on·L, 0) along the hilt axis per frame, from the brief 9.3 `blade` track.
- **Check:** QA-ANI-12 (blade line)

### L09-0070 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\GetConstraints - method.md`
- **Gist:** Returns constraints using this attachment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no physical constraints; the hilt is welded and everything is anchored.
- **Check:** —

### L09-0071 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\Orientation - property.md`
- **Gist:** Attachment orientation relative to its parent in Z, X, Y order.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — orientation is set through CFrame (L09-0069); Euler fields are not used.
- **Check:** —

### L09-0072 · FX-BLADE, FX-AURA-RIM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\Position - property.md`
- **Gist:** Positional offset in the parent's local space; mirrors the CFrame translation.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-AURA-RIM; C4; VaderFX324
- **How:** The blade-light attachment's Position tracks half the current blade length so the red light grows out with the ignition (L09-0026).
- **Check:** QA-VFX-08

### L09-0073 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\Rotation - property.md`
- **Gist:** Deprecated rotation field superseded by Orientation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; never written.
- **Check:** —

### L09-0074 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\SecondaryAxis - property.md`
- **Gist:** Unit Y axis, re-projected orthogonal to Axis.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — orientation is set as one CFrame (L09-0069), avoiding the re-projection surprise.
- **Check:** —

### L09-0075 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\Visible - property.md`
- **Gist:** When true the attachment renders as a small green sphere in play.
- **Verdict:** CONSTRAINT
- **Applies to:** global; VaderFX324; VaderUltPreview324; QA-VIS
- **How:** Must stay false (default) in the cut; harness debug views may set it only inside `VaderUltPreview324` and must reset it.
- **Check:** QA-VIS; QA-VFX-05

### L09-0076 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\WorldAxis - property.md`
- **Gist:** World-space X axis of the attachment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the blade direction is read from WorldCFrame (L09-0077).
- **Check:** —

### L09-0077 · D1–D5, K-05, FX-BLADE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\WorldCFrame - property.md`
- **Gist:** Exact world CFrame of the attachment: parent CFrame times its own.
- **Verdict:** APPLIED
- **Applies to:** D1–D5; K-05; FX-BLADE; C8; QA324V; QA-ANI-12
- **How:** The QA blade-segment probe (hilt + 0.6 … tip) reads hilt and tip WorldCFrame per frame for the D1–D5 intercepts (≤ 0.15) and K-05 penetration (≤ 0.25).
- **Check:** QA-ANI-12; QA-ANI-10

### L09-0078 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\WorldOrientation - property.md`
- **Gist:** World orientation in Euler angles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — WorldCFrame (L09-0077) is used.
- **Check:** —

### L09-0079 · FX-AURA-RIM, D1–D5
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\WorldPosition - property.md`
- **Gist:** World position of the attachment; writes convert into parent space.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-RIM; D1–D5; C4; QA324V
- **How:** A PointLight on an attachment emanates from its WorldPosition (L09-0026); the bolt probe also reads deflect points this way.
- **Check:** QA-ANI-12

### L09-0080 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\WorldSecondaryAxis - property.md`
- **Gist:** World-space Y axis of the attachment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — covered by WorldCFrame (L09-0077).
- **Check:** —

## Symbols\classes\AudioEqualizer

### L09-0081 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\Bypass - property.md`
- **Gist:** Passes wire-graph audio through unaffected.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — advanced audio wire graph; our cues are Sound objects (L09-0010).
- **Check:** —

### L09-0082 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\GetConnectedWires - method.md`
- **Gist:** Lists Wires connected to a pin of the equaliser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire graph not used (L09-0010).
- **Check:** —

### L09-0083 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\GetInputPins - method.md`
- **Gist:** Returns the valid input pin names ("Input").
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire graph not used (L09-0010).
- **Check:** —

### L09-0084 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\GetOutputPins - method.md`
- **Gist:** Returns the valid output pin names ("Output").
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire graph not used (L09-0010).
- **Check:** —

### L09-0085 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\HighGain - property.md`
- **Gist:** High-band gain, −80 to +10 dB, for wire-graph audio.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the Sound-side equivalent is EqualizerSoundEffect.HighGain (L09-0182).
- **Check:** —

### L09-0086 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\LowGain - property.md`
- **Gist:** Low-band gain, −80 to +10 dB, for wire-graph audio.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Sound-side equivalent at L09-0183.
- **Check:** —

### L09-0087 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\MidGain - property.md`
- **Gist:** Mid-band gain, −80 to +10 dB, for wire-graph audio.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Sound-side equivalent at L09-0184.
- **Check:** —

### L09-0088 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\MidRange - property.md`
- **Gist:** Movable crossover frequencies (200–20,000 Hz) bounding the mid band.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the Sound equaliser has fixed 400/4000 Hz crossovers (L09-0018); this control is unavailable to us.
- **Check:** —

### L09-0089 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\WiringChanged - event.md`
- **Gist:** Fires when a Wire connects to or disconnects from the equaliser.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire graph not used (L09-0010).
- **Check:** —

## Symbols\classes\AudioReverb

### L09-0090 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\Bypass - property.md`
- **Gist:** Passes wire-graph audio through the reverb unaffected.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire graph; our reverb is ReverbSoundEffect (L09-0027).
- **Check:** —

### L09-0091 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\DecayRatio - property.md`
- **Gist:** Ratio of high-frequency to total decay time, 0.1–1.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire-graph only; ReverbSoundEffect lacks it (L09-0027).
- **Check:** —

### L09-0092 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\DecayTime - property.md`
- **Gist:** Reverb decay, 0.1–20 s, for wire-graph audio.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Sound-side equivalent at L09-0266.
- **Check:** —

### L09-0093 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\Density - property.md`
- **Gist:** Number of reflections, 0.1–1.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire-graph only; ReverbSoundEffect.Density is on its class page (L09-0027).
- **Check:** —

### L09-0094 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\Diffusion - property.md`
- **Gist:** Smoothness of simulated reflecting surfaces, 0.1–1.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Sound-side equivalent at L09-0267.
- **Check:** —

### L09-0095 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\DryLevel - property.md`
- **Gist:** Gain of the unprocessed stream, −80 to +20 dB.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Sound-side equivalent at L09-0268.
- **Check:** —

### L09-0096 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\EarlyDelayTime - property.md`
- **Gist:** Delay before any reverberation, 0–0.3 s.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire-graph only; not available on ReverbSoundEffect.
- **Check:** —

### L09-0097 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\GetConnectedWires - method.md`
- **Gist:** Lists Wires connected to a reverb pin.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire graph not used (L09-0011).
- **Check:** —

### L09-0098 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\GetInputPins - method.md`
- **Gist:** Returns the reverb's input pin name.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire graph not used (L09-0011).
- **Check:** —

### L09-0099 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\GetOutputPins - method.md`
- **Gist:** Returns the reverb's output pin name.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire graph not used (L09-0011).
- **Check:** —

### L09-0100 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\HighCutFrequency - property.md`
- **Gist:** Low-pass cutoff above which audio is excluded from the reverb.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire-graph only; on Sounds the equaliser before the reverb does this job (L09-0033).
- **Check:** —

### L09-0101 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\LateDelayTime - property.md`
- **Gist:** Delay after early reflections before diffuse reverb, 0–0.1 s.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire-graph only.
- **Check:** —

### L09-0102 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\LowShelfFrequency - property.md`
- **Gist:** Frequency below which the reverb's low shelf applies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire-graph only.
- **Check:** —

### L09-0103 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\LowShelfGain - property.md`
- **Gist:** Low-shelf gain in the reverb, −36 to +12 dB.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire-graph only.
- **Check:** —

### L09-0104 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\ReferenceFrequency - property.md`
- **Gist:** Frequency dividing low and high decay behaviour.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire-graph only.
- **Check:** —

### L09-0105 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\WetLevel - property.md`
- **Gist:** Gain of the reverberated stream, −80 to +20 dB.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Sound-side equivalent at L09-0269.
- **Check:** —

### L09-0106 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\WiringChanged - event.md`
- **Gist:** Fires when a Wire connects to or disconnects from the reverb.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — wire graph not used (L09-0011).
- **Check:** —

## Symbols\classes\Beam

### L09-0107 · FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Attachment0 - property.md`
- **Gist:** Origin attachment, first Bézier control point; its orientation and CurveSize0 place the second.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-BOLT; C4; VaderFX324
- **How:** Blade Attachment0 = the hilt emitter (welded to the hand); bolt Attachment0 = the bolt's tail point on its carrier.
- **Check:** QA-ANI-12

### L09-0108 · FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Attachment1 - property.md`
- **Gist:** End attachment, final Bézier control point.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-IGNITE; FX-BOLT; C4; VaderFX324
- **How:** Blade Attachment1 = the tip, slid along the hilt axis by the `blade.on` track; exists from `new()` at length 0 (L09-0004).
- **Check:** QA-CAM-11

### L09-0109 · FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Brightness - property.md`
- **Gist:** Scales emitted light when LightInfluence is below 1; 0 to 10000, default 1.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-BOLT; C4; QA-VFX-06; QA-CAM-11
- **How:** Blade layers at LightInfluence 0 use Brightness to make the blade the frame's brightest element (QA-CAM-11) while staying below bloom/zebra limits; C4 caps it (start ≤ 2).
- **Check:** QA-VFX-06; QA-CAM-11

### L09-0110 · FX-BLADE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Color - property.md`
- **Gist:** ColorSequence across the beam; needs at least keypoints − 1 segments to show.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-BOLT; C4
- **How:** Blade core pale red ≤ (255, 200, 195), glow (255, 40, 34); bolts hot orange-red distinct from the blade. Never white (brief 1.2 rule 5).
- **Check:** QA-VFX-02; QA-VFX-06

### L09-0111 · FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\CurveSize0 - property.md`
- **Gist:** Distance of the second Bézier control point along Attachment0's X axis.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-BOLT; C4
- **How:** 0 for blade and bolts: both are straight; a curved blade would contradict the rigid-blade rule (brief 7.2).
- **Check:** QA-ANI-12

### L09-0112 · FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\CurveSize1 - property.md`
- **Gist:** Distance of the third Bézier control point along Attachment1's negative X axis.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-BOLT; C4
- **How:** 0, as L09-0111; force-wave arcs, if any, are particles, not curved beams.
- **Check:** QA-ANI-12

### L09-0113 · FX-BLADE, FX-DEACTIVATE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Enabled - property.md`
- **Gist:** Whether the beam's segments display.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-IGNITE; FX-DEACTIVATE; C4; QA-VFX-08
- **How:** Blade beams false before 4.30 and after 22.95 (so a zero-length beam never shows a dot); bolt beams enabled only between fire and end τ.
- **Check:** QA-VFX-08

### L09-0114 · FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\LightEmission - property.md`
- **Gist:** 0 normal blending to 1 additive; does not light the environment.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-BLADE; FX-BOLT; C4; QA-VFX-06
- **How:** Additive glow layers stacked over red strobes sum toward white; keep the core below 1 and the glows low so the clash and ignition frames pass zebra ≤ 0.5 % and the core never reads white.
- **Check:** QA-VFX-06; QA-VFX-02

### L09-0115 · FX-BLADE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\LightInfluence - property.md`
- **Gist:** How much world lighting affects the beam, 0 to 1.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-BOLT; C4
- **How:** 0 for blade and bolts (they are light sources and must glow in the dark hall); 323's corner beams used 0.9 for solid strands, which is wrong here.
- **Check:** QA-VIS (S02 ignition)

### L09-0116 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\LocalTransparencyModifier - property.md`
- **Gist:** Client-only transparency multiplier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — all our beams are client-created already; Transparency is enough.
- **Check:** —

### L09-0117 · FX-BLADE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Segments - property.md`
- **Gist:** Number of straight segments (default 10); sequences need keypoints − 1 segments.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-BOLT; C4
- **How:** Blade layers: segments ≥ (keypoints − 1) of their transparency taper (e.g. 4–6); bolts 2 (323 strands used 2).
- **Check:** QA-VIS

### L09-0118 · FX-BLADE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\SetTextureOffset - method.md`
- **Gist:** Sets the texture cycle offset (wraps 0–1); inverse direction to TextureSpeed; no-op without a texture.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-AURA-FLICKER; C4; VaderFX324; QA-FPS-03
- **How:** Any blade shimmer is driven by `SetTextureOffset(f(τ))` each frame with TextureSpeed 0, so it slows in slow motion and freezes in holds (L09-0122).
- **Check:** QA-FPS-03; QA-ANI-19

### L09-0119 · FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Texture - property.md`
- **Gist:** Texture content id; unset, invalid or not-yet-loaded textures render the beam as a solid line.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-BLADE; FX-IGNITE; FX-BOLT; C4; C7; VaderDirector324; QA-VFX-01; QA-LIF-06
- **How:** An unloaded glow texture turns each glow layer into a solid bar: the v264 "tube". Blade textures are allow-listed ids preloaded under S00 (L09-0016); readiness confirms their fetch status before 4.30, else the glow layers stay disabled and only the core plus light play.
- **Check:** QA-VFX-01; QA-LIF-06; QA-VIS (ignition)

### L09-0120 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\TextureContent - property.md`
- **Gist:** Content-typed equivalent of Texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same field as Texture (L09-0119); the 323 FX sets Texture.
- **Check:** —

### L09-0121 · FX-BLADE, FX-IGNITE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\TextureMode - property.md`
- **Gist:** Wrap/Static repeat per TextureLength studs; Stretch repeats TextureLength times across the whole beam.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-IGNITE; FX-DEACTIVATE; C4
- **How:** Stretch would squash the texture during the 0.18 s ignition growth; Wrap (or Static) keeps texel density constant as the blade extends.
- **Check:** QA-VIS (ignition frames 4.30–4.50)

### L09-0122 · FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\TextureSpeed - property.md`
- **Gist:** Texture cycles per second from Attachment0 to Attachment1, default 1; 0 is static.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-BLADE; FX-BOLT; C4; VaderFX324; QA-ANI-19; QA-FPS-02
- **How:** The engine scrolls on real time, ignoring τ: at default 1 the blade texture keeps racing through the 0.2 slow motion and the holds. Set 0 everywhere; animate with SetTextureOffset from τ (L09-0118).
- **Check:** QA-ANI-19 (nothing moves in holds); QA-FPS-02

### L09-0123 · FX-BLADE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Transparency - property.md`
- **Gist:** NumberSequence of transparency along the beam; segments limit how many transitions show.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-BOLT; C4
- **How:** Blade glow fades toward the tip; bolts fade head to tail; flashes elsewhere keep transparency ≥ 0.75 (QA-VFX-02).
- **Check:** QA-VIS

### L09-0124 · FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Width0 - property.md`
- **Gist:** Beam width in studs at Attachment0, changing linearly to Width1.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-BOLT; C4
- **How:** C4 owns the widths (core thin, two wider glows) and must read at 4–40 studs; values ⟂C4.
- **Check:** QA-VIS (S02 far, S03 near)

### L09-0125 · FX-BLADE, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Width1 - property.md`
- **Gist:** Beam width in studs at Attachment1.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; FX-BOLT; C4
- **How:** Slight taper at the tip; bolts narrow (the Stormtrooper study's "narrow red bolts" read).
- **Check:** QA-VIS

### L09-0126 · FX-BLADE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\ZOffset - property.md`
- **Gist:** Camera-relative display offset in studs, used against z-fighting between beams on the same attachments.
- **Verdict:** APPLIED
- **Applies to:** FX-BLADE; C4
- **How:** Core gets a small positive ZOffset over the glows so the pale core always draws on top of the red layers.
- **Check:** QA-VIS (S08 orbit stills)

## Symbols\classes\BloomEffect

### L09-0127 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\BloomEffect\Intensity - property.md`
- **Gist:** Additive blend intensity of colours past the threshold.
- **Verdict:** APPLIED
- **Applies to:** global; C4; VaderDirector324; QA-VFX-06
- **How:** 323 value 0.3; no pulse at hits (owner: no heavy bloom). C4 may lower it for the dark hall.
- **Check:** QA-VFX-06

### L09-0128 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\BloomEffect\Size - property.md`
- **Gist:** Bloom radius in pixels; 0 disables the bleed.
- **Verdict:** APPLIED
- **Applies to:** global; C4; VaderDirector324
- **How:** 323 value 22; a wide bleed around the blade in black would read as the forbidden "tube" glow, so C4 keeps it ≤ 22.
- **Check:** QA-VIS

### L09-0129 · global, FX-BLADE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\BloomEffect\Threshold - property.md`
- **Gist:** Brightness above which colours bloom; 1 = only pure white, 0 = everything.
- **Verdict:** CONSTRAINT
- **Applies to:** global; FX-BLADE; C4; VaderDirector324; QA-VFX-04
- **How:** Brief floor ≥ 1.25 (323 uses exactly 1.25); applies to the composed result, so a map bloom with a lower threshold is parked (L09-0013).
- **Check:** QA-VFX-04

## Symbols\classes\Camera

### L09-0130 · S00–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\CFrame - property.md`
- **Gist:** Camera position and orientation; set CameraType Scriptable so default scripts stop overwriting it.
- **Verdict:** APPLIED
- **Applies to:** S00–S12; C1; VaderDirector324; QA-CAM-01; QA-CAM-03
- **How:** Written once per render step from `C.Camera(τ, t, flags)` with CameraType Scriptable (323 director); roll lives in this CFrame (L09-0150).
- **Check:** QA-CAM-01; QA-CAM-03

### L09-0131 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\CoordinateFrame - property.md`
- **Gist:** Deprecated alias of Camera.CFrame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated alias; CFrame is used (L09-0130).
- **Check:** —

### L09-0132 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\DiagonalFieldOfView - property.md`
- **Gist:** Diagonal field of view across the fullscreen area.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — C1 authors vertical FOV (L09-0133); the diagonal value is derived.
- **Check:** —

### L09-0133 · S01–S12, CAM-PRESSURE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\FieldOfView - property.md`
- **Gist:** Vertical FOV, clamped 1–120°, default 70; horizontal follows aspect ratio.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; CAM-PRESSURE; C1; VaderDirector324; QA-CAM-05
- **How:** S01 52 → 48, S02 ~30–34, the 2–4 % pressure narrowing and FOV punches at 14.65/19.30 are all vertical FOV inside 1–120.
- **Check:** QA-CAM-05

### L09-0134 · S08, S11
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\FieldOfViewMode - property.md`
- **Gist:** Which FOV stays constant when the viewport resizes; Vertical keeps vertical and changes horizontal.
- **Verdict:** CONSTRAINT
- **Applies to:** S08; S11; C1; QA-CAM-05; QA-CAM-10
- **How:** With vertical FOV held, 4:3 loses horizontal field: the clash frame's left-half palm and upper-right opponent must still fit at 4:3 (and 19.5:9 adds width only).
- **Check:** QA-CAM-05; QA-CAM-10 at 4:3

### L09-0135 · S02, S04, S12, FX-AURA-RIM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\Focus - property.md`
- **Gist:** The 3D area the engine prioritises for graphics work; dynamic lights such as PointLights may not render far from it; not auto-updated when Scriptable.
- **Verdict:** CONSTRAINT
- **Applies to:** S02; S04; S05; S12; FX-AURA-RIM; E1–E8; C1; C7; VaderDirector324; QA-VFX-08
- **How:** The director must set Focus each frame to the shot's subject (the blade and Vader), never the lens: in S02 (lens at z 24, blade at z 2) and S04 (looking down the lane) a lens-side focus could drop the blade light and far strobes. Proposal for C7: `focus` from `C.Camera` = the shot's aim point, clamped inside the hall.
- **Check:** QA-VFX-08 (blade light rendered in every shot); QA-VIS S02/S04

### L09-0136 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetLargestCutoffDistance - method.md`
- **Gist:** Deprecated occlusion push-in helper used by the default camera.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; clearance is authored by C1 and probed (QA-CAM-04).
- **Check:** —

### L09-0137 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetPanSpeed - method.md`
- **Gist:** Deprecated, broken pan-speed query.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated and non-functional.
- **Check:** —

### L09-0138 · S08, S03
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetPartsObscuringTarget - method.md`
- **Gist:** Returns parts blocking the lines from the camera to given points, in arbitrary order.
- **Verdict:** APPLIED
- **Applies to:** S08; S03; C8; QA324V; QA-CAM-10; QA-CAM-04
- **How:** Probe for "nothing occluding the palm" at 14.05 and for crate/rib occlusion of key witnesses; the cape and blade are not parts it can see, so they stay a visual check.
- **Check:** QA-CAM-10; QA-CAM-04

### L09-0139 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetRenderCFrame - method.md`
- **Gist:** Actual rendered camera CFrame including VR head transform and SetRoll.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no VR or SetRoll use; Camera.CFrame is the render CFrame for our probes.
- **Check:** —

### L09-0140 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetRoll - method.md`
- **Gist:** Deprecated; returns roll applied via SetRoll only.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; roll is part of CFrame (L09-0150).
- **Check:** —

### L09-0141 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetTiltSpeed - method.md`
- **Gist:** Deprecated, broken tilt-speed query.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated and non-functional.
- **Check:** —

### L09-0142 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\HeadLocked - property.md`
- **Gist:** Whether VR head tracking is combined with the camera CFrame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — VR only; the 323 director does not touch VR settings.
- **Check:** —

### L09-0143 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\HeadScale - property.md`
- **Gist:** VR world-scale factor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — VR only.
- **Check:** —

### L09-0144 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\Interpolate - method.md`
- **Gist:** Deprecated linear camera tween to a CFrame and focus.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; camera keys are evaluated per frame by the composer.
- **Check:** —

### L09-0145 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\InterpolationFinished - event.md`
- **Gist:** Deprecated event fired when Interpolate completes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated with Interpolate (L09-0144).
- **Check:** —

### L09-0146 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\MaxAxisFieldOfView - property.md`
- **Gist:** FOV along the longest viewport axis.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — C1 authors vertical FOV (L09-0133).
- **Check:** —

### L09-0147 · S03, S08, S10b
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\NearPlaneZ - property.md`
- **Gist:** Read-only near clip plane, between −0.1 and −0.5 studs depending on platform.
- **Verdict:** CONSTRAINT
- **Applies to:** S03; S08; S10b; C1; QA-CAM-04
- **How:** Anything closer than up to 0.5 studs is cut away; the brief's 0.5 actor clearance and 0.6 set clearance must hold on every platform, which matters for S03's close mask and the S08 orbit near the cape.
- **Check:** QA-CAM-04

### L09-0148 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\PanUnits - method.md`
- **Gist:** Deprecated 45° pan steps around Focus.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated legacy control.
- **Check:** —

### L09-0149 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\ScreenPointToRay - method.md`
- **Gist:** Unit ray from a screen pixel, accounting for the GUI inset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no input picking in the cut.
- **Check:** —

### L09-0150 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\SetRoll - method.md`
- **Gist:** Outdated: applies roll outside the CFrame, Scriptable only, not reflected in CFrame.
- **Verdict:** CONSTRAINT
- **Applies to:** S01–S12; C1; VaderDirector324; QA-CAM-07
- **How:** Never used: roll hidden outside CFrame would escape the QA-CAM-07 roll probe and the restore. Authored roll goes into Camera.CFrame.
- **Check:** QA-CAM-07

### L09-0151 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\TiltUnits - method.md`
- **Gist:** Deprecated 10° tilt steps around Focus.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated legacy control.
- **Check:** —

### L09-0152 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\ViewportPointToRay - method.md`
- **Gist:** Unit ray from a viewport pixel, without the core UI inset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no picking; projection probes go world → viewport (L09-0156).
- **Check:** —

### L09-0153 · S08, S02
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\ViewportSize - property.md`
- **Gist:** Device safe-area size in UI offset units, not the true render size on notched displays.
- **Verdict:** APPLIED
- **Applies to:** S08; S02; C8; QA324V; QA-CAM-05; QA-CAM-10; QA-CAM-11
- **How:** NDC for the clash-frame and ignition-frame thirds = viewport point ÷ ViewportSize, measured inside the 10 % letterbox; on notched phones the letterbox, not the notch, bounds the frame.
- **Check:** QA-CAM-05; QA-CAM-10; QA-CAM-11

### L09-0154 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\VRTiltAndRollEnabled - property.md`
- **Gist:** Whether VR applies CFrame tilt and roll; advised off for comfort.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — VR only; left at the player's default.
- **Check:** —

### L09-0155 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\WorldToScreenPoint - method.md`
- **Gist:** World point to screen position and depth, including the GUI inset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the harness uses the inset-free WorldToViewportPoint (L09-0156) so NDC matches the render.
- **Check:** —

### L09-0156 · S08, S02, S11
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\WorldToViewportPoint - method.md`
- **Gist:** World point to viewport position, depth and on-screen flag, ignoring the GUI inset.
- **Verdict:** APPLIED
- **Applies to:** S02; S08; S11; C8; QA324V; QA-CAM-05; QA-CAM-10; QA-CAM-11
- **How:** The witness probes project the opponent's torso, Vader's palm/helmet and the blade midpoint at 14.05 and 4.30–4.50 at four aspects. Proposal for C8: QA-CAM-10/11 use this plus GetPartsObscuringTarget (L09-0138).
- **Check:** QA-CAM-05; QA-CAM-10; QA-CAM-11

### L09-0157 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\ZoomToExtents - method.md`
- **Gist:** Moves the camera so a bounding box fits the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — lenses are authored keys; auto-framing would break the authored compositions.
- **Check:** —

## Symbols\classes\ColorCorrectionEffect

### L09-0158 · GRADE-PRESSURE, FX-CATCH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ColorCorrectionEffect\Brightness - property.md`
- **Gist:** Shifts pixel brightness; −1 all black, 1 all white.
- **Verdict:** APPLIED
- **Applies to:** GRADE-PRESSURE; FX-CATCH; FX-STROKE; C4; VaderDirector324; QA-VFX-02
- **How:** −0.02 dip per exhale while he is close; the 14.05 dark pulse is a negative step; never a positive white flash.
- **Check:** QA-VFX-02

### L09-0159 · GRADE-PRESSURE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ColorCorrectionEffect\Contrast - property.md`
- **Gist:** Separation of darks and lights; positive increases contrast.
- **Verdict:** APPLIED
- **Applies to:** GRADE-PRESSURE; C4; VaderDirector324
- **How:** Raised in his shots (brief 3.5); C4 sets the per-shot value.
- **Check:** QA-VIS

### L09-0160 · GRADE-PRESSURE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ColorCorrectionEffect\Saturation - property.md`
- **Gist:** Colour intensity; −1 fully desaturated.
- **Verdict:** APPLIED
- **Applies to:** GRADE-PRESSURE; C4; VaderDirector324
- **How:** Lowered slightly so the blade's red and the strobes are the only saturated hues.
- **Check:** QA-VIS

### L09-0161 · GRADE-PRESSURE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ColorCorrectionEffect\TintColor - property.md`
- **Gist:** Multiplicative per-channel tint.
- **Verdict:** CONSTRAINT
- **Applies to:** GRADE-PRESSURE; C4; VaderDirector324
- **How:** Keep white (255, 255, 255): any red tint multiplies the door spill's cold blue toward black and erases the defenders' backlight.
- **Check:** QA-VIS (S01, S04)

## Symbols\classes\ContentProvider

### L09-0162 · S00
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\AssetFetchFailed - event.md`
- **Gist:** Fires with the content id of an asset that failed to fetch.
- **Verdict:** APPLIED
- **Applies to:** S00; C7; VaderDirector324; QA-LIF-06
- **How:** Readiness logs failures with a reason code and triggers stand-ins for that row (brief 9.7); the connection is disconnected at teardown.
- **Check:** QA-LIF-06; QA-LIF-02

### L09-0163 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\BaseUrl - property.md`
- **Gist:** Read-only asset download base URL.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — infrastructure value; never read or set.
- **Check:** —

### L09-0164 · S00, FX-BLADE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\GetAssetFetchStatus - method.md`
- **Gist:** Returns the current fetch status of a content id.
- **Verdict:** APPLIED
- **Applies to:** S00; FX-BLADE; C7; VaderDirector324; QA-LIF-06
- **How:** Proposal for C7: before 4.30 readiness checks the blade/glow and haze texture statuses; a not-loaded glow disables that layer instead of drawing a solid bar (L09-0119).
- **Check:** QA-LIF-06

### L09-0165 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\GetAssetFetchStatusChangedSignal - method.md`
- **Gist:** Signal for status changes of a content id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — polling GetAssetFetchStatus once at readiness (L09-0164) is enough for a 25 s cut.
- **Check:** —

### L09-0166 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\ListEncryptedAssets - method.md`
- **Gist:** Lists asset ids with registered encryption keys.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0167 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\Preload - method.md`
- **Gist:** Deprecated queue-for-download call.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — superseded by PreloadAsync (L09-0168).
- **Check:** —

### L09-0168 · S00
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\PreloadAsync - method.md`
- **Gist:** Yields until the listed instances' content loads; per-asset callback with final status; errors only print.
- **Verdict:** CONSTRAINT
- **Applies to:** S00; C7; VaderDirector324; QA-LIF-01; QA-LIF-06
- **How:** It yields: called in a spawned thread (323 wraps it in pcall) so the 1.00 s black-hold cap can expire without blocking `new()` (≤ 80 ms).
- **Check:** QA-LIF-01; brief 9.8 `new()` timing

### L09-0169 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\RegisterDefaultEncryptionKey - method.md`
- **Gist:** Registers a fallback decryption key for encrypted assets.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0170 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\RegisterDefaultSessionKey - method.md`
- **Gist:** Registers a session-decrypted default key.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0171 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\RegisterEncryptedAsset - method.md`
- **Gist:** Registers a decryption key for one asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0172 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\RegisterSessionEncryptedAsset - method.md`
- **Gist:** Registers a session-decrypted key for one asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0173 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\RequestQueueSize - property.md`
- **Gist:** Count of queued downloads; not recommended for loading bars.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — readiness uses per-asset status (L09-0164), as the page itself advises.
- **Check:** —

### L09-0174 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\UnregisterDefaultEncryptionKey - method.md`
- **Gist:** Clears the default decryption key.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0175 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\UnregisterEncryptedAsset - method.md`
- **Gist:** Removes one asset's decryption key.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

## Symbols\classes\DataModel

### L09-0176 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DataModel\lighting - property.md`
- **Gist:** Deprecated lowercase accessor for the Lighting service.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; modules use `game:GetService("Lighting")`.
- **Check:** —

### L09-0177 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DataModel\RunService - property.md`
- **Gist:** Read-only reference to RunService on the DataModel.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — modules use GetService, per 323 convention.
- **Check:** —

## Symbols\classes\DepthOfFieldEffect

### L09-0178 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DepthOfFieldEffect\FarIntensity - property.md`
- **Gist:** Blur strength beyond FocusDistance + InFocusRadius.
- **Verdict:** APPLIED
- **Applies to:** S06; S07; S10a; C1; VaderDirector324
- **How:** Raised only where C1 wants the background soft (T3's fall in S07, the far haze in S10a); 0 elsewhere (323 default).
- **Check:** QA-VIS

### L09-0179 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DepthOfFieldEffect\FocusDistance - property.md`
- **Gist:** Distance from the camera in focus, in studs.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C1; VaderDirector324
- **How:** Per frame from `C.Camera` `dof.focus` (323), normally the lens-to-subject distance.
- **Check:** QA-VIS

### L09-0180 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DepthOfFieldEffect\InFocusRadius - property.md`
- **Gist:** Unblurred band around FocusDistance, both sides, in studs.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C1; VaderDirector324
- **How:** Wide by default (323: 40) so DOF never hides an action beat.
- **Check:** QA-VIS

### L09-0181 · S03
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DepthOfFieldEffect\NearIntensity - property.md`
- **Gist:** Blur strength between camera and FocusDistance − InFocusRadius.
- **Verdict:** APPLIED
- **Applies to:** S03; S10a; C1; VaderDirector324
- **How:** Mild near blur for over-the-shoulder foregrounds (S10a over the opponent); 0 in S03 so the blade below the mask stays sharp.
- **Check:** QA-VIS

## Symbols\classes\EqualizerSoundEffect

### L09-0182 · AU-BREATH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EqualizerSoundEffect\HighGain - property.md`
- **Gist:** Gain above 4000 Hz, −80 to +10 dB, default 0.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; C5; CinemaCues264.Q.Vader324
- **How:** Strong cut (about −20 to −30 dB) on the breath layer so slowed `steam`-type sources lose their hiss.
- **Check:** listening pass

### L09-0183 · AU-HUM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EqualizerSoundEffect\LowGain - property.md`
- **Gist:** Gain below 400 Hz, −80 to +10 dB, default 0.
- **Verdict:** APPLIED
- **Applies to:** AU-HUM; AU-BREATH; C5
- **How:** Lifted on the hum bed as he approaches (proximity weight); trimmed on the breath so the two do not mask each other.
- **Check:** listening pass

### L09-0184 · AU-BREATH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EqualizerSoundEffect\MidGain - property.md`
- **Gist:** Gain between 400 and 4000 Hz, −80 to +10 dB, default 0.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; C5
- **How:** A few dB up for the resonant "mask" band of the breath approximation.
- **Check:** listening pass

## Symbols\classes\Explosion

### L09-0185 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\BlastPressure - property.md`
- **Gist:** Force applied to unanchored parts in the blast radius, independent of distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Explosion is banned in the cut (L09-0019).
- **Check:** —

### L09-0186 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\BlastRadius - property.md`
- **Gist:** Area of effect, 0–100 studs; the visual size is fixed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Explosion banned (L09-0019).
- **Check:** —

### L09-0187 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\DestroyJointRadiusPercent - property.md`
- **Gist:** Fraction of the radius in which joints break; 0 makes explosions non-lethal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Explosion banned (L09-0019).
- **Check:** —

### L09-0188 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\ExplosionType - property.md`
- **Gist:** Whether the explosion craters terrain.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Explosion banned (L09-0019).
- **Check:** —

### L09-0189 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\Hit - event.md`
- **Gist:** Fires per part in the radius with its distance, even at zero pressure.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Explosion banned (L09-0019).
- **Check:** —

### L09-0190 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\LocalTransparencyModifier - property.md`
- **Gist:** Client-only transparency multiplier for the explosion visual.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Explosion banned (L09-0019).
- **Check:** —

### L09-0191 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\Position - property.md`
- **Gist:** World centre of the explosion; detonates once.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Explosion banned (L09-0019).
- **Check:** —

### L09-0192 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\TimeScale - property.md`
- **Gist:** 0–1 speed of the explosion's particle effect.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Explosion banned; the same control on our emitters is L09-0260.
- **Check:** —

### L09-0193 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\Visible - property.md`
- **Gist:** Hides the explosion visual while keeping its physical effect.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Explosion banned (L09-0019).
- **Check:** —

## Symbols\classes\Highlight

### L09-0194 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\Adornee - property.md`
- **Gist:** Instance the Highlight applies to outside parenting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight is created (L09-0005).
- **Check:** —

### L09-0195 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\DepthMode - property.md`
- **Gist:** AlwaysOnTop or Occluded display of the Highlight.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight is created (L09-0005).
- **Check:** —

### L09-0196 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\Enabled - property.md`
- **Gist:** Toggles a Highlight; disabled ones still hold one of 255 slots.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight is created (L09-0005).
- **Check:** —

### L09-0197 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\FillColor - property.md`
- **Gist:** Colour of the Highlight interior.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight is created (L09-0005).
- **Check:** —

### L09-0198 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\FillTransparency - property.md`
- **Gist:** Transparency of the Highlight interior.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight is created (L09-0005).
- **Check:** —

### L09-0199 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\OutlineColor - property.md`
- **Gist:** Colour of the Highlight outline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the silhouette's red rim is light, not an outline (L09-0005).
- **Check:** —

### L09-0200 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\OutlineTransparency - property.md`
- **Gist:** Transparency of the Highlight outline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight is created (L09-0005).
- **Check:** —

## Symbols\classes\Lighting

### L09-0201 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\Ambient - property.md`
- **Gist:** Hue for sky-occluded areas, default black; with GlobalShadows off it applies everywhere.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324; QA-LIF-02
- **How:** ≤ (20, 18, 22) (brief 4.4); saved and restored (323 SAVED list).
- **Check:** QA-LIF-02

### L09-0202 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\Brightness - property.md`
- **Gist:** Intensity of the sun or moon's illumination.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324; QA-LIF-02
- **How:** Low (no sun in the hall; leaks through any gap read as day); saved and restored. Darkness itself comes from exposure and ambients.
- **Check:** QA-LIF-02

### L09-0203 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ClockTime - property.md`
- **Gist:** Numeric time of day in hours; only changes when scripted.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324; QA-LIF-02
- **How:** Set to a night hour so any sky leak is moonlight-dark; restored exactly (first item of the 323 list).
- **Check:** QA-LIF-02

### L09-0204 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ColorShift_Bottom - property.md`
- **Gist:** Hue on surfaces facing away from the sun or moon.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324; QA-LIF-02
- **How:** Black during the cut so the map's colour shift cannot tint the steel; restored.
- **Check:** QA-LIF-02

### L09-0205 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ColorShift_Top - property.md`
- **Gist:** Hue on surfaces facing the sun or moon.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324; QA-LIF-02
- **How:** Black during the cut, as L09-0204; restored.
- **Check:** QA-LIF-02

### L09-0206 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\EnvironmentDiffuseScale - property.md`
- **Gist:** Sky-derived ambient light, default 0; when raised, lower Ambient.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324; QA-LIF-02
- **How:** 0 so the map's sky cannot fill the corridor's shadows; restored.
- **Check:** QA-LIF-02; QA-VIS (S02 black)

### L09-0207 · S03, S05
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\EnvironmentSpecularScale - property.md`
- **Gist:** Sky-derived specular reflection, default 0; makes metal reflect its surroundings.
- **Verdict:** APPLIED
- **Applies to:** S03; S05; C4; VaderStage324; QA-LIF-02
- **How:** Low: the helmet and steel glints should come from the blade and strobes, not a reflected daytime sky.
- **Check:** QA-LIF-02

### L09-0208 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ExposureCompensation - property.md`
- **Gist:** Exposure bias before tonemapping, −5 to 5; −1 halves exposure.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324; UltimateClient101; QA-LIF-02
- **How:** ≤ 0 from C4; saved and restored (323 list; `UltimateClient101` also restores exposure for Mogo, so ours must restore after its own reads).
- **Check:** QA-LIF-02

### L09-0209 · E1–E8, the door spill
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ExtendLightRangeTo120 - property.md`
- **Gist:** Unused, non-scriptable; light Range is always clamped to 120 studs.
- **Verdict:** CONSTRAINT
- **Applies to:** E1–E8; the door spill; FX-AURA-RIM; C4
- **How:** No light Range above 120; never write this non-scriptable property.
- **Check:** QA-VFX-04

### L09-0210 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\FogColor - property.md`
- **Gist:** Fog hue; hidden while an Atmosphere exists.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — inert under our Atmosphere (L09-0008); only saved and restored.
- **Check:** QA-LIF-02

### L09-0211 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\FogEnd - property.md`
- **Gist:** Depth at which fog is opaque; hidden while an Atmosphere exists.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — inert under Atmosphere; 323 sets 100000 and restores.
- **Check:** QA-LIF-02

### L09-0212 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\FogStart - property.md`
- **Gist:** Depth at which fog begins; hidden while an Atmosphere exists.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — inert under Atmosphere; saved and restored.
- **Check:** QA-LIF-02

### L09-0213 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GeographicLatitude - property.md`
- **Gist:** Scene latitude affecting sun and moon positions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the sun is irrelevant inside the hall; only restored if the stage writes it (323 did for its golden hour).
- **Check:** QA-LIF-02

### L09-0214 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GetMinutesAfterMidnight - method.md`
- **Gist:** Returns lighting minutes after midnight.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — ClockTime is saved directly (L09-0203).
- **Check:** —

### L09-0215 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GetMoonPhase - method.md`
- **Gist:** Deprecated; always returns 0.75.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated, constant.
- **Check:** —

### L09-0216 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GlobalShadows - property.md`
- **Gist:** Voxel lighting (4×4×4 studs) with Ambient indoors and OutdoorAmbient outside; off removes the distinction.
- **Verdict:** CONSTRAINT
- **Applies to:** S01–S12; C4; VaderStage324
- **How:** Not changed; because its value decides which ambient applies, both ambients are set equal and dark. Voxel shadows ignore details under 4 studs, so troopers do not cast clean shadows: their read is silhouette against the spill.
- **Check:** QA-VIS (S01)

### L09-0217 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\LightingChanged - event.md`
- **Gist:** Fires when Lighting properties or the Sky change (not for GlobalShadows or fog).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — we do not listen; other place scripts listening to it will see our writes, which restore at 24.60.
- **Check:** QA-LIF-02

### L09-0218 · S01, S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\LightingStyle - property.md`
- **Gist:** Artistic lighting intent (Soft or Realistic); the shadow path also depends on PrioritizeLightingQuality.
- **Verdict:** CONSTRAINT
- **Applies to:** S01; S12; C4; VaderStage324; QA-VIS
- **How:** Read only, never written (L09-0040): the place's style is the owner's; G1 records it and C4 checks the spill and silhouettes under it.
- **Check:** QA-VIS

### L09-0219 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\OutdoorAmbient - property.md`
- **Gist:** Hue for outdoor areas, default (127, 127, 127), clamped ≥ Ambient per channel.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C4; VaderStage324; QA-LIF-02
- **How:** Set equal to Ambient (≤ 20, 18, 22) so a misdetected "outdoor" patch of the hall is not brighter; restored.
- **Check:** QA-LIF-02

### L09-0220 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\Outlines - property.md`
- **Gist:** Deprecated; the outline feature was removed from the platform.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — removed feature.
- **Check:** —

### L09-0221 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\PrioritizeLightingQuality - property.md`
- **Gist:** Whether lighting quality or view distance scales down first at lower quality.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — place-wide preference, not changed; the hall is short so view distance never matters.
- **Check:** —

### L09-0222 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\SetMinutesAfterMidnight - method.md`
- **Gist:** Sets TimeOfDay and ClockTime from minutes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — ClockTime is written directly (L09-0203).
- **Check:** —

### L09-0223 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ShadowSoftness - property.md`
- **Gist:** Shadow blur, default 0.2, only with shadow-map technologies on capable devices.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — place-wide and device-dependent; the spill's shadows are accepted as the place renders them.
- **Check:** —

### L09-0224 · S01–S12
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\Technology - property.md`
- **Gist:** Lighting system; non-scriptable, RobloxScriptSecurity for read and write, Studio-only, superseded by LightingStyle.
- **Verdict:** CONSTRAINT
- **Applies to:** S01–S12; C4; C7; VaderStage324; QA324V; QA-LIF-02; QA-LIF-03
- **How:** Never read or written by the stage, director or harness: a script read throws. Lighting snapshots must not include it (323's list does not).
- **Check:** QA-LIF-02; QA-LIF-03

### L09-0225 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\TimeOfDay - property.md`
- **Gist:** 24-hour string form of the lighting time.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — mirrors ClockTime (L09-0203).
- **Check:** —

## Symbols\classes\Motor6D

### L09-0226 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Motor6D\ChildName - property.md`
- **Gist:** Read-only, non-scriptable mirror of Part1's name used for animation matching.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not scriptable; the shim names joints from `Part1.Name`.
- **Check:** —

### L09-0227 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Motor6D\ParentName - property.md`
- **Gist:** Read-only, non-scriptable mirror of Part0's name.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not scriptable; Part0 is read directly.
- **Check:** —

### L09-0228 · K-01, K-05
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Motor6D\Transform - property.md`
- **Gist:** Animation offset applied in a deferred batch after PreSimulation; an Animator overwrites it each frame.
- **Verdict:** CONSTRAINT
- **Applies to:** K-01; K-05; C7; ActorsShim324V; VaderChoreography324; QA-ANI-16
- **How:** Not used: a render-step write would apply a frame late (jitter) and any surviving Animator would overwrite it. Doubles stay anchored and posed by part CFrames (323), with Animators destroyed.
- **Check:** QA-ANI-16; QA-CON-05 (no Animator)

## Symbols\classes\ParticleEmitter

### L09-0229 · FX-AURA-HAZE, FX-STROKE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Acceleration - property.md`
- **Gist:** World-axis acceleration in studs/s² on all live particles.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; FX-STROKE; FX-DEFLECT; C4
- **How:** Small +y for rising haze off shoulders and cape; −y for sparks and embers (323 sparks used −30).
- **Check:** QA-VIS

### L09-0230 · FX-DEACTIVATE, global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Clear - method.md`
- **Gist:** Instantly removes every live particle of the emitter.
- **Verdict:** APPLIED
- **Applies to:** global; C7; VaderFX324; QA-LIF-02; QA-LIF-03
- **How:** Teardown and interrupts clear emitters before destroying them so nothing lingers under the restore at 24.60.
- **Check:** QA-LIF-02; QA-VFX-05

### L09-0231 · FX-AURA-HAZE, FX-STROKE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Color - property.md`
- **Gist:** Colour over lifetime; with LightEmission > 0 darker colours look more transparent.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-AURA-HAZE; FX-STROKE; FX-DEFLECT; C4; QA-VFX-07; QA-VFX-08
- **How:** Near-black haze must pair with LightEmission 0 or it vanishes; spark colour ramps stay orange-yellow (hue 20–50°), never red near bodies.
- **Check:** QA-VFX-07; QA-VFX-08

### L09-0232 · FX-AURA-HAZE, FX-PUSH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Drag - property.md`
- **Gist:** Seconds for particles to lose half their speed; negative grows speed.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; FX-PUSH; FX-DEFLECT; FX-STROKE; C4
- **How:** High on sparks (stop fast), moderate on push dust, low on haze so it drifts 1–3 studs.
- **Check:** QA-VIS

### L09-0233 · D1–D5, K-01, K-05
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Emit - method.md`
- **Gist:** Instantly emits the given number of particles (default 16).
- **Verdict:** APPLIED
- **Applies to:** D1–D5; K-01; K-05; FX-DEFLECT; FX-CATCH; FX-STROKE; C4; VaderFX324; QA-VFX-04
- **How:** All impact bursts are `Emit(n)` on disabled emitters at the event frame (323 pattern); counts halved on Low.
- **Check:** QA-VFX-04

### L09-0234 · FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Enabled - property.md`
- **Gist:** Stops new particles; existing ones live out their lifetime.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; FX-FINAL; C4; QA-VFX-08
- **How:** Aura emitters enable from S02 and disable at 22.95 so only residual haze fades after the blade goes out (QA-VFX-08).
- **Check:** QA-VFX-08

### L09-0235 · FX-IMPACT-WALL
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookBlendFrames - property.md`
- **Gist:** Crossfade between flipbook frames or swap instantly.
- **Verdict:** APPLIED
- **Applies to:** FX-IMPACT-WALL; FX-STROKE; C4
- **How:** On for smoke so the 0.2 slow motion does not show frame steps.
- **Check:** QA-VIS (S08)

### L09-0236 · FX-IMPACT-WALL
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookFramerate - property.md`
- **Gist:** Flipbook frames per second as a range, maximum 30.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-IMPACT-WALL; C4
- **How:** Never above 30; prefer OneShot (L09-0045) so the flipbook spans the lifetime and follows TimeScale.
- **Check:** QA-VFX-03

### L09-0237 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookIncompatible - property.md`
- **Gist:** Error message shown when the texture does not fit the flipbook layout.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the compatibility rule is carried at L09-0046.
- **Check:** —

### L09-0238 · FX-IMPACT-WALL, FX-STROKE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookLayout - property.md`
- **Gist:** Flipbook layout None, 2×2, 4×4, 8×8 or Custom.
- **Verdict:** APPLIED
- **Applies to:** FX-IMPACT-WALL; FX-STROKE; C4; VaderFX324
- **How:** Set from PRESETS (`flipbook[1]`, as 323) to match each `VFXTextures181` sheet (L09-0044).
- **Check:** QA-VFX-01

### L09-0239 · FX-IMPACT-WALL
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookMode - property.md`
- **Gist:** Loop, OneShot, PingPong or Random flipbook playback.
- **Verdict:** APPLIED
- **Applies to:** FX-IMPACT-WALL; FX-STROKE; FX-FINAL; C4
- **How:** OneShot for smoke; Random for final motes (L09-0045).
- **Check:** QA-VFX-03

### L09-0240 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookSizeX - property.md`
- **Gist:** Columns of a custom flipbook grid.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the allow-listed sheets use the standard grids; Custom only if G1 finds a non-square sheet.
- **Check:** —

### L09-0241 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookSizeY - property.md`
- **Gist:** Rows of a custom flipbook grid.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — as L09-0240.
- **Check:** —

### L09-0242 · FX-STROKE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookStartRandom - property.md`
- **Gist:** Each particle starts on a random frame; with frame rate 0 it shows one random static frame.
- **Verdict:** APPLIED
- **Applies to:** FX-STROKE; FX-DEFLECT; C4
- **How:** Spark sheets with rate 0 and random start give varied spark shapes from one texture.
- **Check:** QA-VIS

### L09-0243 · FX-AURA-HAZE, FX-DEFLECT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Lifetime - property.md`
- **Gist:** Random lifetime range per new particle; changes do not affect live ones; 0 emits nothing.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; FX-DEFLECT; FX-STROKE; C4; QA-VFX-04
- **How:** Sparks 0.2–0.6 s; haze long but bounded so the ≤ 600 census holds at 25 s (rate × lifetime).
- **Check:** QA-VFX-04

### L09-0244 · FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\LightEmission - property.md`
- **Gist:** 0 normal to 1 additive blending of particle colour; does not light the world.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-AURA-HAZE; FX-PUSH; FX-CATCH; FX-STROKE; C4; QA-VFX-08
- **How:** Proposal for C4: haze, push and catch ripples (dark, low alpha) use LightEmission 0; sparks and embers may use about 0.6 (323). Any light the haze seems to cast is the blade PointLight.
- **Check:** QA-VFX-08

### L09-0245 · FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\LightInfluence - property.md`
- **Gist:** 0 self-lit to 1 fully lit by the world (black in darkness); defaults 0 with Instance.new, 1 in Studio.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-AURA-HAZE; FX-DEFLECT; FX-STROKE; C4; VaderFX324; QA-VFX-08
- **How:** Always set explicitly (323 writes `L.influence or 0`): haze near 1 so it shows only where the blade and strobes light it; sparks 0.
- **Check:** QA-VFX-08

### L09-0246 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\LocalTransparencyModifier - property.md`
- **Gist:** Client-only multiplier on particle transparency.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — emitters are client-created; Transparency suffices.
- **Check:** —

### L09-0247 · FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\LockedToPart - property.md`
- **Gist:** Live particles move rigidly with their emitter's parent.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; FX-HOLD; C4
- **How:** False for walk haze (he walks out of it, brief S10); true for FX-HOLD's shimmer around the suspended opponent.
- **Check:** QA-VIS (S09, S10b)

### L09-0248 · FX-DEFLECT, FX-STROKE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Orientation - property.md`
- **Gist:** Camera-facing, camera-facing world-up, velocity-parallel or velocity-perpendicular quads.
- **Verdict:** APPLIED
- **Applies to:** FX-DEFLECT; FX-STROKE; FX-PUSH; C4
- **How:** VelocityParallel with negative Squash for spark streaks; FacingCamera for haze; VelocityPerpendicular for push ripples travelling +z.
- **Check:** QA-VIS

### L09-0249 · FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Rate - property.md`
- **Gist:** Particles per second while enabled; changes do not affect live ones.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; FX-FINAL; C4; QA-VFX-04
- **How:** Haze rate keyed in τ (323 `rate` keys), halved on Low.
- **Check:** QA-VFX-04

### L09-0250 · FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Rotation - property.md`
- **Gist:** Initial rotation range for new particles.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; C4
- **How:** 0–360 for haze and smoke so repeats are not visible.
- **Check:** QA-VIS

### L09-0251 · FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\RotSpeed - property.md`
- **Gist:** Angular speed range; very high speeds alias with the render rate.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; C4; QA-VFX-03
- **How:** Slow (≤ ±20°/s) curling haze; nothing near frame-rate aliasing, so 30/60/144 Hz agree.
- **Check:** QA-VFX-03

### L09-0252 · FX-AURA-HAZE, FX-CATCH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Shape - property.md`
- **Gist:** Emitter shape box, sphere, cylinder or disc.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; FX-CATCH; FX-PUSH; C4
- **How:** As L09-0041 (disc mist and ring, cylinder push dust, box ceiling dust).
- **Check:** QA-VIS

### L09-0253 · FX-CATCH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\ShapePartial - property.md`
- **Gist:** Cylinder top radius, disc inner radius, or sphere emission angle proportion.
- **Verdict:** APPLIED
- **Applies to:** FX-CATCH; FX-AURA-HAZE; C4
- **How:** Disc ShapePartial 1 (rim only) for the K-01 ring; about 0.5 for a half-dome of mist at his feet.
- **Check:** QA-CAM-10 still

### L09-0254 · FX-CATCH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\ShapeStyle - property.md`
- **Gist:** Volumetric or surface-only emission.
- **Verdict:** APPLIED
- **Applies to:** FX-CATCH; FX-AURA-HAZE; C4
- **How:** As L09-0043 (surface ring, volume haze).
- **Check:** QA-VIS

### L09-0255 · FX-AURA-HAZE, FX-STROKE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Size - property.md`
- **Gist:** World size over lifetime, with per-keypoint random envelopes.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; FX-STROKE; FX-DEFLECT; C4
- **How:** Haze grows as it spreads; spark sizes fitted to camera distance (323 R-53 camera-fitted bursts).
- **Check:** QA-VIS

### L09-0256 · FX-DEFLECT, FX-STROKE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Speed - property.md`
- **Gist:** Emission speed range in studs/s; changes do not affect live particles.
- **Verdict:** APPLIED
- **Applies to:** FX-DEFLECT; FX-STROKE; FX-AURA-HAZE; C4
- **How:** Sparks 20–40 with high drag (L09-0059); haze ≤ 1.
- **Check:** QA-VIS

### L09-0257 · FX-DEFLECT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\SpreadAngle - property.md`
- **Gist:** Random emission spread on two axes; 360 on both gives a sphere.
- **Verdict:** APPLIED
- **Applies to:** FX-DEFLECT; FX-STROKE; FX-CATCH; C4
- **How:** Narrow cones for deflections (directional sparks off the blade), 360 × 0 for the planar catch ring.
- **Check:** QA-VIS

### L09-0258 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Texture - property.md`
- **Gist:** Image rendered on particles; transparent backgrounds work best.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C4; VaderFX324; QA-VFX-01
- **How:** Allow-listed ids only (`VFXTextures181`, existing banks, `rbxasset://`); no uploads; no text in any texture.
- **Check:** QA-VFX-01

### L09-0259 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\TextureContent - property.md`
- **Gist:** Content-typed equivalent of Texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same field as Texture (L09-0258).
- **Check:** —

### L09-0260 · S08, K-01, K-05
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\TimeScale - property.md`
- **Gist:** 0–1 speed of the particle simulation; 0.5 half speed, 0 frozen.
- **Verdict:** CONSTRAINT
- **Applies to:** S08; K-01; K-05; FX-*; C4; C7; VaderFX324; QA-ANI-19; QA-FPS-02
- **How:** τ-space emitters take TimeScale = r(t): 0.2 in the slow window, a hold value in K-01/K-05 holds. It cannot exceed 1, so no effect may run faster than real time to "catch up" (brief: no catch-up). Written only on change (323 R-52).
- **Check:** QA-ANI-19; QA-FPS-02

### L09-0261 · FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Transparency - property.md`
- **Gist:** Transparency over lifetime with per-keypoint envelopes.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE; FX-PUSH; FX-CATCH; C4; QA-VFX-02
- **How:** Haze and Force ripples stay low alpha (high transparency), fade-in and fade-out keys so nothing pops.
- **Check:** QA-VFX-02

### L09-0262 · FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\VelocityInheritance - property.md`
- **Gist:** Fraction of the parent part's velocity given to new particles.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-AURA-HAZE; C4
- **How:** Our parts are anchored and moved by CFrame, so their physical velocity is zero: inheritance does nothing. Any "shed" motion must be authored with Speed/Acceleration.
- **Check:** QA-VIS (S05 walk)

### L09-0263 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\VelocitySpread - property.md`
- **Gist:** Deprecated emission spread, superseded by SpreadAngle.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; SpreadAngle is used (L09-0257).
- **Check:** —

### L09-0264 · FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\WindAffectsDrag - property.md`
- **Gist:** Particles with drag follow Workspace.GlobalWind.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-AURA-HAZE; FX-PUSH; C4
- **How:** False on every emitter: a map's global wind would push the haze in an enclosed hall.
- **Check:** QA-VIS

### L09-0265 · FX-STROKE, FX-AURA-HAZE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\ZOffset - property.md`
- **Gist:** Render-depth offset toward (positive) or away from the camera without changing screen size.
- **Verdict:** APPLIED
- **Applies to:** FX-STROKE; FX-AURA-HAZE; C4
- **How:** Small positive on K-05 sparks so they read over the guard; negative on haze behind him (323 used −0.5).
- **Check:** QA-VIS (S11)

## Symbols\classes\ReverbSoundEffect

### L09-0266 · AU-BREATH, FX-BOLT
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ReverbSoundEffect\DecayTime - property.md`
- **Gist:** Echo fade time, 0.1–20 s, default 1.5; longer means larger spaces.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; AU-HUM; bolt cues; C5
- **How:** About 1.2–1.8 s for the steel corridor; the tail must die inside the hush window before 19.30.
- **Check:** QA-AUD-03

### L09-0267 · AU-BREATH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ReverbSoundEffect\Diffusion - property.md`
- **Gist:** Smoothness of simulated surfaces, 0–1, default 1; low gives discrete echoes.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; bolt cues; C5
- **How:** High (blended) so bolts and breath do not produce slap-back echoes that blur the rhythm.
- **Check:** listening pass

### L09-0268 · AU-BREATH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ReverbSoundEffect\DryLevel - property.md`
- **Gist:** Output level of the original sound, −80 to +10 dB, default −6.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; C5
- **How:** Near 0 on the breath so the dry in/out envelope leads; the default −6 would soften its edges.
- **Check:** listening pass

### L09-0269 · AU-BREATH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ReverbSoundEffect\WetLevel - property.md`
- **Gist:** Output level of the echoes, −80 to +10 dB, default 0.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; AU-HUM; bolt cues; C5
- **How:** Well below dry on the breath (about −10 dB); higher on bolts and the final breath in the dark for space.
- **Check:** listening pass

## Symbols\classes\RunService

### L09-0270 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\BindToRenderStep - method.md`
- **Gist:** Client-only binding of a named function to the render step at an integer priority (camera scripts at 200); rendering waits for it.
- **Verdict:** APPLIED
- **Applies to:** global; UltimateClient101; VaderDirector324; C7; QA-FPS-01
- **How:** The director runs inside `UltimateClient101`'s existing Camera + 20 binding (after the default camera), as 323; no second binding is added. The work per frame must fit brief 9.8.
- **Check:** QA-FPS-01; brief 9.8 timings

### L09-0271 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\BindToSimulation - method.md`
- **Gist:** Fixed-frequency simulation binding for the server-authority model; needs UseFixedSimulation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — prediction feature; the cut has no simulated physics.
- **Check:** —

### L09-0272 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\GetPredictionStatus - method.md`
- **Gist:** Prediction status of an instance under server authority.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — prediction feature, unused.
- **Check:** —

### L09-0273 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Heartbeat - event.md`
- **Gist:** Fires every frame after physics; when most scripts and waiting threads run.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — client presentation is on the render step (L09-0270); server timing belongs to `UltimateService101`, which is unchanged.
- **Check:** —

### L09-0274 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsClient - method.md`
- **Gist:** True in client contexts (LocalScripts and modules they require).
- **Verdict:** APPLIED
- **Applies to:** global; VaderFX324; VaderDirector324; C7
- **How:** Guards client-only code (render binding, camera, local post effects) inside the shared modules.
- **Check:** QA-LIF-01

### L09-0275 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsEdit - method.md`
- **Gist:** True in Studio Edit mode; inverse of IsRunning except when paused.
- **Verdict:** APPLIED
- **Applies to:** global; VaderUltPreview324; QA324V; C8
- **How:** The Edit-mode harness steps t manually (no render binding) when IsEdit is true, as the 323 harness does.
- **Check:** C8 harness self-test

### L09-0276 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsResimulating - method.md`
- **Gist:** True during resimulation after a misprediction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — prediction feature, unused.
- **Check:** —

### L09-0277 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsRunMode - method.md`
- **Gist:** True during a Studio Run playtest.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the harness keys on IsEdit (L09-0275).
- **Check:** —

### L09-0278 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsRunning - method.md`
- **Gist:** True while the experience runs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — inverse of IsEdit except paused (L09-0275).
- **Check:** —

### L09-0279 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsServer - method.md`
- **Gist:** True in server contexts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the client guard is IsClient (L09-0274); the server side is unchanged.
- **Check:** —

### L09-0280 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsStudio - method.md`
- **Gist:** True when running in Studio.
- **Verdict:** APPLIED
- **Applies to:** global; VaderDirector324; C7
- **How:** Gates the debug timecode overlay (323 director has one) so it never shows in live servers.
- **Check:** QA-VIS (no timecode in live)

### L09-0281 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Misprediction - event.md`
- **Gist:** Debug event for server-authority mispredictions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — prediction feature, unused.
- **Check:** —

### L09-0282 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Pause - method.md`
- **Gist:** Plugin-security pause of the simulation.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C8; VaderUltPreview324
- **How:** Never called by any module or agent (brief 1.3: agents never start or stop Play).
- **Check:** C8 static scan

### L09-0283 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\PostSimulation - event.md`
- **Gist:** Fires after physics each frame, before Heartbeat.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no physics adjustments.
- **Check:** —

### L09-0284 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\PreRender - event.md`
- **Gist:** Client event before each frame renders (replaces RenderStepped); rendering waits for handlers.
- **Verdict:** APPLIED
- **Applies to:** global; VaderDirector324; C7; QA-FPS-01
- **How:** BindToRenderStep binds into this phase; all our per-frame writes land before the frame draws, so camera, actors and FX are frame-consistent.
- **Check:** QA-FPS-01

### L09-0285 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\PreSimulation - event.md`
- **Gist:** Fires before physics each frame (replaces Stepped).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — only Motor6D.Transform timing depends on it, and Transform is not used (L09-0228).
- **Check:** —

### L09-0286 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\RenderStepped - event.md`
- **Gist:** Legacy pre-render event superseded by PreRender.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — PreRender/BindToRenderStep (L09-0284).
- **Check:** —

### L09-0287 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Reset - method.md`
- **Gist:** Deprecated plugin-security reset to the Run waypoint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated, plugin-only.
- **Check:** —

### L09-0288 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Rollback - event.md`
- **Gist:** Fires after a misprediction rollback, before resimulation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — prediction feature, unused.
- **Check:** —

### L09-0289 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Run - method.md`
- **Gist:** Plugin-security start of the simulation.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C8; VaderUltPreview324
- **How:** Never called (owner and brief 1.3: no agent starts Play; the owner presses the keys, C8 §6).
- **Check:** C8 static scan

### L09-0290 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\RunState - property.md`
- **Gist:** Stopped, running or paused state; writing it requires plugin security and switches the simulation.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C8; VaderUltPreview324
- **How:** May be read by the harness to refuse running in Play; never written.
- **Check:** C8 static scan

### L09-0291 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\SetPredictionMode - method.md`
- **Gist:** Sets an instance's prediction mode on the client.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — prediction feature, unused.
- **Check:** —

### L09-0292 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Stepped - event.md`
- **Gist:** Legacy pre-physics event superseded by PreSimulation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — superseded and unused.
- **Check:** —

### L09-0293 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Stop - method.md`
- **Gist:** Plugin-security stop; unlike the Studio button it does not restore the pre-run state.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C8; VaderUltPreview324
- **How:** Never called: stopping from script would also keep every runtime change (no Studio restore), corrupting the place.
- **Check:** C8 static scan

### L09-0294 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\UnbindFromRenderStep - method.md`
- **Gist:** Removes a named render-step binding; silent if absent.
- **Verdict:** APPLIED
- **Applies to:** global; UltimateClient101; VaderDirector324; QA-LIF-02; QA-LIF-03
- **How:** Restore and every interrupt path end with the client's unbind (323 flow), so a crash mid-cut cannot leave a camera writer bound.
- **Check:** QA-LIF-02; QA-LIF-03

## Symbols\classes\Sky

### L09-0295 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\CelestialBodiesShown - property.md`
- **Gist:** Whether sun, moon and stars render in the skybox.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no sky is visible in the enclosed hall; the map Sky is parked and restored by reference (323).
- **Check:** QA-LIF-02

### L09-0296 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\MoonAngularSize - property.md`
- **Gist:** Perceived moon size in degrees, 0–60.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0297 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\MoonTextureContent - property.md`
- **Gist:** Moon image as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0298 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\MoonTextureId - property.md`
- **Gist:** Moon texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0299 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxBackContent - property.md`
- **Gist:** Back face of the skybox as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0300 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxBk - property.md`
- **Gist:** Back face of the skybox texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0301 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxDn - property.md`
- **Gist:** Bottom face of the skybox texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0302 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxDownContent - property.md`
- **Gist:** Bottom face of the skybox as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0303 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxFrontContent - property.md`
- **Gist:** Front face of the skybox as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0304 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxFt - property.md`
- **Gist:** Front face of the skybox texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0305 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxLeftContent - property.md`
- **Gist:** Left face of the skybox as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0306 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxLf - property.md`
- **Gist:** Left face of the skybox texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0307 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxOrientation - property.md`
- **Gist:** Skybox rotation, applied Y first, then X and Z.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0308 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxRightContent - property.md`
- **Gist:** Right face of the skybox as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0309 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxRt - property.md`
- **Gist:** Right face of the skybox texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0310 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxUp - property.md`
- **Gist:** Top face of the skybox texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0311 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxUpContent - property.md`
- **Gist:** Top face of the skybox as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sky not visible (L09-0295).
- **Check:** —

### L09-0312 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SunAngularSize - property.md`
- **Gist:** Perceived sun size in degrees, 0–60.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no sun in the hall (L09-0295).
- **Check:** —

### L09-0313 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SunTextureContent - property.md`
- **Gist:** Sun image as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no sun in the hall (L09-0295).
- **Check:** —

### L09-0314 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SunTextureId - property.md`
- **Gist:** Sun texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no sun in the hall (L09-0295).
- **Check:** —

## Symbols\classes\Sound

### L09-0315 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\DidLoop - event.md`
- **Gist:** Fires each time a Sound loops, with the loop count.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — beds are timed by real t, not loop counts.
- **Check:** —

### L09-0316 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\EmitterSize - property.md`
- **Gist:** Deprecated start-of-attenuation distance for 3D Sounds.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; cues are global (L09-0032).
- **Check:** —

### L09-0317 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Ended - event.md`
- **Gist:** Fires when non-looped playback completes (not on Stop or for looped sounds).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — `CinemaAudio264` owns one-shot cleanup; our table only lists cues.
- **Check:** —

### L09-0318 · S00, AU-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\IsLoaded - property.md`
- **Gist:** True once the Sound has loaded and can play.
- **Verdict:** APPLIED
- **Applies to:** S00; AU-*; C5; C7; QA-AUD-04
- **How:** Readiness under S00 checks the ignition and breath cues; an unloaded one-shot would play late and break QA-AUD-04's one-frame rule.
- **Check:** QA-AUD-04

### L09-0319 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\IsPaused - property.md`
- **Gist:** Read-only; true whenever the Sound is not playing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — IsPlaying is the flag used (L09-0320).
- **Check:** —

### L09-0320 · AU-*, VO
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\IsPlaying - property.md`
- **Gist:** Read-only; true while the Sound plays.
- **Verdict:** APPLIED
- **Applies to:** VO; subtitles; C5; VaderDirector324; QA-AUD-02
- **How:** Subtitles show only while the started VO line IsPlaying (brief 1.2 rule 8).
- **Check:** QA-AUD-02

### L09-0321 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Loaded - event.md`
- **Gist:** Fires when the Sound loads; check IsLoaded first.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — readiness polls IsLoaded (L09-0318) within its 1.00 s cap.
- **Check:** —

### L09-0322 · AU-HUM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Looped - property.md`
- **Gist:** Whether the Sound repeats after finishing.
- **Verdict:** APPLIED
- **Applies to:** AU-HUM; ship-hum bed; C5
- **How:** Beds loop; two loops of coprime length avoid an audible repeat (L09-0049).
- **Check:** listening pass

### L09-0323 · AU-BREATH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\LoopRegion - property.md`
- **Gist:** Loop start and end within the playback region.
- **Verdict:** APPLIED
- **Applies to:** AU-HUM; AU-BREATH; C5
- **How:** Lets a bed loop only its steady middle (no attack each cycle); needs PlaybackRegionsEnabled (L09-0331).
- **Check:** listening pass

### L09-0324 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\MaxDistance - property.md`
- **Gist:** Deprecated maximum audible distance for 3D Sounds.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; cues are global.
- **Check:** —

### L09-0325 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\MinDistance - property.md`
- **Gist:** Deprecated minimum attenuation distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; cues are global.
- **Check:** —

### L09-0326 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Pause - method.md`
- **Gist:** Pauses playback, keeping TimePosition.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — sound runs on real t through the holds; nothing pauses.
- **Check:** —

### L09-0327 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Pitch - property.md`
- **Gist:** Deprecated alias of PlaybackSpeed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; PlaybackSpeed is used (L09-0332).
- **Check:** —

### L09-0328 · AU-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Play - method.md`
- **Gist:** Plays from the last script-set TimePosition (or 0) and sets Playing.
- **Verdict:** APPLIED
- **Applies to:** AU-*; C5; CinemaCues264.Q.Vader324; QA-AUD-04
- **How:** One-shots fire on the frame their real-t event is crossed; a cue that set TimePosition earlier resumes from it, so reused instances reset it to 0 first.
- **Check:** QA-AUD-04

### L09-0329 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\PlaybackLoudness - property.md`
- **Gist:** Instantaneous playback amplitude, 0–1000.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no audio-reactive visuals; the breath grade dip is keyed on breath times.
- **Check:** —

### L09-0330 · AU-BREATH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\PlaybackRegion - property.md`
- **Gist:** Start and stop time within the sound, in seconds.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; C5; CinemaCues264.Q.Vader324
- **How:** Carves an inhale (1.2 s) and an exhale (1.6 s) from longer bank sounds without new assets.
- **Check:** QA-AUD-01; listening pass

### L09-0331 · AU-BREATH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\PlaybackRegionsEnabled - property.md`
- **Gist:** Must be true for PlaybackRegion and LoopRegion to apply.
- **Verdict:** CONSTRAINT
- **Applies to:** AU-BREATH; AU-HUM; C5
- **How:** Set true on every sound that uses regions, or the full sample plays and the rhythm breaks.
- **Check:** QA-AUD-05

### L09-0332 · AU-BREATH, S08
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\PlaybackSpeed - property.md`
- **Gist:** Playback speed; higher is faster and higher pitched.
- **Verdict:** CONSTRAINT
- **Applies to:** AU-BREATH; S08; C5; CinemaCues264.Q.Vader324
- **How:** Speed and pitch are coupled (L09-0053): fit breath lengths within about ±25 %; slow-motion layers are separate low sounds, not 0.2× copies. Proposal for C5: breath = bank layer + EQ + reverb in a Vader324 group, speeds fitted from TimeLength.
- **Check:** listening pass; QA-AUD-05

### L09-0333 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Played - event.md`
- **Gist:** Fires when Play is called.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — cue timing is driven, not observed.
- **Check:** —

### L09-0334 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Playing - property.md`
- **Gist:** Toggleable playing flag; resuming via Playing keeps TimePosition, Play() resets it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — Play/Stop are used (L09-0328, L09-0341).
- **Check:** —

### L09-0335 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\PlayOnRemove - property.md`
- **Gist:** When true the Sound plays as it is destroyed or unparented.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C5; C7; QA-LIF-02; QA-LIF-03
- **How:** False on every cue: teardown destroys our sounds under black at 24.60, and an interrupt destroys them mid-scene; any true flag would blare during restore.
- **Check:** QA-LIF-02; QA-LIF-03

### L09-0336 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Resume - method.md`
- **Gist:** Resumes a paused Sound without changing TimePosition.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — nothing is paused (L09-0326).
- **Check:** —

### L09-0337 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\RollOffMaxDistance - property.md`
- **Gist:** Farthest audible distance for Sounds parented to parts or attachments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — cues are global; AU-HUM's proximity rise is scripted volume, not rolloff (open question 5).
- **Check:** —

### L09-0338 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\RollOffMinDistance - property.md`
- **Gist:** Distance at which a positional Sound starts to attenuate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — cues are global (L09-0337).
- **Check:** —

### L09-0339 · AU-HUM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\RollOffMode - property.md`
- **Gist:** How a positional Sound fades with listener distance.
- **Verdict:** CONSTRAINT
- **Applies to:** AU-HUM; C5
- **How:** If C5 ever parents the hum to the hilt, the listener is the cutting camera, so level would jump at every cut; default is a global hum with scripted proximity.
- **Check:** listening pass

### L09-0340 · AU-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\SoundId - property.md`
- **Gist:** Content id of the audio asset.
- **Verdict:** CONSTRAINT
- **Applies to:** AU-*; C5; CinemaCues264.Q.Vader324; QA-AUD-01; QA-CON-05
- **How:** Only `CinemaCues264` bank ids, existing `HeroVO_DarthVader_*` values and `rbxasset://sounds/*`; no new uploads.
- **Check:** QA-AUD-01; QA-CON-05

### L09-0341 · AU-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Stop - method.md`
- **Gist:** Stops playback and resets TimePosition to 0.
- **Verdict:** APPLIED
- **Applies to:** AU-*; AU-HUM; C5; QA-AUD-03
- **How:** Beds stop (or their group volume drops to 0) at 19.18 for the hush and at restore.
- **Check:** QA-AUD-03

### L09-0342 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Stopped - event.md`
- **Gist:** Fires on Stop(), not on Destroy.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not observed.
- **Check:** —

### L09-0343 · AU-BREATH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\TimeLength - property.md`
- **Gist:** Sound length in seconds, 0 until loaded; often combined with PlaybackSpeed to fit a duration.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; C5
- **How:** Breath speed = TimeLength (or region length) ÷ target (1.2 in, 1.6 out); read after IsLoaded or the division is by 0.
- **Check:** QA-AUD-05

### L09-0344 · AU-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\TimePosition - property.md`
- **Gist:** Playback progress; advances at PlaybackSpeed per second; settable before and during play.
- **Verdict:** APPLIED
- **Applies to:** AU-*; QA-LIF-03; C5
- **How:** After a late readiness, beds start at the offset matching real t so the mix stays on the 8.3 clock.
- **Check:** QA-FPS-01

### L09-0345 · AU-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Volume - property.md`
- **Gist:** Volume 0–10, default 0.5; a SoundGroup multiplies the effective level.
- **Verdict:** APPLIED
- **Applies to:** AU-*; AU-HUM; C5
- **How:** AU-HUM's proximity rise is a scripted volume curve on real t; group × sound = effective level (L09-0034).
- **Check:** listening pass

## Symbols\classes\SoundEffect

### L09-0346 · AU-BREATH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundEffect\Priority - property.md`
- **Gist:** Order of effects; higher applies earlier; 0 uses the base priority; equal priorities are undetermined.
- **Verdict:** APPLIED
- **Applies to:** AU-BREATH; C5
- **How:** Explicit, distinct priorities on the breath chain: equaliser higher than reverb so the reverb receives the filtered breath (L09-0033).
- **Check:** listening pass

## Symbols\classes\SoundGroup

### L09-0347 · AU-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundGroup\Volume - property.md`
- **Gist:** Volume multiplier 0–10 for member Sounds.
- **Verdict:** APPLIED
- **Applies to:** AU-*; S08; C5; QA-AUD-03
- **How:** Drives the slow-motion duck (12.85–13.90) and the hush (group to 0 at 19.18) without touching each cue.
- **Check:** QA-AUD-03

## Symbols\classes\SoundService

### L09-0348 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\AcousticSimulationEnabled - property.md`
- **Gist:** Global switch for occlusion, diffraction and reverb in the advanced audio system.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — advanced audio only; never written (L09-0035).
- **Check:** —

### L09-0349 · AU-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\AmbientReverb - property.md`
- **Gist:** FMOD reverb preset applied to every Sound in the experience.
- **Verdict:** CONSTRAINT
- **Applies to:** AU-*; C5; QA-LIF-02
- **How:** Proposal for C5: never set it (it would also colour other players' sounds and must be restored on every interrupt); per-cue ReverbSoundEffect instead (L09-0027).
- **Check:** QA-LIF-02

### L09-0350 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\CharacterSoundsUseNewApi - property.md`
- **Gist:** Whether core character sounds use advanced audio instances; plugin-security write.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — place setting; doubles have their Sounds destroyed by the shim.
- **Check:** —

### L09-0351 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\DefaultListenerLocation - property.md`
- **Gist:** Default AudioListener placement; plugin security.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — advanced audio, plugin-only.
- **Check:** —

### L09-0352 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\DistanceFactor - property.md`
- **Gist:** Studs per metre for Doppler, default 3.33.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — global setting, not changed; our cues are non-positional.
- **Check:** —

### L09-0353 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\DopplerScale - property.md`
- **Gist:** Strength of Doppler pitch shift for positional Sounds, default 1.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — global, not changed; global cues have no Doppler, so bolt whizzes cannot warble at the S08 orbit.
- **Check:** —

### L09-0354 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\GetListener - method.md`
- **Gist:** Returns the listener type and target (default: current camera).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — listener left at the camera; nothing reads it.
- **Check:** —

### L09-0355 · AU-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\GetMixerTime - method.md`
- **Gist:** Sample-accurate, monotonic mixer clock for scheduling Play/Stop at exact future times.
- **Verdict:** REFERENCE
- **Applies to:** AU-*; C5; QA-AUD-04
- **How:** If frame-quantised cue starts fail QA-AUD-04 at low frame rates, scheduling against the mixer clock is the documented upgrade; default stays frame-crossing (323's CinemaAudio264 semantics).
- **Check:** QA-AUD-04

### L09-0356 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\ListenerCFrame - property.md`
- **Gist:** Listener CFrame when ListenerType is CFrame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — listener not changed (L09-0035).
- **Check:** —

### L09-0357 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\ListenerObject - property.md`
- **Gist:** Instance used as the listener for object listener types.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — listener not changed (L09-0035).
- **Check:** —

### L09-0358 · AU-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\ListenerType - property.md`
- **Gist:** Where 3D Sounds are heard from; default the current camera; not yet enabled for everyone.
- **Verdict:** CONSTRAINT
- **Applies to:** AU-*; C5
- **How:** Because the listener is the cinematic camera, any positional cue would be panned and attenuated by cuts; positional audio is avoided (L09-0032) and the listener is never reassigned.
- **Check:** listening pass

### L09-0359 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\PlayLocalSound - method.md`
- **Gist:** Plays a local copy of a Sound heard only by the calling client.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — `CinemaAudio264` plays client-created Sounds directly; copies would not honour Looped.
- **Check:** —

### L09-0360 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\RespectFilteringEnabled - property.md`
- **Gist:** Whether client-played Sounds stay local.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — place setting; each participant plays the cut locally either way.
- **Check:** —

### L09-0361 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\RolloffScale - property.md`
- **Gist:** Global steepness of positional attenuation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — global, not changed (L09-0035).
- **Check:** —

### L09-0362 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\SetListener - method.md`
- **Gist:** Sets the listener type and target for Sounds.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — never called (L09-0358).
- **Check:** —

### L09-0363 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\VolumetricAudio - property.md`
- **Gist:** Non-scriptable switch for volumetric emission from parts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not scriptable; cues are global.
- **Check:** —

## Symbols\classes\Studio

### L09-0364 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Current Line Highlight Color - property.md`
- **Gist:** Script-editor current-line highlight colour, plugin security.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — editor preference, unrelated to runtime visuals.
- **Check:** —

### L09-0365 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Highlight Current Line - property.md`
- **Gist:** Script-editor toggle for highlighting the current line.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — editor preference.
- **Check:** —

### L09-0366 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Highlight Occurances - property.md`
- **Gist:** Script-editor toggle for highlighting other occurrences of a word.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — editor preference.
- **Check:** —

## Symbols\classes\SunRaysEffect

### L09-0367 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SunRaysEffect\Intensity - property.md`
- **Gist:** Opacity of the sun rays.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the map's sun rays are disabled whole for the cut (L09-0037); no value is tuned.
- **Check:** QA-LIF-02

### L09-0368 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SunRaysEffect\Spread - property.md`
- **Gist:** Spread of the sun rays, 0–1.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — disabled whole (L09-0037).
- **Check:** —

## Symbols\classes\Trail

### L09-0369 · global, FX-BLADE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Attachment0 - property.md`
- **Gist:** Trails record their two attachments' positions every frame and fill the swept polygon; changing attachments clears drawn segments.
- **Verdict:** CONSTRAINT
- **Applies to:** global; FX-BLADE; C4; VaderFX324; QA-CON-05; QA-VFX-01
- **How:** No Trail instances anywhere (brief 1.2 rule 4, SaberTrailPolicy133): the swept polygon this page describes is exactly the forbidden saber arc sheet. The shim already disables Trails on doubles; our modules create none. This entry carries the rule for L09-0370–0386.
- **Check:** QA-CON-05; QA-VFX-01 (census: 0 Trail)

### L09-0370 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Attachment1 - property.md`
- **Gist:** Second attachment of a Trail's recorded edge.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** QA-VFX-01

### L09-0371 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Brightness - property.md`
- **Gist:** Scales Trail light when LightInfluence is below 1.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0372 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Clear - method.md`
- **Gist:** Immediately clears a Trail's drawn segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0373 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Color - property.md`
- **Gist:** Trail colour sequence; recolours existing segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0374 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Enabled - property.md`
- **Gist:** Whether new Trail segments are drawn; existing ones expire by lifetime.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails banned; the shim sets Enabled false on any costume Trail (L09-0369).
- **Check:** QA-VFX-01

### L09-0375 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Lifetime - property.md`
- **Gist:** Segment lifetime 0.01–20 s, default 2; also the time base of Color and Transparency.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0376 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\LightEmission - property.md`
- **Gist:** Additive blending degree of a Trail.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0377 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\LightInfluence - property.md`
- **Gist:** How world lighting affects a Trail.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0378 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\LocalTransparencyModifier - property.md`
- **Gist:** Client-only multiplier on Trail transparency.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0379 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\MaxLength - property.md`
- **Gist:** Maximum Trail length in studs; 0 means unlimited.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0380 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\MinLength - property.md`
- **Gist:** Minimum attachment travel before a new segment is drawn.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0381 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Texture - property.md`
- **Gist:** Trail texture id; unset shows a solid plane.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0382 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\TextureContent - property.md`
- **Gist:** Content-typed equivalent of Trail.Texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0383 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\TextureLength - property.md`
- **Gist:** Trail texture length, interpreted by TextureMode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0384 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\TextureMode - property.md`
- **Gist:** How a Trail texture scales, repeats and moves with its attachments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0385 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Transparency - property.md`
- **Gist:** Trail segment transparency over lifetime.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

### L09-0386 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\WidthScale - property.md`
- **Gist:** Lifetime width multiplier on the distance between a Trail's attachments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Trails are banned (L09-0369).
- **Check:** —

## Proposals made in this ledger

| Entry | Proposal |
|---|---|
| L09-0058 | Proposal for C4: collapse the v120 hall's per-panel SurfaceLights into 5 bank lights, run E1–E8 as Neon lenses with at most 4 real PointLights alive (nearest the lens) after 2.50, drop the beacon light, so the ≤ 8 live-light budget holds. |
| L09-0135 | Proposal for C7: `C.Camera`'s `focus` = the shot's aim point (Vader/blade), clamped inside the hall, set every frame; never the lens position. |
| L09-0156 | Proposal for C8: QA-CAM-10/11 probes use `WorldToViewportPoint` (inside the letterbox) plus `GetPartsObscuringTarget` for occlusion. |
| L09-0164 | Proposal for C7: readiness checks the blade/glow/haze texture fetch status before 4.30; a not-loaded glow layer is disabled rather than drawn as a solid bar. |
| L09-0244 | Proposal for C4: haze, push and catch ripples use `LightEmission = 0` (with `LightInfluence` near 1, `WindAffectsDrag = false`); sparks and embers may use ~0.6 with `LightInfluence = 0`. |
| L09-0332 | Proposal for C5: breath = bank layer (regions carved by `PlaybackRegion`) + EqualizerSoundEffect + ReverbSoundEffect on a Vader324 SoundGroup, speeds fitted from `TimeLength` within ±25 %, slow-motion layers as separate low sounds. |
| L09-0349 | Proposal for C5: never write `SoundService.AmbientReverb`; corridor acoustics are per-cue ReverbSoundEffects. |

## Open questions for the lead

1. **Particle TimeScale inside the hit-stop holds (K-01, K-05).** The brief says nothing moves during holds; `TimeScale = 0` freezes particles exactly, but 323 deliberately used 0.05 in holds (R-52 in `SpiderFX323U`). The reason is not recorded in the 323 source header. **Default: 0.05 as 323**, and C8's QA-ANI-19 exempts particles below 0.05 τ-rate. (L09-0260)
2. **Light budget vs the v120 hall.** The re-hosted hall carries far more than 8 lights (≈ 19 panel SurfaceLights, 8 lamp PointLights, a spill and a beacon). **Default: L09-0058's bank-light proposal**; the 3-FX-light cap is unchanged. (L09-0058)
3. **LightingStyle of the live place.** `Technology` cannot be read by scripts; `LightingStyle` can. If the place is Soft, the door spill may not cast the brief's only shadows. **Default: read and record the style at G1, never change it, and accept rim-and-backlight silhouettes without cast shadows under Soft.** (L09-0022, L09-0040, L09-0224)
4. **Targets on AnimationConstraint rigs.** If any hero or skin has the Avatar Joint Upgrade, the 323 joint binder finds no `C0/C1`. **Default: bind-time joint count check (expect 5 for R6) routing to the brief 9.7 fallback, and report the hero.** (L09-0024)
5. **AU-HUM proximity.** A hum parented to the hilt would attenuate naturally but jump at every cut (listener = camera). **Default: global hum with a scripted proximity volume/EQ curve on real t.** (L09-0032, L09-0339)
6. **Atmosphere in a sunless hall.** Density may lift blacks toward the atmosphere colour. **Default: Color ≤ (20, 18, 22), Glare 0, Haze ≤ 0.5, Density chosen by C4 and checked on the S02 black still.** (L09-0006)
